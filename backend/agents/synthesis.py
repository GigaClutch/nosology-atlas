"""Agent 4: Interdisciplinary Synthesis & Multi-Tier Narrative Agent.

Synthesizes Agent 3's paper extractions and Agent 5's deterministic bibliometrics into:
- The Executive Hub (`main.md` + `core_tables.json`) with 11 crisp takeaways, interdisciplinary
  framing/blind-spot perspectives across the 4 Broad Approaches × 17 Granular Disciplines, and
  mainstream-vs.-heterodox-vs.-fringe comparisons.
- On-demand standalone reading-level pages (`novice.md`, `intermediate.md`, `expert.md`) sharing
  a prompt-cached Evidence Packet.
"""

from __future__ import annotations

import asyncio
import json
from typing import Any, Callable

from pydantic import BaseModel, Field

from backend.llm.gateway import CostTracker, LLMGateway
from backend.models import (
    AnalysisArtifact,
    BPSBreakdown,
    CoreHubReport,
    DiagnosisNode,
    DISCIPLINE_LABELS,
    DisciplinePerspective,
    KeyTakeaway,
    PaperExtraction,
    PaperRecord,
    ReaderLevel,
    REPORT_MODULES,
    TheoryComparisonRow,
    TierModuleContent,
    TierReport,
    get_discipline_approach,
)

MODULE_TITLE_MAP = dict(REPORT_MODULES)


def _era_bucket(year: int | None) -> str:
    if not year:
        return "Unknown"
    if year < 2000:
        return "Pre-2000"
    if year < 2015:
        return "2000–2014"
    return "2015–Present"


def build_analytics_summary_dict(
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
) -> dict[str, Any]:
    """Single-source-of-truth Agent 5 analytics summary shared by Synthesis (Agent 4) and Audit (Agent 6).

    Explicitly reports deep-extracted sample sizes (`bps_denominator_n`, `bps_n_by_approach`,
    `bps_n_by_discipline`, `bps_n_by_era`) so synthesis and audit never conflate surveyed totals
    with deep-extracted BPS denominators or extrapolate trends from n < 3 eras.
    """
    paper_by_id = {p.id: p for p in papers}
    n_by_disc: dict[str, int] = {}
    n_by_app: dict[str, int] = {}
    n_by_era: dict[str, int] = {}
    for e in extractions:
        n_by_disc[e.primary_discipline] = n_by_disc.get(e.primary_discipline, 0) + 1
        app = get_discipline_approach(e.primary_discipline)
        n_by_app[app] = n_by_app.get(app, 0) + 1
        p = paper_by_id.get(e.paper_id)
        eb = _era_bucket(p.year if p else None)
        n_by_era[eb] = n_by_era.get(eb, 0) + 1

    return {
        "corpus_stats": analysis.corpus_stats,
        "approach_counts_surveyed": analysis.approach_counts,
        "discipline_counts_surveyed": analysis.discipline_counts,
        "cross_discipline_cohesion_score": analysis.citation_matrix.cross_discipline_index,
        "cross_discipline_resolved_links": analysis.citation_matrix.resolved_reference_edges,
        "approach_cohesion_score": (
            analysis.approach_matrix.cross_discipline_index if analysis.approach_matrix else None
        ),
        "isolated_disciplines": analysis.citation_matrix.isolated_disciplines,
        "self_citation_rates": analysis.citation_matrix.self_citation_rates,
        "strongest_citation_bridges": [b.model_dump() for b in analysis.citation_matrix.strongest_bridges[:5]],
        "bps_denominator_note": (
            f"All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are "
            f"computed STRICTLY over the {len(extractions)} deep-extracted papers (NOT the {len(papers)} total surveyed works). "
            f"Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3."
        ),
        "bps_denominator_n": len(extractions),
        "bps_n_by_approach": n_by_app,
        "bps_n_by_discipline": n_by_disc,
        "bps_n_by_era": n_by_era,
        "bps_overall": analysis.bps_overall.model_dump() if analysis.bps_overall else None,
        "bps_by_approach": {k: v.model_dump() for k, v in analysis.bps_by_approach.items()},
        "bps_by_discipline": {k: v.model_dump() for k, v in analysis.bps_by_discipline.items()},
        "bps_by_era": {k: v.model_dump() for k, v in analysis.bps_by_era.items()},
        "evidence_pyramid": analysis.evidence_pyramid,
        "weird_analysis": analysis.weird_analysis,
        "epistemic_distribution": analysis.epistemic_distribution,
        "validity_index": analysis.validity_index,
        "controversy_index": analysis.controversy_index,
        "literature_comorbidity_updates": analysis.comorbidity_updates[:6],
    }


