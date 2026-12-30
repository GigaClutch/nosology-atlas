"""Bulk extraction analysis, mechanical audit gate, and atomic dossier commit pipeline."""

from __future__ import annotations

import json
import re
from typing import Any

from backend.agents.analysis import build_verified_edges_from_updates, compute_bibliometric_analysis
from backend.agents.audit import (
    RawEpistemicAudit,
    compute_base_scorecard,
    run_mechanical_audit_core_hub,
    run_mechanical_audit_tier,
)
from backend.agents.extraction import RawExtractionPayload, verify_verbatim_quote
from backend.agents.synthesis import build_evidence_packet
from backend.bulk.waves import _load_checkpoint, _save_checkpoint, slug_work_dir
from backend.config import ROOT_DIR, settings
from backend.db import AtlasDB
from backend.models import (
    BPSBreakdown,
    CoreHubReport,
    DisciplinePerspective,
    KeyTakeaway,
    PaperExtraction,
    REPORT_MODULES,
    ReaderLevel,
    TheoryComparisonRow,
    TierModuleContent,
    TierReport,
    VerbatimExcerpt,
    utc_now_iso,
)
from backend.sources.openalex import OpenAlexClient
from backend.sources.pubmed import EuropePMCClient
from backend.storage.dossier_store import DossierStore, atomic_write_text

MODULE_TITLE_MAP = dict(REPORT_MODULES)


def _bundle_source_texts(slug: str) -> dict[str, str]:
    """Extract embedded SOURCE_TEXT blocks from committed handoff or workbench packets for fresh-clone quote checks (Finding #13)."""
    pattern = r"- \*\*paper_id:\*\* `(P-[A-F0-9]+)`[\s\S]*?```text\n([\s\S]*?)\n```"
    merged: dict[str, str] = {}
    for bundle in (
        ROOT_DIR / "handoff" / "outbox" / slug / "01_extraction_bundle.md",
        ROOT_DIR / "handoff" / "workbench" / "packets" / slug / "01_extract_packet.md",
    ):
        if bundle.exists():
            merged.update(dict(re.findall(pattern, bundle.read_text(encoding="utf-8"))))
    return merged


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

        from backend.models import LEGACY_DISCIPLINE_MAP
        from backend.sources.openalex import reclassify_paper_record

        raw_disc_in = str(item.get("primary_discipline") or "").strip().lower()
        if raw_disc_in in LEGACY_DISCIPLINE_MAP:
            re_disc, _ = reclassify_paper_record(paper, include_abstract=True, allow_unclassified=False)
            final_disc = re_disc
        else:
            final_disc = payload.primary_discipline

        paper.primary_discipline = final_disc
        paper.secondary_disciplines = payload.secondary_disciplines

        item_model = str(item.get("model_used") or default_model_used or "antigravity-bulk-agent").strip()
        extractions_by_id[pid] = PaperExtraction(
            paper_id=pid,
            diagnosis_id=slug,
            run_id=run_id,
            primary_discipline=final_disc,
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
            cites = list(dict.fromkeys(str(c).strip().strip("[]") for c in (item.get("citations") or []) if str(c).strip()))
            by_dim[did] = KeyTakeaway(
                dimension_id=did,
                title=MODULE_TITLE_MAP[did],
                takeaway=str(item.get("takeaway") or "").strip(),
                citations=cites,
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
    cited_in_hub: set[str] = set(re.findall(r"P-[A-F0-9]{6,12}", json.dumps(draft_data)))
    ext_by_id = {e.paper_id: e for e in extractions}
    rd_str = (
        f"{analysis.research_depth.score}/100 ({analysis.research_depth.tier})"
        if analysis.research_depth
        else "N/A"
    )
    from backend.agents.synthesis import build_analytics_summary_dict

    analytics_json = json.dumps(
        build_analytics_summary_dict(papers, extractions, analysis),
        ensure_ascii=False,
    )
    digest_lines = [
        f"# Independent Audit Bundle: {node.name} (`{slug}`)",
        f"- Status: `{node.status.value}` | Drafter Model: `{hub.model_used}` | Revision: `{hub.revision_count}` | Papers Surveyed: {len(papers)} | Deep Extracted: {len(extractions)} | Research Depth: {rd_str}",
        f"- Mechanical Gate: citations {mech.citations_valid}/{mech.citations_total} "
        f"({round(mech.citation_pass_rate * 100, 1)}%), verbatim quotes {mech.quotes_verified}/{mech.quotes_total} "
        f"({round(mech.quote_pass_rate * 100, 1)}%), missing_modules={mech.missing_modules}",
        "",
        "## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)",
        "```json",
        analytics_json,
        "```",
        "",
        "## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)",
    ]
    for p in papers:
        ext = ext_by_id.get(p.id)
        if ext:
            f_txt = "; ".join(f.claim[:260] for f in ext.key_findings[:4])
            q_txt = " | ".join(
                (f'"{q.quote[:180]}" ({q.context[:90]})' if q.context else f'"{q.quote[:180]}"')
                for q in ext.verbatim_excerpts
                if q.verified
            )
            n_str = f"n={ext.sample_size}" if ext.sample_size else "n=N/A"
            bps_str = f"bps=({ext.bps_bio:.2f}/{ext.bps_psycho:.2f}/{ext.bps_social:.2f})"
            digest_lines.append(
                f"- [{p.id}] ({p.year}) {p.title[:120]} | disc={p.primary_discipline} | tier={ext.epistemic_tier.value} "
                f"| {n_str} | {bps_str} | findings: {f_txt}" + (f" | quotes: {q_txt}" if q_txt else "")
            )
        elif p.id in cited_in_hub:
            digest_lines.append(
                f"- [{p.id}] ({p.year}) {p.title[:120]} | disc={p.primary_discipline} | abstract: {p.abstract[:560]}"
            )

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
    mech, _flagged = run_mechanical_audit_core_hub(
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
