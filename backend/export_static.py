"""Static Site Exporter: bundles SQLite atlas + all completed dossiers into a deployable static site.

Usage:
    python -m backend.export_static [--out dist-static] [--skip-frontend-build]

Produces a completely self-contained static folder (for GitHub Pages, Netlify, Cloudflare Pages, etc.)
where the full Comorbidity Atlas, Prevalence Directory, and every completed Diagnosis Dossier
(with Novice/Intermediate/Expert switcher, interactive charts, literature table, and Audit Scorecard)
work with zero backend server.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path

from backend.agents.nosology import seed_atlas_if_empty
from backend.config import ROOT_DIR
from backend.db import AtlasDB
from backend.models import DISCIPLINE_LABELS, REPORT_MODULES


def export_static_site(
    *,
    db: AtlasDB | None = None,
    out_dir: Path | None = None,
    build_frontend: bool = True,
) -> dict[str, int | str]:
    atlas_db = db or AtlasDB()
    seed_atlas_if_empty(atlas_db)

    target = Path(out_dir or (ROOT_DIR / "dist-static"))
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True, exist_ok=True)

    frontend_dir = ROOT_DIR / "frontend"
    frontend_dist = frontend_dir / "dist"

    if build_frontend and (frontend_dir / "package.json").exists():
        env = dict(os.environ)
        env["VITE_STATIC_MODE"] = "true"
        subprocess.run(["npm", "run", "build"], cwd=str(frontend_dir), env=env, check=True)

    if frontend_dist.exists():
        for item in frontend_dist.iterdir():
            dest = target / item.name
            if item.is_dir():
                shutil.copytree(item, dest)
            else:
                shutil.copy2(item, dest)

    static_data = target / "static-data"
    dossiers_dir = static_data / "dossiers"
    dossiers_dir.mkdir(parents=True, exist_ok=True)

    diagnoses = atlas_db.list_diagnoses()
    edges = atlas_db.list_edges()

    atlas_payload = {
        "diagnoses": [d.model_dump() for d in diagnoses],
        "edges": [e.model_dump() for e in edges],
        "meta": {
            "static_mode": True,
            "disciplines": DISCIPLINE_LABELS,
            "report_modules": [{"id": mid, "title": title} for mid, title in REPORT_MODULES],
            "total_diagnoses": len(diagnoses),
            "total_edges": len(edges),
            "researched_count": sum(1 for d in diagnoses if d.research_status == "researched"),
        },
    }
    (static_data / "atlas.json").write_text(
        json.dumps(atlas_payload, ensure_ascii=False), encoding="utf-8"
    )

    exported_dossiers = 0
    for d in diagnoses:
        run_id = d.latest_run_id
        d_edges = atlas_db.list_edges_for_diagnosis(d.id)
        runs = atlas_db.list_runs_for_diagnosis(d.id)
        dossier_payload = {
            "diagnosis": d.model_dump(),
            "edges": [e.model_dump() for e in d_edges],
            "runs": [r.model_dump() for r in runs[:5]],
            "active_run_id": run_id,
            "papers": [p.model_dump() for p in atlas_db.get_papers(run_id)] if run_id else [],
            "extractions": [e.model_dump() for e in atlas_db.get_extractions(run_id)] if run_id else [],
            "analysis": (
                atlas_db.get_analysis(run_id).model_dump()
                if run_id and atlas_db.get_analysis(run_id)
                else None
            ),
            "report": (
                atlas_db.get_report(run_id).model_dump()
                if run_id and atlas_db.get_report(run_id)
                else None
            ),
            "audit": (
                atlas_db.get_audit(run_id).model_dump()
                if run_id and atlas_db.get_audit(run_id)
                else None
            ),
        }
        (dossiers_dir / f"{d.id}.json").write_text(
            json.dumps(dossier_payload, ensure_ascii=False), encoding="utf-8"
        )
        if run_id:
            exported_dossiers += 1

    # Add GitHub Pages SPA fallback (404.html) if index.html exists
    idx = target / "index.html"
    if idx.exists():
        shutil.copy2(idx, target / "404.html")

    return {
        "out_dir": str(target),
        "diagnoses": len(diagnoses),
        "edges": len(edges),
        "researched_dossiers": exported_dossiers,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Export Nosology Atlas as a read-only static website.")
    parser.add_argument("--out", default=str(ROOT_DIR / "dist-static"), help="Output directory")
    parser.add_argument("--skip-frontend-build", action="store_true", help="Skip npm run build")
    args = parser.parse_args()
    summary = export_static_site(
        out_dir=Path(args.out),
        build_frontend=not args.skip_frontend_build,
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
