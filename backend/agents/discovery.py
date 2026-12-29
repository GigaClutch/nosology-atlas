"""Agent 2: Stratified Literature Discovery & Cataloging Agent.

Executes a 6-track cross-disciplinary search across OpenAlex, NCBI PubMed / PMC E-utilities,
Europe PMC, and Stanford Encyclopedia of Philosophy (SEP) so that biomedical literature never
crowds out psychology, sociology/anthropology, philosophy of psychiatry, lived-experience
research, or heterodox/fringe theories.
"""

from __future__ import annotations

import asyncio
import hashlib
import re
from typing import Any, Callable

from pydantic import BaseModel, Field

from backend.config import settings
from backend.llm.gateway import CostTracker, LLMGateway
from backend.models import DiagnosisNode, PaperRecord, ResearchDepth
from backend.sources.openalex import (
    OpenAlexClient,
    classify_openalex_discipline,
    extract_author_countries,
    normalize_doi,
    reconstruct_abstract,
    short_openalex_id,
)
from backend.sources.pubmed import EuropePMCClient
from backend.sources.sep import fetch_sep_philosophy_sources


class QueryExpansion(BaseModel):
    heterodox_and_fringe_terms: list[str] = Field(default_factory=list)
    historical_terms: list[str] = Field(default_factory=list)
    philosophical_terms: list[str] = Field(default_factory=list)


_STATUS_PAREN_RE = re.compile(
    r"historical|declassification|former|culture-linked|dsm-i|dsm-ii", re.IGNORECASE
)
_SHORT_KEEP_ALIASES = {"ADHD", "PTSD", "ARFID", "OCD"}
_SINGLE_WORD_PARENS_KEEP = {
    "dysthymia",
    "trichotillomania",
    "dermatillomania",
    "misophonia",
    "orthorexia",
}


def _build_search_terms(node: DiagnosisNode) -> tuple[str, str, str]:
    """Return `(primary_term, oa_term_clause, pm_term_clause)` handling slashes, parentheticals, and aliases."""
    if node.id == "homosexuality_dsm_historical":
        oa_clause = '("homosexuality" "DSM") OR ("homosexuality" "declassification") OR "ego-dystonic homosexuality"'
        pm_clause = '(("homosexuality"[Title/Abstract] AND ("DSM"[Title/Abstract] OR "psychiatry"[Title/Abstract] OR "declassification"[Title/Abstract])) OR "ego-dystonic homosexuality"[Title/Abstract])'
        return "ego-dystonic homosexuality", oa_clause, pm_clause

    terms: list[str] = []

    def add_term(candidate: str) -> None:
        cleaned = re.sub(r"\s+", " ", candidate).strip(" \"'")
        if not cleaned or len(cleaned) < 3:
            return
        if cleaned.lower() not in {t.lower() for t in terms}:
            terms.append(cleaned)

    # 1. Extract meaningful parenthetical synonyms (e.g. Alzheimer's Disease, Sluggish Cognitive Tempo, Dysthymia)
    parens = re.findall(r"\(([^)]+)\)", node.name)
    meaningful_parens: list[str] = []
    for p in parens:
        p_clean = p.strip()
        if _STATUS_PAREN_RE.search(p_clean):
            continue
        if len(p_clean.split()) >= 2 or p_clean.lower() in _SINGLE_WORD_PARENS_KEEP:
            meaningful_parens.append(p_clean)

    # 2. Strip parentheticals and handle " / " compound names
    base = re.sub(r"\s*\([^)]*\)", "", node.name)
    base = re.sub(r"\s+", " ", base).strip()

    # For Alzheimer's, lead with "Alzheimer's Disease" because "Major Neurocognitive Disorder" only dates to DSM-5 (2013)
    if node.id == "alzheimers_neurocognitive_disorder":
        add_term("Alzheimer's Disease")

    if " / " in base:
        parts = [part.strip() for part in base.split(" / ") if part.strip()]
        # Multi-word segments are complete clinical names (e.g. "Gender Dysphoria", "Gender Incongruence", "Shell Shock")
        for part in parts:
            if len(part.split()) >= 2:
                add_term(part)
        # Pull clean aliases to complete modifier-split names (e.g. "Tobacco Use Disorder", "Postpartum Depression")
        for alias in node.aliases:
            a_clean = re.sub(r"\s*\([^)]*\)", "", alias).strip()
            if len(a_clean) >= 6 or a_clean.upper() in _SHORT_KEEP_ALIASES:
                add_term(a_clean)
    else:
        add_term(base)

    for mp in meaningful_parens:
        add_term(mp)

    # 3. Fold in up to 1–2 high-signal aliases (avoiding ambiguous short acronyms like SAD, PDA, SCT, ODD)
    for alias in node.aliases:
        if len(terms) >= 3:
            break
        a_clean = re.sub(r"\s*\([^)]*\)", "", alias).strip()
        if not a_clean:
            continue
        if a_clean.upper() in _SHORT_KEEP_ALIASES or (len(a_clean) >= 6 and " " in a_clean):
            add_term(a_clean)
        elif a_clean.lower() in _SINGLE_WORD_PARENS_KEEP:
            add_term(a_clean)

    terms = terms[:3] or [node.short_name]
    primary_term = terms[0]
    if len(terms) == 1:
        oa_clause = f'"{terms[0]}"'
        pm_clause = f'"{terms[0]}"[Title/Abstract]'
    else:
        oa_clause = "(" + " OR ".join(f'"{t}"' for t in terms) + ")"
        pm_clause = "(" + " OR ".join(f'"{t}"[Title/Abstract]' for t in terms) + ")"
    return primary_term, oa_clause, pm_clause


