"""Agent 4: Interdisciplinary Synthesis & Multi-Tier Narrative Agent.

Synthesizes Agent 3's paper extractions and Agent 5's deterministic bibliometrics into a rich
11-module Diagnosis Dossier synchronized across three reader levels:
- Novice: warm, plain-English, jargon-free conceptual synthesis
- Intermediate: informed-reader / university / clinician-adjacent nuance
- Expert: specialist academic monograph depth with nosology, methodology, & philosophy of science

Uses Anthropic Prompt Caching on the shared Evidence Packet and lean per-batch schemas so all
11 modules generate cleanly on Pass #1 without truncation or unnecessary JSON repair calls.
"""

from __future__ import annotations

import asyncio
import json
from typing import Any, Callable

from pydantic import BaseModel, Field

from backend.llm.gateway import CostTracker, LLMGateway
from backend.models import (
    AnalysisArtifact,
    CoreHubReport,
    DiagnosisNode,
    DiagnosisReport,
    DISCIPLINE_LABELS,
    DisciplinePerspective,
    KeyTakeaway,
    PaperExtraction,
    PaperRecord,
    ReaderLevel,
    REPORT_MODULES,
    ReportModuleContent,
    TheoryComparisonRow,
    TieredSummary,
    TierModuleContent,
    TierReport,
)

MODULE_TITLE_MAP = dict(REPORT_MODULES)


# Lean schemas prevent the model from spending output tokens generating perspectives/theory tables
# inside regular prose modules (restricting those structured tables strictly to Modules 5 & 6).
class ProseModuleOutput(BaseModel):
    module_id: str
    title: str
    summary_takeaway: str
    novice_md: str
    intermediate_md: str
    expert_md: str
    key_citations: list[str] = Field(default_factory=list)


class ProseBatchOutput(BaseModel):
    modules: list[ProseModuleOutput] = Field(default_factory=list)


class InterfaceAndFringeBatchOutput(BaseModel):
    """Dedicated schema for Module 5 (Interdisciplinary Interfaces) & Module 6 (Mainstream vs. Fringe)."""

    modules: list[ReportModuleContent] = Field(default_factory=list)


class ModuleBatchOutput(BaseModel):
    modules: list[ReportModuleContent] = Field(default_factory=list)


class ExecutiveSummaryOutput(BaseModel):
    executive_summary: TieredSummary


# 5 balanced batches (2 modules each + 1 trio of concise prose modules) so every call stays well within token budget
SYNTHESIS_BATCHES: list[tuple[str, list[str], bool]] = [
    ("Validity & Controversy", ["validity_state_of_research", "controversy_fault_lines"], False),
    ("Biopsychosocial & History", ["biopsychosocial_balance", "historical_trajectory"], False),
    ("Interfaces & Fringe", ["interdisciplinary_interfaces", "mainstream_vs_fringe"], True),
    ("Nosology & Evidence Quality", ["nosology_heterogeneity", "evidence_quality_replication"], False),
    (
        "Treatment, Culture & Lived Experience",
        ["treatment_landscape", "cross_cultural_demographic", "lived_experience_epistemic"],
        False,
    ),
]


SYNTHESIS_SYSTEM_PROMPT = """You are Agent 4 (Interdisciplinary Synthesis & Narrative Agent) for Nosology Atlas.
You write scholarly, balanced, deeply engaging meta-research reports on psychiatric diagnoses and mental health constructs.

Core Rules:
1. STRICT CITATION FIDELITY: Only cite paper IDs from the VERIFIED PAPER CATALOG using exact bracket notation like [P-1A2B3C4D5E]. NEVER attach a [P-...] citation to a fact, number, or framework unless THAT specific paper's digest actually states it! If mentioning widely known background framing not in the corpus, state it clearly as general context without misattributing a [P-...] tag.
2. QUANTITATIVE HONESTY: Match the EXACT computed figures from AGENT 5 COMPUTED ANALYTICS. When referencing Validity Index or Controversy Index, note that they are corpus-derived indicators from Agent 5.
3. INTERDISCIPLINARY WEIGHING: Compare evidence across psychiatry, clinical psychology, neuroscience/genetics, sociology/anthropology, philosophy of psychiatry, public health/epidemiology, and lived-experience/critical psychiatry. Explicitly name any corpus gaps (e.g., sparse sociology or high WEIRD share).
4. MAINSTREAM VS. HETERODOX VS. FRINGE: Cleanly distinguish mainstream consensus, active scholarly debate / heterodox minority hypotheses, and fringe/speculative/discredited claims without strawmanning or false equivalence.
5. THREE CALIBRATED READER TIERS (required for EVERY requested module, crisp and focused):
   - `novice_md`: ~150–210 words (2 clear paragraphs). Warm, plain English, zero unexplained jargon; preserves core uncertainties honestly.
   - `intermediate_md`: ~220–300 words (2–3 paragraphs). Informed university/allied-health depth introducing key models, study designs, and tensions with [P-...] citations.
   - `expert_md`: ~280–380 words (3 paragraphs). Research-monograph rigor covering DSM-5-TR/ICD-11/HiTOP/RDoC, methodological limits, philosophy of psychiatry, and dense strictly verified [P-...] citations.
6. Return EVERY requested module_id in the batch with complete novice_md, intermediate_md, and expert_md."""


