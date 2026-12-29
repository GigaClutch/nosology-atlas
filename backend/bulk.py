"""Zero-API-Credit Bulk Population CLI for Nosology Atlas.

Separates deterministic Python work (free scholarly discovery, verbatim quote verification,
bibliometric analytics, mechanical citation gates, and atomic Storage v2 commits) from
judgment work (evidence extraction, Executive Hub synthesis, and independent auditing) so
all 100 diagnoses can be populated at $0 external LLM API cost.

Usage:
    python -m backend.bulk status
    python -m backend.bulk discover --all [--limit N] [--force]
    python -m backend.bulk discover --slugs insomnia_disorder specific_phobia
    python -m backend.bulk analyze <slug>
    python -m backend.bulk mech-audit <slug>
    python -m backend.bulk commit <slug>
"""

from __future__ import annotations

import argparse
import asyncio
import json
import re
import sys
from pathlib import Path
from typing import Any

from backend.agents.analysis import build_verified_edges_from_updates, compute_bibliometric_analysis
from backend.agents.audit import (
    RawEpistemicAudit,
    compute_base_scorecard,
    run_mechanical_audit_core_hub,
    run_mechanical_audit_tier,
)
from backend.agents.discovery import (
    _normalize_title_key,
    discover_literature,
    select_stratified_core_papers,
)
from backend.agents.extraction import RawExtractionPayload, verify_verbatim_quote
from backend.agents.nosology import seed_atlas_if_empty
from backend.agents.synthesis import build_evidence_packet
from backend.config import ROOT_DIR, settings
from backend.db import AtlasDB
from backend.models import (
    BPSBreakdown,
    CoreHubReport,
    DisciplinePerspective,
    KeyTakeaway,
    PaperExtraction,
    PaperRecord,
    REPORT_MODULES,
    ReaderLevel,
    ResearchDepth,
    TheoryComparisonRow,
    TierModuleContent,
    TierReport,
    VerbatimExcerpt,
    utc_now_iso,
)
from backend.sources.openalex import OpenAlexClient
from backend.sources.pubmed import EuropePMCClient
from backend.storage.dossier_store import DossierStore, atomic_write_json, atomic_write_text

MODULE_TITLE_MAP = dict(REPORT_MODULES)

WAVE1_FLAGSHIP_SLUGS: list[str] = [
    # 20 high-prevalence / flagship core DSM-5-TR / ICD-11 conditions
    "insomnia_disorder",
    "specific_phobia",
    "alcohol_use_disorder",
    "tobacco_nicotine_use_disorder",
    "social_anxiety_disorder",
    "post_traumatic_stress_disorder",
    "generalized_anxiety_disorder",
    "obsessive_compulsive_disorder",
    "bipolar_i_disorder",
    "bipolar_ii_disorder",
    "schizophrenia",
    "autism_spectrum_disorder",
    "borderline_personality_disorder",
    "panic_disorder",
    "anorexia_nervosa",
    "bulimia_nervosa",
    "binge_eating_disorder",
    "somatic_symptom_disorder",
    "alzheimers_neurocognitive_disorder",
    "persistent_depressive_disorder",
    # 3 flagship contested / emerging constructs
    "occupational_burnout",
    "gaming_disorder",
    "pathological_demand_avoidance",
    # 2 flagship historical constructs
    "hysteria_historical",
    "homosexuality_dsm_historical",
]

WAVE2_SLUGS: list[str] = [
    "specific_learning_disorder",
    "developmental_coordination_disorder",
    "oppositional_defiant_disorder",
    "adjustment_disorder",
    "circadian_rhythm_sleep_wake",
    "cannabis_use_disorder",
    "conduct_disorder",
    "obsessive_compulsive_personality_disorder",
    "nightmare_disorder",
    "hoarding_disorder",
    "avoidant_personality_disorder",
    "premenstrual_dysphoric_disorder",
    "paranoid_personality_disorder",
    "body_dysmorphic_disorder",
    "intermittent_explosive_disorder",
    "antisocial_personality_disorder",
    "seasonal_affective_disorder",
    "agoraphobia",
    "separation_anxiety_disorder",
    "excoriation_disorder",
    "illness_anxiety_disorder",
    "peripartum_postpartum_depression",
    "narcissistic_personality_disorder",
    "acute_stress_disorder",
]

WAVE3_SLUGS: list[str] = [
    "trichotillomania",
    "depersonalization_derealization_disorder",
    "disruptive_mood_dysregulation_disorder",
    "schizotypal_personality_disorder",
    "dissociative_identity_disorder",
    "intellectual_developmental_disorder",
    "prolonged_grief_disorder",
    "opioid_use_disorder",
    "schizoid_personality_disorder",
    "dissociative_amnesia",
    "gambling_disorder",
    "arfid",
    "histrionic_personality_disorder",
    "stimulant_use_disorder",
    "cyclothymic_disorder",
    "dependent_personality_disorder",
    "delirium",
    "tourette_disorder",
    "sedative_hypnotic_use_disorder",
    "kleptomania",
    "gender_dysphoria",
    "vascular_neurocognitive_disorder",
    "selective_mutism",
    "schizoaffective_disorder",
]

