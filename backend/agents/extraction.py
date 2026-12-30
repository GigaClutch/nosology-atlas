"""Agent 3: Paper Extraction & Evidence Mining Agent.

Reads each cataloged paper (open-access full text XML when available, abstract otherwise),
extracts structured disciplinary, biopsychosocial, epistemic, comorbidity, and dimension-mapped
findings, and programmatically verifies every extracted verbatim quote against the cached text.
"""

from __future__ import annotations

import asyncio
import re
from pathlib import Path
from typing import Any, Callable, Literal

from pydantic import BaseModel, Field, model_validator

from backend.llm.gateway import BudgetExceededError, CostTracker, LLMGateway
from backend.models import (
    DiagnosisNode,
    Discipline,
    EpistemicTier,
    ExtractedComorbidity,
    ExtractedFinding,
    ExtractedTheory,
    PaperExtraction,
    PaperRecord,
    VerbatimExcerpt,
)


def _coerce_discipline(raw: Any) -> str:
    from backend.models import LEGACY_DISCIPLINE_MAP

    val = re.sub(r"[\s\-/]+", "_", str(raw or "").strip().lower())
    valid = {d.value for d in Discipline}
    if val in valid:
        return val
    if val in LEGACY_DISCIPLINE_MAP:
        return LEGACY_DISCIPLINE_MAP[val]
    if any(k in val for k in ("genet", "genom", "gwas", "heritab", "twin", "epigenet")):
        return Discipline.GENETICS.value
    if any(k in val for k in ("pharm", "antidepress", "antipsychot", "medicat", "drug")):
        return Discipline.PSYCHOPHARMACOLOGY.value
    if any(k in val for k in ("neuro", "brain", "imagin", "fmri", "eeg", "biolog", "mol")):
        return Discipline.NEUROSCIENCE.value
    if any(k in val for k in ("phenom", "existential", "lifeworld", "ipseity")):
        return Discipline.PHENOMENOLOGY.value
    if any(k in val for k in ("bioethic", "ethic", "forensic", "law", "legal", "coercion")):
        return Discipline.BIOETHICS_LAW.value
    if any(k in val for k in ("phil", "epistem", "ontolog", "natural_kind")):
        return Discipline.PHILOSOPHY_OF_PSYCHIATRY.value
    if any(k in val for k in ("critical_psych", "anti_psych", "antipsych", "power_threat", "overdiagnos")):
        return Discipline.CRITICAL_PSYCHIATRY.value
    if any(k in val for k in ("lived", "neurodiv", "mad", "survivor", "patient", "service_user")):
        return Discipline.LIVED_EXPERIENCE.value
    if any(k in val for k in ("histor", "archival", "genealog")):
        return Discipline.HISTORY_OF_PSYCHIATRY.value
    if any(k in val for k in ("anthro", "ethnogr", "cross_cultur", "transcultur", "cultur")):
        return Discipline.ANTHROPOLOGY.value
    if any(k in val for k in ("socio", "medicaliz", "stigma", "social")):
        return Discipline.SOCIOLOGY.value
    if any(k in val for k in ("public_health", "health_policy", "health_service", "global_mental", "policy")):
        return Discipline.PUBLIC_HEALTH.value
    if any(k in val for k in ("epidem", "prevalen", "cohort", "population", "burden")):
        return Discipline.EPIDEMIOLOGY.value
    if any(k in val for k in ("develop", "child", "adolesc", "lifespan", "attach")):
        return Discipline.DEVELOPMENTAL_PSYCHOLOGY.value
    if any(k in val for k in ("cognit", "experiment", "memory", "executive", "neuropsych")):
        return Discipline.COGNITIVE_PSYCHOLOGY.value
    if any(k in val for k in ("psycholog", "therap", "cbt", "behav", "psychomet", "psychodynam")):
        return Discipline.CLINICAL_PSYCHOLOGY.value
    return Discipline.PSYCHIATRY.value


