"""Agent 5: Data Analysis & Bibliometrics Agent.

Performs strictly deterministic Python & NetworkX analysis over the verified OpenAlex/Europe PMC
catalog, reference graph, and Agent 3 extractions — never hallucinating statistics.

Produces:
- Multi-decade publication trajectory (global OpenAlex curve + catalog disciplinary mix)
- Empirical Cross-Discipline Citation Matrix & Interdisciplinary Cohesion Score
- Biopsychosocial balance (overall, by discipline, and by historical era)
- Study-design evidence pyramid & sample size statistics
- Geographic / WEIRD research bias index
- Deterministic Validity & Controversy indices
- Literature-verified comorbidity edge updates persisted back into the Atlas graph
"""

from __future__ import annotations

import math
import statistics
from collections import Counter, defaultdict
from typing import Any, Callable

from backend.agents.nosology import make_edge_id
from backend.db import AtlasDB
from backend.models import (
    AnalysisArtifact,
    BPSBreakdown,
    CitationBridge,
    CitationMatrixData,
    ComorbidityEdge,
    DecadePoint,
    DiagnosisNode,
    Discipline,
    PaperExtraction,
    PaperRecord,
    RelationshipType,
    ResearchDepthBreakdown,
)
from backend.sources.openalex import OpenAlexClient

# Standard WEIRD ISO-2 country set (Henrich et al.: Western, Educated, Industrialized, Rich, Democratic)
WEIRD_COUNTRIES: set[str] = {
    "US", "CA", "GB", "IE", "AU", "NZ",
    "DE", "FR", "NL", "BE", "LU", "CH", "AT",
    "SE", "NO", "DK", "FI", "IS",
    "ES", "PT", "IT", "GR", "IL",
}

REGION_BY_COUNTRY: dict[str, str] = {
    "US": "North America", "CA": "North America",
    "GB": "Western & Northern Europe", "IE": "Western & Northern Europe",
    "DE": "Western & Northern Europe", "FR": "Western & Northern Europe",
    "NL": "Western & Northern Europe", "BE": "Western & Northern Europe",
    "CH": "Western & Northern Europe", "AT": "Western & Northern Europe",
    "SE": "Western & Northern Europe", "NO": "Western & Northern Europe",
    "DK": "Western & Northern Europe", "FI": "Western & Northern Europe",
    "ES": "Southern & Eastern Europe", "IT": "Southern & Eastern Europe",
    "PT": "Southern & Eastern Europe", "PL": "Southern & Eastern Europe",
    "GR": "Southern & Eastern Europe", "CZ": "Southern & Eastern Europe",
    "AU": "Oceania", "NZ": "Oceania",
    "CN": "East & Southeast Asia", "JP": "East & Southeast Asia",
    "KR": "East & Southeast Asia", "TW": "East & Southeast Asia",
    "SG": "East & Southeast Asia", "HK": "East & Southeast Asia",
    "IN": "South Asia", "PK": "South Asia", "BD": "South Asia",
    "BR": "Latin America", "MX": "Latin America", "AR": "Latin America",
    "CL": "Latin America", "CO": "Latin America",
    "ZA": "Sub-Saharan Africa", "NG": "Sub-Saharan Africa", "KE": "Sub-Saharan Africa",
    "IL": "Middle East & North Africa", "TR": "Middle East & North Africa",
    "IR": "Middle East & North Africa", "SA": "Middle East & North Africa",
    "EG": "Middle East & North Africa",
}


