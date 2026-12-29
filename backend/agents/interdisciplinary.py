"""Atlas-Wide Interdisciplinary Meta-Research Aggregator.

Computes deterministic cross-disciplinary bibliometrics across ALL 100 conditions from an
explicit philosophy-of-science 'outside view' — exposing invisible disciplinary boundaries,
one-way citation walls (asymmetric citation flows), biopsychosocial framing divergence,
WEIRD institutional bias, and cross-field blind spots.
"""

from __future__ import annotations

import statistics
from collections import defaultdict
from typing import Any

from backend.agents.analysis import compute_research_depth
from backend.db import AtlasDB
from backend.models import DISCIPLINE_LABELS, Discipline, utc_now_iso
from backend.storage.dossier_store import DossierStore

DISC_ORDER: list[str] = [d.value for d in Discipline]
N_DISC = len(DISC_ORDER)


def _normalize_matrix(raw_mat: list[list[int]]) -> dict[str, Any]:
    norm_mat: list[list[float]] = []
    self_rates: dict[str, float] = {}
    row_totals: dict[str, int] = {}
    col_totals = [0 for _ in range(N_DISC)]
    total_all = 0
    total_cross = 0

    for i, d_src in enumerate(DISC_ORDER):
        rsum = sum(raw_mat[i])
        row_totals[d_src] = rsum
        for j in range(N_DISC):
            col_totals[j] += raw_mat[i][j]
        if rsum > 0:
            row_norm = [round(v / rsum, 4) for v in raw_mat[i]]
            self_rates[d_src] = round(row_norm[i] * 100.0, 1)
            total_all += rsum
            total_cross += rsum - raw_mat[i][i]
        else:
            row_norm = [0.0 for _ in range(N_DISC)]
        norm_mat.append(row_norm)

    cohesion = round((total_cross / total_all) * 100.0, 1) if total_all > 0 else 0.0
    silo_index = round(100.0 - cohesion, 1) if total_all > 0 else 0.0
    return {
        "disciplines": DISC_ORDER,
        "matrix": norm_mat,
        "raw_counts": raw_mat,
        "row_totals": row_totals,
        "col_totals": {DISC_ORDER[j]: col_totals[j] for j in range(N_DISC)},
        "self_citation_rates": self_rates,
        "cohesion": cohesion,
        "silo_index": silo_index,
        "total_edges": total_all,
    }


def _empty_raw() -> list[list[int]]:
    return [[0 for _ in range(N_DISC)] for _ in range(N_DISC)]


def _add_raw(acc: list[list[int]], src: list[list[int]]) -> None:
    for i in range(min(N_DISC, len(src))):
        for j in range(min(N_DISC, len(src[i]))):
            acc[i][j] += int(src[i][j] or 0)


