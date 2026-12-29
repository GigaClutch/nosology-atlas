"""Unit tests for Agent 2.5 Primary Relevance Triage and Bibliography Freshness Cascading."""

from __future__ import annotations

from pathlib import Path

from backend.agents.discovery import select_stratified_core_papers
from backend.agents.relevance import score_corpus_relevance, score_paper_relevance
from backend.models import (
    AnalysisArtifact,
    BPSBreakdown,
    CitationMatrixData,
    CoreHubReport,
    DiagnosisNode,
    DiagnosticCluster,
    DiagnosisStatus,
    PaperRecord,
)
from backend.storage.dossier_store import DossierStore


def _make_node(did: str, name: str, short_name: str, aliases: list[str] | None = None) -> DiagnosisNode:
    return DiagnosisNode(
        id=did,
        name=name,
        short_name=short_name,
        aliases=aliases or [],
        cluster=DiagnosticCluster.OBSESSIVE_COMPULSIVE,
        status=DiagnosisStatus.CORE_DSM_ICD,
    )


def _make_paper(pid: str, did: str, title: str, *, abstract: str = "", url: str = "", disc: str = "psychiatry", cites: int = 10) -> PaperRecord:
    return PaperRecord(
        id=pid,
        diagnosis_id=did,
        run_id="test_run",
        title=title,
        abstract=abstract,
        url=url,
        primary_discipline=disc,
        citation_count=cites,
    )


def test_relevance_triage_separates_primary_comorbidity_and_offtopic() -> None:
    hd = _make_node("hoarding_disorder", "Hoarding Disorder", "Hoarding Disorder", ["Compulsive Hoarding"])

    p_primary = _make_paper(
        "P-00000001",
        "hoarding_disorder",
        "Prevalence of Hoarding Disorder: A Systematic Review and Meta-Analysis",
        abstract="Hoarding disorder is a distinct DSM-5 diagnosis affecting 2.5% of adults.",
        cites=180,
    )
    p_vet = _make_paper(
        "P-00000002",
        "hoarding_disorder",
        "Serological survey of anti-Leptospira spp. antibodies in individuals with animal hoarding disorder",
        abstract="Dog seropositivity in Curitiba households with animal hoarding.",
        disc="epidemiology_public_health",
    )
    p_sep_unrelated = _make_paper(
        "P-00000003",
        "hoarding_disorder",
        "Desire (Stanford Encyclopedia of Philosophy)",
        abstract="Action-based theories of desire treat desires as dispositions to act.",
        url="https://plato.stanford.edu/entries/desire/",
        disc="philosophy_of_psychiatry",
    )
    p_sep_nosology = _make_paper(
        "P-00000004",
        "hoarding_disorder",
        "Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)",
        abstract="Debates over whether psychiatric categories represent natural kinds.",
        url="https://plato.stanford.edu/entries/mental-disorder/",
        disc="philosophy_of_psychiatry",
    )
    p_comorb = _make_paper(
        "P-00000005",
        "hoarding_disorder",
        "The Hoarding Phenomenon in Schizophrenia Spectrum Disorders",
        abstract="Qualitative study of hoarding in 13 schizophrenia spectrum patients.",
    )
    p_methods = _make_paper(
        "P-00000006",
        "hoarding_disorder",
        "RoB 2: a revised tool for assessing risk of bias in randomised trials",
        abstract="Methodological framework for assessing bias in randomized trials.",
        cites=40000,
    )

    s1, t1, _ = score_paper_relevance(p_primary, hd)
    s2, t2, _ = score_paper_relevance(p_vet, hd)
    s3, t3, _ = score_paper_relevance(p_sep_unrelated, hd)
    s4, t4, _ = score_paper_relevance(p_sep_nosology, hd)
    s5, t5, _ = score_paper_relevance(p_comorb, hd)
    s6, t6, _ = score_paper_relevance(p_methods, hd)

    assert t1 == "core_primary" and s1 >= 85.0
    assert t2 == "peripheral_off_topic" and s2 < 35.0
    assert t3 == "peripheral_off_topic" and s3 < 35.0
    assert t4 == "background_conceptual"
    assert t5 == "comorbidity_interface"
    assert t6 == "peripheral_off_topic"

    corpus = [p_primary, p_vet, p_sep_unrelated, p_sep_nosology, p_comorb, p_methods]
    score_corpus_relevance(corpus, hd)
    core = select_stratified_core_papers(corpus, target=4, node=hd)
    core_ids = {p.id for p in core}
    assert "P-00000001" in core_ids
    assert "P-00000002" not in core_ids
    assert "P-00000003" not in core_ids
    assert "P-00000006" not in core_ids


def test_bibliography_update_cascades_stale_and_refresh_clears_it(tmp_path: Path) -> None:
    store = DossierStore(root_dir=tmp_path / "dossiers")
    node = _make_node("hoarding_disorder", "Hoarding Disorder", "Hoarding Disorder")
    p1 = _make_paper("P-11111111", "hoarding_disorder", "Hoarding Disorder: Construct Validity")

    store.write_bibliography(node=node, run_id="r1", papers=[p1], extractions=[], preliminary=False)
    analysis = AnalysisArtifact(
        diagnosis_id=node.id,
        run_id="r1",
        corpus_stats={"total_papers": 1},
        citation_matrix=CitationMatrixData(disciplines=["psychiatry"], matrix=[[1.0]], raw_counts=[[1]]),
        bps_overall=BPSBreakdown(bio=0.3, psycho=0.5, social=0.2),
    )
    store.write_analysis(node=node, analysis=analysis, edges=[], diag_names={node.id: node.name})
    hub = CoreHubReport(
        diagnosis_id=node.id,
        run_id="r1",
        overview_md="Hoarding disorder overview [P-11111111].",
    )
    store.write_core_hub(node=node, hub=hub)

    m1 = store.read_manifest(node.id)
    assert m1 is not None
    assert m1.documents["main"].status == "ready"
    assert m1.documents["analysis"].status == "ready"
    assert m1.documents["main"].source_bib_paper_count == 1

    # Add a second verified paper to the bibliography -> downstream pages MUST turn stale!
    p2 = _make_paper("P-22222222", "hoarding_disorder", "Cognitive Behavioral Therapy for Hoarding Disorder")
    m2 = store.write_bibliography(node=node, run_id="r2", papers=[p1, p2], extractions=[], preliminary=False)
    assert m2.research_level == "core_hub"  # Still browsable!
    assert m2.documents["main"].status == "stale"
    assert m2.documents["analysis"].status == "stale"
    assert "1 → 2" in m2.documents["main"].stale_reason

    # Refreshing analysis clears analysis staleness while keeping main stale until main refreshes
    m3 = store.write_analysis(node=node, analysis=analysis, edges=[], diag_names={node.id: node.name})
    assert m3.documents["analysis"].status == "ready"
    assert m3.documents["analysis"].stale_reason == ""
    assert m3.documents["main"].status == "stale"
