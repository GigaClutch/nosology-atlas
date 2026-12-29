"""Canonical Pydantic v2 models for Nosology Atlas."""

from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, Field


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class DiagnosisStatus(str, Enum):
    CORE_DSM_ICD = "core_dsm_icd"
    CONTESTED_EMERGING = "contested_emerging"
    HISTORICAL = "historical"


class DiagnosticCluster(str, Enum):
    MOOD = "mood"
    ANXIETY = "anxiety"
    TRAUMA_STRESS = "trauma_stress"
    NEURODEVELOPMENTAL = "neurodevelopmental"
    PSYCHOTIC = "psychotic"
    OBSESSIVE_COMPULSIVE = "obsessive_compulsive"
    PERSONALITY = "personality"
    SUBSTANCE_ADDICTIVE = "substance_addictive"
    EATING_FEEDING = "eating_feeding"
    SOMATIC_DISSOCIATIVE = "somatic_dissociative"
    SLEEP_WAKE = "sleep_wake"
    NEUROCOGNITIVE = "neurocognitive"
    IMPULSE_DISRUPTIVE = "impulse_disruptive"
    CONTESTED_EMERGING = "contested_emerging"
    HISTORICAL = "historical"


class RelationshipType(str, Enum):
    COMORBID_WITH = "COMORBID_WITH"
    SYMPTOM_OVERLAP = "SYMPTOM_OVERLAP"
    SPECTRUM_OF = "SPECTRUM_OF"
    SUBTYPE_OF = "SUBTYPE_OF"
    DIFFERENTIAL_BOUNDARY = "DIFFERENTIAL_BOUNDARY"
    HISTORICAL_PREDECESSOR = "HISTORICAL_PREDECESSOR"


class Discipline(str, Enum):
    PSYCHIATRY = "psychiatry"
    CLINICAL_PSYCHOLOGY = "clinical_psychology"
    NEUROSCIENCE_GENETICS = "neuroscience_genetics"
    SOCIOLOGY_ANTHROPOLOGY = "sociology_anthropology"
    PHILOSOPHY_OF_PSYCHIATRY = "philosophy_of_psychiatry"
    EPIDEMIOLOGY_PUBLIC_HEALTH = "epidemiology_public_health"
    LIVED_EXPERIENCE_CRITICAL = "lived_experience_critical"


DISCIPLINE_LABELS: dict[str, str] = {
    Discipline.PSYCHIATRY.value: "Psychiatry & Clinical Medicine",
    Discipline.CLINICAL_PSYCHOLOGY.value: "Clinical Psychology",
    Discipline.NEUROSCIENCE_GENETICS.value: "Neuroscience & Genetics",
    Discipline.SOCIOLOGY_ANTHROPOLOGY.value: "Sociology & Anthropology",
    Discipline.PHILOSOPHY_OF_PSYCHIATRY.value: "Philosophy of Psychiatry",
    Discipline.EPIDEMIOLOGY_PUBLIC_HEALTH.value: "Epidemiology & Public Health",
    Discipline.LIVED_EXPERIENCE_CRITICAL.value: "Lived Experience & Critical Psychiatry",
}


class EpistemicTier(str, Enum):
    MAINSTREAM_CONSENSUS = "mainstream_consensus"
    ACTIVE_DEBATE = "active_debate"
    HETERODOX_MINORITY = "heterodox_minority"
    FRINGE_OR_DISCREDITED = "fringe_or_discredited"
    HISTORICAL = "historical"


class ReaderLevel(str, Enum):
    NOVICE = "novice"
    INTERMEDIATE = "intermediate"
    EXPERT = "expert"


class ResearchDepth(str, Enum):
    STANDARD = "standard"
    DEEP = "deep"
    SURVEY = "survey"


REPORT_MODULES: list[tuple[str, str]] = [
    ("validity_state_of_research", "State of Research & Construct Validity"),
    ("controversy_fault_lines", "Controversy & Epistemic Fault Lines"),
    ("biopsychosocial_balance", "Biopsychosocial Balance"),
    ("historical_trajectory", "Historical Trajectory & Paradigm Shifts"),
    ("interdisciplinary_interfaces", "Interdisciplinary Interfaces"),
    ("mainstream_vs_fringe", "Mainstream vs. Heterodox vs. Fringe Theories"),
    ("nosology_heterogeneity", "Nosology & Diagnostic Heterogeneity"),
    ("evidence_quality_replication", "Evidence Quality & Replication Health"),
    ("treatment_landscape", "Treatment & Intervention Landscape"),
    ("cross_cultural_demographic", "Cross-Cultural & Demographic Variance"),
    ("lived_experience_epistemic", "Lived-Experience & Epistemic Perspectives"),
]

