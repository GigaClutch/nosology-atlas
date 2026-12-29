"""Phase 3 tests: Research Depth Score, stratified core selection, non-destructive merge, and Interdisciplinary Observatory."""

from __future__ import annotations

from pathlib import Path

from backend.agents.analysis import compute_research_depth
from backend.agents.discovery import select_stratified_core_papers
from backend.agents.interdisciplinary import compute_interdisciplinary_atlas
from backend.agents.nosology import seed_atlas_if_empty
from backend.bulk import _merge_papers_preserving_existing
from backend.db import AtlasDB
from backend.models import (
    AnalysisArtifact,
    BPSBreakdown,
    CitationMatrixData,
    CoreHubReport,
    Discipline,
    DisciplinePerspective,
    PaperRecord,
)
from backend.storage.dossier_store import DossierStore


def test_research_depth_scoring_tiers() -> None:
    prelim = compute_research_depth(
        papers_scanned=15,
        papers_deep_extracted=0,
        full_text_count=2,
        discipline_counts={Discipline.PSYCHIATRY.value: 12, Discipline.CLINICAL_PSYCHOLOGY.value: 3},
        resolved_reference_edges=10,
        has_global_timeline=False,
        is_audited=False,
    )
    assert prelim.score < 35.0
    assert prelim.tier in ("Preliminary", "Foundational")

    comprehensive = compute_research_depth(
        papers_scanned=290,
        papers_deep_extracted=44,
        full_text_count=18,
        discipline_counts={d.value: 20 for d in Discipline},
        resolved_reference_edges=1400,
        has_global_timeline=True,
        is_audited=True,
    )
    assert comprehensive.score >= 95.0
    assert comprehensive.tier == "Comprehensive"
    assert comprehensive.disciplines_well_covered == 17


def test_stratified_core_selection_balances_all_disciplines() -> None:
    papers: list[PaperRecord] = []
    idx = 0
    for d in Discipline:
        count = 60 if d == Discipline.PSYCHIATRY else 10
        for j in range(count):
            idx += 1
            papers.append(
                PaperRecord(
                    id=f"P-{idx:010X}",
                    diagnosis_id="schizophrenia",
                    run_id="r1",
                    title=f"{d.value} Paper {j}",
                    year=2020 + (j % 5),
                    citation_count=200 - j if d == Discipline.PSYCHIATRY else 50 - j,
                    primary_discipline=d.value,
                    abstract="Detailed study abstract " * 15,
                    text_depth="full_text" if j < 2 else "abstract_only",
                )
            )

    selected = select_stratified_core_papers(papers, target=42)
    assert len(selected) == 42
    by_disc = {d.value: sum(1 for p in selected if p.primary_discipline == d.value) for d in Discipline}
    for d in Discipline:
        assert by_disc[d.value] >= 2, f"Expected >=2 papers from {d.value}, got {by_disc[d.value]}"


def test_non_destructive_merge_preserves_existing_ids() -> None:
    existing = [
        PaperRecord(
            id="P-KEEP000001",
            diagnosis_id="schizophrenia",
            run_id="r_old",
            title="Landmark Schizophrenia Review",
            doi="10.1000/landmark",
            openalex_id="W100",
        ),
    ]
    incoming = [
        # Duplicate by DOI with different synthetic ID -> must NOT duplicate
        PaperRecord(
            id="P-DUPL000002",
            diagnosis_id="schizophrenia",
            run_id="r_new",
            title="Landmark Schizophrenia Review",
            doi="10.1000/landmark",
            openalex_id="W100",
        ),
        # Brand new paper -> must append with existing run_id
        PaperRecord(
            id="P-NEWW000003",
            diagnosis_id="schizophrenia",
            run_id="r_new",
            title="Philosophy of Psychiatric Kinds",
            doi="10.1000/phil",
            openalex_id="W200",
        ),
    ]
    merged = _merge_papers_preserving_existing(existing, incoming, run_id="r_old")
    assert len(merged) == 2
    assert merged[0].id == "P-KEEP000001"
    assert merged[1].id == "P-NEWW000003"
    assert merged[1].run_id == "r_old"


