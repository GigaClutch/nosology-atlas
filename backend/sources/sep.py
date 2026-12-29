"""Polite, disk-cached Stanford Encyclopedia of Philosophy (SEP) enrichment for philosophy of psychiatry.

All entry slugs below are live-verified against https://plato.stanford.edu/entries/<slug>/.
"""

from __future__ import annotations

import hashlib
import html
import re
from pathlib import Path

import httpx

from backend.config import settings
from backend.models import DiagnosisNode, Discipline, PaperRecord

SEP_BASE = "https://plato.stanford.edu/entries"

# Verified live SEP entries mapped to specific psychiatric diagnoses & constructs
SEP_ENTRIES_BY_DIAGNOSIS: dict[str, list[tuple[str, str]]] = {
    # Mood & Affective
    "major_depressive_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("emotion", "Emotion"),
    ],
    "persistent_depressive_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("emotion", "Emotion"),
    ],
    "bipolar_i_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("emotion", "Emotion"),
    ],
    "bipolar_ii_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("natural-kinds", "Natural Kinds"),
    ],
    "cyclothymic_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("emotion", "Emotion"),
    ],
    "peripartum_postpartum_depression": [
        ("mental-disorder", "Mental Disorder"),
        ("feminist-body", "Feminist Perspectives on the Body"),
    ],
    "premenstrual_dysphoric_disorder": [
        ("health-disease", "Concepts of Disease and Health"),
        ("feminist-body", "Feminist Perspectives on the Body"),
    ],
    "disruptive_mood_dysregulation_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("natural-kinds", "Natural Kinds"),
    ],
    # Anxiety & OCD
    "generalized_anxiety_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("emotion", "Emotion"),
    ],
    "social_anxiety_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("social-norms", "Social Norms"),
    ],
    "specific_phobia": [
        ("emotion", "Emotion"),
        ("evolutionary-psychology", "Evolutionary Psychology"),
    ],
    "panic_disorder": [
        ("emotion", "Emotion"),
        ("bodily-awareness", "Bodily Awareness"),
    ],
    "obsessive_compulsive_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("agency", "Agency"),
    ],
    "body_dysmorphic_disorder": [
        ("bodily-awareness", "Bodily Awareness"),
        ("self-knowledge", "Self-Knowledge"),
    ],
    "hoarding_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("desire", "Desire"),
    ],
    # Trauma & Stress
    "post_traumatic_stress_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("memory", "Memory"),
    ],
    "complex_ptsd": [
        ("mental-disorder", "Mental Disorder"),
        ("identity-personal", "Personal Identity"),
    ],
    "prolonged_grief_disorder": [
        ("health-disease", "Concepts of Disease and Health"),
        ("emotion", "Emotion"),
    ],
    "adjustment_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("health-disease", "Concepts of Disease and Health"),
    ],
    # Neurodevelopmental
    "adhd": [
        ("mental-disorder", "Mental Disorder"),
        ("attention", "Attention"),
    ],
    "autism_spectrum_disorder": [
        ("disability", "Disability: Definitions, Models, Experience"),
        ("cognitive-disability", "Cognitive Disability and Moral Status"),
    ],
    "intellectual_developmental_disorder": [
        ("cognitive-disability", "Cognitive Disability and Moral Status"),
        ("disability", "Disability: Definitions, Models, Experience"),
    ],
    "specific_learning_disorder": [
        ("disability", "Disability: Definitions, Models, Experience"),
        ("social-construction-naturalistic", "Naturalistic Approaches to Social Construction"),
    ],
    "tourette_disorder": [
        ("agency", "Agency"),
        ("neuroscience", "Philosophy of Neuroscience"),
    ],
    # Psychotic Spectrum
    "schizophrenia": [
        ("delusion", "Delusion"),
        ("mental-disorder", "Mental Disorder"),
    ],
    "schizoaffective_disorder": [
        ("delusion", "Delusion"),
        ("natural-kinds", "Natural Kinds"),
    ],
    "delusional_disorder": [
        ("delusion", "Delusion"),
        ("belief", "Belief"),
    ],
    "brief_psychotic_disorder": [
        ("delusion", "Delusion"),
        ("mental-disorder", "Mental Disorder"),
    ],
    # Substance & Addictive
    "alcohol_use_disorder": [
        ("freewill", "Free Will"),
        ("agency", "Agency"),
    ],
    "tobacco_nicotine_use_disorder": [
        ("desire", "Desire"),
        ("agency", "Agency"),
    ],
    "cannabis_use_disorder": [
        ("agency", "Agency"),
        ("mental-disorder", "Mental Disorder"),
    ],
    "opioid_use_disorder": [
        ("pain", "Pain"),
        ("agency", "Agency"),
    ],
    "stimulant_use_disorder": [
        ("agency", "Agency"),
        ("pleasure", "Pleasure"),
    ],
    "gambling_disorder": [
        ("desire", "Desire"),
        ("agency", "Agency"),
    ],
    "gaming_disorder": [
        ("health-disease", "Concepts of Disease and Health"),
        ("pleasure", "Pleasure"),
    ],
    # Personality
    "borderline_personality_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("identity-personal", "Personal Identity"),
    ],
    "antisocial_personality_disorder": [
        ("moral-responsibility", "Moral Responsibility"),
        ("mental-disorder", "Mental Disorder"),
    ],
    "narcissistic_personality_disorder": [
        ("self-deception", "Self-Deception"),
        ("self-knowledge", "Self-Knowledge"),
    ],
    "avoidant_personality_disorder": [
        ("mental-disorder", "Mental Disorder"),
        ("social-norms", "Social Norms"),
    ],
    # Eating & Feeding
    "anorexia_nervosa": [
        ("bodily-awareness", "Bodily Awareness"),
        ("feminist-body", "Feminist Perspectives on the Body"),
    ],
    "bulimia_nervosa": [
        ("bodily-awareness", "Bodily Awareness"),
        ("agency", "Agency"),
    ],
    "binge_eating_disorder": [
        ("desire", "Desire"),
        ("health-disease", "Concepts of Disease and Health"),
    ],
    "orthorexia_nervosa": [
        ("health-disease", "Concepts of Disease and Health"),
        ("social-norms", "Social Norms"),
    ],
    # Somatic & Dissociative
    "somatic_symptom_disorder": [
        ("pain", "Pain"),
        ("bodily-awareness", "Bodily Awareness"),
    ],
    "functional_neurological_disorder": [
        ("bodily-awareness", "Bodily Awareness"),
        ("consciousness", "Consciousness"),
    ],
    "dissociative_identity_disorder": [
        ("identity-personal", "Personal Identity"),
        ("consciousness", "Consciousness"),
    ],
    "depersonalization_derealization_disorder": [
        ("consciousness", "Consciousness"),
        ("self-knowledge", "Self-Knowledge"),
    ],
    # Sleep-Wake
    "insomnia_disorder": [
        ("consciousness", "Consciousness"),
        ("dreams-dreaming", "Dreams and Dreaming"),
    ],
    "nightmare_disorder": [
        ("dreams-dreaming", "Dreams and Dreaming"),
        ("emotion", "Emotion"),
    ],
    "narcolepsy": [
        ("consciousness", "Consciousness"),
        ("neuroscience", "Philosophy of Neuroscience"),
    ],
    # Neurocognitive
    "alzheimers_neurocognitive_disorder": [
        ("memory", "Memory"),
        ("identity-personal", "Personal Identity"),
    ],
    "delirium": [
        ("consciousness", "Consciousness"),
        ("mental-disorder", "Mental Disorder"),
    ],
    # Contested / Emerging & Historical Landmarks
    "occupational_burnout": [
        ("health-disease", "Concepts of Disease and Health"),
        ("happiness", "Happiness"),
    ],
    "pathological_demand_avoidance": [
        ("disability", "Disability: Definitions, Models, Experience"),
        ("natural-kinds", "Natural Kinds"),
    ],
    "cognitive_disengagement_syndrome": [
        ("attention", "Attention"),
        ("natural-kinds", "Natural Kinds"),
    ],
    "gender_dysphoria": [
        ("feminist-body", "Feminist Perspectives on the Body"),
        ("social-construction-naturalistic", "Naturalistic Approaches to Social Construction"),
    ],
    "hysteria_historical": [
        ("feminist-body", "Feminist Perspectives on the Body"),
        ("mental-disorder", "Mental Disorder"),
    ],
    "homosexuality_dsm_historical": [
        ("homosexuality", "Homosexuality"),
        ("health-disease", "Concepts of Disease and Health"),
    ],
    "dementia_praecox_historical": [
        ("mental-disorder", "Mental Disorder"),
        ("natural-kinds", "Natural Kinds"),
    ],
    "melancholia_historical": [
        ("mental-disorder", "Mental Disorder"),
        ("emotion", "Emotion"),
    ],
    "neurasthenia_historical": [
        ("health-disease", "Concepts of Disease and Health"),
        ("social-construction-naturalistic", "Naturalistic Approaches to Social Construction"),
    ],
    "shell_shock_historical": [
        ("mental-disorder", "Mental Disorder"),
        ("memory", "Memory"),
    ],
    "monomania_historical": [
        ("delusion", "Delusion"),
        ("mental-disorder", "Mental Disorder"),
    ],
}

