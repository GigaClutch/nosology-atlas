"""Modular bulk population & deterministic corpus repair package for Nosology Atlas.

Submodules:
- `backend.bulk.waves`    — Wave 1–4 diagnosis lists and checkpoint/work-dir helpers
- `backend.bulk.discover` — Zero-cost literature discovery, chunk emission, and catalog status
- `backend.bulk.pipeline` — Extraction validation, mechanical audit gate, and atomic Storage v2 commit
- `backend.bulk.repair`   — Citation backfill, relevance triage, audit repairs, and taxonomy/matrix rebuild
"""

from __future__ import annotations

from backend.bulk.discover import (
    _merge_papers_preserving_existing,
    _write_extraction_chunks,
    cmd_discover,
    cmd_status,
)
from backend.bulk.pipeline import (
    MODULE_TITLE_MAP,
    _bundle_source_texts,
    _parse_hub_draft,
    cmd_analyze,
    cmd_commit,
    cmd_mech_audit,
)
from backend.bulk.repair import (
    _normalize_paper_urls,
    cmd_audit_relevance,
    cmd_rebuild_taxonomy_and_matrices,
    cmd_repair_audit_data,
    cmd_repair_citations,
)
from backend.bulk.waves import (
    WAVE1_FLAGSHIP_SLUGS,
    WAVE2_SLUGS,
    WAVE3_SLUGS,
    WAVE4_SLUGS,
    _load_checkpoint,
    _save_checkpoint,
    bulk_root,
    slug_work_dir,
)

__all__ = [
    "MODULE_TITLE_MAP",
    "WAVE1_FLAGSHIP_SLUGS",
    "WAVE2_SLUGS",
    "WAVE3_SLUGS",
    "WAVE4_SLUGS",
    "_bundle_source_texts",
    "_load_checkpoint",
    "_merge_papers_preserving_existing",
    "_normalize_paper_urls",
    "_parse_hub_draft",
    "_save_checkpoint",
    "_write_extraction_chunks",
    "bulk_root",
    "cmd_analyze",
    "cmd_audit_relevance",
    "cmd_commit",
    "cmd_discover",
    "cmd_mech_audit",
    "cmd_rebuild_taxonomy_and_matrices",
    "cmd_repair_audit_data",
    "cmd_repair_citations",
    "cmd_status",
    "slug_work_dir",
]
