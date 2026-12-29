"""Provider-agnostic LLM gateway with disk caching, token metering, and hard budget caps.

Supports Anthropic Claude (default), OpenAI / OpenAI-compatible endpoints (e.g. Ollama, vLLM),
and Google Gemini via async HTTP/SDK clients.
"""

from __future__ import annotations

import asyncio
import hashlib
import inspect
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal, TypeVar

import anthropic
import httpx
from pydantic import BaseModel

from backend.config import settings

T = TypeVar("T", bound=BaseModel)


# Approximate per-1M-token USD pricing (input, output) for cost metering & budget caps.
MODEL_PRICING_PER_M: dict[str, tuple[float, float]] = {
    "claude-haiku-4-5": (1.00, 5.00),
    "claude-haiku-4-5-20251001": (1.00, 5.00),
    "claude-3-5-haiku": (0.80, 4.00),
    "claude-sonnet-4-6": (3.00, 15.00),
    "claude-sonnet-4-5": (3.00, 15.00),
    "claude-opus-4-6": (15.00, 75.00),
    "gpt-4o-mini": (0.15, 0.60),
    "gpt-4o": (2.50, 10.00),
    "gpt-4.1": (2.00, 8.00),
    "gpt-4.1-mini": (0.40, 1.60),
    "gemini-2.5-flash": (0.15, 0.60),
    "gemini-2.5-pro": (1.25, 10.00),
}


class BudgetExceededError(RuntimeError):
    """Raised when an LLM call would breach or has breached the run's hard USD budget cap."""


class LLMNotConfiguredError(RuntimeError):
    """Raised when no API key is configured for the active provider."""


@dataclass
class CostTracker:
    """Tracks per-stage, reserved in-flight, and total USD spend across a pipeline run."""

    max_cost_usd: float = 1.00
    total_cost_usd: float = 0.0
    reserved_cost_usd: float = 0.0
    stage_costs: dict[str, float] = field(default_factory=dict)
    models_used: dict[str, str] = field(default_factory=dict)
    cache_hits: int = 0
    api_calls: int = 0

    def check_budget(self, estimated_extra: float = 0.0) -> None:
        if self.total_cost_usd + self.reserved_cost_usd + estimated_extra > self.max_cost_usd:
            raise BudgetExceededError(
                f"Budget cap reached: spent ${self.total_cost_usd:.4f} "
                f"(+ reserved ${self.reserved_cost_usd:.4f} + est ${estimated_extra:.4f}) > cap ${self.max_cost_usd:.2f}"
            )

    def reserve(self, estimated_extra: float) -> float:
        self.check_budget(estimated_extra=estimated_extra)
        self.reserved_cost_usd = round(self.reserved_cost_usd + estimated_extra, 6)
        return estimated_extra

    def release(self, reserved_amount: float) -> None:
        self.reserved_cost_usd = max(0.0, round(self.reserved_cost_usd - reserved_amount, 6))

    def record(self, stage: str, model: str, cost_usd: float, cached: bool = False) -> None:
        self.models_used[stage] = model
        if cached:
            self.cache_hits += 1
            return
        self.api_calls += 1
        self.total_cost_usd = round(self.total_cost_usd + cost_usd, 6)
        self.stage_costs[stage] = round(self.stage_costs.get(stage, 0.0) + cost_usd, 6)


def estimate_cost_usd(model: str, input_tokens: int, output_tokens: int) -> float:
    key = model.lower()
    in_rate, out_rate = (3.00, 15.00)
    # Match longest prefix first so e.g. 'gpt-4.1-mini' matches before 'gpt-4.1'
    for prefix, rates in sorted(MODEL_PRICING_PER_M.items(), key=lambda kv: -len(kv[0])):
        if key.startswith(prefix):
            in_rate, out_rate = rates
            break
    return (input_tokens / 1_000_000.0) * in_rate + (output_tokens / 1_000_000.0) * out_rate