def build_evidence_packet(
    node: DiagnosisNode,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
) -> str:
    """Compile a compact, information-dense packet suitable for Anthropic Prompt Caching."""
    ext_map = {e.paper_id: e for e in extractions}

    # Ensure every represented discipline has papers near the top of the digest
    ordered_papers = sorted(
        papers,
        key=lambda p: (
            p.id in ext_map,
            p.primary_discipline in ("philosophy_of_psychiatry", "sociology_anthropology", "lived_experience_critical"),
            p.text_depth == "full_text",
            p.citation_count,
        ),
        reverse=True,
    )

    lines: list[str] = [
        "=== DIAGNOSIS PROFILE ===",
        f"Name: {node.name} | Status: {node.status.value} | Cluster: {node.cluster.value}",
        f"DSM-5-TR: {node.dsm5_code} | ICD-11: {node.icd11_code} | HiTOP: {node.hitop_spectrum}",
        f"Prevalence: {node.prevalence_display} (Rank #{node.prevalence_rank}; source: {node.prevalence_source})",
        f"Summary: {node.short_summary}",
        "",
        "=== AGENT 5 COMPUTED ANALYTICS (EXACT — DO NOT CONTRADICT) ===",
        json.dumps(
            {
                "corpus_stats": analysis.corpus_stats,
                "discipline_counts": analysis.discipline_counts,
                "cross_discipline_cohesion_score": analysis.citation_matrix.cross_discipline_index,
                "isolated_disciplines": analysis.citation_matrix.isolated_disciplines,
                "self_citation_rates": analysis.citation_matrix.self_citation_rates,
                "strongest_citation_bridges": [b.model_dump() for b in analysis.citation_matrix.strongest_bridges[:5]],
                "bps_overall": analysis.bps_overall.model_dump() if analysis.bps_overall else None,
                "bps_by_discipline": {k: v.model_dump() for k, v in analysis.bps_by_discipline.items()},
                "bps_by_era": {k: v.model_dump() for k, v in analysis.bps_by_era.items()},
                "evidence_pyramid": analysis.evidence_pyramid,
                "weird_analysis": analysis.weird_analysis,
                "epistemic_distribution": analysis.epistemic_distribution,
                "validity_index": analysis.validity_index,
                "controversy_index": analysis.controversy_index,
                "literature_comorbidity_updates": analysis.comorbidity_updates[:6],
            },
            ensure_ascii=False,
        ),
        "",
        "=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===",
    ]

    for p in ordered_papers[:44]:
        ext = ext_map.get(p.id)
        authors_str = ", ".join(p.authors[:2]) + (" et al." if len(p.authors) > 2 else "")
        lines.append(
            f"[{p.id}] {authors_str} ({p.year or 'n.d.'}). \"{p.title[:130]}\" — {p.venue[:60]} "
            f"| disc={p.primary_discipline} | depth={p.text_depth}"
        )
        if ext:
            findings_txt = "; ".join(
                f"({f.dimension}) {f.claim[:160]}" for f in ext.key_findings[:3]
            )
            theories_txt = "; ".join(
                f"{t.theory_name} [{t.tier.value}]: {t.summary[:120]}"
                for t in ext.fringe_or_heterodox_theories[:2]
            )
            quotes_txt = " | ".join(
                f'"{q.quote[:160]}"' for q in ext.verbatim_excerpts if q.verified
            )[:280]
            lines.append(
                f"  tier={ext.epistemic_tier.value} | design={ext.study_design} | n={ext.sample_size} "
                f"| bps=({ext.bps_bio:.2f}/{ext.bps_psycho:.2f}/{ext.bps_social:.2f}) | val={ext.validity_stance}"
            )
            if findings_txt:
                lines.append(f"  findings: {findings_txt}")
            if theories_txt:
                lines.append(f"  theories: {theories_txt}")
            if quotes_txt:
                lines.append(f"  quotes: {quotes_txt}")
        elif p.abstract:
            lines.append(f"  abstract: {p.abstract[:220]}")

    return "\n".join(lines)


