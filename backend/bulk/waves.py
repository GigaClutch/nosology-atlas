"""Wave definitions and checkpoint/workspace helpers for Nosology Atlas bulk pipelines."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from backend.config import settings
from backend.storage.dossier_store import atomic_write_json

WAVE1_FLAGSHIP_SLUGS: list[str] = [
    # 20 high-prevalence / flagship core DSM-5-TR / ICD-11 conditions
    "insomnia_disorder",
    "specific_phobia",
    "alcohol_use_disorder",
    "tobacco_nicotine_use_disorder",
    "social_anxiety_disorder",
    "post_traumatic_stress_disorder",
    "generalized_anxiety_disorder",
    "obsessive_compulsive_disorder",
    "bipolar_i_disorder",
    "bipolar_ii_disorder",
    "schizophrenia",
    "autism_spectrum_disorder",
    "borderline_personality_disorder",
    "panic_disorder",
    "anorexia_nervosa",
    "bulimia_nervosa",
    "binge_eating_disorder",
    "somatic_symptom_disorder",
    "alzheimers_neurocognitive_disorder",
    "persistent_depressive_disorder",
    # 3 flagship contested / emerging constructs
    "occupational_burnout",
    "gaming_disorder",
    "pathological_demand_avoidance",
    # 2 flagship historical constructs
    "hysteria_historical",
    "homosexuality_dsm_historical",
]

WAVE2_SLUGS: list[str] = [
    "specific_learning_disorder",
    "developmental_coordination_disorder",
    "oppositional_defiant_disorder",
    "adjustment_disorder",
    "circadian_rhythm_sleep_wake",
    "cannabis_use_disorder",
    "conduct_disorder",
    "obsessive_compulsive_personality_disorder",
    "nightmare_disorder",
    "hoarding_disorder",
    "avoidant_personality_disorder",
    "premenstrual_dysphoric_disorder",
    "paranoid_personality_disorder",
    "body_dysmorphic_disorder",
    "intermittent_explosive_disorder",
    "antisocial_personality_disorder",
    "seasonal_affective_disorder",
    "agoraphobia",
    "separation_anxiety_disorder",
    "excoriation_disorder",
    "illness_anxiety_disorder",
    "peripartum_postpartum_depression",
    "narcissistic_personality_disorder",
    "acute_stress_disorder",
]

WAVE3_SLUGS: list[str] = [
    "trichotillomania",
    "depersonalization_derealization_disorder",
    "disruptive_mood_dysregulation_disorder",
    "schizotypal_personality_disorder",
    "dissociative_identity_disorder",
    "intellectual_developmental_disorder",
    "prolonged_grief_disorder",
    "opioid_use_disorder",
    "schizoid_personality_disorder",
    "dissociative_amnesia",
    "gambling_disorder",
    "arfid",
    "histrionic_personality_disorder",
    "stimulant_use_disorder",
    "cyclothymic_disorder",
    "dependent_personality_disorder",
    "delirium",
    "tourette_disorder",
    "sedative_hypnotic_use_disorder",
    "kleptomania",
    "gender_dysphoria",
    "vascular_neurocognitive_disorder",
    "selective_mutism",
    "schizoaffective_disorder",
]

WAVE4_SLUGS: list[str] = [
    "functional_neurological_disorder",
    "delusional_disorder",
    "reactive_attachment_disorder",
    "schizophreniform_disorder",
    "brief_psychotic_disorder",
    "catatonia",
    "pyromania",
    "hallucinogen_persisting_perception_disorder",
    "narcolepsy",
    "frontotemporal_neurocognitive_disorder",
    "misophonia",
    "internet_addiction_problematic_use",
    "cognitive_disengagement_syndrome",
    "maladaptive_daydreaming",
    "nonsuicidal_self_injury_disorder",
    "orthorexia_nervosa",
    "attenuated_psychosis_syndrome",
    "moral_injury",
    "sensory_processing_disorder",
    "dementia_praecox_historical",
    "melancholia_historical",
    "monomania_historical",
    "neurasthenia_historical",
    "shell_shock_historical",
]


def bulk_root() -> Path:
    root = settings.cache_dir / "bulk"
    root.mkdir(parents=True, exist_ok=True)
    return root


def slug_work_dir(slug: str) -> Path:
    d = bulk_root() / slug
    d.mkdir(parents=True, exist_ok=True)
    return d


def _load_checkpoint() -> dict[str, Any]:
    cp = bulk_root() / "checkpoint.json"
    if not cp.exists():
        return {"discovered": {}, "analyzed": {}, "committed": {}}
    return json.loads(cp.read_text(encoding="utf-8"))


def _save_checkpoint(data: dict[str, Any]) -> None:
    atomic_write_json(bulk_root() / "checkpoint.json", data)
