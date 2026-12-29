"""Agent 2.5: Primary Relevance Analysis & Triage Engine.

Scores and classifies every cataloged PaperRecord against its target psychiatric diagnosis so
off-target methods papers, other-disorder reviews, generic encyclopedia articles, and narrow
sub-manifestations never crowd out primary foundational research in the core extraction set or
narrative citations.

Tiers:
- `core_primary`            (72–100): Directly investigates the target diagnosis as its primary subject.
- `comorbidity_interface`   (50–68):  Centers on another diagnosis or cross-disorder/comorbidity interaction.
- `manifestation_subtopic`  (40–62):  Narrow subtype, scale translation, single case, or medical-comorbidity slice.
- `background_conceptual`   (55–66):  General philosophy/nosology framework (e.g. SEP Mental Disorder) relevant across psychiatry.
- `peripheral_off_topic`    (5–36):   Generic methods/GBD omnibus, unrelated SEP topic, veterinary serology, or incidental mention.
"""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path
from typing import Literal

from backend.config import settings
from backend.models import DiagnosisNode, PaperRecord

RelevanceTier = Literal[
    "core_primary",
    "comorbidity_interface",
    "manifestation_subtopic",
    "background_conceptual",
    "peripheral_off_topic",
]

# Omnibus / methodological / clearly non-specific titles that leak via loose full-text search
_GENERIC_NOISE_RE = re.compile(
    r"\b("
    r"rob\s*2|prisma\b|scoping studies|preferred reporting items|"
    r"why most published research findings are false|"
    r"global burden of \d+ diseases|"
    r"global,\s*regional,\s*and national (?:incidence|prevalence|mortality|burden).{0,60}\d+ diseases|"
    r"comparative risk assessment of burden of disease|"
    r"guidelines on physical activity and sedentary behaviour|"
    r"natural products as sources of new drugs|"
    r"mutational constraint spectrum|"
    r"protein-coding genetic variation in \d|"
    r"seven common diseases|"
    r"verbal reports on mental processes|"
    r"withania somnifera|ashwagandha|"
    r"diagnostic and statistical manual of mental disorders.*text revision"
    r")\b",
    re.IGNORECASE,
)

# Veterinary / zoonotic serology & narrow non-clinical sub-manifestations
_VET_ZOONOSIS_RE = re.compile(
    r"\b(leptospira|brucella|zoono(?:sis|tic)|serolog(?:y|ical)|seroprevalen|antibod(?:y|ies)|"
    r"canine|feline|veterinary|rabies|toxoplasma|one health.{0,30}(?:dog|cat|brucella|leptospira))\b",
    re.IGNORECASE,
)

_COVID_PANIC_RE = re.compile(
    r"\b(covid-?19|sars-cov-2|coronavirus|panic buying|toilet paper|stockpiling|supply chain|lockdown)\b",
    re.IGNORECASE,
)

_SCALE_TRANSLATION_RE = re.compile(
    r"\b("
    r"(?:korean|turkish|persian|arabic|polish|portuguese|spanish|chinese|japanese|french|german|italian|dutch|greek|swedish|icelandic|brazilian|malay|urdu|hindi|thai)\s+version\s+of|"
    r"cross-cultural adaptation.{0,40}(?:reliability|validity|version)|"
    r"psychometric (?:testing|properties|validation) of the .{0,50}(?:version|questionnaire)"
    r")\b",
    re.IGNORECASE,
)

_CASE_REPORT_RE = re.compile(
    r"\b(a case report|case report:|case study of a \d+-year-old|a case of .{0,40}in a \d+-year-old)\b",
    re.IGNORECASE,
)

_NARROW_MED_SLICE_RE = re.compile(
    r"\b(in hemodialysis|in cancer patients|in multiple sclerosis|in parkinson'?s|after stroke|"
    r"in epilepsy|in nursing students|in medical students|in university students|in college students|"
    r"animal hoarding|animal-hoarding|digital hoarding)\b",
    re.IGNORECASE,
)