def _coerce_validity_stance(raw: Any) -> str:
    val = str(raw or "").strip().lower()
    if val in ("supportive", "mixed_critical", "skeptical", "not_addressed"):
        return val
    if any(k in val for k in ("skeptic", "reject", "invalid", "critiqu", "myth")):
        return "skeptical"
    if any(k in val for k in ("mixed", "debat", "plural", "heterogen", "refin", "limitation", "caution")):
        return "mixed_critical"
    if any(k in val for k in ("support", "valid", "confirm", "accept", "establish")):
        return "supportive"
    return "not_addressed"


def _coerce_epistemic_tier(raw: Any) -> str:
    val = str(raw or "").strip().lower()
    valid = {t.value for t in EpistemicTier}
    if val in valid:
        return val
    if any(k in val for k in ("fringe", "discredit", "specul", "pseudo", "refut")):
        return EpistemicTier.FRINGE_OR_DISCREDITED.value
    if any(k in val for k in ("heterodox", "minority", "critical", "alternative")):
        return EpistemicTier.HETERODOX_MINORITY.value
    if any(k in val for k in ("histor",)):
        return EpistemicTier.HISTORICAL.value
    if any(k in val for k in ("debat", "contest", "philosoph", "explor", "competing")):
        return EpistemicTier.ACTIVE_DEBATE.value
    return EpistemicTier.MAINSTREAM_CONSENSUS.value


def _coerce_strength(raw: Any) -> str:
    val = str(raw or "").strip().lower()
    if val in ("strong", "moderate", "preliminary", "theoretical"):
        return val
    if any(k in val for k in ("high", "robust", "meta", "conclus")):
        return "strong"
    if any(k in val for k in ("theor", "concept", "philos")):
        return "theoretical"
    if any(k in val for k in ("low", "weak", "pilot", "prelim", "explor")):
        return "preliminary"
    return "moderate"


def _to_float_or_none(v: Any) -> float | None:
    if v is None or isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    m = re.search(r"\d+(?:\.\d+)?", str(v))
    return float(m.group(0)) if m else None


def _normalize_for_match(text: str) -> str:
    lowered = text.lower()
    lowered = re.sub(r"[\u2018\u2019']", "'", lowered)
    lowered = re.sub(r'[\u201c\u201d"]', '"', lowered)
    lowered = re.sub(r"\s+", " ", lowered).strip()
    return lowered


def verify_verbatim_quote(quote: str, source_text: str) -> bool:
    """Programmatically verify that an extracted quote actually appears in the cached source text."""
    q = quote.strip().strip('"').strip("'")
    if len(q) < 20 or not source_text:
        return False
    norm_q = _normalize_for_match(q)
    norm_src = _normalize_for_match(source_text)
    if norm_q in norm_src:
        return True
    # Punctuation-tolerant fallback (still requires exact sequential word match)
    alpha_q = re.sub(r"[^a-z0-9 ]+", " ", norm_q)
    alpha_q = re.sub(r"\s+", " ", alpha_q).strip()
    alpha_src = re.sub(r"[^a-z0-9 ]+", " ", norm_src)
    alpha_src = re.sub(r"\s+", " ", alpha_src).strip()
    return len(alpha_q) >= 20 and alpha_q in alpha_src


