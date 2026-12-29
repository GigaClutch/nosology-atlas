"""Zero-cost corpus repair, relevance triage, taxonomy reclassification, and symmetric citation matrix rebuilds."""

from __future__ import annotations

import asyncio
import json
import statistics
from collections import Counter, defaultdict
from typing import Any

import httpx

from backend.agents.analysis import (
    _avg_bps,
    _build_citation_matrix,
    _decade_label,
    _era_label,
    canonical_study_design,
    compute_comorbidity_edges,
    compute_extraction_scores,
    compute_research_depth,
    compute_weird_analysis,
)
from backend.config import settings
from backend.db import AtlasDB
from backend.models import (
    BPSBreakdown,
    ComorbidityEdge,
    DecadePoint,
    Discipline,
    EpistemicApproach,
    LEGACY_DISCIPLINE_MAP,
    PaperExtraction,
    PaperRecord,
    get_discipline_approach,
)
from backend.sources.openalex import (
    OpenAlexClient,
    classify_openalex_discipline,
    reclassify_paper_record,
    short_openalex_id,
)
from backend.sources.pubmed import EuropePMCClient
from backend.storage.dossier_store import DossierStore


def _normalize_paper_urls(p: PaperRecord) -> bool:
    """Normalize legacy http:// links, clean DOI strings, and ensure reliable PubMed/PMC/DOI URLs."""
    changed = False

    def _clean_url(raw: str) -> str:
        s = (raw or "").strip()
        if not s:
            return ""
        for old, new in (
            ("http://dx.doi.org/", "https://doi.org/"),
            ("https://dx.doi.org/", "https://doi.org/"),
            ("http://doi.org/", "https://doi.org/"),
            ("http://europepmc.org/", "https://europepmc.org/"),
            ("http://pubmed.ncbi.nlm.nih.gov/", "https://pubmed.ncbi.nlm.nih.gov/"),
            ("http://pmc.ncbi.nlm.nih.gov/", "https://pmc.ncbi.nlm.nih.gov/"),
            ("http://www.ncbi.nlm.nih.gov/pmc/articles/", "https://pmc.ncbi.nlm.nih.gov/articles/"),
            ("https://www.ncbi.nlm.nih.gov/pmc/articles/", "https://pmc.ncbi.nlm.nih.gov/articles/"),
            ("http://plato.stanford.edu/", "https://plato.stanford.edu/"),
        ):
            if s.startswith(old):
                return new + s[len(old) :]
        return s

    if p.doi:
        clean_doi = p.doi.strip()
        for pref in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "http://dx.doi.org/"):
            if clean_doi.lower().startswith(pref):
                clean_doi = clean_doi[len(pref) :]
        if clean_doi != p.doi:
            p.doi = clean_doi
            changed = True

    if p.pmcid:
        norm_pmc = p.pmcid.strip().upper()
        if not norm_pmc.startswith("PMC"):
            norm_pmc = f"PMC{norm_pmc}"
        if norm_pmc != p.pmcid:
            p.pmcid = norm_pmc
            changed = True
        pmc_url = f"https://pmc.ncbi.nlm.nih.gov/articles/{norm_pmc}/"
        if not p.open_access_url or p.open_access_url.startswith("http://") or "europepmc.org" in p.open_access_url:
            if p.open_access_url != pmc_url:
                p.open_access_url = pmc_url
                p.is_open_access = True
                changed = True

    if p.open_access_url:
        norm_oa = _clean_url(p.open_access_url)
        if norm_oa != p.open_access_url:
            p.open_access_url = norm_oa
            changed = True

    norm_u = _clean_url(p.url)
    if not norm_u:
        if p.pmid:
            norm_u = f"https://pubmed.ncbi.nlm.nih.gov/{p.pmid}/"
        elif p.doi:
            norm_u = f"https://doi.org/{p.doi}"
        elif p.open_access_url:
            norm_u = p.open_access_url
    if norm_u != p.url:
        p.url = norm_u
        changed = True

    return changed