def _module_specific_instructions(module_ids: list[str]) -> str:
    notes: list[str] = []
    for mid in module_ids:
        title = MODULE_TITLE_MAP[mid]
        extra = ""
        if mid == "interdisciplinary_interfaces":
            extra = (
                " Populate `discipline_perspectives` with 6–7 concise objects covering: "
                f"{list(DISCIPLINE_LABELS.keys())}. Leave `theory_comparisons` as an empty list []."
            )
        elif mid == "mainstream_vs_fringe":
            extra = (
                " Populate `theory_comparisons` with 5–6 concise objects spanning mainstream_consensus, "
                "active_debate / heterodox_minority, and fringe_or_discredited theories. Leave `discipline_perspectives` as an empty list []."
            )
        notes.append(f"- module_id: `{mid}` | title: \"{title}\"{extra}")
    return "\n".join(notes)


async def synthesize_diagnosis_report(
    *,
    node: DiagnosisNode,
    run_id: str,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
    llm: LLMGateway,
    tracker: CostTracker | None = None,
    emit: Callable[[str, dict[str, Any]], None] | None = None,
) -> DiagnosisReport:
    """Generate the complete 11-module, 3-reader-tier DiagnosisReport using cached Evidence Packet."""
    packet = build_evidence_packet(node, papers, extractions, analysis)

    if emit:
        emit(
            "synthesis",
            {"message": "Synthesizing all 11 interdisciplinary modules across Novice, Intermediate, and Expert tiers..."},
        )

    # Prime Anthropic prompt cache with Executive Summary first, then fire all 5 module batches in parallel!
    exec_prompt = (
        "=== TASK: EXECUTIVE SUMMARY ACROSS THREE READER TIERS ===\n"
        "Write a cohesive 2-paragraph executive synthesis of the current state of research, validity, "
        "controversies, biopsychosocial balance, interdisciplinary tensions, and mainstream-vs.-fringe landscape "
        "for this condition at three calibrated levels (`novice`, `intermediate`, `expert`). "
        "Only cite [P-...] IDs for facts explicitly supported by those papers in the catalog.\n"
        "Return JSON matching {\"executive_summary\": {\"novice\": \"...\", \"intermediate\": \"...\", \"expert\": \"...\"}}."
    )
    exec_out, model_used = await llm.complete_json(
        system=SYNTHESIS_SYSTEM_PROMPT,
        cached_context=packet,
        prompt=exec_prompt,
        schema=ExecutiveSummaryOutput,
        role="synthesis",
        stage="agent4_exec_summary",
        max_tokens=2400,
        temperature=0.2,
        prompt_version="syn-exec-v2",
        tracker=tracker,
    )

    async def run_batch(
        batch_label: str, mod_ids: list[str], rich_tables: bool
    ) -> tuple[list[ReportModuleContent], str]:
        prompt = (
            f"=== TASK: GENERATE MODULE BATCH ({batch_label}) ===\n"
            f"Generate ALL {len(mod_ids)} modules listed below with distinct `novice_md`, `intermediate_md`, "
            "and `expert_md` Markdown narratives, a 1-sentence `summary_takeaway`, and `key_citations` "
            "(verified paper IDs without brackets, e.g. 'P-1A2B3C4D5E'):\n"
            f"{_module_specific_instructions(mod_ids)}\n\n"
            f"IMPORTANT: You MUST return all {len(mod_ids)} modules in the `modules` array. Keep each tier concise "
            "(Novice ~160–200w, Intermediate ~220–280w, Expert ~280–360w) so JSON never truncates."
        )
        if rich_tables:
            out, model = await llm.complete_json(
                system=SYNTHESIS_SYSTEM_PROMPT,
                cached_context=packet,
                prompt=prompt,
                schema=InterfaceAndFringeBatchOutput,
                role="synthesis",
                stage="agent4_synthesis",
                max_tokens=7200,
                temperature=0.2,
                prompt_version="syn-v2",
                tracker=tracker,
            )
            converted = list(out.modules)
        else:
            out, model = await llm.complete_json(
                system=SYNTHESIS_SYSTEM_PROMPT,
                cached_context=packet,
                prompt=prompt,
                schema=ProseBatchOutput,
                role="synthesis",
                stage="agent4_synthesis",
                max_tokens=6200,
                temperature=0.2,
                prompt_version="syn-v2",
                tracker=tracker,
            )
            converted = [
                ReportModuleContent(
                    module_id=m.module_id,
                    title=m.title,
                    summary_takeaway=m.summary_takeaway,
                    novice_md=m.novice_md,
                    intermediate_md=m.intermediate_md,
                    expert_md=m.expert_md,
                    key_citations=m.key_citations,
                    discipline_perspectives=[],
                    theory_comparisons=[],
                )
                for m in out.modules
            ]

        if emit:
            emit(
                "synthesis",
                {
                    "batch": batch_label,
                    "modules_done": len(converted),
                    "cost_usd": tracker.total_cost_usd if tracker else 0.0,
                    "message": f"Synthesized '{batch_label}' ({len(converted)}/{len(mod_ids)} modules).",
                },
            )
        return converted, model

    batch_results = await asyncio.gather(
        *(run_batch(label, mids, rich) for label, mids, rich in SYNTHESIS_BATCHES)
    )

    modules_by_id: dict[str, ReportModuleContent] = {}
    for batch_mods, m_name in batch_results:
        model_used = m_name
        for mod in batch_mods:
            modules_by_id[mod.module_id] = mod

    ordered_modules: list[ReportModuleContent] = []
    for mod_id, title in REPORT_MODULES:
        if mod_id in modules_by_id:
            mod = modules_by_id[mod_id]
            mod.title = title
            ordered_modules.append(mod)

    return DiagnosisReport(
        diagnosis_id=node.id,
        run_id=run_id,
        executive_summary=exec_out.executive_summary,
        validity_index=analysis.validity_index if analysis.validity_index is not None else 50.0,
        controversy_index=analysis.controversy_index if analysis.controversy_index is not None else 50.0,
        bps_overall=analysis.bps_overall or BPSBreakdown(bio=0.34, psycho=0.33, social=0.33),
        interdisciplinary_cohesion=analysis.citation_matrix.cross_discipline_index,
        modules=ordered_modules,
        model_used=model_used,
        prompt_version="syn-v2",
        revision_count=0,
    )


