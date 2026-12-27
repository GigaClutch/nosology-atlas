"""Tests for Agent 1 (Nosology & Prevalence Mapper) and SQLite AtlasDB."""

from __future__ import annotations

from pathlib import Path

from backend.agents.nosology import seed_atlas_if_empty
from backend.db import AtlasDB


def test_seed_integrity_and_prevalence_ranking(tmp_path: Path) -> None:
    db = AtlasDB(tmp_path / "test.db")
    summary = seed_atlas_if_empty(db)
    assert summary["diagnoses"] >= 90
    assert summary["edges"] >= 180

    nodes = db.list_diagnoses()
    assert len(nodes) == summary["diagnoses"]

    # Every node must have at least one connection (zero orphans)
    orphans = [n.id for n in nodes if n.metrics.degree == 0]
    assert orphans == []

    # Core diagnoses are ranked before contested/emerging, which precede historical
    statuses = [n.status.value for n in nodes]
    core_end = max(i for i, s in enumerate(statuses) if s == "core_dsm_icd")
    contested_start = min(i for i, s in enumerate(statuses) if s == "contested_emerging")
    historical_start = min(i for i, s in enumerate(statuses) if s == "historical")
    assert core_end < contested_start < historical_start

    # Check shortest comorbidity path works
    path = db.shortest_path("major_depressive_disorder", "schizophrenia")
    assert len(path) >= 2
    assert path[0] == "major_depressive_disorder"
    assert path[-1] == "schizophrenia"


def test_reseed_idempotency_preserves_research_state(tmp_path: Path) -> None:
    db = AtlasDB(tmp_path / "test.db")
    seed_atlas_if_empty(db)
    db.update_diagnosis_research_state(
        "major_depressive_disorder",
        research_status="researched",
        latest_run_id="run_test123",
        audit_score=91.5,
        validity_index=68.0,
        controversy_index=74.0,
    )
    # Forced re-seed must NOT clobber researched status or audit scores
    seed_atlas_if_empty(db, force=True)
    mdd = db.get_diagnosis("major_depressive_disorder")
    assert mdd is not None
    assert mdd.research_status == "researched"
    assert mdd.latest_run_id == "run_test123"
    assert mdd.audit_score == 91.5