# Cluster-level verified SEP fallbacks so all 100 conditions get relevant philosophy-of-psychiatry literature
SEP_ENTRIES_BY_CLUSTER: dict[str, list[tuple[str, str]]] = {
    "mood": [("mental-disorder", "Mental Disorder"), ("emotion", "Emotion")],
    "anxiety": [("mental-disorder", "Mental Disorder"), ("emotion", "Emotion")],
    "trauma_stress": [("mental-disorder", "Mental Disorder"), ("memory", "Memory")],
    "neurodevelopmental": [("mental-disorder", "Mental Disorder"), ("disability", "Disability: Definitions, Models, Experience")],
    "psychotic": [("delusion", "Delusion"), ("mental-disorder", "Mental Disorder")],
    "obsessive_compulsive": [("mental-disorder", "Mental Disorder"), ("agency", "Agency")],
    "personality": [("mental-disorder", "Mental Disorder"), ("identity-personal", "Personal Identity")],
    "substance_addictive": [("agency", "Agency"), ("desire", "Desire")],
    "eating_feeding": [("bodily-awareness", "Bodily Awareness"), ("health-disease", "Concepts of Disease and Health")],
    "somatic_dissociative": [("bodily-awareness", "Bodily Awareness"), ("consciousness", "Consciousness")],
    "sleep_wake": [("dreams-dreaming", "Dreams and Dreaming"), ("consciousness", "Consciousness")],
    "neurocognitive": [("memory", "Memory"), ("neuroscience", "Philosophy of Neuroscience")],
    "impulse_disruptive": [("agency", "Agency"), ("moral-responsibility", "Moral Responsibility")],
    "contested_emerging": [("health-disease", "Concepts of Disease and Health"), ("natural-kinds", "Natural Kinds")],
    "historical": [("mental-disorder", "Mental Disorder"), ("social-construction-naturalistic", "Naturalistic Approaches to Social Construction")],
}