_TRANSDIAGNOSTIC_RE = re.compile(
    r"\b(transdiagnostic|cross-disorder|five major psychiatric disorders|eight psychiatric disorders|"
    r"across psychiatric disorders|psychiatric disorders:\s*a review|mental disorders in children and adolescents)\b",
    re.IGNORECASE,
)

_CORE_NOSOLOGY_SIGNAL_RE = re.compile(
    r"\b(meta-analysis|meta analysis|systematic review|umbrella review|construct validity|validity|"
    r"nosolog|dsm-?5|dsm-?iv|dsm-?iii|icd-?11|icd-?10|prevalence|epidemiolog|etiology|aetiology|"
    r"pathophysiology|heritability|gwas|genome-wide|treatment|cognitive-?behavioral|cbt|"
    r"lived experience|phenomenolog|philosophy|conceptual|historical|history of|stigma|medicalization|"
    r"diagnosis|diagnostic criteria|clinical practice guideline|consensus)\b",
    re.IGNORECASE,
)

_FOUNDATIONAL_SEP_SLUGS = {
    "mental-disorder",
    "mental-illness",
    "health-disease",
    "natural-kinds",
    "social-construction-naturalistic",
}

_GENERIC_STOP_WORDS = {
    "disorder", "disorders", "syndrome", "disease", "mental", "psychiatric", "clinical",
    "chronic", "acute", "primary", "major", "minor", "persistent", "specific",
    "generalized", "generalised", "social", "cognitive", "behavioral", "behavioural",
    "substance", "personality", "neurocognitive", "developmental", "historical",
    "construct", "spectrum", "problematic", "excessive", "pathological", "related",
    "adjustment", "impulse", "control", "feeding", "eating", "sleep", "wake", "use",
    "induced", "mood", "anxiety", "stress", "trauma", "episode", "other",
}


@lru_cache(maxsize=1)
def _load_catalog_disorder_phrases() -> dict[str, list[str]]:
    """Map every diagnosis_id in SEED_DIAGNOSES to its distinctive lowercase title phrases."""
    try:
        from backend.agents.nosology_seed_data import SEED_DIAGNOSES
    except Exception:
        return {}
    mapping: dict[str, list[str]] = {}
    for row in SEED_DIAGNOSES:
        did = str(row.get("id") or "")
        if not did:
            continue
        phrases: list[str] = []
        for cand in [row.get("name", ""), row.get("short_name", "")] + list(row.get("aliases") or []):
            c = re.sub(r"\s*\([^)]*\)", "", str(cand)).strip().lower()
            c = re.sub(r"\s+", " ", c)
            if not c or len(c) < 4:
                continue
            for part in c.split(" / "):
                p = part.strip()
                if len(p) >= 5 and p not in phrases:
                    phrases.append(p)
            if c in ("adhd", "ptsd", "ocd", "arfid", "bdd", "pmdd", "dmdd", "hppd", "gad"):
                if c not in phrases:
                    phrases.append(c)
        mapping[did] = phrases
    return mapping