async def cmd_repair_citations(db: AtlasDB, store: DossierStore) -> dict[str, Any]:
    """Backfill real citation counts & PMCIDs via zero-cap Europe PMC batch lookups and normalize URLs across all dossiers."""
    nodes = {d.id: d for d in db.list_diagnoses()}
    diag_names = {d.id: d.name for d in nodes.values()}

    loaded: dict[str, tuple[list[PaperRecord], list[PaperExtraction], str, bool]] = {}
    pre_url_fixes: dict[str, int] = {}
    need_pmids: set[str] = set()
    need_dois: set[str] = set()

    for slug in nodes:
        ddir = store.diag_dir(slug)
        bib_jf = ddir / "bibliography.json"
        if not bib_jf.exists():
            continue
        raw = json.loads(bib_jf.read_text(encoding="utf-8"))
        papers = [PaperRecord.model_validate(p) for p in raw.get("papers", [])]
        exts = [PaperExtraction.model_validate(e) for e in raw.get("extractions", [])]
        run_id = str(raw.get("run_id") or f"repair_{slug[:12]}")
        prev_mf = store.read_manifest(slug)
        prev_bib = prev_mf.documents.get("bibliography") if prev_mf else None
        has_hub = bool(
            prev_mf and prev_mf.documents.get("main") and prev_mf.documents["main"].status in ("ready", "stale")
        )
        prelim = (
            True
            if (len(exts) == 0 and not has_hub)
            else (prev_bib.status == "preliminary" if prev_bib else False)
        )
        loaded[slug] = (papers, exts, run_id, prelim)
        fixed_here = 0
        for p in papers:
            if _normalize_paper_urls(p):
                fixed_here += 1
            if p.citation_count == 0:
                if p.pmid and p.pmid.isdigit():
                    need_pmids.add(p.pmid)
                elif p.doi:
                    need_dois.add(p.doi.lower())
        pre_url_fixes[slug] = fixed_here

    pmid_meta: dict[str, dict[str, Any]] = {}
    doi_meta: dict[str, dict[str, Any]] = {}

    async with httpx.AsyncClient(
        timeout=httpx.Timeout(30.0, connect=10.0),
        headers={"User-Agent": "NosologyAtlas/1.0 (https://github.com/GigaClutch/nosology-atlas)"},
    ) as client:
        sem = asyncio.Semaphore(4)

        async def fetch_epmc_query(q: str) -> list[dict[str, Any]]:
            async with sem:
                for attempt in range(3):
                    try:
                        resp = await client.get(
                            "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                            params={"query": q, "resultType": "lite", "pageSize": 100, "format": "json"},
                        )
                        if resp.status_code == 200:
                            return resp.json().get("resultList", {}).get("result", []) or []
                        if resp.status_code in (429, 500, 502, 503):
                            await asyncio.sleep(0.8 * (attempt + 1))
                            continue
                        return []
                    except Exception:
                        await asyncio.sleep(0.6 * (attempt + 1))
                return []

        pmid_list = sorted(need_pmids)
        pmid_batches = [pmid_list[i : i + 50] for i in range(0, len(pmid_list), 50)]
        pmid_results = await asyncio.gather(
            *(fetch_epmc_query("EXT_ID:(" + " OR ".join(b) + ")") for b in pmid_batches)
        )
        for batch_res in pmid_results:
            for item in batch_res:
                pid = str(item.get("pmid") or item.get("id") or "").strip()
                if pid:
                    pmid_meta[pid] = {
                        "citedByCount": int(item.get("citedByCount") or 0),
                        "pmcid": str(item.get("pmcid") or "").strip(),
                        "doi": str(item.get("doi") or "").strip(),
                    }

        doi_list = sorted(need_dois)
        doi_batches = [doi_list[i : i + 20] for i in range(0, len(doi_list), 20)]
        doi_results = await asyncio.gather(
            *(fetch_epmc_query("DOI:(" + " OR ".join(f'"{d}"' for d in b) + ")") for b in doi_batches)
        )
        for batch_res in doi_results:
            for item in batch_res:
                d = str(item.get("doi") or "").strip().lower()
                if d:
                    doi_meta[d] = {
                        "citedByCount": int(item.get("citedByCount") or 0),
                        "pmid": str(item.get("pmid") or "").strip(),
                        "pmcid": str(item.get("pmcid") or "").strip(),
                    }

    dossiers_updated = 0
    citations_backfilled = 0
    urls_normalized = sum(pre_url_fixes.values())
    pmcids_added = 0

    for slug, (papers, exts, run_id, prelim) in loaded.items():
        dossier_changed = pre_url_fixes.get(slug, 0) > 0
        for p in papers:
            if p.citation_count == 0:
                info = pmid_meta.get(p.pmid) if p.pmid else None
                if not info and p.doi:
                    info = doi_meta.get(p.doi.lower())
                if info:
                    cites = int(info.get("citedByCount") or 0)
                    if cites > 0:
                        p.citation_count = cites
                        citations_backfilled += 1
                        dossier_changed = True
                    if not p.pmcid and info.get("pmcid"):
                        p.pmcid = info["pmcid"]
                        pmcids_added += 1
                        if _normalize_paper_urls(p):
                            urls_normalized += 1
                        dossier_changed = True
                    if not p.pmid and info.get("pmid"):
                        p.pmid = info["pmid"]
                        dossier_changed = True
                    if not p.doi and info.get("doi"):
                        p.doi = info["doi"]
                        dossier_changed = True

        if not dossier_changed:
            continue

        dossiers_updated += 1
        node = nodes[slug]
        store.write_bibliography(
            node=node,
            run_id=run_id,
            papers=papers,
            extractions=exts,
            preliminary=prelim,
        )

        an = store.read_analysis(slug)
        if an:
            analysis, verified_edges, _, an_prelim = an
            cites_list = [p.citation_count for p in papers]
            analysis.corpus_stats["total_citations"] = int(sum(cites_list))
            analysis.corpus_stats["median_citations"] = (
                round(float(statistics.median(cites_list)), 1) if cites_list else 0.0
            )
            edges = verified_edges or db.list_edges_for_diagnosis(slug)
            store.write_analysis(
                node=node,
                analysis=analysis,
                edges=edges,
                diag_names=diag_names,
                preliminary=an_prelim,
            )

    synced = db.sync_dossiers_from_disk(store)
    return {
        "dossiers_scanned": len(loaded),
        "dossiers_updated": dossiers_updated,
        "unique_pmids_queried": len(need_pmids),
        "unique_dois_queried": len(need_dois),
        "citations_backfilled": citations_backfilled,
        "pmcids_added": pmcids_added,
        "urls_normalized": urls_normalized,
        "synced_to_db": synced,
    }