def compute_research_depth(
    *,
    papers_scanned: int,
    papers_deep_extracted: int,
    full_text_count: int,
    discipline_counts: dict[str, int],
    resolved_reference_edges: int,
    has_global_timeline: bool,
    is_audited: bool,
) -> ResearchDepthBreakdown:
    """Deterministic 0-100 Research Depth Score expressing breadth, depth, and verification rigor."""
    corpus_scale_pts = round(30.0 * min(1.0, math.log1p(max(0, papers_scanned)) / math.log1p(300)), 1)
    deep_extraction_pts = round(20.0 * min(1.0, max(0, papers_deep_extracted) / 40.0), 1)
    full_text_pts = round(15.0 * min(1.0, max(0, full_text_count) / 15.0), 1)

    disc_values = [discipline_counts.get(d.value, 0) for d in Discipline]
    disciplines_covered = sum(1 for c in disc_values if c >= 1)
    disciplines_well_covered = sum(1 for c in disc_values if c >= 5)
    disc_credit = sum(1.0 if c >= 5 else (0.45 if c >= 1 else 0.0) for c in disc_values)
    disciplinary_breadth_pts = round(15.0 * (disc_credit / len(Discipline)), 1)

    citation_graph_pts = round(
        10.0 * min(1.0, math.log1p(max(0, resolved_reference_edges)) / math.log1p(1200)), 1
    )
    context_audit_pts = round((5.0 if has_global_timeline else 0.0) + (5.0 if is_audited else 0.0), 1)

    total = round(
        min(
            100.0,
            max(
                0.0,
                corpus_scale_pts
                + deep_extraction_pts
                + full_text_pts
                + disciplinary_breadth_pts
                + citation_graph_pts
                + context_audit_pts,
            ),
        ),
        1,
    )
    if total >= 85.0:
        tier = "Comprehensive"
    elif total >= 70.0:
        tier = "Substantial"
    elif total >= 50.0:
        tier = "Moderate"
    elif total >= 30.0:
        tier = "Foundational"
    else:
        tier = "Preliminary"

    return ResearchDepthBreakdown(
        score=total,
        tier=tier,  # type: ignore[arg-type]
        corpus_scale_pts=corpus_scale_pts,
        deep_extraction_pts=deep_extraction_pts,
        full_text_pts=full_text_pts,
        disciplinary_breadth_pts=disciplinary_breadth_pts,
        citation_graph_pts=citation_graph_pts,
        context_audit_pts=context_audit_pts,
        papers_scanned=papers_scanned,
        papers_deep_extracted=papers_deep_extracted,
        full_text_count=full_text_count,
        disciplines_covered=disciplines_covered,
        disciplines_well_covered=disciplines_well_covered,
        resolved_reference_edges=resolved_reference_edges,
        has_global_timeline=has_global_timeline,
        is_audited=is_audited,
    )


