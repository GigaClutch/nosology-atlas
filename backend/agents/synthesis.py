"""Agent 4: Interdisciplinary Synthesis & Multi-Tier Narrative Agent.

Synthesizes Agent 3's paper extractions and Agent 5's deterministic bibliometrics into a rich
11-module Diagnosis Dossier synchronized across three reader levels:
- Novice: warm, plain-English, jargon-free conceptual synthesis
- Intermediate: informed-reader / university / clinician-adjacent nuance
- Expert: specialist academic monograph depth with nosology, methodology, & philosophy of science

Batches generation across 3 parallel module groups + executive summary so every module gets
substantive prose across all 3 levels without truncation, and supports targeted single-module
auto-repair when triggered by Agent 6.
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
    PaperExtraction,
    PaperRecord,
    REPORT_MODULES,
    ReportModuleContent,
    TieredSummary,
)

MODULE_TITLE_MAP = dict(REPORT_MODULES)

MODULE_BATCHES: list[tuple[str, list[str]]] = [
    (
        "Core Epistemic & Historical Arc",
        [
            "validity_state_of_research",
            "controversy_fault_lines",
            "biopsychosocial_balance",
            "historical_trajectory",
        ],
    ),
    (
        "Interdisciplinary Interfaces & Fringe Comparison",
        [
            "interdisciplinary_interfaces",
            "mainstream_vs_fringe",
            "nosology_heterogeneity",
        ],
    ),
    (
        "Evidence Quality, Treatment, Culture & Lived Experience",
        [
            "evidence_quality_replication",
            "treatment_landscape",
            "cross_cultural_demographic",
            "lived_experience_epistemic",
        ],
    ),
]


class ModuleBatchOutput(BaseModel):
    modules: list[ReportModuleContent] = Field(default_factory=list)


class ExecutiveSummaryOutput(BaseModel):
    executive_summary: TieredSummary


SYNTHESIS_SYSTEM_PROMPT = """You are Agent 4 (Interdisciplinary Synthesis & Narrative Agent) for Nosology Atlas.
You write scholarly, balanced, deeply engaging meta-research reports on psychiatric diagnoses and mental health constructs.

Core Rules:
1. STRICT CITATION INTEGRITY: Only cite paper IDs that appear in the provided VERIFIED PAPER CATALOG using exact bracket notation like [P-1A2B3C4D5E]. NEVER invent or alter a paper ID.
2. QUANTITATIVE HONESTY: Whenever referencing corpus metrics, WEIRD bias %, biopsychosocial weights, or cross-discipline citation cohesion, match the EXACT numbers provided in AGENT 5 COMPUTED ANALYTICS.
3. INTERDISCIPLINARY WEIGHING: Actively compare evidence across psychiatry, clinical psychology, neuroscience/genetics, sociology/anthropology, philosophy of psychiatry, public health/epidemiology, and lived-experience/critical psychiatry. Call out where disciplines converge, clash, or fail to communicate.
4. MAINSTREAM VS. HETERODOX VS. FRINGE: Be intellectually fearless yet epistemically rigorous. Clearly separate mainstream consensus, serious heterodox minority models, and fringe/speculative/discredited claims without strawmanning OR false equivalence.
5. THREE CALIBRATED READER TIERS (required for every module, in clean Markdown):
   - `novice_md`: 2–3 crisp, jargon-free paragraphs. Plain everyday language, helpful analogies, demystifies why scientists disagree without watering down uncertainty. Include light bracket citations [P-...] for key facts.
   - `intermediate_md`: 3–4 substantive paragraphs. Informed university/allied-health depth; introduces domain concepts cleanly, contrasts competing models and study designs, cites specific papers [P-...].
   - `expert_md`: 3–5 dense specialist paragraphs. Research-monograph rigor covering DSM-5-TR/ICD-11/HiTOP/RDoC distinctions, methodological limits (heterogeneity, measurement invariance, GWAS vs. twin heritability, publication bias), philosophical framing (natural kinds, looping effects, epistemic injustice), and dense inline [P-...] citations.
