"""Tests for the 2-Tier 4-Approach x 17-Discipline Epistemic Taxonomy & Codebase Streamlining."""

from __future__ import annotations

from pathlib import Path

import pytest

from backend.agents.analysis import canonical_study_design, compute_bibliometric_analysis
from backend.agents.interdisciplinary import compute_interdisciplinary_atlas
from backend.agents.nosology import seed_atlas_if_empty
from backend.db import AtlasDB
from backend.models import (
    APPROACH_DISCIPLINES,
    APPROACH_LABELS,
    DISCIPLINE_LABELS,
    DISCIPLINE_TO_APPROACH,
    Discipline,
    EpistemicApproach,
    LEGACY_DISCIPLINE_MAP,
    PaperExtraction,
    PaperRecord,
    get_discipline_approach,
)
from backend.sources.openalex import classify_openalex_discipline, reclassify_paper_record
from backend.storage.dossier_store import DossierStore


def test_four_approach_seventeen_discipline_bijection() -> None:
    assert len(EpistemicApproach) == 4
    assert len(Discipline) == 17
    assert set(APPROACH_LABELS.keys()) == {a.value for a in EpistemicApproach}
    assert set(DISCIPLINE_LABELS.keys()) == {d.value for d in Discipline}
    assert set(DISCIPLINE_TO_APPROACH.keys()) == {d.value for d in Discipline}

    # Every granular discipline belongs to exactly one broad approach
    union_from_approaches = [d for ds in APPROACH_DISCIPLINES.values() for d in ds]
    assert len(union_from_approaches) == 17
    assert set(union_from_approaches) == {d.value for d in Discipline}
    for app, discs in APPROACH_DISCIPLINES.items():
        for d in discs:
            assert DISCIPLINE_TO_APPROACH[d] == app
            assert get_discipline_approach(d) == app

    # Legacy lumped slugs resolve gracefully to valid broad approaches
    for legacy_slug, target_disc in LEGACY_DISCIPLINE_MAP.items():
        assert target_disc in DISCIPLINE_TO_APPROACH
        assert get_discipline_approach(legacy_slug) == DISCIPLINE_TO_APPROACH[target_disc]