def _clean_search_name(node: DiagnosisNode) -> str:
    """Return the primary canonical search phrase for a diagnosis."""
    primary_term, _, _ = _build_search_terms(node)
    return primary_term


def _normalize_title_key(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", title.lower())[:90]


def _make_paper_id(doi: str, openalex_id: str, pmid: str, title: str) -> str:
    seed = doi or openalex_id or pmid or _normalize_title_key(title)
    digest = hashlib.sha256(seed.encode("utf-8")).hexdigest()[:10]
    return f"P-{digest.upper()}"


def _guess_study_type(title: str, abstract: str, pub_types: list[str] | None = None) -> str:
    blob = f"{title} {abstract[:500]} {' '.join(pub_types or [])}".lower()
    if "meta-analysis" in blob or "meta analysis" in blob or "umbrella review" in blob:
        return "meta_analysis"
    if "systematic review" in blob or "cochrane" in blob:
        return "systematic_review"
    if "randomized controlled" in blob or "randomised controlled" in blob or "rct" in blob:
        return "rct"
    if "genome-wide" in blob or "gwas" in blob or "polygenic" in blob or "mendelian randomization" in blob:
        return "genetics_gwas"
    if "fmri" in blob or "neuroimaging" in blob or "structural mri" in blob or "pet imaging" in blob:
        return "neuroimaging"
    if "longitudinal" in blob or "cohort" in blob or "national comorbidity" in blob or "epidemiolog" in blob:
        return "epidemiological_cohort"
    if "qualitative" in blob or "ethnograph" in blob or "interview" in blob or "lived experience" in blob:
        return "qualitative"
    if "philosophy" in blob or "conceptual" in blob or "natural kind" in blob or "epistemolog" in blob:
        return "philosophical_conceptual"
    if "history" in blob or "historical" in blob or "genealogy" in blob:
        return "historical"
    return "review_or_commentary"


async def _expand_queries_if_possible(
    node: DiagnosisNode,
    llm: LLMGateway | None,
    tracker: CostTracker | None,
) -> QueryExpansion:
    if llm is None:
        return QueryExpansion()
    try:
        prompt = (
            f"Condition: {node.name} (status: {node.status.value}, aliases: {node.aliases})\n"
            f"Summary: {node.short_summary}\n\n"
            "Generate concise academic search keyword phrases (2-4 words each) for retrieving "
            "diverse scholarly literature on this condition:\n"
            "- heterodox_and_fringe_terms: 3 notable contested, heterodox, critical, or fringe theories "
            "associated with this condition\n"
            "- historical_terms: 2 key historical names or turning points\n"
            "- philosophical_terms: 2 philosophy of psychiatry or nosology debate terms\n"
            "Return JSON matching {heterodox_and_fringe_terms, historical_terms, philosophical_terms}."
        )
        expansion, _ = await llm.complete_json(
            system="You are Agent 2 (Literature Discovery Planner). Return crisp academic search phrases.",
            prompt=prompt,
            schema=QueryExpansion,
            role="fast",
            stage="agent2_query_expansion",
            max_tokens=500,
            prompt_version="qexp-v1",
            tracker=tracker,
        )
        return expansion
    except Exception:
        return QueryExpansion()


def _extract_relevance_tokens(node: DiagnosisNode) -> list[str]:
    """Build lowercase substring match tokens used to verify fallback loose-search hits."""
    primary, _, _ = _build_search_terms(node)
    raw_terms = [primary, node.short_name] + list(node.aliases)
    tokens: list[str] = []
    seen: set[str] = set()
    for t in raw_terms:
        cleaned = re.sub(r"\s*\([^)]*\)", "", t).strip().lower()
        cleaned = re.sub(r"\s+", " ", cleaned)
        if not cleaned or len(cleaned) < 4:
            continue
        if cleaned not in seen:
            seen.add(cleaned)
            tokens.append(cleaned)
        # Also include distinctive single-word stems (>= 6 chars, excluding generic words)
        generic = {
            "disorder", "syndrome", "disease", "mental", "psychiatric", "clinical",
            "chronic", "acute", "primary", "major", "minor", "persistent", "specific",
            "generalized", "social", "cognitive", "behavioral", "behavioural",
            "substance", "personality", "neurocognitive", "developmental", "historical",
            "construct", "spectrum", "problematic", "excessive", "pathological",
            "adjustment", "impulse", "control", "feeding", "eating", "sleep", "wake",
        }
        for w in re.findall(r"[a-z]{6,}", cleaned):
            if w not in generic and w not in seen:
                seen.add(w)
                tokens.append(w)
    return tokens[:12]


def _is_relevant_candidate(title: str, abstract: str, tokens: list[str]) -> bool:
    if not tokens:
        return True
    blob = f"{title} {abstract}".lower()
    return any(tok in blob for tok in tokens)


def _trim_abstract(abstract: str, max_len: int = 1200) -> str:
    txt = re.sub(r"\s+", " ", (abstract or "")).strip()
    if len(txt) <= max_len:
        return txt
    cut = txt[:max_len].rsplit(" ", 1)[0].rstrip(" ,;:")
    return cut + "…"


def select_stratified_core_papers(
    papers: list[PaperRecord],
    *,
    target: int = 44,
    priority_ids: set[str] | None = None,
    node: DiagnosisNode | None = None,
) -> list[PaperRecord]:
    """Select the highest-signal 40–48 primary papers stratified across all 17 disciplines (4 broad approaches) for deep extraction.

    Enforces Agent 2.5 primary relevance triage:
    - Excludes `peripheral_off_topic` works (generic methods, unrelated SEP entries, veterinary serology).
    - Caps `comorbidity_interface` (max 4), `manifestation_subtopic` (max 2), and `background_conceptual` (max 1)
      so primary foundational literature on the target diagnosis always anchors the core corpus.
    """
    from backend.agents.relevance import score_corpus_relevance

    if node is not None and any(p.relevance_score == 0.0 and not p.relevance_reason for p in papers):
        score_corpus_relevance(papers, node)

    priority_ids = priority_ids or set()
    # Filter out off-topic noise unless explicitly pinned by an existing audited citation
    eligible = [
        p
        for p in papers
        if (p.id in priority_ids) or (p.relevance_tier != "peripheral_off_topic")
    ]
    if not eligible:
        eligible = list(papers)
    if len(eligible) <= target:
        return list(eligible)

    tier_bonus_map = {
        "core_primary": 140.0,
        "comorbidity_interface": 42.0,
        "background_conceptual": 38.0,
        "manifestation_subtopic": 28.0,
        "peripheral_off_topic": -100.0,
    }
    tier_caps: dict[str, int] = {
        "comorbidity_interface": 4,
        "manifestation_subtopic": 2,
        "background_conceptual": 1,
        "peripheral_off_topic": 0,
    }

    def core_score(p: PaperRecord) -> float:
        score = 0.0
        if p.id in priority_ids:
            score += 220.0
        score += tier_bonus_map.get(p.relevance_tier, 0.0)
        score += (p.relevance_score or 75.0) * 0.9
        if p.text_depth == "full_text":
            score += 24.0
        elif len(p.abstract) >= 200:
            score += 18.0
        elif len(p.abstract) >= 80:
            score += 8.0
        score += min(32.0, (max(0, p.citation_count) ** 0.42) * 1.7)
        if (p.year or 0) >= 2020:
            score += 10.0
        elif (p.year or 0) >= 2014:
            score += 5.0
        if p.study_type_hint in ("meta_analysis", "systematic_review", "philosophical_conceptual", "qualitative"):
            score += 10.0
        if p.referenced_work_ids:
            score += 4.0
        return score

    selected: list[PaperRecord] = []
    selected_ids: set[str] = set()
    tier_counts: dict[str, int] = {}

    def can_add(p: PaperRecord, relax_caps: bool = False) -> bool:
        if p.id in selected_ids:
            return False
        if p.id in priority_ids:
            return True
        if p.relevance_tier == "peripheral_off_topic":
            return False
        if not relax_caps and p.relevance_tier in tier_caps:
            if tier_counts.get(p.relevance_tier, 0) >= tier_caps[p.relevance_tier]:
                return False
        return True

    def add(p: PaperRecord, relax_caps: bool = False) -> bool:
        if not can_add(p, relax_caps=relax_caps):
            return False
        selected_ids.add(p.id)
        selected.append(p)
        tier_counts[p.relevance_tier] = tier_counts.get(p.relevance_tier, 0) + 1
        return True

    # 1. Keep any priority_ids from already-audited hubs first
    for p in sorted(eligible, key=core_score, reverse=True):
        if len(selected) >= target:
            break
        if p.id in priority_ids:
            add(p)

    # 2. Stratified quota: rotate fairly across all 17 disciplines balanced across the 4 broad approaches
    by_disc: dict[str, list[PaperRecord]] = {}
    for p in eligible:
        by_disc.setdefault(p.primary_discipline, []).append(p)
    for d_list in by_disc.values():
        d_list.sort(key=core_score, reverse=True)

    disc_priority = [
        # Round-robin across Philosophical -> Social -> Psychological -> Biological so outside views are never drowned out
        "philosophy_of_psychiatry",
        "sociology",
        "clinical_psychology",
        "psychiatry",
        "phenomenology",
        "anthropology",
        "cognitive_psychology",
        "neuroscience",
        "critical_psychiatry",
        "history_of_psychiatry",
        "developmental_psychology",
        "genetics",
        "lived_experience",
        "epidemiology",
        "psychopharmacology",
        "bioethics_law",
        "public_health",
    ]
    for _round_idx in range(4):
        for disc in disc_priority:
            if len(selected) >= target:
                break
            d_list = by_disc.get(disc) or []
            for cand in d_list:
                if add(cand):
                    break

    # 3. Fill remaining slots with highest-scoring core_primary papers first, then relaxed caps if corpus is small
    for relax in (False, True):
        if len(selected) >= target:
            break
        for p in sorted(eligible, key=core_score, reverse=True):
            if len(selected) >= target:
                break
            add(p, relax_caps=relax)

    return selected[:target]


async def discover_literature(
    *,
    node: DiagnosisNode,
    run_id: str,
    depth: ResearchDepth = ResearchDepth.STANDARD,
    deep_survey: bool = False,
    openalex: OpenAlexClient | None = None,
    epmc: EuropePMCClient | None = None,
    llm: LLMGateway | None = None,
    tracker: CostTracker | None = None,
    emit: Callable[[str, dict[str, Any]], None] | None = None,
    include_sep: bool = True,
) -> tuple[list[PaperRecord], dict[int, int]]:
    """Run stratified cross-disciplinary literature discovery across OpenAlex, NCBI PubMed/PMC, and SEP.

    When `deep_survey=True` (or `depth == ResearchDepth.SURVEY`), executes a high-precision
    7-track + broad landmark/recent sweep via OpenAlex `title_and_abstract.search` targeting
    220–320 verified works per diagnosis while keeping full-text OA retrieval polite and fast.
    """
    oa = openalex or OpenAlexClient()
    pm = epmc or EuropePMCClient()

    is_survey = deep_survey or (depth == ResearchDepth.SURVEY)
    term, oa_term, pm_term = _build_search_terms(node)
    relevance_tokens = _extract_relevance_tokens(node)

    if is_survey:
        target_total = 280
        per_track_quota = 38
        oa_per_page = 45
        pm_retmax = 15
        max_full_texts = 18
    elif depth == ResearchDepth.DEEP:
        target_total = 84
        per_track_quota = 14
        oa_per_page = 22
        pm_retmax = 16
        max_full_texts = 24
    else:
        target_total = 42
        per_track_quota = 7
        oa_per_page = 14
        pm_retmax = 10
        max_full_texts = 12

    if emit:
        mode_lbl = "deep multi-hundred-article survey" if is_survey else "6-track interdisciplinary search"
        emit("discovery", {"message": f"Planning {mode_lbl} for {node.name}..."})

    expansion = await _expand_queries_if_possible(node, llm, tracker)

    fringe_extra = ""
    if expansion.heterodox_and_fringe_terms:
        joined = " OR ".join(f'"{t}"' for t in expansion.heterodox_and_fringe_terms[:3])
        fringe_extra = f" OR {joined}"

    hist_extra = ""
    if expansion.historical_terms:
        joined = " OR ".join(f'"{t}"' for t in expansion.historical_terms[:2])
        hist_extra = f" OR {joined}"

    phil_extra = ""
    if expansion.philosophical_terms:
        joined = " OR ".join(f'"{t}"' for t in expansion.philosophical_terms[:2])
        phil_extra = f" OR {joined}"

    fringe_pm = ""
    if expansion.heterodox_and_fringe_terms:
        fringe_pm = " OR " + " OR ".join(f'"{t}"[Title/Abstract]' for t in expansion.heterodox_and_fringe_terms[:3])
    hist_pm = ""
    if expansion.historical_terms:
        hist_pm = " OR " + " OR ".join(f'"{t}"[Title/Abstract]' for t in expansion.historical_terms[:2])
    phil_pm = ""
    if expansion.philosophical_terms:
        phil_pm = " OR " + " OR ".join(f'"{t}"[Title/Abstract]' for t in expansion.philosophical_terms[:2])

    # OpenAlex title_and_abstract.search uses explicit AND between the diagnosis clause and disciplinary terms
    oa_join = " AND " if is_survey else " "
    tracks: list[tuple[str, str, str]] = [
        (
            "mainstream_clinical",
            f'{oa_term}{oa_join}(meta-analysis OR "systematic review" OR "DSM-5" OR "ICD-11" OR validity OR comorbidity OR diagnosis)',
            f'{pm_term} AND ("meta-analysis"[Title/Abstract] OR "systematic review"[Title/Abstract] OR "DSM-5"[Title/Abstract] OR "ICD-11"[Title/Abstract] OR "comorbidity"[Title/Abstract] OR "prevalence"[Title/Abstract]) AND hasabstract[text]',
        ),
        (
            "neurobiology_genetics",
            f'{oa_term}{oa_join}(GWAS OR heritability OR neuroimaging OR neurobiology OR biomarker OR genetics OR fMRI)',
            f'{pm_term} AND ("GWAS"[Title/Abstract] OR "genome-wide"[Title/Abstract] OR "heritability"[Title/Abstract] OR "neuroimaging"[Title/Abstract] OR "neurobiology"[Title/Abstract] OR "biomarker"[Title/Abstract]) AND hasabstract[text]',
        ),
        (
            "psychology_therapy",
            f'{oa_term}{oa_join}(psychotherapy OR "cognitive behavioral" OR psychodynamic OR heterogeneity OR HiTOP OR psychological)',
            f'{pm_term} AND ("psychotherapy"[Title/Abstract] OR "cognitive behavioral"[Title/Abstract] OR "diagnostic heterogeneity"[Title/Abstract] OR "HiTOP"[Title/Abstract] OR "psychological"[Title/Abstract]) AND (review[PT] OR meta-analysis[PT]) AND hasabstract[text]',
        ),
        (
            "social_cultural_historical",
            f'{oa_term}{oa_join}(sociology OR anthropology OR "cross-cultural" OR "social determinants" OR stigma OR socioeconomic OR history OR medicalization{hist_extra})',
            f'{pm_term} AND ("Social Science & Medicine"[Journal] OR "Culture, Medicine and Psychiatry"[Journal] OR "Transcultural Psychiatry"[Journal] OR "Sociology of Health & Illness"[Journal] OR "Sociology"[MeSH] OR "Anthropology, Cultural"[MeSH] OR "anthropology"[Title/Abstract] OR "sociology"[Title/Abstract] OR "social determinants"[Title/Abstract] OR "stigma"[Title/Abstract] OR "medicalization"[Title/Abstract] OR "cross-cultural"[Title/Abstract]{hist_pm}) AND hasabstract[text]',
        ),
        (
            "philosophy_epistemology",
            f'{oa_term}{oa_join}(philosophy OR nosology OR "natural kind" OR epistemology OR "conceptual validity" OR phenomenology OR classification OR bioethics{phil_extra})',
            f'{pm_term} AND ("philosophy"[Title/Abstract] OR "nosology"[Title/Abstract] OR "natural kind"[Title/Abstract] OR "epistemology"[Title/Abstract] OR "construct validity"[Title/Abstract] OR "phenomenology"[Title/Abstract]{phil_pm}) AND hasabstract[text]',
        ),
        (
            "critical_lived_heterodox",
            f'{oa_term}{oa_join}("critical psychiatry" OR neurodiversity OR "lived experience" OR "patient perspective" OR qualitative OR overdiagnosis OR medicalization OR "epistemic injustice" OR heterodox{fringe_extra})',
            f'{pm_term} AND ("critical psychiatry"[Title/Abstract] OR "neurodiversity"[Title/Abstract] OR "lived experience"[Title/Abstract] OR "overdiagnosis"[Title/Abstract] OR "epistemic injustice"[Title/Abstract] OR "medicalization"[Title/Abstract] OR "patient perspective"[Title/Abstract] OR "qualitative"[Title/Abstract] OR "service user"[Title/Abstract]{fringe_pm}) AND hasabstract[text]',
        ),
    ]
    if is_survey:
        tracks.append(
            (
                "epidemiology_public_health",
                f'{oa_term} AND (epidemiology OR prevalence OR "global burden" OR incidence OR cohort OR "public health" OR "world mental health" OR mortality)',
                f'{pm_term} AND ("epidemiology"[Title/Abstract] OR "prevalence"[Title/Abstract] OR "global burden"[Title/Abstract] OR "cohort"[Title/Abstract] OR "public health"[Title/Abstract]) AND hasabstract[text]',
            )
        )

    hist_task = asyncio.create_task(oa.fetch_publication_years_histogram(term))
    sep_task = (
        asyncio.create_task(fetch_sep_philosophy_sources(node, run_id))
        if include_sep and hasattr(pm, "search_pubmed")
        else None
    )

    seen_dois: set[str] = set()
    seen_oa: set[str] = set()
    seen_pmids: set[str] = set()
    seen_titles: set[str] = set()

    # Keep full abstracts in memory so text cache gets complete abstract for verbatim verification
    full_abstract_by_id: dict[str, str] = {}

    def register_paper(rec: PaperRecord) -> bool:
        tkey = _normalize_title_key(rec.title)
        if not tkey or tkey in seen_titles:
            return False
        if rec.doi and rec.doi in seen_dois:
            return False
        if rec.openalex_id and rec.openalex_id in seen_oa:
            return False
        if rec.pmid and rec.pmid in seen_pmids:
            return False
        seen_titles.add(tkey)
        if rec.doi:
            seen_dois.add(rec.doi)
        if rec.openalex_id:
            seen_oa.add(rec.openalex_id)
        if rec.pmid:
            seen_pmids.add(rec.pmid)
        return True

    def _work_to_record(w: dict[str, Any], track_name: str, check_relevance: bool = False) -> PaperRecord | None:
        title = str(w.get("title") or "").strip()
        if not title:
            return None
        full_abs = reconstruct_abstract(w.get("abstract_inverted_index"))
        if check_relevance and not _is_relevant_candidate(title, full_abs, relevance_tokens):
            return None
        doi = normalize_doi(w.get("doi"))
        oa_id = short_openalex_id(w.get("id"))
        ids_dict = w.get("ids") or {}
        pmid = re.sub(r"^.*/", "", str(ids_dict.get("pmid") or "")).strip()
        pmcid = re.sub(r"^.*/", "", str(ids_dict.get("pmcid") or "")).strip()
        primary_disc, secondary_discs = classify_openalex_discipline(w, retrieval_track=track_name)
        oa_info = w.get("open_access") or {}
        loc = w.get("primary_location") or {}
        venue = str((loc.get("source") or {}).get("display_name") or "")
        url = (
            str(loc.get("landing_page_url") or "")
            or (f"https://doi.org/{doi}" if doi else "")
            or (f"https://openalex.org/{oa_id}" if oa_id else "")
        )
        authors = [
            str((a.get("author") or {}).get("display_name") or "")
            for a in (w.get("authorships") or [])[:6]
            if (a.get("author") or {}).get("display_name")
        ]
        ref_ids = [short_openalex_id(r) for r in (w.get("referenced_works") or [])[:40] if r]
        pid = _make_paper_id(doi, oa_id, pmid, title)
        if full_abs:
            full_abstract_by_id[pid] = full_abs
        stored_abs = _trim_abstract(full_abs, 1200) if is_survey else full_abs
        return PaperRecord(
            id=pid,
            diagnosis_id=node.id,
            run_id=run_id,
            title=title,
            authors=authors,
            year=w.get("publication_year"),
            venue=venue,
            doi=doi,
            openalex_id=oa_id,
            pmid=pmid,
            pmcid=pmcid,
            url=url,
            open_access_url=str(oa_info.get("oa_url") or ""),
            is_open_access=bool(oa_info.get("is_oa") or pmcid),
            citation_count=int(w.get("cited_by_count") or 0),
            primary_discipline=primary_disc,
            secondary_disciplines=secondary_discs,
            retrieval_track=track_name,
            study_type_hint=_guess_study_type(title, full_abs),
            author_countries=extract_author_countries(w),
            referenced_work_ids=ref_ids,
            abstract=stored_abs,
            text_depth="abstract_only" if full_abs else "metadata_only",
        )

    def _score_candidate(p: PaperRecord) -> float:
        has_abs = 30.0 if len(p.abstract) > 150 else (12.0 if p.abstract else 0.0)
        has_pmc = 16.0 if p.pmcid else 0.0
        has_refs = 8.0 if p.referenced_work_ids else 0.0
        cite_score = min(40.0, (max(0, p.citation_count) ** 0.45) * 2.0)
        recency_bonus = 10.0 if (p.year or 0) >= 2020 else (5.0 if (p.year or 0) >= 2015 else 0.0)
        return has_abs + has_pmc + has_refs + cite_score + recency_bonus

    async def run_track(track_name: str, oa_query: str, pm_query: str) -> list[PaperRecord]:
        used_fallback = False
        if is_survey and hasattr(oa, "search_works_precise"):
            oa_works = await oa.search_works_precise(
                oa_query, per_page=oa_per_page, sort="cited_by_count:desc"
            )
            oa_recent = await oa.search_works_precise(
                oa_query,
                per_page=max(20, oa_per_page // 2),
                sort="cited_by_count:desc",
                from_year=2019,
            )
            # Only fall back to loose OpenAlex search if OpenAlex still has budget
            if len(oa_works) + len(oa_recent) < 6 and not getattr(oa, "_budget_exhausted", False):
                used_fallback = True
                oa_works = await oa.search_works(
                    oa_query.replace(" AND ", " "), per_page=oa_per_page, sort="cited_by_count:desc"
                )
        else:
            oa_works = await oa.search_works(oa_query, per_page=oa_per_page, sort="cited_by_count:desc")
            oa_recent = []
            if oa_works:
                oa_recent = await oa.search_works(
                    oa_query, per_page=max(6, oa_per_page // 2), sort="relevance_score:desc", from_year=2020
                )

        # Zero-cap Europe PMC REST core search (delivers real citedByCount, abstracts, PMCIDs, MeSH, affiliations!)
        epmc_works: list[dict[str, Any]] = []
        if is_survey and hasattr(pm, "search_europepmc_core") and len(oa_works) + len(oa_recent) < 25:
            epmc_term = re.sub(r'"([^"]+)"', r'(TITLE:"\1" OR ABSTRACT:"\1")', oa_term)
            suffix = oa_query.split(" AND ", 1)[1] if " AND " in oa_query else ""
            epmc_q = f"({epmc_term}) AND {suffix}" if suffix else epmc_term
            epmc_top, epmc_rec = await asyncio.gather(
                pm.search_europepmc_core(epmc_q, page_size=45, sort="CITED desc"),
                pm.search_europepmc_core(f"({epmc_q}) AND PUB_YEAR:[2019 TO 2027]", page_size=28, sort="CITED desc"),
            )
            epmc_works = epmc_top + epmc_rec

        ncbi_works: list[dict[str, Any]] = []
        if hasattr(pm, "search_pubmed") and len(epmc_works) < 35:
            ncbi_works = await pm.search_pubmed(pm_query, retmax=pm_retmax, sort="relevance")

        candidates: list[PaperRecord] = []
        for w in oa_works + oa_recent:
            rec = _work_to_record(w, track_name, check_relevance=used_fallback)
            if rec is not None:
                candidates.append(rec)

        for art in epmc_works + ncbi_works:
            title = str(art.get("title") or "").strip()
            if not title:
                continue
            full_abs = str(art.get("abstract") or "").strip()
            doi = str(art.get("doi") or "")
            pmid = str(art.get("pmid") or "")
            pmcid = str(art.get("pmcid") or "")
            venue = str(art.get("venue") or "")
            mesh = list(art.get("mesh_terms") or [])
            pub_types = list(art.get("pub_types") or [])
            synthetic_work = {
                "title": title,
                "primary_topic": {"display_name": " ".join(mesh[:6])},
                "topics": [{"display_name": m} for m in mesh[:4]],
                "primary_location": {"source": {"display_name": venue}},
            }
            primary_disc, secondary_discs = classify_openalex_discipline(
                synthetic_work, retrieval_track=track_name
            )
            url = (
                f"https://doi.org/{doi}"
                if doi
                else (f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else "")
            )
            pid = _make_paper_id(doi, "", pmid, title)
            if full_abs:
                full_abstract_by_id[pid] = full_abs
            stored_abs = _trim_abstract(full_abs, 1200) if is_survey else full_abs
            candidates.append(
                PaperRecord(
                    id=pid,
                    diagnosis_id=node.id,
                    run_id=run_id,
                    title=title,
                    authors=list(art.get("authors") or []),
                    year=art.get("year"),
                    venue=venue,
                    doi=doi,
                    pmid=pmid,
                    pmcid=pmcid,
                    url=url,
                    open_access_url=(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/" if pmcid else ""),
                    is_open_access=bool(art.get("is_open_access") or pmcid),
                    citation_count=int(art.get("citation_count") or 0),
                    primary_discipline=primary_disc,
                    secondary_disciplines=secondary_discs,
                    retrieval_track=track_name,
                    study_type_hint=_guess_study_type(title, full_abs, pub_types),
                    author_countries=list(art.get("author_countries") or []),
                    referenced_work_ids=list(art.get("referenced_work_ids") or []),
                    abstract=stored_abs,
                    text_depth="abstract_only" if full_abs else "metadata_only",
                )
            )

        candidates.sort(key=_score_candidate, reverse=True)
        return candidates

    async def run_broad_survey_sweeps() -> list[PaperRecord]:
        """Broad high-precision sweeps (Top 100 Most-Cited + Top 80 Recent 2020+) across OpenAlex & Europe PMC."""
        if not is_survey:
            return []
        cands: list[PaperRecord] = []
        if hasattr(oa, "search_works_precise") and not getattr(oa, "_budget_exhausted", False):
            top_cited, top_recent, social_dom = await asyncio.gather(
                oa.search_works_precise(oa_term, per_page=100, pages=1, sort="cited_by_count:desc"),
                oa.search_works_precise(oa_term, per_page=80, pages=1, sort="cited_by_count:desc", from_year=2020),
                oa.search_works_precise(
                    oa_term,
                    per_page=40,
                    pages=1,
                    sort="cited_by_count:desc",
                    extra_filter="primary_topic.domain.id:https://openalex.org/domains/2",
                ),
            )
            for w in social_dom:
                rec = _work_to_record(w, "social_cultural_historical", check_relevance=False)
                if rec is not None:
                    cands.append(rec)
            for w in top_cited + top_recent:
                rec = _work_to_record(w, "broad_landscape", check_relevance=False)
                if rec is not None:
                    cands.append(rec)

        if len(cands) < 80 and hasattr(pm, "search_europepmc_core"):
            epmc_term = re.sub(r'"([^"]+)"', r'(TITLE:"\1" OR ABSTRACT:"\1")', oa_term)
            ep_cited, ep_recent, ep_humanities = await asyncio.gather(
                pm.search_europepmc_core(epmc_term, page_size=100, sort="CITED desc"),
                pm.search_europepmc_core(f"({epmc_term}) AND PUB_YEAR:[2020 TO 2027]", page_size=80, sort="CITED desc"),
                pm.search_europepmc_core(
                    f'({epmc_term}) AND (philosophy OR sociology OR anthropology OR ethics OR history OR qualitative OR "lived experience" OR stigma OR medicalization)',
                    page_size=50,
                    sort="CITED desc",
                ),
            )
            for art, trk in (
                [(a, "social_cultural_historical") for a in ep_humanities]
                + [(a, "broad_landscape") for a in ep_cited + ep_recent]
            ):
                title = str(art.get("title") or "").strip()
                if not title:
                    continue
                full_abs = str(art.get("abstract") or "").strip()
                doi = str(art.get("doi") or "")
                pmid = str(art.get("pmid") or "")
                pmcid = str(art.get("pmcid") or "")
                venue = str(art.get("venue") or "")
                mesh = list(art.get("mesh_terms") or [])
                pub_types = list(art.get("pub_types") or [])
                syn = {
                    "title": title,
                    "primary_topic": {"display_name": " ".join(mesh[:6])},
                    "topics": [{"display_name": m} for m in mesh[:4]],
                    "primary_location": {"source": {"display_name": venue}},
                }
                p_disc, s_discs = classify_openalex_discipline(syn, retrieval_track=trk)
                url = (
                    f"https://doi.org/{doi}"
                    if doi
                    else (f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else "")
                )
                pid = _make_paper_id(doi, "", pmid, title)
                if full_abs:
                    full_abstract_by_id[pid] = full_abs
                cands.append(
                    PaperRecord(
                        id=pid,
                        diagnosis_id=node.id,
                        run_id=run_id,
                        title=title,
                        authors=list(art.get("authors") or []),
                        year=art.get("year"),
                        venue=venue,
                        doi=doi,
                        pmid=pmid,
                        pmcid=pmcid,
                        url=url,
                        open_access_url=(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/" if pmcid else ""),
                        is_open_access=bool(art.get("is_open_access") or pmcid),
                        citation_count=int(art.get("citation_count") or 0),
                        primary_discipline=p_disc,
                        secondary_disciplines=s_discs,
                        retrieval_track=trk,
                        study_type_hint=_guess_study_type(title, full_abs, pub_types),
                        author_countries=list(art.get("author_countries") or []),
                        referenced_work_ids=[],
                        abstract=_trim_abstract(full_abs, 1200),
                        text_depth="abstract_only" if full_abs else "metadata_only",
                    )
                )

        cands.sort(key=_score_candidate, reverse=True)
        return cands

    track_coros = [run_track(t_name, oa_q, pm_q) for t_name, oa_q, pm_q in tracks]
    if is_survey:
        all_results = await asyncio.gather(*track_coros, run_broad_survey_sweeps())
        track_results = list(all_results[:-1])
        broad_results: list[PaperRecord] = list(all_results[-1])
    else:
        track_results = list(await asyncio.gather(*track_coros))
        broad_results = []

    track_buckets: dict[str, list[PaperRecord]] = {t[0]: [] for t in tracks}
    for (track_name, _, _), cands in zip(tracks, track_results):
        accepted: list[PaperRecord] = []
        for p in cands:
            if len(accepted) >= per_track_quota:
                break
            if register_paper(p):
                accepted.append(p)
        track_buckets[track_name] = accepted
        if emit:
            emit(
                "discovery",
                {
                    "track": track_name,
                    "count": len(accepted),
                    "message": f"Track '{track_name}': cataloged {len(accepted)} unique works",
                },
            )

    # Fold in SEP philosophy-of-psychiatry entries cleanly
    if sep_task is not None:
        sep_papers = await sep_task
        for sp in sep_papers:
            if register_paper(sp):
                track_buckets["philosophy_epistemology"].insert(0, sp)

    catalog: list[PaperRecord] = []
    for t_name, _, _ in tracks:
        catalog.extend(track_buckets[t_name])

    # Top up to target_total using remaining track candidates + broad landscape sweeps
    if len(catalog) < target_total:
        for p in broad_results:
            if len(catalog) >= target_total:
                break
            if register_paper(p):
                catalog.append(p)
    if len(catalog) < target_total:
        for cands in track_results:
            for p in cands:
                if len(catalog) >= target_total:
                    break
                if register_paper(p):
                    catalog.append(p)

    # Fetch open-access PMC full-text XML where available & persist cached text files
    texts_dir = settings.cache_dir / "texts" / node.id
    texts_dir.mkdir(parents=True, exist_ok=True)

    if emit:
        emit(
            "discovery",
            {
                "message": f"Cataloged {len(catalog)} papers across {len(tracks)} tracks. Retrieving open-access full texts..."
            },
        )

    ft_sem = asyncio.Semaphore(3)
    ft_count = sum(1 for p in catalog if p.text_depth == "full_text")

    async def enrich_fulltext(paper: PaperRecord, allow_network_ft: bool) -> None:
        nonlocal ft_count
        if paper.text_depth == "full_text" and paper.cached_text_path:
            return
        full_text = ""
        if allow_network_ft:
            async with ft_sem:
                pmcid = paper.pmcid
                if not pmcid and paper.is_open_access and paper.doi and ft_count < max_full_texts:
                    pmcid = await pm.lookup_pmcid_by_doi(paper.doi)
                    if pmcid:
                        paper.pmcid = pmcid
                if pmcid and ft_count < max_full_texts:
                    full_text = await pm.fetch_full_text(pmcid)
                    if len(full_text) > 800:
                        ft_count += 1
                        paper.text_depth = "full_text"
        raw_abs = full_abstract_by_id.get(paper.id) or paper.abstract
        source_blob = full_text if full_text else (raw_abs or paper.title)
        text_file = texts_dir / f"{paper.id}.txt"
        text_file.write_text(source_blob, encoding="utf-8")
        paper.cached_text_path = str(text_file)

    # Prioritize OA full-text retrieval stratified across approaches so Philosophical & Social fields get OA full texts too
    from backend.models import get_discipline_approach

    oa_priority = sorted(
        catalog,
        key=lambda p: (
            bool(p.pmcid),
            get_discipline_approach(p.primary_discipline) in ("philosophical", "social"),
            p.is_open_access,
            p.citation_count,
        ),
        reverse=True,
    )
    ft_candidates_cap = max_full_texts * 2 if is_survey else len(oa_priority)
    await asyncio.gather(
        *(enrich_fulltext(p, idx < ft_candidates_cap) for idx, p in enumerate(oa_priority))
    )

    # Agent 2.5: Primary Relevance Triage across all cataloged works
    from backend.agents.relevance import score_corpus_relevance

    rel_counts = score_corpus_relevance(catalog, node, texts_dir=texts_dir)

    year_hist = await hist_task
    if not year_hist and hasattr(pm, "fetch_pubmed_decade_counts"):
        year_hist = await pm.fetch_pubmed_decade_counts(term)

    if emit:
        emit(
            "discovery",
            {
                "total_papers": len(catalog),
                "full_text_count": sum(1 for p in catalog if p.text_depth == "full_text"),
                "core_primary_count": rel_counts.get("core_primary", 0),
                "message": (
                    f"Discovery & relevance triage complete: {len(catalog)} verified papers "
                    f"({rel_counts.get('core_primary', 0)} primary focus, "
                    f"{sum(1 for p in catalog if p.text_depth == 'full_text')} full-text OA)."
                ),
            },
        )

    return catalog, year_hist
