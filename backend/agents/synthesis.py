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
    DiagnosisNode,
    DiagnosisReport,
    DISCIPLINE_LABELS,
    DisciplinePerspective,
    PaperExtraction,
    PaperRecord,
    REPORT_MODULES,
    ReportModuleContent,
    TheoryComparisonRow,
    TieredSummary,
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
                "bps_overall": analysis.bps_overall.model_dump(),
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
        validity_index=analysis.validity_index,
        controversy_index=analysis.controversy_index,
        bps_overall=analysis.bps_overall,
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