def test_unlumped_seventeen_discipline_classification_precision() -> None:
    cases: list[tuple[dict, str]] = [
        # Biological & Biomedical (4 distinct disciplines)
        (
            {
                "title": "Genome-wide association study and polygenic risk scores for bipolar disorder",
                "primary_location": {"source": {"display_name": "Nature Genetics"}},
            },
            Discipline.GENETICS.value,
        ),
        (
            {
                "title": "Functional MRI frontostriatal connectivity and white matter tracts in ADHD",
                "primary_location": {"source": {"display_name": "NeuroImage"}},
            },
            Discipline.NEUROSCIENCE.value,
        ),
        (
            {
                "title": "Comparative efficacy of selective serotonin reuptake inhibitors and dopamine antagonists",
                "primary_location": {"source": {"display_name": "Journal of Psychopharmacology"}},
            },
            Discipline.PSYCHOPHARMACOLOGY.value,
        ),
        (
            {
                "title": "DSM-5 diagnostic reliability and clinical nosology of psychotic disorders",
                "primary_location": {"source": {"display_name": "World Psychiatry"}},
            },
            Discipline.PSYCHIATRY.value,
        ),
        # Psychological (3 distinct disciplines)
        (
            {
                "title": "Cognitive behavioral therapy and exposure response prevention for obsessive-compulsive disorder",
                "primary_location": {"source": {"display_name": "Journal of Consulting and Clinical Psychology"}},
            },
            Discipline.CLINICAL_PSYCHOLOGY.value,
        ),
        (
            {
                "title": "Working memory updating, inhibitory control, and predictive processing in schizophrenia",
                "primary_location": {"source": {"display_name": "Cognitive Psychology"}},
            },
            Discipline.COGNITIVE_PSYCHOLOGY.value,
        ),
        (
            {
                "title": "Longitudinal attachment trajectories from early childhood to adolescence in anxiety",
                "primary_location": {"source": {"display_name": "Development and Psychopathology"}},
            },
            Discipline.DEVELOPMENTAL_PSYCHOLOGY.value,
        ),
        # Social & Population (5 distinct disciplines)
        (
            {
                "title": "Global burden of disease, prevalence, and disability-adjusted life years for depressive disorders",
                "primary_location": {"source": {"display_name": "International Journal of Epidemiology"}},
            },
            Discipline.EPIDEMIOLOGY.value,
        ),
        (
            {
                "title": "Mental health policy, health services implementation, and community prevention programs",
                "primary_location": {"source": {"display_name": "The Lancet Public Health"}},
            },
            Discipline.PUBLIC_HEALTH.value,
        ),
        (
            {
                "title": "Medicalization, social stratification, and psychiatric stigma in modern institutions",
                "primary_location": {"source": {"display_name": "Sociology of Health & Illness"}},
            },
            Discipline.SOCIOLOGY.value,
        ),
        (
            {
                "title": "Ethnography of cultural idioms of distress and local healing practices in rural Nepal",
                "primary_location": {"source": {"display_name": "Culture, Medicine, and Psychiatry"}},
            },
            Discipline.ANTHROPOLOGY.value,
        ),
        (
            {
                "title": "Kraepelin, nineteenth-century asylum archives, and the historiography of dementia praecox",
                "primary_location": {"source": {"display_name": "History of Psychiatry"}},
            },
            Discipline.HISTORY_OF_PSYCHIATRY.value,
        ),
        # Philosophical & Critical (5 distinct disciplines)
        (
            {
                "title": "Are psychiatric diagnoses natural kinds? Epistemology and looping effects in nosology",
                "primary_location": {"source": {"display_name": "Philosophy, Psychiatry, & Psychology"}},
            },
            Discipline.PHILOSOPHY_OF_PSYCHIATRY.value,
        ),
        (
            {
                "title": "Ipseity disturbance, minimal self, and lifeworld temporality in schizophrenia",
                "primary_location": {"source": {"display_name": "Phenomenology and the Cognitive Sciences"}},
            },
            Discipline.PHENOMENOLOGY.value,
        ),
        (
            {
                "title": "Involuntary commitment, decisional capacity, and forensic neuroethics in mental health law",
                "primary_location": {"source": {"display_name": "International Journal of Law and Psychiatry"}},
            },
            Discipline.BIOETHICS_LAW.value,
        ),
        (
            {
                "title": "Critical psychiatry, Mad Studies, and the Power Threat Meaning Framework",
                "primary_location": {"source": {"display_name": "Critical Public Health"}},
            },
            Discipline.CRITICAL_PSYCHIATRY.value,
        ),
        (
            {
                "title": "First-person lived experience and co-produced user-led narratives of hearing voices",
                "primary_location": {"source": {"display_name": "Psychosis: Psychological, Social and Integrative Approaches"}},
            },
            Discipline.LIVED_EXPERIENCE.value,
        ),
    ]

    for work, expected in cases:
        disc, _ = classify_openalex_discipline(work, allow_unclassified=True, use_track_hint=False)
        assert disc == expected, f"Expected {expected} for {work['title']!r}, got {disc!r}"


