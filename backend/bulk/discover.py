"""Zero-cost bulk literature discovery, chunk emission, and catalog status reporting."""

from __future__ import annotations

import asyncio
import statistics
from typing import Any

from backend.agents.analysis import compute_bibliometric_analysis
from backend.agents.discovery import (
    _normalize_title_key,
    discover_literature,
    select_stratified_core_papers,
)
from backend.bulk.waves import (
    WAVE1_FLAGSHIP_SLUGS,
    WAVE2_SLUGS,
    WAVE3_SLUGS,
    WAVE4_SLUGS,
    _load_checkpoint,
    _save_checkpoint,
    slug_work_dir,
)
from backend.config import settings
from backend.db import AtlasDB
from backend.models import PaperRecord, ResearchDepth, utc_now_iso
from backend.sources.openalex import OpenAlexClient
from backend.sources.pubmed import EuropePMCClient
from backend.storage.dossier_store import DossierStore, atomic_write_json


def _merge_papers_preserving_existing(
    existing_papers: list[PaperRecord],
    new_papers: list[PaperRecord],
    run_id: str,
) -> list[PaperRecord]:
    """Non-destructively append newly discovered papers while preserving 100% of existing paper IDs & citations."""
    merged: list[PaperRecord] = list(existing_papers)
    seen_ids = {p.id for p in existing_papers}
    seen_dois = {p.doi.lower() for p in existing_papers if p.doi}
    seen_oa = {p.openalex_id for p in existing_papers if p.openalex_id}
    seen_pmids = {p.pmid for p in existing_papers if p.pmid}
    seen_titles = {_normalize_title_key(p.title) for p in existing_papers if p.title}

    for np in new_papers:
        tkey = _normalize_title_key(np.title)
        if not tkey or np.id in seen_ids or tkey in seen_titles:
            continue
        if np.doi and np.doi.lower() in seen_dois:
            continue
        if np.openalex_id and np.openalex_id in seen_oa:
            continue
        if np.pmid and np.pmid in seen_pmids:
            continue
        seen_ids.add(np.id)
        seen_titles.add(tkey)
        if np.doi:
            seen_dois.add(np.doi.lower())
        if np.openalex_id:
            seen_oa.add(np.openalex_id)
        if np.pmid:
            seen_pmids.add(np.pmid)
        merged.append(np.model_copy(update={"run_id": run_id}))
    return merged