6. Keep all three tiers factually consistent: never let the Novice tier sound more certain than the Expert tier."""


def build_evidence_packet(
    node: DiagnosisNode,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
) -> str:
    """Compile a compact, information-dense packet of verified papers, extractions, and Agent 5 analytics."""
    ext_map = {e.paper_id: e for e in extractions}

    # Prioritize full-text, high-citation, and diverse-discipline papers for the prompt context
    ordered_papers = sorted(
        papers,
        key=lambda p: (
            p.paper_id if hasattr(p, "paper_id") else p.id in ext_map,
            p.text_depth == "full_text",
            p.citation_count,
        ),
        reverse=True,
    )

    lines: list[str] = [
        f"=== DIAGNOSIS PROFILE ===",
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
                "literature_comorbidity_updates": analysis.comorbidity_updates[:8],
            },
            ensure_ascii=False,
        ),
        "",
        "=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (USE ONLY THESE [P-...] IDs) ===",
    ]

    for p in ordered_papers[:55]:
        ext = ext_map.get(p.id)
        authors_str = ", ".join(p.authors[:2]) + (" et al." if len(p.authors) > 2 else "")
        head = (
            f"[{p.id}] {authors_str} ({p.year or 'n.d.'}). \"{p.title}\" — {p.venue or 'Unknown venue'} "
            f"| disc={p.primary_discipline} | cites={p.citation_count} | depth={p.text_depth}"
        )
        lines.append(head)
        if ext:
            findings_txt = "; ".join(
                f"({f.dimension}, {f.strength}) {f.claim}" for f in ext.key_findings[:4]
            )
            theories_txt = "; ".join(
                f"{t.theory_name} [{t.tier.value}]: {t.summary}"
                for t in ext.fringe_or_heterodox_theories[:2]
            )
            quotes_txt = " | ".join(
                f'"{q.quote}"' for q in ext.verbatim_excerpts if q.verified
            )
            lines.append(
                f"   tier={ext.epistemic_tier.value} | design={ext.study_design} | n={ext.sample_size} "
                f"| region={ext.population_region} | bps=({ext.bps_bio:.2f}/{ext.bps_psycho:.2f}/{ext.bps_social:.2f}) "
                f"| validity={ext.validity_stance}"
            )
            if findings_txt:
                lines.append(f"   findings: {findings_txt}")
            if theories_txt:
                lines.append(f"   theories: {theories_txt}")
            if quotes_txt:
                lines.append(f"   verified_quotes: {quotes_txt}")
        elif p.abstract:
            lines.append(f"   abstract_snippet: {p.abstract[:280]}")

    return "\n".join(lines)


def _module_specific_instructions(module_ids: list[str]) -> str:
    notes: list[str] = []
    for mid in module_ids:
        title = MODULE_TITLE_MAP[mid]
        extra = ""
        if mid == "interdisciplinary_interfaces":
            extra = (
                " ALSO populate `discipline_perspectives` with 5–7 structured objects covering: "
                f"{list(DISCIPLINE_LABELS.keys())}, each with {{discipline, framing, primary_methods, blind_spots, key_citations}}."
            )
        elif mid == "mainstream_vs_fringe":
            extra = (
                " ALSO populate `theory_comparisons` with 4–7 structured objects spanning mainstream_consensus, "
                "active_debate / heterodox_minority, and fringe_or_discredited theories, each with "
                "{theory_name, tier, core_claim, evidence_status, mainstream_response, citations}."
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
    """Generate the complete 11-module, 3-reader-tier DiagnosisReport anchored to verified evidence."""
    packet = build_evidence_packet(node, papers, extractions, analysis)

    if emit:
        emit(
            "synthesis",
            {"message": f"Synthesizing 11 interdisciplinary modules across Novice, Intermediate, and Expert tiers..."},
        )

    async def run_batch(batch_label: str, mod_ids: list[str]) -> tuple[list[ReportModuleContent], str]:
        prompt = (
            f"{packet}\n\n"
            f"=== TASK: GENERATE MODULE BATCH ({batch_label}) ===\n"
            "Generate the following modules with deep, distinct `novice_md`, `intermediate_md`, and `expert_md` "
            "Markdown narratives, plus a crisp 1-sentence `summary_takeaway` and `key_citations` (list of verified [P-...] IDs without brackets, e.g. 'P-1A2B3C4D5E'):\n"
            f"{_module_specific_instructions(mod_ids)}\n\n"
            "Return JSON matching: {\"modules\": [{\"module_id\", \"title\", \"summary_takeaway\", "
            "\"novice_md\", \"intermediate_md\", \"expert_md\", \"key_citations\", "
            "\"discipline_perspectives\", \"theory_comparisons\"}]}"
        )
        out, model = await llm.complete_json(
            system=SYNTHESIS_SYSTEM_PROMPT,
            prompt=prompt,
            schema=ModuleBatchOutput,
            role="synthesis",
            stage="agent4_synthesis",
            max_tokens=7500,
            temperature=0.25,
            prompt_version="syn-v1",
            tracker=tracker,
        )
        if emit:
            emit(
                "synthesis",
                {
                    "batch": batch_label,
                    "modules_done": len(out.modules),
                    "cost_usd": tracker.total_cost_usd if tracker else 0.0,
                    "message": f"Synthesized batch '{batch_label}' ({len(out.modules)} modules).",
                },
            )
        return out.modules, model

    async def run_exec_summary() -> tuple[TieredSummary, str]:
        prompt = (
            f"{packet}\n\n"
            "=== TASK: EXECUTIVE SUMMARY ACROSS THREE READER TIERS ===\n"
            "Write a cohesive 2-paragraph executive synthesis of the current state of research, validity, "
            "controversies, biopsychosocial balance, interdisciplinary tensions, and mainstream-vs.-fringe landscape "
            "for this condition at three calibrated levels:\n"
            "- `novice`: accessible, clear, jargon-free overview\n"
            "- `intermediate`: university/informed-reader synthesis referencing key debates and metrics\n"
            "- `expert`: specialist meta-scientific overview citing exact analytics and key [P-...] papers\n"
            "Return JSON matching: {\"executive_summary\": {\"novice\": \"...\", \"intermediate\": \"...\", \"expert\": \"...\"}}"
        )
        out, model = await llm.complete_json(
            system=SYNTHESIS_SYSTEM_PROMPT,
            prompt=prompt,
            schema=ExecutiveSummaryOutput,
            role="synthesis",
            stage="agent4_exec_summary",
            max_tokens=2200,
            temperature=0.2,
            prompt_version="syn-exec-v1",
            tracker=tracker,
        )
        return out.executive_summary, model

    batch_coros = [run_batch(label, mids) for label, mids in MODULE_BATCHES]
    results = await asyncio.gather(*batch_coros, run_exec_summary())

    exec_summary, model_used = results[-1]
    modules_by_id: dict[str, ReportModuleContent] = {}
    for batch_mods, m_name in results[:-1]:
        model_used = m_name
        for mod in batch_mods:
            modules_by_id[mod.module_id] = mod

    # Ensure deterministic canonical ordering across all 11 modules
    ordered_modules: list[ReportModuleContent] = []
    for mod_id, title in REPORT_MODULES:
        if mod_id in modules_by_id:
            mod = modules_by_id[mod_id]
            mod.title = title
            ordered_modules.append(mod)

    return DiagnosisReport(
        diagnosis_id=node.id,
        run_id=run_id,
        executive_summary=exec_summary,
        validity_index=analysis.validity_index,
        controversy_index=analysis.controversy_index,
        bps_overall=analysis.bps_overall,
        interdisciplinary_cohesion=analysis.citation_matrix.cross_discipline_index,
        modules=ordered_modules,
        model_used=model_used,
        prompt_version="syn-v1",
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
    target_ids = [m for m in flagged_module_ids if m in MODULE_TITLE_MAP][:4]
    if not target_ids:
        return report

    packet = build_evidence_packet(node, papers, extractions, analysis)
    existing_map = {m.module_id: m for m in report.modules}
    existing_subset = [existing_map[mid].model_dump() for mid in target_ids if mid in existing_map]

    prompt = (
        f"{packet}\n\n"
        f"=== AUDIT FEEDBACK REQUIRING TARGETED REVISION ===\n{audit_feedback}\n\n"
        f"=== EXISTING MODULES TO REPAIR ===\n{json.dumps(existing_subset, ensure_ascii=False)[:14000]}\n\n"
        "Revise ONLY the listed modules to fix every invalid citation, overstated claim, or tier inconsistency "
        "flagged above. Keep all 3 reader levels rich and strictly grounded in verified [P-...] IDs.\n"
        f"{_module_specific_instructions(target_ids)}\n"
        "Return JSON matching: {\"modules\": [...]}"
    )

    repaired_batch, model_used = await llm.complete_json(
        system=SYNTHESIS_SYSTEM_PROMPT,
        prompt=prompt,
        schema=ModuleBatchOutput,
        role="synthesis",
        stage="agent4_audit_repair",
        max_tokens=6500,
        temperature=0.15,
        prompt_version="syn-repair-v1",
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