def compute_interdisciplinary_atlas(db: AtlasDB, store: DossierStore) -> dict[str, Any]:
    """Build the complete Atlas-Wide Interdisciplinary Observatory payload across all conditions."""
    diagnoses = db.list_diagnoses()

    global_raw = _empty_raw()
    cluster_raws: dict[str, list[list[int]]] = defaultdict(_empty_raw)
    status_raws: dict[str, list[list[int]]] = defaultdict(_empty_raw)

    # Track per-pair condition examples for asymmetric boundaries
    pair_cond_examples: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)

    # Track per-discipline aggregate profiles
    disc_paper_totals: dict[str, int] = {d: 0 for d in DISC_ORDER}
    disc_bps_samples: dict[str, list[tuple[float, float, float]]] = defaultdict(list)
    disc_presence_by_cond: dict[str, list[tuple[int, str, str]]] = defaultdict(list)

    total_papers_scanned = 0
    total_papers_extracted = 0
    total_full_texts = 0
    total_audited_hubs = 0
    weird_values: list[float] = []
    depth_scores: list[float] = []
    cohesion_values: list[float] = []
    divergence_values: list[float] = []
    cluster_weird: dict[str, list[float]] = defaultdict(list)
    cluster_cohesion: dict[str, list[float]] = defaultdict(list)
    cluster_depth: dict[str, list[float]] = defaultdict(list)

    conditions_epistemic_map: list[dict[str, Any]] = []

    for node in diagnoses:
        slug = node.id
        manifest = store.read_manifest(slug)
        an_res = store.read_analysis(slug)
        hub_res = store.read_core_hub(slug)
        analysis = an_res[0] if an_res else None

        is_audited = bool(
            manifest and manifest.research_level in ("core_hub", "complete_with_tiers")
        )
        if is_audited:
            total_audited_hubs += 1

        paper_count = (
            int(analysis.corpus_stats.get("total_papers") or 0)
            if analysis
            else (manifest.paper_count if manifest else 0)
        )
        extracted_count = (
            int(analysis.corpus_stats.get("extracted_papers") or 0)
            if analysis
            else (manifest.extracted_count if manifest else 0)
        )
        full_text_count = (
            int(analysis.corpus_stats.get("full_text_count") or 0)
            if analysis
            else (manifest.full_text_count if manifest else 0)
        )
        total_papers_scanned += paper_count
        total_papers_extracted += extracted_count
        total_full_texts += full_text_count

        disc_counts = (
            {d: int(analysis.discipline_counts.get(d, 0)) for d in DISC_ORDER}
            if analysis
            else {d: 0 for d in DISC_ORDER}
        )
        for d in DISC_ORDER:
            disc_paper_totals[d] += disc_counts[d]
            disc_presence_by_cond[d].append((disc_counts[d], slug, node.short_name))

        cohesion: float | None = None
        resolved_edges = 0
        weird_pct: float | None = None
        bps_bio: float | None = node.bps_bio if extracted_count > 0 else None
        bps_psycho: float | None = node.bps_psycho if extracted_count > 0 else None
        bps_social: float | None = node.bps_social if extracted_count > 0 else None
        framing_divergence: float = 0.0
        rd_score: float | None = None
        rd_tier: str = ""
        validity_idx: float | None = node.validity_index if extracted_count > 0 else None
        controversy_idx: float | None = node.controversy_index if extracted_count > 0 else None

        if analysis is not None:
            cm = analysis.citation_matrix
            if cm.disciplines == DISC_ORDER and cm.raw_counts:
                _add_raw(global_raw, cm.raw_counts)
                _add_raw(cluster_raws[node.cluster.value], cm.raw_counts)
                _add_raw(status_raws[node.status.value], cm.raw_counts)
                # Record per-condition directional citation asymmetries for pairs with >=5 outgoing edges
                for i in range(N_DISC):
                    rsum_i = sum(cm.raw_counts[i])
                    if rsum_i < 5:
                        continue
                    for j in range(N_DISC):
                        if i == j:
                            continue
                        rsum_j = sum(cm.raw_counts[j])
                        if rsum_j < 5:
                            continue
                        share_ij = cm.raw_counts[i][j] / rsum_i
                        share_ji = cm.raw_counts[j][i] / rsum_j
                        gap = round((share_ij - share_ji) * 100.0, 1)
                        if gap >= 8.0 and cm.raw_counts[i][j] >= 3:
                            pair_cond_examples[(DISC_ORDER[i], DISC_ORDER[j])].append(
                                {
                                    "id": slug,
                                    "name": node.short_name,
                                    "a_to_b_pct": round(share_ij * 100.0, 1),
                                    "b_to_a_pct": round(share_ji * 100.0, 1),
                                    "gap_pp": gap,
                                    "a_to_b_count": cm.raw_counts[i][j],
                                    "b_to_a_count": cm.raw_counts[j][i],
                                }
                            )

            cohesion = cm.cross_discipline_index
            resolved_edges = cm.resolved_reference_edges
            if cm.resolved_reference_edges > 0:
                cohesion_values.append(cohesion)
                cluster_cohesion[node.cluster.value].append(cohesion)

            wa = analysis.weird_analysis or {}
            if wa.get("known_geo_count", 0) > 0:
                weird_pct = float(wa.get("weird_pct") or 0.0)
                weird_values.append(weird_pct)
                cluster_weird[node.cluster.value].append(weird_pct)

            if extracted_count > 0:
                if analysis.bps_overall is not None:
                    bps_bio = analysis.bps_overall.bio
                    bps_psycho = analysis.bps_overall.psycho
                    bps_social = analysis.bps_overall.social
                validity_idx = analysis.validity_index
                controversy_idx = analysis.controversy_index

                for d_key, bps_val in analysis.bps_by_discipline.items():
                    if d_key in DISC_ORDER:
                        disc_bps_samples[d_key].append((bps_val.bio, bps_val.psycho, bps_val.social))

                if "bps_framing_divergence" in analysis.corpus_stats:
                    framing_divergence = float(analysis.corpus_stats["bps_framing_divergence"] or 0.0)
                elif len(analysis.bps_by_discipline) >= 2:
                    b_sd = statistics.pstdev([v.bio for v in analysis.bps_by_discipline.values()])
                    p_sd = statistics.pstdev([v.psycho for v in analysis.bps_by_discipline.values()])
                    s_sd = statistics.pstdev([v.social for v in analysis.bps_by_discipline.values()])
                    framing_divergence = round(min(100.0, ((b_sd + p_sd + s_sd) / 3.0) * 300.0), 1)
                if framing_divergence > 0:
                    divergence_values.append(framing_divergence)
            else:
                validity_idx = controversy_idx = None
                bps_bio = bps_psycho = bps_social = None
                framing_divergence = 0.0

            rd = analysis.research_depth
            if rd is None:
                rd = compute_research_depth(
                    papers_scanned=paper_count,
                    papers_deep_extracted=extracted_count,
                    full_text_count=full_text_count,
                    discipline_counts=disc_counts,
                    resolved_reference_edges=resolved_edges,
                    has_global_timeline=len(analysis.publication_timeline) >= 4,
                    is_audited=is_audited,
                )
            rd_score = rd.score
            rd_tier = rd.tier
            depth_scores.append(rd_score)
            cluster_depth[node.cluster.value].append(rd_score)

        # Compact discipline perspective snippets from audited hubs for the Outside-View Comparator
        perspectives_compact: dict[str, dict[str, str]] = {}
        if hub_res:
            hub = hub_res[0]
            for dp in hub.discipline_perspectives:
                perspectives_compact[dp.discipline] = {
                    "framing": dp.framing[:320],
                    "methods": dp.primary_methods[:180],
                    "blind_spots": dp.blind_spots[:260],
                }

        # Flag concrete disciplinary blind spots (< 2 works in humanities/social/lived-experience)
        missing_outside_views = [
            d
            for d in (
                Discipline.PHILOSOPHY_OF_PSYCHIATRY.value,
                Discipline.SOCIOLOGY_ANTHROPOLOGY.value,
                Discipline.LIVED_EXPERIENCE_CRITICAL.value,
            )
            if disc_counts.get(d, 0) <= 1
        ]

        conditions_epistemic_map.append(
            {
                "id": slug,
                "name": node.name,
                "short_name": node.short_name,
                "cluster": node.cluster.value,
                "status": node.status.value,
                "prevalence_rank": node.prevalence_rank,
                "prevalence_display": node.prevalence_display,
                "research_level": manifest.research_level if manifest else "unresearched",
                "is_audited": is_audited,
                "paper_count": paper_count,
                "extracted_count": extracted_count,
                "full_text_count": full_text_count,
                "research_depth_score": rd_score,
                "research_depth_tier": rd_tier,
                "cohesion": cohesion,
                "silo_index": round(100.0 - cohesion, 1) if cohesion is not None else None,
                "resolved_reference_edges": resolved_edges,
                "validity_index": validity_idx,
                "controversy_index": controversy_idx,
                "bps_bio": round(bps_bio * 100.0, 1) if bps_bio is not None else None,
                "bps_psycho": round(bps_psycho * 100.0, 1) if bps_psycho is not None else None,
                "bps_social": round(bps_social * 100.0, 1) if bps_social is not None else None,
                "framing_divergence": framing_divergence,
                "weird_pct": weird_pct,
                "audit_score": manifest.audit_score if manifest else node.audit_score,
                "audit_grade": manifest.audit_grade if manifest else None,
                "discipline_counts": disc_counts,
                "missing_outside_views": missing_outside_views,
                "perspectives": perspectives_compact,
            }
        )

    global_matrix = _normalize_matrix(global_raw)
    cluster_matrices = {k: _normalize_matrix(v) for k, v in sorted(cluster_raws.items())}
    status_matrices = {k: _normalize_matrix(v) for k, v in sorted(status_raws.items())}

    # Asymmetric Boundary Detector: expose one-way citation walls across discipline pairs
    asymmetric_boundaries: list[dict[str, Any]] = []
    gm = global_matrix["matrix"]
    gr = global_matrix["raw_counts"]
    for i in range(N_DISC):
        for j in range(i + 1, N_DISC):
            share_ij = gm[i][j] * 100.0
            share_ji = gm[j][i] * 100.0
            cnt_ij = gr[i][j]
            cnt_ji = gr[j][i]
            if cnt_ij + cnt_ji < 10:
                continue
            if share_ij >= share_ji:
                src_d, tgt_d = DISC_ORDER[i], DISC_ORDER[j]
                s_ab, s_ba, c_ab, c_ba = share_ij, share_ji, cnt_ij, cnt_ji
            else:
                src_d, tgt_d = DISC_ORDER[j], DISC_ORDER[i]
                s_ab, s_ba, c_ab, c_ba = share_ji, share_ij, cnt_ji, cnt_ij
            gap_pp = round(s_ab - s_ba, 1)
            ratio = round((s_ab / s_ba), 1) if s_ba >= 0.2 else (99.0 if s_ab > 0 else 1.0)
            examples = sorted(
                pair_cond_examples.get((src_d, tgt_d), []),
                key=lambda x: (-x["gap_pp"], -x["a_to_b_count"]),
            )[:5]
            asymmetric_boundaries.append(
                {
                    "citing_discipline": src_d,
                    "cited_discipline": tgt_d,
                    "citing_to_cited_pct": round(s_ab, 1),
                    "cited_to_citing_pct": round(s_ba, 1),
                    "asymmetry_gap_pp": gap_pp,
                    "asymmetry_ratio": ratio,
                    "citing_to_cited_count": c_ab,
                    "cited_to_citing_count": c_ba,
                    "top_conditions": examples,
                }
            )
    asymmetric_boundaries.sort(key=lambda b: (-b["asymmetry_gap_pp"], -b["citing_to_cited_count"]))

    # Per-discipline epistemic profiles
    discipline_profiles: list[dict[str, Any]] = []
    for i, d_key in enumerate(DISC_ORDER):
        bps_list = disc_bps_samples.get(d_key, [])
        if bps_list:
            avg_bio = round(statistics.mean(x[0] for x in bps_list) * 100.0, 1)
            avg_psy = round(statistics.mean(x[1] for x in bps_list) * 100.0, 1)
            avg_soc = round(max(0.0, 100.0 - avg_bio - avg_psy), 1)
            avg_bps: dict[str, float] | None = {"bio": avg_bio, "psycho": avg_psy, "social": avg_soc}
        else:
            avg_bps = None

        # Top outgoing citations (who this discipline reads) and top incoming (who reads it)
        outgoing = [
            {
                "discipline": DISC_ORDER[j],
                "share_pct": round(gm[i][j] * 100.0, 1),
                "count": gr[i][j],
            }
            for j in range(N_DISC)
            if j != i and gr[i][j] > 0
        ]
        outgoing.sort(key=lambda x: (-x["share_pct"], -x["count"]))

        incoming = [
            {
                "discipline": DISC_ORDER[k],
                "share_pct": round(gm[k][i] * 100.0, 1),
                "count": gr[k][i],
            }
            for k in range(N_DISC)
            if k != i and gr[k][i] > 0
        ]
        incoming.sort(key=lambda x: (-x["share_pct"], -x["count"]))

        pres = sorted(disc_presence_by_cond[d_key], key=lambda x: -x[0])
        top_conds = [{"id": s, "name": nm, "count": cnt} for cnt, s, nm in pres[:5] if cnt > 0]
        absent_count = sum(1 for cnt, _, _ in pres if cnt == 0)
        sparse_count = sum(1 for cnt, _, _ in pres if cnt <= 2)

        discipline_profiles.append(
            {
                "discipline": d_key,
                "label": DISCIPLINE_LABELS[d_key],
                "total_papers": disc_paper_totals[d_key],
                "share_of_atlas_pct": round((disc_paper_totals[d_key] / total_papers_scanned) * 100.0, 1)
                if total_papers_scanned
                else 0.0,
                "self_citation_pct": global_matrix["self_citation_rates"].get(d_key, 0.0),
                "outgoing_refs": global_matrix["row_totals"].get(d_key, 0),
                "incoming_refs": global_matrix["col_totals"].get(d_key, 0),
                "avg_bps": avg_bps,
                "top_outgoing": outgoing[:4],
                "top_incoming": incoming[:4],
                "top_conditions": top_conds,
                "conditions_absent": absent_count,
                "conditions_sparse": sparse_count,
            }
        )

    # Cluster summary strip
    cluster_summaries: list[dict[str, Any]] = []
    all_clusters = sorted({n.cluster.value for n in diagnoses})
    for cl in all_clusters:
        cl_conds = [c for c in conditions_epistemic_map if c["cluster"] == cl]
        cluster_summaries.append(
            {
                "cluster": cl,
                "condition_count": len(cl_conds),
                "audited_count": sum(1 for c in cl_conds if c["is_audited"]),
                "papers_scanned": sum(c["paper_count"] for c in cl_conds),
                "mean_cohesion": round(statistics.mean(cluster_cohesion[cl]), 1)
                if cluster_cohesion[cl]
                else None,
                "mean_weird_pct": round(statistics.mean(cluster_weird[cl]), 1)
                if cluster_weird[cl]
                else None,
                "mean_depth": round(statistics.mean(cluster_depth[cl]), 1)
                if cluster_depth[cl]
                else None,
            }
        )

    top_wall = asymmetric_boundaries[0] if asymmetric_boundaries else None

    return {
        "generated_at": utc_now_iso(),
        "disciplines": DISC_ORDER,
        "discipline_labels": DISCIPLINE_LABELS,
        "summary": {
            "total_conditions": len(diagnoses),
            "audited_hubs": total_audited_hubs,
            "total_papers_scanned": total_papers_scanned,
            "total_papers_extracted": total_papers_extracted,
            "total_full_texts": total_full_texts,
            "total_resolved_citation_edges": global_matrix["total_edges"],
            "global_cohesion": global_matrix["cohesion"],
            "global_silo_index": global_matrix["silo_index"],
            "mean_weird_pct": round(statistics.mean(weird_values), 1) if weird_values else 0.0,
            "median_research_depth": round(statistics.median(depth_scores), 1) if depth_scores else 0.0,
            "mean_framing_divergence": round(statistics.mean(divergence_values), 1)
            if divergence_values
            else 0.0,
            "widest_asymmetric_wall": top_wall,
            "citation_matrix_recalibration": True,
            "citation_matrix_recalibration_note": (
                "Under methodology review: earlier cached reference graphs assigned unmatched cited works "
                "to Psychiatry and used search-track hints asymmetrically on citing works, inflating apparent "
                "one-way citation flows toward Psychiatry. The classifier is now symmetric and unclassified-aware; "
                "existing dossiers are being re-resolved before treating directional wall figures as final."
            ),
        },
        "global_matrix": global_matrix,
        "cluster_matrices": cluster_matrices,
        "status_matrices": status_matrices,
        "asymmetric_boundaries": asymmetric_boundaries[:15],
        "discipline_profiles": discipline_profiles,
        "cluster_summaries": cluster_summaries,
        "conditions": conditions_epistemic_map,
    }
