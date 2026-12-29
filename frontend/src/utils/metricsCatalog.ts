/**
 * Authoritative methodology & transparency definitions for every quantitative metric
 * in Nosology Atlas. Powers inline hover/focus info popovers and the deep Methodology Modal.
 */

export type MetricId =
  | 'validity_index'
  | 'controversy_index'
  | 'bps_balance'
  | 'interdisciplinary_cohesion'
  | 'research_depth_score'
  | 'citation_matrix'
  | 'silo_index'
  | 'asymmetric_boundary'
  | 'bps_framing_divergence'
  | 'publication_timeline'
  | 'bps_by_discipline'
  | 'bps_by_era'
  | 'epistemic_spectrum'
  | 'evidence_pyramid'
  | 'weird_bias'
  | 'comorbidity_likelihood'
  | 'audit_trust_score'
  | 'citation_pass_rate'
  | 'quote_verification'
  | 'disciplinary_balance'
  | 'fringe_fairness';

export interface MetricDefinition {
  id: MetricId;
  title: string;
  shortWhat: string;
  shortFormula: string;
  caveat: string;
  hasDeepModal: boolean;
  detailedFormula?: string;
  interpretationGuide?: { range: string; meaning: string }[];
  philosophicalCaveats?: string[];
  dataSource?: string;
}