WAVE4_SLUGS: list[str] = [
    "functional_neurological_disorder",
    "delusional_disorder",
    "reactive_attachment_disorder",
    "schizophreniform_disorder",
    "brief_psychotic_disorder",
    "catatonia",
    "pyromania",
    "hallucinogen_persisting_perception_disorder",
    "narcolepsy",
    "frontotemporal_neurocognitive_disorder",
    "misophonia",
    "internet_addiction_problematic_use",
    "cognitive_disengagement_syndrome",
    "maladaptive_daydreaming",
    "nonsuicidal_self_injury_disorder",
    "orthorexia_nervosa",
    "attenuated_psychosis_syndrome",
    "moral_injury",
    "sensory_processing_disorder",
    "dementia_praecox_historical",
    "melancholia_historical",
    "monomania_historical",
    "neurasthenia_historical",
    "shell_shock_historical",
]


def bulk_root() -> Path:
    root = settings.cache_dir / "bulk"
    root.mkdir(parents=True, exist_ok=True)
    return root


def slug_work_dir(slug: str) -> Path:
    d = bulk_root() / slug
    d.mkdir(parents=True, exist_ok=True)
    return d


def _load_checkpoint() -> dict[str, Any]:
    cp = bulk_root() / "checkpoint.json"
    if not cp.exists():
        return {"discovered": {}, "analyzed": {}, "committed": {}}
    return json.loads(cp.read_text(encoding="utf-8"))


def _save_checkpoint(data: dict[str, Any]) -> None:
    atomic_write_json(bulk_root() / "checkpoint.json", data)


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
    """Emit compact chunk JSON files (~11 papers each) covering the top stratified core papers across all 7 disciplines."""
    chunks_dir = slug_work_dir(slug) / "chunks"
    chunks_dir.mkdir(parents=True, exist_ok=True)
    # Remove stale chunks from earlier runs before writing fresh stratified chunks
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
    """Run $0 deterministic literature discovery + Agent 5 analytics across target slugs.

    In `deep_survey=True` mode:
    - Surveys ~200-340 verified works via high-precision OpenAlex `title_and_abstract.search` + PubMed/PMC + SEP.
    - For already-audited hubs (`core_hub` / `complete_with_tiers`), performs a NON-DESTRUCTIVE MERGE
      preserving 100% of existing papers, citations, extractions, `main.md`, `audit.json`, and tiers,
      while expanding the bibliography, citation matrix, and Research Depth Score!
    - For preliminary/unresearched conditions, writes the deep survey catalog and selects the top 44
      stratified cross-disciplinary core works into `chunks/chunk_{1..4}.json`.
    """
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
                    # NON-DESTRUCTIVE MERGE: preserve all existing papers, IDs, extractions, main.md, audit.json & tiers!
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


def _bundle_source_texts(slug: str) -> dict[str, str]:
    """Extract embedded SOURCE_TEXT blocks from a committed handoff bundle for fresh-clone quote checks (Finding #13)."""
    bundle = ROOT_DIR / "handoff" / "outbox" / slug / "01_extraction_bundle.md"
    if not bundle.exists():
        return {}
    pattern = r"- \*\*paper_id:\*\* `(P-[A-F0-9]+)`[\s\S]*?```text\n([\s\S]*?)\n```"
    return dict(re.findall(pattern, bundle.read_text(encoding="utf-8")))


