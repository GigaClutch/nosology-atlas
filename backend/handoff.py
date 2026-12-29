"""External Gemini & Claude Handoff Packager and `to_review` Inbox Pipeline.

Lets the user offload token-heavy judgment stages (Stage 1 extraction, Stage 2 hub synthesis,
Stage 3 independent audit) to external Gemini/Claude subscriptions, drop results into
`handoff/to_review/`, run deterministic Python verification + Agent 5 bibliometrics,
benchmark performance against the internal Wave 1 baseline, and approve cleanly into Storage v2.

Usage:
    python -m backend.handoff export <slug> [<slug2> ...]
    python -m backend.handoff ingest
    python -m backend.handoff status
    python -m backend.handoff review <slug>
    python -m backend.handoff approve <slug>
"""

from __future__ import annotations

import argparse
import asyncio
import json
import re
import shutil
import statistics
import sys
from pathlib import Path
from typing import Any

from backend.agents.discovery import select_stratified_core_papers
from backend.agents.nosology import seed_atlas_if_empty
from backend.bulk import cmd_analyze, cmd_commit, cmd_mech_audit, slug_work_dir
from backend.config import ROOT_DIR, settings
from backend.db import AtlasDB
from backend.models import DISCIPLINE_LABELS, PaperRecord, utc_now_iso
from backend.storage.dossier_store import DossierStore, atomic_write_json, atomic_write_text

HANDOFF_DIR = ROOT_DIR / "handoff"
PROMPTS_DIR = HANDOFF_DIR / "prompts"
OUTBOX_DIR = HANDOFF_DIR / "outbox"
TO_REVIEW_DIR = HANDOFF_DIR / "to_review"
QUEUE_STATE_PATH = TO_REVIEW_DIR / "review_state.json"
QUEUE_MD_PATH = TO_REVIEW_DIR / "REVIEW_QUEUE.md"


def _ensure_dirs() -> None:
    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
    OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
    TO_REVIEW_DIR.mkdir(parents=True, exist_ok=True)


def strip_json_fences(raw_text: str) -> Any:
    """Parse JSON cleanly even when pasted from Gemini/Claude with ```json markdown fences or notes."""
    txt = raw_text.strip()
    fence_m = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", txt, flags=re.IGNORECASE)
    if fence_m:
        txt = fence_m.group(1).strip()
    try:
        return json.loads(txt)
    except json.JSONDecodeError:
        # Fallback: locate outermost JSON array or object
        arr_start, arr_end = txt.find("["), txt.rfind("]")
        obj_start, obj_end = txt.find("{"), txt.rfind("}")
        candidates: list[str] = []
        if arr_start != -1 and arr_end > arr_start:
            candidates.append(txt[arr_start : arr_end + 1])
        if obj_start != -1 and obj_end > obj_start:
            candidates.append(txt[obj_start : obj_end + 1])
        # Prefer whichever opens earlier in the text
        candidates.sort(key=lambda s: txt.find(s))
        for cand in candidates:
            try:
                return json.loads(cand)
            except json.JSONDecodeError:
                continue
        raise


def _load_queue_state() -> dict[str, Any]:
    _ensure_dirs()
    if not QUEUE_STATE_PATH.exists():
        return {"items": {}, "updated_at": utc_now_iso()}
    return json.loads(QUEUE_STATE_PATH.read_text(encoding="utf-8"))


def _save_queue_state(state: dict[str, Any]) -> None:
    state["updated_at"] = utc_now_iso()
    atomic_write_json(QUEUE_STATE_PATH, state)
    _render_review_queue_md(state)