async def repair_report_modules(
    *,
    node: DiagnosisNode,
    report: DiagnosisReport,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
    flagged_module_ids: list[str],
    audit_feedback: str,
    llm: LLMGateway,
    tracker: CostTracker | None = None,
) -> DiagnosisReport:
    """Targeted single-pass repair of only the modules flagged by Agent 6."""
    target_ids = [m for m in flagged_module_ids if m in MODULE_TITLE_MAP][:3]
    if not target_ids:
        return report

    packet = build_evidence_packet(node, papers, extractions, analysis)
    existing_map = {m.module_id: m for m in report.modules}
    existing_subset = [existing_map[mid].model_dump() for mid in target_ids if mid in existing_map]

    prompt = (
        f"=== AUDIT FEEDBACK REQUIRING TARGETED REVISION ===\n{audit_feedback}\n\n"
        f"=== EXISTING MODULES TO REPAIR ===\n{json.dumps(existing_subset, ensure_ascii=False)[:10000]}\n\n"
        "Revise ONLY the listed modules to fix every invalid citation, misattributed claim, or missing module "
        "flagged above. Keep all 3 reader tiers concise and strictly grounded in verified [P-...] IDs.\n"
        f"{_module_specific_instructions(target_ids)}"
    )

    repaired_batch, model_used = await llm.complete_json(
        system=SYNTHESIS_SYSTEM_PROMPT,
        cached_context=packet,
        prompt=prompt,
        schema=ModuleBatchOutput,
        role="synthesis",
        stage="agent4_audit_repair",
        max_tokens=7200,
        temperature=0.15,
        prompt_version="syn-repair-v2",
        tracker=tracker,
    )

    for mod in repaired_batch.modules:
        if mod.module_id in MODULE_TITLE_MAP:
            mod.title = MODULE_TITLE_MAP[mod.module_id]
            existing_map[mod.module_id] = mod

    ordered = [existing_map[mid] for mid, _ in REPORT_MODULES if mid in existing_map]
    return report.model_copy(
        update={
            "modules": ordered,
            "revision_count": report.revision_count + 1,
            "model_used": model_used,
        }
    )


# ---------------------------------------------------------------------------
# Phase 2 Decoupled Synthesis: Executive Core Hub + On-Demand Tier Pages
# ---------------------------------------------------------------------------


class _RawCoreHubOutput(BaseModel):
    overview_md: str
    key_takeaways: list[dict[str, Any]] = Field(default_factory=list)
    discipline_perspectives: list[DisciplinePerspective] = Field(default_factory=list)
    theory_comparisons: list[TheoryComparisonRow] = Field(default_factory=list)


class _TierModuleItem(BaseModel):
    module_id: str
    title: str
    summary_takeaway: str
    body_md: str
    key_citations: list[str] = Field(default_factory=list)


class _TierBatchOutput(BaseModel):
    executive_summary_md: str = ""
    modules: list[_TierModuleItem] = Field(default_factory=list)