def test_interdisciplinary_observatory_aggregation(tmp_path: Path) -> None:
    db = AtlasDB(tmp_path / "atlas.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)
    store = DossierStore(root_dir=tmp_path / "dossiers")
    diag_names = {d.id: d.name for d in db.list_diagnoses()}

    node = db.get_diagnosis("schizophrenia")
    assert node is not None
    discs = [d.value for d in Discipline]
    n_discs = len(discs)
    psy_idx = discs.index(Discipline.PSYCHIATRY.value)
    phil_idx = discs.index(Discipline.PHILOSOPHY_OF_PSYCHIATRY.value)
    # Construct stark asymmetry: Philosophy cites Psychiatry 40 times; Psychiatry cites Philosophy 1 time
    raw = [[0] * n_discs for _ in range(n_discs)]
    raw[psy_idx][psy_idx] = 80
    raw[psy_idx][phil_idx] = 1
    raw[phil_idx][phil_idx] = 20
    raw[phil_idx][psy_idx] = 40
    norm = [
        [round(v / sum(row), 3) if sum(row) else 0.0 for v in row]
        for row in raw
    ]
    analysis = AnalysisArtifact(
        diagnosis_id=node.id,
        run_id="run_test",
        corpus_stats={"total_papers": 250, "extracted_papers": 42, "full_text_count": 16, "bps_framing_divergence": 48.5},
        discipline_counts={d: 15 for d in discs},
        citation_matrix=CitationMatrixData(
            disciplines=discs,
            matrix=norm,
            raw_counts=raw,
            self_citation_rates={discs[psy_idx]: 0.988, discs[phil_idx]: 0.333},
            cross_discipline_index=29.1,
            resolved_reference_edges=141,
        ),
        bps_overall=BPSBreakdown(bio=0.55, psycho=0.25, social=0.20),
        bps_by_discipline={
            Discipline.PSYCHIATRY.value: BPSBreakdown(bio=0.70, psycho=0.20, social=0.10),
            Discipline.PHILOSOPHY_OF_PSYCHIATRY.value: BPSBreakdown(bio=0.20, psycho=0.30, social=0.50),
        },
        weird_analysis={"weird_pct": 82.0, "non_weird_pct": 18.0, "known_geo_count": 200, "unknown_geo_count": 50},
        validity_index=74.0,
        controversy_index=66.0,
    )
    store.write_analysis(node=node, analysis=analysis, edges=[], diag_names=diag_names, preliminary=False)
    hub = CoreHubReport(
        diagnosis_id=node.id,
        run_id="run_test",
        overview_md="Overview of schizophrenia research across four broad epistemic approaches and seventeen disciplines.",
        discipline_perspectives=[
            DisciplinePerspective(
                discipline=Discipline.PSYCHIATRY.value,
                framing="Clinical syndrome framed around psychosis criteria.",
                primary_methods="RCTs and longitudinal clinical cohorts.",
                blind_spots="Limited phenomenological engagement with lived meaning.",
            ),
            DisciplinePerspective(
                discipline=Discipline.PHILOSOPHY_OF_PSYCHIATRY.value,
                framing="Contested natural-kind vs practical-kind construct.",
                primary_methods="Conceptual analysis and phenomenology.",
                blind_spots="Sparse empirical sample testing.",
            ),
        ],
    )
    store.write_core_hub(node=node, hub=hub)

    payload = compute_interdisciplinary_atlas(db, store)
    assert payload["summary"]["total_conditions"] == 100
    assert payload["summary"]["total_resolved_citation_edges"] == 141
    assert len(payload["asymmetric_boundaries"]) >= 1
    top_wall = payload["asymmetric_boundaries"][0]
    assert top_wall["citing_discipline"] == Discipline.PHILOSOPHY_OF_PSYCHIATRY.value
    assert top_wall["cited_discipline"] == Discipline.PSYCHIATRY.value
    assert top_wall["asymmetry_gap_pp"] > 60.0

    # Verify 4-Approach roll-up also surfaces Philosophical -> Biological asymmetric wall!
    assert len(payload["approach_asymmetric_boundaries"]) >= 1
    top_app_wall = payload["approach_asymmetric_boundaries"][0]
    assert top_app_wall["citing_discipline"] == "philosophical"
    assert top_app_wall["cited_discipline"] == "biological"
    assert top_app_wall["asymmetry_gap_pp"] > 60.0

    scz_row = next(c for c in payload["conditions"] if c["id"] == "schizophrenia")
    assert scz_row["paper_count"] == 250
    assert scz_row["research_depth_score"] is not None
    assert Discipline.PHILOSOPHY_OF_PSYCHIATRY.value in scz_row["perspectives"]