def cmd_audit_relevance(db: AtlasDB, store: DossierStore, *, sync_freshness: bool = True) -> dict[str, Any]:
    """Run Agent 2.5 primary relevance triage across all dossiers ($0) and synchronize truthful freshness provenance."""
    from backend.agents.relevance import score_corpus_relevance

    nodes = {d.id: d for d in db.list_diagnoses()}
    totals: dict[str, int] = {
        "core_primary": 0,
        "comorbidity_interface": 0,
        "manifestation_subtopic": 0,
        "background_conceptual": 0,
        "peripheral_off_topic": 0,
    }
    dossiers_scored = 0
    stale_hubs_flagged = 0

    for slug, node in nodes.items():
        ddir = store.diag_dir(slug)
        bib_jf = ddir / "bibliography.json"
        if not bib_jf.exists():
            continue
        raw = json.loads(bib_jf.read_text(encoding="utf-8"))
        papers = [PaperRecord.model_validate(p) for p in raw.get("papers", [])]
        exts = [PaperExtraction.model_validate(e) for e in raw.get("extractions", [])]
        run_id = str(raw.get("run_id") or f"rel_{slug[:12]}")

        prev_manifest = store.read_manifest(slug)
        prev_docs = prev_manifest.documents if prev_manifest else {}
        prev_bib = prev_docs.get("bibliography")
        has_hub = bool(prev_docs.get("main") and prev_docs["main"].status in ("ready", "stale"))
        prelim = (
            True
            if (len(exts) == 0 and not has_hub)
            else (prev_bib.status == "preliminary" if prev_bib else False)
        )

        counts = score_corpus_relevance(papers, node)
        for k, v in counts.items():
            totals[k] = totals.get(k, 0) + v

        manifest = store.write_bibliography(
            node=node,
            run_id=run_id,
            papers=papers,
            extractions=exts,
            preliminary=prelim,
            mark_downstream_stale=False,
        )
        bib_sha = manifest.documents["bibliography"].sha256

        if sync_freshness:
            an_res = store.read_analysis(slug)
            an_entry = manifest.documents.get("analysis")
            if an_res and an_entry:
                an_total = int(an_res[0].corpus_stats.get("total_papers") or 0)
                if an_total == len(papers):
                    an_entry.source_bib_sha256 = bib_sha
                    an_entry.source_bib_paper_count = len(papers)
                    an_entry.stale_reason = ""
                elif an_entry.status == "ready":
                    an_entry.status = "stale"
                    an_entry.source_bib_paper_count = an_total
                    an_entry.stale_reason = f"Bibliography updated ({an_total} → {len(papers)} works)"

            main_entry = manifest.documents.get("main")
            if main_entry and main_entry.status in ("ready", "stale"):
                prev_main = prev_docs.get("main")
                orig_count = (
                    (prev_main.source_bib_paper_count if prev_main else None)
                    or (len(exts) if len(exts) > 0 and len(papers) > len(exts) + 25 else len(papers))
                )
                bib_expanded = len(papers) > orig_count + 25
                ext_ids = {e.paper_id for e in exts}
                off_topic_in_core = sum(
                    1 for p in papers if p.id in ext_ids and p.relevance_tier == "peripheral_off_topic"
                )
                if bib_expanded or off_topic_in_core > 0:
                    reasons: list[str] = []
                    if bib_expanded:
                        reasons.append(f"Bibliography expanded ({orig_count} → {len(papers)} works)")
                    if off_topic_in_core > 0:
                        reasons.append(f"{off_topic_in_core} off-topic core source(s) flagged by relevance triage")
                    reason_str = "; ".join(reasons)
                    main_entry.status = "stale"
                    main_entry.source_bib_paper_count = orig_count
                    main_entry.stale_reason = reason_str
                    stale_hubs_flagged += 1
                    for dt in ("novice", "intermediate", "expert", "audit"):
                        de = manifest.documents.get(dt)
                        if de and de.status in ("ready", "stale"):
                            de.status = "stale"
                            de.source_bib_paper_count = orig_count
                            de.stale_reason = reason_str
                else:
                    main_entry.source_bib_sha256 = bib_sha
                    main_entry.source_bib_paper_count = len(papers)
                    main_entry.stale_reason = ""
                    for dt in ("novice", "intermediate", "expert", "audit"):
                        de = manifest.documents.get(dt)
                        if de and de.status == "ready":
                            de.source_bib_sha256 = bib_sha
                            de.source_bib_paper_count = len(papers)
                            de.stale_reason = ""
            store._save_manifest(manifest)

        dossiers_scored += 1

    synced = db.sync_dossiers_from_disk(store)
    total_papers = sum(totals.values())
    return {
        "dossiers_scored": dossiers_scored,
        "total_papers": total_papers,
        "relevance_tiers": totals,
        "core_primary_pct": round(100.0 * totals["core_primary"] / total_papers, 1) if total_papers else 0.0,
        "stale_hubs_flagged": stale_hubs_flagged,
        "synced_to_db": synced,
    }