CORE_HUB_SYSTEM_PROMPT = """You are Agent 4 (Executive Synthesis & Interdisciplinary Architect) for Nosology Atlas.
You produce the concise, high-signal Main Diagnosis Page (Executive Overview & Reference Hub) for a psychiatric diagnosis or mental health construct.

Core Rules:
1. STRICT CITATION FIDELITY: Only cite paper IDs from the VERIFIED PAPER CATALOG using exact bracket notation like [P-1A2B3C4D5E]. NEVER attach a [P-...] citation unless that paper's digest explicitly supports the claim.
2. QUANTITATIVE HONESTY: Match the EXACT computed figures from AGENT 5 COMPUTED ANALYTICS (Validity Index, Controversy Index, BPS bio/psycho/social shares, Cross-Discipline Cohesion, WEIRD %). Note that Validity/Controversy indices are corpus-derived Agent 5 indicators.
3. EXECUTIVE HUB PURPOSE: Readers browse this page to immediately grasp the state of research, controversies, biopsychosocial balance, disciplinary interfaces, and mainstream-vs.-fringe landscape—and then click into separate Bibliography, Data Analysis, or Novice/Intermediate/Expert deep explanation pages.
4. COMPLETENESS:
   - `overview_md`: 2–3 authoritative paragraphs (~240–340 words) at a clear, accessible informed-reader level with verified [P-...] citations.
   - `key_takeaways`: ALL 11 dimensions listed in the prompt, each with `dimension_id`, `title`, a punchy 1–2 sentence `takeaway` (with verified inline [P-...] tags), and `citations` (2–5 bare paper IDs like "P-1A2B3C4D5E").
   - `discipline_perspectives`: 6–7 entries covering psychiatry_clinical, clinical_psychology, neuroscience_genetics, sociology_anthropology, philosophy_of_psychiatry, epidemiology_public_health, and lived_experience_critical. Explicitly call out corpus gaps where sparse.
   - `theory_comparisons`: 5–6 entries spanning `mainstream_consensus`, `active_debate` / `heterodox_minority`, and `fringe_or_discredited` without strawmanning or false equivalence."""


TIER_REGISTER_GUIDANCE: dict[str, str] = {
    "novice": (
        "NOVICE READER TIER (Everyday plain English, warm and clear):\n"
        "- Target ~170–230 words per module (2 crisp paragraphs) + ~200-word executive summary.\n"
        "- Zero unexplained technical jargon: briefly explain any clinical/research term in plain everyday words.\n"
        "- NEVER flatten scientific uncertainty, controversies, or corpus limitations—explain debates honestly in accessible language.\n"
        "- Include verified [P-...] citations naturally at the ends of key sentences."
    ),
    "intermediate": (
        "INTERMEDIATE READER TIER (Informed university / clinician-adjacent / interdisciplinary depth):\n"
        "- Target ~230–310 words per module (2–3 focused paragraphs) + ~250-word executive summary.\n"
        "- Introduce core study designs (GWAS, meta-analyses, RCTs, ethnographies), nosology debates (DSM-5-TR vs. ICD-11, HiTOP/RDoC), and cross-disciplinary tensions.\n"
        "- Ground empirical claims tightly with verified [P-...] citations."
    ),
    "expert": (
        "EXPERT READER TIER (Specialist academic monograph / philosophy-of-science & methodology rigor):\n"
        "- Target ~300–400 words per module (3 dense, lucid paragraphs) + ~300-word executive summary.\n"
        "- Engage deeply with construct validity, taxometrics, pleiotropy, WEIRD sampling biases, citation silos, phenomenological critiques, and philosophy of psychiatry (natural kinds, looping effects, epistemic injustice).\n"
        "- Dense, strictly accurate [P-...] citation grounding throughout."
    ),
}


TIER_SYNTHESIS_BATCHES: list[tuple[str, list[str], bool]] = [
    (
        "Core Epistemology & Frameworks (Modules 1–6)",
        [
            "validity_state_of_research",
            "controversy_fault_lines",
            "biopsychosocial_balance",
            "historical_trajectory",
            "interdisciplinary_interfaces",
            "mainstream_vs_fringe",
        ],
        True,
    ),
    (
        "Nosology, Evidence, Care & Lived Experience (Modules 7–11)",
        [
            "nosology_heterogeneity",
            "evidence_quality_replication",
            "treatment_landscape",
            "cross_cultural_demographic",
            "lived_experience_epistemic",
        ],
        False,
    ),
]