DEFAULT_SEP_ENTRIES: list[tuple[str, str]] = [
    ("mental-disorder", "Mental Disorder"),
    ("health-disease", "Concepts of Disease and Health"),
]


def _extract_sep_main_text(raw_html: str, max_chars: int = 16000) -> tuple[str, str, str, int | None]:
    """Return `(title, author_line, clean_text, year)` from an SEP HTML entry."""
    title_m = re.search(r"<h1[^>]*>(.*?)</h1>", raw_html, re.S | re.I)
    title = html.unescape(re.sub(r"<[^>]+>", "", title_m.group(1))).strip() if title_m else ""

    year: int | None = None
    pub_m = re.search(r"First published.*?(19|20)\d{2}|substantive revision.*?(19|20)\d{2}", raw_html, re.I)
    if pub_m:
        ym = re.findall(r"(?:19|20)\d{2}", pub_m.group(0))
        if ym:
            year = int(ym[-1])

    author_m = re.search(r'<meta\s+name="DC\.creator"\s+content="([^"]+)"', raw_html, re.I)
    author = html.unescape(author_m.group(1)).strip() if author_m else "SEP Editorial Authors"

    body_m = re.search(r'id="main-text"[^>]*>([\s\S]*?)<div id="bibliography"', raw_html, re.I)
    chunk = body_m.group(1) if body_m else raw_html
    chunk = re.sub(r"<(script|style)[^>]*>[\s\S]*?</\1>", " ", chunk, flags=re.I)
    chunk = re.sub(r"</?(p|h2|h3|li|div|blockquote)[^>]*>", "\n", chunk, flags=re.I)
    chunk = re.sub(r"<[^>]+>", " ", chunk)
    clean = html.unescape(chunk)
    clean = re.sub(r"[ \t]+", " ", clean)
    clean = re.sub(r"\n{3,}", "\n\n", clean).strip()
    return title, author, clean[:max_chars], year