class RawExtractionPayload(BaseModel):
    primary_discipline: Discipline = Discipline.PSYCHIATRY
    secondary_disciplines: list[Discipline] = Field(default_factory=list)
    epistemic_tier: EpistemicTier = EpistemicTier.MAINSTREAM_CONSENSUS
    study_design: str = "review"
    sample_size: int | None = None
    population_region: str = "unknown"
    bps_bio: float = Field(ge=0.0, le=1.0, default=0.34)
    bps_psycho: float = Field(ge=0.0, le=1.0, default=0.33)
    bps_social: float = Field(ge=0.0, le=1.0, default=0.33)
    validity_stance: Literal["supportive", "mixed_critical", "skeptical", "not_addressed"] = "not_addressed"
    controversy_themes: list[str] = Field(default_factory=list)
    key_findings: list[ExtractedFinding] = Field(default_factory=list)
    fringe_or_heterodox_theories: list[ExtractedTheory] = Field(default_factory=list)
    comorbidity_mentions: list[ExtractedComorbidity] = Field(default_factory=list)
    verbatim_excerpts: list[dict[str, str]] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def normalize_loose_llm_fields(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data
        out = dict(data)
        out["primary_discipline"] = _coerce_discipline(out.get("primary_discipline"))
        raw_sec = out.get("secondary_disciplines") or []
        if isinstance(raw_sec, str):
            raw_sec = [raw_sec]
        out["secondary_disciplines"] = list(
            dict.fromkeys(_coerce_discipline(d) for d in raw_sec if d)
        )[:3]
        out["epistemic_tier"] = _coerce_epistemic_tier(out.get("epistemic_tier"))
        out["validity_stance"] = _coerce_validity_stance(out.get("validity_stance"))

        # Coerce sample_size, population_region, and study_design cleanly
        ss = out.get("sample_size")
        if ss is not None and not isinstance(ss, int):
            f_ss = _to_float_or_none(ss)
            out["sample_size"] = int(f_ss) if f_ss and f_ss > 0 else None
        if out.get("population_region") is None:
            out["population_region"] = "unknown"
        else:
            out["population_region"] = str(out["population_region"]).strip() or "unknown"
        if out.get("study_design") is None:
            out["study_design"] = "review"
        else:
            out["study_design"] = str(out["study_design"]).strip() or "review"

        # Normalize key_findings aliases (finding/summary -> claim)
        norm_findings = []
        for item in out.get("key_findings") or []:
            if isinstance(item, dict):
                claim = item.get("claim") or item.get("finding") or item.get("summary") or ""
                if claim:
                    norm_findings.append(
                        {
                            "dimension": str(item.get("dimension") or "validity_state_of_research"),
                            "claim": str(claim),
                            "strength": _coerce_strength(
                                item.get("strength") or item.get("evidence_level") or item.get("support_level")
                            ),
                        }
                    )
        out["key_findings"] = norm_findings

        # Normalize comorbidity_mentions aliases (condition/disorder_name/condition_pair -> condition_name)
        norm_comorb = []
        for item in out.get("comorbidity_mentions") or []:
            if isinstance(item, str) and item.strip():
                norm_comorb.append({"condition_name": item.strip()})
            elif isinstance(item, dict):
                cname = (
                    item.get("condition_name")
                    or item.get("condition")
                    or item.get("disorder_name")
                    or item.get("name")
                    or item.get("condition_pair")
                    or ""
                )
                if cname:
                    note = (
                        item.get("note")
                        or item.get("context")
                        or item.get("relationship_to_target")
                        or item.get("relationship_noted")
                        or ""
                    )
                    norm_comorb.append(
                        {
                            "condition_name": str(cname),
                            "odds_ratio": _to_float_or_none(item.get("odds_ratio")),
                            "co_occurrence_pct": _to_float_or_none(item.get("co_occurrence_pct")),
                            "note": str(note),
                        }
                    )
        out["comorbidity_mentions"] = norm_comorb

        # Normalize fringe_or_heterodox_theories aliases
        norm_theories = []
        for item in out.get("fringe_or_heterodox_theories") or []:
            if isinstance(item, dict):
                tname = item.get("theory_name") or item.get("theory") or item.get("name") or ""
                summ = item.get("summary") or item.get("description") or item.get("claim") or item.get("note") or ""
                if tname and summ:
                    norm_theories.append(
                        {
                            "theory_name": str(tname),
                            "tier": _coerce_epistemic_tier(
                                item.get("tier") or item.get("epistemic_tier") or item.get("epistemic_status") or item.get("classification")
                            ),
                            "summary": str(summ),
                            "evidence_assessment": str(
                                item.get("evidence_assessment") or item.get("evidence") or item.get("rationale") or ""
                            ),
                        }
                    )
        out["fringe_or_heterodox_theories"] = norm_theories

        # Normalize verbatim_excerpts
        norm_quotes = []
        for item in out.get("verbatim_excerpts") or []:
            if isinstance(item, str) and item.strip():
                norm_quotes.append({"quote": item.strip(), "context": ""})
            elif isinstance(item, dict):
                q = item.get("quote") or item.get("excerpt") or item.get("text") or ""
                if q:
                    norm_quotes.append({"quote": str(q), "context": str(item.get("context") or "")})
        out["verbatim_excerpts"] = norm_quotes
        return out


EXTRACTION_SYSTEM_PROMPT = """You are Agent 3 (Paper Extraction & Evidence Mining Agent) for Nosology Atlas.
Analyze a single scholarly paper about a psychiatric diagnosis or mental health construct and extract strictly grounded structured evidence.

Strict Epistemic Rules:
1. Only extract findings ACTUALLY present in the provided paper text/abstract. Never extrapolate from outside knowledge.
2. `bps_bio`, `bps_psycho`, `bps_social` must reflect how much THIS paper emphasizes biological/genetic/neural vs. psychological/cognitive/developmental vs. social/cultural/structural explanations, summing to 1.0.
3. `primary_discipline` and `secondary_disciplines` MUST use exact enum strings from the 17 granular disciplines:
   - Biological: psychiatry, neuroscience, genetics, psychopharmacology
   - Psychological: clinical_psychology, cognitive_psychology, developmental_psychology
   - Social: epidemiology, public_health, sociology, anthropology, history_of_psychiatry
   - Philosophical & Critical: philosophy_of_psychiatry, phenomenology, bioethics_law, critical_psychiatry, lived_experience
4. `validity_stance` MUST be one of: supportive, mixed_critical, skeptical, not_addressed.
5. `epistemic_tier` MUST be one of: mainstream_consensus, active_debate, heterodox_minority, fringe_or_discredited, historical.
6. `verbatim_excerpts`: return 1-2 short EXACT verbatim substrings copied character-for-character from the provided text (30–240 chars each) with `{quote, context}`. Never paraphrase a quote."""


def _normalize_bps(bio: float, psycho: float, social: float) -> tuple[float, float, float]:
    total = max(0.0, bio) + max(0.0, psycho) + max(0.0, social)
    if total <= 0.0:
        return (0.34, 0.33, 0.33)
    b = round(max(0.0, bio) / total, 3)
    p = round(max(0.0, psycho) / total, 3)
    s = round(max(0.0, 1.0 - b - p), 3)
    return (b, p, s)


def _read_cached_text(paper: PaperRecord) -> str:
    if paper.cached_text_path:
        path = Path(paper.cached_text_path)
        if path.exists():
            return path.read_text(encoding="utf-8")
    return paper.abstract or paper.title


async def extract_single_paper(
    *,
    paper: PaperRecord,
    node: DiagnosisNode,
    llm: LLMGateway,
    tracker: CostTracker | None,
) -> PaperExtraction:
    """Extract structured findings from one paper and verify every verbatim quote."""
    source_text = _read_cached_text(paper)
    trimmed = source_text[:9000] if paper.text_depth == "full_text" else source_text[:4000]

    prompt = (
        f"Target diagnosis: {node.name}\n"
        f"Paper ID: {paper.id}\n"
        f"Title: {paper.title}\n"
        f"Year: {paper.year} | Venue: {paper.venue} | Citations: {paper.citation_count}\n"
        f"Retrieval Track: {paper.retrieval_track} | Text Depth: {paper.text_depth}\n"
        f"Author Countries: {paper.author_countries}\n\n"
        f"--- PAPER TEXT ---\n{trimmed}\n--- END TEXT ---\n\n"
        "Return JSON with keys: primary_discipline, secondary_disciplines, epistemic_tier, "
        "study_design, sample_size (int or null), population_region (e.g. 'North America', 'Europe', "
        "'East Asia', 'Global / Multi-region', 'Sub-Saharan Africa', 'unknown'), bps_bio, bps_psycho, "
        "bps_social, validity_stance, controversy_themes (list[str]), key_findings (2-5 items), "
        "fringe_or_heterodox_theories (0-3 items if discussed), comorbidity_mentions (0-5 items if reported), "
        "verbatim_excerpts (1-2 exact quotes copied from PAPER TEXT)."
    )

    payload, model = await llm.complete_json(
        system=EXTRACTION_SYSTEM_PROMPT,
        prompt=prompt,
        schema=RawExtractionPayload,
        role="fast",
        stage="agent3_extraction",
        max_tokens=2048,
        temperature=0.1,
        prompt_version="ext-v1",
        tracker=tracker,
    )

    b, p, s = _normalize_bps(payload.bps_bio, payload.bps_psycho, payload.bps_social)
    verified_excerpts: list[VerbatimExcerpt] = []
    for raw_q in payload.verbatim_excerpts[:3]:
        q_text = str(raw_q.get("quote") or "").strip()
        if not q_text:
            continue
        is_ok = verify_verbatim_quote(q_text, source_text)
        verified_excerpts.append(
            VerbatimExcerpt(
                quote=q_text,
                context=str(raw_q.get("context") or ""),
                verified=is_ok,
            )
        )

    return PaperExtraction(
        paper_id=paper.id,
        diagnosis_id=node.id,
        run_id=paper.run_id,
        primary_discipline=payload.primary_discipline.value,
        secondary_disciplines=[d.value for d in payload.secondary_disciplines],
        epistemic_tier=payload.epistemic_tier,
        study_design=payload.study_design,
        sample_size=payload.sample_size,
        population_region=payload.population_region,
        bps_bio=b,
        bps_psycho=p,
        bps_social=s,
        validity_stance=payload.validity_stance,
        controversy_themes=payload.controversy_themes[:6],
        key_findings=payload.key_findings[:6],
        fringe_or_heterodox_theories=payload.fringe_or_heterodox_theories[:4],
        comorbidity_mentions=payload.comorbidity_mentions[:6],
        verbatim_excerpts=verified_excerpts,
        model_used=model,
        prompt_version="ext-v1",
    )


async def extract_corpus(
    *,
    papers: list[PaperRecord],
    node: DiagnosisNode,
    llm: LLMGateway,
    tracker: CostTracker | None = None,
    concurrency: int = 5,
    emit: Callable[[str, dict[str, Any]], None] | None = None,
) -> list[PaperExtraction]:
    """Process all cataloged papers concurrently with budget safety and live progress updates."""
    sem = asyncio.Semaphore(concurrency)
    extractions: list[PaperExtraction] = []
    completed = 0
    total = len(papers)
    budget_stopped = False
    errors: list[str] = []

    async def worker(paper: PaperRecord) -> PaperExtraction | None:
        nonlocal completed, budget_stopped
        if budget_stopped:
            return None
        async with sem:
            if budget_stopped:
                return None
            try:
                ext = await extract_single_paper(
                    paper=paper, node=node, llm=llm, tracker=tracker
                )
                completed += 1
                if emit and (completed % 4 == 0 or completed == total):
                    emit(
                        "extraction",
                        {
                            "completed": completed,
                            "total": total,
                            "cost_usd": tracker.total_cost_usd if tracker else 0.0,
                            "message": f"Extracted structured evidence from {completed}/{total} papers...",
                        },
                    )
                return ext
            except BudgetExceededError:
                budget_stopped = True
                if emit:
                    emit(
                        "extraction",
                        {
                            "completed": completed,
                            "total": total,
                            "warning": "Budget guardrail reached during extraction; proceeding with extracted subset.",
                        },
                    )
                return None
            except Exception as exc:
                completed += 1
                errors.append(f"{paper.id}: {exc}")
                return None

    results = await asyncio.gather(*(worker(p) for p in papers))
    extractions = [r for r in results if r is not None]

    if papers and not extractions and errors:
        raise RuntimeError(f"Agent 3 failed on all {len(papers)} papers. First error: {errors[0]}")

    # Sync refined disciplines from Agent 3 back onto PaperRecord metadata
    ext_by_id = {e.paper_id: e for e in extractions}
    for paper in papers:
        if paper.id in ext_by_id:
            paper.primary_discipline = ext_by_id[paper.id].primary_discipline
            paper.secondary_disciplines = ext_by_id[paper.id].secondary_disciplines

    verified_quotes = sum(
        1 for e in extractions for q in e.verbatim_excerpts if q.verified
    )
    total_quotes = sum(len(e.verbatim_excerpts) for e in extractions)
    if emit:
        emit(
            "extraction",
            {
                "completed": len(extractions),
                "total": total,
                "verified_quotes": verified_quotes,
                "total_quotes": total_quotes,
                "message": (
                    f"Extraction complete: {len(extractions)}/{total} papers processed; "
                    f"{verified_quotes}/{total_quotes} quotes verified verbatim."
                ),
            },
        )
    return extractions