async def synthesize_core_hub(
    *,
    node: DiagnosisNode,
    run_id: str,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
    llm: LLMGateway,
    tracker: CostTracker | None = None,
    emit: Callable[[str, dict[str, Any]], None] | None = None,
) -> CoreHubReport:
    """Generate the concise Main Diagnosis Page (Executive Overview & Reference Hub) without 3-tier bloat."""
    from backend.models import CoreHubReport, KeyTakeaway

    packet = build_evidence_packet(node, papers, extractions, analysis)
    if emit:
        emit("synthesis", {"message": f"Synthesizing Executive Hub for {node.name}..."})

    dims_list = "\n".join(f'- `{mid}`: "{title}"' for mid, title in REPORT_MODULES)
    prompt = (
        "=== TASK: GENERATE EXECUTIVE OVERVIEW & REFERENCE HUB ===\n"
        "Produce the Main Diagnosis Page hub JSON with keys:\n"
        "- `overview_md`: 2–3 cohesive paragraphs (~260–340 words) with strictly verified [P-...] citations.\n"
        f"- `key_takeaways`: ALL 11 items matching these exact dimension IDs and titles:\n{dims_list}\n"
        "  Each item: {dimension_id, title, takeaway, citations: ['P-...']}.\n"
        f"- `discipline_perspectives`: 6–7 entries covering {list(DISCIPLINE_LABELS.keys())}.\n"
        "- `theory_comparisons`: 5–6 entries spanning mainstream_consensus, active_debate / heterodox_minority, "
        "and fringe_or_discredited.\n"
        "Only cite [P-...] IDs present in the VERIFIED PAPER CATALOG."
    )
    raw, model_used = await llm.complete_json(
        system=CORE_HUB_SYSTEM_PROMPT,
        cached_context=packet,
        prompt=prompt,
        schema=_RawCoreHubOutput,
        role="synthesis",
        stage="agent4_core_hub",
        max_tokens=6400,
        temperature=0.2,
        prompt_version="hub-v2",
        tracker=tracker,
    )

    by_dim: dict[str, KeyTakeaway] = {}
    for item in raw.key_takeaways:
        did = str(item.get("dimension_id") or item.get("module_id") or "").strip()
        if did in MODULE_TITLE_MAP:
            cites = [str(c).strip().strip("[]") for c in (item.get("citations") or []) if str(c).strip()]
            by_dim[did] = KeyTakeaway(
                dimension_id=did,
                title=MODULE_TITLE_MAP[did],
                takeaway=str(item.get("takeaway") or item.get("summary_takeaway") or "").strip(),
                citations=cites[:6],
            )
    ordered_takeaways = [by_dim[mid] for mid, _ in REPORT_MODULES if mid in by_dim]

    if emit:
        emit(
            "synthesis",
            {
                "takeaways_count": len(ordered_takeaways),
                "cost_usd": tracker.total_cost_usd if tracker else 0.0,
                "message": (
                    f"Executive Hub synthesized ({len(ordered_takeaways)}/11 takeaways, "
                    f"{len(raw.discipline_perspectives)} discipline interfaces, "
                    f"{len(raw.theory_comparisons)} theories)."
                ),
            },
        )

    return CoreHubReport(
        diagnosis_id=node.id,
        run_id=run_id,
        overview_md=raw.overview_md.strip(),
        key_takeaways=ordered_takeaways,
        discipline_perspectives=raw.discipline_perspectives,
        theory_comparisons=raw.theory_comparisons,
        validity_index=analysis.validity_index if analysis.validity_index is not None else 50.0,
        controversy_index=analysis.controversy_index if analysis.controversy_index is not None else 50.0,
        bps_overall=analysis.bps_overall or BPSBreakdown(bio=0.34, psycho=0.33, social=0.33),
        interdisciplinary_cohesion=analysis.citation_matrix.cross_discipline_index,
        model_used=model_used,
        prompt_version="hub-v2",
        revision_count=0,
    )


async def repair_core_hub(
    *,
    node: DiagnosisNode,
    hub: CoreHubReport,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
    audit_feedback: str,
    llm: LLMGateway,
    tracker: CostTracker | None = None,
) -> CoreHubReport:
    """Single-pass targeted repair of the Executive Core Hub based on Agent 6 feedback."""
    from backend.models import KeyTakeaway

    packet = build_evidence_packet(node, papers, extractions, analysis)
    prompt = (
        f"=== AUDIT FEEDBACK REQUIRING CORE HUB REVISION ===\n{audit_feedback}\n\n"
        f"=== EXISTING CORE HUB TO REPAIR ===\n{hub.model_dump_json()[:12000]}\n\n"
        "Fix every invalid citation ID, misattributed claim, or missing dimension takeaway flagged above. "
        "Return the complete repaired JSON {overview_md, key_takeaways, discipline_perspectives, theory_comparisons} "
        "citing strictly verified [P-...] IDs from the catalog."
    )
    raw, model_used = await llm.complete_json(
        system=CORE_HUB_SYSTEM_PROMPT,
        cached_context=packet,
        prompt=prompt,
        schema=_RawCoreHubOutput,
        role="synthesis",
        stage="agent4_hub_repair",
        max_tokens=6400,
        temperature=0.15,
        prompt_version="hub-repair-v2",
        tracker=tracker,
    )
    by_dim: dict[str, KeyTakeaway] = {}
    for item in raw.key_takeaways:
        did = str(item.get("dimension_id") or item.get("module_id") or "").strip()
        if did in MODULE_TITLE_MAP:
            cites = [str(c).strip().strip("[]") for c in (item.get("citations") or []) if str(c).strip()]
            by_dim[did] = KeyTakeaway(
                dimension_id=did,
                title=MODULE_TITLE_MAP[did],
                takeaway=str(item.get("takeaway") or item.get("summary_takeaway") or "").strip(),
                citations=cites[:6],
            )
    ordered = [by_dim[mid] for mid, _ in REPORT_MODULES if mid in by_dim] or hub.key_takeaways
    return hub.model_copy(
        update={
            "overview_md": raw.overview_md.strip() or hub.overview_md,
            "key_takeaways": ordered,
            "discipline_perspectives": raw.discipline_perspectives or hub.discipline_perspectives,
            "theory_comparisons": raw.theory_comparisons or hub.theory_comparisons,
            "revision_count": hub.revision_count + 1,
            "model_used": model_used,
        }
    )