async def fetch_sep_philosophy_sources(
    node: DiagnosisNode,
    run_id: str,
    cache_dir: Path | None = None,
) -> list[PaperRecord]:
    """Politely fetch and cache 1–2 relevant Stanford Encyclopedia of Philosophy articles."""
    cdir = Path(cache_dir or (settings.cache_dir / "sep"))
    cdir.mkdir(parents=True, exist_ok=True)
    texts_dir = settings.cache_dir / "texts" / node.id
    texts_dir.mkdir(parents=True, exist_ok=True)

    targets = (
        SEP_ENTRIES_BY_DIAGNOSIS.get(node.id)
        or SEP_ENTRIES_BY_CLUSTER.get(node.cluster.value)
        or DEFAULT_SEP_ENTRIES
    )[:2]
    records: list[PaperRecord] = []

    async with httpx.AsyncClient(
        timeout=20.0,
        headers={"User-Agent": "NosologyAtlas/0.2 (polite academic reference reader)"},
        follow_redirects=True,
    ) as client:
        for slug, fallback_title in targets:
            cache_html = cdir / f"{slug}.html"
            raw_html = ""
            if cache_html.exists():
                raw_html = cache_html.read_text(encoding="utf-8")
            else:
                try:
                    resp = await client.get(f"{SEP_BASE}/{slug}/")
                    if resp.status_code == 200 and len(resp.text) > 2000:
                        raw_html = resp.text
                        tmp = cache_html.with_suffix(".tmp")
                        tmp.write_text(raw_html, encoding="utf-8")
                        tmp.replace(cache_html)
                except Exception:
                    continue

            if not raw_html:
                continue

            title, author, clean_text, year = _extract_sep_main_text(raw_html)
            if len(clean_text) < 400:
                continue
            header_check = f"{title} {clean_text[:600]}".lower()
            if "document retired" in header_check or "document not found" in header_check:
                continue

            # Skip generic non-nosology SEP articles (e.g. 'desire', 'emotion') if they never mention the diagnosis
            from backend.agents.relevance import _FOUNDATIONAL_SEP_SLUGS, build_target_matchers

            if slug not in _FOUNDATIONAL_SEP_SLUGS:
                phrases, stems = build_target_matchers(node)
                low_txt = clean_text.lower()
                if not any(ph in low_txt for ph in phrases) and not any(st in low_txt for st in stems):
                    continue

            pid = f"P-{hashlib.sha256(f'sep:{slug}'.encode()).hexdigest()[:10].upper()}"
            text_file = texts_dir / f"{pid}.txt"
            text_file.write_text(clean_text, encoding="utf-8")

            is_bioethics = any(
                kw in slug or kw in (title or fallback_title).lower()
                for kw in ("moral-responsibility", "bioethics", "ethics", "informed-consent", "autonomy", "paternalism")
            )
            sep_disc = (
                Discipline.BIOETHICS_LAW.value
                if is_bioethics
                else Discipline.PHILOSOPHY_OF_PSYCHIATRY.value
            )
            sep_secondary = (
                [Discipline.PHILOSOPHY_OF_PSYCHIATRY.value, Discipline.PSYCHIATRY.value]
                if is_bioethics
                else [Discipline.PSYCHIATRY.value]
            )

            records.append(
                PaperRecord(
                    id=pid,
                    diagnosis_id=node.id,
                    run_id=run_id,
                    title=f"{title or fallback_title} (Stanford Encyclopedia of Philosophy)",
                    authors=[author],
                    year=year,
                    venue="Stanford Encyclopedia of Philosophy",
                    url=f"{SEP_BASE}/{slug}/",
                    open_access_url=f"{SEP_BASE}/{slug}/",
                    is_open_access=True,
                    citation_count=0,
                    primary_discipline=sep_disc,
                    secondary_disciplines=sep_secondary,
                    retrieval_track="philosophy_epistemology",
                    study_type_hint="philosophical_conceptual",
                    canonical_design="philosophical_conceptual",
                    author_countries=[],
                    abstract=clean_text[:1200],
                    text_depth="full_text",
                    cached_text_path=str(text_file),
                )
            )
    return records