def _render_review_queue_md(state: dict[str, Any]) -> None:
    items: dict[str, dict[str, Any]] = state.get("items") or {}
    lines = [
        "# External Handoff Review Queue (`to_review`)",
        "",
        f"Updated: `{state.get('updated_at', '')}` · Total tracked handoffs: **{len(items)}**",
        "",
        "| Diagnosis | Review Status | Stage 1 (Extractions) | Stage 2 (Hub Gate) | Stage 3 (Audit) | Next Action |",
        "|---|---|---|---|---|---|",
    ]
    if not items:
        lines.append("| *(none yet)* | — | — | — | — | Run `python -m backend.handoff export <slug>` |")
    else:
        for slug, info in sorted(items.items()):
            st = info.get("review_status", "exported")
            s1 = info.get("stage1") or {}
            s2 = info.get("stage2") or {}
            s3 = info.get("stage3") or {}
            s1_txt = (
                f"{s1.get('extractions', 0)} papers · quotes {s1.get('quotes_verified', 0)}/{s1.get('quotes_total', 0)} "
                f"({round(s1.get('quote_pass_rate', 0) * 100, 1)}%)"
                if s1
                else "Pending"
            )
            s2_txt = (
                f"{'PASS' if s2.get('passed') else 'FAIL'} ({s2.get('citations_valid', 0)}/{s2.get('citations_total', 0)} cites)"
                if s2
                else "Pending"
            )
            s3_txt = (
                f"Score {s3.get('preview_score', '—')} (Bal {s3.get('disciplinary_balance', '—')} / Fringe {s3.get('fringe_fairness', '—')})"
                if s3
                else "Pending"
            )
            next_act = info.get("next_action", "")
            lines.append(f"| `{slug}` | **`{st}`** | {s1_txt} | {s2_txt} | {s3_txt} | {next_act} |")
    lines.append("")
    atomic_write_text(QUEUE_MD_PATH, "\n".join(lines))


def export_extraction_bundle(
    db: AtlasDB,
    store: DossierStore,
    slug: str,
    *,
    max_core_papers: int = 44,
) -> dict[str, Any]:
    """Export a single drag-and-drop `01_extraction_bundle.md` for Gemini/Claude Stage 1."""
    _ensure_dirs()
    node = db.get_diagnosis(slug)
    if not node:
        raise KeyError(f"Diagnosis '{slug}' not found.")
    bib = store.read_bibliography(slug)
    if not bib:
        raise ValueError(f"No bibliography for '{slug}'. Run `python -m backend.bulk discover --slugs {slug} --deep-survey` first.")
    papers, _, _ = bib
    core_papers: list[PaperRecord] = select_stratified_core_papers(papers, target=max_core_papers)
    texts_dir = settings.cache_dir / "texts" / slug

    prompt_tpl = (PROMPTS_DIR / "01_extract_papers.md").read_text(encoding="utf-8")
    out_dir = OUTBOX_DIR / slug
    out_dir.mkdir(parents=True, exist_ok=True)

    disc_counts: dict[str, int] = {}
    for p in core_papers:
        disc_counts[p.primary_discipline] = disc_counts.get(p.primary_discipline, 0) + 1

    lines: list[str] = [
        prompt_tpl.strip(),
        "",
        "---",
        "",
        f"# TARGET DIAGNOSIS: {node.name} (`{slug}`)",
        f"- **Status:** `{node.status.value}` | **Cluster:** `{node.cluster.value}` | **Prevalence:** {node.prevalence_display}",
        f"- **DSM-5-TR:** {node.dsm5_code or 'N/A'} | **ICD-11:** {node.icd11_code or 'N/A'} | **HiTOP:** {node.hitop_spectrum or 'N/A'}",
        f"- **Summary:** {node.short_summary}",
        f"- **Total Corpus Surveyed:** {len(papers)} verified works | **Core Packet to Extract:** {len(core_papers)} works across {len(disc_counts)} disciplines",
        f"- **Discipline Mix in This Packet:** "
        + ", ".join(f"{DISCIPLINE_LABELS.get(k, k)}: {v}" for k, v in sorted(disc_counts.items())),
        "",
        f"Save your JSON array output to: `handoff/to_review/{slug}.extractions.json`",
        "",
        "---",
        "",
        "## SOURCE PAPERS TO EXTRACT",
        "",
    ]

    for idx, p in enumerate(core_papers, start=1):
        txt_file = texts_dir / f"{p.id}.txt"
        source_text = (
            txt_file.read_text(encoding="utf-8")[:4200]
            if txt_file.exists()
            else (p.abstract or p.title)[:2500]
        )
        authors_s = ", ".join(p.authors[:4]) + (" et al." if len(p.authors) > 4 else "")
        lines.extend(
            [
                f"### Paper {idx}/{len(core_papers)} — `{p.id}`",
                f"- **paper_id:** `{p.id}`",
                f"- **Title:** {p.title}",
                f"- **Authors:** {authors_s or 'Unknown'} ({p.year or 'n.d.'}) · **Venue:** {p.venue or 'Scholarly source'}",
                f"- **Discipline Hint:** `{p.primary_discipline}` | **Track:** `{p.retrieval_track}` | **Design Hint:** `{p.study_type_hint}` | **Citations:** {p.citation_count} | **Text Depth:** `{p.text_depth}`",
                "- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**",
                "```text",
                source_text.strip(),
                "```",
                "",
            ]
        )

    bundle_path = out_dir / "01_extraction_bundle.md"
    atomic_write_text(bundle_path, "\n".join(lines))

    state = _load_queue_state()
    entry = state["items"].setdefault(slug, {"slug": slug, "name": node.name})
    entry["review_status"] = entry.get("review_status") or "exported_stage1"
    entry["papers_surveyed"] = len(papers)
    entry["core_packet_size"] = len(core_papers)
    entry["bundle_stage1"] = str(bundle_path.relative_to(ROOT_DIR))
    entry["next_action"] = f"Run 01_extraction_bundle.md in Gemini/Claude -> drop `{slug}.extractions.json` into `handoff/to_review/`"
    _save_queue_state(state)

    return {
        "slug": slug,
        "papers_surveyed": len(papers),
        "core_packet_size": len(core_papers),
        "bundle_path": str(bundle_path),
        "bundle_kb": round(bundle_path.stat().st_size / 1024, 1),
        "drop_target": f"handoff/to_review/{slug}.extractions.json",
    }