async def synthesize_tier_report(
    *,
    node: DiagnosisNode,
    run_id: str,
    tier: ReaderLevel,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
    core_hub: CoreHubReport | None,
    based_on_main_sha256: str = "",
    llm: LLMGateway,
    tracker: CostTracker | None = None,
    emit: Callable[[str, dict[str, Any]], None] | None = None,
) -> TierReport:
    """Generate a single on-demand reading-level explanation page (Novice, Intermediate, or Expert)."""
    from backend.models import TierModuleContent, TierReport

    packet = build_evidence_packet(node, papers, extractions, analysis)
    tier_key = tier.value
    guidance = TIER_REGISTER_GUIDANCE[tier_key]

    hub_anchor = ""
    if core_hub:
        takeaway_lines = "\n".join(
            f"- {kt.dimension_id}: {kt.takeaway}" for kt in core_hub.key_takeaways
        )
        hub_anchor = (
            "\n\n=== CANONICAL MAIN HUB ANCHOR (PRESERVE ALL CAVEATS & NUMBERS) ===\n"
            f"Overview:\n{core_hub.overview_md[:1800]}\n\nKey Takeaways:\n{takeaway_lines[:2400]}"
        )

    tier_system = (
        f"You are Agent 4 (On-Demand Reading-Level Synthesis Agent) writing the standalone {tier_key.upper()} "
        "Explanation Page for Nosology Atlas.\n\n"
        f"{guidance}\n\n"
        "Core Rules:\n"
        "1. STRICT CITATION FIDELITY: Only cite paper IDs present in the VERIFIED PAPER CATALOG using [P-...] notation.\n"
        "2. QUANTITATIVE & EPISTEMIC ALIGNMENT: Match Agent 5 analytics and preserve every key uncertainty and caveat from the Main Hub.\n"
        "3. Return EVERY requested module_id in full Markdown prose (`body_md`) plus a 1-sentence `summary_takeaway` and `key_citations`."
    )

    if emit:
        emit(
            "synthesis",
            {"message": f"Synthesizing {tier_key.title()} 11-module explanation page for {node.name}..."},
        )

    async def run_tier_batch(
        label: str, mod_ids: list[str], include_exec: bool
    ) -> tuple[str, list[TierModuleContent], str]:
        mod_list = "\n".join(f'- module_id: `{mid}` | title: "{MODULE_TITLE_MAP[mid]}"' for mid in mod_ids)
        exec_note = (
            f"Also write `executive_summary_md` (2–3 paragraphs calibrated for the {tier_key.upper()} reader)."
            if include_exec
            else "Leave `executive_summary_md` as an empty string \"\"."
        )
        prompt = (
            f"=== TASK: {tier_key.upper()} TIER BATCH — {label} ===\n"
            f"{exec_note}\n"
            f"Generate ALL {len(mod_ids)} modules below calibrated strictly for the {tier_key.upper()} tier:\n"
            f"{mod_list}{hub_anchor}\n\n"
            "Return JSON matching {executive_summary_md, modules: [{module_id, title, summary_takeaway, body_md, key_citations}]}."
        )
        out, m_name = await llm.complete_json(
            system=tier_system,
            cached_context=packet,
            prompt=prompt,
            schema=_TierBatchOutput,
            role="synthesis",
            stage=f"agent4_tier_{tier_key}",
            max_tokens=6800,
            temperature=0.2,
            prompt_version=f"tier-{tier_key}-v2",
            tracker=tracker,
        )
        converted = [
            TierModuleContent(
                module_id=m.module_id,
                title=MODULE_TITLE_MAP.get(m.module_id, m.title),
                summary_takeaway=m.summary_takeaway,
                body_md=m.body_md,
                key_citations=[c.strip().strip("[]") for c in m.key_citations if c.strip()],
            )
            for m in out.modules
            if m.module_id in MODULE_TITLE_MAP
        ]
        if emit:
            emit(
                "synthesis",
                {
                    "batch": label,
                    "tier": tier_key,
                    "modules_done": len(converted),
                    "cost_usd": tracker.total_cost_usd if tracker else 0.0,
                    "message": f"Synthesized {tier_key.title()} '{label}' ({len(converted)}/{len(mod_ids)} modules).",
                },
            )
        return out.executive_summary_md.strip(), converted, m_name

    # Run batch 1 first to prime cache, then batch 2
    exec_md = ""
    mods_by_id: dict[str, TierModuleContent] = {}
    model_used = ""
    for label, mids, inc_exec in TIER_SYNTHESIS_BATCHES:
        e_txt, b_mods, m_name = await run_tier_batch(label, mids, inc_exec)
        if e_txt:
            exec_md = e_txt
        model_used = m_name
        for m in b_mods:
            mods_by_id[m.module_id] = m

    ordered = [mods_by_id[mid] for mid, _ in REPORT_MODULES if mid in mods_by_id]
    if not exec_md and core_hub:
        exec_md = core_hub.overview_md

    return TierReport(
        diagnosis_id=node.id,
        run_id=run_id,
        tier=tier,
        executive_summary_md=exec_md,
        modules=ordered,
        based_on_main_sha256=based_on_main_sha256,
        model_used=model_used,
        prompt_version=f"tier-{tier_key}-v2",
        revision_count=0,
    )