def _write_extraction_chunks(
    slug: str,
    papers: list[PaperRecord],
    *,
    chunk_size: int = 11,
    max_core_papers: int = 44,
) -> list[str]:
    """Emit compact chunk JSON files (~11 papers each) covering the top stratified core papers across all 17 disciplines."""
    chunks_dir = slug_work_dir(slug) / "chunks"
    chunks_dir.mkdir(parents=True, exist_ok=True)
    for old_f in chunks_dir.glob("chunk_*.json"):
        old_f.unlink()

    core_papers = select_stratified_core_papers(papers, target=max_core_papers)
    texts_dir = settings.cache_dir / "texts" / slug
    written: list[str] = []

    for idx in range(0, len(core_papers), chunk_size):
        batch = core_papers[idx : idx + chunk_size]
        items: list[dict[str, Any]] = []
        for p in batch:
            txt = ""
            txt_file = texts_dir / f"{p.id}.txt"
            if txt_file.exists():
                txt = txt_file.read_text(encoding="utf-8")[:4500]
            else:
                txt = (p.abstract or p.title)[:2500]
            items.append(
                {
                    "paper_id": p.id,
                    "title": p.title,
                    "authors": p.authors[:4],
                    "year": p.year,
                    "venue": p.venue,
                    "primary_discipline_hint": p.primary_discipline,
                    "retrieval_track": p.retrieval_track,
                    "study_type_hint": p.study_type_hint,
                    "citation_count": p.citation_count,
                    "text_depth": p.text_depth,
                    "source_text": txt,
                }
            )
        chunk_num = (idx // chunk_size) + 1
        out_path = chunks_dir / f"chunk_{chunk_num}.json"
        atomic_write_json(out_path, {"diagnosis_id": slug, "chunk": chunk_num, "papers": items})
        written.append(str(out_path))
    return written


async def cmd_discover(
    *,
    db: AtlasDB,
    store: DossierStore,
    slugs: list[str],
    force: bool = False,
    deep_survey: bool = False,
    min_survey_papers: int = 120,
    concurrency: int = 3,
) -> dict[str, Any]:
    """Run $0 deterministic literature discovery + Agent 5 analytics across target slugs."""
    oa = OpenAlexClient()
    pm = EuropePMCClient()
    diag_names = {d.id: d.name for d in db.list_diagnoses()}
    checkpoint = _load_checkpoint()

    sem = asyncio.Semaphore(concurrency)
    results: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []

    async def process_one(slug: str) -> None:
        node = db.get_diagnosis(slug)
        if not node:
            errors.append({"slug": slug, "error": "not_found"})
            return
        manifest = store.read_manifest(slug)
        is_audited = bool(
            manifest and manifest.research_level in ("core_hub", "complete_with_tiers")
        )

        if deep_survey:
            if not force and manifest and manifest.paper_count >= min_survey_papers and manifest.research_depth_score is not None:
                bib = store.read_bibliography(slug)
                if bib and not is_audited and not (slug_work_dir(slug) / "chunks" / "chunk_1.json").exists():
                    _write_extraction_chunks(slug, bib[0])
                results.append(
                    {
                        "slug": slug,
                        "status": "skipped_deep_surveyed",
                        "papers": manifest.paper_count,
                        "depth": manifest.research_depth_score,
                    }
                )
                return
        else:
            if not force and is_audited:
                bib = store.read_bibliography(slug)
                if bib and not (slug_work_dir(slug) / "chunks" / "chunk_1.json").exists():
                    _write_extraction_chunks(slug, bib[0])
                results.append({"slug": slug, "status": "skipped_researched", "papers": manifest.paper_count if manifest else 0})
                return
            if not force and manifest and manifest.documents.get("bibliography") and manifest.documents["bibliography"].status in ("preliminary", "ready"):
                bib = store.read_bibliography(slug)
                if bib and not (slug_work_dir(slug) / "chunks" / "chunk_1.json").exists():
                    _write_extraction_chunks(slug, bib[0])
                results.append({"slug": slug, "status": "skipped_preliminary", "papers": manifest.paper_count})
                return

        async with sem:
            try:
                existing_bib = store.read_bibliography(slug) if is_audited else None
                existing_run_id = (manifest.run_id if (manifest and is_audited and manifest.run_id) else "")
                run_id = existing_run_id or (f"survey_{slug[:12]}" if deep_survey else f"wave0_{slug[:12]}")

                new_papers, year_hist = await discover_literature(
                    node=node,
                    run_id=run_id,
                    depth=ResearchDepth.SURVEY if deep_survey else ResearchDepth.STANDARD,
                    deep_survey=deep_survey,
                    openalex=oa,
                    epmc=pm,
                    llm=None,  # $0 external LLM API spend!
                    include_sep=True,
                )

                if is_audited and existing_bib:
                    existing_papers, existing_exts, _ = existing_bib
                    papers = _merge_papers_preserving_existing(existing_papers, new_papers, run_id)
                    extractions = existing_exts
                    preliminary_flag = False
                else:
                    papers = new_papers
                    extractions = []
                    preliminary_flag = True

                analysis = await compute_bibliometric_analysis(
                    node=node,
                    run_id=run_id,
                    papers=papers,
                    extractions=extractions,
                    global_year_histogram=year_hist,
                    db=None,
                    openalex=oa,
                    epmc=pm,
                    is_audited=is_audited,
                )
                edges = db.list_edges_for_diagnosis(slug)
                store.write_bibliography(
                    node=node,
                    run_id=run_id,
                    papers=papers,
                    extractions=extractions,
                    preliminary=preliminary_flag,
                )
                store.write_analysis(
                    node=node,
                    analysis=analysis,
                    edges=edges,
                    diag_names=diag_names,
                    preliminary=preliminary_flag,
                )
                chunks = _write_extraction_chunks(slug, papers) if not is_audited else []
                atomic_write_json(
                    slug_work_dir(slug) / "discovery_meta.json",
                    {
                        "diagnosis_id": slug,
                        "run_id": run_id,
                        "deep_survey": deep_survey,
                        "merged_onto_audited": is_audited,
                        "paper_count": len(papers),
                        "extracted_count": len(extractions),
                        "full_text_count": sum(1 for p in papers if p.text_depth == "full_text"),
                        "research_depth_score": analysis.research_depth.score if analysis.research_depth else None,
                        "global_year_histogram": year_hist,
                        "chunks": chunks,
                        "discovered_at": utc_now_iso(),
                    },
                )
                checkpoint.setdefault("discovered", {})[slug] = {
                    "papers": len(papers),
                    "extracted": len(extractions),
                    "full_text": sum(1 for p in papers if p.text_depth == "full_text"),
                    "cohesion": analysis.citation_matrix.cross_discipline_index,
                    "resolved_edges": analysis.citation_matrix.resolved_reference_edges,
                    "depth_score": analysis.research_depth.score if analysis.research_depth else None,
                    "weird_pct": analysis.weird_analysis.get("weird_pct"),
                    "deep_survey": deep_survey,
                    "at": utc_now_iso(),
                }
                _save_checkpoint(checkpoint)
                rd_val = analysis.research_depth.score if analysis.research_depth else 0.0
                rec = {
                    "slug": slug,
                    "status": "merged_audited" if is_audited else "discovered",
                    "papers": len(papers),
                    "full_text": sum(1 for p in papers if p.text_depth == "full_text"),
                    "cohesion": analysis.citation_matrix.cross_discipline_index,
                    "resolved_edges": analysis.citation_matrix.resolved_reference_edges,
                    "depth_score": rd_val,
                }
                results.append(rec)
                print(
                    f"[discover] {len(results)}/{len(slugs)} {slug} ({rec['status']}): "
                    f"{rec['papers']} papers ({rec['full_text']} OA FT), edges={rec['resolved_edges']}, "
                    f"cohesion={rec['cohesion']}, depth={rd_val}",
                    flush=True,
                )
            except Exception as exc:
                errors.append({"slug": slug, "error": str(exc)})
                print(f"[discover][ERR] {slug}: {exc}", flush=True)

    await asyncio.gather(*(process_one(s) for s in slugs))
    synced = db.sync_dossiers_from_disk(store)
    return {
        "requested": len(slugs),
        "processed": len(results),
        "errors": errors,
        "synced_to_db": synced,
    }


def cmd_status(db: AtlasDB, store: DossierStore) -> dict[str, Any]:
    counts = {"complete_with_tiers": 0, "core_hub": 0, "preliminary": 0, "unresearched": 0}
    level_by_slug: dict[str, str] = {}
    paper_counts: list[int] = []
    depth_scores: list[float] = []
    deep_surveyed_count = 0

    for node in db.list_diagnoses():
        m = store.read_manifest(node.id)
        lvl = m.research_level if m else "unresearched"
        counts[lvl] = counts.get(lvl, 0) + 1
        level_by_slug[node.id] = lvl
        if m:
            paper_counts.append(m.paper_count)
            if m.paper_count >= 120:
                deep_surveyed_count += 1
            if m.research_depth_score is not None:
                depth_scores.append(m.research_depth_score)

    def wave_summary(slugs: list[str]) -> dict[str, Any]:
        ready = [s for s in slugs if level_by_slug.get(s) in ("core_hub", "complete_with_tiers")]
        pending = [s for s in slugs if s not in ready]
        return {"ready": len(ready), "total": len(slugs), "pending": pending}

    return {
        "total_diagnoses": db.count_diagnoses(),
        "counts": counts,
        "total_papers_scanned": sum(paper_counts),
        "median_papers_per_condition": round(statistics.median(paper_counts), 1) if paper_counts else 0.0,
        "deep_surveyed_conditions": deep_surveyed_count,
        "median_research_depth": round(statistics.median(depth_scores), 1) if depth_scores else None,
        "waves": {
            "wave1": wave_summary(WAVE1_FLAGSHIP_SLUGS),
            "wave2": wave_summary(WAVE2_SLUGS),
            "wave3": wave_summary(WAVE3_SLUGS),
            "wave4": wave_summary(WAVE4_SLUGS),
        },
    }
