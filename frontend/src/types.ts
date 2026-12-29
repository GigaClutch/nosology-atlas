export type EpistemicApproach = 'biological' | 'psychological' | 'social' | 'philosophical';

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
export type ResearchDepth = 'standard' | 'deep' | 'survey';
export type DocType = 'main' | 'bibliography' | 'analysis' | 'novice' | 'intermediate' | 'expert' | 'audit';
export type DocStatus = 'not_generated' | 'preliminary' | 'generating' | 'ready' | 'stale' | 'failed';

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
  interdisciplinary_cohesion?: number | null;
  weird_pct?: number | null;
  paper_count?: number;
  extracted_count?: number;
  research_depth_score?: number | null;
  research_depth_tier?: string;
  metrics: NodeMetrics;
  available_docs?: Record<string, string>;
  manifest_sha256?: string;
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
    approaches?: Record<string, string>;
    disciplines: Record<string, string>;
    discipline_to_approach?: Record<string, string>;
    approach_disciplines?: Record<string, string[]>;
    report_modules: { id: string; title: string }[];
    total_diagnoses: number;
    total_edges: number;
    researched_count: number;
    preliminary_count?: number;
  };
}

export interface HealthPayload {
  status: string;
  static_mode: boolean;
  llm_provider: string;
  llm_configured: boolean;
  models: { fast: string; synthesis: string; audit: string };
  defaults: { standard_max_cost_usd: number; deep_max_cost_usd: number };
  counts: { diagnoses: number; researched: number; preliminary?: number; edges: number };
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
  canonical_design?: string;
  author_countries: string[];
  abstract: string;
  text_depth: 'full_text' | 'abstract_only' | 'metadata_only';
  relevance_score?: number;
  relevance_tier?:
    | 'core_primary'
    | 'comorbidity_interface'
    | 'manifestation_subtopic'
    | 'background_conceptual'
    | 'peripheral_off_topic';
  relevance_reason?: string;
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

export interface ResearchDepthBreakdown {
  score: number;
  tier: 'Comprehensive' | 'Substantial' | 'Moderate' | 'Foundational' | 'Preliminary';
  corpus_scale_pts: number;
  deep_extraction_pts: number;
  full_text_pts: number;
  disciplinary_breadth_pts: number;
  citation_graph_pts: number;
  context_audit_pts: number;
  papers_scanned: number;
  papers_deep_extracted: number;
  full_text_count: number;
  disciplines_covered: number;
  disciplines_well_covered: number;
  resolved_reference_edges: number;
  has_global_timeline: boolean;
  is_audited: boolean;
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
    bps_framing_divergence?: number;
  };
  publication_timeline: DecadePoint[];
  discipline_counts: Record<string, number>;
  approach_counts?: Record<string, number>;
  citation_matrix: CitationMatrixData;
  approach_matrix?: CitationMatrixData | null;
  bps_overall: BPSBreakdown | null;
  bps_by_discipline: Record<string, BPSBreakdown>;
  bps_by_approach?: Record<string, BPSBreakdown>;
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
  validity_index: number | null;
  controversy_index: number | null;
  research_depth?: ResearchDepthBreakdown | null;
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
  job_type?: 'core' | 'tier' | 'ingest';
  target_tier?: ReaderLevel | null;
  parent_run_id?: string | null;
  status: 'queued' | 'running' | 'completed' | 'failed';
  current_stage: string;
  progress_pct: number;
  stage_status: Record<string, string>;
  total_cost_usd: number;
  error_message: string;
  started_at: string;
  completed_at: string | null;
}

// ---------------------------------------------------------------------------
// Split Per-Document Types
// ---------------------------------------------------------------------------

export interface DocumentEntry {
  doc_type: DocType;
  status: DocStatus;
  file: string;
  sha256: string;
  word_count: number;
  generated_at: string;
  audit_score: number | null;
  audit_grade: 'A' | 'B' | 'C' | 'D' | null;
  source_bib_sha256?: string;
  source_bib_paper_count?: number | null;
  source_main_sha256?: string;
  source_analysis_sha256?: string;
  stale_reason?: string;
}