def build_target_matchers(node: DiagnosisNode) -> tuple[list[str], list[str]]:
    """Return `(exact_phrases, distinctive_stems)` for matching a diagnosis in titles & abstracts."""
    exact_phrases: list[str] = []
    stems: list[str] = []

    def add_phrase(raw: str) -> None:
        cleaned = re.sub(r"\s*\([^)]*\)", "", raw).strip().lower()
        cleaned = re.sub(r"\s+", " ", cleaned)
        if not cleaned or len(cleaned) < 3:
            return
        for seg in cleaned.split(" / "):
            s = seg.strip()
            if len(s) >= 4 and s not in exact_phrases:
                exact_phrases.append(s)

    # Extract meaningful parentheticals first (e.g. Alzheimer's Disease, Dysthymia)
    for par in re.findall(r"\(([^)]+)\)", node.name):
        p = par.strip().lower()
        if not re.search(r"historical|declassification|former|dsm-|culture-linked", p):
            add_phrase(p)

    add_phrase(node.name)
    add_phrase(node.short_name)
    for a in node.aliases:
        add_phrase(a)

    # Special well-known clinical synonyms & stems
    special_map: dict[str, tuple[list[str], list[str]]] = {
        "major_depressive_disorder": (
            ["major depression", "unipolar depression", "clinical depression", "depressive disorder", "depression"],
            ["depress"],
        ),
        "persistent_depressive_disorder": (["dysthymia", "dysthymic disorder", "chronic depression"], ["dysthym"]),
        "bipolar_i_disorder": (["bipolar disorder", "bipolar i", "manic-depressive", "manic depression"], ["bipolar"]),
        "bipolar_ii_disorder": (["bipolar ii", "bipolar disorder", "hypomania"], ["bipolar"]),
        "adhd": (
            ["attention-deficit/hyperactivity disorder", "attention deficit hyperactivity disorder", "attention-deficit hyperactivity", "adhd"],
            ["adhd", "hyperactiv"],
        ),
        "autism_spectrum_disorder": (["autism", "autistic", "asperger"], ["autis", "asperger"]),
        "intellectual_developmental_disorder": (
            ["intellectual disability", "intellectual disabilities", "intellectual developmental disorder", "mental retardation"],
            ["intellectual disabilit"],
        ),
        "schizophrenia": (["schizophrenia", "schizophrenic"], ["schizophren"]),
        "post_traumatic_stress_disorder": (["post-traumatic stress", "posttraumatic stress", "ptsd"], ["ptsd", "posttraumatic", "post-traumatic"]),
        "obsessive_compulsive_disorder": (["obsessive-compulsive disorder", "obsessive compulsive disorder", "ocd"], ["obsessive-compulsive", "obsessive compulsive"]),
        "hoarding_disorder": (["hoarding disorder", "compulsive hoarding", "hoarding"], ["hoard"]),
        "generalized_anxiety_disorder": (
            ["generalized anxiety", "generalised anxiety", "gad"],
            ["generalized anxiety", "generalised anxiety"],
        ),
        "social_anxiety_disorder": (["social anxiety", "social phobia"], ["social anxiety", "social phobia"]),
        "specific_phobia": (["specific phobia", "specific phobias", "phobia", "phobias", "arachnophobia", "acrophobia"], ["phobi"]),
        "alcohol_use_disorder": (
            ["alcohol use disorder", "alcoholism", "alcohol dependence", "alcohol abuse", "alcohol misuse"],
            ["alcoholism", "alcohol use", "alcohol depend"],
        ),
        "tobacco_nicotine_use_disorder": (
            ["tobacco use disorder", "nicotine dependence", "nicotine addiction", "smoking cessation", "tobacco dependence"],
            ["nicotin", "tobacco"],
        ),
        "cannabis_use_disorder": (["cannabis use disorder", "cannabis dependence", "marijuana use disorder"], ["cannabis"]),
        "opioid_use_disorder": (["opioid use disorder", "opioid dependence", "heroin dependence", "opioid addiction"], ["opioid"]),
        "stimulant_use_disorder": (["stimulant use disorder", "cocaine use disorder", "methamphetamine use disorder"], ["stimulant", "cocaine", "methamphetamine"]),
        "gambling_disorder": (["gambling disorder", "pathological gambling", "compulsive gambling", "problem gambling"], ["gambl"]),
        "borderline_personality_disorder": (["borderline personality"], ["borderline personality"]),
        "prolonged_grief_disorder": (["prolonged grief", "complicated grief", "persistent complex bereavement"], ["prolonged grief", "complicated grief"]),
        "somatic_symptom_disorder": (["somatic symptom disorder", "somatoform", "somatization"], ["somatic symptom", "somatoform", "somatiz"]),
        "functional_neurological_disorder": (["functional neurological", "conversion disorder", "psychogenic non-epileptic"], ["functional neurological", "conversion disorder"]),
        "trichotillomania": (["trichotillomania", "hair-pulling disorder", "hair pulling"], ["trichotilloman"]),
        "excoriation_disorder": (["excoriation disorder", "skin-picking disorder", "dermatillomania"], ["excoriation", "dermatilloman", "skin-picking"]),
        "body_dysmorphic_disorder": (["body dysmorphic", "dysmorphophobia"], ["body dysmorph"]),
        "tourette_disorder": (["tourette", "tic disorder"], ["tourett"]),
        "gender_dysphoria": (["gender dysphoria", "gender incongruence", "gender identity disorder"], ["gender dysphoria", "gender incongruence"]),
        "alzheimers_neurocognitive_disorder": (["alzheimer's disease", "alzheimer disease", "alzheimer"], ["alzheimer"]),
        "homosexuality_dsm_historical": (["homosexuality", "ego-dystonic homosexuality"], ["homosexual"]),
        "hysteria_historical": (["hysteria", "hysterical", "conversion hysteria"], ["hyster"]),
        "dementia_praecox_historical": (["dementia praecox", "kraepelin"], ["praecox"]),
        "melancholia_historical": (["melancholia", "melancholic"], ["melanchol"]),
        "neurasthenia_historical": (["neurasthenia", "neurasthenic"], ["neurasthen"]),
        "shell_shock_historical": (["shell shock", "shell-shock", "war neurosis"], ["shell shock", "shell-shock"]),
        "monomania_historical": (["monomania", "monomanias"], ["monoman"]),
        "arfid": (["avoidant/restrictive food intake", "avoidant restrictive food intake", "arfid"], ["arfid"]),
    }
    if node.id in special_map:
        sp_phrases, sp_stems = special_map[node.id]
        for ph in sp_phrases:
            if ph not in exact_phrases:
                exact_phrases.append(ph)
        for st in sp_stems:
            if st not in stems:
                stems.append(st)

    # Derive distinctive stems (>= 5 chars, excluding generic clinical words)
    for ph in exact_phrases:
        for tok in re.findall(r"[a-z]{5,}", ph):
            if tok not in _GENERIC_STOP_WORDS and tok not in stems:
                stems.append(tok)

    return exact_phrases, stems