def _export_synthesis_bundle(slug: str) -> Path:
    prompt_tpl = (PROMPTS_DIR / "02_synthesize_hub.md").read_text(encoding="utf-8")
    packet_path = slug_work_dir(slug) / "evidence_packet.md"
    packet_md = packet_path.read_text(encoding="utf-8")
    out_dir = OUTBOX_DIR / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    bundle_path = out_dir / "02_synthesis_bundle.md"
    content = (
        f"{prompt_tpl.strip()}\n\n---\n\n"
        f"Save your JSON object output to: `handoff/to_review/{slug}.hub_draft.json`\n\n"
        f"---\n\n{packet_md.strip()}\n"
    )
    atomic_write_text(bundle_path, content)
    return bundle_path


def _export_audit_bundle(slug: str) -> Path:
    prompt_tpl = (PROMPTS_DIR / "03_independent_audit.md").read_text(encoding="utf-8")
    audit_md_path = slug_work_dir(slug) / "audit_bundle.md"
    audit_md = audit_md_path.read_text(encoding="utf-8")
    out_dir = OUTBOX_DIR / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    bundle_path = out_dir / "03_audit_bundle.md"
    content = (
        f"{prompt_tpl.strip()}\n\n---\n\n"
        f"Save your JSON object output to: `handoff/to_review/{slug}.audit_draft.json`\n\n"
        f"---\n\n{audit_md.strip()}\n"
    )
    atomic_write_text(bundle_path, content)
    return bundle_path