def cmd_repair_audit_data(db: AtlasDB, store: DossierStore) -> dict[str, Any]:
    """Deterministic $0 repair across all 100 dossiers for Audit Findings #7, #8, #9, and preliminary status hygiene."""
    all_nodes = db.list_diagnoses()
    nodes_by_id = {d.id: d for d in all_nodes}
    diag_names = {d.id: d.name for d in all_nodes}
    disc_order = [d.value for d in Discipline]
    app_order = [a.value for a in EpistemicApproach]

    retired_sep_removed = 0
    retired_exts_removed = 0
    sep_entries_cleaned = 0
    unextracted_scores_cleared = 0
    prelim_bibs_reset = 0
    dossiers_touched = 0
    all_valid_edge_ids: set[str] = set()
    all_valid_edges: list[ComorbidityEdge] = []

    for slug, node in nodes_by_id.items():
        bib = store.read_bibliography(slug)
        if not bib:
            continue
        papers, exts, _ = bib
        prev_manifest = store.read_manifest(slug)
        prev_docs = prev_manifest.documents if prev_manifest else {}
        has_hub = bool(prev_docs.get("main") and prev_docs["main"].status in ("ready", "stale"))
        bib_raw = json.loads((store.diag_dir(slug) / "bibliography.json").read_text(encoding="utf-8"))
        run_id = str(bib_raw.get("run_id") or (prev_manifest.run_id if prev_manifest else f"repair_{slug[:12]}"))

        clean_papers: list[PaperRecord] = []
        removed_ids: set[str] = set()
        bib_changed = False
        for p in papers:
            is_sep = (
                p.venue == "Stanford Encyclopedia of Philosophy"
                or "plato.stanford.edu/entries/" in (p.url or "")
            )
            low_check = f"{p.title} {p.abstract[:500]}".lower()
            if p.id == "P-328EB3EB9A" or (
                is_sep and ("document retired" in low_check or "document not found" in low_check)
            ):
                removed_ids.add(p.id)
                retired_sep_removed += 1
                bib_changed = True
                continue
            if is_sep and (p.citation_count != 0 or p.author_countries):
                p = p.model_copy(update={"citation_count": 0, "author_countries": []})
                sep_entries_cleaned += 1
                bib_changed = True
            clean_papers.append(p)

        clean_exts: list[PaperExtraction] = []
        for e in exts:
            if e.paper_id in removed_ids:
                retired_exts_removed += 1
                bib_changed = True
                continue
            clean_exts.append(e)

        is_prelim = len(clean_exts) == 0 and not has_hub
        prev_bib_status = prev_docs.get("bibliography").status if prev_docs.get("bibliography") else ""
        if is_prelim and prev_bib_status != "preliminary":
            prelim_bibs_reset += 1
            bib_changed = True

        an_res = store.read_analysis(slug)
        an_changed = False
        recomputed_edges: list[ComorbidityEdge] = []
        if an_res:
            analysis, old_verified_edges, _, old_an_prelim = an_res

            cites = [p.citation_count for p in clean_papers]
            full_text_count = sum(1 for p in clean_papers if p.text_depth == "full_text")
            abstract_only_count = sum(1 for p in clean_papers if p.text_depth == "abstract_only")
            disc_counts = {d: 0 for d in disc_order}
            app_counts = {a: 0 for a in app_order}
            for p in clean_papers:
                disc_counts[p.primary_discipline] = disc_counts.get(p.primary_discipline, 0) + 1
                ap = get_discipline_approach(p.primary_discipline)
                app_counts[ap] = app_counts.get(ap, 0) + 1

            new_weird = compute_weird_analysis(clean_papers)

            new_corpus_stats = dict(analysis.corpus_stats)
            new_corpus_stats["total_papers"] = len(clean_papers)
            new_corpus_stats["extracted_papers"] = len(clean_exts)
            new_corpus_stats["full_text_count"] = full_text_count
            new_corpus_stats["abstract_only_count"] = abstract_only_count
            new_corpus_stats["full_text_pct"] = (
                round((full_text_count / len(clean_papers)) * 100, 1) if clean_papers else 0.0
            )
            new_corpus_stats["total_citations"] = int(sum(cites))
            new_corpus_stats["median_citations"] = round(float(statistics.median(cites)), 1) if cites else 0.0

            new_val, new_cont = compute_extraction_scores(node, clean_exts)
            if len(clean_exts) == 0:
                if (
                    analysis.validity_index is not None
                    or analysis.controversy_index is not None
                    or analysis.bps_overall is not None
                ):
                    unextracted_scores_cleared += 1
                    an_changed = True
                new_bps: BPSBreakdown | None = None
                new_bps_disc: dict[str, BPSBreakdown] = {}
                new_bps_app: dict[str, BPSBreakdown] = {}
                new_bps_era: dict[str, BPSBreakdown] = {}
                new_corpus_stats["bps_framing_divergence"] = 0.0
            elif len(clean_exts) != len(exts):
                paper_by_id = {p.id: p for p in clean_papers}
                new_bps = _avg_bps(clean_exts)
                by_d: dict[str, list[PaperExtraction]] = defaultdict(list)
                by_a: dict[str, list[PaperExtraction]] = defaultdict(list)
                by_e: dict[str, list[PaperExtraction]] = defaultdict(list)
                for ex in clean_exts:
                    by_d[ex.primary_discipline].append(ex)
                    by_a[get_discipline_approach(ex.primary_discipline)].append(ex)
                    pp = paper_by_id.get(ex.paper_id)
                    by_e[_era_label(pp.year if pp else None)].append(ex)
                new_bps_disc = {d: b for d, items in by_d.items() if (b := _avg_bps(items)) is not None}
                new_bps_app = {a: b for a, items in by_a.items() if (b := _avg_bps(items)) is not None}
                new_bps_era = {
                    era: b
                    for era in ("Pre-2000", "2000–2014", "2015–Present")
                    if by_e.get(era) and (b := _avg_bps(by_e[era])) is not None
                }
                if len(new_bps_disc) >= 2:
                    b_sd = statistics.pstdev([v.bio for v in new_bps_disc.values()])
                    p_sd = statistics.pstdev([v.psycho for v in new_bps_disc.values()])
                    s_sd = statistics.pstdev([v.social for v in new_bps_disc.values()])
                    new_corpus_stats["bps_framing_divergence"] = round(
                        min(100.0, ((b_sd + p_sd + s_sd) / 3.0) * 300.0), 1
                    )
                else:
                    new_corpus_stats["bps_framing_divergence"] = 0.0
            else:
                new_bps = analysis.bps_overall
                new_bps_disc = analysis.bps_by_discipline
                new_bps_app = analysis.bps_by_approach
                new_bps_era = analysis.bps_by_era

            recomputed_edges, new_comorb_updates = compute_comorbidity_edges(slug, clean_exts, all_nodes)
            for edge in recomputed_edges:
                all_valid_edge_ids.add(edge.id)
                all_valid_edges.append(edge)

            is_audited = bool(
                prev_manifest and prev_manifest.research_level in ("core_hub", "complete_with_tiers")
            )
            new_rd = compute_research_depth(
                papers_scanned=len(clean_papers),
                papers_deep_extracted=len(clean_exts),
                full_text_count=full_text_count,
                discipline_counts=disc_counts,
                resolved_reference_edges=analysis.citation_matrix.resolved_reference_edges,
                has_global_timeline=len(analysis.publication_timeline) >= 4,
                is_audited=is_audited,
            )

            updated_analysis = analysis.model_copy(
                update={
                    "corpus_stats": new_corpus_stats,
                    "discipline_counts": disc_counts,
                    "approach_counts": app_counts,
                    "weird_analysis": new_weird,
                    "validity_index": new_val,
                    "controversy_index": new_cont,
                    "bps_overall": new_bps,
                    "bps_by_discipline": new_bps_disc,
                    "bps_by_approach": new_bps_app,
                    "bps_by_era": new_bps_era,
                    "research_depth": new_rd,
                    "comorbidity_updates": new_comorb_updates,
                }
            )
            if (
                updated_analysis.model_dump() != analysis.model_dump()
                or [e.id for e in recomputed_edges] != [e.id for e in old_verified_edges]
                or old_an_prelim != is_prelim
            ):
                an_changed = True

        if not bib_changed and not an_changed:
            continue

        dossiers_touched += 1
        manifest = store.write_bibliography(
            node=node,
            run_id=run_id,
            papers=clean_papers,
            extractions=clean_exts,
            preliminary=is_prelim,
            mark_downstream_stale=False,
        )
        if an_res:
            curated_edges = [
                e for e in db.list_edges_for_diagnosis(slug) if e.evidence_source != "literature_verified"
            ]
            manifest = store.write_analysis(
                node=node,
                analysis=updated_analysis,
                edges=recomputed_edges + curated_edges,
                diag_names=diag_names,
                preliminary=is_prelim,
                mark_main_stale=False,
            )
        if prev_manifest:
            for dt in ("main", "novice", "intermediate", "expert", "audit"):
                old_e = prev_docs.get(dt)
                cur_e = manifest.documents.get(dt)
                if old_e and cur_e and old_e.status == "stale":
                    cur_e.status = "stale"
                    cur_e.stale_reason = old_e.stale_reason
                    cur_e.source_bib_paper_count = old_e.source_bib_paper_count
            store._save_manifest(manifest)

    if all_valid_edges:
        db.upsert_edges_bulk(all_valid_edges)
    pruned_edges = db.delete_literature_edges_not_in(all_valid_edge_ids)
    db.recompute_graph_metrics()
    synced = db.sync_dossiers_from_disk(store)

    return {
        "dossiers_touched": dossiers_touched,
        "retired_sep_removed": retired_sep_removed,
        "retired_exts_removed": retired_exts_removed,
        "sep_entries_cleaned": sep_entries_cleaned,
        "unextracted_scores_cleared": unextracted_scores_cleared,
        "prelim_bibs_reset": prelim_bibs_reset,
        "strict_verified_edges": len(all_valid_edge_ids),
        "obsolete_verified_edges_pruned": pruned_edges,
        "synced_to_db": synced,
    }


