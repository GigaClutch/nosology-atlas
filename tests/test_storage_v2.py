"""Tests for Storage v2 per-diagnosis document store, disk sync, and query builder."""

from __future__ import annotations

import re
from pathlib import Path

from backend.agents.discovery import _build_search_terms
from backend.agents.nosology import seed_atlas_if_empty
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


def test_storage_v2_round_trip_and_sha256_disk_sync(tmp_path: Path) -> None:
    from backend.models import (
        AnalysisArtifact,
        BPSBreakdown,
        CitationMatrixData,
        CoreHubReport,
        Discipline,
        DisciplinePerspective,
        EpistemicTier,
        KeyTakeaway,
        PaperRecord,
        REPORT_MODULES,
        TheoryComparisonRow,
    )

    db = AtlasDB(db_path=tmp_path / "atlas.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)
    store = DossierStore(root_dir=tmp_path / "dossiers")
    diag_names = {d.id: d.name for d in db.list_diagnoses()}

    test_slugs = ["adhd", "schizophrenia", "major_depressive_disorder"]
    discs = [d.value for d in Discipline]
    n = len(discs)

    for slug in test_slugs:
        node = db.get_diagnosis(slug)
        assert node is not None
        p1 = PaperRecord(
            id=f"P-{slug[:4].upper()}000001",
            diagnosis_id=slug,
            run_id="r_v2",
            title=f"Meta-analysis of {node.name} construct validity",
            venue="World Psychiatry",
            primary_discipline=Discipline.PSYCHIATRY.value,
            citation_count=120,
        )
        p2 = PaperRecord(
            id=f"P-{slug[:4].upper()}000002",
            diagnosis_id=slug,
            run_id="r_v2",
            title=f"Philosophy of {node.name} nosology",
            venue="Philosophy, Psychiatry, & Psychology",
            primary_discipline=Discipline.PHILOSOPHY_OF_PSYCHIATRY.value,
            citation_count=45,
        )
        store.write_bibliography(node=node, run_id="r_v2", papers=[p1, p2], extractions=[], preliminary=False)
        analysis = AnalysisArtifact(
            diagnosis_id=slug,
            run_id="r_v2",
            corpus_stats={"total_papers": 2, "extracted_papers": 2, "full_text_count": 1},
            discipline_counts={Discipline.PSYCHIATRY.value: 1, Discipline.PHILOSOPHY_OF_PSYCHIATRY.value: 1},
            citation_matrix=CitationMatrixData(
                disciplines=discs,
                matrix=[[0.0] * n for _ in range(n)],
                raw_counts=[[0] * n for _ in range(n)],
            ),
            bps_overall=BPSBreakdown(bio=0.5, psycho=0.3, social=0.2),
            validity_index=74.0,
            controversy_index=58.0,
        )
        store.write_analysis(
            node=node,
            analysis=analysis,
            edges=db.list_edges_for_diagnosis(slug),
            diag_names=diag_names,
            preliminary=False,
        )
        hub = CoreHubReport(
            diagnosis_id=slug,
            run_id="r_v2",
            overview_md=f"{node.name} spans biomedical psychiatry [{p1.id}] and philosophy of psychiatry [{p2.id}].",
            key_takeaways=[
                KeyTakeaway(dimension_id=mid, title=title, takeaway=f"Synthesis for {title.lower()} [{p1.id}].", citations=[p1.id])
                for mid, title in REPORT_MODULES
            ],
            discipline_perspectives=[
                DisciplinePerspective(
                    discipline=Discipline.PSYCHIATRY.value,
                    framing=f"Clinical syndrome [{p1.id}].",
                    primary_methods="Meta-analyses",
                    blind_spots="Limited phenomenological depth",
                    key_citations=[p1.id],
                ),
                DisciplinePerspective(
                    discipline=Discipline.PHILOSOPHY_OF_PSYCHIATRY.value,
                    framing=f"Practical kind [{p2.id}].",
                    primary_methods="Conceptual analysis",
                    blind_spots="Limited trial integration",
                    key_citations=[p2.id],
                ),
            ],
            theory_comparisons=[
                TheoryComparisonRow(
                    theory_name="Mainstream Account",
                    tier=EpistemicTier.MAINSTREAM_CONSENSUS,
                    core_claim=f"Consensus model [{p1.id}].",
                    evidence_status="Moderate",
                    mainstream_response="Anchor",
                    citations=[p1.id],
                )
            ],
            validity_index=74.0,
            controversy_index=58.0,
            bps_overall=BPSBreakdown(bio=0.5, psycho=0.3, social=0.2),
        )
        mf, _ = store.write_core_hub(node=node, hub=hub)
        for lvl in (ReaderLevel.NOVICE, ReaderLevel.INTERMEDIATE, ReaderLevel.EXPERT):
            tier_rep = TierReport(
                diagnosis_id=slug,
                run_id="r_v2",
                tier=lvl,
                executive_summary_md=f"{lvl.value.title()} summary for {node.name} [{p1.id}].",
                modules=[
                    TierModuleContent(
                        module_id=mid,
                        title=title,
                        summary_takeaway=f"{title} summary [{p1.id}].",
                        body_md=f"Detailed {lvl.value} explanation of {title.lower()} [{p1.id}] [{p2.id}].",
                        key_citations=[p1.id, p2.id],
                    )
                    for mid, title in REPORT_MODULES
                ],
                based_on_main_sha256=mf.documents["main"].sha256,
            )
            mf, _ = store.write_tier(node=node, tier_report=tier_rep)

        assert mf.research_level == "complete_with_tiers"
        assert mf.paper_count == 2
        for doc_k in ("main", "bibliography", "analysis", "novice", "intermediate", "expert"):
            assert mf.documents[doc_k].status == "ready"

        bib = store.read_bibliography(slug)
        assert bib is not None
        valid_ids = {p.id for p in bib[0]}
        hub_res = store.read_core_hub(slug)
        assert hub_res is not None
        parsed_hub, main_md = hub_res
        assert len(parsed_hub.key_takeaways) == 11
        assert len(parsed_hub.discipline_perspectives) == 2
        cited = set(re.findall(r"\[(P-[A-F0-9]{6,12})\]", main_md))
        assert cited - valid_ids == set()

        for lvl in ("novice", "intermediate", "expert"):
            tier_res = store.read_tier(slug, lvl)
            assert tier_res is not None
            t_rep, t_md = tier_res
            assert len(t_rep.modules) == 11
            cited_t = set(re.findall(r"\[(P-[A-F0-9]{6,12})\]", t_md))
            assert cited_t - valid_ids == set()

    # Incremental SHA-256 disk sync into SQLite
    first_sync = db.sync_dossiers_from_disk(store)
    assert first_sync == len(test_slugs)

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