async def ingest_to_review(db: AtlasDB, store: DossierStore) -> dict[str, Any]:
    """Scan `handoff/to_review/` for dropped external JSONs, validate deterministically, and advance bundles."""
    _ensure_dirs()
    state = _load_queue_state()
    processed: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []

    # 1. Stage 1: *.extractions.json
    for f in sorted(TO_REVIEW_DIR.glob("*.extractions.json")):
        slug = f.name[: -len(".extractions.json")]
        try:
            parsed = strip_json_fences(f.read_text(encoding="utf-8"))
            wdir = slug_work_dir(slug)
            atomic_write_json(wdir / "extractions.json", parsed)
            res = await cmd_analyze(db, store, slug)
            syn_bundle = _export_synthesis_bundle(slug)
            entry = state["items"].setdefault(slug, {"slug": slug})
            entry["review_status"] = "to_review_stage1"
            entry["stage1"] = {
                "extractions": res["extractions"],
                "quotes_verified": res["quotes_verified"],
                "quotes_total": res["quotes_total"],
                "quote_pass_rate": res["quote_pass_rate"],
                "validity_index": res["validity_index"],
                "controversy_index": res["controversy_index"],
                "cohesion": res["cohesion"],
                "ingested_at": utc_now_iso(),
            }
            entry["bundle_stage2"] = str(syn_bundle.relative_to(ROOT_DIR))
            entry["next_action"] = (
                f"Review quote pass rate ({round(res['quote_pass_rate'] * 100, 1)}%), then run "
                f"`02_synthesis_bundle.md` -> drop `{slug}.hub_draft.json`"
            )
            processed.append({"slug": slug, "stage": "stage1_extractions", **res, "next_bundle": str(syn_bundle)})
        except Exception as exc:
            errors.append({"file": f.name, "error": str(exc)})

    # 2. Stage 2: *.hub_draft.json
    for f in sorted(TO_REVIEW_DIR.glob("*.hub_draft.json")):
        slug = f.name[: -len(".hub_draft.json")]
        try:
            parsed = strip_json_fences(f.read_text(encoding="utf-8"))
            wdir = slug_work_dir(slug)
            atomic_write_json(wdir / "hub_draft.json", parsed)
            res = cmd_mech_audit(db, store, slug)
            aud_bundle = _export_audit_bundle(slug)
            entry = state["items"].setdefault(slug, {"slug": slug})
            entry["review_status"] = "to_review_stage2" if res["passed"] else "needs_fix_stage2"
            entry["stage2"] = {
                "passed": res["passed"],
                "invalid_citation_ids": res["invalid_citation_ids"],
                "citations_valid": res["citations_valid"],
                "citations_total": res["citations_total"],
                "quotes_verified": res["quotes_verified"],
                "quotes_total": res["quotes_total"],
                "ingested_at": utc_now_iso(),
            }
            entry["bundle_stage3"] = str(aud_bundle.relative_to(ROOT_DIR))
            entry["next_action"] = (
                f"Run `03_audit_bundle.md` in fresh opposite model -> drop `{slug}.audit_draft.json`"
                if res["passed"]
                else f"FIX invalid citations {res['invalid_citation_ids']} in `{slug}.hub_draft.json` & re-ingest"
            )
            processed.append({"slug": slug, "stage": "stage2_hub", **res, "next_bundle": str(aud_bundle)})
        except Exception as exc:
            errors.append({"file": f.name, "error": str(exc)})

    # 3. Stage 3: *.audit_draft.json
    for f in sorted(TO_REVIEW_DIR.glob("*.audit_draft.json")):
        slug = f.name[: -len(".audit_draft.json")]
        try:
            parsed = strip_json_fences(f.read_text(encoding="utf-8"))
            wdir = slug_work_dir(slug)
            atomic_write_json(wdir / "audit_draft.json", parsed)
            # Validate schema + preview score WITHOUT committing yet (stays `to_review`!)
            from backend.agents.audit import RawEpistemicAudit, compute_base_scorecard, run_mechanical_audit_core_hub
            from backend.bulk import _parse_hub_draft

            bib = store.read_bibliography(slug)
            an = store.read_analysis(slug)
            if not bib or not an:
                raise ValueError(f"Missing bibliography/analysis for {slug}.")
            papers, exts, _ = bib
            analysis = an[0]
            hub_data = json.loads((wdir / "hub_draft.json").read_text(encoding="utf-8"))
            hub = _parse_hub_draft(slug, analysis.run_id, analysis, hub_data)
            mech, _ = run_mechanical_audit_core_hub(hub=hub, papers=papers, extractions=exts, analysis=analysis)
            raw_ep = RawEpistemicAudit.model_validate(parsed)
            preview_sc, _ = compute_base_scorecard(
                diagnosis_id=slug,
                run_id=analysis.run_id,
                mech=mech,
                raw_epistemic=raw_ep,
                papers=papers,
                auto_repaired=hub.revision_count > 0,
            )
            unsupported = [sc.model_dump() for sc in raw_ep.claim_spot_checks if sc.verdict in ("unsupported", "overstated")]
            entry = state["items"].setdefault(slug, {"slug": slug})
            entry["review_status"] = "to_review_ready"
            entry["stage3"] = {
                "preview_score": preview_sc.overall_score,
                "preview_grade": preview_sc.grade,
                "disciplinary_balance": raw_ep.disciplinary_balance_score,
                "fringe_fairness": raw_ep.fringe_fairness_score,
                "tier_consistency": raw_ep.tier_consistency_score,
                "spot_checks_count": len(raw_ep.claim_spot_checks),
                "flagged_spot_checks": len(unsupported),
                "ingested_at": utc_now_iso(),
            }
            entry["next_action"] = (
                f"READY FOR REVIEW -> run `python -m backend.handoff review {slug}` then `approve {slug}`"
            )
            processed.append(
                {
                    "slug": slug,
                    "stage": "stage3_audit_preview",
                    "review_status": "to_review_ready",
                    "preview_score": preview_sc.overall_score,
                    "preview_grade": preview_sc.grade,
                    "flagged_spot_checks": unsupported,
                }
            )
        except Exception as exc:
            errors.append({"file": f.name, "error": str(exc)})

    _save_queue_state(state)
    return {"processed": processed, "errors": errors, "review_queue_md": str(QUEUE_MD_PATH)}