def _phrase_in_text(phrase: str, text_lower: str) -> bool:
    if len(phrase) <= 5 and phrase.isalpha():
        return bool(re.search(rf"\b{re.escape(phrase)}\b", text_lower))
    return phrase in text_lower


def _count_target_mentions(text_lower: str, phrases: list[str], stems: list[str]) -> int:
    if not text_lower:
        return 0
    best = 0
    for ph in phrases:
        if len(ph) <= 5 and ph.isalpha():
            c = len(re.findall(rf"\b{re.escape(ph)}\b", text_lower))
        else:
            c = text_lower.count(ph)
        if c > best:
            best = c
    if best == 0:
        for st in stems:
            c = text_lower.count(st)
            if c > best:
                best = c
    return best


def _detect_other_disorder_in_title(
    title_lower: str,
    target_id: str,
    target_phrases: list[str],
    catalog_phrases: dict[str, list[str]],
) -> str | None:
    """Return the id/label of a clearly distinct catalog diagnosis dominating the title, if any."""
    target_phrase_set = set(target_phrases)
    # Related spectrum pairs that shouldn't false-trigger each other as "unrelated" unless primary is clearly the other
    for other_id, phrases in catalog_phrases.items():
        if other_id == target_id:
            continue
        for ph in phrases:
            if len(ph) < 6 and ph not in ("adhd", "ptsd", "ocd", "arfid"):
                continue
            if ph in target_phrase_set or any(ph in tp or tp in ph for tp in target_phrase_set):
                continue
            if _phrase_in_text(ph, title_lower):
                return ph
    # Also detect non-catalog major neighboring conditions frequently conflated in titles
    extra_neighbors = [
        "compulsive buying",
        "buying-shopping disorder",
        "parkinson's disease",
        "parkinson disease",
        "traumatic grief",
        "dementia",
        "epilepsy",
        "psychosis",
    ]
    for nb in extra_neighbors:
        if any(nb in tp or tp in nb for tp in target_phrase_set):
            continue
        if nb in title_lower:
            return nb
    return None


