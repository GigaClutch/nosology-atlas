export type DiagnosisStatus = 'core_dsm_icd' | 'contested_emerging' | 'historical';

export type RelationshipType =
  | 'COMORBID_WITH'
  | 'SYMPTOM_OVERLAP'
  | 'SPECTRUM_OF'
  | 'SUBTYPE_OF'
  | 'DIFFERENTIAL_BOUNDARY'
  | 'HISTORICAL_PREDECESSOR';

export type EpistemicTier =
  | 'mainstream_consensus'
  | 'active_debate'
  | 'heterodox_minority'
  | 'fringe_or_discredited'
  | 'historical';

export type ReaderLevel = 'novice' | 'intermediate' | 'expert';
export type ResearchDepth = 'standard' | 'deep';

export interface NodeMetrics {
  degree: number;
  weighted_degree: number;
  betweenness: number;
  community: number;
}

export interface DiagnosisNode {
  id: string;
  name: string;
  short_name: string;
  aliases: string[];
  cluster: string;
  status: DiagnosisStatus;
  dsm5_code: string;
  icd11_code: string;
  hitop_spectrum: string;
  prevalence_12m_pct: number | null;
  prevalence_lifetime_pct: number | null;
  prevalence_display: string;
  prevalence_rank: number;
  prevalence_source: string;
  short_summary: string;
  research_status: 'unresearched' | 'running' | 'researched' | 'failed';
  latest_run_id: string | null;
  audit_score: number | null;
  validity_index: number | null;
  controversy_index: number | null;
  bps_bio: number | null;
  bps_psycho: number | null;
  bps_social: number | null;
  metrics: NodeMetrics;
}

export interface ComorbidityEdge {
  id: string;
  source_id: string;
  target_id: string;
  relationship_type: RelationshipType;
  likelihood_score: number;
  odds_ratio: number | null;
  co_occurrence_pct: number | null;
  directionality: 'bidirectional' | 'source_to_target' | 'target_to_source';
  description: string;
  evidence_source: 'baseline_nosology' | 'literature_verified';
  supporting_paper_ids: string[];
}

export interface AtlasPayload {
  diagnoses: DiagnosisNode[];
  edges: ComorbidityEdge[];
  meta: {
    static_mode?: boolean;
    disciplines: Record<string, string>;
    report_modules: { id: string; title: string }[];
    total_diagnoses: number;
    total_edges: number;
    researched_count: number;
  };
}

export interface HealthPayload {
  status: string;
  static_mode: boolean;
  llm_provider: string;
  llm_configured: boolean;
  models: { fast: string; synthesis: string; audit: string };
  defaults: { standard_max_cost_usd: number; deep_max_cost_usd: number };
  counts: { diagnoses: number; researched: number; edges: number };
}

export interface PaperRecord {
  id: string;
  diagnosis_id: string;
  run_id: string;
  title: string;
  authors: string[];
  year: number | null;
  venue: string;
  doi: string;
  openalex_id: string;
  pmid: string;
  pmcid: string;
  url: string;
  open_access_url: string;
  is_open_access: boolean;
  citation_count: number;
  primary_discipline: string;
  secondary_disciplines: string[];
  retrieval_track: string;
  study_type_hint: string;
  author_countries: string[];
  abstract: string;
  text_depth: 'full_text' | 'abstract_only' | 'metadata_only';
}

export interface ExtractedFinding {
  dimension: string;
  claim: string;
  strength: 'strong' | 'moderate' | 'preliminary' | 'theoretical';
}

export interface ExtractedTheory {
  theory_name: string;
  tier: EpistemicTier;
  summary: string;
  evidence_assessment: string;
}

export interface VerbatimExcerpt {
  quote: string;
  context: string;
  verified: boolean;
}

export interface PaperExtraction {
  paper_id: string;
  primary_discipline: string;
  secondary_disciplines: string[];
  epistemic_tier: EpistemicTier;
  study_design: string;
  sample_size: number | null;
  population_region: string;
  bps_bio: number;
  bps_psycho: number;
  bps_social: number;
  validity_stance: 'supportive' | 'mixed_critical' | 'skeptical' | 'not_addressed';
  controversy_themes: string[];
  key_findings: ExtractedFinding[];
  fringe_or_heterodox_theories: ExtractedTheory[];
  verbatim_excerpts: VerbatimExcerpt[];
}

export interface BPSBreakdown {
  bio: number;
  psycho: number;
  social: number;
}

export interface CitationBridge {
  source_discipline: string;
  target_discipline: string;
  citation_share: number;
  count: number;
}

export interface CitationMatrixData {
  disciplines: string[];
  matrix: number[][];
  raw_counts: number[][];
  self_citation_rates: Record<string, number>;
  cross_discipline_index: number;
  isolated_disciplines: string[];
  strongest_bridges: CitationBridge[];
  resolved_reference_edges: number;
  note: string;
}