def benchmark_review(db: AtlasDB, store: DossierStore, slug: str) -> dict[str, Any]:
    """Compare an external `to_review` handoff against our internal audited baseline across key quality metrics."""
    state = _load_queue_state()
    entry = (state.get("items") or {}).get(slug)
    if not entry:
        raise KeyError(f"'{slug}' is not in the handoff review queue. Run `handoff export/ingest` first.")

    # Compute internal audited baseline across existing committed hubs
    base_scores: list[float] = []
    base_quote_rates: list[float] = []
    base_cite_rates: list[float] = []
    base_bal: list[float] = []
    base_fringe: list[float] = []
    for s in store.list_slugs():
        if s == slug:
            continue
        aud = store.read_audit(s)
        if aud and aud.base:
            sc = aud.base
            base_scores.append(sc.overall_score)
            base_quote_rates.append(sc.mechanical.quote_pass_rate * 100.0)
            base_cite_rates.append(sc.mechanical.citation_pass_rate * 100.0)
            base_bal.append(sc.epistemic.disciplinary_balance_score)
            base_fringe.append(sc.epistemic.fringe_fairness_score)

    def _avg(vals: list[float]) -> float | None:
        return round(statistics.mean(vals), 1) if vals else None

    s1 = entry.get("stage1") or {}
    s2 = entry.get("stage2") or {}
    s3 = entry.get("stage3") or {}
    ext_cite_rate = (
        round((s2["citations_valid"] / s2["citations_total"]) * 100.0, 1)
        if s2 and s2.get("citations_total")
        else None
    )

    return {
        "slug": slug,
        "review_status": entry.get("review_status"),
        "external_run": {
            "audit_score": s3.get("preview_score"),
            "audit_grade": s3.get("preview_grade"),
            "quote_pass_rate_pct": round(s1.get("quote_pass_rate", 0) * 100.0, 1) if s1 else None,
            "citation_pass_rate_pct": ext_cite_rate,
            "disciplinary_balance": s3.get("disciplinary_balance"),
            "fringe_fairness": s3.get("fringe_fairness"),
            "flagged_spot_checks": s3.get("flagged_spot_checks"),
        },
        "internal_baseline_avg": {
            "hubs_sampled": len(base_scores),
            "audit_score": _avg(base_scores),
            "quote_pass_rate_pct": _avg(base_quote_rates),
            "citation_pass_rate_pct": _avg(base_cite_rates),
            "disciplinary_balance": _avg(base_bal),
            "fringe_fairness": _avg(base_fringe),
        },
        "recommendation": (
            "PASS — Ready to commit with `python -m backend.handoff approve " + slug + "`"
            if (s2.get("passed") and (s3.get("preview_score") or 0) >= 82.0 and (s1.get("quote_pass_rate") or 0) >= 0.85)
            else "REVIEW / TUNE PROMPTS — Inspect quote pass rate, invalid citations, or flagged spot-checks before approving."
        ),
    }