def build_evidence_packet(
    node: DiagnosisNode,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
) -> str:
    """Compile a compact, information-dense packet suitable for Anthropic Prompt Caching."""
    ext_map = {e.paper_id: e for e in extractions}

    # Ensure philosophical, critical, and social-science works are always surfaced near the top
    ordered_papers = sorted(
        papers,
        key=lambda p: (
            p.id in ext_map,
            get_discipline_approach(p.primary_discipline) in ("philosophical", "social"),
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
        json.dumps(build_analytics_summary_dict(papers, extractions, analysis), ensure_ascii=False),
        "",
        "=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===",
    ]

    extracted_papers = [p for p in ordered_papers if p.id in ext_map]
    scout_papers = [
        p for p in ordered_papers
        if p.id not in ext_map and p.retrieval_track == "external_research_scout"
    ]
    other_papers = [
        p for p in ordered_papers
        if p.id not in ext_map and p.retrieval_track != "external_research_scout"
    ]
    packet_papers = extracted_papers[:48] + scout_papers[:25]
    if len(packet_papers) < 44:
        packet_papers.extend(other_papers[: 44 - len(packet_papers)])

    for p in packet_papers:
        ext = ext_map.get(p.id)
        authors_str = ", ".join(p.authors[:2]) + (" et al." if len(p.authors) > 2 else "")
        scout_tag = " | [SCOUT_LANDMARK]" if p.retrieval_track == "external_research_scout" else ""
        lines.append(
            f"[{p.id}] {authors_str} ({p.year or 'n.d.'}). \"{p.title[:130]}\" — {p.venue[:60]} "
            f"| disc={p.primary_discipline} ({get_discipline_approach(p.primary_discipline)}) | depth={p.text_depth}{scout_tag}"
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
                (f'"{q.quote[:160]}" ({q.context[:90]})' if q.context else f'"{q.quote[:160]}"')
                for q in ext.verbatim_excerpts
                if q.verified
            )[:380]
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
            limit = 420 if p.retrieval_track == "external_research_scout" else 220
            lines.append(f"  abstract: {p.abstract[:limit]}")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Decoupled Synthesis: Executive Core Hub + On-Demand Tier Pages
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
2. QUANTITATIVE HONESTY: Match the EXACT computed figures from AGENT 5 COMPUTED ANALYTICS (Validity Index, Controversy Index, BPS bio/psycho/social shares, Cross-Discipline & Cross-Approach Cohesion, WEIRD %). Note that Validity/Controversy indices are corpus-derived Agent 5 indicators.
3. EXECUTIVE HUB PURPOSE: Readers browse this page to immediately grasp the state of research, controversies, biopsychosocial balance, disciplinary interfaces, and mainstream-vs.-fringe landscape—and then click into separate Bibliography, Data Analysis, or Novice/Intermediate/Expert deep explanation pages.
4. COMPLETENESS:
   - `overview_md`: 2–3 authoritative paragraphs (~240–340 words) at a clear, accessible informed-reader level with verified [P-...] citations.
   - `key_takeaways`: ALL 11 dimensions listed in the prompt, each with `dimension_id`, `title`, a punchy 1–2 sentence `takeaway` (with verified inline [P-...] tags), and `citations` (2–5 bare paper IDs like "P-1A2B3C4D5E").
   - `discipline_perspectives`: 8–12 distinct entries spanning all 4 Broad Epistemic Approaches — Biological (`psychiatry`, `neuroscience`, `genetics`, `psychopharmacology`), Psychological (`clinical_psychology`, `cognitive_psychology`, `developmental_psychology`), Social (`epidemiology`, `public_health`, `sociology`, `anthropology`, `history_of_psychiatry`), and Philosophical & Critical (`philosophy_of_psychiatry`, `phenomenology`, `bioethics_law`, `critical_psychiatry`, `lived_experience`). Never lump distinct disciplines together; explicitly call out corpus gaps where sparse.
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
            cites = list(dict.fromkeys(str(c).strip().strip("[]") for c in (item.get("citations") or []) if str(c).strip()))
            by_dim[did] = KeyTakeaway(
                dimension_id=did,
                title=MODULE_TITLE_MAP[did],
                takeaway=str(item.get("takeaway") or item.get("summary_takeaway") or "").strip(),
                citations=cites,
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
            cites = list(dict.fromkeys(str(c).strip().strip("[]") for c in (item.get("citations") or []) if str(c).strip()))
            by_dim[did] = KeyTakeaway(
                dimension_id=did,
                title=MODULE_TITLE_MAP[did],
                takeaway=str(item.get("takeaway") or item.get("summary_takeaway") or "").strip(),
                citations=cites,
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