export interface DossierManifest {
  schema_version: number;
  diagnosis_id: string;
  run_id: string;
  updated_at: string;
  manifest_sha256: string;
  research_level: 'unresearched' | 'preliminary' | 'core_hub' | 'complete_with_tiers';
  paper_count: number;
  extracted_count?: number;
  full_text_count: number;
  validity_index: number | null;
  controversy_index: number | null;
  bps_overall: BPSBreakdown | null;
  interdisciplinary_cohesion: number | null;
  weird_pct?: number | null;
  research_depth_score?: number | null;
  research_depth_tier?: string;
  audit_score: number | null;
  audit_grade: 'A' | 'B' | 'C' | 'D' | null;
  documents: Record<string, DocumentEntry>;
}

export interface KeyTakeaway {
  dimension_id: string;
  title: string;
  takeaway: string;
  citations: string[];
}

export interface CoreHubReport {
  diagnosis_id: string;
  run_id: string;
  overview_md: string;
  key_takeaways: KeyTakeaway[];
  discipline_perspectives: DisciplinePerspective[];
  theory_comparisons: TheoryComparisonRow[];
  validity_index: number;
  controversy_index: number;
  bps_overall: BPSBreakdown;
  interdisciplinary_cohesion: number;
  generated_at: string;
  model_used: string;
  prompt_version: string;
  revision_count: number;
}

export interface TierModuleContent {
  module_id: string;
  title: string;
  summary_takeaway: string;
  body_md: string;
  key_citations: string[];
}

export interface TierReport {
  diagnosis_id: string;
  run_id: string;
  tier: ReaderLevel;
  executive_summary_md: string;
  modules: TierModuleContent[];
  based_on_main_sha256: string;
  generated_at: string;
  model_used: string;
  prompt_version: string;
  revision_count: number;
}

export interface ScopedAuditRecord {
  diagnosis_id: string;
  base: AuditScorecard | null;
  tiers: Record<string, AuditScorecard>;
}

export interface CitationIndexEntry {
  id: string;
  title: string;
  authors: string[];
  year: number | null;
  venue: string;
  doi: string;
  pmid?: string;
  pmcid?: string;
  url: string;
  open_access_url: string;
  primary_discipline: string;
  approach?: string;
  text_depth: string;
  citation_count: number;
  epistemic_tier?: EpistemicTier | null;
  study_design?: string;
  canonical_design?: string;
  quotes: string[];
}

export interface ManifestBundle {
  diagnosis: DiagnosisNode;
  manifest: DossierManifest;
  edges: ComorbidityEdge[];
  runs: ResearchRun[];
}

export interface MainPagePayload {
  page_type: 'main';
  diagnosis: DiagnosisNode;
  manifest: DossierManifest;
  status: DocStatus;
  hub: CoreHubReport | null;
  raw_md: string;
  edges: ComorbidityEdge[];
  citations_index: Record<string, CitationIndexEntry>;
  audit_base: AuditScorecard | null;
  runs: ResearchRun[];
}

export interface BibliographyPagePayload {
  page_type: 'bibliography';
  diagnosis: DiagnosisNode;
  manifest: DossierManifest;
  status: DocStatus;
  papers: PaperRecord[];
  extractions: PaperExtraction[];
  raw_md: string;
  citations_index: Record<string, CitationIndexEntry>;
}

export interface AnalysisPagePayload {
  page_type: 'analysis';
  diagnosis: DiagnosisNode;
  manifest: DossierManifest;
  status: DocStatus;
  preliminary: boolean;
  analysis: AnalysisArtifact | null;
  edges: ComorbidityEdge[];
  raw_md: string;
}

export interface TierPagePayload {
  page_type: ReaderLevel;
  tier: ReaderLevel;
  diagnosis: DiagnosisNode;
  manifest: DossierManifest;
  status: DocStatus;
  report: TierReport | null;
  raw_md: string;
  citations_index: Record<string, CitationIndexEntry>;
  audit: AuditScorecard | null;
}

export interface AuditPagePayload {
  page_type: 'audit';
  diagnosis: DiagnosisNode;
  manifest: DossierManifest;
  status: DocStatus;
  scoped_audit: ScopedAuditRecord | null;
  runs: ResearchRun[];
}

export type AnyPagePayload =
  | MainPagePayload
  | BibliographyPagePayload
  | AnalysisPagePayload
  | TierPagePayload
  | AuditPagePayload;

// ---------------------------------------------------------------------------
// Atlas-Wide Interdisciplinary Observatory Types (4 Approaches × 17 Disciplines)
// ---------------------------------------------------------------------------