async def cmd_analyze(
    db: AtlasDB,
    store: DossierStore,
    slug: str,
    *,
    persist_edges: bool = True,
    default_model_used: str = "",
) -> dict[str, Any]:
    """Validate extraction JSONs, run hard programmatic verbatim quote verification, compute full Agent 5 analytics, and emit evidence_packet.md."""
    node = db.get_diagnosis(slug)
    if not node:
        raise KeyError(f"Diagnosis '{slug}' not found.")
    bib = store.read_bibliography(slug)
    if not bib:
        raise ValueError(f"No bibliography found for '{slug}'. Run `bulk discover --slugs {slug}` first.")
    papers, _, _ = bib
    paper_by_id = {p.id: p for p in papers}
    wdir = slug_work_dir(slug)

    meta_path = wdir / "discovery_meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    run_id = str(meta.get("run_id") or f"bulk_{slug[:12]}")
    raw_hist = meta.get("global_year_histogram") or {}
    year_hist = {int(k): int(v) for k, v in raw_hist.items()}

    # Collect raw extractions from extractions.json and/or extractions/*.json
    raw_items: list[dict[str, Any]] = []
    single_file = wdir / "extractions.json"
    if single_file.exists():
        loaded = json.loads(single_file.read_text(encoding="utf-8"))
        if isinstance(loaded, list):
            raw_items.extend(loaded)
        elif isinstance(loaded, dict) and isinstance(loaded.get("extractions"), list):
            raw_items.extend(loaded["extractions"])
    ext_dir = wdir / "extractions"
    if ext_dir.exists():
        for jf in sorted(ext_dir.glob("*.json")):
            loaded = json.loads(jf.read_text(encoding="utf-8"))
            if isinstance(loaded, list):
                raw_items.extend(loaded)
            elif isinstance(loaded, dict):
                if isinstance(loaded.get("extractions"), list):
                    raw_items.extend(loaded["extractions"])
                elif loaded.get("paper_id"):
                    raw_items.append(loaded)

    if not raw_items:
        raise ValueError(
            f"No extraction JSON files found under {wdir}/extractions.json or {wdir}/extractions/*.json"
        )

    texts_dir = settings.cache_dir / "texts" / slug
    bundle_texts = _bundle_source_texts(slug)
    extractions_by_id: dict[str, PaperExtraction] = {}
    quotes_total = 0
    quotes_verified = 0

    for item in raw_items:
        pid = str(item.get("paper_id") or "").strip()
        if pid not in paper_by_id:
            continue
        paper = paper_by_id[pid]
        payload = RawExtractionPayload.model_validate(item)

        # Load exact source text for HARD programmatic verbatim quote verification:
        # 1. Local full-text cache -> 2. Committed handoff bundle excerpt -> 3. Abstract/title
        txt_file = texts_dir / f"{pid}.txt"
        if txt_file.exists():
            source_text = txt_file.read_text(encoding="utf-8")
        elif pid in bundle_texts:
            source_text = bundle_texts[pid]
        else:
            source_text = paper.abstract or paper.title

        verified_excerpts: list[VerbatimExcerpt] = []
        for ex in payload.verbatim_excerpts[:3]:
            q_txt = str(ex.get("quote") or "").strip()
            ctx = str(ex.get("context") or "").strip()
            if len(q_txt) < 15:
                continue
            ok = verify_verbatim_quote(q_txt, source_text)
            quotes_total += 1
            if ok:
                quotes_verified += 1
            verified_excerpts.append(VerbatimExcerpt(quote=q_txt[:500], context=ctx[:240], verified=ok))

        # Update paper's discipline from validated extraction
        paper.primary_discipline = payload.primary_discipline
        paper.secondary_disciplines = payload.secondary_disciplines

        item_model = str(item.get("model_used") or default_model_used or "antigravity-bulk-agent").strip()
        extractions_by_id[pid] = PaperExtraction(
            paper_id=pid,
            diagnosis_id=slug,
            run_id=run_id,
            primary_discipline=payload.primary_discipline,
            secondary_disciplines=payload.secondary_disciplines,
            epistemic_tier=payload.epistemic_tier,
            study_design=payload.study_design,
            sample_size=payload.sample_size,
            population_region=payload.population_region,
            bps_bio=payload.bps_bio,
            bps_psycho=payload.bps_psycho,
            bps_social=payload.bps_social,
            validity_stance=payload.validity_stance,
            controversy_themes=payload.controversy_themes[:8],
            key_findings=payload.key_findings[:6],
            fringe_or_heterodox_theories=payload.fringe_or_heterodox_theories[:4],
            comorbidity_mentions=payload.comorbidity_mentions[:6],
            verbatim_excerpts=verified_excerpts,
            model_used=item_model,
        )

    extractions = list(extractions_by_id.values())
    oa = OpenAlexClient()
    pm = EuropePMCClient()
    diag_names = {d.id: d.name for d in db.list_diagnoses()}

    analysis = await compute_bibliometric_analysis(
        node=node,
        run_id=run_id,
        papers=papers,
        extractions=extractions,
        global_year_histogram=year_hist,
        db=db,
        openalex=oa,
        epmc=pm,
        persist_edges=persist_edges,
    )
    if persist_edges:
        edges = db.list_edges_for_diagnosis(slug)
    else:
        edges = build_verified_edges_from_updates(slug, analysis.comorbidity_updates)
    store.write_bibliography(
        node=node, run_id=run_id, papers=papers, extractions=extractions, preliminary=False
    )
    store.write_analysis(
        node=node, analysis=analysis, edges=edges, diag_names=diag_names, preliminary=False
    )

    packet = build_evidence_packet(node, papers, extractions, analysis)
    packet_path = wdir / "evidence_packet.md"
    atomic_write_text(packet_path, packet)

    cp = _load_checkpoint()
    cp.setdefault("analyzed", {})[slug] = {
        "extracted_papers": len(extractions),
        "quotes_verified": quotes_verified,
        "quotes_total": quotes_total,
        "validity_index": analysis.validity_index,
        "controversy_index": analysis.controversy_index,
        "at": utc_now_iso(),
    }
    _save_checkpoint(cp)

    return {
        "diagnosis_id": slug,
        "papers": len(papers),
        "extractions": len(extractions),
        "quotes_verified": quotes_verified,
        "quotes_total": quotes_total,
        "quote_pass_rate": round(quotes_verified / quotes_total, 4) if quotes_total else 1.0,
        "validity_index": analysis.validity_index,
        "controversy_index": analysis.controversy_index,
        "cohesion": analysis.citation_matrix.cross_discipline_index,
        "evidence_packet": str(packet_path),
    }