REPORT_MODULE_IDS: list[str] = [m[0] for m in REPORT_MODULES]


# ---------------------------------------------------------------------------
# Graph & Nosology Models (Agent 1)
# ---------------------------------------------------------------------------


class NodeMetrics(BaseModel):
    degree: int = 0
    weighted_degree: float = 0.0
    betweenness: float = 0.0
    community: int = 0


class DiagnosisNode(BaseModel):
    id: str
    name: str
    short_name: str
    aliases: list[str] = Field(default_factory=list)
    cluster: DiagnosticCluster
    status: DiagnosisStatus = DiagnosisStatus.CORE_DSM_ICD
    dsm5_code: str = ""
    icd11_code: str = ""
    hitop_spectrum: str = ""
    prevalence_12m_pct: float | None = None
    prevalence_lifetime_pct: float | None = None
    prevalence_display: str = ""
    prevalence_rank: int = 999
    prevalence_source: str = ""
    short_summary: str = ""
    research_status: Literal["unresearched", "running", "researched", "failed"] = "unresearched"
    latest_run_id: str | None = None
    audit_score: float | None = None
    validity_index: float | None = None
    controversy_index: float | None = None
    bps_bio: float | None = None
    bps_psycho: float | None = None
    bps_social: float | None = None
    interdisciplinary_cohesion: float | None = None
    weird_pct: float | None = None
    paper_count: int = 0
    extracted_count: int = 0
    research_depth_score: float | None = None
    research_depth_tier: str = ""
    available_docs: dict[str, str] = Field(default_factory=dict)
    manifest_sha256: str = ""
    metrics: NodeMetrics = Field(default_factory=NodeMetrics)
    created_at: str = Field(default_factory=utc_now_iso)
    updated_at: str = Field(default_factory=utc_now_iso)


class ComorbidityEdge(BaseModel):
    id: str
    source_id: str
    target_id: str
    relationship_type: RelationshipType = RelationshipType.COMORBID_WITH
    likelihood_score: float = Field(ge=0.0, le=1.0, default=0.5)
    odds_ratio: float | None = None
    co_occurrence_pct: float | None = None
    directionality: Literal["bidirectional", "source_to_target", "target_to_source"] = "bidirectional"
    description: str = ""
    evidence_source: Literal["baseline_nosology", "literature_verified"] = "baseline_nosology"
    supporting_paper_ids: list[str] = Field(default_factory=list)
    updated_at: str = Field(default_factory=utc_now_iso)


# ---------------------------------------------------------------------------
# Literature & Extraction Models (Agents 2 & 3)
# ---------------------------------------------------------------------------


class PaperRecord(BaseModel):
    id: str
    diagnosis_id: str
    run_id: str
    title: str
    authors: list[str] = Field(default_factory=list)
    year: int | None = None
    venue: str = ""
    doi: str = ""
    openalex_id: str = ""
    pmid: str = ""
    pmcid: str = ""
    url: str = ""
    open_access_url: str = ""
    is_open_access: bool = False
    citation_count: int = 0
    primary_discipline: str = Discipline.PSYCHIATRY.value
    secondary_disciplines: list[str] = Field(default_factory=list)
    retrieval_track: str = "mainstream_clinical"
    study_type_hint: str = ""
    author_countries: list[str] = Field(default_factory=list)
    referenced_work_ids: list[str] = Field(default_factory=list)
    abstract: str = ""
    text_depth: Literal["full_text", "abstract_only", "metadata_only"] = "abstract_only"
    cached_text_path: str = ""
    relevance_score: float = 0.0
    relevance_tier: Literal[
        "core_primary",
        "comorbidity_interface",
        "manifestation_subtopic",
        "background_conceptual",
        "peripheral_off_topic",
    ] = "core_primary"
    relevance_reason: str = ""


class ExtractedFinding(BaseModel):
    dimension: str
    claim: str
    strength: Literal["strong", "moderate", "preliminary", "theoretical"] = "moderate"


class ExtractedTheory(BaseModel):
    theory_name: str
    tier: EpistemicTier = EpistemicTier.ACTIVE_DEBATE
    summary: str
    evidence_assessment: str = ""


