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
import sys
from pathlib import Path
from typing import Any

from backend.agents.analysis import compute_bibliometric_analysis
from backend.agents.audit import (
    RawEpistemicAudit,
    compute_base_scorecard,
    run_mechanical_audit_core_hub,
    run_mechanical_audit_tier,
)
from backend.agents.discovery import discover_literature
from backend.agents.extraction import RawExtractionPayload, verify_verbatim_quote
from backend.agents.nosology import seed_atlas_if_empty
from backend.agents.synthesis import build_evidence_packet
from backend.config import settings
from backend.db import AtlasDB
from backend.models import (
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


def _write_extraction_chunks(slug: str, papers: list[PaperRecord], chunk_size: int = 11) -> list[str]:
    """Emit compact chunk JSON files (~10–12 papers each) for extraction workers."""
    chunks_dir = slug_work_dir(slug) / "chunks"
    chunks_dir.mkdir(parents=True, exist_ok=True)
    texts_dir = settings.cache_dir / "texts" / slug
    written: list[str] = []

    for idx in range(0, len(papers), chunk_size):
        batch = papers[idx : idx + chunk_size]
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
    concurrency: int = 2,
) -> dict[str, Any]:
    """Run $0 deterministic literature discovery + preliminary Agent 5 analytics across target slugs."""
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
        if not force and manifest and manifest.research_level in ("core_hub", "complete_with_tiers"):
            # Ensure chunks exist even if already migrated/researched
            bib = store.read_bibliography(slug)
            if bib and not (slug_work_dir(slug) / "chunks" / "chunk_1.json").exists():
                _write_extraction_chunks(slug, bib[0])
            results.append({"slug": slug, "status": "skipped_researched", "papers": manifest.paper_count})
            return
        if not force and manifest and manifest.documents.get("bibliography") and manifest.documents["bibliography"].status in ("preliminary", "ready"):
            bib = store.read_bibliography(slug)
            if bib and not (slug_work_dir(slug) / "chunks" / "chunk_1.json").exists():
                _write_extraction_chunks(slug, bib[0])
            results.append({"slug": slug, "status": "skipped_preliminary", "papers": manifest.paper_count})
            return

        async with sem:
            try:
                run_id = f"wave0_{slug[:12]}"
                papers, year_hist = await discover_literature(
                    node=node,
                    run_id=run_id,
                    depth=ResearchDepth.STANDARD,
                    openalex=oa,
                    epmc=pm,
                    llm=None,  # $0 external LLM API spend!
                    include_sep=True,
                )
                analysis = await compute_bibliometric_analysis(
                    node=node,
                    run_id=run_id,
                    papers=papers,
                    extractions=[],
                    global_year_histogram=year_hist,
                    db=None,
                    openalex=oa,
                    epmc=pm,
                )
                edges = db.list_edges_for_diagnosis(slug)
                store.write_bibliography(
                    node=node, run_id=run_id, papers=papers, extractions=[], preliminary=True
                )
                store.write_analysis(
                    node=node, analysis=analysis, edges=edges, diag_names=diag_names, preliminary=True
                )
                chunks = _write_extraction_chunks(slug, papers)
                atomic_write_json(
                    slug_work_dir(slug) / "discovery_meta.json",
                    {
                        "diagnosis_id": slug,
                        "run_id": run_id,
                        "paper_count": len(papers),
                        "full_text_count": sum(1 for p in papers if p.text_depth == "full_text"),
                        "global_year_histogram": year_hist,
                        "chunks": chunks,
                        "discovered_at": utc_now_iso(),
                    },
                )
                checkpoint.setdefault("discovered", {})[slug] = {
                    "papers": len(papers),
                    "full_text": sum(1 for p in papers if p.text_depth == "full_text"),
                    "cohesion": analysis.citation_matrix.cross_discipline_index,
                    "weird_pct": analysis.weird_analysis.get("weird_pct"),
                    "at": utc_now_iso(),
                }
                _save_checkpoint(checkpoint)
                rec = {
                    "slug": slug,
                    "status": "discovered",
                    "papers": len(papers),
                    "full_text": sum(1 for p in papers if p.text_depth == "full_text"),
                    "cohesion": analysis.citation_matrix.cross_discipline_index,
                }
                results.append(rec)
                print(
                    f"[discover] {len(results)}/{len(slugs)} {slug}: "
                    f"{rec['papers']} papers ({rec['full_text']} OA full-text), cohesion={rec['cohesion']}",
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


async def cmd_analyze(db: AtlasDB, store: DossierStore, slug: str) -> dict[str, Any]:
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
    extractions_by_id: dict[str, PaperExtraction] = {}
    quotes_total = 0
    quotes_verified = 0

    for item in raw_items:
        pid = str(item.get("paper_id") or "").strip()
        if pid not in paper_by_id:
            continue
        paper = paper_by_id[pid]
        payload = RawExtractionPayload.model_validate(item)

        # Load exact source text for HARD programmatic verbatim quote verification
        txt_file = texts_dir / f"{pid}.txt"
        source_text = txt_file.read_text(encoding="utf-8") if txt_file.exists() else (paper.abstract or paper.title)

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
    )
    edges = db.list_edges_for_diagnosis(slug)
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
        validity_index=analysis.validity_index,
        controversy_index=analysis.controversy_index,
        bps_overall=analysis.bps_overall,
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
    ext_by_id = {e.paper_id: e for e in extractions}
    digest_lines = [
        f"# Independent Audit Bundle: {node.name} (`{slug}`)",
        f"- Status: `{node.status.value}` | Papers: {len(papers)} | Extracted: {len(extractions)}",
        f"- Mechanical Gate: citations {mech.citations_valid}/{mech.citations_total} "
        f"({round(mech.citation_pass_rate * 100, 1)}%), verbatim quotes {mech.quotes_verified}/{mech.quotes_total} "
        f"({round(mech.quote_pass_rate * 100, 1)}%), missing_modules={mech.missing_modules}",
        f"- Analytics: Validity={analysis.validity_index}, Controversy={analysis.controversy_index}, "
        f"Cohesion={analysis.citation_matrix.cross_discipline_index}, WEIRD={analysis.weird_analysis.get('weird_pct')}%",
        "",
        "## Source Paper Digest",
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
        else:
            digest_lines.append(f"- [{p.id}] ({p.year}) {p.title[:110]} | abstract: {p.abstract[:180]}")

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

    raw_ep = RawEpistemicAudit.model_validate(json.loads(audit_path.read_text(encoding="utf-8")))
    scorecard, _ = compute_base_scorecard(
        diagnosis_id=slug,
        run_id=analysis.run_id,
        mech=mech,
        raw_epistemic=raw_ep,
        papers=papers,
        auto_repaired=hub.revision_count > 0,
    )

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
        "tiers": tiers_committed,
        "at": utc_now_iso(),
    }
    _save_checkpoint(cp)

    return {
        "diagnosis_id": slug,
        "research_level": manifest.research_level,
        "audit_score": scorecard.overall_score,
        "audit_grade": scorecard.grade,
        "citations": f"{mech.citations_valid}/{mech.citations_total}",
        "quotes": f"{mech.quotes_verified}/{mech.quotes_total}",
        "tiers_committed": tiers_committed,
        "synced_to_db": synced,
    }