def score_paper_relevance(
    paper: PaperRecord,
    node: DiagnosisNode,
    *,
    full_text: str = "",
    catalog_phrases: dict[str, list[str]] | None = None,
) -> tuple[float, RelevanceTier, str]:
    """Compute `(relevance_score, relevance_tier, relevance_reason)` deterministically for a PaperRecord."""
    title = (paper.title or "").strip()
    title_lower = title.lower()
    abs_lower = (paper.abstract or "").lower()
    full_lower = (full_text or paper.abstract or "").lower()

    if not title or title_lower in ("[not available]", "not available", "untitled"):
        return 5.0, "peripheral_off_topic", "Missing or placeholder title"

    if _GENERIC_NOISE_RE.search(title):
        return 12.0, "peripheral_off_topic", "Generic methodological or omnibus multi-disease source"

    target_phrases, target_stems = build_target_matchers(node)
    cat_map = catalog_phrases if catalog_phrases is not None else _load_catalog_disorder_phrases()

    # Special handling for Stanford Encyclopedia of Philosophy entries
    if "plato.stanford.edu" in (paper.url or ""):
        slug_m = re.search(r"/entries/([^/]+)/?", paper.url)
        sep_slug = slug_m.group(1).lower() if slug_m else ""
        mentions = _count_target_mentions(full_lower, target_phrases, target_stems)
        title_hit = any(_phrase_in_text(ph, title_lower) for ph in target_phrases)
        if title_hit or mentions >= 3:
            return 84.0, "core_primary", f"SEP philosophy entry directly discussing {node.short_name}"
        if sep_slug in _FOUNDATIONAL_SEP_SLUGS:
            return 62.0, "background_conceptual", "Foundational SEP philosophy of psychiatric nosology reference"
        return 16.0, "peripheral_off_topic", f"General SEP topic ('{sep_slug}') — does not discuss {node.short_name}"

    title_exact = any(_phrase_in_text(ph, title_lower) for ph in target_phrases)
    title_stem = title_exact or any(st in title_lower for st in target_stems)
    abs_mentions = _count_target_mentions(abs_lower, target_phrases, target_stems)
    other_dx = _detect_other_disorder_in_title(title_lower, node.id, target_phrases, cat_map)
    is_transdiagnostic = bool(_TRANSDIAGNOSTIC_RE.search(title))

    # Case 1: Target NOT in title at all
    if not title_stem:
        if is_transdiagnostic and abs_mentions >= 1:
            return 58.0, "comorbidity_interface", "Transdiagnostic / cross-disorder study covering multiple conditions"
        if other_dx and abs_mentions >= 1:
            return 54.0, "comorbidity_interface", f"Centers on another condition ({other_dx}) with secondary mention"
        if abs_mentions >= 3:
            # Discussed heavily in abstract even though title uses indirect framing (e.g. philosophy/sociology titles)
            score = 72.0 if _CORE_NOSOLOGY_SIGNAL_RE.search(title_lower + " " + abs_lower[:400]) else 64.0
            tier: RelevanceTier = "core_primary" if score >= 72.0 else "background_conceptual"
            return score, tier, f"Indirect title, substantive focus in abstract ({abs_mentions} mentions)"
        if abs_mentions >= 1:
            return 34.0, "peripheral_off_topic", f"Title lacks {node.short_name}; incidental mention in abstract"
        return 14.0, "peripheral_off_topic", f"No direct focus on {node.short_name} in title or abstract"

    # Case 2: Target IS in title — check for veterinary/zoonotic/COVID/case-report/narrow-slice demotions
    if _VET_ZOONOSIS_RE.search(title_lower):
        return 28.0, "peripheral_off_topic", "Veterinary/zoonotic serology study rather than psychiatric diagnosis"

    if node.id == "hoarding_disorder" and _COVID_PANIC_RE.search(title_lower) and "hoarding disorder" not in title_lower:
        return 26.0, "peripheral_off_topic", "Pandemic panic-buying / stockpiling rather than clinical Hoarding Disorder"

    if _CASE_REPORT_RE.search(title_lower):
        return 48.0, "manifestation_subtopic", "Single-patient case report"

    if _SCALE_TRANSLATION_RE.search(title_lower):
        return 52.0, "manifestation_subtopic", "Single-language psychometric scale translation/adaptation"

    # Check if title is framed primarily as target manifesting INSIDE another disorder ("X in Schizophrenia", "X in Dementia")
    if other_dx:
        # Distinguish "Hoarding Disorder vs OCD" (core differential validity) vs "Hoarding in Schizophrenia" (secondary manifestation)
        in_other_pat = re.search(rf"\bin\s+(?:patients\s+with\s+)?[^:;]*{re.escape(other_dx)}", title_lower)
        assoc_pat = re.search(
            rf"\b(comorbid|co-?occur|association with|relationship between|and {re.escape(other_dx)}|{re.escape(other_dx)} and)\b",
            title_lower,
        )
        if in_other_pat:
            return 58.0, "comorbidity_interface", f"Secondary manifestation / interaction inside {other_dx}"
        if assoc_pat or not title_exact:
            return 64.0, "comorbidity_interface", f"Cross-diagnosis comorbidity / boundary interaction with {other_dx}"

    if _NARROW_MED_SLICE_RE.search(title_lower):
        return 58.0, "manifestation_subtopic", "Specific clinical subtype or narrow subpopulation slice"

    if is_transdiagnostic:
        return 66.0, "comorbidity_interface", "Multi-disorder / transdiagnostic framing including target"

    # Case 3: Genuine Core Primary Diagnosis Research!
    score = 80.0 if title_exact else 74.0
    if _CORE_NOSOLOGY_SIGNAL_RE.search(title_lower):
        score += 8.0
    if paper.study_type_hint in (
        "meta_analysis",
        "systematic_review",
        "clinical_guideline",
        "philosophical_conceptual",
        "historical",
        "qualitative",
    ):
        score += 6.0
    if abs_mentions >= 3:
        score += 4.0
    elif abs_mentions >= 1:
        score += 2.0
    score = min(100.0, round(score, 1))
    reason = f"Primary focus on {node.short_name}" + (
        " (landmark/synthesis design)" if score >= 90.0 else ""
    )
    return score, "core_primary", reason


def score_corpus_relevance(
    papers: list[PaperRecord],
    node: DiagnosisNode,
    *,
    texts_dir: Path | None = None,
) -> dict[str, int]:
    """Score and tag every PaperRecord in-place; return counts per relevance_tier."""
    cat_map = _load_catalog_disorder_phrases()
    tdir = texts_dir or (settings.cache_dir / "texts" / node.id)
    counts: dict[str, int] = {
        "core_primary": 0,
        "comorbidity_interface": 0,
        "manifestation_subtopic": 0,
        "background_conceptual": 0,
        "peripheral_off_topic": 0,
    }
    for p in papers:
        ft = ""
        if "plato.stanford.edu" in (p.url or ""):
            tf = tdir / f"{p.id}.txt"
            if tf.exists():
                try:
                    ft = tf.read_text(encoding="utf-8")
                except Exception:
                    ft = ""
        score, tier, reason = score_paper_relevance(
            p, node, full_text=ft, catalog_phrases=cat_map
        )
        p.relevance_score = score
        p.relevance_tier = tier
        p.relevance_reason = reason
        counts[tier] = counts.get(tier, 0) + 1
    return counts
