"""Agent 5: Data Analysis & Bibliometrics Agent.

Performs strictly deterministic Python & NetworkX analysis over the verified OpenAlex/Europe PMC
catalog, reference graph, and Agent 3 extractions — never hallucinating statistics.

Produces:
- Multi-decade publication trajectory (global OpenAlex curve + catalog disciplinary mix)
- Empirical Cross-Discipline Citation Matrix & Interdisciplinary Cohesion Score
- Biopsychosocial balance (overall, by discipline, and by historical era)
- Study-design evidence pyramid & sample size statistics
- Geographic / WEIRD research bias index
- Deterministic Validity & Controversy indices
- Literature-verified comorbidity edge updates persisted back into the Atlas graph
"""

from __future__ import annotations

import math
import re
import statistics
from collections import Counter, defaultdict
from typing import Any, Callable

from backend.agents.nosology import make_edge_id
from backend.db import AtlasDB
from backend.models import (
    AnalysisArtifact,
    BPSBreakdown,
    CitationBridge,
    CitationMatrixData,
    ComorbidityEdge,
    DecadePoint,
    DiagnosisNode,
    Discipline,
    EpistemicApproach,
    PaperExtraction,
    PaperRecord,
    RelationshipType,
    ResearchDepthBreakdown,
    get_discipline_approach,
)
from backend.sources.openalex import (
    OpenAlexClient,
    reclassify_paper_record,
)

# Standard WEIRD ISO-2 country set (Henrich et al.: Western, Educated, Industrialized, Rich, Democratic)
WEIRD_COUNTRIES: set[str] = {
    "US", "CA", "GB", "IE", "AU", "NZ",
    "DE", "FR", "NL", "BE", "LU", "CH", "AT",
    "SE", "NO", "DK", "FI", "IS",
    "ES", "PT", "IT", "GR", "IL",
}

REGION_BY_COUNTRY: dict[str, str] = {
    "US": "North America", "CA": "North America",
    "GB": "Western & Northern Europe", "IE": "Western & Northern Europe",
    "DE": "Western & Northern Europe", "FR": "Western & Northern Europe",
    "NL": "Western & Northern Europe", "BE": "Western & Northern Europe",
    "CH": "Western & Northern Europe", "AT": "Western & Northern Europe",
    "SE": "Western & Northern Europe", "NO": "Western & Northern Europe",
    "DK": "Western & Northern Europe", "FI": "Western & Northern Europe",
    "ES": "Southern & Eastern Europe", "IT": "Southern & Eastern Europe",
    "PT": "Southern & Eastern Europe", "PL": "Southern & Eastern Europe",
    "GR": "Southern & Eastern Europe", "CZ": "Southern & Eastern Europe",
    "AU": "Oceania", "NZ": "Oceania",
    "CN": "East & Southeast Asia", "JP": "East & Southeast Asia",
    "KR": "East & Southeast Asia", "TW": "East & Southeast Asia",
    "SG": "East & Southeast Asia", "HK": "East & Southeast Asia",
    "IN": "South Asia", "PK": "South Asia", "BD": "South Asia",
    "BR": "Latin America", "MX": "Latin America", "AR": "Latin America",
    "CL": "Latin America", "CO": "Latin America",
    "ZA": "Sub-Saharan Africa", "NG": "Sub-Saharan Africa", "KE": "Sub-Saharan Africa",
    "IL": "Middle East & North Africa", "TR": "Middle East & North Africa",
    "IR": "Middle East & North Africa", "SA": "Middle East & North Africa",
    "EG": "Middle East & North Africa",
}


def canonical_study_design(raw: str) -> str:
    """Normalize heterogeneous study design strings into canonical evidence-pyramid buckets."""
    s = (raw or "").strip().lower().replace("-", "_").replace(" ", "_")
    if "meta_anal" in s or "umbrella" in s:
        return "meta_analysis"
    if "systematic" in s or "scoping" in s or "cochrane" in s:
        return "systematic_review"
    if "rct" in s or "random" in s or "clinical_trial" in s:
        return "rct"
    if "gwas" in s or "genet" in s or "genom" in s or "mendelian" in s or "twin" in s:
        return "genetics_gwas"
    if "neuroimag" in s or "mri" in s or "eeg" in s or "pet" in s or "neurobio" in s:
        return "neuroimaging"
    if "cohort" in s or "epidemiol" in s or "longitudinal" in s or "survey" in s or "cross_sectional" in s:
        return "epidemiological_cohort"
    if "qualitat" in s or "ethnograph" in s or "interview" in s or "phenomenolog" in s:
        return "qualitative"
    if "philosoph" in s or "concept" in s or "epistem" in s or "theoret" in s:
        return "philosophical_conceptual"
    if "histor" in s:
        return "historical"
    if "guideline" in s or "consensus" in s or "delphi" in s:
        return "clinical_guideline"
    return "review_or_commentary"


def _build_citation_matrix(
    order: list[str],
    raw_mat: list[list[int]],
    resolved_edges: int,
    note: str,
    *,
    bridge_limit: int = 8,
) -> CitationMatrixData:
    """Normalize a raw square citation count matrix into row shares, self-citation rates, and bridges."""
    n = len(order)
    norm_mat: list[list[float]] = []
    self_rates: dict[str, float] = {}
    bridges: list[CitationBridge] = []
    total_cross = 0
    total_all = 0

    for i, d_src in enumerate(order):
        row_sum = sum(raw_mat[i])
        if row_sum > 0:
            row_norm = [round(v / row_sum, 3) for v in raw_mat[i]]
            self_rates[d_src] = row_norm[i]
            total_all += row_sum
            total_cross += row_sum - raw_mat[i][i]
            for j, d_tgt in enumerate(order):
                if i != j and raw_mat[i][j] > 0:
                    bridges.append(
                        CitationBridge(
                            source_discipline=d_src,
                            target_discipline=d_tgt,
                            citation_share=row_norm[j],
                            count=raw_mat[i][j],
                        )
                    )
        else:
            row_norm = [0.0 for _ in range(n)]
        norm_mat.append(row_norm)

    cross_index = round((total_cross / total_all) * 100.0, 1) if total_all > 0 else 0.0
    isolated = [d for d, rate in self_rates.items() if rate >= 0.72]
    bridges.sort(key=lambda b: (-b.count, -b.citation_share))

    return CitationMatrixData(
        disciplines=order,
        matrix=norm_mat,
        raw_counts=raw_mat,
        self_citation_rates=self_rates,
        cross_discipline_index=cross_index,
        isolated_disciplines=isolated,
        strongest_bridges=bridges[:bridge_limit],
        resolved_reference_edges=resolved_edges,
        note=note,
    )


