"""Tests for scholarly text parsing, verbatim quote verification, and Agent 5 bibliometrics."""

from __future__ import annotations

from pathlib import Path

import pytest

from backend.agents.analysis import compute_bibliometric_analysis
from backend.agents.extraction import verify_verbatim_quote
from backend.agents.nosology import seed_atlas_if_empty
from backend.db import AtlasDB
from backend.models import (
    Discipline,
    EpistemicTier,
    ExtractedComorbidity,
    ExtractedFinding,
    PaperExtraction,
    PaperRecord,
)
from backend.sources.openalex import reconstruct_abstract
from backend.sources.pubmed import parse_pmc_fulltext_xml


def test_verbatim_quote_verification() -> None:
    source = (
        "Diagnostic heterogeneity in Major Depressive Disorder means over 200 distinct "
        "symptom combinations satisfy DSM-5 criteria, complicating biomarker discovery."
    )
    assert verify_verbatim_quote(
        "over 200 distinct symptom combinations satisfy DSM-5 criteria", source
    )
    # Smart-quote and whitespace tolerance
    assert verify_verbatim_quote(
        "  over 200   distinct symptom combinations satisfy DSM-5 criteria ", source
    )
    # Paraphrased / fabricated quote must fail
    assert not verify_verbatim_quote(
        "more than two hundred different symptoms meet DSM-5 thresholds", source
    )
    # Too short fragment must fail
    assert not verify_verbatim_quote("Major Depressive", source)


def test_openalex_abstract_and_pmc_xml_parsing() -> None:
    inv = {"Psychiatric": [0], "nosology": [1], "debates": [2], "validity.": [3]}
    assert reconstruct_abstract(inv) == "Psychiatric nosology debates validity."

    sample_xml = """
    <article>
      <front><article-meta><abstract><p>Short abstract summary here.</p></abstract></article-meta></front>
      <body>
        <sec><title>Methods</title><p>We analyzed 12,400 cohort participants across six countries over ten years with standardized diagnostic interviews.</p></sec>
        <sec><title>Discussion</title><p>Findings show high cross-cultural variance and limited biological specificity across categorical boundaries.</p></sec>
      </body>
    </article>
    """
    parsed = parse_pmc_fulltext_xml(sample_xml)
    assert "ABSTRACT:" in parsed
    assert "METHODS:" in parsed
    assert "12,400 cohort participants" in parsed
    assert "DISCUSSION:" in parsed


@pytest.mark.asyncio
async def test_agent5_bibliometrics_citation_matrix_and_comorbidity_upgrade(tmp_path: Path) -> None:
    db = AtlasDB(tmp_path / "analysis.db")
    seed_atlas_if_empty(db)
    node = db.get_diagnosis("major_depressive_disorder")
    assert node is not None

    papers = [
        PaperRecord(
            id="P-AAA1111111",
            diagnosis_id=node.id,
            run_id="run_1",
            title="GWAS of Major Depression",
            year=2023,
            openalex_id="W1",
            citation_count=240,
            primary_discipline=Discipline.GENETICS.value,
            author_countries=["US", "GB"],
            referenced_work_ids=["W1", "W2"],
            text_depth="full_text",
        ),
        PaperRecord(
            id="P-BBB2222222",
            diagnosis_id=node.id,
            run_id="run_1",
            title="DSM-5 Reliability and Comorbidity",
            year=2018,
            openalex_id="W2",
            citation_count=180,
            primary_discipline=Discipline.PSYCHIATRY.value,
            author_countries=["DE"],
            referenced_work_ids=["W1", "W3"],
            text_depth="abstract_only",
        ),
        PaperRecord(
            id="P-CCC3333333",
            diagnosis_id=node.id,
            run_id="run_1",
            title="Cross-Cultural Ethnography of Depressive Idioms of Distress",
            year=2012,
            openalex_id="W3",
            citation_count=95,
            primary_discipline=Discipline.ANTHROPOLOGY.value,
            author_countries=["CN", "IN"],
            referenced_work_ids=["W2"],
            text_depth="full_text",
        ),
    ]

    extractions = [
        PaperExtraction(
            paper_id="P-AAA1111111",
            diagnosis_id=node.id,
            run_id="run_1",
            primary_discipline=Discipline.GENETICS.value,
            epistemic_tier=EpistemicTier.MAINSTREAM_CONSENSUS,
            study_design="genetics_gwas",
            sample_size=120000,
            population_region="North America",
            bps_bio=0.8,
            bps_psycho=0.1,
            bps_social=0.1,
            validity_stance="supportive",
            comorbidity_mentions=[
                ExtractedComorbidity(
                    condition_name="Generalized Anxiety Disorder",
                    odds_ratio=7.8,
                    co_occurrence_pct=56.0,
                    note="Strong shared polygenic risk across cohorts.",
                )
            ],
        ),
        PaperExtraction(
            paper_id="P-BBB2222222",
            diagnosis_id=node.id,
            run_id="run_1",
            primary_discipline=Discipline.PSYCHIATRY.value,
            epistemic_tier=EpistemicTier.ACTIVE_DEBATE,
            study_design="meta_analysis",
            sample_size=18500,
            population_region="Europe",
            bps_bio=0.4,
            bps_psycho=0.4,
            bps_social=0.2,
            validity_stance="mixed_critical",
            controversy_themes=["heterogeneity", "threshold_inflation"],
        ),
        PaperExtraction(
            paper_id="P-CCC3333333",
            diagnosis_id=node.id,
            run_id="run_1",
            primary_discipline=Discipline.ANTHROPOLOGY.value,
            epistemic_tier=EpistemicTier.HETERODOX_MINORITY,
            study_design="qualitative",
            sample_size=240,
            population_region="East Asia",
            bps_bio=0.1,
            bps_psycho=0.2,
            bps_social=0.7,
            validity_stance="skeptical",
            controversy_themes=["weird_bias", "somatization"],
            key_findings=[
                ExtractedFinding(
                    dimension="cross_cultural_demographic",
                    claim="Somatic framing predominates outside Western samples.",
                    strength="moderate",
                )
            ],
        ),
    ]

    artifact = await compute_bibliometric_analysis(
        node=node,
        run_id="run_1",
        papers=papers,
        extractions=extractions,
        global_year_histogram={1995: 400, 2005: 1200, 2022: 5000},
        db=db,
        openalex=None,
    )

    assert artifact.corpus_stats["total_papers"] == 3
    assert artifact.corpus_stats["full_text_count"] == 2
    assert artifact.corpus_stats["median_sample_size"] == 18500
    assert artifact.weird_analysis["weird_pct"] == 66.7
    assert artifact.citation_matrix.resolved_reference_edges == 4
    assert artifact.citation_matrix.cross_discipline_index > 0.0
    assert artifact.approach_matrix is not None
    assert artifact.approach_matrix.resolved_reference_edges == 4
    assert artifact.approach_counts["biological"] == 2
    assert artifact.approach_counts["social"] == 1
    assert "biological" in artifact.bps_by_approach and "social" in artifact.bps_by_approach
    assert papers[0].canonical_design == "genetics_gwas"
    assert len(artifact.comorbidity_updates) == 1

    # Verify the GAD edge in SQLite was upgraded to literature_verified
    gad_edge = next(
        e for e in db.list_edges_for_diagnosis(node.id)
        if {e.source_id, e.target_id} == {"major_depressive_disorder", "generalized_anxiety_disorder"}
    )
    assert gad_edge.evidence_source == "literature_verified"
    assert "P-AAA1111111" in gad_edge.supporting_paper_ids