def cmd_status(db: AtlasDB, store: DossierStore) -> dict[str, Any]:
    counts = {"complete_with_tiers": 0, "core_hub": 0, "preliminary": 0, "unresearched": 0}
    wave1_status: dict[str, str] = {}
    for node in db.list_diagnoses():
        m = store.read_manifest(node.id)
        lvl = m.research_level if m else "unresearched"
        counts[lvl] = counts.get(lvl, 0) + 1
        if node.id in WAVE1_FLAGSHIP_SLUGS:
            wave1_status[node.id] = lvl
    return {
        "total_diagnoses": db.count_diagnoses(),
        "counts": counts,
        "wave1_ready_count": sum(1 for v in wave1_status.values() if v in ("core_hub", "complete_with_tiers")),
        "wave1_total": len(WAVE1_FLAGSHIP_SLUGS),
        "wave1_pending": [s for s in WAVE1_FLAGSHIP_SLUGS if wave1_status.get(s) not in ("core_hub", "complete_with_tiers")],
    }


def main() -> None:
    parser = argparse.ArgumentParser(prog="nosology-bulk", description="Zero-API-credit bulk dossier CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Show catalog-wide dossier coverage status")

    disc = sub.add_parser("discover", help="Run $0 discovery + preliminary analysis + extraction chunks")
    disc.add_argument("--all", action="store_true", help="Discover all remaining conditions in catalog")
    disc.add_argument("--wave1", action="store_true", help="Discover the 25 Wave 1 flagship conditions")
    disc.add_argument("--slugs", nargs="+", default=[], help="Specific diagnosis slugs to discover")
    disc.add_argument("--limit", type=int, default=0, help="Optional cap on number of diagnoses")
    disc.add_argument("--concurrency", type=int, default=2, help="Concurrent diagnoses (default: 2 polite)")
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

    if args.cmd == "discover":
        if args.all:
            targets = [d.id for d in db.list_diagnoses()]
        elif args.wave1:
            targets = list(WAVE1_FLAGSHIP_SLUGS)
        elif args.slugs:
            targets = list(args.slugs)
        else:
            parser.error("Provide --all, --wave1, or --slugs ...")
        if args.limit and args.limit > 0:
            targets = targets[: args.limit]
        res = asyncio.run(
            cmd_discover(
                db=db, store=store, slugs=targets, force=args.force, concurrency=args.concurrency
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