export interface DecadePoint {
  decade: string;
  total: number;
  by_discipline: Record<string, number>;
}

export interface AnalysisArtifact {
  diagnosis_id: string;
  run_id: string;
  corpus_stats: {
    total_papers: number;
    extracted_papers: number;
    full_text_count: number;
    abstract_only_count: number;
    full_text_pct: number;
    total_citations: number;
    median_citations: number;
    median_sample_size: number | null;
    empirical_with_sample_n: number;
    year_min: number | null;
    year_max: number | null;
  };
  publication_timeline: DecadePoint[];
  discipline_counts: Record<string, number>;
  citation_matrix: CitationMatrixData;
  bps_overall: BPSBreakdown;
  bps_by_discipline: Record<string, BPSBreakdown>;
  bps_by_era: Record<string, BPSBreakdown>;
  evidence_pyramid: Record<string, number>;
  weird_analysis: {
    weird_pct: number;
    non_weird_pct: number;
    unknown_geo_count: number;
    known_geo_count: number;
    by_region: Record<string, number>;
    top_countries: { country: string; count: number }[];
  };
  epistemic_distribution: Record<string, number>;
  validity_index: number;
  controversy_index: number;
  comorbidity_updates: {
    target_id: string;
    target_name: string;
    odds_ratio: number | null;
    co_occurrence_pct: number | null;
    likelihood_score: number;
    supporting_paper_count: number;
    supporting_paper_ids: string[];
  }[];
  computed_at: string;
}

export interface DisciplinePerspective {
  discipline: string;
  framing: string;
  primary_methods: string;
  blind_spots: string;
  key_citations: string[];
}

export interface TheoryComparisonRow {
  theory_name: string;
  tier: EpistemicTier;
  core_claim: string;
  evidence_status: string;
  mainstream_response: string;
  citations: string[];
}

export interface ReportModuleContent {
  module_id: string;
  title: string;
  summary_takeaway: string;
  novice_md: string;
  intermediate_md: string;
  expert_md: string;
  key_citations: string[];
  discipline_perspectives: DisciplinePerspective[];
  theory_comparisons: TheoryComparisonRow[];
}

export interface DiagnosisReport {
  diagnosis_id: string;
  run_id: string;
  executive_summary: {
    novice: string;
    intermediate: string;
    expert: string;
  };
  validity_index: number;
  controversy_index: number;
  bps_overall: BPSBreakdown;
  interdisciplinary_cohesion: number;
  modules: ReportModuleContent[];
  generated_at: string;
  model_used: string;
  prompt_version: string;
  revision_count: number;
}

export interface ClaimSpotCheck {
  module_id: string;
  claim: string;
  cited_paper_id: string;
  verdict: 'supported' | 'partially_supported' | 'overstated' | 'unsupported';
  note: string;
}

export interface AuditScorecard {
  diagnosis_id: string;
  run_id: string;
  overall_score: number;
  grade: 'A' | 'B' | 'C' | 'D';
  mechanical: {
    citations_total: number;
    citations_valid: number;
    invalid_citation_ids: string[];
    citation_pass_rate: number;
    quotes_total: number;
    quotes_verified: number;
    quote_pass_rate: number;
    all_modules_present: boolean;
    missing_modules: string[];
    all_tiers_present: boolean;
    disciplinary_coverage_count: number;
    missing_disciplines: string[];
    full_text_ratio: number;
  };
  epistemic: {
    claim_spot_checks: ClaimSpotCheck[];
    disciplinary_balance_score: number;
    disciplinary_balance_note: string;
    fringe_fairness_score: number;
    fringe_fairness_note: string;
    tier_consistency_score: number;
    tier_consistency_note: string;
  };
  flagged_caveats: string[];
  limitations: string[];
  auto_repaired: boolean;
  total_cost_usd: number;
  stage_costs: Record<string, number>;
  models_used: Record<string, string>;
  audited_at: string;
}

export interface ResearchRun {
  run_id: string;
  diagnosis_id: string;
  depth: ResearchDepth;
  max_cost_usd: number;
  status: 'queued' | 'running' | 'completed' | 'failed';
  current_stage: string;
  progress_pct: number;
  stage_status: Record<string, string>;
  total_cost_usd: number;
  error_message: string;
  started_at: string;
  completed_at: string | null;
}

export interface DossierBundle {
  diagnosis: DiagnosisNode;
  edges: ComorbidityEdge[];
  runs: ResearchRun[];
  active_run_id: string | null;
  papers: PaperRecord[];
  extractions: PaperExtraction[];
  analysis: AnalysisArtifact | null;
  report: DiagnosisReport | null;
  audit: AuditScorecard | null;
}