def test_classifier_hardening_avoids_five_false_positive_traps() -> None:
    """Regression suite for the 5 false-positive substring traps caught during full-corpus spot-checks."""
    # 1. 'DSM-IV' must NOT substring-match 'dsm-i' into history_of_psychiatry
    d1, _ = classify_openalex_discipline(
        {
            "title": "DSM-IV diagnostic criteria and clinical course of obsessive-compulsive disorder",
            "primary_location": {"source": {"display_name": "American Journal of Psychiatry"}},
        },
        allow_unclassified=True,
        use_track_hint=False,
    )
    assert d1 == Discipline.PSYCHIATRY.value

    # 2. 'medical history' in clinical abstract must NOT substring-match 'med hist' into history_of_psychiatry
    d2, _ = classify_openalex_discipline(
        {
            "title": "Clinical predictors of relapse in bipolar disorder",
            "primary_location": {"source": {"display_name": "Journal of Affective Disorders"}},
            "abstract_text": "Patients provided a detailed medical history during psychiatric intake.",
        },
        allow_unclassified=True,
        use_track_hint=False,
    )
    assert d2 != Discipline.HISTORY_OF_PSYCHIATRY.value

    # 3. Generic 'psychopathology' must NOT route empirical studies into phenomenology
    d3, _ = classify_openalex_discipline(
        {
            "title": "Comorbid psychopathology and symptom severity in generalized anxiety disorder",
            "primary_location": {"source": {"display_name": "Journal of Clinical Psychiatry"}},
        },
        allow_unclassified=True,
        use_track_hint=False,
    )
    assert d3 != Discipline.PHENOMENOLOGY.value

    # 4. Boilerplate 'informed consent' in a clinical trial abstract must NOT route into bioethics_law
    d4, _ = classify_openalex_discipline(
        {
            "title": "Randomized controlled trial of CBT for insomnia disorder",
            "primary_location": {"source": {"display_name": "Behaviour Research and Therapy"}},
            "abstract_text": "All participants provided written informed consent prior to randomization.",
        },
        allow_unclassified=True,
        use_track_hint=False,
    )
    assert d4 == Discipline.CLINICAL_PSYCHOLOGY.value

    # 5. Generic clinical 'peer support' trial must NOT falsely route into lived_experience without first-person/co-production signal
    d5, _ = classify_openalex_discipline(
        {
            "title": "Randomized trial of peer support vs cognitive behavioral therapy in depression",
            "primary_location": {"source": {"display_name": "Journal of Consulting and Clinical Psychology"}},
        },
        allow_unclassified=True,
        use_track_hint=False,
    )
    assert d5 == Discipline.CLINICAL_PSYCHOLOGY.value

    # 6. OpenAlex top-level domain 'Social Sciences' must NOT route clinical psychology journals into sociology
    d6, _ = classify_openalex_discipline(
        {
            "title": "The hoarding of possessions",
            "primary_location": {"source": {"display_name": "Behaviour Research and Therapy"}},
            "primary_topic": {
                "display_name": "Obsessive-Compulsive Spectrum Disorders",
                "subfield": {"display_name": "Clinical Psychology"},
                "field": {"display_name": "Psychology"},
                "domain": {"display_name": "Social Sciences"},
            },
        },
        allow_unclassified=True,
        use_track_hint=False,
    )
    assert d6 == Discipline.CLINICAL_PSYCHOLOGY.value