def compute_research_depth(
    *,
    papers_scanned: int,
    papers_deep_extracted: int,
    full_text_count: int,
    discipline_counts: dict[str, int],
    resolved_reference_edges: int,
    has_global_timeline: bool,
    is_audited: bool,
) -> ResearchDepthBreakdown:
    """Deterministic 0-100 Research Depth Score expressing breadth, depth, and verification rigor."""
    corpus_scale_pts = round(30.0 * min(1.0, math.log1p(max(0, papers_scanned)) / math.log1p(300)), 1)
    deep_extraction_pts = round(20.0 * min(1.0, max(0, papers_deep_extracted) / 40.0), 1)
    full_text_pts = round(15.0 * min(1.0, max(0, full_text_count) / 15.0), 1)

    disc_values = [discipline_counts.get(d.value, 0) for d in Discipline]
    disciplines_covered = sum(1 for c in disc_values if c >= 1)
    disciplines_well_covered = sum(1 for c in disc_values if c >= 5)

    # 2-tier disciplinary breadth (/15):
    # - 7.5 pts for coverage across the 4 Broad Epistemic Approaches (1.0 if >=5 works, 0.5 if 1-4)
    # - 7.5 pts for granular subfield diversity across the 17 Disciplines (saturates at 10 full-credit fields)
    approach_totals: dict[str, int] = {a.value: 0 for a in EpistemicApproach}
    for d_key, cnt in discipline_counts.items():
        if cnt > 0:
            app = get_discipline_approach(d_key)
            approach_totals[app] = approach_totals.get(app, 0) + cnt
    approach_credit = sum(
        1.0 if c >= 5 else (0.5 if c >= 1 else 0.0)
        for c in approach_totals.values()
    )
    granular_credit = sum(1.0 if c >= 5 else (0.45 if c >= 1 else 0.0) for c in disc_values)
    disciplinary_breadth_pts = round(
        7.5 * (approach_credit / len(EpistemicApproach))
        + 7.5 * min(1.0, granular_credit / 10.0),
        1,
    )

    citation_graph_pts = round(
        10.0 * min(1.0, math.log1p(max(0, resolved_reference_edges)) / math.log1p(1200)), 1
    )
    context_audit_pts = round((5.0 if has_global_timeline else 0.0) + (5.0 if is_audited else 0.0), 1)

    total = round(
        min(
            100.0,
            max(
                0.0,
                corpus_scale_pts
                + deep_extraction_pts
                + full_text_pts
                + disciplinary_breadth_pts
                + citation_graph_pts
                + context_audit_pts,
            ),
        ),
        1,
    )
    if total >= 85.0:
        tier = "Comprehensive"
    elif total >= 70.0:
        tier = "Substantial"
    elif total >= 50.0:
        tier = "Moderate"
    elif total >= 30.0:
        tier = "Foundational"
    else:
        tier = "Preliminary"

    return ResearchDepthBreakdown(
        score=total,
        tier=tier,  # type: ignore[arg-type]
        corpus_scale_pts=corpus_scale_pts,
        deep_extraction_pts=deep_extraction_pts,
        full_text_pts=full_text_pts,
        disciplinary_breadth_pts=disciplinary_breadth_pts,
        citation_graph_pts=citation_graph_pts,
        context_audit_pts=context_audit_pts,
        papers_scanned=papers_scanned,
        papers_deep_extracted=papers_deep_extracted,
        full_text_count=full_text_count,
        disciplines_covered=disciplines_covered,
        disciplines_well_covered=disciplines_well_covered,
        resolved_reference_edges=resolved_reference_edges,
        has_global_timeline=has_global_timeline,
        is_audited=is_audited,
    )


