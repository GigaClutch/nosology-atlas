"""CLI entrypoint for `python -m backend.bulk ...`."""

from __future__ import annotations

import argparse
import asyncio
import json
import sys

from backend.agents.nosology import seed_atlas_if_empty
from backend.bulk import (
    WAVE1_FLAGSHIP_SLUGS,
    WAVE2_SLUGS,
    WAVE3_SLUGS,
    WAVE4_SLUGS,
    cmd_analyze,
    cmd_audit_relevance,
    cmd_commit,
    cmd_discover,
    cmd_mech_audit,
    cmd_rebuild_taxonomy_and_matrices,
    cmd_repair_audit_data,
    cmd_repair_citations,
    cmd_status,
)
from backend.db import AtlasDB
from backend.storage.dossier_store import DossierStore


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
    rt = sub.add_parser(
        "rebuild-taxonomy",
        help="Reclassify all ~17,900 papers & extractions into 4 Approaches x 17 Disciplines and symmetrically re-resolve citation matrices ($0 LLM)",
    )
    rt.add_argument("--concurrency", type=int, default=5, help="Concurrent dossier enrichment workers (default: 5)")
    rt.add_argument("--offline", action="store_true", help="Skip remote Europe PMC / OpenAlex resolution and use disk cache only")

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

    if args.cmd == "rebuild-taxonomy":
        res = asyncio.run(
            cmd_rebuild_taxonomy_and_matrices(
                db,
                store,
                concurrency=args.concurrency,
                resolve_remote=not args.offline,
            )
        )
        print(json.dumps(res, indent=2))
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
