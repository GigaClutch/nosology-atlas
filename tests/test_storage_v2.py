"""Tests for Storage v2 per-diagnosis document store, pilot migration, disk sync, and query builder."""

from __future__ import annotations

import re
from pathlib import Path

from backend.agents.discovery import _build_search_terms
from backend.agents.nosology import seed_atlas_if_empty
from backend.config import ROOT_DIR
from backend.db import AtlasDB
from backend.models import ReaderLevel, TierModuleContent, TierReport
from backend.storage.dossier_store import DossierStore


def test_build_search_terms_handles_slashes_and_parentheticals(tmp_path: Path) -> None:
    db = AtlasDB(db_path=tmp_path / "atlas.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)

    # Check every diagnosis in the catalog produces clean terms without raw " / "
    for node in db.list_diagnoses():
        primary, oa_clause, pm_clause = _build_search_terms(node)
        assert primary.strip()
        assert " / " not in primary
        assert " / " not in oa_clause
        assert " / " not in pm_clause
        assert "Historical Construct" not in oa_clause
        assert "Declassification" not in primary

    # Check high-risk edge cases explicitly
    tobacco = db.get_diagnosis("tobacco_nicotine_use_disorder")
    assert tobacco is not None
    primary, oa_clause, pm_clause = _build_search_terms(tobacco)
    assert "Nicotine Use Disorder" in oa_clause or "Tobacco Use Disorder" in oa_clause
    assert "Tobacco Use Disorder" in pm_clause

    alz = db.get_diagnosis("alzheimers_neurocognitive_disorder")
    assert alz is not None
    primary, oa_clause, _ = _build_search_terms(alz)
    assert primary == "Alzheimer's Disease"
    assert "Major Neurocognitive Disorder" in oa_clause

    cds = db.get_diagnosis("cognitive_disengagement_syndrome")
    assert cds is not None
    _, oa_clause, _ = _build_search_terms(cds)
    assert "Sluggish Cognitive Tempo" in oa_clause

    pdd = db.get_diagnosis("persistent_depressive_disorder")
    assert pdd is not None
    _, oa_clause, _ = _build_search_terms(pdd)
    assert "Dysthymia" in oa_clause

    fnd = db.get_diagnosis("functional_neurological_disorder")
    assert fnd is not None
    _, oa_clause, _ = _build_search_terms(fnd)
    assert "Conversion Disorder" in oa_clause

    homo = db.get_diagnosis("homosexuality_dsm_historical")
    assert homo is not None
    _, oa_clause, pm_clause = _build_search_terms(homo)
    assert "DSM" in oa_clause
    assert "ego-dystonic homosexuality" in pm_clause.lower()


def test_pilot_migration_round_trip_and_sha256_disk_sync(tmp_path: Path) -> None:
    db = AtlasDB(db_path=tmp_path / "atlas.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)
    store = DossierStore(root_dir=tmp_path / "dossiers")
    diag_names = {d.id: d.name for d in db.list_diagnoses()}

    pilot_dir = ROOT_DIR / "data" / "pilot_dossiers"
    pilot_files = sorted(pilot_dir.glob("*.json"))
    assert len(pilot_files) >= 3

    for jf in pilot_files:
        slug = jf.stem
        node = db.get_diagnosis(slug)
        assert node is not None
        manifest = store.migrate_legacy_pilot(
            pilot_json_path=jf,
            node=node,
            all_edges=db.list_edges_for_diagnosis(slug),
            diag_names=diag_names,
        )
        assert manifest.research_level == "complete_with_tiers"
        assert manifest.paper_count >= 40
        assert manifest.documents["main"].status == "ready"
        assert manifest.documents["bibliography"].status == "ready"
        assert manifest.documents["analysis"].status == "ready"
        assert manifest.documents["novice"].status == "ready"
        assert manifest.documents["intermediate"].status == "ready"
        assert manifest.documents["expert"].status == "ready"

        # Round-trip parse main.md and tier .md files
        bib = store.read_bibliography(slug)
        assert bib is not None
        valid_ids = {p.id for p in bib[0]}

        hub_res = store.read_core_hub(slug)
        assert hub_res is not None
        hub, main_md = hub_res
        assert len(hub.key_takeaways) == 11
        assert len(hub.discipline_perspectives) >= 6
        assert len(hub.theory_comparisons) >= 4

        # Verify 100% valid citations across main.md and all 3 migrated tier .md files (including ADHD bug fix!)
        for text in [main_md]:
            cited = set(re.findall(r"\[(P-[A-F0-9]{6,12})\]", text))
            assert cited - valid_ids == set(), f"Invalid citations in {slug}/main.md: {cited - valid_ids}"

        for lvl in ("novice", "intermediate", "expert"):
            tier_res = store.read_tier(slug, lvl)
            assert tier_res is not None
            t_rep, t_md = tier_res
            assert len(t_rep.modules) == 11
            cited = set(re.findall(r"\[(P-[A-F0-9]{6,12})\]", t_md))
            assert cited - valid_ids == set(), f"Invalid citations in {slug}/{lvl}.md: {cited - valid_ids}"

    # Incremental SHA-256 disk sync into SQLite
    first_sync = db.sync_dossiers_from_disk(store)
    assert first_sync == len(pilot_files)

    second_sync = db.sync_dossiers_from_disk(store)
    assert second_sync == 0  # SHA-256 unchanged -> skipped cleanly

    adhd_node = db.get_diagnosis("adhd")
    assert adhd_node is not None
    assert adhd_node.research_status == "researched"
    assert adhd_node.available_docs.get("main") == "ready"
    assert adhd_node.available_docs.get("novice") == "ready"
    assert db.get_document("adhd", "main") is not None
    assert db.get_document("adhd", "expert") is not None

    # Updating a tier document updates manifest SHA-256 and triggers incremental re-sync of just 1 slug
    existing_tier, _ = store.read_tier("adhd", "novice") or (None, "")
    assert existing_tier is not None
    updated_tier = TierReport(
        diagnosis_id="adhd",
        run_id=existing_tier.run_id,
        tier=ReaderLevel.NOVICE,
        executive_summary_md=existing_tier.executive_summary_md + "\n\nUpdated note.",
        modules=[
            TierModuleContent(
                module_id=m.module_id,
                title=m.title,
                summary_takeaway=m.summary_takeaway,
                body_md=m.body_md,
                key_citations=m.key_citations,
            )
            for m in existing_tier.modules
        ],
        based_on_main_sha256=existing_tier.based_on_main_sha256,
    )
    store.write_tier(node=adhd_node, tier_report=updated_tier)
    third_sync = db.sync_dossiers_from_disk(store)
    assert third_sync == 1