def _parse_hub_draft(slug: str, run_id: str, analysis: Any, draft_data: dict[str, Any]) -> CoreHubReport:
    raw_takeaways = draft_data.get("key_takeaways") or []
    by_dim: dict[str, KeyTakeaway] = {}
    for item in raw_takeaways:
        did = str(item.get("dimension_id") or item.get("module_id") or "").strip()
        if did in MODULE_TITLE_MAP:
            cites = [str(c).strip().strip("[]") for c in (item.get("citations") or []) if str(c).strip()]
            by_dim[did] = KeyTakeaway(
                dimension_id=did,
                title=MODULE_TITLE_MAP[did],
                takeaway=str(item.get("takeaway") or "").strip(),
                citations=cites[:6],
            )
    ordered_takeaways = [by_dim[mid] for mid, _ in REPORT_MODULES if mid in by_dim]
    perspectives = [DisciplinePerspective.model_validate(p) for p in (draft_data.get("discipline_perspectives") or [])]
    theories = [TheoryComparisonRow.model_validate(t) for t in (draft_data.get("theory_comparisons") or [])]
    return CoreHubReport(
        diagnosis_id=slug,
        run_id=run_id,
        overview_md=str(draft_data.get("overview_md") or "").strip(),
        key_takeaways=ordered_takeaways,
        discipline_perspectives=perspectives,
        theory_comparisons=theories,
        validity_index=analysis.validity_index if analysis.validity_index is not None else 50.0,
        controversy_index=analysis.controversy_index if analysis.controversy_index is not None else 50.0,
        bps_overall=analysis.bps_overall or BPSBreakdown(bio=0.34, psycho=0.33, social=0.33),
        interdisciplinary_cohesion=analysis.citation_matrix.cross_discipline_index,
        model_used=str(draft_data.get("model_used") or "antigravity-bulk-agent"),
        prompt_version="hub-bulk-v2",
        revision_count=int(draft_data.get("revision_count") or 0),
    )


def cmd_mech_audit(db: AtlasDB, store: DossierStore, slug: str) -> dict[str, Any]:
    """Hard mechanical gate on hub_draft.json; emits compact audit_bundle.md for independent auditor."""
    node = db.get_diagnosis(slug)
    if not node:
        raise KeyError(f"Diagnosis '{slug}' not found.")
    bib = store.read_bibliography(slug)
    an = store.read_analysis(slug)
    if not bib or not an:
        raise ValueError(f"Run `bulk analyze {slug}` before `bulk mech-audit {slug}`.")
    papers, extractions, _ = bib
    analysis = an[0]
    wdir = slug_work_dir(slug)
    draft_path = wdir / "hub_draft.json"
    if not draft_path.exists():
        raise ValueError(f"Missing {draft_path}")

    draft_data = json.loads(draft_path.read_text(encoding="utf-8"))
    hub = _parse_hub_draft(slug, analysis.run_id, analysis, draft_data)
    mech, flagged = run_mechanical_audit_core_hub(
        hub=hub, papers=papers, extractions=extractions, analysis=analysis
    )

    passed = (len(mech.invalid_citation_ids) == 0) and mech.all_modules_present and len(hub.overview_md) >= 160
    # Emit compact audit_bundle.md for independent fresh-context Auditor subagent
    # Include all deep-extracted papers plus any additional papers cited in hub_draft.json
    import re as _re

    cited_in_hub: set[str] = set(_re.findall(r"P-[A-F0-9]{6,12}", json.dumps(draft_data)))
    ext_by_id = {e.paper_id: e for e in extractions}
    rd_str = (
        f"{analysis.research_depth.score}/100 ({analysis.research_depth.tier})"
        if analysis.research_depth
        else "N/A"
    )
    digest_lines = [
        f"# Independent Audit Bundle: {node.name} (`{slug}`)",
        f"- Status: `{node.status.value}` | Papers Surveyed: {len(papers)} | Deep Extracted: {len(extractions)} | Research Depth: {rd_str}",
        f"- Mechanical Gate: citations {mech.citations_valid}/{mech.citations_total} "
        f"({round(mech.citation_pass_rate * 100, 1)}%), verbatim quotes {mech.quotes_verified}/{mech.quotes_total} "
        f"({round(mech.quote_pass_rate * 100, 1)}%), missing_modules={mech.missing_modules}",
        f"- Analytics: Validity={analysis.validity_index}, Controversy={analysis.controversy_index}, "
        f"Cohesion={analysis.citation_matrix.cross_discipline_index} ({analysis.citation_matrix.resolved_reference_edges} links), "
        f"WEIRD={analysis.weird_analysis.get('weird_pct')}%",
        "",
        "## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)",
    ]
    for p in papers:
        ext = ext_by_id.get(p.id)
        if ext:
            f_txt = "; ".join(f.claim[:150] for f in ext.key_findings[:3])
            q_txt = " | ".join(f'"{q.quote[:140]}"' for q in ext.verbatim_excerpts if q.verified)
            digest_lines.append(
                f"- [{p.id}] ({p.year}) {p.title[:110]} | disc={p.primary_discipline} | tier={ext.epistemic_tier.value} "
                f"| findings: {f_txt}" + (f" | quotes: {q_txt}" if q_txt else "")
            )
        elif p.id in cited_in_hub:
            digest_lines.append(f"- [{p.id}] ({p.year}) {p.title[:110]} | abstract: {p.abstract[:220]}")

    digest_lines.extend(
        [
            "",
            "## Executive Hub Draft To Audit",
            "### Overview",
            hub.overview_md,
            "",
            "### 11 Key Takeaways",
            *(f"- **{kt.dimension_id}** ({kt.title}): {kt.takeaway} {kt.citations}" for kt in hub.key_takeaways),
            "",
            "### Discipline Perspectives",
            *(f"- **{dp.discipline}**: {dp.framing} | Methods: {dp.primary_methods} | Blind spots: {dp.blind_spots}" for dp in hub.discipline_perspectives),
            "",
            "### Theory Comparisons",
            *(f"- **{tc.theory_name}** [{tc.tier.value}]: {tc.core_claim} | Evidence: {tc.evidence_status} | Mainstream: {tc.mainstream_response}" for tc in hub.theory_comparisons),
        ]
    )
    bundle_path = wdir / "audit_bundle.md"
    atomic_write_text(bundle_path, "\n".join(digest_lines))

    return {
        "diagnosis_id": slug,
        "passed": passed,
        "invalid_citation_ids": mech.invalid_citation_ids,
        "flagged_sections": flagged,
        "citations_valid": mech.citations_valid,
        "citations_total": mech.citations_total,
        "quotes_verified": mech.quotes_verified,
        "quotes_total": mech.quotes_total,
        "audit_bundle": str(bundle_path),
    }