class ExtractedComorbidity(BaseModel):
    condition_name: str
    odds_ratio: float | None = None
    co_occurrence_pct: float | None = None
    note: str = ""


class VerbatimExcerpt(BaseModel):
    quote: str
    context: str = ""
    verified: bool = False


class PaperExtraction(BaseModel):
    paper_id: str
    diagnosis_id: str
    run_id: str
    primary_discipline: str = Discipline.PSYCHIATRY.value
    secondary_disciplines: list[str] = Field(default_factory=list)
    epistemic_tier: EpistemicTier = EpistemicTier.MAINSTREAM_CONSENSUS
    study_design: str = "review"
    sample_size: int | None = None
    population_region: str = "unknown"
    bps_bio: float = Field(ge=0.0, le=1.0, default=0.34)
    bps_psycho: float = Field(ge=0.0, le=1.0, default=0.33)
    bps_social: float = Field(ge=0.0, le=1.0, default=0.33)
    validity_stance: Literal["supportive", "mixed_critical", "skeptical", "not_addressed"] = "not_addressed"
    controversy_themes: list[str] = Field(default_factory=list)
    key_findings: list[ExtractedFinding] = Field(default_factory=list)
    fringe_or_heterodox_theories: list[ExtractedTheory] = Field(default_factory=list)
    comorbidity_mentions: list[ExtractedComorbidity] = Field(default_factory=list)
    verbatim_excerpts: list[VerbatimExcerpt] = Field(default_factory=list)
    model_used: str = ""
    prompt_version: str = "ext-v1"


# ---------------------------------------------------------------------------
# Bibliometric & Data Analysis Models (Agent 5)
# ---------------------------------------------------------------------------


class DecadePoint(BaseModel):
    decade: str
    total: int
    by_discipline: dict[str, int] = Field(default_factory=dict)


class CitationBridge(BaseModel):
    source_discipline: str
    target_discipline: str
    citation_share: float
    count: int


class CitationMatrixData(BaseModel):
    disciplines: list[str]
    matrix: list[list[float]]  # normalized row proportions (source -> target)
    raw_counts: list[list[int]]
    self_citation_rates: dict[str, float] = Field(default_factory=dict)
    cross_discipline_index: float = 0.0  # 0..100 higher = more cross-talk
    isolated_disciplines: list[str] = Field(default_factory=list)
    strongest_bridges: list[CitationBridge] = Field(default_factory=list)
    resolved_reference_edges: int = 0
    note: str = ""


class BPSBreakdown(BaseModel):
    bio: float
    psycho: float
    social: float


class ResearchDepthBreakdown(BaseModel):
    """Transparent 0-100 multi-dimensional research depth score & component audit."""

    score: float = Field(ge=0.0, le=100.0)
    tier: Literal["Comprehensive", "Substantial", "Moderate", "Foundational", "Preliminary"]
    corpus_scale_pts: float = 0.0  # /30 (log-scaled saturation reaching 30 at ~300+ papers)
    deep_extraction_pts: float = 0.0  # /20 (up to 40+ deeply extracted papers)
    full_text_pts: float = 0.0  # /15 (up to 15+ OA full-text works)
    disciplinary_breadth_pts: float = 0.0  # /15 (7 disciplines: 1.0 for >=5 works, 0.45 for 1-4)
    citation_graph_pts: float = 0.0  # /10 (log-scaled resolved cross-discipline reference edges)
    context_audit_pts: float = 0.0  # /10 (5 pts global timeline + 5 pts independent audit)
    papers_scanned: int = 0
    papers_deep_extracted: int = 0
    full_text_count: int = 0
    disciplines_covered: int = 0
    disciplines_well_covered: int = 0
    resolved_reference_edges: int = 0
    has_global_timeline: bool = False
    is_audited: bool = False


class AnalysisArtifact(BaseModel):
    diagnosis_id: str
    run_id: str
    corpus_stats: dict[str, Any] = Field(default_factory=dict)
    publication_timeline: list[DecadePoint] = Field(default_factory=list)
    discipline_counts: dict[str, int] = Field(default_factory=dict)
    citation_matrix: CitationMatrixData
    bps_overall: BPSBreakdown | None = None
    bps_by_discipline: dict[str, BPSBreakdown] = Field(default_factory=dict)
    bps_by_era: dict[str, BPSBreakdown] = Field(default_factory=dict)
    evidence_pyramid: dict[str, int] = Field(default_factory=dict)
    weird_analysis: dict[str, Any] = Field(default_factory=dict)
    epistemic_distribution: dict[str, int] = Field(default_factory=dict)
    validity_index: float | None = None  # 0..100 (None until extractions exist)
    controversy_index: float | None = None  # 0..100 (None until extractions exist)
    research_depth: ResearchDepthBreakdown | None = None
    comorbidity_updates: list[dict[str, Any]] = Field(default_factory=list)
    computed_at: str = Field(default_factory=utc_now_iso)