def _decade_label(year: int) -> str:
    if year < 1970:
        return "Pre-1970"
    dec = (year // 10) * 10
    return f"{dec}s"


def _era_label(year: int | None) -> str:
    if year is None:
        return "Unknown"
    if year < 2000:
        return "Pre-2000"
    if year < 2015:
        return "2000–2014"
    return "2015–Present"


def _avg_bps(items: list[PaperExtraction]) -> BPSBreakdown | None:
    if not items:
        return None
    b = sum(e.bps_bio for e in items) / len(items)
    p = sum(e.bps_psycho for e in items) / len(items)
    s = sum(e.bps_social for e in items) / len(items)
    tot = b + p + s
    if tot <= 0:
        return None
    b_n = round(b / tot, 3)
    p_n = round(p / tot, 3)
    s_n = round(max(0.0, 1.0 - b_n - p_n), 3)
    return BPSBreakdown(bio=b_n, psycho=p_n, social=s_n)


# Broad umbrella terms that MUST NOT match a specific diagnosis in comorbidity linking (Finding #8)
_UMBRELLA_TERMS: frozenset[str] = frozenset({
    "anxiety",
    "anxiety disorder",
    "anxiety disorders",
    "any anxiety disorder",
    "other anxiety disorder",
    "other anxiety disorders",
    "bipolar",
    "bipolar disorder",
    "bipolar disorders",
    "bipolar spectrum",
    "bipolar spectrum disorder",
    "personality disorder",
    "personality disorders",
    "any personality disorder",
    "cluster b personality disorder",
    "cluster c personality disorder",
    "substance use",
    "substance use disorder",
    "substance use disorders",
    "substance abuse",
    "substance dependence",
    "substance misuse",
    "drug abuse",
    "drug dependence",
    "drug use disorder",
    "mood disorder",
    "mood disorders",
    "affective disorder",
    "affective disorders",
    "depressive disorder",
    "depressive disorders",
    "eating disorder",
    "eating disorders",
    "psychosis",
    "psychotic disorder",
    "psychotic disorders",
    "sleep disorder",
    "sleep disorders",
    "neurodevelopmental disorder",
    "neurodevelopmental disorders",
    "neurocognitive disorder",
    "neurocognitive disorders",
    "dementia",
    "trauma",
    "trauma disorder",
    "trauma related disorder",
    "somatic disorder",
    "somatoform disorder",
    "dissociative disorder",
    "dissociative disorders",
    "impulse control disorder",
    "impulse control disorders",
    "psychiatric disorder",
    "psychiatric disorders",
    "mental disorder",
    "mental disorders",
    "mental illness",
    "internalizing disorders",
    "externalizing disorders",
})

# Deliberate, unambiguous clinical shorthand -> diagnosis slug mappings
_EXPLICIT_COMORBIDITY_SHORTCUTS: dict[str, str] = {
    "depression": "major_depressive_disorder",
    "major depression": "major_depressive_disorder",
    "unipolar depression": "major_depressive_disorder",
    "clinical depression": "major_depressive_disorder",
    "mdd": "major_depressive_disorder",
    "dysthymia": "persistent_depressive_disorder",
    "chronic depression": "persistent_depressive_disorder",
    "pdd": "persistent_depressive_disorder",
    "postpartum depression": "peripartum_postpartum_depression",
    "peripartum depression": "peripartum_postpartum_depression",
    "seasonal affective disorder": "mdd_seasonal_pattern",
    "sad": "social_anxiety_disorder",
    "social anxiety": "social_anxiety_disorder",
    "social phobia": "social_anxiety_disorder",
    "generalized anxiety": "generalized_anxiety_disorder",
    "generalised anxiety": "generalized_anxiety_disorder",
    "generalised anxiety disorder": "generalized_anxiety_disorder",
    "gad": "generalized_anxiety_disorder",
    "specific phobias": "specific_phobia",
    "simple phobia": "specific_phobia",
    "ocd": "obsessive_compulsive_disorder",
    "obsessive compulsive": "obsessive_compulsive_disorder",
    "bdd": "body_dysmorphic_disorder",
    "hoarding": "hoarding_disorder",
    "ptsd": "post_traumatic_stress_disorder",
    "posttraumatic stress disorder": "post_traumatic_stress_disorder",
    "cptsd": "complex_ptsd",
    "c ptsd": "complex_ptsd",
    "complex ptsd": "complex_ptsd",
    "complex post traumatic stress disorder": "complex_ptsd",
    "complex posttraumatic stress disorder": "complex_ptsd",
    "adhd": "adhd",
    "add": "adhd",
    "attention deficit hyperactivity disorder": "adhd",
    "attention deficit disorder": "adhd",
    "autism": "autism_spectrum_disorder",
    "asd": "autism_spectrum_disorder",
    "asperger syndrome": "autism_spectrum_disorder",
    "aspergers syndrome": "autism_spectrum_disorder",
    "tourettes": "tourette_disorder",
    "tourette syndrome": "tourette_disorder",
    "tourette s syndrome": "tourette_disorder",
    "tourette s disorder": "tourette_disorder",
    "bipolar i": "bipolar_i_disorder",
    "bipolar 1": "bipolar_i_disorder",
    "bipolar 1 disorder": "bipolar_i_disorder",
    "bipolar type i": "bipolar_i_disorder",
    "bipolar ii": "bipolar_ii_disorder",
    "bipolar 2": "bipolar_ii_disorder",
    "bipolar 2 disorder": "bipolar_ii_disorder",
    "bipolar type ii": "bipolar_ii_disorder",
    "cyclothymia": "cyclothymic_disorder",
    "schizoaffective": "schizoaffective_disorder",
    "alcoholism": "alcohol_use_disorder",
    "alcohol abuse": "alcohol_use_disorder",
    "alcohol dependence": "alcohol_use_disorder",
    "aud": "alcohol_use_disorder",
    "nicotine dependence": "tobacco_nicotine_use_disorder",
    "tobacco dependence": "tobacco_nicotine_use_disorder",
    "tobacco use disorder": "tobacco_nicotine_use_disorder",
    "nicotine use disorder": "tobacco_nicotine_use_disorder",
    "cannabis abuse": "cannabis_use_disorder",
    "cannabis dependence": "cannabis_use_disorder",
    "opioid dependence": "opioid_use_disorder",
    "opioid abuse": "opioid_use_disorder",
    "oud": "opioid_use_disorder",
    "stimulant abuse": "stimulant_use_disorder",
    "stimulant dependence": "stimulant_use_disorder",
    "cocaine use disorder": "stimulant_use_disorder",
    "amphetamine use disorder": "stimulant_use_disorder",
    "pathological gambling": "gambling_disorder",
    "internet gaming disorder": "gaming_disorder",
    "bpd": "borderline_personality_disorder",
    "aspd": "antisocial_personality_disorder",
    "npd": "narcissistic_personality_disorder",
    "ocpd": "obsessive_compulsive_personality_disorder",
    "avpd": "avoidant_personality_disorder",
    "anorexia": "anorexia_nervosa",
    "bulimia": "bulimia_nervosa",
    "binge eating": "binge_eating_disorder",
    "bed": "binge_eating_disorder",
    "arfid": "arfid",
    "insomnia": "insomnia_disorder",
    "chronic insomnia": "insomnia_disorder",
    "alzheimers": "alzheimers_neurocognitive_disorder",
    "alzheimer s": "alzheimers_neurocognitive_disorder",
    "alzheimer disease": "alzheimers_neurocognitive_disorder",
    "alzheimer s disease": "alzheimers_neurocognitive_disorder",
    "alzheimers disease": "alzheimers_neurocognitive_disorder",
    "burnout": "occupational_burnout",
    "odd": "oppositional_defiant_disorder",
    "did": "dissociative_identity_disorder",
    "dpdr": "depersonalization_derealization_disorder",
    "fnd": "functional_neurological_disorder",
    "conversion disorder": "functional_neurological_disorder",
    "somatic symptom": "somatic_symptom_disorder",
    "trichotillomania": "trichotillomania",
    "hair pulling disorder": "trichotillomania",
    "excoriation": "excoriation_disorder",
    "skin picking disorder": "excoriation_disorder",
    "pmdd": "premenstrual_dysphoric_disorder",
    "dmdd": "disruptive_mood_dysregulation_disorder",
    "pgd": "prolonged_grief_disorder",
    "pda": "pathological_demand_avoidance",
    "cds": "cognitive_disengagement_syndrome",
    "sluggish cognitive tempo": "cognitive_disengagement_syndrome",
}

_LEADING_NOISE_RE = re.compile(
    r"^(?:comorbid|co[- ]occurring|concurrent|lifetime|current|other|secondary|primary|associated|history of|symptoms of)\s+",
    re.I,
)
_BRACKET_RE = re.compile(r"\s*[\(\[\{][^)\]\}]*[\)\]\}]\s*")
_NON_ALNUM_RE = re.compile(r"[^a-z0-9]+")
_COMPOUND_SPLIT_RE = re.compile(r"\s*(?:,|;|/|\+|\band\b|&)\s*", re.I)


def _norm_condition_text(text: str, *, strip_brackets: bool = False) -> str:
    s = text.strip()
    if strip_brackets:
        s = _BRACKET_RE.sub(" ", s)
    s = s.lower()
    s = _NON_ALNUM_RE.sub(" ", s).strip()
    while True:
        trimmed = _LEADING_NOISE_RE.sub("", s).strip()
        if trimmed == s:
            break
        s = trimmed
    return s


def _build_node_lookup(all_nodes: list[DiagnosisNode]) -> tuple[dict[str, DiagnosisNode], dict[str, DiagnosisNode]]:
    """Build exact normalized name/short_name/alias lookup tables for all diagnoses."""
    by_id: dict[str, DiagnosisNode] = {n.id: n for n in all_nodes}
    exact_map: dict[str, DiagnosisNode] = {}
    for n in all_nodes:
        raw_labels = [n.name, n.short_name, *n.aliases]
        for lbl in raw_labels:
            if not lbl:
                continue
            for variant in (
                _norm_condition_text(lbl, strip_brackets=False),
                _norm_condition_text(lbl, strip_brackets=True),
            ):
                if len(variant) >= 2 and variant not in _UMBRELLA_TERMS:
                    exact_map.setdefault(variant, n)
    return exact_map, by_id


def _match_single_phrase(
    phrase: str,
    exact_map: dict[str, DiagnosisNode],
    by_id: dict[str, DiagnosisNode],
    self_id: str,
) -> DiagnosisNode | None:
    """Strictly resolve a single normalized diagnosis phrase, returning None for umbrella/self/unknown terms."""
    candidates: list[str] = []
    full_norm = _norm_condition_text(phrase, strip_brackets=False)
    stripped_norm = _norm_condition_text(phrase, strip_brackets=True)
    if full_norm:
        candidates.append(full_norm)
    if stripped_norm and stripped_norm != full_norm:
        candidates.append(stripped_norm)

    # Also inspect any bracketed acronym like "Major Depressive Disorder (MDD)" ONLY if base doesn't match
    paren_acronyms = [
        _norm_condition_text(m.group(1), strip_brackets=False)
        for m in re.finditer(r"[\(\[]([^)\]]+)[\)\]]", phrase)
    ]

    for cand in candidates:
        if cand in _UMBRELLA_TERMS:
            return None
        node = exact_map.get(cand)
        if node is not None:
            return None if node.id == self_id else node
        shortcut_id = _EXPLICIT_COMORBIDITY_SHORTCUTS.get(cand)
        if shortcut_id and shortcut_id in by_id:
            return None if shortcut_id == self_id else by_id[shortcut_id]

    for acro in paren_acronyms:
        if not acro or acro in _UMBRELLA_TERMS:
            continue
        node = exact_map.get(acro)
        if node is not None:
            return None if node.id == self_id else node
        shortcut_id = _EXPLICIT_COMORBIDITY_SHORTCUTS.get(acro)
        if shortcut_id and shortcut_id in by_id:
            return None if shortcut_id == self_id else by_id[shortcut_id]

    return None


def _match_diagnosis_names(
    raw_name: str,
    all_nodes: list[DiagnosisNode],
    self_id: str,
) -> list[DiagnosisNode]:
    """Match a comorbidity mention string to zero, one, or multiple exact DiagnosisNodes.

    - Exact normalized matching on full name, short name, aliases, and explicit clinical shortcuts.
    - Never matches broad umbrella terms (e.g. 'anxiety', 'bipolar disorder', 'personality disorder').
    - Never allows a self-mention (e.g. 'Major Depressive Disorder' on MDD's page) to match a subtype.
    - Splits compound mentions like 'PTSD, panic disorder and social anxiety' and resolves each part.
    """
    text = (raw_name or "").strip()
    if len(text) < 2:
        return []

    exact_map, by_id = _build_node_lookup(all_nodes)

    # First check whole phrase directly (preserving multi-word names like "Depersonalization/Derealization Disorder")
    whole_norm = _norm_condition_text(text, strip_brackets=True)
    if whole_norm in _UMBRELLA_TERMS:
        return []
    # Check if whole phrase matches self (if so, stop immediately and do not split into sub-matches)
    if whole_norm:
        whole_exact = exact_map.get(whole_norm) or by_id.get(_EXPLICIT_COMORBIDITY_SHORTCUTS.get(whole_norm, ""))
        if whole_exact is not None:
            return [] if whole_exact.id == self_id else [whole_exact]

    direct = _match_single_phrase(text, exact_map, by_id, self_id)
    if direct is not None:
        return [direct]

    # Split compound phrases (",", ";", "/", "&", "and", "+") and match each segment independently
    parts = [p.strip() for p in _COMPOUND_SPLIT_RE.split(text) if p and p.strip()]
    if len(parts) <= 1:
        return []

    matched: list[DiagnosisNode] = []
    seen_ids: set[str] = {self_id}
    for part in parts:
        hit = _match_single_phrase(part, exact_map, by_id, self_id)
        if hit is not None and hit.id not in seen_ids:
            seen_ids.add(hit.id)
            matched.append(hit)
    return matched


def _match_diagnosis_name(raw_name: str, all_nodes: list[DiagnosisNode], self_id: str) -> DiagnosisNode | None:
    """Backwards-compatible single-match wrapper around `_match_diagnosis_names`."""
    hits = _match_diagnosis_names(raw_name, all_nodes, self_id)
    return hits[0] if hits else None


def build_verified_edges_from_updates(
    diagnosis_id: str,
    comorbidity_updates: list[dict[str, Any]],
) -> list[ComorbidityEdge]:
    """Reconstruct `ComorbidityEdge` objects from `AnalysisArtifact.comorbidity_updates`."""
    edges: list[ComorbidityEdge] = []
    for item in comorbidity_updates:
        tgt_id = str(item.get("target_id") or "").strip()
        if not tgt_id or tgt_id == diagnosis_id:
            continue
        edges.append(
            ComorbidityEdge(
                id=make_edge_id(diagnosis_id, tgt_id, RelationshipType.COMORBID_WITH.value),
                source_id=diagnosis_id,
                target_id=tgt_id,
                relationship_type=RelationshipType.COMORBID_WITH,
                likelihood_score=float(item.get("likelihood_score") or 0.55),
                odds_ratio=item.get("odds_ratio"),
                co_occurrence_pct=item.get("co_occurrence_pct"),
                directionality="bidirectional",
                description=str(item.get("description") or "Literature-extracted comorbidity.")[:260],
                evidence_source="literature_verified",
                supporting_paper_ids=list(item.get("supporting_paper_ids") or [])[:8],
            )
        )
    return edges


def compute_weird_analysis(papers: list[PaperRecord]) -> dict[str, Any]:
    """Compute first-author institutional WEIRD vs. Non-WEIRD distribution across a paper catalog."""
    weird_papers = 0
    non_weird_papers = 0
    unknown_geo_papers = 0
    region_counts: Counter[str] = Counter()
    country_counts: Counter[str] = Counter()

    for p in papers:
        if not p.author_countries:
            unknown_geo_papers += 1
            continue
        first_cc = p.author_countries[0]
        country_counts[first_cc] += 1
        region = REGION_BY_COUNTRY.get(first_cc, "Other / Multi-region")
        region_counts[region] += 1
        if first_cc in WEIRD_COUNTRIES:
            weird_papers += 1
        else:
            non_weird_papers += 1

    known_geo = weird_papers + non_weird_papers
    return {
        "weird_pct": round((weird_papers / known_geo) * 100.0, 1) if known_geo else 0.0,
        "non_weird_pct": round((non_weird_papers / known_geo) * 100.0, 1) if known_geo else 0.0,
        "unknown_geo_count": unknown_geo_papers,
        "known_geo_count": known_geo,
        "by_region": dict(region_counts.most_common()),
        "top_countries": [{"country": cc, "count": cnt} for cc, cnt in country_counts.most_common(10)],
    }


def compute_extraction_scores(
    node: DiagnosisNode,
    extractions: list[PaperExtraction],
) -> tuple[float | None, float | None]:
    """Compute deterministic Validity & Controversy indices (0..100), returning (None, None) when unextracted."""
    if not extractions:
        return None, None
    stance_weights = {"supportive": 85.0, "mixed_critical": 52.0, "skeptical": 18.0}
    addressed = [stance_weights[e.validity_stance] for e in extractions if e.validity_stance in stance_weights]
    raw_validity = statistics.mean(addressed) if addressed else 55.0
    if node.status.value == "historical":
        raw_validity = min(raw_validity, 35.0)
    validity_index = round(max(5.0, min(95.0, raw_validity)), 1)

    contested_share = sum(
        1
        for e in extractions
        if e.epistemic_tier.value in ("active_debate", "heterodox_minority", "fringe_or_discredited")
        or e.validity_stance in ("mixed_critical", "skeptical")
        or len(e.controversy_themes) >= 2
    ) / len(extractions)
    fringe_bonus = min(15.0, sum(len(e.fringe_or_heterodox_theories) for e in extractions) * 1.5)
    controversy_index = round(max(10.0, min(95.0, contested_share * 85.0 + fringe_bonus)), 1)
    return validity_index, controversy_index


def compute_comorbidity_edges(
    diagnosis_id: str,
    extractions: list[PaperExtraction],
    all_nodes: list[DiagnosisNode],
) -> tuple[list[ComorbidityEdge], list[dict[str, Any]]]:
    """Derive strictly matched literature-verified comorbidity edges & summary rows from extractions."""
    if not extractions:
        return [], []
    grouped: dict[str, dict[str, Any]] = {}
    for ext in extractions:
        for cm in ext.comorbidity_mentions:
            matched_nodes = _match_diagnosis_names(cm.condition_name, all_nodes, diagnosis_id)
            if not matched_nodes:
                continue
            is_single = len(matched_nodes) == 1
            for matched in matched_nodes:
                bucket = grouped.setdefault(
                    matched.id,
                    {
                        "target_id": matched.id,
                        "target_name": matched.name,
                        "odds_ratios": [],
                        "co_pcts": [],
                        "paper_ids": [],
                        "notes": [],
                    },
                )
                if is_single and cm.odds_ratio and cm.odds_ratio > 0:
                    bucket["odds_ratios"].append(cm.odds_ratio)
                if is_single and cm.co_occurrence_pct and 0 < cm.co_occurrence_pct <= 100:
                    bucket["co_pcts"].append(cm.co_occurrence_pct)
                if ext.paper_id not in bucket["paper_ids"]:
                    bucket["paper_ids"].append(ext.paper_id)
                if cm.note:
                    bucket["notes"].append(cm.note)

    edges: list[ComorbidityEdge] = []
    updates: list[dict[str, Any]] = []
    for tgt_id, info in grouped.items():
        med_or = round(statistics.median(info["odds_ratios"]), 2) if info["odds_ratios"] else None
        med_pct = round(statistics.median(info["co_pcts"]), 1) if info["co_pcts"] else None
        if med_or is not None:
            likelihood = round(min(0.95, max(0.35, 0.35 + 0.25 * math.log1p(med_or))), 2)
        elif med_pct is not None:
            likelihood = round(min(0.95, max(0.35, 0.35 + (med_pct / 100.0) * 0.6)), 2)
        else:
            likelihood = round(min(0.85, 0.48 + 0.08 * len(info["paper_ids"])), 2)

        desc = info["notes"][0][:260] if info["notes"] else "Literature-extracted comorbidity."
        edges.append(
            ComorbidityEdge(
                id=make_edge_id(diagnosis_id, tgt_id, RelationshipType.COMORBID_WITH.value),
                source_id=diagnosis_id,
                target_id=tgt_id,
                relationship_type=RelationshipType.COMORBID_WITH,
                likelihood_score=likelihood,
                odds_ratio=med_or,
                co_occurrence_pct=med_pct,
                directionality="bidirectional",
                description=desc,
                evidence_source="literature_verified",
                supporting_paper_ids=info["paper_ids"][:8],
            )
        )
        updates.append(
            {
                "target_id": tgt_id,
                "target_name": info["target_name"],
                "odds_ratio": med_or,
                "co_occurrence_pct": med_pct,
                "likelihood_score": likelihood,
                "supporting_paper_count": len(info["paper_ids"]),
                "supporting_paper_ids": info["paper_ids"][:8],
                "description": desc,
            }
        )
    return edges, updates


async def compute_bibliometric_analysis(
    *,
    node: DiagnosisNode,
    run_id: str,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    global_year_histogram: dict[int, int] | None = None,
    db: AtlasDB | None = None,
    openalex: OpenAlexClient | None = None,
    epmc: Any = None,
    is_audited: bool = False,
    persist_edges: bool = True,
    emit: Callable[[str, dict[str, Any]], None] | None = None,
) -> AnalysisArtifact:
    """Compute all deterministic bibliometric, interdisciplinary, WEIRD, Research Depth, and comorbidity analytics."""
    if emit:
        emit("analysis", {"message": "Computing bibliometrics, citation matrix, and WEIRD distribution..."})

    paper_by_id = {p.id: p for p in papers}
    ext_by_id = {e.paper_id: e for e in extractions}

    def _matrix_symmetric_discipline(paper: PaperRecord) -> str:
        """Classify a catalog paper symmetrically without abstract or retrieval-track hints (Finding #5)."""
        sym_disc, _ = reclassify_paper_record(
            paper,
            include_abstract=False,
            allow_unclassified=True,
            use_track_hint=False,
        )
        return sym_disc

    # Seed internal paper lookup with the SAME symmetric classifier used for citing papers & external refs
    oa_to_disc: dict[str, str] = {}
    sym_disc_by_pid: dict[str, str] = {}
    for p in papers:
        sym_d = _matrix_symmetric_discipline(p)
        sym_disc_by_pid[p.id] = sym_d
        if p.openalex_id:
            oa_to_disc[p.openalex_id] = sym_d
        if p.pmid:
            oa_to_disc[f"PMID:{p.pmid}"] = sym_d

    # 1. Corpus summary stats
    years = [p.year for p in papers if p.year]
    citations = [p.citation_count for p in papers]
    samples = [e.sample_size for e in extractions if e.sample_size and e.sample_size > 0]
    full_text_count = sum(1 for p in papers if p.text_depth == "full_text")
    abstract_only_count = sum(1 for p in papers if p.text_depth == "abstract_only")
    metadata_only_count = sum(1 for p in papers if p.text_depth not in ("full_text", "abstract_only"))
    extracted_full_text_count = sum(
        1 for e in extractions if paper_by_id.get(e.paper_id) and paper_by_id[e.paper_id].text_depth == "full_text"
    )

    corpus_stats: dict[str, Any] = {
        "total_papers": len(papers),
        "extracted_papers": len(extractions),
        "extracted_full_text_count": extracted_full_text_count,
        "full_text_count": full_text_count,
        "abstract_only_count": abstract_only_count,
        "metadata_only_count": metadata_only_count,
        "full_text_pct": round((full_text_count / len(papers)) * 100, 1) if papers else 0.0,
        "total_citations": sum(citations),
        "median_citations": round(statistics.median(citations), 1) if citations else 0.0,
        "median_sample_size": int(statistics.median(samples)) if samples else None,
        "empirical_with_sample_n": len(samples),
        "year_min": min(years) if years else None,
        "year_max": max(years) if years else None,
    }

    # 2. Multi-decade publication trajectory (OpenAlex/PubMed global + catalog discipline split)
    decade_order = ["Pre-1970", "1970s", "1980s", "1990s", "2000s", "2010s", "2020s"]
    global_by_dec: Counter[str] = Counter()
    for yr, cnt in (global_year_histogram or {}).items():
        global_by_dec[_decade_label(yr)] += cnt

    cat_by_dec_disc: dict[str, Counter[str]] = defaultdict(Counter)
    for p in papers:
        if p.year:
            cat_by_dec_disc[_decade_label(p.year)][p.primary_discipline] += 1

    publication_timeline: list[DecadePoint] = []
    for dec in decade_order:
        tot = global_by_dec.get(dec, sum(cat_by_dec_disc[dec].values()))
        if tot > 0 or cat_by_dec_disc[dec]:
            publication_timeline.append(
                DecadePoint(
                    decade=dec,
                    total=tot,
                    by_discipline=dict(cat_by_dec_disc[dec]),
                )
            )
    has_global_timeline = (len(global_by_dec) >= 3) or (len(publication_timeline) >= 4)

    # 3. Granular Discipline (17) & Broad Epistemic Approach (4) distributions
    disc_order = [d.value for d in Discipline]
    approach_order = [a.value for a in EpistemicApproach]
    discipline_counts = {d: 0 for d in disc_order}
    approach_counts = {a: 0 for a in approach_order}
    for p in papers:
        discipline_counts[p.primary_discipline] = discipline_counts.get(p.primary_discipline, 0) + 1
        app = get_discipline_approach(p.primary_discipline)
        approach_counts[app] = approach_counts.get(app, 0) + 1

    # 4. Empirical Cross-Discipline Citation Matrix (stratified round-robin across all 17 disciplines)
    oa_refs_by_disc: dict[str, list[str]] = defaultdict(list)
    pmid_refs_by_disc: dict[str, list[str]] = defaultdict(list)
    for p in papers:
        for ref_id in p.referenced_work_ids[:15]:
            if ref_id in oa_to_disc:
                continue
            if ref_id.startswith("PMID:"):
                pmid_refs_by_disc[p.primary_discipline].append(ref_id)
            else:
                oa_refs_by_disc[p.primary_discipline].append(ref_id)

    def _round_robin_ids(buckets: dict[str, list[str]], cap: int) -> list[str]:
        out: list[str] = []
        seen: set[str] = set()
        queues = [list(buckets.get(d, [])) for d in disc_order if buckets.get(d)]
        idx = 0
        while queues and len(out) < cap:
            q = queues[idx % len(queues)]
            if not q:
                queues.pop(idx % len(queues))
                continue
            val = q.pop(0)
            if val not in seen:
                seen.add(val)
                out.append(val)
            idx += 1
        return out

    oa_ref_ids = _round_robin_ids(oa_refs_by_disc, 650)
    pmid_ref_ids = _round_robin_ids(pmid_refs_by_disc, 180)

    if openalex is not None and oa_ref_ids:
        if emit:
            emit(
                "analysis",
                {
                    "message": f"Resolving {len(oa_ref_ids)} OpenAlex cited references across all 17 disciplines..."
                },
            )
        resolved = await openalex.resolve_work_disciplines(oa_ref_ids, max_ids=650)
        oa_to_disc.update(resolved)

    if epmc is not None and pmid_ref_ids and hasattr(epmc, "resolve_pmid_disciplines"):
        if emit:
            emit(
                "analysis",
                {
                    "message": f"Resolving {len(pmid_ref_ids)} PubMed cited references for empirical cross-discipline matrix..."
                },
            )
        resolved_pmids = await epmc.resolve_pmid_disciplines(pmid_ref_ids, max_ids=180)
        oa_to_disc.update(resolved_pmids)

    # Zero-cap Europe PMC /references enrichment whenever OpenAlex resolved fewer than 450 edges
    pre_resolved = sum(
        1 for p in papers for rid in p.referenced_work_ids if rid in oa_to_disc
    )
    if pre_resolved < 450 and epmc is not None and hasattr(epmc, "resolve_epmc_references_for_papers"):
        if emit:
            emit(
                "analysis",
                {"message": "Enriching cross-discipline citation matrix via Europe PMC reference lists..."},
            )
        epmc_disc_map = await epmc.resolve_epmc_references_for_papers(
            papers, max_papers=48, refs_per_paper=30
        )
        oa_to_disc.update(epmc_disc_map)

    disc_idx = {d: i for i, d in enumerate(disc_order)}
    n_disc = len(disc_order)
    raw_mat = [[0 for _ in range(n_disc)] for _ in range(n_disc)]
    app_idx = {a: i for i, a in enumerate(approach_order)}
    n_app = len(approach_order)
    app_raw_mat = [[0 for _ in range(n_app)] for _ in range(n_app)]
    resolved_edges = 0
    unclassified_edges = 0

    for p in papers:
        src_disc = sym_disc_by_pid.get(p.id, "unclassified")
        src_i = disc_idx.get(src_disc)
        for ref_id in p.referenced_work_ids:
            if (p.openalex_id and ref_id == p.openalex_id) or (p.pmid and ref_id == f"PMID:{p.pmid}"):
                continue
            tgt_disc = oa_to_disc.get(ref_id)
            if not tgt_disc:
                continue
            if src_i is None or tgt_disc not in disc_idx:
                unclassified_edges += 1
                continue
            raw_mat[src_i][disc_idx[tgt_disc]] += 1
            src_app = get_discipline_approach(src_disc)
            tgt_app = get_discipline_approach(tgt_disc)
            if src_app in app_idx and tgt_app in app_idx:
                app_raw_mat[app_idx[src_app]][app_idx[tgt_app]] += 1
            resolved_edges += 1

    corpus_stats["unclassified_reference_edges"] = unclassified_edges

    # Fallback co-discipline proxy ONLY if zero reference links resolved
    matrix_note = (
        "Symmetric 17-discipline / 4-approach unclassified-aware citation proportions computed without search-track hints; "
        f"{unclassified_edges} unclassified reference edges excluded."
    )
    app_note = (
        "Symmetric 4-approach epistemic citation proportions rolled up from 17 granular disciplines; "
        f"{unclassified_edges} unclassified reference edges excluded."
    )
    if resolved_edges == 0 and extractions:
        matrix_note = (
            "Computed from paper primary-to-secondary disciplinary co-assignment "
            "(no OpenAlex reference links resolved in this run)."
        )
        app_note = (
            "4-approach co-assignment fallback (no OpenAlex/Europe PMC reference links resolved in this run)."
        )
        for ext in extractions:
            src_i = disc_idx.get(ext.primary_discipline)
            if src_i is None:
                continue
            src_app = get_discipline_approach(ext.primary_discipline)
            raw_mat[src_i][src_i] += 1
            if src_app in app_idx:
                app_raw_mat[app_idx[src_app]][app_idx[src_app]] += 1
            for sec in ext.secondary_disciplines:
                if sec in disc_idx:
                    raw_mat[src_i][disc_idx[sec]] += 1
                    sec_app = get_discipline_approach(sec)
                    if src_app in app_idx and sec_app in app_idx:
                        app_raw_mat[app_idx[src_app]][app_idx[sec_app]] += 1
                    resolved_edges += 1

    citation_matrix = _build_citation_matrix(
        disc_order, raw_mat, resolved_edges, matrix_note, bridge_limit=8
    )
    approach_matrix = _build_citation_matrix(
        approach_order, app_raw_mat, resolved_edges, app_note, bridge_limit=8
    )
    cross_index = citation_matrix.cross_discipline_index

    # 5. Biopsychosocial breakdown (overall, by granular discipline, by broad approach, by era) + BPS Framing Divergence
    bps_overall = _avg_bps(extractions)
    by_disc_groups: dict[str, list[PaperExtraction]] = defaultdict(list)
    by_app_groups: dict[str, list[PaperExtraction]] = defaultdict(list)
    by_era_groups: dict[str, list[PaperExtraction]] = defaultdict(list)
    for ext in extractions:
        by_disc_groups[ext.primary_discipline].append(ext)
        by_app_groups[get_discipline_approach(ext.primary_discipline)].append(ext)
        p = paper_by_id.get(ext.paper_id)
        by_era_groups[_era_label(p.year if p else None)].append(ext)

    bps_by_discipline: dict[str, BPSBreakdown] = {}
    for d, items in by_disc_groups.items():
        avg_d = _avg_bps(items)
        if avg_d is not None:
            bps_by_discipline[d] = avg_d

    bps_by_approach: dict[str, BPSBreakdown] = {}
    for a in approach_order:
        items = by_app_groups.get(a)
        if items:
            avg_a = _avg_bps(items)
            if avg_a is not None:
                bps_by_approach[a] = avg_a

    bps_by_era: dict[str, BPSBreakdown] = {}
    for era in ("Pre-2000", "2000–2014", "2015–Present"):
        if by_era_groups.get(era):
            avg_e = _avg_bps(by_era_groups[era])
            if avg_e is not None:
                bps_by_era[era] = avg_e

    if len(bps_by_discipline) >= 2:
        bio_sd = statistics.pstdev([v.bio for v in bps_by_discipline.values()])
        psy_sd = statistics.pstdev([v.psycho for v in bps_by_discipline.values()])
        soc_sd = statistics.pstdev([v.social for v in bps_by_discipline.values()])
        mean_sd = (bio_sd + psy_sd + soc_sd) / 3.0
        # Normalize theoretical max (~0.33 average SD across simplex) onto 0..100 scale
        corpus_stats["bps_framing_divergence"] = round(min(100.0, mean_sd * 300.0), 1)
    else:
        corpus_stats["bps_framing_divergence"] = 0.0

    # 6. Evidence pyramid (across ALL scanned papers using deep extraction design where available) & epistemic tiers
    pyramid_counter: Counter[str] = Counter()
    for p in papers:
        ext = ext_by_id.get(p.id)
        if ext is not None:
            design = canonical_study_design(ext.study_design)
        else:
            design = canonical_study_design(p.study_type_hint or "review_or_commentary")
        p.canonical_design = design
        pyramid_counter[design] += 1
    evidence_pyramid = dict(pyramid_counter)

    if extractions:
        epistemic_distribution = dict(Counter(e.epistemic_tier.value for e in extractions))
        corpus_stats["extracted_evidence_pyramid"] = dict(
            Counter(canonical_study_design(e.study_design) for e in extractions)
        )
    else:
        epistemic_distribution = {}

    # 7. Geographic / WEIRD bias analysis
    weird_analysis = compute_weird_analysis(papers)

    # 8. Deterministic Validity Index & Controversy Index (0..100; None when no papers extracted — Finding #7)
    validity_index, controversy_index = compute_extraction_scores(node, extractions)

    # 9. Transparent Research Depth Score (0..100)
    research_depth = compute_research_depth(
        papers_scanned=len(papers),
        papers_deep_extracted=len(extractions),
        full_text_count=full_text_count,
        discipline_counts=discipline_counts,
        resolved_reference_edges=resolved_edges,
        has_global_timeline=has_global_timeline,
        is_audited=is_audited,
    )

    # 10. Literature-backed comorbidity updates (strict exact + compound matcher; persisted only if persist_edges=True)
    comorbidity_updates: list[dict[str, Any]] = []
    if db is not None and extractions:
        edges_to_upsert, comorbidity_updates = compute_comorbidity_edges(
            node.id, extractions, db.list_diagnoses()
        )
        if persist_edges and edges_to_upsert:
            db.upsert_edges_bulk(edges_to_upsert)
            db.recompute_graph_metrics()

    if emit:
        emit(
            "analysis",
            {
                "cross_discipline_index": cross_index,
                "approach_cohesion_index": approach_matrix.cross_discipline_index,
                "weird_pct": weird_analysis["weird_pct"],
                "validity_index": validity_index,
                "controversy_index": controversy_index,
                "research_depth_score": research_depth.score,
                "research_depth_tier": research_depth.tier,
                "comorbidity_updates": len(comorbidity_updates),
                "message": (
                    f"Bibliometric analysis complete: Research Depth {research_depth.score}/100 ({research_depth.tier}), "
                    f"cohesion {cross_index}/100 (approach {approach_matrix.cross_discipline_index}/100), "
                    f"WEIRD {weird_analysis['weird_pct']}%, {len(comorbidity_updates)} verified comorbidity links."
                ),
            },
        )

    return AnalysisArtifact(
        diagnosis_id=node.id,
        run_id=run_id,
        corpus_stats=corpus_stats,
        publication_timeline=publication_timeline,
        discipline_counts=discipline_counts,
        approach_counts=approach_counts,
        citation_matrix=citation_matrix,
        approach_matrix=approach_matrix,
        bps_overall=bps_overall,
        bps_by_discipline=bps_by_discipline,
        bps_by_approach=bps_by_approach,
        bps_by_era=bps_by_era,
        evidence_pyramid=evidence_pyramid,
        weird_analysis=weird_analysis,
        epistemic_distribution=epistemic_distribution,
        validity_index=validity_index,
        controversy_index=controversy_index,
        research_depth=research_depth,
        comorbidity_updates=comorbidity_updates,
    )