def cmd_commit(db: AtlasDB, store: DossierStore, slug: str) -> dict[str, Any]:
    """Enforce hard mechanical gates, assemble final AuditScorecard, commit atomically to DossierStore, and sync SQLite."""
    node = db.get_diagnosis(slug)
    if not node:
        raise KeyError(f"Diagnosis '{slug}' not found.")
    bib = store.read_bibliography(slug)
    an = store.read_analysis(slug)
    if not bib or not an:
        raise ValueError(f"Missing bibliography/analysis for '{slug}'.")
    papers, extractions, _ = bib
    analysis = an[0]
    wdir = slug_work_dir(slug)

    hub_path = wdir / "hub_draft.json"
    audit_path = wdir / "audit_draft.json"
    if not hub_path.exists():
        raise ValueError(f"Missing {hub_path}")
    if not audit_path.exists():
        raise ValueError(f"Missing {audit_path} (independent audit required before commit!)")

    hub = _parse_hub_draft(slug, analysis.run_id, analysis, json.loads(hub_path.read_text(encoding="utf-8")))
    mech, flagged = run_mechanical_audit_core_hub(
        hub=hub, papers=papers, extractions=extractions, analysis=analysis
    )
    if mech.invalid_citation_ids:
        raise ValueError(f"HARD GATE FAILED: invalid citations in {slug}: {mech.invalid_citation_ids}")
    if not mech.all_modules_present:
        raise ValueError(f"HARD GATE FAILED: missing takeaways in {slug}: {mech.missing_modules}")

    raw_audit_json = json.loads(audit_path.read_text(encoding="utf-8"))
    raw_ep = RawEpistemicAudit.model_validate(raw_audit_json)
    if len(raw_ep.claim_spot_checks) < 6:
        raise ValueError(
            f"HARD GATE FAILED: audit for '{slug}' has only {len(raw_ep.claim_spot_checks)} claim spot-checks (minimum 6 required)."
        )
    unsupported_checks = [sc for sc in raw_ep.claim_spot_checks if sc.verdict == "unsupported"]
    if unsupported_checks:
        raise ValueError(
            f"HARD GATE FAILED: audit for '{slug}' flagged {len(unsupported_checks)} unsupported claim(s); repair before commit."
        )
    scorecard, _ = compute_base_scorecard(
        diagnosis_id=slug,
        run_id=analysis.run_id,
        mech=mech,
        raw_epistemic=raw_ep,
        papers=papers,
        auto_repaired=hub.revision_count > 0,
    )
    scorecard.models_used = {
        "synthesis": hub.model_used or "antigravity-bulk-agent",
        "audit": str(raw_audit_json.get("model_used") or "independent-auditor"),
    }

    _, main_sha = store.write_core_hub(node=node, hub=hub, mark_existing_tiers_stale=True)
    manifest = store.write_audit(diagnosis_id=slug, scope="base", scorecard=scorecard)

    # Also commit any optional on-demand tier drafts present (tier_novice.json, tier_intermediate.json, tier_expert.json)
    tiers_committed: list[str] = []
    for lvl in (ReaderLevel.NOVICE, ReaderLevel.INTERMEDIATE, ReaderLevel.EXPERT):
        t_path = wdir / f"tier_{lvl.value}.json"
        if not t_path.exists():
            continue
        t_raw = json.loads(t_path.read_text(encoding="utf-8"))
        t_mods = [
            TierModuleContent(
                module_id=m["module_id"],
                title=MODULE_TITLE_MAP.get(m["module_id"], m.get("title", "")),
                summary_takeaway=m.get("summary_takeaway", ""),
                body_md=m["body_md"],
                key_citations=[str(c).strip().strip("[]") for c in m.get("key_citations", []) if str(c).strip()],
            )
            for m in t_raw.get("modules", [])
            if m.get("module_id") in MODULE_TITLE_MAP
        ]
        t_rep = TierReport(
            diagnosis_id=slug,
            run_id=f"tier_{lvl.value[:3]}_{analysis.run_id[-8:]}",
            tier=lvl,
            executive_summary_md=str(t_raw.get("executive_summary_md") or "").strip(),
            modules=t_mods,
            based_on_main_sha256=main_sha,
            model_used=str(t_raw.get("model_used") or "antigravity-bulk-agent"),
            prompt_version=f"tier-{lvl.value}-bulk-v2",
        )
        t_mech, _ = run_mechanical_audit_tier(
            tier_report=t_rep, papers=papers, extractions=extractions, analysis=analysis
        )
        if t_mech.invalid_citation_ids:
            raise ValueError(f"HARD GATE FAILED in {slug}/{lvl.value}: {t_mech.invalid_citation_ids}")
        store.write_tier(node=node, tier_report=t_rep)
        t_audit_path = wdir / f"audit_{lvl.value}.json"
        if t_audit_path.exists():
            t_raw_ep = RawEpistemicAudit.model_validate(json.loads(t_audit_path.read_text(encoding="utf-8")))
            t_sc, _ = compute_base_scorecard(
                diagnosis_id=slug, run_id=t_rep.run_id, mech=t_mech, raw_epistemic=t_raw_ep, papers=papers
            )
            manifest = store.write_audit(diagnosis_id=slug, scope=lvl.value, scorecard=t_sc)
        tiers_committed.append(lvl.value)

    synced = db.sync_dossiers_from_disk(store)
    cp = _load_checkpoint()
    cp.setdefault("committed", {})[slug] = {
        "score": scorecard.overall_score,
        "grade": scorecard.grade,
        "depth_score": manifest.research_depth_score,
        "tiers": tiers_committed,
        "at": utc_now_iso(),
    }
    _save_checkpoint(cp)

    return {
        "diagnosis_id": slug,
        "research_level": manifest.research_level,
        "audit_score": scorecard.overall_score,
        "audit_grade": scorecard.grade,
        "research_depth_score": manifest.research_depth_score,
        "citations": f"{mech.citations_valid}/{mech.citations_total}",
        "quotes": f"{mech.quotes_verified}/{mech.quotes_total}",
        "tiers_committed": tiers_committed,
        "synced_to_db": synced,
    }