# ---------------------------------------------------------------------------
# Synthesis & Multi-Tier Narrative Models (Agent 4)
# ---------------------------------------------------------------------------


class DisciplinePerspective(BaseModel):
    discipline: str
    framing: str
    primary_methods: str
    blind_spots: str
    key_citations: list[str] = Field(default_factory=list)


class TheoryComparisonRow(BaseModel):
    theory_name: str
    tier: EpistemicTier
    core_claim: str
    evidence_status: str
    mainstream_response: str
    citations: list[str] = Field(default_factory=list)


class ReportModuleContent(BaseModel):
    module_id: str
    title: str
    summary_takeaway: str
    novice_md: str
    intermediate_md: str
    expert_md: str
    key_citations: list[str] = Field(default_factory=list)
    discipline_perspectives: list[DisciplinePerspective] = Field(default_factory=list)
    theory_comparisons: list[TheoryComparisonRow] = Field(default_factory=list)


class TieredSummary(BaseModel):
    novice: str
    intermediate: str
    expert: str


class DiagnosisReport(BaseModel):
    diagnosis_id: str
    run_id: str
    executive_summary: TieredSummary
    validity_index: float
    controversy_index: float
    bps_overall: BPSBreakdown
    interdisciplinary_cohesion: float
    modules: list[ReportModuleContent]
    generated_at: str = Field(default_factory=utc_now_iso)
    model_used: str = ""
    prompt_version: str = "syn-v1"
    revision_count: int = 0


# ---------------------------------------------------------------------------
# Independent Audit Models (Agent 6)
# ---------------------------------------------------------------------------


class ClaimSpotCheck(BaseModel):
    module_id: str
    claim: str
    cited_paper_id: str
    verdict: Literal["supported", "partially_supported", "overstated", "unsupported"]
    note: str


class MechanicalAuditChecks(BaseModel):
    citations_total: int = 0
    citations_valid: int = 0
    invalid_citation_ids: list[str] = Field(default_factory=list)
    citation_pass_rate: float = 1.0
    quotes_total: int = 0
    quotes_verified: int = 0
    quote_pass_rate: float = 1.0
    all_modules_present: bool = True
    missing_modules: list[str] = Field(default_factory=list)
    all_tiers_present: bool = True
    disciplinary_coverage_count: int = 0
    missing_disciplines: list[str] = Field(default_factory=list)
    full_text_ratio: float = 0.0


class EpistemicAuditChecks(BaseModel):
    claim_spot_checks: list[ClaimSpotCheck] = Field(default_factory=list)
    disciplinary_balance_score: float = 80.0
    disciplinary_balance_note: str = ""
    fringe_fairness_score: float = 80.0
    fringe_fairness_note: str = ""
    tier_consistency_score: float = 80.0
    tier_consistency_note: str = ""


class AuditScorecard(BaseModel):
    diagnosis_id: str
    run_id: str
    overall_score: float
    grade: Literal["A", "B", "C", "D"]
    mechanical: MechanicalAuditChecks
    epistemic: EpistemicAuditChecks
    flagged_caveats: list[str] = Field(default_factory=list)
    limitations: list[str] = Field(default_factory=list)
    auto_repaired: bool = False
    total_cost_usd: float = 0.0
    stage_costs: dict[str, float] = Field(default_factory=dict)
    models_used: dict[str, str] = Field(default_factory=dict)
    audited_at: str = Field(default_factory=utc_now_iso)


# ---------------------------------------------------------------------------
# Pipeline Run & API Request/Response Models
# ---------------------------------------------------------------------------


class KeyTakeaway(BaseModel):
    dimension_id: str
    title: str
    takeaway: str
    citations: list[str] = Field(default_factory=list)