def approve_handoff(db: AtlasDB, store: DossierStore, slug: str) -> dict[str, Any]:
    """Commit a reviewed external dossier into Storage v2 + SQLite and archive its to_review files."""
    res = cmd_commit(db, store, slug)
    archive_dir = TO_REVIEW_DIR / "approved"
    archive_dir.mkdir(parents=True, exist_ok=True)
    for suffix in (".extractions.json", ".hub_draft.json", ".audit_draft.json"):
        src = TO_REVIEW_DIR / f"{slug}{suffix}"
        if src.exists():
            shutil.move(str(src), str(archive_dir / src.name))

    state = _load_queue_state()
    entry = state["items"].setdefault(slug, {"slug": slug})
    entry["review_status"] = "approved_committed"
    entry["approved_at"] = utc_now_iso()
    entry["next_action"] = f"Committed to `data/dossiers/{slug}/` (Grade {res['audit_grade']} · {res['audit_score']})"
    _save_queue_state(state)
    return res


def main() -> None:
    parser = argparse.ArgumentParser(prog="nosology-handoff", description="External Gemini/Claude Handoff & Review CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    exp = sub.add_parser("export", help="Export drag-and-drop Stage 1 extraction bundle(s) into handoff/outbox/")
    exp.add_argument("slugs", nargs="+", help="Diagnosis slug(s) to export")
    exp.add_argument("--core", type=int, default=44, help="Stratified core paper count (default: 44)")

    sub.add_parser("ingest", help="Validate dropped files in handoff/to_review/ and export next-stage bundles")
    sub.add_parser("status", help="Show all items in the external handoff review queue")

    rev = sub.add_parser("review", help="Benchmark an external handoff run against internal Wave 1 baseline")
    rev.add_argument("slug", help="Diagnosis slug")

    app = sub.add_parser("approve", help="Commit a reviewed handoff dossier into Storage v2 + SQLite")
    app.add_argument("slug", help="Diagnosis slug")

    args = parser.parse_args()
    db = AtlasDB()
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=True)
    store = DossierStore()

    if args.cmd == "export":
        out = [export_extraction_bundle(db, store, s, max_core_papers=args.core) for s in args.slugs]
        print(json.dumps(out, indent=2))
        return

    if args.cmd == "ingest":
        res = asyncio.run(ingest_to_review(db, store))
        print(json.dumps(res, indent=2))
        return

    if args.cmd == "status":
        print(json.dumps(_load_queue_state(), indent=2))
        return

    if args.cmd == "review":
        print(json.dumps(benchmark_review(db, store, args.slug), indent=2))
        return

    if args.cmd == "approve":
        print(json.dumps(approve_handoff(db, store, args.slug), indent=2))
        return


if __name__ == "__main__":
    main()
