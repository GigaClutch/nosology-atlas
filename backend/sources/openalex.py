"""Polite, disk-cached OpenAlex API client for cross-disciplinary literature & citation graphs.

OpenAlex indexes 250M+ scholarly works across medicine, psychiatry, psychology, neuroscience,
sociology, anthropology, public health, and philosophy — and exposes `referenced_works` plus
author country codes, enabling real cross-discipline citation matrices and WEIRD bias analytics.
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import httpx

from backend.config import settings
from backend.models import Discipline

OPENALEX_BASE = "https://api.openalex.org"


def reconstruct_abstract(inverted_index: dict[str, list[int]] | None) -> str:
    """Reconstruct plaintext abstract from OpenAlex's inverted index representation."""
    if not inverted_index:
        return ""
    max_pos = -1
    for positions in inverted_index.values():
        if positions:
            max_pos = max(max_pos, max(positions))
    if max_pos < 0:
        return ""
    tokens = [""] * (max_pos + 1)
    for word, positions in inverted_index.items():
        for pos in positions:
            if 0 <= pos <= max_pos:
                tokens[pos] = word
    return " ".join(t for t in tokens if t).strip()


def classify_openalex_discipline(
    work: dict[str, Any],
    retrieval_track: str = "",
    *,
    allow_unclassified: bool = False,
    use_track_hint: bool = True,
) -> tuple[str, list[str]]:
    """Map scholarly metadata (topics, venue/journal abbreviation, title, optional abstract) into 17 granular disciplines.

    When `allow_unclassified=True` and `use_track_hint=False` (used symmetrically for
    cross-discipline and cross-approach citation matrices), works matching no discipline
    keywords are returned as `"unclassified"` instead of defaulting into Psychiatry.
    """
    texts: list[str] = []
    primary_topic = work.get("primary_topic") or {}
    if primary_topic.get("display_name"):
        texts.append(str(primary_topic["display_name"]).lower())
    for nested in ("subfield", "field"):
        sub = primary_topic.get(nested) or {}
        if sub.get("display_name"):
            texts.append(str(sub["display_name"]).lower())

    for topic in (work.get("topics") or [])[:4]:
        if topic.get("display_name"):
            texts.append(str(topic["display_name"]).lower())
        sf = (topic.get("subfield") or {}).get("display_name")
        if sf:
            texts.append(str(sf).lower())

    venue = (
        ((work.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
    ).lower()
    title = str(work.get("title") or "").lower()
    extra = str(work.get("abstract_snippet") or work.get("abstract_text") or "").lower()
    primary_blob = " | ".join(t for t in (*texts, venue, title) if t)

    scores: dict[str, int] = {d.value: 0 for d in Discipline}

    def bump(disc: Discipline, kws: tuple[str, ...], weight: int = 2, *, primary_only: bool = False) -> None:
        abs_weight = max(1, weight // 2)
        for kw in kws:
            if kw in primary_blob:
                scores[disc.value] += weight
            elif not primary_only and extra and kw in extra:
                scores[disc.value] += abs_weight

    # Exact short journal name matches (avoid substring noise like 'genes' inside unrelated words)
    if venue.strip() in ("genes", "gene", "genes (basel)", "genes brain behav"):
        scores[Discipline.GENETICS.value] += 4

    # --- BIOLOGICAL & BIOMEDICAL ---
    bump(
        Discipline.GENETICS,
        (
            "genetics",
            "genomics",
            "gwas",
            "genome-wide",
            "heritability",
            "polygenic",
            "twin study",
            "twin studies",
            "epigenetic",
            "mendelian randomization",
            "familial risk",
            "family study",
            "family studies",
            "behavior genetics",
            "behaviour genetics",
            "molecular genetics",
            "genetic predisposition",
            "genetic risk",
            "genetic factor",
            "genetic susceptib",
            "genetic variant",
            "genetic correlation",
            "genetic architecture",
            "candidate gene",
            "gene expression",
            "copy number variant",
            "exome",
            "allele",
            "chromosome",
            "pharmacogenetic",
            "gene-environment",
            "am j med genet",
            "nat genet",
            "hum mol genet",
        ),
        weight=4,
    )
    bump(
        Discipline.PSYCHOPHARMACOLOGY,
        (
            "psychopharmacology",
            "neuropsychopharmacology",
            "psychopharmacol",
            "pharmacotherapy",
            "pharmacol",
            "pharmacokinetic",
            "pharmacodynamic",
            "antidepressant",
            "antipsychotic",
            "ssri",
            "snri",
            "mood stabilizer",
            "lithium",
            "benzodiazepine",
            "methylphenidate",
            "amphetamine",
            "clonidine",
            "guanfacine",
            "bupropion",
            "ketamine",
            "psilocybin",
            "psychedelic",
            "mdma-assisted",
            "clozapine",
            "haloperidol",
            "serotonin transporter",
            "dopamine receptor",
            "receptor agonist",
            "receptor antagonist",
            "glutamatergic",
            "monoamine",
            "tardive dyskinesia",
            "antidepressant withdrawal",
            "j psychopharmacol",
            "eur neuropsychopharmacol",
        ),
        weight=4,
    )
    bump(
        Discipline.NEUROSCIENCE,
        (
            "neuroscience",
            "neuroimaging",
            "neurobiology",
            "neurodevelopmental",
            "neurology",
            "neurolog",
            "pathophysiology",
            "fmri",
            "functional mri",
            "magnetic resonance imaging",
            "electroencephalograph",
            "eeg",
            "positron emission",
            "neural circuit",
            "neurocircuit",
            "neurotransmitter",
            "neuroinflammat",
            "neuroplast",
            "neuromodulat",
            "transcranial",
            "synaptic",
            "prefrontal cortex",
            "amygdala",
            "hippocamp",
            "white matter",
            "gray matter",
            "grey matter",
            "connectome",
            "functional connectivity",
            "electrophysiolog",
            "computational neuroscience",
            "brain network",
            "neuroanatom",
            "cortical thickness",
            "biomarker",
            "biological psychiatry",
            "biol psychiatry",
            "j neurosci",
            "neuroimage",
            "mol psychiatry",
            "nat neurosci",
            "cereb cortex",
            "hum brain mapp",
            "transl psychiatry",
        ),
        weight=3,
    )
    bump(
        Discipline.PSYCHIATRY,
        (
            "psychiatry",
            "psychiatric",
            "psychiatr",
            "dsm-5",
            "dsm-iv",
            "dsm-iii",
            "icd-11",
            "icd-10",
            "nosology",
            "diagnostic criteria",
            "lancet psychiatry",
            "jama psychiatry",
            "world psychiatry",
            "am j psychiatry",
            "br j psychiatry",
            "arch gen psychiatry",
            "acta psychiatr",
            "schizophr bull",
            "j affect disord",
            "bipolar disord",
            "j clin psychiatry",
            "clinical medicine",
            "electroconvulsive",
            "inpatient",
            "differential diagnosis",
        ),
        weight=2,
    )

    # --- PSYCHOLOGICAL ---
    bump(
        Discipline.COGNITIVE_PSYCHOLOGY,
        (
            "cognitive psychology",
            "cognitive science",
            "experimental psychology",
            "working memory",
            "executive function",
            "attentional bias",
            "information processing",
            "predictive processing",
            "bayesian brain",
            "decision-making",
            "cognitive bias",
            "metacognition",
            "neuropsycholog",
            "reaction time",
            "cognitive control",
            "inhibitory control",
            "memory consolidation",
            "cognitive neuroscience",
            "trends cogn sci",
            "j exp psychol",
            "cogn ther res",
            "cognition",
        ),
        weight=3,
    )
    bump(
        Discipline.DEVELOPMENTAL_PSYCHOLOGY,
        (
            "developmental psychology",
            "developmental psychopathology",
            "dev psychopathol",
            "child psychology",
            "child and adolescent",
            "child adolesc",
            "adolescent development",
            "attachment theory",
            "attachment style",
            "early childhood",
            "adverse childhood",
            "childhood maltreatment",
            "childhood trauma",
            "lifespan",
            "parent-child",
            "temperament",
            "pediatric",
            "paediatric",
            "infant",
            "j child psychol",
            "child dev",
            "j am acad child",
            "eur child adolesc",
        ),
        weight=3,
    )
    bump(
        Discipline.CLINICAL_PSYCHOLOGY,
        (
            "clinical psychology",
            "psychotherapy",
            "cognitive behavioral",
            "cognitive-behavioral",
            "cognitive behavioural",
            "cbt",
            "dialectical behavior",
            "acceptance and commitment",
            "exposure therapy",
            "psychometric",
            "personality psychology",
            "abnormal psychology",
            "psychodynamic",
            "psychoanaly",
            "hitop",
            "psychological assessment",
            "therapeutic alliance",
            "behavior therapy",
            "behaviour therapy",
            "counseling psychology",
            "j consult clin psychol",
            "journal of consulting and clinical psychology",
            "j abnorm psychol",
            "journal of abnormal psychology",
            "behav res ther",
            "behaviour research and therapy",
            "behavior research and therapy",
            "clin psychol rev",
            "clinical psychology review",
            "journal of anxiety disorders",
            "journal of obsessive-compulsive",
            "psychol med",
            "psychol bull",
            "psychological",
        ),
        weight=2,
    )

    # --- SOCIAL & POPULATION ---
    bump(
        Discipline.EPIDEMIOLOGY,
        (
            "epidemiology",
            "epidemiological",
            "epidemiologic",
            "global burden",
            "prevalence",
            "incidence",
            "world mental health",
            "population-based",
            "cohort study",
            "national comorbidity",
            "mortality rate",
            "disability-adjusted",
            "daly",
            "registry-based",
            "nationwide cohort",
            "int j epidemiol",
            "am j epidemiol",
            "eur j epidemiol",
            "soc psychiatry psychiatr epidemiol",
        ),
        weight=3,
    )
    bump(
        Discipline.PUBLIC_HEALTH,
        (
            "public health",
            "health policy",
            "mental health services",
            "health services research",
            "implementation science",
            "health systems",
            "global mental health",
            "prevention program",
            "access to care",
            "treatment gap",
            "primary care",
            "community mental health",
            "social determinants",
            "world health organization",
            "cost-effectiveness",
            "economic burden",
            "am j public health",
            "lancet public health",
            "bmc public health",
            "psychiatr serv",
            "health aff",
        ),
        weight=3,
    )
    bump(
        Discipline.ANTHROPOLOGY,
        (
            "anthropology",
            "anthropological",
            "ethnograph",
            "cross-cultural",
            "cultural psychiatry",
            "transcultural psychiatry",
            "idioms of distress",
            "culture-bound",
            "indigenous",
            "non-western",
            "cult med psychiatry",
            "transcult psychiatry",
            "medical anthropology",
            "cultural context",
            "cultural variation",
            "folk illness",
        ),
        weight=4,
    )
    bump(
        Discipline.HISTORY_OF_PSYCHIATRY,
        (
            "history of psychiatry",
            "hist psychiatry",
            "history of medicine",
            "history of psychology",
            "history of mental",
            "historiograph",
            "19th century",
            "nineteenth century",
            "20th century",
            "twentieth century",
            "lunatic asylum",
            "psychiatric asylum",
            "kraepelin",
            "charcot",
            "pinel",
            "bleuler",
            "dsm-1",
            "bull hist med",
            "soc hist med",
            "j hist behav sci",
            "historical analysis",
            "historical origins",
            "historical evolution",
            "history of the concept",
            "historical review",
            "historical perspective",
        ),
        weight=4,
    )
    bump(
        Discipline.SOCIOLOGY,
        (
            "sociology",
            "sociological",
            "medicalization",
            "medicalisation",
            "social construction",
            "labeling theory",
            "labelling theory",
            "stigma",
            "socioeconomic",
            "social class",
            "social inequality",
            "gender norms",
            "racial disparities",
            "social theory",
            "sociol health illn",
            "soc sci med",
            "social science & medicine",
            "neoliberal",
            "workplace culture",
        ),
        weight=3,
    )

    # --- PHILOSOPHICAL & CRITICAL ---
    bump(
        Discipline.PHENOMENOLOGY,
        (
            "phenomenolog",
            "phenomenological psychopathology",
            "descriptive psychopathology",
            "existential",
            "lived world",
            "lifeworld",
            "ipseity",
            "minimal self",
            "self-disorder",
            "anomalous self-experience",
            "jaspers",
            "binswanger",
            "minkowski",
            "merleau-ponty",
            "husserl",
            "heidegger",
            "embodied cognition",
            "intersubjectiv",
            "hermeneutic",
            "first-person experience",
        ),
        weight=4,
    )
    bump(
        Discipline.BIOETHICS_LAW,
        (
            "bioethics",
            "medical ethics",
            "clinical ethics",
            "psychiatric ethics",
            "neuroethics",
            "ethical implications",
            "ethical issues",
            "moral responsibility",
            "mental health law",
            "forensic psychiatry",
            "forensic psychology",
            "involuntary commitment",
            "involuntary treatment",
            "coercive treatment",
            "legal coercion",
            "decision-making capacity",
            "mental capacity",
            "legal competence",
            "criminal responsibility",
            "insanity defense",
            "advance directive",
            "j med ethics",
            "am j bioeth",
            "int j law psychiatry",
            "paternalism",
            "human rights",
        ),
        weight=4,
    )
    bump(
        Discipline.PHILOSOPHY_OF_PSYCHIATRY,
        (
            "philosophy",
            "philosophical",
            "epistemolog",
            "natural kind",
            "ontology",
            "ontological",
            "conceptual validity",
            "looping effect",
            "harmful dysfunction",
            "stanford encyclopedia",
            "philos psychiatr psychol",
            "conceptual analysis",
            "philosophy of mind",
            "philosophy of science",
            "diagnostic realism",
            "values-based",
            "normativism",
            "naturalism",
        ),
        weight=4,
    )
    bump(
        Discipline.CRITICAL_PSYCHIATRY,
        (
            "critical psychiatry",
            "anti-psychiatry",
            "antipsychiatry",
            "power threat meaning",
            "diagnostic inflation",
            "diagnostic creep",
            "overdiagnosis",
            "overmedicaliz",
            "over-medicaliz",
            "pharmaceuticaliz",
            "pharmaceutical industry",
            "disease mongering",
            "chemical imbalance",
            "biomedical model",
            "pathologiz",
            "pathologis",
            "psychiatrization",
            "psychiatrisation",
            "critical psychology",
            "foucault",
            "szasz",
            "moncrieff",
            "allen frances",
        ),
        weight=4,
    )
    bump(
        Discipline.LIVED_EXPERIENCE,
        (
            "neurodiversity",
            "neurodivergent",
            "mad studies",
            "lived experience",
            "service user",
            "survivor research",
            "epistemic injustice",
            "patient perspective",
            "first-person account",
            "expert by experience",
            "experiential knowledge",
            "mental health peer support",
            "peer support worker",
            "recovery movement",
            "user-led",
            "patient voice",
            "autism in adulthood",
        ),
        weight=4,
    )

    # Track hint gentle tiebreaker (disabled for symmetric citation matrix classification)
    track_map = {
        "mainstream_clinical": Discipline.PSYCHIATRY.value,
        "neurobiology_genetics": Discipline.NEUROSCIENCE.value,
        "neuroscience": Discipline.NEUROSCIENCE.value,
        "genetics": Discipline.GENETICS.value,
        "psychopharmacology": Discipline.PSYCHOPHARMACOLOGY.value,
        "psychology_therapy": Discipline.CLINICAL_PSYCHOLOGY.value,
        "cognitive_developmental": Discipline.COGNITIVE_PSYCHOLOGY.value,
        "epidemiology_public_health": Discipline.EPIDEMIOLOGY.value,
        "social_cultural_historical": Discipline.SOCIOLOGY.value,
        "history_of_psychiatry": Discipline.HISTORY_OF_PSYCHIATRY.value,
        "philosophy_epistemology": Discipline.PHILOSOPHY_OF_PSYCHIATRY.value,
        "phenomenology_bioethics": Discipline.PHENOMENOLOGY.value,
        "critical_lived_heterodox": Discipline.CRITICAL_PSYCHIATRY.value,
    }
    if use_track_hint and retrieval_track in track_map:
        scores[track_map[retrieval_track]] += 1

    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    if ranked[0][1] > 0:
        primary = ranked[0][0]
    elif allow_unclassified:
        primary = "unclassified"
    elif use_track_hint and retrieval_track in track_map:
        primary = track_map[retrieval_track]
    else:
        primary = Discipline.PSYCHIATRY.value
    secondary = [d for d, s in ranked[1:3] if s >= 2]
    return primary, secondary


def reclassify_paper_record(
    paper: Any,
    *,
    include_abstract: bool = True,
    allow_unclassified: bool = False,
    use_track_hint: bool = False,
) -> tuple[str, list[str]]:
    """Classify a `PaperRecord` using the canonical 17-discipline taxonomy.

    - Set `include_abstract=False, allow_unclassified=True, use_track_hint=False` for
      strictly symmetric citation-matrix classification (title + venue only, matching cited refs).
    - Set `include_abstract=True, allow_unclassified=False` for catalog/bibliography tagging.
    """
    from backend.models import LEGACY_DISCIPLINE_MAP

    syn: dict[str, Any] = {
        "title": getattr(paper, "title", "") or "",
        "primary_topic": {"display_name": getattr(paper, "study_type_hint", "") if include_abstract else ""},
        "topics": [],
        "primary_location": {"source": {"display_name": getattr(paper, "venue", "") or ""}},
    }
    if include_abstract:
        syn["abstract_snippet"] = (getattr(paper, "abstract", "") or "")[:650]

    # When not allowing unclassified, try keyword-only first (no track bias!), then fall back cleanly
    disc, sec = classify_openalex_discipline(
        syn,
        retrieval_track=getattr(paper, "retrieval_track", "") or "",
        allow_unclassified=True,
        use_track_hint=use_track_hint,
    )
    if disc != "unclassified" or allow_unclassified:
        return disc, sec

    # Deterministic fallback when zero keywords matched in title+venue+abstract:
    # never perpetuate stale niche labels (e.g. phenomenology/history/critical) without keyword evidence.
    url = (getattr(paper, "url", "") or "").lower()
    if "plato.stanford.edu" in url:
        prev = getattr(paper, "primary_discipline", "") or ""
        if prev == Discipline.BIOETHICS_LAW.value:
            return Discipline.BIOETHICS_LAW.value, sec
        return Discipline.PHILOSOPHY_OF_PSYCHIATRY.value, sec

    safe_track_fallback = {
        "mainstream_clinical": Discipline.PSYCHIATRY.value,
        "neurobiology_genetics": Discipline.NEUROSCIENCE.value,
        "neuroscience": Discipline.NEUROSCIENCE.value,
        "genetics": Discipline.GENETICS.value,
        "psychopharmacology": Discipline.PSYCHOPHARMACOLOGY.value,
        "psychology_therapy": Discipline.CLINICAL_PSYCHOLOGY.value,
        "cognitive_developmental": Discipline.COGNITIVE_PSYCHOLOGY.value,
        "epidemiology_public_health": Discipline.EPIDEMIOLOGY.value,
    }
    track = getattr(paper, "retrieval_track", "") or ""
    if track in safe_track_fallback:
        return safe_track_fallback[track], sec
    return Discipline.PSYCHIATRY.value, sec


def extract_author_countries(work: dict[str, Any]) -> list[str]:
    countries: list[str] = []
    seen: set[str] = set()
    for authorship in work.get("authorships") or []:
        for cc in authorship.get("countries") or []:
            code = str(cc).upper().strip()
            if code and code not in seen:
                seen.add(code)
                countries.append(code)
        for inst in authorship.get("institutions") or []:
            code = str(inst.get("country_code") or "").upper().strip()
            if code and code not in seen:
                seen.add(code)
                countries.append(code)
    return countries


def normalize_doi(doi_raw: str | None) -> str:
    if not doi_raw:
        return ""
    cleaned = re.sub(r"^https?://(dx\.)?doi\.org/", "", str(doi_raw).strip(), flags=re.I)
    return cleaned.lower()


def short_openalex_id(oa_id: str | None) -> str:
    if not oa_id:
        return ""
    return str(oa_id).rstrip("/").split("/")[-1]


class _OpenAlexBudgetExhausted(RuntimeError):
    """Raised when unkeyed OpenAlex IP budget is exhausted so callers fall back immediately."""


class OpenAlexClient:
    """Async polite client for OpenAlex with local file caching."""

    def __init__(self, cache_dir: Path | None = None) -> None:
        self.cache_dir = Path(cache_dir or (settings.cache_dir / "openalex"))
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        headers = {"User-Agent": "NosologyAtlas/0.1 (research synthesis tool)"}
        if settings.openalex_mailto.strip():
            headers["User-Agent"] = f"NosologyAtlas/0.1 (mailto:{settings.openalex_mailto.strip()})"
        if settings.openalex_api_key.strip():
            headers["Authorization"] = f"Bearer {settings.openalex_api_key.strip()}"
        self._headers = headers
        self._budget_exhausted = False

    def _cache_file(self, endpoint: str, params: dict[str, Any]) -> Path:
        digest = hashlib.sha256(
            json.dumps({"ep": endpoint, "params": params}, sort_keys=True).encode("utf-8")
        ).hexdigest()
        return self.cache_dir / f"{digest[:24]}.json"

    async def _get(self, endpoint: str, params: dict[str, Any]) -> dict[str, Any]:
        req_params = dict(params)
        if settings.openalex_mailto.strip():
            req_params.setdefault("mailto", settings.openalex_mailto.strip())

        cache_path = self._cache_file(endpoint, req_params)
        if cache_path.exists():
            return json.loads(cache_path.read_text(encoding="utf-8"))

        if self._budget_exhausted:
            raise _OpenAlexBudgetExhausted("OpenAlex daily budget exhausted; using Europe PMC + PubMed + SEP.")

        url = f"{OPENALEX_BASE}/{endpoint.lstrip('/')}"
        last_err: Exception | None = None
        async with httpx.AsyncClient(timeout=30.0, headers=self._headers) as client:
            for attempt in range(3):
                try:
                    resp = await client.get(url, params=req_params)
                    if resp.status_code == 429:
                        if "Insufficient budget" in resp.text or "daily_budget" in resp.text:
                            self._budget_exhausted = True
                            raise _OpenAlexBudgetExhausted(
                                "OpenAlex daily budget exhausted; falling back cleanly to Europe PMC / PubMed."
                            )
                        await asyncio.sleep(1.5 * (attempt + 1))
                        continue
                    resp.raise_for_status()
                    data = resp.json()
                    tmp = cache_path.with_suffix(".tmp")
                    tmp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
                    tmp.replace(cache_path)
                    return data
                except _OpenAlexBudgetExhausted:
                    raise
                except Exception as exc:
                    last_err = exc
                    if attempt < 2:
                        await asyncio.sleep(1.0 * (attempt + 1))
        raise RuntimeError(f"OpenAlex request failed ({endpoint}): {last_err}")

    async def search_works(
        self,
        query: str,
        *,
        per_page: int = 15,
        page: int = 1,
        sort: str = "relevance_score:desc",
        from_year: int | None = None,
        extra_filter: str = "",
    ) -> list[dict[str, Any]]:
        filters = ["type:article|review|book-chapter"]
        if from_year:
            filters.append(f"from_publication_date:{from_year}-01-01")
        if extra_filter:
            filters.append(extra_filter)
        params: dict[str, Any] = {
            "search": query,
            "filter": ",".join(filters),
            "sort": sort,
            "per-page": min(per_page, 100),
            "select": (
                "id,doi,ids,title,publication_year,cited_by_count,open_access,"
                "primary_location,authorships,primary_topic,topics,abstract_inverted_index,"
                "referenced_works,type"
            ),
        }
        if page > 1:
            params["page"] = page
        try:
            data = await self._get("works", params)
            return list(data.get("results") or [])
        except Exception:
            return []

    async def search_works_precise(
        self,
        title_abs_query: str,
        *,
        per_page: int = 50,
        pages: int = 1,
        sort: str = "cited_by_count:desc",
        from_year: int | None = None,
        extra_filter: str = "",
    ) -> list[dict[str, Any]]:
        """High-precision OpenAlex search scoped strictly to `title_and_abstract.search`.

        Eliminates off-topic full-text citation noise while supporting up to 100 works/page.
        """
        # Strip commas inside the query clause because OpenAlex uses commas to separate filter terms
        safe_clause = re.sub(r",+", " ", title_abs_query).strip()
        filters = [f"title_and_abstract.search:{safe_clause}", "type:article|review|book-chapter"]
        if from_year:
            filters.append(f"from_publication_date:{from_year}-01-01")
        if extra_filter:
            filters.append(extra_filter)

        filter_str = ",".join(filters)
        all_works: list[dict[str, Any]] = []
        capped_per_page = min(per_page, 100)
        for p_num in range(1, max(1, pages) + 1):
            params: dict[str, Any] = {
                "filter": filter_str,
                "sort": sort,
                "per-page": capped_per_page,
                "select": (
                    "id,doi,ids,title,publication_year,cited_by_count,open_access,"
                    "primary_location,authorships,primary_topic,topics,abstract_inverted_index,"
                    "referenced_works,type"
                ),
            }
            if p_num > 1:
                params["page"] = p_num
            try:
                data = await self._get("works", params)
                batch = list(data.get("results") or [])
                all_works.extend(batch)
                if len(batch) < capped_per_page:
                    break
            except Exception:
                break
        return all_works

    async def fetch_publication_years_histogram(self, term: str) -> dict[int, int]:
        """Fetch real global OpenAlex publication counts by year for a diagnosis term."""
        safe_term = re.sub(r",+", " ", term).strip()
        params = {
            "filter": f'title_and_abstract.search:"{safe_term}",type:article|review,from_publication_date:1950-01-01',
            "group_by": "publication_year",
        }
        try:
            data = await self._get("works", params)
        except Exception:
            return {}
        out: dict[int, int] = {}
        for row in data.get("group_by") or []:
            try:
                yr = int(row.get("key", ""))
                cnt = int(row.get("count", 0))
                if 1950 <= yr <= 2030:
                    out[yr] = cnt
            except ValueError:
                continue
        return out

    async def resolve_work_disciplines(self, openalex_ids: list[str], max_ids: int = 650) -> dict[str, str]:
        """Batch-resolve OpenAlex IDs (from referenced_works) into primary disciplines.

        Used by Agent 5 to compute the empirical cross-discipline citation matrix.
        """
        unique_ids = list(dict.fromkeys(short_openalex_id(i) for i in openalex_ids if i))[:max_ids]
        if not unique_ids:
            return {}

        resolved: dict[str, str] = {}
        batch_size = 50
        delay = 0.05 if settings.openalex_api_key.strip() else 0.12
        for start in range(0, len(unique_ids), batch_size):
            batch = unique_ids[start : start + batch_size]
            filter_val = "openalex:" + "|".join(batch)
            try:
                data = await self._get(
                    "works",
                    {
                        "filter": filter_val,
                        "per-page": batch_size,
                        "select": "id,title,primary_topic,topics,primary_location",
                    },
                )
            except Exception:
                continue
            for work in data.get("results") or []:
                wid = short_openalex_id(work.get("id"))
                if wid:
                    primary, _ = classify_openalex_discipline(
                        work, allow_unclassified=True, use_track_hint=False
                    )
                    resolved[wid] = primary
            await asyncio.sleep(delay)
        return resolved
