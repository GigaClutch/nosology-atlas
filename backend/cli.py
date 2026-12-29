"""Command-line utilities for seeding, researching a diagnosis, serving, or exporting static site."""

from __future__ import annotations

import argparse
import asyncio
import json

from backend.agents.nosology import seed_atlas_if_empty
from backend.db import AtlasDB
from backend.export_static import export_static_site
from backend.models import ResearchDepth
from backend.orchestrator import PipelineOrchestrator
from backend.server import main as run_server


def main() -> None:
    parser = argparse.ArgumentParser(prog="nosology-atlas", description="Nosology Atlas CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("serve", help="Start the unified local web app server")

    seed_p = sub.add_parser("seed", help="Seed or refresh Agent 1's baseline nosology catalog")
    seed_p.add_argument("--force", action="store_true", help="Re-upsert baseline diagnoses & edges")

    res_p = sub.add_parser("research", help="Run the autonomous research pipeline for a diagnosis (Executive Hub default)")
    res_p.add_argument("diagnosis_id", help="Diagnosis slug ID (e.g. major_depressive_disorder, adhd)")
    res_p.add_argument("--depth", choices=["standard", "deep"], default="standard")
    res_p.add_argument("--max-cost", type=float, default=None, help="Hard USD budget cap")
    res_p.add_argument(
        "--from-stage",
        choices=["discovery", "extraction", "analysis", "synthesis", "audit"],
        default=None,
        help="Optional stage to resume from, reusing earlier stages from the latest run",
    )
    res_p.add_argument(
        "--include-tiers",
        action="store_true",
        help="Also synthesize all 3 Novice/Intermediate/Expert pages immediately (default: on-demand)",
    )

    tier_p = sub.add_parser(
        "generate-tier",
        help="Generate one on-demand reading-level page (novice, intermediate, or expert) reusing stored corpus",
    )
    tier_p.add_argument("diagnosis_id", help="Diagnosis slug ID")
    tier_p.add_argument("--tier", choices=["novice", "intermediate", "expert"], required=True)
    tier_p.add_argument("--max-cost", type=float, default=None, help="Hard USD budget cap")

    exp_p = sub.add_parser("export-static", help="Build a deployable read-only static website bundle")
    exp_p.add_argument("--out", default=None)
    exp_p.add_argument("--skip-frontend-build", action="store_true")

    sub.add_parser(
        "sync-disk",
        help="Synchronize data/dossiers/<slug>/ folders into SQLite using SHA-256 manifests",
    )

    args = parser.parse_args()
    if args.cmd == "serve":
        run_server()
        return

    db = AtlasDB()
    if args.cmd == "seed":
        print(json.dumps(seed_atlas_if_empty(db, force=args.force), indent=2))
        return

    if args.cmd == "sync-disk":
        from backend.storage.dossier_store import DossierStore

        seed_atlas_if_empty(db, sync_disk=False, include_bundled=False)
        synced = db.sync_dossiers_from_disk(DossierStore())
        print(json.dumps({"synced_to_db": synced}, indent=2))
        return

    if args.cmd == "research":
        seed_atlas_if_empty(db)
        orch = PipelineOrchestrator(db=db)
        run = asyncio.run(
            orch.execute_sync(
                diagnosis_id=args.diagnosis_id,
                depth=ResearchDepth(args.depth),
                max_cost_usd=args.max_cost,
                start_from_stage=args.from_stage,
                include_tiers=args.include_tiers,
            )
        )
        print(run.model_dump_json(indent=2))
        return

    if args.cmd == "generate-tier":
        from backend.models import ReaderLevel

        seed_atlas_if_empty(db)
        orch = PipelineOrchestrator(db=db)
        run = asyncio.run(
            orch.execute_tier_sync(
                diagnosis_id=args.diagnosis_id,
                tier=ReaderLevel(args.tier),
                max_cost_usd=args.max_cost,
            )
        )
        print(run.model_dump_json(indent=2))
        return

    if args.cmd == "export-static":
        from pathlib import Path

        out = Path(args.out) if args.out else None
        summary = export_static_site(
            db=db, out_dir=out, build_frontend=not args.skip_frontend_build
        )
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