def _reclassify_single_paper(paper: PaperRecord) -> tuple[str, list[str]]:
    """Classify a catalog PaperRecord into one of the 17 granular disciplines cleanly (no track bias)."""
    is_sep = (
        paper.venue == "Stanford Encyclopedia of Philosophy"
        or "plato.stanford.edu/entries/" in (paper.url or "")
    )
    if is_sep:
        low = f"{paper.title} {paper.url}".lower()
        if any(
            kw in low
            for kw in ("moral-responsibility", "moral responsibility", "bioethics", "ethics", "informed consent", "autonomy", "paternalism")
        ):
            return Discipline.BIOETHICS_LAW.value, [Discipline.PHILOSOPHY_OF_PSYCHIATRY.value]
        return Discipline.PHILOSOPHY_OF_PSYCHIATRY.value, [Discipline.PSYCHIATRY.value]

    return reclassify_paper_record(
        paper,
        include_abstract=True,
        allow_unclassified=False,
        use_track_hint=False,
    )


def _warm_symmetric_ref_cache_from_disk() -> dict[str, str]:
    """Pre-index all cached OpenAlex works and PubMed metadata on disk with symmetric 17-discipline tags ($0, <2s)."""
    ref_map: dict[str, str] = {}

    oa_dir = settings.cache_dir / "openalex"
    if oa_dir.exists():
        for jf in oa_dir.glob("*.json"):
            try:
                data = json.loads(jf.read_text(encoding="utf-8"))
            except Exception:
                continue
            if not isinstance(data, dict) or not isinstance(data.get("results"), list):
                continue
            for work in data["results"]:
                if not isinstance(work, dict):
                    continue
                wid = short_openalex_id(work.get("id"))
                if not wid or wid in ref_map:
                    continue
                disc, _ = classify_openalex_discipline(
                    work, allow_unclassified=True, use_track_hint=False
                )
                ref_map[wid] = disc

    pm_dir = settings.cache_dir / "pubmed"
    if pm_dir.exists():
        for jf in pm_dir.glob("*.json"):
            try:
                data = json.loads(jf.read_text(encoding="utf-8"))
            except Exception:
                continue
            if isinstance(data, list):
                for art in data:
                    if not isinstance(art, dict):
                        continue
                    pmid = str(art.get("pmid") or "").strip()
                    if not pmid:
                        continue
                    key = f"PMID:{pmid}"
                    if key in ref_map:
                        continue
                    syn = {
                        "title": str(art.get("title") or ""),
                        "primary_topic": {"display_name": str(art.get("journal") or "")},
                        "topics": [],
                        "primary_location": {"source": {"display_name": str(art.get("journal") or "")}},
                    }
                    disc, _ = classify_openalex_discipline(
                        syn, allow_unclassified=True, use_track_hint=False
                    )
                    ref_map[key] = disc
    return ref_map


