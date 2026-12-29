"""Static Site Exporter: bundles atlas + split per-page dossiers into a deployable static site.

Usage:
    python -m backend.export_static [--out dist-static] [--skip-frontend-build]

Key Phase 2 upgrades:
- Builds the static-mode Vite bundle directly into a dedicated outDir (NEVER overwriting `frontend/dist/`
  used by local `./run.sh` live backend serving!).
- Exports split per-page JSON + raw `.md` files under `static-data/dossiers/<slug>/` so initial page loads
  stay fast (~40 KB) instead of fetching 400 KB monolithic JSONs.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path

from backend.agents.nosology import seed_atlas_if_empty
from backend.config import ROOT_DIR, settings
from backend.db import AtlasDB
from backend.models import (
    CoreHubReport,
    DISCIPLINE_LABELS,
    DocumentEntry,
    DossierManifest,
    PaperExtraction,
    PaperRecord,
    REPORT_MODULES,
    ScopedAuditRecord,
    TierReport,
)
from backend.storage.dossier_store import DossierStore
from backend.storage.renderers import build_citations_index


def export_static_site(
    *,
    db: AtlasDB | None = None,
    store: DossierStore | None = None,
    out_dir: Path | None = None,
    build_frontend: bool = True,
) -> dict[str, int | str]:
    atlas_db = db or AtlasDB()
    seed_atlas_if_empty(atlas_db)

    if store is not None:
        dossier_store = store
    elif atlas_db.db_path.resolve() != settings.db_path.resolve():
        dossier_store = DossierStore(root_dir=atlas_db.db_path.parent / "dossiers")
    else:
        dossier_store = DossierStore()

    if dossier_store.root_dir.exists():
        atlas_db.sync_dossiers_from_disk(dossier_store)

    target = Path(out_dir or (ROOT_DIR / "dist-static")).resolve()
    if target.exists() and any(target.iterdir()):
        if not (target / ".nojekyll").exists() or not (target / "static-data").is_dir():
            raise ValueError(f"{target} is not empty and is not a previous export.")
        shutil.rmtree(target)
    target.mkdir(parents=True, exist_ok=True)

    frontend_dir = ROOT_DIR / "frontend"

    if build_frontend and (frontend_dir / "package.json").exists():
        # Compile static mode straight into `target` without touching `frontend/dist/`
        npx = shutil.which("npx")
        if npx is None:
            raise RuntimeError("npx was not found. Install Node.js first.")
        env = dict(os.environ)
        env["VITE_STATIC_MODE"] = "true"
        subprocess.run(
            [npx, "vite", "build", "--outDir", str(target), "--emptyOutDir"],
            cwd=str(frontend_dir),
            env=env,
            check=True,
        )

    static_data = target / "static-data"
    dossiers_root = static_data / "dossiers"
    dossiers_root.mkdir(parents=True, exist_ok=True)

    diagnoses = atlas_db.list_diagnoses()
    edges = atlas_db.list_edges()

    from backend.models import APPROACH_DISCIPLINES, APPROACH_LABELS, DISCIPLINE_TO_APPROACH

    atlas_payload = {
        "diagnoses": [d.model_dump() for d in diagnoses],
        "edges": [e.model_dump() for e in edges],
        "meta": {
            "static_mode": True,
            "disciplines": DISCIPLINE_LABELS,
            "approaches": APPROACH_LABELS,
            "discipline_to_approach": DISCIPLINE_TO_APPROACH,
            "approach_disciplines": APPROACH_DISCIPLINES,
            "report_modules": [{"id": mid, "title": title} for mid, title in REPORT_MODULES],
            "total_diagnoses": len(diagnoses),
            "total_edges": len(edges),
            "researched_count": sum(1 for d in diagnoses if d.research_status == "researched"),
            "preliminary_count": sum(
                1
                for d in diagnoses
                if d.research_status != "researched"
                and d.available_docs.get("bibliography") in ("ready", "preliminary")
            ),
        },
    }
    (static_data / "atlas.json").write_text(
        json.dumps(atlas_payload, ensure_ascii=False), encoding="utf-8"
    )

    from backend.agents.interdisciplinary import compute_interdisciplinary_atlas

    interdisciplinary_payload = compute_interdisciplinary_atlas(atlas_db, dossier_store)
    (static_data / "interdisciplinary.json").write_text(
        json.dumps(interdisciplinary_payload, ensure_ascii=False), encoding="utf-8"
    )

    exported_dossiers = 0
    preliminary_dossiers = 0

    for d in diagnoses:
        slug_dir = dossiers_root / d.id
        slug_dir.mkdir(parents=True, exist_ok=True)

        d_edges = atlas_db.list_edges_for_diagnosis(d.id)
        runs = atlas_db.list_runs_for_diagnosis(d.id)
        disk_manifest = dossier_store.read_manifest(d.id)
        docs_db = atlas_db.list_documents_for_diagnosis(d.id)

        if disk_manifest is None:
            entries = {
                dt: DocumentEntry(
                    doc_type=dt,  # type: ignore[arg-type]
                    status=str(docs_db[dt]["status"]) if dt in docs_db else "not_generated",  # type: ignore[arg-type]
                )
                for dt in ("main", "bibliography", "analysis", "novice", "intermediate", "expert", "audit")
            }
            manifest = DossierManifest(
                diagnosis_id=d.id,
                run_id=d.latest_run_id or "",
                research_level="core_hub" if d.research_status == "researched" else "unresearched",
                validity_index=d.validity_index,
                controversy_index=d.controversy_index,
                audit_score=d.audit_score,
                documents=entries,
            )
        else:
            manifest = disk_manifest

        run_id = d.latest_run_id or manifest.run_id or None

        # 1. Manifest bundle (tiny ~2 KB metadata + node + edges)
        (slug_dir / "manifest.json").write_text(
            json.dumps(
                {
                    "diagnosis": d.model_dump(),
                    "manifest": manifest.model_dump(),
                    "edges": [e.model_dump() for e in d_edges],
                    "runs": [r.model_dump() for r in runs[:5]],
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

        # 2. Bibliography + compact citations_index
        bib = dossier_store.read_bibliography(d.id)
        papers: list[PaperRecord] = []
        extractions: list[PaperExtraction] = []
        bib_md = ""
        if bib:
            papers, extractions, bib_md = bib
        elif run_id:
            papers = atlas_db.get_papers(run_id)
            extractions = atlas_db.get_extractions(run_id)

        citations_index = build_citations_index(papers, extractions) if papers else {}

        if papers:
            (slug_dir / "bibliography.json").write_text(
                json.dumps(
                    {
                        "page_type": "bibliography",
                        "diagnosis": d.model_dump(),
                        "manifest": manifest.model_dump(),
                        "status": manifest.documents["bibliography"].status
                        if manifest.documents.get("bibliography")
                        else "ready",
                        "papers": [p.model_dump() for p in papers],
                        "extractions": [e.model_dump() for e in extractions],
                        "raw_md": bib_md,
                        "citations_index": citations_index,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            if bib_md:
                (slug_dir / "bibliography.md").write_text(bib_md, encoding="utf-8")

        # 3. Analysis
        an_res = dossier_store.read_analysis(d.id)
        if an_res:
            analysis, _, an_md, prelim = an_res
        else:
            analysis = atlas_db.get_analysis(run_id) if run_id else None
            an_md = ""
            prelim = False
        if analysis is not None:
            (slug_dir / "analysis.json").write_text(
                json.dumps(
                    {
                        "page_type": "analysis",
                        "diagnosis": d.model_dump(),
                        "manifest": manifest.model_dump(),
                        "status": manifest.documents["analysis"].status
                        if manifest.documents.get("analysis")
                        else ("preliminary" if prelim else "ready"),
                        "preliminary": prelim,
                        "analysis": analysis.model_dump(),
                        "edges": [e.model_dump() for e in d_edges],
                        "raw_md": an_md,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            if an_md:
                (slug_dir / "analysis.md").write_text(an_md, encoding="utf-8")

        # 4. Audit (base + scoped tiers)
        scoped_audit = dossier_store.read_audit(d.id)
        if scoped_audit is None:
            auds = atlas_db.get_scoped_audits(d.id)
            base_aud = auds.get("base") or (atlas_db.get_audit(run_id) if run_id else None)
            tier_auds = {k: v for k, v in auds.items() if k != "base"}
            if base_aud or tier_auds:
                scoped_audit = ScopedAuditRecord(diagnosis_id=d.id, base=base_aud, tiers=tier_auds)
        if scoped_audit is not None:
            (slug_dir / "audit.json").write_text(
                json.dumps(
                    {
                        "page_type": "audit",
                        "diagnosis": d.model_dump(),
                        "manifest": manifest.model_dump(),
                        "status": "ready",
                        "scoped_audit": scoped_audit.model_dump(),
                        "runs": [r.model_dump() for r in runs[:5]],
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

        # 5. Main Executive Hub
        hub_res = dossier_store.read_core_hub(d.id)
        hub: CoreHubReport | None = hub_res[0] if hub_res else None
        main_md = hub_res[1] if hub_res else ""
        if hub is None and "main" in docs_db and docs_db["main"].get("payload_json") != "{}":
            hub = CoreHubReport.model_validate_json(str(docs_db["main"]["payload_json"]))
            main_md = str(docs_db["main"].get("content_md") or "")

        (slug_dir / "main.json").write_text(
            json.dumps(
                {
                    "page_type": "main",
                    "diagnosis": d.model_dump(),
                    "manifest": manifest.model_dump(),
                    "status": manifest.documents["main"].status if manifest.documents.get("main") else "not_generated",
                    "hub": hub.model_dump() if hub else None,
                    "raw_md": main_md,
                    "edges": [e.model_dump() for e in d_edges],
                    "citations_index": citations_index,
                    "audit_base": scoped_audit.base.model_dump() if (scoped_audit and scoped_audit.base) else None,
                    "runs": [r.model_dump() for r in runs[:5]],
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        if main_md:
            (slug_dir / "main.md").write_text(main_md, encoding="utf-8")

        # 6. On-demand Reading-Level Tiers (only write files for generated tiers!)
        for tier_key in ("novice", "intermediate", "expert"):
            tr_res = dossier_store.read_tier(d.id, tier_key)
            tier_rep: TierReport | None = tr_res[0] if tr_res else None
            tier_md = tr_res[1] if tr_res else ""
            if tier_rep is None and tier_key in docs_db and docs_db[tier_key].get("payload_json") != "{}":
                tier_rep = TierReport.model_validate_json(str(docs_db[tier_key]["payload_json"]))
                tier_md = str(docs_db[tier_key].get("content_md") or "")
            if tier_rep is not None:
                t_audit = scoped_audit.tiers.get(tier_key) if scoped_audit else None
                (slug_dir / f"{tier_key}.json").write_text(
                    json.dumps(
                        {
                            "page_type": tier_key,
                            "tier": tier_key,
                            "diagnosis": d.model_dump(),
                            "manifest": manifest.model_dump(),
                            "status": manifest.documents[tier_key].status
                            if manifest.documents.get(tier_key)
                            else "ready",
                            "report": tier_rep.model_dump(),
                            "raw_md": tier_md,
                            "citations_index": citations_index,
                            "audit": t_audit.model_dump() if t_audit else None,
                        },
                        ensure_ascii=False,
                    ),
                    encoding="utf-8",
                )
                if tier_md:
                    (slug_dir / f"{tier_key}.md").write_text(tier_md, encoding="utf-8")

        if hub is not None:
            exported_dossiers += 1
        elif papers:
            preliminary_dossiers += 1

    # Add GitHub Pages SPA fallback (404.html) + .nojekyll if index.html exists
    idx = target / "index.html"
    if idx.exists():
        shutil.copy2(idx, target / "404.html")
    (target / ".nojekyll").write_text("", encoding="utf-8")

    return {
        "out_dir": str(target),
        "diagnoses": len(diagnoses),
        "edges": len(edges),
        "researched_dossiers": exported_dossiers,
        "preliminary_dossiers": preliminary_dossiers,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Export Nosology Atlas as a read-only static website.")
    parser.add_argument("--out", default=str(ROOT_DIR / "dist-static"), help="Output directory")
    parser.add_argument("--skip-frontend-build", action="store_true", help="Skip Vite static build")
    args = parser.parse_args()
    summary = export_static_site(
        out_dir=Path(args.out),
        build_frontend=not args.skip_frontend_build,
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