export interface AggregatedMatrixBlock {
  disciplines: string[];
  matrix: number[][];
  raw_counts: number[][];
  row_totals: Record<string, number>;
  col_totals: Record<string, number>;
  self_citation_rates: Record<string, number>;
  cohesion: number;
  silo_index: number;
  total_edges: number;
}

export interface AsymmetricBoundaryItem {
  citing_discipline: string;
  cited_discipline: string;
  citing_to_cited_pct: number;
  cited_to_citing_pct: number;
  asymmetry_gap_pp: number;
  asymmetry_ratio: number;
  citing_to_cited_count: number;
  cited_to_citing_count: number;
  top_conditions: {
    id: string;
    name: string;
    a_to_b_pct: number;
    b_to_a_pct: number;
    gap_pp: number;
    a_to_b_count: number;
    b_to_a_count: number;
  }[];
}

export interface DisciplineProfileItem {
  discipline: string;
  label: string;
  approach?: string;
  disciplines?: string[];
  total_papers: number;
  share_of_atlas_pct: number;
  self_citation_pct: number;
  outgoing_refs: number;
  incoming_refs: number;
  avg_bps: { bio: number; psycho: number; social: number } | null;
  top_outgoing: { discipline: string; share_pct: number; count: number }[];
  top_incoming: { discipline: string; share_pct: number; count: number }[];
  top_conditions: { id: string; name: string; count: number }[];
  conditions_absent: number;
  conditions_sparse: number;
}

export interface ConditionEpistemicRow {
  id: string;
  name: string;
  short_name: string;
  cluster: string;
  status: DiagnosisStatus;
  prevalence_rank: number;
  prevalence_display: string;
  research_level: string;
  is_audited: boolean;
  paper_count: number;
  extracted_count: number;
  full_text_count: number;
  research_depth_score: number | null;
  research_depth_tier: string;
  cohesion: number | null;
  silo_index: number | null;
  approach_cohesion?: number | null;
  approach_silo_index?: number | null;
  resolved_reference_edges: number;
  validity_index: number | null;
  controversy_index: number | null;
  bps_bio: number | null;
  bps_psycho: number | null;
  bps_social: number | null;
  framing_divergence: number;
  weird_pct: number | null;
  audit_score: number | null;
  audit_grade: string | null;
  discipline_counts: Record<string, number>;
  approach_counts?: Record<string, number>;
  missing_outside_views: string[];
  perspectives: Record<string, { framing: string; methods: string; blind_spots: string }>;
}

export interface InterdisciplinaryAtlasPayload {
  generated_at: string;
  disciplines: string[];
  discipline_labels: Record<string, string>;
  approaches?: string[];
  approach_labels?: Record<string, string>;
  discipline_to_approach?: Record<string, string>;
  approach_disciplines?: Record<string, string[]>;
  summary: {
    total_conditions: number;
    audited_hubs: number;
    total_papers_scanned: number;
    total_papers_extracted: number;
    total_full_texts: number;
    total_resolved_citation_edges: number;
    global_cohesion: number;
    global_silo_index: number;
    approach_cohesion?: number;
    approach_silo_index?: number;
    mean_weird_pct: number;
    median_research_depth: number;
    mean_framing_divergence: number;
    widest_asymmetric_wall: AsymmetricBoundaryItem | null;
    widest_approach_wall?: AsymmetricBoundaryItem | null;
    citation_matrix_recalibration?: boolean;
    citation_matrix_recalibration_note?: string;
  };
  global_matrix: AggregatedMatrixBlock;
  cluster_matrices: Record<string, AggregatedMatrixBlock>;
  status_matrices: Record<string, AggregatedMatrixBlock>;
  asymmetric_boundaries: AsymmetricBoundaryItem[];
  discipline_profiles: DisciplineProfileItem[];
  approach_global_matrix?: AggregatedMatrixBlock;
  approach_cluster_matrices?: Record<string, AggregatedMatrixBlock>;
  approach_status_matrices?: Record<string, AggregatedMatrixBlock>;
  approach_asymmetric_boundaries?: AsymmetricBoundaryItem[];
  approach_profiles?: DisciplineProfileItem[];
  cluster_summaries: {
    cluster: string;
    condition_count: number;
    audited_count: number;
    papers_scanned: number;
    mean_cohesion: number | null;
    mean_weird_pct: number | null;
    mean_depth: number | null;
  }[];
  conditions: ConditionEpistemicRow[];
}