async def repair_tier_report(
    *,
    node: DiagnosisNode,
    tier_report: TierReport,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
    flagged_module_ids: list[str],
    audit_feedback: str,
    llm: LLMGateway,
    tracker: CostTracker | None = None,
) -> TierReport:
    """Single-pass targeted repair of flagged modules (or executive_summary) on a single TierReport."""
    from backend.models import TierModuleContent

    packet = build_evidence_packet(node, papers, extractions, analysis)
    tier_key = tier_report.tier.value
    target_ids = [m for m in flagged_module_ids if m in MODULE_TITLE_MAP][:4]
    fix_exec = "executive_summary" in flagged_module_ids
    if not target_ids and not fix_exec:
        return tier_report

    existing_map = {m.module_id: m for m in tier_report.modules}
    existing_subset = [existing_map[mid].model_dump() for mid in target_ids if mid in existing_map]
    mod_list = "\n".join(f'- `{mid}`: "{MODULE_TITLE_MAP[mid]}"' for mid in target_ids)

    prompt = (
        f"=== AUDIT FEEDBACK FOR {tier_key.upper()} TIER REPAIR ===\n{audit_feedback}\n\n"
        f"=== EXISTING EXECUTIVE SUMMARY ===\n{tier_report.executive_summary_md if fix_exec else '(unchanged)'}\n\n"
        f"=== EXISTING MODULES TO REPAIR ===\n{json.dumps(existing_subset, ensure_ascii=False)[:10000]}\n\n"
        f"Repair the flagged content strictly using verified [P-...] IDs from the catalog. "
        f"{'Return revised `executive_summary_md`.' if fix_exec else 'Leave `executive_summary_md` empty.'}\n"
        f"Modules to return:\n{mod_list}"
    )
    out, model_used = await llm.complete_json(
        system=f"You are Agent 4 repairing the {tier_key.upper()} Explanation Page.\n\n{TIER_REGISTER_GUIDANCE[tier_key]}",
        cached_context=packet,
        prompt=prompt,
        schema=_TierBatchOutput,
        role="synthesis",
        stage=f"agent4_tier_{tier_key}_repair",
        max_tokens=5600,
        temperature=0.15,
        prompt_version=f"tier-{tier_key}-repair-v2",
        tracker=tracker,
    )
    for m in out.modules:
        if m.module_id in MODULE_TITLE_MAP:
            existing_map[m.module_id] = TierModuleContent(
                module_id=m.module_id,
                title=MODULE_TITLE_MAP[m.module_id],
                summary_takeaway=m.summary_takeaway,
                body_md=m.body_md,
                key_citations=[c.strip().strip("[]") for c in m.key_citations if c.strip()],
            )
    ordered = [existing_map[mid] for mid, _ in REPORT_MODULES if mid in existing_map]
    return tier_report.model_copy(
        update={
            "executive_summary_md": out.executive_summary_md.strip() if (fix_exec and out.executive_summary_md.strip()) else tier_report.executive_summary_md,
            "modules": ordered,
            "revision_count": tier_report.revision_count + 1,
            "model_used": model_used,
        }
    )