async def cmd_rebuild_taxonomy_and_matrices(
    db: AtlasDB,
    store: DossierStore,
    *,
    concurrency: int = 5,
    epmc_max_papers: int = 44,
    epmc_refs_per_paper: int = 30,
    resolve_remote: bool = True,
) -> dict[str, Any]:
    """Reclassify all ~17,900 papers & extractions into 4 Approaches × 17 Disciplines and symmetrically re-resolve citation matrices across all 100 dossiers ($0 LLM)."""
    all_nodes = db.list_diagnoses()
    nodes_by_id = {d.id: d for d in all_nodes}
    diag_names = {d.id: d.name for d in all_nodes}
    disc_order = [d.value for d in Discipline]
    app_order = [a.value for a in EpistemicApproach]
    disc_idx = {d: i for i, d in enumerate(disc_order)}
    app_idx = {a: i for i, a in enumerate(app_order)}
    valid_discs = set(disc_order)

    # 1. Warm symmetric ref discipline cache from disk caches (~41k OpenAlex + PubMed cached works)
    global_ref_disc = _warm_symmetric_ref_cache_from_disk()
    print(f"[rebuild-taxonomy] Warmed {len(global_ref_disc):,} cached works symmetrically from disk.", flush=True)

    # 2. Load all dossiers, reclassify every paper & extraction, stamp canonical_design, and index all catalog papers symmetrically
    loaded: dict[str, dict[str, Any]] = {}
    global_disc_counts: Counter[str] = Counter()
    global_app_counts: Counter[str] = Counter()
    papers_reclassified = 0
    exts_reclassified = 0

    for slug, node in nodes_by_id.items():
        bib = store.read_bibliography(slug)
        if not bib:
            continue
        papers, exts, _ = bib
        prev_manifest = store.read_manifest(slug)
        prev_docs = prev_manifest.documents if prev_manifest else {}
        has_hub = bool(prev_docs.get("main") and prev_docs["main"].status in ("ready", "stale"))
        bib_raw = json.loads((store.diag_dir(slug) / "bibliography.json").read_text(encoding="utf-8"))
        run_id = str(bib_raw.get("run_id") or (prev_manifest.run_id if prev_manifest else f"tax_{slug[:12]}"))
        is_prelim = len(exts) == 0 and not has_hub
        ext_by_id = {e.paper_id: e for e in exts}
        sym_by_pid: dict[str, str] = {}

        for p in papers:
            new_prim, new_secs = _reclassify_single_paper(p)
            if new_prim != p.primary_discipline:
                papers_reclassified += 1
            p.primary_discipline = new_prim
            p.secondary_disciplines = [d for d in new_secs if d in valid_discs and d != new_prim][:3]

            ext = ext_by_id.get(p.id)
            p.canonical_design = canonical_study_design(
                ext.study_design if ext is not None else (p.study_type_hint or "review_or_commentary")
            )

            global_disc_counts[p.primary_discipline] += 1
            global_app_counts[get_discipline_approach(p.primary_discipline)] += 1

            # Symmetric title+venue-only classification for citation matrix (no abstract, no track hint!)
            sym_d, _ = reclassify_paper_record(
                p, include_abstract=False, allow_unclassified=True, use_track_hint=False
            )
            sym_by_pid[p.id] = sym_d
            if sym_d != "unclassified":
                if p.openalex_id:
                    global_ref_disc[p.openalex_id] = sym_d
                if p.pmid:
                    global_ref_disc[f"PMID:{p.pmid}"] = sym_d

        paper_by_id = {p.id: p for p in papers}
        for e in exts:
            p = paper_by_id.get(e.paper_id)
            if p is not None:
                if e.primary_discipline != p.primary_discipline:
                    exts_reclassified += 1
                e.primary_discipline = p.primary_discipline
            elif e.primary_discipline not in valid_discs:
                mapped = LEGACY_DISCIPLINE_MAP.get(e.primary_discipline, Discipline.PSYCHIATRY.value)
                if mapped != e.primary_discipline:
                    exts_reclassified += 1
                e.primary_discipline = mapped

            clean_secs: list[str] = []
            for sd in e.secondary_disciplines:
                mapped_sd = sd if sd in valid_discs else LEGACY_DISCIPLINE_MAP.get(sd, "")
                if mapped_sd and mapped_sd != e.primary_discipline and mapped_sd not in clean_secs:
                    clean_secs.append(mapped_sd)
            e.secondary_disciplines = clean_secs[:3]

        loaded[slug] = {
            "node": node,
            "papers": papers,
            "exts": exts,
            "run_id": run_id,
            "is_prelim": is_prelim,
            "has_hub": has_hub,
            "prev_manifest": prev_manifest,
            "prev_docs": prev_docs,
            "sym_by_pid": sym_by_pid,
        }

    print(
        f"[rebuild-taxonomy] Reclassified {papers_reclassified:,} papers & {exts_reclassified:,} extractions across {len(loaded)} dossiers.",
        flush=True,
    )

    # 3. Symmetrically resolve cited references across all dossiers via free Europe PMC /references (+ optional OpenAlex batch)
    if resolve_remote:
        epmc = EuropePMCClient()
        oa = OpenAlexClient()
        sem = asyncio.Semaphore(concurrency)
        resolved_count = 0

        async def _enrich_slug_refs(slug: str) -> None:
            nonlocal resolved_count
            info = loaded[slug]
            papers: list[PaperRecord] = info["papers"]
            sym_by_pid: dict[str, str] = info["sym_by_pid"]

            # Count how many classified edges already resolve from cached OpenAlex/catalog works
            already_classified = 0
            for p in papers:
                if sym_by_pid.get(p.id, "unclassified") not in disc_idx:
                    continue
                for rid in p.referenced_work_ids:
                    td = global_ref_disc.get(rid)
                    if td and td in disc_idx:
                        already_classified += 1

            async with sem:
                # Fetch Europe PMC /references stratified across all 17 disciplines for rich symmetric biomedical/psych/social/phil edges
                if already_classified < 420:
                    epmc_map = await epmc.resolve_epmc_references_for_papers(
                        papers, max_papers=epmc_max_papers, refs_per_paper=epmc_refs_per_paper
                    )
                    global_ref_disc.update(epmc_map)

                # Also resolve missing OpenAlex reference IDs if still sparse (capped politely per dossier)
                post_classified = 0
                missing_oa: list[str] = []
                for p in papers:
                    if sym_by_pid.get(p.id, "unclassified") not in disc_idx:
                        continue
                    for rid in p.referenced_work_ids[:12]:
                        td = global_ref_disc.get(rid)
                        if td and td in disc_idx:
                            post_classified += 1
                        elif td is None and not rid.startswith("PMID:"):
                            missing_oa.append(rid)

                if post_classified < 250 and missing_oa:
                    unique_missing = list(dict.fromkeys(missing_oa))[:150]
                    oa_resolved = await oa.resolve_work_disciplines(unique_missing, max_ids=150)
                    global_ref_disc.update(oa_resolved)

                resolved_count += 1
                if resolved_count % 20 == 0 or resolved_count == len(loaded):
                    print(
                        f"[rebuild-taxonomy] Reference enrichment {resolved_count}/{len(loaded)} dossiers "
                        f"(global ref map: {len(global_ref_disc):,} works)",
                        flush=True,
                    )

        await asyncio.gather(*(_enrich_slug_refs(s) for s in sorted(loaded.keys())))

    # 4. Recompute every dossier's AnalysisArtifact (17x17 + 4x4 matrices, approach_counts, bps_by_approach, research_depth) & persist atomically
    total_classified_edges = 0
    total_unclassified_edges = 0
    dossiers_written = 0
    zero_edge_slugs: list[str] = []

    for slug, info in sorted(loaded.items()):
        node = info["node"]
        papers = info["papers"]
        exts = info["exts"]
        run_id = info["run_id"]
        is_prelim = info["is_prelim"]
        has_hub = info["has_hub"]
        prev_manifest = info["prev_manifest"]
        prev_docs = info["prev_docs"]
        sym_by_pid = info["sym_by_pid"]

        disc_counts = {d: 0 for d in disc_order}
        app_counts = {a: 0 for a in app_order}
        cat_by_dec_disc: dict[str, Counter[str]] = defaultdict(Counter)
        pyramid_counter: Counter[str] = Counter()
        for p in papers:
            disc_counts[p.primary_discipline] = disc_counts.get(p.primary_discipline, 0) + 1
            ap = get_discipline_approach(p.primary_discipline)
            app_counts[ap] = app_counts.get(ap, 0) + 1
            if p.year:
                cat_by_dec_disc[_decade_label(p.year)][p.primary_discipline] += 1
            pyramid_counter[p.canonical_design or canonical_study_design(p.study_type_hint)] += 1

        # Build symmetric 17x17 and 4x4 citation matrices
        raw_mat = [[0 for _ in range(len(disc_order))] for _ in range(len(disc_order))]
        app_raw_mat = [[0 for _ in range(len(app_order))] for _ in range(len(app_order))]
        resolved_edges = 0
        unclassified_edges = 0

        for p in papers:
            src_disc = sym_by_pid.get(p.id, "unclassified")
            src_i = disc_idx.get(src_disc)
            for ref_id in p.referenced_work_ids:
                if (p.openalex_id and ref_id == p.openalex_id) or (p.pmid and ref_id == f"PMID:{p.pmid}"):
                    continue
                tgt_disc = global_ref_disc.get(ref_id)
                if not tgt_disc:
                    continue
                if src_i is None or tgt_disc not in disc_idx:
                    unclassified_edges += 1
                    continue
                raw_mat[src_i][disc_idx[tgt_disc]] += 1
                s_app = get_discipline_approach(src_disc)
                t_app = get_discipline_approach(tgt_disc)
                if s_app in app_idx and t_app in app_idx:
                    app_raw_mat[app_idx[s_app]][app_idx[t_app]] += 1
                resolved_edges += 1

        total_classified_edges += resolved_edges
        total_unclassified_edges += unclassified_edges
        if resolved_edges == 0:
            zero_edge_slugs.append(slug)

        matrix_note = (
            "Symmetric 17-discipline / 4-approach unclassified-aware citation proportions computed without search-track hints; "
            f"{unclassified_edges} unclassified reference edges excluded."
        )
        app_note = (
            "Symmetric 4-approach epistemic citation proportions rolled up from 17 granular disciplines; "
            f"{unclassified_edges} unclassified reference edges excluded."
        )
        if resolved_edges == 0 and exts:
            matrix_note = (
                "Symmetric fallback from primary-to-secondary disciplinary co-assignment "
                "(no reference links resolved)."
            )
            app_note = "Symmetric 4-approach co-assignment fallback (no reference links resolved)."
            for ex in exts:
                src_i = disc_idx.get(ex.primary_discipline)
                if src_i is None:
                    continue
                s_app = get_discipline_approach(ex.primary_discipline)
                raw_mat[src_i][src_i] += 1
                if s_app in app_idx:
                    app_raw_mat[app_idx[s_app]][app_idx[s_app]] += 1
                for sec in ex.secondary_disciplines:
                    if sec in disc_idx:
                        raw_mat[src_i][disc_idx[sec]] += 1
                        t_app = get_discipline_approach(sec)
                        if s_app in app_idx and t_app in app_idx:
                            app_raw_mat[app_idx[s_app]][app_idx[t_app]] += 1
                        resolved_edges += 1

        citation_matrix = _build_citation_matrix(
            disc_order, raw_mat, resolved_edges, matrix_note, bridge_limit=8
        )
        approach_matrix = _build_citation_matrix(
            app_order, app_raw_mat, resolved_edges, app_note, bridge_limit=8
        )

        # Recompute BPS by discipline, by approach, by era, and divergence
        paper_by_id = {p.id: p for p in papers}
        bps_overall = _avg_bps(exts)
        by_disc: dict[str, list[PaperExtraction]] = defaultdict(list)
        by_app: dict[str, list[PaperExtraction]] = defaultdict(list)
        by_era: dict[str, list[PaperExtraction]] = defaultdict(list)
        for ex in exts:
            by_disc[ex.primary_discipline].append(ex)
            by_app[get_discipline_approach(ex.primary_discipline)].append(ex)
            pp = paper_by_id.get(ex.paper_id)
            by_era[_era_label(pp.year if pp else None)].append(ex)

        bps_by_disc = {d: b for d, items in by_disc.items() if (b := _avg_bps(items)) is not None}
        bps_by_app = {a: b for a in app_order if by_app.get(a) and (b := _avg_bps(by_app[a])) is not None}
        bps_by_era = {
            era: b
            for era in ("Pre-2000", "2000–2014", "2015–Present")
            if by_era.get(era) and (b := _avg_bps(by_era[era])) is not None
        }
        if len(bps_by_disc) >= 2:
            b_sd = statistics.pstdev([v.bio for v in bps_by_disc.values()])
            p_sd = statistics.pstdev([v.psycho for v in bps_by_disc.values()])
            s_sd = statistics.pstdev([v.social for v in bps_by_disc.values()])
            bps_divergence = round(min(100.0, ((b_sd + p_sd + s_sd) / 3.0) * 300.0), 1)
        else:
            bps_divergence = 0.0

        an_res = store.read_analysis(slug)
        full_text_count = sum(1 for p in papers if p.text_depth == "full_text")
        is_audited = bool(
            prev_manifest and prev_manifest.research_level in ("core_hub", "complete_with_tiers")
        )
        new_rd = compute_research_depth(
            papers_scanned=len(papers),
            papers_deep_extracted=len(exts),
            full_text_count=full_text_count,
            discipline_counts=disc_counts,
            resolved_reference_edges=resolved_edges,
            has_global_timeline=bool(an_res and len(an_res[0].publication_timeline) >= 4),
            is_audited=is_audited,
        )

        manifest = store.write_bibliography(
            node=node,
            run_id=run_id,
            papers=papers,
            extractions=exts,
            preliminary=is_prelim,
            mark_downstream_stale=False,
        )

        if an_res:
            old_an, verified_edges, _, _ = an_res
            new_corpus_stats = dict(old_an.corpus_stats)
            new_corpus_stats["unclassified_reference_edges"] = unclassified_edges
            new_corpus_stats["bps_framing_divergence"] = bps_divergence
            if exts:
                new_corpus_stats["extracted_evidence_pyramid"] = dict(
                    Counter(canonical_study_design(e.study_design) for e in exts)
                )

            new_timeline: list[DecadePoint] = []
            for pt in old_an.publication_timeline:
                new_timeline.append(
                    DecadePoint(
                        decade=pt.decade,
                        total=pt.total,
                        by_discipline=dict(cat_by_dec_disc.get(pt.decade, {})),
                    )
                )

            updated_an = old_an.model_copy(
                update={
                    "corpus_stats": new_corpus_stats,
                    "publication_timeline": new_timeline,
                    "discipline_counts": disc_counts,
                    "approach_counts": app_counts,
                    "citation_matrix": citation_matrix,
                    "approach_matrix": approach_matrix,
                    "bps_overall": bps_overall,
                    "bps_by_discipline": bps_by_disc,
                    "bps_by_approach": bps_by_app,
                    "bps_by_era": bps_by_era,
                    "evidence_pyramid": dict(pyramid_counter),
                    "research_depth": new_rd,
                }
            )
            curated_edges = [
                e for e in db.list_edges_for_diagnosis(slug) if e.evidence_source != "literature_verified"
            ]
            manifest = store.write_analysis(
                node=node,
                analysis=updated_an,
                edges=(verified_edges or []) + curated_edges,
                diag_names=diag_names,
                preliminary=is_prelim,
                mark_main_stale=False,
            )

        # Preserve truthful staleness metadata on prose/audit pages untouched by this taxonomy rebuild
        if prev_manifest:
            for dt in ("main", "novice", "intermediate", "expert", "audit"):
                old_e = prev_docs.get(dt)
                cur_e = manifest.documents.get(dt)
                if old_e and cur_e and old_e.status == "stale":
                    cur_e.status = "stale"
                    cur_e.stale_reason = old_e.stale_reason
                    cur_e.source_bib_paper_count = old_e.source_bib_paper_count
            store._save_manifest(manifest)

        dossiers_written += 1

    synced = db.sync_dossiers_from_disk(store)
    return {
        "dossiers_processed": dossiers_written,
        "papers_reclassified": papers_reclassified,
        "extractions_reclassified": exts_reclassified,
        "total_classified_reference_edges": total_classified_edges,
        "total_unclassified_reference_edges": total_unclassified_edges,
        "zero_edge_slugs": zero_edge_slugs,
        "approach_distribution": dict(global_app_counts),
        "discipline_distribution": dict(global_disc_counts.most_common()),
        "synced_to_db": synced,
    }