def cmd_status(db: AtlasDB, store: DossierStore) -> dict[str, Any]:
    import statistics as _stats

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
        "median_papers_per_condition": round(_stats.median(paper_counts), 1) if paper_counts else 0.0,
        "deep_surveyed_conditions": deep_surveyed_count,
        "median_research_depth": round(_stats.median(depth_scores), 1) if depth_scores else None,
        "waves": {
            "wave1": wave_summary(WAVE1_FLAGSHIP_SLUGS),
            "wave2": wave_summary(WAVE2_SLUGS),
            "wave3": wave_summary(WAVE3_SLUGS),
            "wave4": wave_summary(WAVE4_SLUGS),
        },
    }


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
                return new + s[len(old):]
        return s

    # Clean DOI prefix if stored as URL
    if p.doi:
        clean_doi = p.doi.strip()
        for pref in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "http://dx.doi.org/"):
            if clean_doi.lower().startswith(pref):
                clean_doi = clean_doi[len(pref):]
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

    # Ensure primary URL is reliable HTTPS (prefer PubMed when PMID is present if URL was missing/broken)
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
    import statistics as _stats
    import httpx

    nodes = {d.id: d for d in db.list_diagnoses()}
    diag_names = {d.id: d.name for d in nodes.values()}

    # 1. Scan all dossiers on disk and collect zero-citation PMIDs and DOIs
    loaded: dict[str, tuple[list[PaperRecord], list[PaperExtraction], str, bool]] = {}
    pre_url_fixes: dict[str, int] = {}
    need_pmids: set[str] = set()
    need_dois: set[str] = set()

    for slug, node in nodes.items():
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

        # Batch PMIDs (50 per query)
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

        # Batch DOIs (20 per query)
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

    # 2. Apply repairs and rewrite modified dossiers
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

        # Keep analysis.json corpus_stats citation totals synchronized
        an = store.read_analysis(slug)
        if an:
            analysis, verified_edges, _, an_prelim = an
            cites_list = [p.citation_count for p in papers]
            analysis.corpus_stats["total_citations"] = int(sum(cites_list))
            analysis.corpus_stats["median_citations"] = round(float(_stats.median(cites_list)), 1) if cites_list else 0.0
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

        # Snapshot pre-write main/tier metadata so we preserve truthful staleness accurately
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

        # Write scored bibliography without blindly overwriting historical provenance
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
            # Analysis reflects current bibliography corpus_stats when total_papers matches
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

            # Check main hub, tiers, and audit: if bibliography expanded past the synthesis corpus (e.g. 44 -> 300),
            # or contains off-topic citations flagged by Agent 2.5, mark stale truthfully!
            main_entry = manifest.documents.get("main")
            if main_entry and main_entry.status in ("ready", "stale"):
                prev_main = prev_docs.get("main")
                orig_count = (
                    (prev_main.source_bib_paper_count if prev_main else None)
                    or (len(exts) if len(exts) > 0 and len(papers) > len(exts) + 25 else len(papers))
                )
                bib_expanded = len(papers) > orig_count + 25
                # Check if any deeply extracted paper was flagged peripheral_off_topic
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
    import statistics as _stats
    from collections import defaultdict as _defaultdict
    from backend.agents.analysis import (
        _avg_bps,
        _era_label,
        compute_comorbidity_edges,
        compute_extraction_scores,
        compute_research_depth,
        compute_weird_analysis,
    )
    from backend.models import BPSBreakdown, ComorbidityEdge, Discipline

    all_nodes = db.list_diagnoses()
    nodes_by_id = {d.id: d for d in all_nodes}
    diag_names = {d.id: d.name for d in all_nodes}
    disc_order = [d.value for d in Discipline]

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

        # 1. Finding #9: remove retired SEP error page (P-328EB3EB9A / "Document Retired") and clear invented SEP citations/geo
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

        # Determine truthful preliminary status for bibliography & analysis
        is_prelim = len(clean_exts) == 0 and not has_hub
        prev_bib_status = prev_docs.get("bibliography").status if prev_docs.get("bibliography") else ""
        if is_prelim and prev_bib_status != "preliminary":
            prelim_bibs_reset += 1
            bib_changed = True

        # Re-read analysis & recompute affected fields cleanly
        an_res = store.read_analysis(slug)
        an_changed = False
        recomputed_edges: list[ComorbidityEdge] = []
        if an_res:
            analysis, old_verified_edges, _, old_an_prelim = an_res

            cites = [p.citation_count for p in clean_papers]
            full_text_count = sum(1 for p in clean_papers if p.text_depth == "full_text")
            abstract_only_count = sum(1 for p in clean_papers if p.text_depth == "abstract_only")
            disc_counts = {d: 0 for d in disc_order}
            for p in clean_papers:
                disc_counts[p.primary_discipline] = disc_counts.get(p.primary_discipline, 0) + 1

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
            new_corpus_stats["median_citations"] = round(float(_stats.median(cites)), 1) if cites else 0.0

            # Finding #7 + #9: recompute validity/controversy/BPS cleanly (None when unextracted!)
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
                new_bps_era: dict[str, BPSBreakdown] = {}
                new_corpus_stats["bps_framing_divergence"] = 0.0
            elif len(clean_exts) != len(exts):
                paper_by_id = {p.id: p for p in clean_papers}
                new_bps = _avg_bps(clean_exts)
                by_d: dict[str, list[PaperExtraction]] = _defaultdict(list)
                by_e: dict[str, list[PaperExtraction]] = _defaultdict(list)
                for ex in clean_exts:
                    by_d[ex.primary_discipline].append(ex)
                    pp = paper_by_id.get(ex.paper_id)
                    by_e[_era_label(pp.year if pp else None)].append(ex)
                new_bps_disc = {d: b for d, items in by_d.items() if (b := _avg_bps(items)) is not None}
                new_bps_era = {
                    era: b
                    for era in ("Pre-2000", "2000–2014", "2015–Present")
                    if by_e.get(era) and (b := _avg_bps(by_e[era])) is not None
                }
                if len(new_bps_disc) >= 2:
                    b_sd = _stats.pstdev([v.bio for v in new_bps_disc.values()])
                    p_sd = _stats.pstdev([v.psycho for v in new_bps_disc.values()])
                    s_sd = _stats.pstdev([v.social for v in new_bps_disc.values()])
                    new_corpus_stats["bps_framing_divergence"] = round(min(100.0, ((b_sd + p_sd + s_sd) / 3.0) * 300.0), 1)
                else:
                    new_corpus_stats["bps_framing_divergence"] = 0.0
            else:
                new_bps = analysis.bps_overall
                new_bps_disc = analysis.bps_by_discipline
                new_bps_era = analysis.bps_by_era

            # Finding #8: rebuild strict literature-verified comorbidities from clean_exts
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
                    "weird_analysis": new_weird,
                    "validity_index": new_val,
                    "controversy_index": new_cont,
                    "bps_overall": new_bps,
                    "bps_by_discipline": new_bps_disc,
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

    # Replace literature_verified edges in SQLite cleanly with strictly matched set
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