@pytest.mark.asyncio
async def test_two_tier_approach_matrix_and_canonical_design_rollup(tmp_path: Path) -> None:
    db = AtlasDB(tmp_path / "two_tier.db")
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=False)
    store = DossierStore(root_dir=tmp_path / "dossiers")
    node = db.get_diagnosis("schizophrenia")
    assert node is not None

    papers = [
        PaperRecord(
            id="P-BIO0000001",
            diagnosis_id=node.id,
            run_id="r1",
            openalex_id="W10",
            title="Genome-wide association study of schizophrenia",
            venue="Nature Genetics",
            primary_discipline=Discipline.GENETICS.value,
            study_type_hint="genetics_gwas",
            referenced_work_ids=["W11"],
        ),
        PaperRecord(
            id="P-BIO0000002",
            diagnosis_id=node.id,
            run_id="r1",
            openalex_id="W11",
            title="Functional MRI connectivity in schizophrenia",
            venue="NeuroImage",
            primary_discipline=Discipline.NEUROSCIENCE.value,
            study_type_hint="neuroimaging",
            referenced_work_ids=["W10"],
        ),
        PaperRecord(
            id="P-PHI0000003",
            diagnosis_id=node.id,
            run_id="r1",
            openalex_id="W12",
            title="Ipseity disturbance and minimal self in schizophrenia",
            venue="Phenomenology and the Cognitive Sciences",
            primary_discipline=Discipline.PHENOMENOLOGY.value,
            study_type_hint="philosophical_conceptual",
            referenced_work_ids=["W10", "W11"],
        ),
    ]
    extractions = [
        PaperExtraction(
            paper_id="P-BIO0000001",
            diagnosis_id=node.id,
            run_id="r1",
            primary_discipline=Discipline.GENETICS.value,
            study_design="GWAS meta-analysis",
            bps_bio=0.90,
            bps_psycho=0.05,
            bps_social=0.05,
        ),
        PaperExtraction(
            paper_id="P-PHI0000003",
            diagnosis_id=node.id,
            run_id="r1",
            primary_discipline=Discipline.PHENOMENOLOGY.value,
            study_design="Philosophical phenomenology",
            bps_bio=0.10,
            bps_psycho=0.50,
            bps_social=0.40,
        ),
    ]

    # Verify reclassify_paper_record preserves clean un-lumped mapping
    assert reclassify_paper_record(papers[0])[0] == Discipline.GENETICS.value
    assert reclassify_paper_record(papers[1])[0] == Discipline.NEUROSCIENCE.value
    assert reclassify_paper_record(papers[2])[0] == Discipline.PHENOMENOLOGY.value
    assert canonical_study_design("GWAS meta-analysis") == "meta_analysis"
    assert canonical_study_design("genome-wide association") == "genetics_gwas"

    artifact = await compute_bibliometric_analysis(
        node=node,
        run_id="r1",
        papers=papers,
        extractions=extractions,
        db=db,
        persist_edges=False,
    )

    # Granular 17x17 sees genetics <-> neuroscience as cross-discipline,
    # while 4x4 broad approach sees them as biological self-citation!
    assert artifact.citation_matrix.resolved_reference_edges == 4
    assert artifact.citation_matrix.cross_discipline_index == 100.0
    assert artifact.approach_matrix is not None
    assert artifact.approach_matrix.resolved_reference_edges == 4
    assert artifact.approach_matrix.cross_discipline_index == 50.0  # 2 bio->bio, 2 phil->bio
    assert artifact.approach_counts == {"biological": 2, "psychological": 0, "social": 0, "philosophical": 1}
    assert artifact.bps_by_approach["biological"].bio == 0.9
    assert artifact.bps_by_approach["philosophical"].social == 0.4
    assert papers[0].canonical_design == "meta_analysis"
    assert papers[1].canonical_design == "neuroimaging"

    store.write_analysis(node=node, analysis=artifact, edges=[], diag_names={node.id: node.name}, preliminary=False)
    obs = compute_interdisciplinary_atlas(db, store)
    assert obs["summary"]["citation_matrix_recalibration"] is False
    assert obs["summary"]["approach_cohesion"] == 50.0
    assert len(obs["approaches"]) == 4
    assert len(obs["disciplines"]) == 17


def test_backend_bulk_package_reexports() -> None:
    import backend.bulk as bulk_pkg

    for symbol in (
        "WAVE1_FLAGSHIP_SLUGS",
        "WAVE2_SLUGS",
        "WAVE3_SLUGS",
        "WAVE4_SLUGS",
        "cmd_discover",
        "cmd_analyze",
        "cmd_commit",
        "cmd_mech_audit",
        "cmd_repair_citations",
        "cmd_rebuild_taxonomy_and_matrices",
        "_merge_papers_preserving_existing",
        "_bundle_source_texts",
        "slug_work_dir",
    ):
        assert hasattr(bulk_pkg, symbol), f"Missing re-export backend.bulk.{symbol}"