class CoreHubReport(BaseModel):
    """Concise Executive Overview & Reference Hub powering `main.md` + `core_tables.json`."""

    diagnosis_id: str
    run_id: str
    overview_md: str
    key_takeaways: list[KeyTakeaway] = Field(default_factory=list)
    discipline_perspectives: list[DisciplinePerspective] = Field(default_factory=list)
    theory_comparisons: list[TheoryComparisonRow] = Field(default_factory=list)
    validity_index: float = 50.0
    controversy_index: float = 50.0
    bps_overall: BPSBreakdown = Field(default_factory=lambda: BPSBreakdown(bio=0.34, psycho=0.33, social=0.33))
    interdisciplinary_cohesion: float = 0.0
    generated_at: str = Field(default_factory=utc_now_iso)
    model_used: str = ""
    prompt_version: str = "hub-v1"
    revision_count: int = 0


class TierModuleContent(BaseModel):
    module_id: str
    title: str
    summary_takeaway: str
    body_md: str
    key_citations: list[str] = Field(default_factory=list)


class TierReport(BaseModel):
    """Dedicated on-demand explanation page (`novice.md`, `intermediate.md`, or `expert.md`)."""

    diagnosis_id: str
    run_id: str
    tier: ReaderLevel
    executive_summary_md: str
    modules: list[TierModuleContent] = Field(default_factory=list)
    based_on_main_sha256: str = ""
    generated_at: str = Field(default_factory=utc_now_iso)
    model_used: str = ""
    prompt_version: str = "tier-v1"
    revision_count: int = 0


class DocumentEntry(BaseModel):
    doc_type: Literal["main", "bibliography", "analysis", "novice", "intermediate", "expert", "audit"]
    status: Literal["not_generated", "generating", "preliminary", "ready", "stale", "failed"] = "not_generated"
    file: str = ""
    sha256: str = ""
    word_count: int = 0
    generated_at: str = ""
    audit_score: float | None = None
    audit_grade: Literal["A", "B", "C", "D"] | None = None
    source_bib_sha256: str = ""
    source_bib_paper_count: int | None = None
    source_main_sha256: str = ""
    source_analysis_sha256: str = ""
    stale_reason: str = ""


class DossierManifest(BaseModel):
    schema_version: int = 2
    diagnosis_id: str
    run_id: str = ""
    updated_at: str = Field(default_factory=utc_now_iso)
    manifest_sha256: str = ""
    research_level: Literal["unresearched", "preliminary", "core_hub", "complete_with_tiers"] = "unresearched"
    paper_count: int = 0
    extracted_count: int = 0
    full_text_count: int = 0
    validity_index: float | None = None
    controversy_index: float | None = None
    bps_overall: BPSBreakdown | None = None
    interdisciplinary_cohesion: float | None = None
    weird_pct: float | None = None
    research_depth_score: float | None = None
    research_depth_tier: str = ""
    audit_score: float | None = None
    audit_grade: Literal["A", "B", "C", "D"] | None = None
    documents: dict[str, DocumentEntry] = Field(default_factory=dict)


class ScopedAuditRecord(BaseModel):
    diagnosis_id: str
    base: AuditScorecard | None = None
    tiers: dict[str, AuditScorecard] = Field(default_factory=dict)


class ResearchRun(BaseModel):
    run_id: str
    diagnosis_id: str
    depth: ResearchDepth = ResearchDepth.STANDARD
    max_cost_usd: float = 1.00
    job_type: Literal["core", "tier", "full", "ingest"] = "core"
    target_tier: ReaderLevel | None = None
    parent_run_id: str | None = None
    status: Literal["queued", "running", "completed", "failed"] = "queued"
    current_stage: str = "queued"
    progress_pct: int = 0
    stage_status: dict[str, str] = Field(default_factory=dict)
    total_cost_usd: float = 0.0
    error_message: str = ""
    started_at: str = Field(default_factory=utc_now_iso)
    completed_at: str | None = None


class StartResearchRequest(BaseModel):
    depth: ResearchDepth = ResearchDepth.STANDARD
    max_cost_usd: float | None = Field(default=None, gt=0, le=10, allow_inf_nan=False)
    start_from_stage: Literal["discovery", "extraction", "analysis", "synthesis", "audit"] | None = None
    include_tiers: bool = False


class GenerateTierRequest(BaseModel):
    max_cost_usd: float | None = Field(default=None, gt=0, le=10, allow_inf_nan=False)
    force: bool = False


class RefreshRequest(BaseModel):
    target: Literal["all_stale", "analysis", "main", "novice", "intermediate", "expert", "audit"] = "all_stale"
    max_cost_usd: float | None = Field(default=None, gt=0, le=10, allow_inf_nan=False)


class AddDiagnosisRequest(BaseModel):
    name: str = Field(min_length=2, max_length=140)
    notes: str = ""