def main() -> None:
    parser = argparse.ArgumentParser(prog="nosology-bulk", description="Zero-API-credit bulk dossier CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Show catalog-wide dossier coverage status")
    sub.add_parser(
        "repair-citations",
        help="Backfill zero citation counts via Europe PMC and normalize broken http/DOI links across all dossiers",
    )
    sub.add_parser(
        "audit-relevance",
        help="Run Agent 2.5 primary relevance triage across all 100 dossiers ($0) and sync truthful page freshness provenance",
    )
    sub.add_parser(
        "repair-audit-data",
        help="Deterministic $0 data repair across all 100 dossiers (SEP cleanup, strict comorbidities, blank unextracted scores, preliminary statuses)",
    )

    disc = sub.add_parser("discover", help="Run $0 discovery + preliminary analysis + extraction chunks")
    disc.add_argument("--all", action="store_true", help="Discover all conditions in catalog")
    disc.add_argument("--wave1", action="store_true", help="Discover the 25 Wave 1 flagship conditions")
    disc.add_argument("--wave2", action="store_true", help="Discover the 24 Wave 2 conditions")
    disc.add_argument("--wave3", action="store_true", help="Discover the 24 Wave 3 conditions")
    disc.add_argument("--wave4", action="store_true", help="Discover the 24 Wave 4 conditions")
    disc.add_argument("--slugs", nargs="+", default=[], help="Specific diagnosis slugs to discover")
    disc.add_argument("--limit", type=int, default=0, help="Optional cap on number of diagnoses")
    disc.add_argument("--concurrency", type=int, default=3, help="Concurrent diagnoses (default: 3 polite)")
    disc.add_argument("--deep-survey", action="store_true", help="Run high-precision 200-340 paper deep survey")
    disc.add_argument("--force", action="store_true", help="Re-discover even if preliminary/ready exists")

    an = sub.add_parser("analyze", help="Validate extractions, verify quotes, compute Agent 5 analytics & evidence packet")
    an.add_argument("slug", help="Diagnosis slug")

    ma = sub.add_parser("mech-audit", help="Run hard mechanical gate on hub_draft.json and emit audit_bundle.md")
    ma.add_argument("slug", help="Diagnosis slug")

    cm = sub.add_parser("commit", help="Validate gates and atomically commit dossier to Storage v2 + SQLite")
    cm.add_argument("slug", help="Diagnosis slug")

    args = parser.parse_args()
    db = AtlasDB()
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=True)
    store = DossierStore()

    if args.cmd == "status":
        print(json.dumps(cmd_status(db, store), indent=2))
        return

    if args.cmd == "repair-citations":
        print(json.dumps(asyncio.run(cmd_repair_citations(db, store)), indent=2))
        return

    if args.cmd == "audit-relevance":
        print(json.dumps(cmd_audit_relevance(db, store), indent=2))
        return

    if args.cmd == "repair-audit-data":
        print(json.dumps(cmd_repair_audit_data(db, store), indent=2))
        return

    if args.cmd == "discover":
        if args.all:
            targets = [d.id for d in db.list_diagnoses()]
        elif args.wave1:
            targets = list(WAVE1_FLAGSHIP_SLUGS)
        elif args.wave2:
            targets = list(WAVE2_SLUGS)
        elif args.wave3:
            targets = list(WAVE3_SLUGS)
        elif args.wave4:
            targets = list(WAVE4_SLUGS)
        elif args.slugs:
            targets = list(args.slugs)
        else:
            parser.error("Provide --all, --wave1, --wave2, --wave3, --wave4, or --slugs ...")
        if args.limit and args.limit > 0:
            targets = targets[: args.limit]
        res = asyncio.run(
            cmd_discover(
                db=db,
                store=store,
                slugs=targets,
                force=args.force,
                deep_survey=args.deep_survey,
                concurrency=args.concurrency,
            )
        )
        print(json.dumps(res, indent=2))
        return

    if args.cmd == "analyze":
        res = asyncio.run(cmd_analyze(db, store, args.slug))
        print(json.dumps(res, indent=2))
        return

    if args.cmd == "mech-audit":
        res = cmd_mech_audit(db, store, args.slug)
        print(json.dumps(res, indent=2))
        if not res["passed"]:
            sys.exit(2)
        return

    if args.cmd == "commit":
        res = cmd_commit(db, store, args.slug)
        print(json.dumps(res, indent=2))
        return


if __name__ == "__main__":
    main()