def extract_json_payload(raw_text: str) -> Any:
    """Extract a JSON object or array from an LLM response, stripping markdown fences if present."""
    text = raw_text.strip()
    # Direct parse first
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Strip fenced ```json ... ``` blocks
    fenced = re.search(r"```(?:json)?\s*([\s\S]*?)```", text, re.IGNORECASE)
    if fenced:
        try:
            return json.loads(fenced.group(1).strip())
        except json.JSONDecodeError:
            pass

    # Balanced brace/bracket extraction fallback (prefer whichever delimiter opens earlier)
    candidates: list[tuple[int, str]] = []
    for open_ch, close_ch in (("{", "}"), ("[", "]")):
        start = text.find(open_ch)
        end = text.rfind(close_ch)
        if start != -1 and end != -1 and end > start:
            candidates.append((start, text[start : end + 1]))
    for _, candidate in sorted(candidates, key=lambda pair: pair[0]):
        try:
            return json.loads(candidate)
        except json.JSONDecodeError:
            pass

    raise ValueError(f"Could not parse JSON payload from LLM output (len={len(raw_text)}).")


class LLMGateway:
    """Unified async LLM gateway supporting Anthropic, OpenAI, Gemini, and OpenAI-compatible servers."""

    def __init__(
        self,
        provider: str | None = None,
        cache_dir: Path | None = None,
    ) -> None:
        self.provider = (provider or settings.llm_provider).lower()
        self.cache_dir = Path(cache_dir or (settings.cache_dir / "llm"))
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self._anthropic_client: anthropic.AsyncAnthropic | None = None

    def model_for_role(self, role: Literal["fast", "synthesis", "audit"]) -> str:
        raw = (
            settings.llm_fast_model
            if role == "fast"
            else (settings.llm_audit_model if role == "audit" else settings.llm_synthesis_model)
        )
        # If user switched LLM_PROVIDER without manually changing default Claude model strings, map sensibly
        if self.provider == "gemini" and raw.startswith("claude-"):
            return "gemini-2.5-flash" if role == "fast" else "gemini-2.5-pro"
        if self.provider == "openai" and raw.startswith("claude-"):
            return "gpt-4.1-mini" if role == "fast" else "gpt-4.1"
        return raw

    def _cache_path(self, key_material: dict[str, Any]) -> Path:
        digest = hashlib.sha256(
            json.dumps(key_material, sort_keys=True, ensure_ascii=False).encode("utf-8")
        ).hexdigest()
        return self.cache_dir / f"{digest[:24]}.json"

    def _get_anthropic(self) -> anthropic.AsyncAnthropic:
        if not settings.anthropic_api_key.strip():
            raise LLMNotConfiguredError(
                "ANTHROPIC_API_KEY is not set. Add it to .env in the project root and restart."
            )
        if self._anthropic_client is None:
            self._anthropic_client = anthropic.AsyncAnthropic(api_key=settings.anthropic_api_key.strip())
        return self._anthropic_client

    async def complete_text(
        self,
        *,
        system: str,
        prompt: str,
        cached_context: str = "",
        role: Literal["fast", "synthesis", "audit"] = "synthesis",
        stage: str = "general",
        max_tokens: int = 4096,
        temperature: float = 0.2,
        prompt_version: str = "v1",
        tracker: CostTracker | None = None,
        use_cache: bool = True,
    ) -> tuple[str, str]:
        """Run a text completion with disk caching, optional Anthropic prompt caching, retry backoff, and cost tracking."""
        model = self.model_for_role(role)
        cache_file = self._cache_path(
            {
                "provider": self.provider,
                "model": model,
                "system": system,
                "cached_context": cached_context,
                "prompt": prompt,
                "max_tokens": max_tokens,
                "temperature": temperature,
                "prompt_version": prompt_version,
            }
        )

        if use_cache and cache_file.exists():
            cached = json.loads(cache_file.read_text(encoding="utf-8"))
            if tracker:
                tracker.record(stage=stage, model=model, cost_usd=0.0, cached=True)
            return cached["text"], model

        reserved = 0.0
        if tracker:
            est_in = max(100, (len(system) + len(cached_context) + len(prompt)) // 4)
            est_cost = estimate_cost_usd(model, est_in, max_tokens)
            reserved = tracker.reserve(est_cost)

        last_err: Exception | None = None
        try:
            for attempt in range(4):
                try:
                    text, in_tok, out_tok, cw_tok, cr_tok = await self._dispatch(
                        model=model,
                        system=system,
                        cached_context=cached_context,
                        prompt=prompt,
                        max_tokens=max_tokens,
                        temperature=temperature,
                    )
                    base_cost = estimate_cost_usd(model, in_tok, out_tok)
                    in_rate = estimate_cost_usd(model, 1_000_000, 0)
                    cache_cost = (cw_tok / 1_000_000.0) * (in_rate * 1.25) + (
                        cr_tok / 1_000_000.0
                    ) * (in_rate * 0.10)
                    cost = round(base_cost + cache_cost, 6)
                    if tracker:
                        tracker.record(stage=stage, model=model, cost_usd=cost, cached=False)
                    if use_cache:
                        tmp = cache_file.with_suffix(".tmp")
                        tmp.write_text(
                            json.dumps(
                                {
                                    "provider": self.provider,
                                    "model": model,
                                    "input_tokens": in_tok,
                                    "output_tokens": out_tok,
                                    "cache_write_tokens": cw_tok,
                                    "cache_read_tokens": cr_tok,
                                    "cost_usd": cost,
                                    "text": text,
                                },
                                ensure_ascii=False,
                            ),
                            encoding="utf-8",
                        )
                        tmp.replace(cache_file)
                    return text, model
                except (LLMNotConfiguredError, BudgetExceededError):
                    raise
                except Exception as exc:
                    last_err = exc
                    status_code = getattr(exc, "status_code", None)
                    if status_code in (400, 401, 403, 404):
                        raise RuntimeError(f"LLM call rejected ({self.provider}/{model}): {exc}") from exc
                    if attempt < 3:
                        await asyncio.sleep(1.5 * (2**attempt))
        finally:
            if tracker and reserved > 0.0:
                tracker.release(reserved)

        raise RuntimeError(f"LLM call failed after retries ({self.provider}/{model}): {last_err}")

    async def complete_json(
        self,
        *,
        system: str,
        prompt: str,
        schema: type[T],
        cached_context: str = "",
        role: Literal["fast", "synthesis", "audit"] = "synthesis",
        stage: str = "general",
        max_tokens: int = 4096,
        temperature: float = 0.15,
        prompt_version: str = "v1",
        tracker: CostTracker | None = None,
        use_cache: bool = True,
    ) -> tuple[T, str]:
        """Request strict JSON matching a Pydantic schema, embedding the exact JSON schema in the prompt."""
        compact_schema = json.dumps(schema.model_json_schema(), separators=(",", ":"))
        json_system = (
            f"{system}\n\n"
            "CRITICAL OUTPUT FORMAT: Return ONLY a valid JSON object with no surrounding markdown "
            "prose or commentary. Use the EXACT property names and allowed enum values from this JSON Schema:\n"
            f"{compact_schema}"
        )
        raw, model = await self.complete_text(
            system=json_system,
            cached_context=cached_context,
            prompt=prompt,
            role=role,
            stage=stage,
            max_tokens=max_tokens,
            temperature=temperature,
            prompt_version=f"{prompt_version}-s2",
            tracker=tracker,
            use_cache=use_cache,
        )
        try:
            parsed = extract_json_payload(raw)
            return schema.model_validate(parsed), model
        except Exception as first_err:
            repair_prompt = (
                "The previous JSON output failed schema validation.\n"
                f"Validation error: {str(first_err)[:1200]}\n\n"
                f"Original output:\n{raw[:10000]}\n\n"
                "Return ONLY the corrected, valid JSON object matching the exact JSON Schema in the system prompt."
            )
            repaired, model = await self.complete_text(
                system=json_system,
                cached_context=cached_context,
                prompt=repair_prompt,
                role="fast",
                stage=f"{stage}_json_repair",
                max_tokens=max_tokens,
                temperature=0.0,
                prompt_version=f"{prompt_version}-s2-repair",
                tracker=tracker,
                use_cache=use_cache,
            )
            parsed = extract_json_payload(repaired)
            return schema.model_validate(parsed), model

    async def _dispatch(
        self,
        *,
        model: str,
        system: str,
        cached_context: str,
        prompt: str,
        max_tokens: int,
        temperature: float,
    ) -> tuple[str, int, int, int, int]:
        if self.provider == "anthropic":
            client = self._get_anthropic()
            if cached_context:
                system_payload: Any = [
                    {
                        "type": "text",
                        "text": cached_context,
                        "cache_control": {"type": "ephemeral"},
                    },
                    {"type": "text", "text": system},
                ]
            else:
                system_payload = system
            kwargs: dict[str, Any] = {
                "model": model,
                "max_tokens": max_tokens,
                "system": system_payload,
                "messages": [{"role": "user", "content": prompt}],
            }
            if "temperature" in inspect.signature(client.messages.create).parameters:
                kwargs["temperature"] = temperature
            resp = await client.messages.create(**kwargs)
            blocks = [b.text for b in resp.content if getattr(b, "type", "") == "text"]
            in_tok = int(getattr(resp.usage, "input_tokens", 0) or 0)
            out_tok = int(getattr(resp.usage, "output_tokens", 0) or 0)
            cw_tok = int(getattr(resp.usage, "cache_creation_input_tokens", 0) or 0)
            cr_tok = int(getattr(resp.usage, "cache_read_input_tokens", 0) or 0)
            return "\n".join(blocks).strip(), in_tok, out_tok, cw_tok, cr_tok

        full_prompt = f"{cached_context}\n\n{prompt}" if cached_context else prompt

        if self.provider in ("openai", "openai_compatible"):
            api_key = settings.openai_api_key.strip()
            if self.provider == "openai" and not api_key:
                raise LLMNotConfiguredError("OPENAI_API_KEY is not set in .env.")
            headers = {"Content-Type": "application/json"}
            if api_key:
                headers["Authorization"] = f"Bearer {api_key}"
            url = f"{settings.openai_base_url.rstrip('/')}/chat/completions"
            async with httpx.AsyncClient(timeout=120.0) as client:
                r = await client.post(
                    url,
                    headers=headers,
                    json={
                        "model": model,
                        "temperature": temperature,
                        "max_tokens": max_tokens,
                        "messages": [
                            {"role": "system", "content": system},
                            {"role": "user", "content": full_prompt},
                        ],
                    },
                )
                r.raise_for_status()
                data = r.json()
            text = data["choices"][0]["message"]["content"]
            usage = data.get("usage", {})
            return (
                text.strip(),
                int(usage.get("prompt_tokens", 0)),
                int(usage.get("completion_tokens", 0)),
                0,
                0,
            )

        if self.provider == "gemini":
            api_key = settings.gemini_api_key.strip()
            if not api_key:
                raise LLMNotConfiguredError("GEMINI_API_KEY is not set in .env.")
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
            async with httpx.AsyncClient(timeout=120.0) as client:
                r = await client.post(
                    url,
                    headers={
                        "Content-Type": "application/json",
                        "x-goog-api-key": api_key,
                    },
                    json={
                        "systemInstruction": {"parts": [{"text": system}]},
                        "contents": [{"role": "user", "parts": [{"text": full_prompt}]}],
                        "generationConfig": {
                            "temperature": temperature,
                            "maxOutputTokens": max(max_tokens, 4096),
                        },
                    },
                )
                r.raise_for_status()
                data = r.json()
            parts = data["candidates"][0]["content"]["parts"]
            text = "".join(p.get("text", "") for p in parts)
            usage = data.get("usageMetadata", {})
            return (
                text.strip(),
                int(usage.get("promptTokenCount", 0)),
                int(usage.get("candidatesTokenCount", 0)),
                0,
                0,
            )

        raise ValueError(f"Unsupported LLM_PROVIDER: {self.provider}")