def _decade_label(year: int) -> str:
    if year < 1970:
        return "Pre-1970"
    dec = (year // 10) * 10
    return f"{dec}s"


def _era_label(year: int | None) -> str:
    if year is None:
        return "Unknown"
    if year < 2000:
        return "Pre-2000"
    if year < 2015:
        return "2000–2014"
    return "2015–Present"


def _avg_bps(items: list[PaperExtraction]) -> BPSBreakdown:
    if not items:
        return BPSBreakdown(bio=0.34, psycho=0.33, social=0.33)
    b = sum(e.bps_bio for e in items) / len(items)
    p = sum(e.bps_psycho for e in items) / len(items)
    s = sum(e.bps_social for e in items) / len(items)
    tot = b + p + s
    if tot <= 0:
        return BPSBreakdown(bio=0.34, psycho=0.33, social=0.33)
    b_n = round(b / tot, 3)
    p_n = round(p / tot, 3)
    s_n = round(max(0.0, 1.0 - b_n - p_n), 3)
    return BPSBreakdown(bio=b_n, psycho=p_n, social=s_n)


def _match_diagnosis_name(raw_name: str, all_nodes: list[DiagnosisNode], self_id: str) -> DiagnosisNode | None:
    cleaned = raw_name.strip().lower()
    if len(cleaned) < 3:
        return None
    for n in all_nodes:
        if n.id == self_id:
            continue
        candidates = [n.name.lower(), n.short_name.lower(), *(a.lower() for a in n.aliases)]
        for cand in candidates:
            if not cand or len(cand) < 3:
                continue
            if cleaned == cand or (len(cand) >= 5 and (cleaned in cand or cand in cleaned)):
                return n
    return None


async def compute_bibliometric_analysis(
    *,
    node: DiagnosisNode,
    run_id: str,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    global_year_histogram: dict[int, int] | None = None,
    db: AtlasDB | None = None,
    openalex: OpenAlexClient | None = None,
    epmc: Any = None,
    is_audited: bool = False,
    emit: Callable[[str, dict[str, Any]], None] | None = None,
) -> AnalysisArtifact:
    """Compute all deterministic bibliometric, interdisciplinary, WEIRD, Research Depth, and comorbidity analytics."""
    if emit:
        emit("analysis", {"message": "Computing bibliometrics, citation matrix, and WEIRD distribution..."})

    paper_by_id = {p.id: p for p in papers}
    ext_by_id = {e.paper_id: e for e in extractions}
    oa_to_disc: dict[str, str] = {}
    for p in papers:
        if p.openalex_id:
            oa_to_disc[p.openalex_id] = p.primary_discipline
        if p.pmid:
            oa_to_disc[f"PMID:{p.pmid}"] = p.primary_discipline

    # 1. Corpus summary stats
    years = [p.year for p in papers if p.year]
    citations = [p.citation_count for p in papers]
    samples = [e.sample_size for e in extractions if e.sample_size and e.sample_size > 0]
    full_text_count = sum(1 for p in papers if p.text_depth == "full_text")
    abstract_only_count = sum(1 for p in papers if p.text_depth == "abstract_only")

    corpus_stats: dict[str, Any] = {
        "total_papers": len(papers),
        "extracted_papers": len(extractions),
        "full_text_count": full_text_count,
        "abstract_only_count": abstract_only_count,
        "full_text_pct": round((full_text_count / len(papers)) * 100, 1) if papers else 0.0,
        "total_citations": sum(citations),
        "median_citations": round(statistics.median(citations), 1) if citations else 0.0,
        "median_sample_size": int(statistics.median(samples)) if samples else None,
        "empirical_with_sample_n": len(samples),
        "year_min": min(years) if years else None,
        "year_max": max(years) if years else None,
    }

    # 2. Multi-decade publication trajectory (OpenAlex/PubMed global + catalog discipline split)
    decade_order = ["Pre-1970", "1970s", "1980s", "1990s", "2000s", "2010s", "2020s"]
    global_by_dec: Counter[str] = Counter()
    for yr, cnt in (global_year_histogram or {}).items():
        global_by_dec[_decade_label(yr)] += cnt

    cat_by_dec_disc: dict[str, Counter[str]] = defaultdict(Counter)
    for p in papers:
        if p.year:
            cat_by_dec_disc[_decade_label(p.year)][p.primary_discipline] += 1

    publication_timeline: list[DecadePoint] = []
    for dec in decade_order:
        tot = global_by_dec.get(dec, sum(cat_by_dec_disc[dec].values()))
        if tot > 0 or cat_by_dec_disc[dec]:
            publication_timeline.append(
                DecadePoint(
                    decade=dec,
                    total=tot,
                    by_discipline=dict(cat_by_dec_disc[dec]),
                )
            )
    has_global_timeline = (len(global_by_dec) >= 3) or (len(publication_timeline) >= 4)

    # 3. Discipline distribution
    disc_order = [d.value for d in Discipline]
    discipline_counts = {d: 0 for d in disc_order}
    for p in papers:
        discipline_counts[p.primary_discipline] = discipline_counts.get(p.primary_discipline, 0) + 1

    # 4. Empirical Cross-Discipline Citation Matrix (stratified round-robin reference resolution across all 7 disciplines!)
    oa_refs_by_disc: dict[str, list[str]] = defaultdict(list)
    pmid_refs_by_disc: dict[str, list[str]] = defaultdict(list)
    for p in papers:
        for ref_id in p.referenced_work_ids[:15]:
            if ref_id in oa_to_disc:
                continue
            if ref_id.startswith("PMID:"):
                pmid_refs_by_disc[p.primary_discipline].append(ref_id)
            else:
                oa_refs_by_disc[p.primary_discipline].append(ref_id)

    def _round_robin_ids(buckets: dict[str, list[str]], cap: int) -> list[str]:
        out: list[str] = []
        seen: set[str] = set()
        queues = [list(buckets.get(d, [])) for d in disc_order if buckets.get(d)]
        idx = 0
        while queues and len(out) < cap:
            q = queues[idx % len(queues)]
            if not q:
                queues.pop(idx % len(queues))
                continue
            val = q.pop(0)
            if val not in seen:
                seen.add(val)
                out.append(val)
            idx += 1
        return out

    oa_ref_ids = _round_robin_ids(oa_refs_by_disc, 650)
    pmid_ref_ids = _round_robin_ids(pmid_refs_by_disc, 180)

    if openalex is not None and oa_ref_ids:
        if emit:
            emit(
                "analysis",
                {
                    "message": f"Resolving {len(oa_ref_ids)} OpenAlex cited references across all 7 disciplines..."
                },
            )
        resolved = await openalex.resolve_work_disciplines(oa_ref_ids, max_ids=650)
        oa_to_disc.update(resolved)

    if epmc is not None and pmid_ref_ids and hasattr(epmc, "resolve_pmid_disciplines"):
        if emit:
            emit(
                "analysis",
                {
                    "message": f"Resolving {len(pmid_ref_ids)} PubMed cited references for empirical cross-discipline matrix..."
                },
            )
        resolved_pmids = await epmc.resolve_pmid_disciplines(pmid_ref_ids, max_ids=180)
        oa_to_disc.update(resolved_pmids)

    # Zero-cap Europe PMC /references enrichment whenever OpenAlex resolved fewer than 450 edges
    pre_resolved = sum(
        1 for p in papers for rid in p.referenced_work_ids if rid in oa_to_disc
    )
    if pre_resolved < 450 and epmc is not None and hasattr(epmc, "resolve_epmc_references_for_papers"):
        if emit:
            emit(
                "analysis",
                {"message": "Enriching cross-discipline citation matrix via Europe PMC reference lists..."},
            )
        epmc_disc_map = await epmc.resolve_epmc_references_for_papers(
            papers, max_papers=48, refs_per_paper=30
        )
        oa_to_disc.update(epmc_disc_map)

    disc_idx = {d: i for i, d in enumerate(disc_order)}
    n_disc = len(disc_order)
    raw_mat = [[0 for _ in range(n_disc)] for _ in range(n_disc)]
    resolved_edges = 0

    for p in papers:
        src_i = disc_idx.get(p.primary_discipline)
        if src_i is None:
            continue
        for ref_id in p.referenced_work_ids:
            if (p.openalex_id and ref_id == p.openalex_id) or (p.pmid and ref_id == f"PMID:{p.pmid}"):
                continue
            tgt_disc = oa_to_disc.get(ref_id)
            if tgt_disc and tgt_disc in disc_idx:
                raw_mat[src_i][disc_idx[tgt_disc]] += 1
                resolved_edges += 1

    # Fallback co-discipline proxy ONLY if zero reference links resolved
    matrix_note = "Empirical cross-discipline citation proportions computed from verified PubMed / OpenAlex reference lists."
    if resolved_edges == 0 and extractions:
        matrix_note = (
            "Computed from paper primary-to-secondary disciplinary co-assignment "
            "(no OpenAlex reference links resolved in this run)."
        )
        for ext in extractions:
            src_i = disc_idx.get(ext.primary_discipline)
            if src_i is None:
                continue
            raw_mat[src_i][src_i] += 1
            for sec in ext.secondary_disciplines:
                if sec in disc_idx:
                    raw_mat[src_i][disc_idx[sec]] += 1
                    resolved_edges += 1

    norm_mat: list[list[float]] = []
    self_rates: dict[str, float] = {}
    bridges: list[CitationBridge] = []
    total_cross = 0
    total_all = 0

    for i, d_src in enumerate(disc_order):
        row_sum = sum(raw_mat[i])
        if row_sum > 0:
            row_norm = [round(v / row_sum, 3) for v in raw_mat[i]]
            self_rates[d_src] = row_norm[i]
            total_all += row_sum
            total_cross += row_sum - raw_mat[i][i]
            for j, d_tgt in enumerate(disc_order):
                if i != j and raw_mat[i][j] > 0:
                    bridges.append(
                        CitationBridge(
                            source_discipline=d_src,
                            target_discipline=d_tgt,
                            citation_share=row_norm[j],
                            count=raw_mat[i][j],
                        )
                    )
        else:
            row_norm = [0.0 for _ in range(n_disc)]
        norm_mat.append(row_norm)

    cross_index = round((total_cross / total_all) * 100.0, 1) if total_all > 0 else 0.0
    isolated = [d for d, rate in self_rates.items() if rate >= 0.72]
    bridges.sort(key=lambda b: (-b.count, -b.citation_share))

    citation_matrix = CitationMatrixData(
        disciplines=disc_order,
        matrix=norm_mat,
        raw_counts=raw_mat,
        self_citation_rates=self_rates,
        cross_discipline_index=cross_index,
        isolated_disciplines=isolated,
        strongest_bridges=bridges[:8],
        resolved_reference_edges=resolved_edges,
        note=matrix_note,
    )

    # 5. Biopsychosocial breakdown (overall, by discipline, by era) + BPS Framing Divergence
    bps_overall = _avg_bps(extractions)
    by_disc_groups: dict[str, list[PaperExtraction]] = defaultdict(list)
    by_era_groups: dict[str, list[PaperExtraction]] = defaultdict(list)
    for ext in extractions:
        by_disc_groups[ext.primary_discipline].append(ext)
        p = paper_by_id.get(ext.paper_id)
        by_era_groups[_era_label(p.year if p else None)].append(ext)

    bps_by_discipline = {d: _avg_bps(items) for d, items in by_disc_groups.items() if items}
    bps_by_era = {
        era: _avg_bps(by_era_groups[era])
        for era in ("Pre-2000", "2000–2014", "2015–Present")
        if by_era_groups.get(era)
    }

    if len(bps_by_discipline) >= 2:
        bio_sd = statistics.pstdev([v.bio for v in bps_by_discipline.values()])
        psy_sd = statistics.pstdev([v.psycho for v in bps_by_discipline.values()])
        soc_sd = statistics.pstdev([v.social for v in bps_by_discipline.values()])
        mean_sd = (bio_sd + psy_sd + soc_sd) / 3.0
        # Normalize theoretical max (~0.33 average SD across simplex) onto 0..100 scale
        corpus_stats["bps_framing_divergence"] = round(min(100.0, mean_sd * 300.0), 1)
    else:
        corpus_stats["bps_framing_divergence"] = 0.0

    # 6. Evidence pyramid (across ALL scanned papers using deep extraction design where available) & epistemic tiers
    def _canonical_design(raw: str) -> str:
        s = raw.strip().lower().replace("-", "_").replace(" ", "_")
        if "meta_anal" in s or "umbrella" in s:
            return "meta_analysis"
        if "systematic" in s or "scoping" in s or "cochrane" in s:
            return "systematic_review"
        if "rct" in s or "random" in s or "clinical_trial" in s:
            return "rct"
        if "gwas" in s or "genet" in s or "genom" in s or "mendelian" in s or "twin" in s:
            return "genetics_gwas"
        if "neuroimag" in s or "mri" in s or "eeg" in s or "pet" in s or "neurobio" in s:
            return "neuroimaging"
        if "cohort" in s or "epidemiol" in s or "longitudinal" in s or "survey" in s or "cross_sectional" in s:
            return "epidemiological_cohort"
        if "qualitat" in s or "ethnograph" in s or "interview" in s or "phenomenolog" in s:
            return "qualitative"
        if "philosoph" in s or "concept" in s or "epistem" in s or "theoret" in s:
            return "philosophical_conceptual"
        if "histor" in s:
            return "historical"
        if "guideline" in s or "consensus" in s or "delphi" in s:
            return "clinical_guideline"
        return "review_or_commentary"

    pyramid_counter: Counter[str] = Counter()
    for p in papers:
        ext = ext_by_id.get(p.id)
        if ext is not None:
            pyramid_counter[_canonical_design(ext.study_design)] += 1
        else:
            pyramid_counter[_canonical_design(p.study_type_hint or "review_or_commentary")] += 1
    evidence_pyramid = dict(pyramid_counter)

    if extractions:
        epistemic_distribution = dict(Counter(e.epistemic_tier.value for e in extractions))
        corpus_stats["extracted_evidence_pyramid"] = dict(
            Counter(_canonical_design(e.study_design) for e in extractions)
        )
    else:
        epistemic_distribution = {}

    # 7. Geographic / WEIRD bias analysis
    weird_papers = 0
    non_weird_papers = 0
    unknown_geo_papers = 0
    region_counts: Counter[str] = Counter()
    country_counts: Counter[str] = Counter()

    for p in papers:
        if not p.author_countries:
            unknown_geo_papers += 1
            continue
        first_cc = p.author_countries[0]
        country_counts[first_cc] += 1
        region = REGION_BY_COUNTRY.get(first_cc, "Other / Multi-region")
        region_counts[region] += 1
        if first_cc in WEIRD_COUNTRIES:
            weird_papers += 1
        else:
            non_weird_papers += 1

    known_geo = weird_papers + non_weird_papers
    weird_analysis = {
        "weird_pct": round((weird_papers / known_geo) * 100.0, 1) if known_geo else 0.0,
        "non_weird_pct": round((non_weird_papers / known_geo) * 100.0, 1) if known_geo else 0.0,
        "unknown_geo_count": unknown_geo_papers,
        "known_geo_count": known_geo,
        "by_region": dict(region_counts.most_common()),
        "top_countries": [{"country": cc, "count": cnt} for cc, cnt in country_counts.most_common(10)],
    }

    # 8. Deterministic Validity Index & Controversy Index (0..100)
    stance_weights = {"supportive": 85.0, "mixed_critical": 52.0, "skeptical": 18.0}
    addressed = [stance_weights[e.validity_stance] for e in extractions if e.validity_stance in stance_weights]
    raw_validity = statistics.mean(addressed) if addressed else 55.0
    if node.status.value == "historical":
        raw_validity = min(raw_validity, 35.0)
    validity_index = round(max(5.0, min(95.0, raw_validity)), 1)

    if extractions:
        contested_share = sum(
            1
            for e in extractions
            if e.epistemic_tier.value in ("active_debate", "heterodox_minority", "fringe_or_discredited")
            or e.validity_stance in ("mixed_critical", "skeptical")
            or len(e.controversy_themes) >= 2
        ) / len(extractions)
        fringe_bonus = min(15.0, sum(len(e.fringe_or_heterodox_theories) for e in extractions) * 1.5)
        controversy_index = round(max(10.0, min(95.0, contested_share * 85.0 + fringe_bonus)), 1)
    else:
        controversy_index = 50.0

    # 9. Transparent Research Depth Score (0..100)
    research_depth = compute_research_depth(
        papers_scanned=len(papers),
        papers_deep_extracted=len(extractions),
        full_text_count=full_text_count,
        discipline_counts=discipline_counts,
        resolved_reference_edges=resolved_edges,
        has_global_timeline=has_global_timeline,
        is_audited=is_audited,
    )

    # 10. Literature-backed comorbidity updates into AtlasDB
    comorbidity_updates: list[dict[str, Any]] = []
    if db is not None and extractions:
        all_nodes = db.list_diagnoses()
        grouped: dict[str, dict[str, Any]] = {}
        for ext in extractions:
            for cm in ext.comorbidity_mentions:
                matched = _match_diagnosis_name(cm.condition_name, all_nodes, node.id)
                if not matched:
                    continue
                bucket = grouped.setdefault(
                    matched.id,
                    {
                        "target_id": matched.id,
                        "target_name": matched.name,
                        "odds_ratios": [],
                        "co_pcts": [],
                        "paper_ids": [],
                        "notes": [],
                    },
                )
                if cm.odds_ratio and cm.odds_ratio > 0:
                    bucket["odds_ratios"].append(cm.odds_ratio)
                if cm.co_occurrence_pct and 0 < cm.co_occurrence_pct <= 100:
                    bucket["co_pcts"].append(cm.co_occurrence_pct)
                if ext.paper_id not in bucket["paper_ids"]:
                    bucket["paper_ids"].append(ext.paper_id)
                if cm.note:
                    bucket["notes"].append(cm.note)

        edges_to_upsert: list[ComorbidityEdge] = []
        for tgt_id, info in grouped.items():
            med_or = round(statistics.median(info["odds_ratios"]), 2) if info["odds_ratios"] else None
            med_pct = round(statistics.median(info["co_pcts"]), 1) if info["co_pcts"] else None
            if med_or is not None:
                likelihood = round(min(0.95, max(0.35, 0.35 + 0.25 * math.log1p(med_or))), 2)
            elif med_pct is not None:
                likelihood = round(min(0.95, max(0.35, 0.35 + (med_pct / 100.0) * 0.6)), 2)
            else:
                likelihood = round(min(0.85, 0.48 + 0.08 * len(info["paper_ids"])), 2)

            edge = ComorbidityEdge(
                id=make_edge_id(node.id, tgt_id, RelationshipType.COMORBID_WITH.value),
                source_id=node.id,
                target_id=tgt_id,
                relationship_type=RelationshipType.COMORBID_WITH,
                likelihood_score=likelihood,
                odds_ratio=med_or,
                co_occurrence_pct=med_pct,
                directionality="bidirectional",
                description=info["notes"][0][:260] if info["notes"] else "Literature-extracted comorbidity.",
                evidence_source="literature_verified",
                supporting_paper_ids=info["paper_ids"][:8],
            )
            edges_to_upsert.append(edge)
            comorbidity_updates.append(
                {
                    "target_id": tgt_id,
                    "target_name": info["target_name"],
                    "odds_ratio": med_or,
                    "co_occurrence_pct": med_pct,
                    "likelihood_score": likelihood,
                    "supporting_paper_count": len(info["paper_ids"]),
                    "supporting_paper_ids": info["paper_ids"][:8],
                }
            )

        if edges_to_upsert:
            db.upsert_edges_bulk(edges_to_upsert)
            db.recompute_graph_metrics()

    if emit:
        emit(
            "analysis",
            {
                "cross_discipline_index": cross_index,
                "weird_pct": weird_analysis["weird_pct"],
                "validity_index": validity_index,
                "controversy_index": controversy_index,
                "research_depth_score": research_depth.score,
                "research_depth_tier": research_depth.tier,
                "comorbidity_updates": len(comorbidity_updates),
                "message": (
                    f"Bibliometric analysis complete: Research Depth {research_depth.score}/100 ({research_depth.tier}), "
                    f"cohesion {cross_index}/100, WEIRD {weird_analysis['weird_pct']}%, "
                    f"{len(comorbidity_updates)} verified comorbidity links."
                ),
            },
        )

    return AnalysisArtifact(
        diagnosis_id=node.id,
        run_id=run_id,
        corpus_stats=corpus_stats,
        publication_timeline=publication_timeline,
        discipline_counts=discipline_counts,
        citation_matrix=citation_matrix,
        bps_overall=bps_overall,
        bps_by_discipline=bps_by_discipline,
        bps_by_era=bps_by_era,
        evidence_pyramid=evidence_pyramid,
        weird_analysis=weird_analysis,
        epistemic_distribution=epistemic_distribution,
        validity_index=validity_index,
        controversy_index=controversy_index,
        research_depth=research_depth,
        comorbidity_updates=comorbidity_updates,
    )