export const METRICS_CATALOG: Record<MetricId, MetricDefinition> = {
  research_depth_score: {
    id: 'research_depth_score',
    title: 'Research Depth Score (0–100)',
    shortWhat:
      'Measures how deeply and broadly this diagnosis has been surveyed, extracted, and audited across disciplines — NOT whether the diagnosis itself is valid.',
    shortFormula:
      '30 pts Corpus Scale (log to 300+ papers) + 20 pts Deep Extraction (to 40+) + 15 pts OA Full Text (to 15+) + 15 pts 4-Approach × 17-Discipline Breadth + 10 pts Citation Graph Density + 10 pts Timeline & Audit.',
    caveat:
      'Rare or historical constructs with smaller published literatures naturally score lower on Corpus Scale even when exhaustively surveyed.',
    hasDeepModal: true,
    detailedFormula:
      'Score = CorpusScale(/30) + DeepExtraction(/20) + FullText(/15) + DisciplinaryBreadth(/15) + CitationGraph(/10) + ContextAudit(/10)\n\n' +
      '• Corpus Scale: 30 × min(1, ln(1 + papers_scanned) / ln(301))\n' +
      '• Deep Extraction: 20 × min(1, papers_extracted / 40)\n' +
      '• OA Full Text: 15 × min(1, full_text_count / 15)\n' +
      '• Approach & Field Breadth (/15): 7.5 pts across the 4 Broad Epistemic Approaches (Biological, Psychological, Social, Philosophical: 1.0 if ≥5 works, 0.5 if 1–4) + 7.5 pts for granular subfield diversity across 17 Disciplines (saturating at 10 well-covered fields)\n' +
      '• Citation Graph Density: 10 × min(1, ln(1 + resolved_edges) / ln(1201))\n' +
      '• Longitudinal & Audit Rigor: +5 for ≥4-decade global timeline + 5 for independent Agent 6 audit.',
    interpretationGuide: [
      { range: '85–100 (Comprehensive)', meaning: '200–300+ verified works spanning all 4 Broad Approaches and 10+ distinct disciplines, dense empirical citation graph, deep verbatim extraction, and independent audit.' },
      { range: '70–84 (Substantial)', meaning: 'Strong cross-approach corpus with verified extraction & audit; minor gaps in specialized humanities/social subfields.' },
      { range: '50–69 (Moderate)', meaning: 'Meaningful literature survey and citation analytics, typically preliminary or narrower disciplinary coverage.' },
      { range: '30–49 (Foundational)', meaning: 'Initial indexed bibliography and metadata analytics; deep extraction and narrative audit pending.' },
      { range: '0–29 (Preliminary)', meaning: 'Sparse corpus or newly seeded diagnosis awaiting deep discovery.' },
    ],
    philosophicalCaveats: [
      'A high Research Depth Score reflects breadth of meta-research coverage, never epistemic certainty about a construct.',
      'Historically deprecated or culturally contested conditions may have smaller PubMed/OpenAlex footprints than heavily pharmaceuticalized DSM categories, reflecting institutional funding asymmetries rather than scholarly unimportance.',
    ],
    dataSource: 'Deterministic Agent 5 computation over OpenAlex, NCBI PubMed/PMC, SEP, and Agent 3/6 artifacts.',
  },

  validity_index: {
    id: 'validity_index',
    title: 'Construct Validity Index (0–100)',
    shortWhat:
      'Summarizes the balance of supportive vs. critical vs. skeptical validity stances among the deeply extracted scholarly literature on this construct.',
    shortFormula:
      'Mean stance score across extracted papers addressing validity (supportive = 85, mixed/critical = 52, skeptical = 18), clamped to [5, 95] (capped at ≤35 for declassified historical constructs).',
    caveat:
      'Reflects scholarly consensus within the sampled multidisciplinary corpus — NOT an objective biological truth gauge.',
    hasDeepModal: true,
    detailedFormula:
      'ValidityIndex = clamp(5, 95, mean(w_i for paper i where validity_stance ≠ "not_addressed"))\n' +
      'Weights: supportive = 85.0 | mixed_critical = 52.0 | skeptical = 18.0\n' +
      'Calibration rule: For declassified historical constructs (status = "historical"), raw_validity is capped at ≤35.0.',
    interpretationGuide: [
      { range: '75–95', meaning: 'Broad empirical & clinical support for construct utility, though heterogeneity or biomarker debates may remain.' },
      { range: '50–74', meaning: 'Mixed/contested construct validity — recognized clinically, but facing substantial psychometric, dimensional (HiTOP), or philosophical critique.' },
      { range: '25–49', meaning: 'Heavily contested, emerging, or boundary-unstable construct lacking consensus diagnostic validity.' },
      { range: '5–24', meaning: 'Historically retired, declassified, or widely rejected as an independent diagnostic kind.' },
    ],
    philosophicalCaveats: [
      'In philosophy of psychiatry (Kendler, Zachar, Cooper, Haslam), "validity" is plural: clinical utility, inter-rater reliability, predictive validity, and biological natural-kind status routinely diverge.',
      'Because our corpus intentionally stratifies philosophy, sociology, and critical psychiatry alongside medicine, Validity Index values are intentionally more critical than biomedical-only literature averages.',
    ],
    dataSource: 'Deterministic Agent 5 aggregation over Agent 3 verified PaperExtraction records.',
  },

  controversy_index: {
    id: 'controversy_index',
    title: 'Controversy & Debate Index (0–100)',
    shortWhat:
      'Quantifies how actively contested a diagnosis is across nosology, etiology, overdiagnosis/medicalization, and competing theoretical paradigms.',
    shortFormula:
      '(Share of extracted papers classified as active debate / heterodox / fringe, mixed-critical / skeptical, or flagging ≥2 controversy themes) × 85 + up to +15 fringe/heterodox theory bonus.',
    caveat:
      'High controversy does not mean a condition is "unreal" — widely real conditions like ADHD, depression, and schizophrenia generate fierce debate over mechanisms, boundaries, and treatment.',
    hasDeepModal: true,
    detailedFormula:
      'ContestedShare = (# extracted papers with epistemic_tier ∈ {active_debate, heterodox_minority, fringe_or_discredited} OR validity_stance ∈ {mixed_critical, skeptical} OR len(controversy_themes) ≥ 2) / N_extracted\n' +
      'FringeBonus = min(15.0, total_heterodox_or_fringe_theories_extracted × 1.5)\n' +
      'ControversyIndex = clamp(10, 95, ContestedShare × 85.0 + FringeBonus)',
    interpretationGuide: [
      { range: '75–95', meaning: 'Intense multi-disciplinary conflict over diagnostic boundaries, etiology, medicalization, or legitimacy.' },
      { range: '50–74', meaning: 'Substantial ongoing scholarly debate across competing explanatory paradigms or dimensional reforms.' },
      { range: '25–49', meaning: 'Moderate debate focused primarily on subtyping, treatment optimization, or measurement.' },
      { range: '10–24', meaning: 'Relatively settled consensus with minimal cross-disciplinary dispute.' },
    ],
    philosophicalCaveats: [
      'Separates epistemological/nosological dispute from human suffering: intense controversy often centers on how distress is categorized and treated rather than whether distress exists.',
      'Stratified retrieval deliberately includes philosophy and critical psychiatry, preventing biomedical consensus from masking active external debates.',
    ],
    dataSource: 'Deterministic Agent 5 calculation over Agent 3 PaperExtraction annotations.',
  },

  bps_balance: {
    id: 'bps_balance',
    title: 'Biopsychosocial (BPS) Balance',
    shortWhat:
      'Shows the average relative causal weight placed on Biological (genes/brain/physiology), Psychological (cognition/affect/development), vs. Social/Structural (culture/trauma/inequality/institutions) factors.',
    shortFormula:
      'Mean normalized (bps_bio, bps_psycho, bps_social) across all deeply extracted papers, normalized so Bio + Psy + Soc = 100%.',
    caveat:
      'Reflects how researchers frame causality in the literature — not a fixed biological "nature vs. nurture" ratio.',
    hasDeepModal: true,
    detailedFormula:
      'For each extracted paper i, Agent 3 assigns causal emphasis weights (b_i, p_i, s_i) ∈ [0, 1] summing to 1.0.\n' +
      'Corpus BPS = (mean(b_i), mean(p_i), mean(s_i)), re-normalized to 100%.\n' +
      'Computed overall, rolled up across the 4 Broad Epistemic Approaches, stratified by all 17 granular disciplines, and tracked across publication eras (Pre-2000, 2000–2014, 2015–Present).',
    philosophicalCaveats: [
      'Philosophers of science note that biological, psychological, and social processes interact dynamically (e.g., epigenetics, predictive processing, Hacking’s looping effects) and are rarely cleanly additive.',
      'Comparing BPS profiles across approaches and granular disciplines exposes paradigm blind spots far more clearly than the overall average alone.',
    ],
    dataSource: 'Agent 3 per-paper BPS annotation aggregated deterministically by Agent 5.',
  },

  interdisciplinary_cohesion: {
    id: 'interdisciplinary_cohesion',
    title: 'Interdisciplinary Cohesion (0–100)',
    shortWhat:
      'Measures what percentage of symmetrically classified outgoing citations cross epistemic boundaries (either between the 4 Broad Approaches or across all 17 Granular Disciplines).',
    shortFormula:
      '(Off-diagonal resolved citation links / Total classified citation links) × 100 — computed symmetrically at both 4-Approach and 17-Discipline levels.',
    caveat:
      'High cohesion can still hide stark one-way asymmetries (e.g., Philosophical works citing Biological works heavily while Biological works rarely cite Philosophical works back).',
    hasDeepModal: true,
    detailedFormula:
      'Let M[i][j] be the count of symmetrically classified references from papers in field i to cited works classified in field j (excluding unclassified edges and search-track hints).\n\n' +
      'TotalEdges = Σ_i Σ_j M[i][j]\n' +
      'CrossEdges = Σ_{i ≠ j} M[i][j]\n' +
      'Cohesion = (CrossEdges / TotalEdges) × 100\n' +
      'SiloIndex = 100 − Cohesion',
    interpretationGuide: [
      { range: '65–100', meaning: 'High cross-field traffic; papers routinely draw on evidence outside their home paradigm.' },
      { range: '40–64', meaning: 'Moderate cross-talk — typically dense clinical-neuroscience exchange alongside isolated humanities/social silos.' },
      { range: '0–39', meaning: 'Heavily siloed literature where fields primarily cite within their own journals and conceptual frameworks.' },
    ],
    philosophicalCaveats: [
      'Citation counts measure formal bibliographic engagement, not conceptual understanding or charitable engagement — a discipline may cite another solely to critique or dismiss it.',
      'Symmetric title+venue classification without retrieval-track hints ensures citing and cited papers are evaluated on identical metadata.',
    ],
    dataSource: 'Empirical OpenAlex `referenced_works` & Europe PMC `/references` resolution via Agent 5.',
  },

  citation_matrix: {
    id: 'citation_matrix',
    title: 'Empirical Citation Matrix (4×4 Approaches & 17×17 Disciplines)',
    shortWhat:
      'Row-normalized heatmap showing, for each citing approach or discipline (row), what share of its resolved references point to each target (column).',
    shortFormula:
      'Cell(i → j) = M[i][j] / Σ_k M[i][k], where rows sum to 100%. Diagonal cells (i = j) show intra-field self-citation.',
    caveat:
      'Both citing and cited works are classified identically from title & venue metadata without search-track hints; unclassified references are transparently excluded.',
    hasDeepModal: true,
    detailedFormula:
      'Each cataloged paper’s OpenAlex `referenced_works` and Europe PMC `/references` IDs are classified symmetrically across 17 distinct granular disciplines (separating Neuroscience from Genetics, Sociology from Anthropology, Epidemiology from Public Health, etc.) and rolled up into the 4 Broad Epistemic Approaches (Biological, Psychological, Social, Philosophical).\n' +
      'Row proportion P(j | i) = raw_count(i → j) / total_outgoing_resolved(i).\n' +
      'Any field with self-citation rate P(i | i) ≥ 72% is flagged as an isolated silo.',
    philosophicalCaveats: [
      'Humanities and philosophy works often cite monographs/books whose references are less completely indexed in OpenAlex/Europe PMC than journal articles, potentially understating philosophy’s total citation footprint.',
    ],
    dataSource: 'OpenAlex Works API + Europe PMC Reference Lists.',
  },

  silo_index: {
    id: 'silo_index',
    title: 'Disciplinary Silo Index (0–100%)',
    shortWhat:
      'The complement of Cohesion: the share of resolved citations that stay strictly within the citing paper’s own approach or discipline.',
    shortFormula: 'Silo Index = 100 − Cohesion = (Diagonal citations / All classified citations) × 100.',
    caveat: 'High self-citation can reflect specialized technical methodology (e.g., GWAS in Genetics) OR epistemic insularity.',
    hasDeepModal: false,
  },

  asymmetric_boundary: {
    id: 'asymmetric_boundary',
    title: 'Asymmetric Citation Boundary (One-Way Wall)',
    shortWhat:
      'Exposes invisible one-way citation walls between two approaches or disciplines A and B — where A reads and cites B heavily, while B barely cites A back.',
    shortFormula:
      'Asymmetry Gap (pp) = |Share(A → B) − Share(B → A)| × 100, paired with Ratio = Share(A → B) / Share(B → A).',
    caveat:
      'A large gap reveals an asymmetric epistemic interface (e.g., Philosophy engaging Psychiatry without reciprocal uptake) that is usually invisible from inside the dominant paradigm.',
    hasDeepModal: true,
    detailedFormula:
      'For every unordered pair {A, B} with ≥10 combined resolved citations:\n' +
      '• Outgoing share A → B = M[A][B] / Σ_k M[A][k]\n' +
      '• Reciprocal share B → A = M[B][A] / Σ_k M[B][k]\n' +
      '• Asymmetry Gap (percentage points) = |Share(A → B) − Share(B → A)| × 100\n' +
      'Computed separately for both the 4×4 Broad Approach matrix and the 17×17 Granular Discipline matrix.',
    philosophicalCaveats: [
      'From a philosophy-of-science outside view, asymmetric walls often mark epistemic hierarchy: "upstream" biomedical fields treat conceptual, sociological, and lived-experience critiques as external commentary rather than constitutive evidence.',
      'Comparing row-normalized outgoing shares rather than raw counts alone adjusts for differences in total publication volume.',
    ],
    dataSource: 'Aggregated across all 100 conditions from symmetric OpenAlex/Europe PMC citation matrices.',
  },

  bps_framing_divergence: {
    id: 'bps_framing_divergence',
    title: 'BPS Framing Divergence (0–100)',
    shortWhat:
      'Quantifies how sharply the represented disciplines disagree with one another on whether a condition is primarily biological, psychological, or social/structural.',
    shortFormula:
      'Mean population standard deviation across disciplines for Bio, Psycho, and Social shares, scaled linearly onto 0–100 (mean SD × 300, clamped at 100).',
    caveat:
      'High divergence signals an ontological clash across fields — e.g., Genetics/Neuroscience scoring 80% Biological while Sociology/Critical Psychiatry scores 75% Social.',
    hasDeepModal: true,
    detailedFormula:
      'Let D be the set of represented disciplines (|D| ≥ 2) with average BPS vectors (b_d, p_d, s_d).\n' +
      'mean_sd = (pstdev({b_d}) + pstdev({p_d}) + pstdev({s_d})) / 3\n' +
      'FramingDivergence = min(100, mean_sd × 300.0)\n' +
      '(A theoretical maximum where disciplines sit at opposite vertices of the BPS simplex yields mean_sd ≈ 0.33 → 100.)',
    philosophicalCaveats: [
      'Low divergence can mean genuine cross-disciplinary convergence OR that only closely allied biomedical/psychological disciplines have studied the condition.',
    ],
    dataSource: 'Deterministic Agent 5 computation across per-discipline BPS averages.',
  },

  publication_timeline: {
    id: 'publication_timeline',
    title: 'Historical Research Volume by Decade',
    shortWhat:
      'Shows how global scholarly attention to this diagnosis expanded, peaked, or declined from pre-1970 through the 2020s.',
    shortFormula:
      'Global OpenAlex `group_by=publication_year` counts for title/abstract matches aggregated into decades (with PubMed fallback when unavailable).',
    caveat:
      'Reflects total indexed scholarly volume growth as well as diagnostic naming shifts (e.g., DSM-III 1980, DSM-5 2013); older pre-1980 works are under-indexed digitally.',
    hasDeepModal: false,
  },

  bps_by_discipline: {
    id: 'bps_by_discipline',
    title: 'Biopsychosocial Framing by Discipline',
    shortWhat:
      'Compares the average Biological / Psychological / Social causal weighting within each of the 7 disciplines separately.',
    shortFormula: 'Mean normalized (Bio, Psy, Soc) across extracted papers grouped by primary discipline.',
    caveat: 'Small sample sizes in sparse disciplines (1–3 extracted papers) increase variance.',
    hasDeepModal: false,
  },

  bps_by_era: {
    id: 'bps_by_era',
    title: 'Historical Framing Shift by Era',
    shortWhat:
      'Tracks whether scholarly causal framing shifted toward biological, psychological, or social explanations across Pre-2000, 2000–2014, and 2015–Present.',
    shortFormula: 'Mean normalized (Bio, Psy, Soc) across extracted papers grouped by publication year era.',
    caveat: 'Captures shifts in the sampled corpus rather than an exhaustive historical census of all pre-2000 monographs.',
    hasDeepModal: false,
  },

  epistemic_spectrum: {
    id: 'epistemic_spectrum',
    title: 'Epistemic Spectrum of Literature',
    shortWhat:
      'Categorizes deeply extracted works across five epistemic positions: Mainstream Consensus, Active Debate, Heterodox Minority, Fringe/Discredited, and Historical.',
    shortFormula: 'Counts of Agent 3 `epistemic_tier` classifications across all deeply extracted works.',
    caveat:
      'Classifications distinguish evidential standing without treating mainstream consensus as infallible or heterodox critique as fringe.',
    hasDeepModal: false,
  },

  evidence_pyramid: {
    id: 'evidence_pyramid',
    title: 'Evidence Quality & Study Design Mix',
    shortWhat:
      'Distribution of methodological designs across all surveyed papers (meta-analyses, RCTs, GWAS, neuroimaging, cohorts, qualitative, philosophical, and historical work).',
    shortFormula:
      'Canonicalized counts using Agent 3 `study_design` for extracted papers and deterministic title/abstract/MeSH design classification for surveyed works.',
    caveat:
      'Philosophical, qualitative, and historical works answer conceptual and social questions that RCTs cannot — lower position on a clinical pyramid does not mean lower scholarly value.',
    hasDeepModal: false,
  },

  weird_bias: {
    id: 'weird_bias',
    title: 'WEIRD Geographic Research Bias',
    shortWhat:
      'Measures what share of geolocated papers originate from WEIRD countries (Western, Educated, Industrialized, Rich, Democratic — Henrich et al.).',
    shortFormula:
      'WEIRD % = (Papers with 1st-author institution in 23 WEIRD ISO-2 countries / Total papers with known institution country) × 100.',
    caveat:
      'Uses first-author institutional country metadata as a proxy; cross-cultural field studies led by Western universities are counted as WEIRD-led.',
    hasDeepModal: true,
    detailedFormula:
      'WEIRD ISO-2 set (23 countries): US, CA, GB, IE, AU, NZ, DE, FR, NL, BE, LU, CH, AT, SE, NO, DK, FI, IS, ES, PT, IT, GR, IL.\n\n' +
      'WEIRD % = (weird_papers / (weird_papers + non_weird_papers)) × 100\n' +
      'Papers without OpenAlex/PubMed institutional country codes are reported separately as "unlocated" rather than imputed.',
    philosophicalCaveats: [
      'A 80%+ WEIRD concentration means diagnostic criteria, symptom checklists, and therapeutic norms are overwhelmingly calibrated on North American and Western European populations.',
      'Cross-cultural psychiatry highlights how distress idioms (e.g., somatic vs. affective presentation) vary substantially outside WEIRD institutions.',
    ],
    dataSource: 'OpenAlex `authorships[].institutions[].country_code` and PubMed affiliation metadata.',
  },

  comorbidity_likelihood: {
    id: 'comorbidity_likelihood',
    title: 'Comorbidity & Overlap Likelihood',
    shortWhat:
      'Normalized 0–100% strength of clinical co-occurrence or nosological linkage between two diagnoses.',
    shortFormula:
      'Derived from literature-extracted median Odds Ratio (0.35 + 0.25·ln(1+OR)), co-occurrence % (0.35 + 0.6·pct), or curated epidemiological baseline.',
    caveat:
      'High comorbidity in DSM/ICD frequently reflects overlapping symptom criteria and shared latent dimensions (HiTOP) rather than two wholly independent diseases.',
    hasDeepModal: false,
  },

  audit_trust_score: {
    id: 'audit_trust_score',
    title: 'Agent 6 Independent Trust Score (0–100)',
    shortWhat:
      'Composite reliability grade combining deterministic mechanical verification (citations, verbatim quotes, module coverage) with a skeptical fresh-context epistemic audit.',
    shortFormula:
      'Weighted blend of Layer 1 Mechanical Gates (citation validity, verbatim quote pass rate, structural completeness) and Layer 2 Independent Epistemic scores (claim spot-checks, balance, fringe fairness, analytical consistency).',
    caveat:
      'Measures faithful grounding of the synthesis in its cited literature — NOT endorsement of any single school of psychiatry.',
    hasDeepModal: true,
    detailedFormula:
      'Layer 1 (Deterministic Python Gates):\n' +
      '• Citation Pass Rate: 100% of [P-...] tags must resolve to verified catalog entries (hard commit gate).\n' +
      '• Verbatim Quote Rate: Exact normalized substring match against cached source text.\n' +
      '• Structural Completeness (required sections & takeaways present).\n\n' +
      'Layer 2 (Independent Fresh-Context Agent 6):\n' +
      '• Claim-to-Source Spot Checks (supported / partially_supported / overstated / unsupported).\n' +
      '• Disciplinary Balance (0–100), Mainstream vs. Fringe Fairness (0–100), and Analytical Consistency (0–100).\n\n' +
      'Grades: A (≥88) · B (75–87.9) · C (60–74.9) · D (<60).',
    dataSource: 'Programmatic Python gates + independent fresh-context Agent 6 review.',
  },

  citation_pass_rate: {
    id: 'citation_pass_rate',
    title: 'Verified Citation Pass Rate',
    shortWhat:
      'Percentage of inline [P-...] citation tags in the dossier that match a real, verified paper in this diagnosis’s bibliography.',
    shortFormula: '(Valid [P-...] citations / Total [P-...] citations) × 100. Hard gate requires 100% before commit.',
    caveat: 'Guarantees zero fabricated paper IDs; claim accuracy is separately audited by Agent 6 spot-checks.',
    hasDeepModal: false,
  },

  quote_verification: {
    id: 'quote_verification',
    title: 'Programmatic Verbatim Quote Verification',
    shortWhat:
      'Percentage of extracted direct quotes programmatically verified as exact substrings inside the cached open-access full text or abstract.',
    shortFormula: '(Substring-verified quotes / Total extracted quotes) × 100 via whitespace/punctuation-normalized exact match.',
    caveat: 'Any paraphrased or hallucinated quote automatically fails verification and is hidden from rendered dossiers.',
    hasDeepModal: false,
  },

  disciplinary_balance: {
    id: 'disciplinary_balance',
    title: 'Disciplinary Balance Audit Score',
    shortWhat:
      'Independent auditor rating (0–100) of whether biomedical, psychological, social, philosophical, and lived-experience perspectives are weighed fairly.',
    shortFormula: 'Scored 0–100 by fresh-context Agent 6 against the corpus’s disciplinary distribution and blind-spot disclosure.',
    caveat: 'Penalizes reports that let psychiatry/neuroscience speak unchallenged or fail to disclose sparse humanities/social coverage.',
    hasDeepModal: false,
  },

  fringe_fairness: {
    id: 'fringe_fairness',
    title: 'Mainstream vs. Fringe Fairness Score',
    shortWhat:
      'Independent auditor rating (0–100) of whether contested, heterodox, and fringe theories are accurately distinguished from mainstream consensus without strawmanning or false equivalence.',
    shortFormula: 'Scored 0–100 by fresh-context Agent 6 reviewing the Theory Comparison table and overview framing.',
    caveat: 'Rewards charitable articulation of competing theories alongside rigorous evidential grading.',
    hasDeepModal: false,
  },
};
