"""Regression tests covering every finding from the December 2026 codebase audit."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from backend.agents.analysis import (
    _match_diagnosis_names,
    compute_bibliometric_analysis,
)
from backend.agents.audit import RawEpistemicAudit
from backend.agents.extraction import verify_verbatim_quote
from backend.agents.interdisciplinary import compute_interdisciplinary_atlas
from backend.agents.nosology import seed_atlas_if_empty
from backend.bulk import _bundle_source_texts, cmd_commit
from backend.config import ROOT_DIR, settings
from backend.db import AtlasDB
from backend.export_static import export_static_site
from backend.handoff import approve_handoff, ingest_to_review
from backend.llm.gateway import BudgetExceededError, CostTracker, estimate_cost_usd
from backend.models import (
    AnalysisArtifact,
    BPSBreakdown,
    CitationMatrixData,
    CoreHubReport,
    DiagnosticCluster,
    DiagnosisNode,
    DiagnosisStatus,
    Discipline,
    EpistemicTier,
    KeyTakeaway,
    PaperExtraction,
    PaperRecord,
    REPORT_MODULES,
    ResearchDepth,
    ResearchRun,
)
from backend.orchestrator import PipelineOrchestrator
from backend.sources.openalex import classify_openalex_discipline
from backend.sources.sep import (
    SEP_ENTRIES_BY_CLUSTER,
    SEP_ENTRIES_BY_DIAGNOSIS,
    fetch_sep_philosophy_sources,
)
from backend.storage.dossier_store import DossierStore


# ---------------------------------------------------------------------------
# Findings #1 & #2: Static file boundary, TrustedHost, cross-site writes, budget cap
# ---------------------------------------------------------------------------


def test_server_blocks_path_traversal_cross_site_writes_and_unbounded_budgets(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import backend.server as srv

    fake_dist = tmp_path / "dist"
    fake_dist.mkdir()
    (fake_dist / "index.html").write_text("<html>ok</html>", encoding="utf-8")
    secret_env = tmp_path / ".env"
    secret_env.write_text("ANTHROPIC_API_KEY=secret-test-value", encoding="utf-8")
    monkeypatch.setattr(srv, "FRONTEND_DIST", fake_dist)

    with TestClient(srv.app, base_url="http://localhost") as client:
        # Path traversal attempts must never leak files outside FRONTEND_DIST
        for bad_path in ("/..%2f.env", "/../.env", "/..%2f..%2f.env", "/..%2f..%2fpyproject.toml"):
            r = client.get(bad_path)
            assert "secret-test-value" not in r.text
            assert "nosology-atlas" not in r.text

        # Unknown cross-site Origin on write endpoints must receive 403
        r_csrf = client.post(
            "/api/diagnoses/adhd/tiers/novice",
            headers={"Origin": "https://evil.example"},
        )
        assert r_csrf.status_code == 403

        # Unbounded / invalid max_cost_usd must be rejected with 422
        r_huge = client.post(
            "/api/diagnoses/adhd/research",
            json={"depth": "standard", "max_cost_usd": 1_000_000_000},
            headers={"Origin": "http://localhost:5173"},
        )
        assert r_huge.status_code == 422

        r_zero = client.post(
            "/api/diagnoses/adhd/tiers/novice",
            json={"max_cost_usd": 0},
            headers={"Origin": "http://localhost:5173"},
        )
        assert r_zero.status_code == 422

    # Unknown Host header rejected by TrustedHostMiddleware
    with TestClient(srv.app, base_url="http://evil.attacker.invalid") as bad_host_client:
        r_host = bad_host_client.get("/api/health")
        assert r_host.status_code == 400


# ---------------------------------------------------------------------------
# Finding #3: Audit gate rejects negative/unknown verdicts, empty audits, <6 checks
# ---------------------------------------------------------------------------


def test_audit_verdict_coercion_rejects_empty_and_unknown_and_preserves_unsupported() -> None:
    # Empty audit must fail validation (no silent 80.0 defaults)
    with pytest.raises(ValidationError):
        RawEpistemicAudit.model_validate({})

    # "contradicted" and "not supported" must become "unsupported", never "supported"
    parsed = RawEpistemicAudit.model_validate(
        {
            "claim_spot_checks": [
                {"module_id": "m1", "claim": "c1", "cited_paper_id": "P-11111111", "verdict": "contradicted", "note": "n"},
                {"module_id": "m2", "claim": "c2", "cited_paper_id": "P-11111111", "verdict": "not supported", "note": "n"},
                {"module_id": "m3", "claim": "c3", "cited_paper_id": "P-11111111", "verdict": "partially supported", "note": "n"},
                {"module_id": "m4", "claim": "c4", "cited_paper_id": "P-11111111", "verdict": "overclaimed", "note": "n"},
            ],
            "disciplinary_balance_score": 82,
            "fringe_fairness_score": 84,
            "tier_consistency_score": 86,
        }
    )
    verdicts = [c.verdict for c in parsed.claim_spot_checks]
    assert verdicts == ["unsupported", "unsupported", "partially_supported", "overstated"]

    # Unrecognized verdict must raise ValidationError instead of defaulting to "supported"
    with pytest.raises(ValidationError):
        RawEpistemicAudit.model_validate(
            {
                "claim_spot_checks": [
                    {"module_id": "m1", "claim": "c1", "cited_paper_id": "P-11111111", "verdict": "ambiguous_xyz", "note": "n"}
                ],
                "disciplinary_balance_score": 85,
                "fringe_fairness_score": 85,
                "tier_consistency_score": 85,
            }
        )


def _empty_cm(cross_discipline_index: float = 0.0) -> CitationMatrixData:
    discs = [d.value for d in Discipline]
    n = len(discs)
    return CitationMatrixData(
        disciplines=discs,
        matrix=[[0.0] * n for _ in range(n)],
        raw_counts=[[0] * n for _ in range(n)],
        cross_discipline_index=cross_discipline_index,
    )


def test_cmd_commit_blocks_short_or_unsupported_audits(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import backend.bulk as bulk_mod

    db = AtlasDB(db_path=tmp_path / "atlas.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)
    store = DossierStore(root_dir=tmp_path / "dossiers")
    monkeypatch.setattr(settings, "cache_dir", tmp_path / "cache")

    slug = "adhd"
    node = db.get_diagnosis(slug)
    assert node is not None
    paper = PaperRecord(
        id="P-AAA1111111",
        diagnosis_id=slug,
        run_id="r1",
        title="ADHD psychiatry review",
        venue="World Psychiatry",
        primary_discipline=Discipline.PSYCHIATRY.value,
    )
    ext = PaperExtraction(
        paper_id=paper.id,
        diagnosis_id=slug,
        run_id="r1",
        primary_discipline=Discipline.PSYCHIATRY.value,
        bps_bio=0.5,
        bps_psycho=0.3,
        bps_social=0.2,
    )
    analysis = AnalysisArtifact(
        diagnosis_id=slug,
        run_id="r1",
        citation_matrix=_empty_cm(),
        bps_overall=BPSBreakdown(bio=0.5, psycho=0.3, social=0.2),
        validity_index=80.0,
        controversy_index=40.0,
    )
    store.write_bibliography(node=node, run_id="r1", papers=[paper], extractions=[ext], preliminary=False)
    store.write_analysis(node=node, analysis=analysis, edges=[], diag_names={slug: node.name}, preliminary=False)

    wdir = bulk_mod.slug_work_dir(slug)
    hub_draft = {
        "overview_md": "ADHD overview text " * 20 + f"[{paper.id}]",
        "key_takeaways": [
            {"dimension_id": mid, "takeaway": f"Takeaway for {mid} [{paper.id}].", "citations": [paper.id]}
            for mid, _ in REPORT_MODULES
        ],
        "discipline_perspectives": [],
        "theory_comparisons": [],
    }
    (wdir / "hub_draft.json").write_text(json.dumps(hub_draft), encoding="utf-8")

    # Case 1: Fewer than 6 spot-checks must be rejected
    (wdir / "audit_draft.json").write_text(
        json.dumps(
            {
                "claim_spot_checks": [
                    {"module_id": "overview", "claim": "c", "cited_paper_id": paper.id, "verdict": "supported", "note": "ok"}
                ],
                "disciplinary_balance_score": 90,
                "fringe_fairness_score": 90,
                "tier_consistency_score": 90,
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="minimum 6"):
        cmd_commit(db, store, slug)

    # Case 2: Any unsupported verdict must be rejected
    (wdir / "audit_draft.json").write_text(
        json.dumps(
            {
                "claim_spot_checks": [
                    {"module_id": f"m{i}", "claim": f"c{i}", "cited_paper_id": paper.id, "verdict": "supported", "note": "ok"}
                    for i in range(5)
                ]
                + [
                    {"module_id": "m6", "claim": "bad", "cited_paper_id": paper.id, "verdict": "contradicted", "note": "wrong"}
                ],
                "disciplinary_balance_score": 90,
                "fringe_fairness_score": 90,
                "tier_consistency_score": 90,
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="unsupported"):
        cmd_commit(db, store, slug)


# ---------------------------------------------------------------------------
# Findings #4 & #7: Real per-discipline BPS averages & None for unextracted conditions
# ---------------------------------------------------------------------------


def test_interdisciplinary_real_bps_splits_and_blank_unextracted_scores(tmp_path: Path) -> None:
    db = AtlasDB(db_path=tmp_path / "atlas.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)
    store = DossierStore(root_dir=tmp_path / "dossiers")

    adhd = db.get_diagnosis("adhd")
    mdd = db.get_diagnosis("major_depressive_disorder")
    assert adhd and mdd

    # Extracted condition with distinct Neuroscience vs Sociology BPS profiles
    an_adhd = AnalysisArtifact(
        diagnosis_id="adhd",
        run_id="r1",
        corpus_stats={"total_papers": 10, "extracted_papers": 4, "full_text_count": 2},
        citation_matrix=_empty_cm(),
        bps_overall=BPSBreakdown(bio=0.5, psycho=0.25, social=0.25),
        bps_by_discipline={
            Discipline.NEUROSCIENCE_GENETICS.value: BPSBreakdown(bio=0.80, psycho=0.15, social=0.05),
            Discipline.SOCIOLOGY_ANTHROPOLOGY.value: BPSBreakdown(bio=0.10, psycho=0.30, social=0.60),
        },
        validity_index=82.0,
        controversy_index=54.0,
    )
    store.write_analysis(node=adhd, analysis=an_adhd, edges=[], diag_names={"adhd": adhd.name}, preliminary=False)

    # Unextracted condition (extracted_papers == 0) even with legacy default numbers in AnalysisArtifact
    an_mdd = AnalysisArtifact(
        diagnosis_id="major_depressive_disorder",
        run_id="r2",
        corpus_stats={"total_papers": 12, "extracted_papers": 0, "full_text_count": 3},
        citation_matrix=_empty_cm(),
        bps_overall=BPSBreakdown(bio=0.34, psycho=0.33, social=0.33),
        validity_index=55.0,
        controversy_index=50.0,
    )
    store.write_analysis(node=mdd, analysis=an_mdd, edges=[], diag_names={"major_depressive_disorder": mdd.name}, preliminary=True)

    obs = compute_interdisciplinary_atlas(db, store)
    profiles = {p["discipline"]: p for p in obs["discipline_profiles"]}

    # Finding #4: Neuro and Soc get distinct real averages; empty discipline gets None (not 33/33/33)
    assert profiles[Discipline.NEUROSCIENCE_GENETICS.value]["avg_bps"] == {"bio": 80.0, "psycho": 15.0, "social": 5.0}
    assert profiles[Discipline.SOCIOLOGY_ANTHROPOLOGY.value]["avg_bps"] == {"bio": 10.0, "psycho": 30.0, "social": 60.0}
    assert profiles[Discipline.PHILOSOPHY_OF_PSYCHIATRY.value]["avg_bps"] is None

    # Finding #7: Unextracted conditions have None for validity/controversy/BPS
    conds = {c["id"]: c for c in obs["conditions"]}
    assert conds["major_depressive_disorder"]["validity_index"] is None
    assert conds["major_depressive_disorder"]["controversy_index"] is None
    assert conds["major_depressive_disorder"]["bps_bio"] is None
    assert conds["adhd"]["validity_index"] == 82.0


@pytest.mark.asyncio
async def test_analysis_returns_none_scores_when_unextracted_and_excludes_unclassified_matrix_edges() -> None:
    node = DiagnosisNode(
        id="test_cond",
        name="Test Condition",
        short_name="Test",
        cluster=DiagnosticCluster.MOOD,
        status=DiagnosisStatus.CORE_DSM_ICD,
        prevalence_rank=1,
    )
    # Two works with zero discipline keywords -> unclassified under symmetric classifier
    p1 = PaperRecord(
        id="P-1000000001",
        diagnosis_id="test_cond",
        run_id="r1",
        openalex_id="W1",
        title="Unmatched generic title alpha",
        venue="General Journal",
        primary_discipline=Discipline.LIVED_EXPERIENCE_CRITICAL.value,
        retrieval_track="critical_lived_heterodox",
        referenced_work_ids=["W2"],
    )
    p2 = PaperRecord(
        id="P-1000000002",
        diagnosis_id="test_cond",
        run_id="r1",
        openalex_id="W2",
        title="Unmatched generic title beta",
        venue="Another Journal",
        primary_discipline=Discipline.PSYCHIATRY.value,
        referenced_work_ids=[],
    )

    # Finding #5: symmetric classifier returns "unclassified" when no keywords match
    disc, _ = classify_openalex_discipline(
        {"title": p1.title, "primary_location": {"source": {"display_name": p1.venue}}},
        retrieval_track="critical_lived_heterodox",
        allow_unclassified=True,
        use_track_hint=False,
    )
    assert disc == "unclassified"

    an = await compute_bibliometric_analysis(
        node=node,
        run_id="r1",
        papers=[p1, p2],
        extractions=[],
        persist_edges=False,
    )
    # Finding #7: no placeholder scores when extractions == []
    assert an.validity_index is None
    assert an.controversy_index is None
    assert an.bps_overall is None
    # Finding #5: unclassified citing paper edge excluded and counted
    assert an.citation_matrix.resolved_reference_edges == 0
    assert an.corpus_stats["unclassified_reference_edges"] == 1


# ---------------------------------------------------------------------------
# Finding #8: Strict comorbidity matcher & compound splitting
# ---------------------------------------------------------------------------


def test_strict_comorbidity_matcher_rejects_umbrellas_and_splits_compounds(tmp_path: Path) -> None:
    db = AtlasDB(db_path=tmp_path / "atlas.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)
    all_nodes = db.list_diagnoses()

    # Broad umbrella terms must match nothing
    assert _match_diagnosis_names("Bipolar disorder", all_nodes, "major_depressive_disorder") == []
    assert _match_diagnosis_names("anxiety", all_nodes, "major_depressive_disorder") == []
    assert _match_diagnosis_names("personality disorder", all_nodes, "major_depressive_disorder") == []

    # Self-mention on MDD page must NOT fall through to MDD with Seasonal Pattern
    assert _match_diagnosis_names("Major Depressive Disorder", all_nodes, "major_depressive_disorder") == []

    # Complex PTSD must map to complex_ptsd, never plain PTSD
    c_hits = _match_diagnosis_names("Complex PTSD", all_nodes, "borderline_personality_disorder")
    assert [n.id for n in c_hits] == ["complex_ptsd"]

    # Compound phrase splits into all three specific diagnoses
    compound = _match_diagnosis_names(
        "PTSD, panic disorder and social anxiety", all_nodes, "major_depressive_disorder"
    )
    assert {n.id for n in compound} == {
        "post_traumatic_stress_disorder",
        "panic_disorder",
        "social_anxiety_disorder",
    }


# ---------------------------------------------------------------------------
# Finding #9: SEP retired page filter & no invented citations/US geo
# ---------------------------------------------------------------------------


@pytest.mark.asyncio
async def test_sep_skips_retired_pages_and_removes_invented_metrics(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # No mental-illness slugs left in SEP tables
    for entries in list(SEP_ENTRIES_BY_DIAGNOSIS.values()) + list(SEP_ENTRIES_BY_CLUSTER.values()):
        for slug, _ in entries:
            assert slug != "mental-illness"

    cache_sep = tmp_path / "sep"
    cache_sep.mkdir()
    # Retired page cached for delusion
    (cache_sep / "delusion.html").write_text(
        "<html><h1>Document Retired</h1><div id='main-text'>"
        + ("This document has been retired from the Stanford Encyclopedia of Philosophy. " * 20)
        + "</div><div id='bibliography'></div></html>",
        encoding="utf-8",
    )
    # Valid page cached for mental-disorder
    (cache_sep / "mental-disorder.html").write_text(
        "<html><h1>Mental Disorder</h1><meta name='DC.creator' content='Rachel Cooper'>"
        "First published 2020<div id='main-text'>"
        + ("Philosophical accounts of schizophrenia and mental disorder examine natural kinds. " * 20)
        + "</div><div id='bibliography'></div></html>",
        encoding="utf-8",
    )
    monkeypatch.setattr(settings, "cache_dir", tmp_path)

    node = DiagnosisNode(
        id="schizophrenia",
        name="Schizophrenia",
        short_name="Schizophrenia",
        cluster=DiagnosticCluster.PSYCHOTIC,
        status=DiagnosisStatus.CORE_DSM_ICD,
        prevalence_rank=30,
    )
    records = await fetch_sep_philosophy_sources(node, run_id="r_sep", cache_dir=cache_sep)
    assert len(records) == 1
    assert "Mental Disorder" in records[0].title
    assert records[0].citation_count == 0
    assert records[0].author_countries == []


# ---------------------------------------------------------------------------
# Finding #11: Failed re-run leaves an existing finished hub untouched
# ---------------------------------------------------------------------------


@pytest.mark.asyncio
async def test_failed_rerun_leaves_existing_hub_untouched(tmp_path: Path) -> None:
    from tests.test_audit_and_e2e import StubEPMC, StubLLMGateway, StubOpenAlex

    db = AtlasDB(db_path=tmp_path / "atlas.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)
    store = DossierStore(root_dir=tmp_path / "dossiers")

    # Seed an existing completed hub for ADHD
    node = db.get_diagnosis("adhd")
    assert node is not None
    orig_paper = PaperRecord(
        id="P-ORIG000001",
        diagnosis_id="adhd",
        run_id="orig_run",
        title="Original ADHD meta-analysis in World Psychiatry",
        venue="World Psychiatry",
        primary_discipline=Discipline.PSYCHIATRY.value,
    )
    orig_ext = PaperExtraction(
        paper_id=orig_paper.id,
        diagnosis_id="adhd",
        run_id="orig_run",
        primary_discipline=Discipline.PSYCHIATRY.value,
        bps_bio=0.6,
        bps_psycho=0.3,
        bps_social=0.1,
    )
    orig_an = AnalysisArtifact(
        diagnosis_id="adhd",
        run_id="orig_run",
        citation_matrix=_empty_cm(),
        bps_overall=BPSBreakdown(bio=0.6, psycho=0.3, social=0.1),
        validity_index=85.0,
        controversy_index=45.0,
    )
    orig_hub = CoreHubReport(
        diagnosis_id="adhd",
        run_id="orig_run",
        overview_md=f"Original finished ADHD hub citing [{orig_paper.id}].",
        key_takeaways=[KeyTakeaway(dimension_id="validity_state_of_research", title="Validity", takeaway=f"Text [{orig_paper.id}]", citations=[orig_paper.id])],
        validity_index=85.0,
        controversy_index=45.0,
        bps_overall=BPSBreakdown(bio=0.6, psycho=0.3, social=0.1),
    )
    store.write_bibliography(node=node, run_id="orig_run", papers=[orig_paper], extractions=[orig_ext], preliminary=False)
    store.write_analysis(node=node, analysis=orig_an, edges=[], diag_names={"adhd": node.name}, preliminary=False)
    store.write_core_hub(node=node, hub=orig_hub)

    ddir = store.diag_dir("adhd")
    before_bib = (ddir / "bibliography.json").read_text(encoding="utf-8")
    before_an = (ddir / "analysis.json").read_text(encoding="utf-8")
    before_main = (ddir / "main.md").read_text(encoding="utf-8")

    class FailingSynthesisGateway(StubLLMGateway):
        async def complete_json(self, **kwargs: Any) -> Any:
            if kwargs.get("stage") == "agent4_core_hub":
                raise RuntimeError("Simulated budget cap reached during synthesis")
            return await super().complete_json(**kwargs)

    orch = PipelineOrchestrator(
        db=db,
        llm=FailingSynthesisGateway(inject_bad_citation_once=False),  # type: ignore[arg-type]
        store=store,
    )
    final_run = await orch.execute_sync(
        diagnosis_id="adhd",
        depth=ResearchDepth.STANDARD,
        max_cost_usd=0.50,
        openalex=StubOpenAlex(),  # type: ignore[arg-type]
        epmc=StubEPMC(),  # type: ignore[arg-type]
    )

    assert final_run.status == "failed"
    # Existing finished hub files on disk must be byte-for-byte identical
    assert (ddir / "bibliography.json").read_text(encoding="utf-8") == before_bib
    assert (ddir / "analysis.json").read_text(encoding="utf-8") == before_an
    assert (ddir / "main.md").read_text(encoding="utf-8") == before_main


# ---------------------------------------------------------------------------
# Finding #12: Ingest stages under data/cache/staging/ and leaves data/dossiers unchanged
# ---------------------------------------------------------------------------


@pytest.mark.asyncio
async def test_handoff_ingest_leaves_live_dossiers_unchanged_and_approve_gates_status(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import backend.handoff as handoff_mod

    db = AtlasDB(db_path=tmp_path / "atlas.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)
    live_store = DossierStore(root_dir=tmp_path / "live_dossiers")

    monkeypatch.setattr(settings, "cache_dir", tmp_path / "cache")
    monkeypatch.setattr(handoff_mod, "ROOT_DIR", tmp_path)
    monkeypatch.setattr(handoff_mod, "HANDOFF_DIR", tmp_path / "handoff")
    monkeypatch.setattr(handoff_mod, "OUTBOX_DIR", tmp_path / "handoff" / "outbox")
    monkeypatch.setattr(handoff_mod, "TO_REVIEW_DIR", tmp_path / "handoff" / "to_review")
    monkeypatch.setattr(handoff_mod, "QUEUE_STATE_PATH", tmp_path / "handoff" / "to_review" / "review_state.json")
    monkeypatch.setattr(handoff_mod, "QUEUE_MD_PATH", tmp_path / "handoff" / "to_review" / "REVIEW_QUEUE.md")

    slug = "hoarding_disorder"
    node = db.get_diagnosis(slug)
    assert node is not None
    paper = PaperRecord(
        id="P-HD00000001",
        diagnosis_id=slug,
        run_id="disc_hd",
        title="Cognitive behavioral study of hoarding disorder",
        venue="Clinical Psychology Review",
        primary_discipline=Discipline.CLINICAL_PSYCHOLOGY.value,
        abstract="Hoarding disorder shows substantial comorbidity with major depressive disorder in clinical samples.",
    )
    live_store.write_bibliography(node=node, run_id="disc_hd", papers=[paper], extractions=[], preliminary=True)
    live_bib_before = (live_store.diag_dir(slug) / "bibliography.json").read_text(encoding="utf-8")
    live_mf_before = (live_store.diag_dir(slug) / "manifest.json").read_text(encoding="utf-8")
    lit_edges_before = [e for e in db.list_edges_for_diagnosis(slug) if e.evidence_source == "literature_verified"]

    handoff_mod.TO_REVIEW_DIR.mkdir(parents=True, exist_ok=True)
    (handoff_mod.TO_REVIEW_DIR / f"{slug}.extractions.json").write_text(
        json.dumps(
            [
                {
                    "paper_id": paper.id,
                    "primary_discipline": "clinical_psychology",
                    "secondary_disciplines": [],
                    "epistemic_tier": "mainstream_consensus",
                    "study_design": "systematic_review",
                    "bps_bio": 0.2,
                    "bps_psycho": 0.6,
                    "bps_social": 0.2,
                    "validity_stance": "supportive",
                    "comorbidity_mentions": [
                        {"condition_name": "Major Depressive Disorder", "odds_ratio": 3.5, "note": "Frequent co-occurrence."}
                    ],
                    "verbatim_excerpts": [
                        {
                            "quote": "Hoarding disorder shows substantial comorbidity with major depressive disorder in clinical samples.",
                            "context": "Abstract",
                        }
                    ],
                }
            ]
        ),
        encoding="utf-8",
    )

    res = await ingest_to_review(db, live_store)
    assert not res["errors"]
    assert len(res["processed"]) == 1

    # Live data/dossiers and SQLite edges MUST remain completely untouched after ingest
    assert (live_store.diag_dir(slug) / "bibliography.json").read_text(encoding="utf-8") == live_bib_before
    assert (live_store.diag_dir(slug) / "manifest.json").read_text(encoding="utf-8") == live_mf_before
    lit_edges_after = [e for e in db.list_edges_for_diagnosis(slug) if e.evidence_source == "literature_verified"]
    assert lit_edges_after == lit_edges_before

    # Staged dossier holds the extraction + analysis
    staging_store = DossierStore(root_dir=settings.cache_dir / "staging")
    staged_bib = staging_store.read_bibliography(slug)
    assert staged_bib is not None and len(staged_bib[1]) == 1

    # approve_handoff must refuse unready stage1 status unless force=True
    with pytest.raises(ValueError, match="to_review_ready"):
        approve_handoff(db, live_store, slug, force=False)


# ---------------------------------------------------------------------------
# Finding #13: Bundle source text fallback verifies all hoarding quotes on fresh clone
# ---------------------------------------------------------------------------


def test_bundle_source_texts_verifies_committed_hoarding_quotes() -> None:
    bundle_texts = _bundle_source_texts("hoarding_disorder")
    ext_file = ROOT_DIR / "handoff" / "to_review" / "hoarding_disorder.extractions.json"
    if not bundle_texts or not ext_file.exists():
        pytest.skip("Hoarding handoff pilot bundle not present")
    items = json.loads(ext_file.read_text(encoding="utf-8"))
    total = 0
    verified = 0
    for item in items:
        pid = item.get("paper_id", "")
        src = bundle_texts.get(pid, "")
        for ex in item.get("verbatim_excerpts", [])[:3]:
            q = (ex.get("quote") or "").strip()
            if len(q) < 15:
                continue
            total += 1
            if verify_verbatim_quote(q, src):
                verified += 1
    assert total == 76
    assert verified == 76


# ---------------------------------------------------------------------------
# Finding #14: Interrupted runs marked failed at startup
# ---------------------------------------------------------------------------


def test_mark_interrupted_runs_failed(tmp_path: Path) -> None:
    db = AtlasDB(db_path=tmp_path / "atlas.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)

    db.save_run(ResearchRun(run_id="r_running", diagnosis_id="adhd", status="running"))
    db.save_run(ResearchRun(run_id="r_queued", diagnosis_id="adhd", status="queued"))
    db.save_run(ResearchRun(run_id="r_done", diagnosis_id="adhd", status="completed"))

    changed = db.mark_interrupted_runs_failed("Interrupted by a server restart")
    assert changed == 2
    assert db.get_run("r_running").status == "failed"  # type: ignore[union-attr]
    assert "server restart" in db.get_run("r_running").error_message  # type: ignore[union-attr]
    assert db.get_run("r_queued").status == "failed"  # type: ignore[union-attr]
    assert db.get_run("r_done").status == "completed"  # type: ignore[union-attr]


# ---------------------------------------------------------------------------
# Finding #15: Static export refuses to delete non-export folders
# ---------------------------------------------------------------------------


def test_static_export_refuses_non_empty_non_export_folder(tmp_path: Path) -> None:
    db = AtlasDB(db_path=tmp_path / "atlas.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)
    store = DossierStore(root_dir=tmp_path / "dossiers")

    user_dir = tmp_path / "important_folder"
    user_dir.mkdir()
    precious = user_dir / "notes.txt"
    precious.write_text("do not delete", encoding="utf-8")

    with pytest.raises(ValueError, match="not a previous export"):
        export_static_site(db=db, store=store, out_dir=user_dir, build_frontend=False)

    assert precious.exists() and precious.read_text(encoding="utf-8") == "do not delete"


# ---------------------------------------------------------------------------
# Smaller Findings: Longest-prefix model pricing, CostTracker reservation,
# custom condition node.json recovery, and source_analysis_sha256 staleness
# ---------------------------------------------------------------------------


def test_pricing_longest_prefix_and_budget_reservation_and_custom_node_sync(tmp_path: Path) -> None:
    # gpt-4.1-mini must use mini rates ($0.40/M in, $1.60/M out), not gpt-4.1 ($2/$8)
    mini_cost = estimate_cost_usd("gpt-4.1-mini", 1_000_000, 1_000_000)
    full_cost = estimate_cost_usd("gpt-4.1", 1_000_000, 1_000_000)
    assert round(mini_cost, 2) == 2.00
    assert round(full_cost, 2) == 10.00

    # Concurrent budget reservation blocks overspend before responses return
    tracker = CostTracker(max_cost_usd=0.10)
    tracker.reserve(0.06)
    with pytest.raises(BudgetExceededError):
        tracker.reserve(0.06)
    tracker.release(0.06)
    tracker.reserve(0.06)
    tracker.release(0.06)

    # Custom condition metadata survives fresh DB rebuild via node.json
    store = DossierStore(root_dir=tmp_path / "dossiers")
    custom = DiagnosisNode(
        id="custom_syndrome",
        name="Custom Syndrome",
        short_name="Custom",
        cluster=DiagnosticCluster.CONTESTED_EMERGING,
        status=DiagnosisStatus.CONTESTED_EMERGING,
        prevalence_rank=101,
    )
    store.write_node_metadata(custom)
    store.write_bibliography(node=custom, run_id="r_c", papers=[], extractions=[], preliminary=True)

    fresh_db = AtlasDB(db_path=tmp_path / "fresh.db")
    seed_atlas_if_empty(fresh_db, include_bundled=False, sync_disk=False)
    assert fresh_db.get_diagnosis("custom_syndrome") is None
    fresh_db.sync_dossiers_from_disk(store)
    assert fresh_db.get_diagnosis("custom_syndrome") is not None

    # Finding #6 hash tracking: updating analysis.json marks main stale
    an1 = AnalysisArtifact(
        diagnosis_id="custom_syndrome",
        run_id="r_c",
        citation_matrix=_empty_cm(40.0),
    )
    store.write_analysis(node=custom, analysis=an1, edges=[], diag_names={"custom_syndrome": custom.name}, preliminary=False)
    hub = CoreHubReport(
        diagnosis_id="custom_syndrome",
        run_id="r_c",
        overview_md="Overview",
        interdisciplinary_cohesion=40.0,
    )
    mf_after_hub, _ = store.write_core_hub(node=custom, hub=hub)
    assert mf_after_hub.documents["main"].source_analysis_sha256 == mf_after_hub.documents["analysis"].sha256

    an2 = an1.model_copy(update={"citation_matrix": _empty_cm(78.5)})
    mf_after_an2 = store.write_analysis(
        node=custom, analysis=an2, edges=[], diag_names={"custom_syndrome": custom.name}, preliminary=False
    )
    assert mf_after_an2.documents["main"].status == "stale"
