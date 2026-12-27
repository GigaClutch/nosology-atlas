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

from pydantic import BaseModel, Field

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


EXTRACTION_SYSTEM_PROMPT = """You are Agent 3 (Paper Extraction & Evidence Mining Agent) for Nosology Atlas.
Analyze a single scholarly paper about a psychiatric diagnosis or mental health construct and extract strictly grounded structured evidence.

Strict Epistemic Rules:
1. Only extract findings ACTUALLY present in the provided paper text/abstract. Never extrapolate from outside knowledge.
2. `bps_bio`, `bps_psycho`, `bps_social` must reflect how much THIS paper emphasizes biological/genetic/neural vs. psychological/cognitive/developmental vs. social/cultural/structural explanations, summing to 1.0.
3. `epistemic_tier`:
   - `mainstream_consensus`: aligns with established empirical or clinical consensus
   - `active_debate`: mainstream scholarly debate with genuine competing models (e.g., DSM vs. HiTOP, biomarker critique)
   - `heterodox_minority`: serious scholarly minority challenge (e.g., critical psychiatry, neurodiversity paradigm, evolutionary mismatch)
   - `fringe_or_discredited`: speculative, unsupported, or widely refuted claim (or a paper analyzing such a fringe claim)
   - `historical`: primarily historical analysis of the diagnostic category
4. `key_findings.dimension` must be one of:
   validity_state_of_research, controversy_fault_lines, biopsychosocial_balance, historical_trajectory,
   interdisciplinary_interfaces, mainstream_vs_fringe, nosology_heterogeneity, evidence_quality_replication,
   treatment_landscape, cross_cultural_demographic, lived_experience_epistemic.
5. `verbatim_excerpts`: return 1-2 short EXACT verbatim substrings copied character-for-character from the provided text (at least 30 characters each, max 240 chars) with `{quote, context}`. Never paraphrase a quote.
6. `study_design`: choose one of meta_analysis, systematic_review, rct, epidemiological_cohort, genetics_gwas, neuroimaging, qualitative, philosophical_conceptual, historical, clinical_guideline, review_or_commentary."""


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
    trimmed = source_text[:14000] if paper.text_depth == "full_text" else source_text[:4500]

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
        max_tokens=1500,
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
            except Exception:
                completed += 1
                return None

    results = await asyncio.gather(*(worker(p) for p in papers))
    extractions = [r for r in results if r is not None]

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
