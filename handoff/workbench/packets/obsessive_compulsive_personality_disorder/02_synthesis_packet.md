# WORKBENCH TASK — STAGE 2: EXECUTIVE HUB SYNTHESIS (`obsessive_compulsive_personality_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Ground every number and claim strictly in the Analytics & Verified Paper Catalog below.
- **Exact Output Path (write ONLY this file):** `outputs/obsessive_compulsive_personality_disorder/02_hub_draft.json`
- **Set `model_used`:** `"gemini-workbench"` (or your exact model name) and `"revision_count": 0`

---

# Agent 4 — Executive Hub Synthesis Specification (External Handoff)

## Role & Scope
You are **Agent 4 (Interdisciplinary Synthesis Agent)** for **Nosology Atlas**. You synthesize verified multi-disciplinary evidence from an explicit **interdisciplinary / philosophy-of-science outside perspective** — weighing biomedical, psychological, neuroscientific, sociological/anthropological, philosophical, epidemiological, and lived-experience accounts against each other without letting any single discipline speak unchallenged.

Your task is to read the **DIAGNOSIS PROFILE**, **AGENT 5 COMPUTED ANALYTICS**, and **VERIFIED PAPER CATALOG** below, and output a **single JSON object** representing the diagnosis's Executive Hub (`hub_draft.json`).

## Hard Rules (Checked Programmatically & By Independent Agent 6)
1. Return **ONLY** a valid JSON object `{ ... }` (no prose outside the JSON).
2. **100% CITATION FIDELITY (HARD GATE):**
   - Cite ONLY `[P-XXXXXXXXXX]` IDs that appear verbatim in the **VERIFIED PAPER CATALOG** below.
   - Use single-ID brackets like `[P-AAA1111111]` (you may place multiple back-to-back `[P-AAA1111111] [P-BBB2222222]`).
   - NEVER attach `[P-...]` to a statistic, theory, or claim unless THAT specific paper's digest explicitly states it!
   - If citing broad textbook/historical context not inside a specific corpus paper, frame it transparently as general nosological context WITHOUT misattributing a `[P-...]` tag.
3. **EXACT QUANTITATIVE & EPISTEMIC PRECISION (AUDIT-HARDENED):**
   - Every quantitative metric you mention (total papers surveyed, deep-extracted count, Research Depth Score, Validity Index, Controversy Index, Interdisciplinary Cohesion, WEIRD institutional %, BPS percentages) MUST match the exact numbers in **AGENT 5 COMPUTED ANALYTICS**.
   - Explicitly label Validity Index and Controversy Index as **corpus-derived indicators** (never objective biological truth scores).
   - **STRICT BPS DENOMINATOR RULE:** `bps_overall`, `bps_by_approach`, `bps_by_discipline`, `bps_by_era`, and `epistemic_distribution` are computed **ONLY over the `bps_denominator_n` deep-extracted papers** — NEVER describe them as properties of all `total_papers` surveyed! Always cite the exact extracted `n` alongside per-discipline/approach BPS percentages (e.g., `107 surveyed; 8 deep-extracted: 31.9% bio…`), and **NEVER claim a historical BPS trend from an era with `n < 3`**.
   - **TERMINOLOGY, NULL-RESULT & POLARITY FIDELITY:** Preserve exact clinical terms (e.g., "clinically significant change" vs. "remission"), include confidence intervals and sample design caveats (e.g., self-identified survey samples), NEVER frame an underpowered null association as evidence of absence ("rather than X"), and NEVER merge papers with opposite findings or invert a paper's stance under a shared clause.
4. **ALL 11 DIMENSIONS REQUIRED (`key_takeaways` must contain all 11 exact `dimension_id`s):**
   1. `validity_state_of_research`
   2. `controversy_fault_lines`
   3. `biopsychosocial_balance`
   4. `historical_trajectory`
   5. `interdisciplinary_interfaces`
   6. `mainstream_vs_fringe`
   7. `nosology_heterogeneity`
   8. `evidence_quality_replication`
   9. `treatment_landscape`
   10. `cross_cultural_demographic`
   11. `lived_experience_epistemic`
5. **INTERDISCIPLINARY COVERAGE IN `discipline_perspectives` (4 Broad Approaches × 17 Granular Disciplines):**
   - Provide **8–12 perspective entries** spanning **all 4 Broad Epistemic Approaches** (Biological: `psychiatry`, `neuroscience`, `genetics`, `psychopharmacology`; Psychological: `clinical_psychology`, `cognitive_psychology`, `developmental_psychology`; Social: `epidemiology`, `public_health`, `sociology`, `anthropology`, `history_of_psychiatry`; Philosophical & Critical: `philosophy_of_psychiatry`, `phenomenology`, `bioethics_law`, `critical_psychiatry`, `lived_experience`), prioritizing the granular disciplines represented in this diagnosis's corpus and never lumping distinct fields (e.g., separate `neuroscience` from `genetics`!).
   - For each discipline, articulate its **primary framing**, **preferred methods**, and **structural blind spots** (what is invisible from inside that discipline!). Explicitly disclose sparse or missing approaches/disciplines!
6. **MAINSTREAM VS. HETERODOX VS. FRINGE (`theory_comparisons`):**
   - Provide **4–6 distinct models/theories** spanning `mainstream_consensus`, `active_debate`, `heterodox_minority`, and (where relevant) `fringe_or_discredited` or `historical` — without strawmanning minority views or creating false equivalence with discredited claims.

## Exact JSON Schema
```json
{
  "model_used": "claude-opus-4-external (or gemini-2.5-pro-external)",
  "revision_count": 0,
  "overview_md": "3–4 rich, tightly cited scholarly paragraphs (~350–480 words) synthesizing the state of research, construct validity, biopsychosocial balance, key interdisciplinary boundaries/silos, WEIRD bias, and mainstream vs. heterodox tensions. Include inline [P-...] citations throughout.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "2–3 crisp, substantive sentences strictly grounded in the catalog with inline [P-...] citations.",
      "citations": ["P-XXXXXXXXXX", "P-YYYYYYYYYY"]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "2 sentences on how this discipline conceptualizes the diagnosis.",
      "primary_methods": "Key methods (e.g., DSM-5-TR/ICD-11 clinical trials, structured interviews).",
      "blind_spots": "1–2 concrete structural blind spots invisible from inside this discipline.",
      "key_citations": ["P-XXXXXXXXXX"]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Name of explanatory or nosological model",
      "tier": "mainstream_consensus",
      "core_claim": "1–2 concise sentences stating the model's thesis charitably.",
      "evidence_status": "Empirical/conceptual strength & key limitations.",
      "mainstream_response": "How mainstream psychiatry/psychology engages or critiques this model.",
      "citations": ["P-XXXXXXXXXX"]
    }
  ]
}
```

---

=== DIAGNOSIS PROFILE ===
Name: Obsessive-Compulsive Personality Disorder | Status: core_dsm_icd | Cluster: personality
DSM-5-TR: F60.5 | ICD-11: 6D11.4 (Anankastia) | HiTOP: Internalizing / Low Disinhibition (Compulsivity)
Prevalence: ~2.1–3.2% community (Rank #18; source: Volkert et al. / DSM-5-TR)
Summary: Rigid preoccupation with orderliness, perfectionism, and control; conceptually distinct from ego-dystonic OCD yet frequently conflated in popular usage.

=== AGENT 5 COMPUTED ANALYTICS (EXACT — DO NOT CONTRADICT) ===
{"corpus_stats": {"total_papers": 249, "extracted_papers": 44, "extracted_full_text_count": 6, "full_text_count": 20, "abstract_only_count": 228, "metadata_only_count": 1, "full_text_pct": 8.0, "total_citations": 13151, "median_citations": 23, "median_sample_size": 280, "empirical_with_sample_n": 26, "year_min": 1983, "year_max": 2027, "unclassified_reference_edges": 122, "bps_framing_divergence": 62.4, "extracted_evidence_pyramid": {"qualitative": 2, "philosophical_conceptual": 3, "review_or_commentary": 8, "epidemiological_cohort": 21, "rct": 1, "systematic_review": 4, "genetics_gwas": 2, "meta_analysis": 1, "neuroimaging": 2}}, "approach_counts_surveyed": {"biological": 155, "psychological": 44, "social": 39, "philosophical": 11}, "discipline_counts_surveyed": {"psychiatry": 118, "neuroscience": 16, "genetics": 12, "psychopharmacology": 9, "clinical_psychology": 40, "cognitive_psychology": 3, "developmental_psychology": 1, "epidemiology": 34, "public_health": 4, "sociology": 0, "anthropology": 0, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 7, "phenomenology": 3, "bioethics_law": 0, "critical_psychiatry": 0, "lived_experience": 1}, "cross_discipline_cohesion_score": 61.7, "cross_discipline_resolved_links": 230, "approach_cohesion_score": 43.0, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.524, "neuroscience": 0.1, "genetics": 0.429, "psychopharmacology": 0.207, "clinical_psychology": 0.491, "epidemiology": 0.059, "phenomenology": 0.0}, "strongest_citation_bridges": [{"source_discipline": "clinical_psychology", "target_discipline": "psychiatry", "citation_share": 0.351, "count": 20}, {"source_discipline": "psychiatry", "target_discipline": "clinical_psychology", "citation_share": 0.232, "count": 19}, {"source_discipline": "psychopharmacology", "target_discipline": "psychiatry", "citation_share": 0.379, "count": 11}, {"source_discipline": "genetics", "target_discipline": "psychiatry", "citation_share": 0.381, "count": 8}, {"source_discipline": "psychopharmacology", "target_discipline": "neuroscience", "citation_share": 0.276, "count": 8}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 249 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"philosophical": 9, "social": 9, "biological": 19, "psychological": 7}, "bps_n_by_discipline": {"lived_experience": 1, "phenomenology": 3, "history_of_psychiatry": 1, "public_health": 3, "psychiatry": 7, "philosophy_of_psychiatry": 5, "clinical_psychology": 4, "cognitive_psychology": 3, "neuroscience": 4, "genetics": 4, "epidemiology": 5, "psychopharmacology": 4}, "bps_n_by_era": {"2015–Present": 25, "2000–2014": 18, "Pre-2000": 1}, "bps_overall": {"bio": 0.382, "psycho": 0.447, "social": 0.171}, "bps_by_approach": {"biological": {"bio": 0.637, "psycho": 0.273, "social": 0.09}, "psychological": {"bio": 0.129, "psycho": 0.7, "social": 0.171}, "social": {"bio": 0.178, "psycho": 0.467, "social": 0.355}, "philosophical": {"bio": 0.244, "psycho": 0.6, "social": 0.156}}, "bps_by_discipline": {"lived_experience": {"bio": 0.05, "psycho": 0.55, "social": 0.4}, "phenomenology": {"bio": 0.35, "psycho": 0.55, "social": 0.1}, "history_of_psychiatry": {"bio": 0.25, "psycho": 0.55, "social": 0.2}, "public_health": {"bio": 0.1, "psycho": 0.417, "social": 0.483}, "psychiatry": {"bio": 0.327, "psycho": 0.511, "social": 0.162}, "philosophy_of_psychiatry": {"bio": 0.22, "psycho": 0.64, "social": 0.14}, "clinical_psychology": {"bio": 0.07, "psycho": 0.705, "social": 0.225}, "cognitive_psychology": {"bio": 0.207, "psycho": 0.693, "social": 0.1}, "neuroscience": {"bio": 0.88, "psycho": 0.085, "social": 0.035}, "genetics": {"bio": 0.775, "psycho": 0.17, "social": 0.055}, "epidemiology": {"bio": 0.21, "psycho": 0.48, "social": 0.31}, "psychopharmacology": {"bio": 0.8, "psycho": 0.145, "social": 0.055}}, "bps_by_era": {"Pre-2000": {"bio": 0.75, "psycho": 0.2, "social": 0.05}, "2000–2014": {"bio": 0.417, "psycho": 0.407, "social": 0.176}, "2015–Present": {"bio": 0.342, "psycho": 0.486, "social": 0.172}}, "evidence_pyramid": {"epidemiological_cohort": 44, "review_or_commentary": 139, "meta_analysis": 5, "rct": 6, "systematic_review": 8, "historical": 6, "neuroimaging": 4, "qualitative": 24, "genetics_gwas": 5, "philosophical_conceptual": 8}, "weird_analysis": {"weird_pct": 81.0, "non_weird_pct": 19.0, "unknown_geo_count": 28, "known_geo_count": 221, "by_region": {"North America": 90, "Western & Northern Europe": 55, "Southern & Eastern Europe": 25, "Middle East & North Africa": 15, "Oceania": 12, "Sub-Saharan Africa": 8, "East & Southeast Asia": 8, "South Asia": 4, "Latin America": 4}, "top_countries": [{"country": "US", "count": 83}, {"country": "GB", "count": 28}, {"country": "IT", "count": 19}, {"country": "AU", "count": 10}, {"country": "TR", "count": 9}, {"country": "ZA", "count": 8}, {"country": "CA", "count": 7}, {"country": "SE", "count": 6}, {"country": "CN", "count": 6}, {"country": "FR", "count": 5}]}, "epistemic_distribution": {"active_debate": 33, "historical": 1, "mainstream_consensus": 10}, "validity_index": 70.9, "controversy_index": 79.2, "literature_comorbidity_updates": [{"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.72, "supporting_paper_count": 3, "supporting_paper_ids": ["P-E6124C5F00", "P-E96E2CA369", "P-E3FBCE7DC3"], "description": "OCPD is described as commonly comorbid with MDD and associated with worse outcomes; the 117 of 250 with OCPD come from a selected treatment-refractory sample."}, {"target_id": "obsessive_compulsive_disorder", "target_name": "Obsessive-Compulsive Disorder", "odds_ratio": null, "co_occurrence_pct": 25.0, "likelihood_score": 0.5, "supporting_paper_count": 4, "supporting_paper_ids": ["P-AA76CED11F", "P-D147BA54ED", "P-BA5FF9B87A", "P-4FC556CB36"], "description": "The text states 75% of people with OCD do not have OCPD, implying about 25% of OCD clinical samples do."}, {"target_id": "misophonia", "target_name": "Misophonia", "odds_ratio": null, "co_occurrence_pct": 26.0, "likelihood_score": 0.51, "supporting_paper_count": 1, "supporting_paper_ids": ["P-765DCE11B4"], "description": "26% of misophonia subjects had comorbid traits of OCPD; the denominator is misophonia patients."}, {"target_id": "anorexia_nervosa", "target_name": "Anorexia Nervosa", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-A0B99B7C95"], "description": "Familial association: OCPD more prevalent among first-degree relatives of probands; not within-person co-occurrence."}]}

=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===
[P-765DCE11B4] Jager I, de Koning P et al. (2020). "Misophonia: Phenomenology, comorbidity and demographics in a large sample" — PloS one | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=575 | bps=(0.40/0.50/0.10) | val=not_addressed
  findings: (interdisciplinary_interfaces) In a misophonia clinic sample of 575, 148 (26%) had comorbid traits of OCPD, not necessarily the full disorder.; (evidence_quality_replication) The authors note possible selection and confirmation bias because this was a single-site study using their own criteria.
  quotes: "148 (26%) subjects had comorbid traits of obsessive-compulsive personality disorder" (OCPD traits in misophonia)
[P-1B01E53530] Skodol AE, Gunderson JG et al. (2002). "Functional impairment in patients with schizotypal, borderline, avoidant, or obsessive-compulsive personality disorder" — The American journal of psychiatry | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=668 | bps=(0.20/0.50/0.30) | val=supportive
  findings: (nosology_heterogeneity) Schizotypal and borderline patients had significantly more impairment at work, in relationships and at leisure than patients with OCPD or major depressive disor; (validity_state_of_research) Differences remained after covarying for demographic differences and comorbid axis I psychopathology.
  quotes: "These differences were found across assessment modalities and remained significant after covarying for demographic differences and comorbid axis I psychopatholo" (Robustness of impairment differences)
[P-FD73E60C78] McGlashan TH, Grilo CM et al. (2005). "Two-year prevalence and stability of individual DSM-IV criteria for schizotypal, borderline, avoidant, and obsessive-compulsive pe" — The American journal of psychiatry | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=474 | bps=(0.20/0.60/0.20) | val=mixed_critical
  findings: (nosology_heterogeneity) Rigidity and problems delegating were the most prevalent and least changeable OCPD criteria over two years; miserly and strict moral behaviors were the least pr; (validity_state_of_research) The patterns suggest that personality disorders are hybrids of traits and symptomatic behaviors.
  quotes: "These patterns suggest that personality disorders are hybrids of traits and symptomatic behaviors" (Hybrid model)
[P-E96E2CA369] Atroszko PA, Demetrovics Z et al. (2020). "Work Addiction, Obsessive-Compulsive Personality Disorder, Burn-Out, and Global Burden of Disease: Implications from the ICD-11" — International journal of environmental research and public h | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.10/0.40/0.50) | val=mixed_critical
  findings: (interdisciplinary_interfaces) Compulsive overworking in OCPD is closely related to work addiction, for which OCPD was suggested to be the major risk factor.; (evidence_quality_replication) There has been no systematic effort to investigate the role of OCPD in the consequences of occupational stress and high workload.
  quotes: "This compulsive overworking is closely related to the concept of work addiction" (Overlap with work addiction)
[P-DADDFD9923] Grant JE, Mooney ME et al. (2012). "Prevalence, correlates, and comorbidity of DSM-IV obsessive-compulsive personality disorder: results from the National Epidemiolog" — Journal of psychiatric research | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=43093 | bps=(0.25/0.35/0.40) | val=supportive
  findings: (validity_state_of_research) Lifetime prevalence of OCPD was 7.8% among 43,093 US adults, with the same rate in men and women.; (cross_cultural_demographic) OCPD was less common in younger adults, Asians and Hispanics and more common in people with a high school education or less.; (interdisciplinary_interfaces) After adjustment, current associations remained significant for all mood and anxiety disorders and lifetime personality disorders.
  quotes: "The prevalence of lifetime OCPD was 7.8%, with rates the same for men and women." (National prevalence)
[P-FA7E3BEE4B] Fineberg NA, Sharma P et al. (2007). "Does obsessive-compulsive personality disorder belong within the obsessive-compulsive spectrum?" — CNS spectrums | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.60/0.30/0.10) | val=mixed_critical
  findings: (controversy_fault_lines) The article critically examines whether OCPD belongs in the obsessive-compulsive spectrum, noting resemblance to OCD in phenomenology, comorbidity, neurocogniti
  quotes: "This article critically examines the nosological profile of OCPD with special reference to OCD and related disorders." (Nosological question)
[P-1581CB7785] Iakovina Koutoufa, Adrian F Furnham (2013). "Mental health literacy and obsessive–compulsive personality disorder" — Psychiatry Research | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.10/0.45/0.45) | val=not_addressed
  findings: (lived_experience_epistemic) The authors conclude that greater public awareness and psychoeducation are needed for people with OCPD to seek treatment successfully.
[P-265D1B2D8C] Allan E. Mallinger (2009). "The Myth of Perfection: Perfectionism in the Obsessive Personality" — American Journal of Psychotherapy | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.05/0.85/0.10) | val=supportive
  findings: (lived_experience_epistemic) The paper proposes a nuclear adaptive and defensive 'myth of perfection' in the obsessive personality.; (nosology_heterogeneity) It sets out the phenomenology of problematic perfectionism, including inhibition and excessive concern with detail.
  quotes: "Sets out the phenomenology of problematic perfectionism, including inhibition and excessive concern with detail." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-F98FABFE07] Fineberg NA, Reghunandanan S et al. (2014). "Obsessive-compulsive (anankastic) personality disorder: toward the ICD-11 classification" — Revista brasileira de psiquiatria (Sao Paulo, Brazil : 1999) | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.50/0.35/0.15) | val=mixed_critical
  findings: (nosology_heterogeneity) The paper weighs whether OCPD belongs with obsessive-compulsive and related disorders or personality disorders, using phenomenology, course, heritability, comor; (historical_trajectory) OCPD has historically been conceptualized as closely related to OCD.
  quotes: "Historically, OCPD has been conceptualized as bearing a close relationship with obsessive-compulsive disorder (OCD)." (Historical conceptualization)
[P-A899EA718F] Clemente MJ, Martins Silva AS et al. (2022). "A meta-analysis and meta-regression analysis of the global prevalence of obsessive-compulsive personality disorder" — Heliyon | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=89264 | bps=(0.30/0.40/0.30) | val=mixed_critical
  findings: (validity_state_of_research) Pooled global prevalence was 6.5% (95% CI 4.3-9.1%) across 46 articles and 89,264 individuals, with higher rates in clinical populations.; (cross_cultural_demographic) There was no gender-related effect, but prevalence may decrease with age.; (evidence_quality_replication) Current diagnostic tools may detect OCPD in cross-sectional assessment but not throughout a person's life.
  quotes: "There was no gender-related effect, but OCPD prevalence rates may decrease with age increase." (Demographic pattern)
[P-5D0C1BF339] Wheaton MG, Ward HE (2020). "Intolerance of uncertainty and obsessive-compulsive personality disorder" — Personality disorders | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=610 | bps=(0.10/0.80/0.10) | val=supportive
  findings: (interdisciplinary_interfaces) A self-identified OCPD group (n = 76) reported higher intolerance of uncertainty than a community sample (n = 534) after controlling for anxiety, depression, st; (lived_experience_epistemic) Intolerance of uncertainty significantly mediated the relationship between OCPD traits and reduced quality of life.
  quotes: "IU significantly mediated the relationship between OCPD traits and reduced quality of life" (Mediation of quality of life)
[P-F8ED33A0F1] Samuel DB, Balling CE et al. (2022). "The alternative model of personality disorder is inadequate for capturing obsessive-compulsive personality disorder" — Personality disorders | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.15/0.70/0.15) | val=mixed_critical
  findings: (controversy_fault_lines) The DSM-5 alternative model as a whole fails to account adequately for the broader features of OCPD, although rigid perfectionism relates highly to OCPD measure; (nosology_heterogeneity) The model lacks traits such as workaholism, excessive deliberation and moral scrupulousness.
  quotes: "the AMPD as a whole fails to adequately account for the broader features of the legacy OCPD construct" (Critique of the alternative model)
[P-FEFE2C271A] Seretis D, Hart CM et al. (2023). "Validity of a Revised Obsessive-Compulsive Personality Disorder (OCPD) Trait Profile and Its Relationship with Social Interaction " — Journal of personality assessment | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=1008 | bps=(0.15/0.65/0.20) | val=mixed_critical
  findings: (validity_state_of_research) In an online sample of 1008, rigid perfectionism captured the core phenomenology of OCPD, while restricted affectivity and intimacy avoidance were not conceptua; (nosology_heterogeneity) A revised trait profile adding anxiousness and workaholism showed good validity and was marked by social interaction anxiety and dysfunctional coping.
  quotes: "rigid perfectionism captured the core phenomenology of OCPD whereas restricted affectivity and intimacy avoidance were not conceptually related to the OCPD cons" (Trait content of the construct)
[P-9E67EC97E9] Amir‐Abbas Keshavarz‐Akhlaghi, Somayeh Azarnik et al. (2018). "Experience of Living With Patients With Obsessive-Compulsive Personality Disorder: A Qualitative Study" — Iranian Journal of Psychiatry and Behavioral Sciences | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=15 | bps=(0.05/0.55/0.40) | val=not_addressed
  findings: (lived_experience_epistemic) Interviews with 15 daughters of fathers with OCPD found severe mental pressure on the daughters; patients' own accounts were not recorded.; (treatment_landscape) The study recommends preventive support.
  quotes: "Recommends preventive support; it does not record patients' own accounts." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-34C9132790] Reinhardt P, Ellbin S et al. (2024). "Is the road to burnout paved with perfectionism? The prevalence of obsessive-compulsive personality disorder in a clinical longitu" — Journal of clinical psychology | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=84 | bps=(0.10/0.55/0.35) | val=supportive
  findings: (interdisciplinary_interfaces) Of 84 female patients with stress-related exhaustion, 40% fulfilled criteria for OCPD.; (validity_state_of_research) OCPD was associated with burnout and depression symptoms at baseline and over 7 years, but not with levels of anxiety.
  quotes: "No significant association between OCPD and levels of anxiety was observed." (Null anxiety association)
[P-4FC556CB36] Wheaton MG, Ward HE et al. (2022). "Obsessive-Compulsive Disorder With Co-Occurring Obsessive-Compulsive Personality Disorder: A Practice Focused Review" — Journal of cognitive psychotherapy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.20/0.70/0.10) | val=supportive
  findings: (nosology_heterogeneity) The review treats OCD and OCPD as two distinct but frequently comorbid conditions and discusses shared mechanisms that may link them.; (treatment_landscape) It addresses how comorbid OCPD may complicate cognitive-behavioral treatment for OCD.
  quotes: "including shared mechanisms that may drive the association between these two distinct conditions" (Shared mechanisms, distinct conditions)
[P-2E029FBF7D]  (2025). "Anankastic personality in historical and contemporary perspective: a literature review" — Psychiatria Polska | disc=Discipline.HISTORY_OF_PSYCHIATRY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=historical | design=review_or_commentary | n=None | bps=(0.25/0.55/0.20) | val=supportive
  findings: (historical_trajectory) The review roots OCPD in Janet's psychasthenia, Freud's anal character and Schneider's anankastia.; (validity_state_of_research) It describes OCPD as common yet rarely diagnosed, with frequent comorbidity.
  quotes: "Roots OCPD in Janet's psychasthenia, Freud's anal character and Schneider's anankastia." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-E0E1A635A4] McIntosh, Patricia, Paulson, Lauren (2019). "Mental Health Literacy of OCD and OCPD in a Rural Area" — Journal of Counseling Research and Practice | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=89 | bps=(0.10/0.40/0.50) | val=not_addressed
  findings: (cross_cultural_demographic) Among 89 rural participants, mental health literacy was low, specifically for OCPD.
[P-E6124C5F00] Steinhoff MF, Baudinet J et al. (2026). "Obsessive-compulsive personality disorder in radically open dialectical behavior therapy for treatment-refractory depression" — Personality disorders | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=rct | n=250 | bps=(0.05/0.85/0.10) | val=supportive
  findings: (treatment_landscape) In a secondary analysis of a 250-participant trial, those with OCPD (n=117) improved more in emotional approach coping and psychological flexibility with RO DBT; (evidence_quality_replication) OCPD did not moderate treatment effects; that moderation aim was added as an exploratory analysis and was not pre-registered.
  quotes: "with no significant differences observed for depression or interpersonal functioning" (Null effects on depression and interpersonal functioning) | "OCPD presence did not predict any outcomes within the RO DBT group, nor moderate the effect of treatment on outcomes" (No moderation by OCPD)
[P-25F2732ACE] Luca A, Cicero CE et al. (2022). "Obsessive-compulsive personality disorder in rapid eye movement sleep behavior disorder" — Scientific reports | disc=Discipline.NEUROSCIENCE (biological) | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=89 | bps=(0.85/0.10/0.05) | val=not_addressed
  findings: (interdisciplinary_interfaces) OCPD was more frequent in REM sleep behavior disorder patients (55.2%) than healthy controls (13.3%), and did not differ significantly from Parkinson's disease ; (biopsychosocial_balance) The authors suggest a possible common RBD-PD personality profile.
  quotes: "The most frequent PeDs was the Obsessive–Compulsive one (OCPeD)" (Most frequent personality disorder)
[P-717ECEAFAC] Cao W, Bao Y (2026). "Mediating Effects of Emotion Dysregulation and Negative Perfectionism on the Link Between Adverse Parenting and Obsessive-Compulsi" — Psychology research and behavior management | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=827 | bps=(0.03/0.72/0.25) | val=supportive
  findings: (biopsychosocial_balance) In 827 Chinese university students, adverse parenting was associated with OCPD features directly (beta 0.160) and through maladaptive emotion regulation and neg; (evidence_quality_replication) The design was cross-sectional with convenience sampling and self-reported features, although the authors use causal language.
  quotes: "This study adopted a cross-sectional design and multi-channel convenience sampling approach." (Design limitation)
[P-BA5FF9B87A] Martinovic D, Cernak M et al. (2025). "The Association Between Oral Health and the Tendencies to Obsessive-Compulsive Behavior in Biomedical Students-A Questionnaire Bas" — Medicina (Kaunas, Lithuania) | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=384 | bps=(0.05/0.75/0.20) | val=not_addressed
  findings: (interdisciplinary_interfaces) Among 384 biomedical students, those with higher OCPD tendencies had better oral health behaviour scores (8.0 vs. 7.0).; (evidence_quality_replication) The survey was cross-sectional, and the authors call for larger longitudinal studies.
  quotes: "though excessive rigidity may pose risks such as over-brushing" (Limits of adaptive rigidity)
[P-D6AD78AEBB] Alex R, Ferriter M et al. (2010). "Pharmacological interventions for obsessive-compulsive personality disorder" — The Cochrane database of systematic reviews | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=full_text
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.70/0.20/0.10) | val=mixed_critical
  findings: (treatment_landscape) This is a Cochrane review protocol setting out the aim of evaluating drug treatment for OCPD; it reports no results.; (validity_state_of_research) Background estimates put prevalence around 1% in community samples and 3% to 10% in clinical samples.; (nosology_heterogeneity) The classic distinction holds that OCD symptoms are egodystonic whereas OCPD traits are ego-syntonic.
  quotes: "This is the protocol for a review and there is no abstract." (Protocol status)
[P-30F49DBA29] Fineberg NA, Potenza MN et al. (2010). "Probing compulsive and impulsive behaviors, from animal models to endophenotypes: a narrative review" — Neuropsychopharmacology : official publication of the Americ | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.90/0.08/0.02) | val=not_addressed
  findings: (biopsychosocial_balance) The review proposes that failures of cortical control over fronto-striatal circuits may underpin impulsive and compulsive acts in disorders including OCPD.; (nosology_heterogeneity) Impulsivity and compulsivity each seem multidimensional and are mediated by overlapping as well as distinct neural substrates.
  quotes: "Impulsive or compulsive behaviors are mediated by overlapping as well as distinct neural substrates." (Overlapping and distinct substrates)
[P-65702D69E6] Nestadt G, Samuels J et al. (2000). "A family study of obsessive-compulsive disorder" — Archives of general psychiatry | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=None | bps=(0.75/0.15/0.10) | val=not_addressed
  findings: (biopsychosocial_balance) Lifetime OCD prevalence was higher in relatives of 80 OCD probands than in control relatives (11.7% vs 2.7%); the available text concerns OCD and reports nothin
  quotes: "Obsessions are more specific to the phenotype than are compulsions." (OCD phenotype specificity; not about OCPD)
[P-D9B1D73A75] Anderluh MB, Tchanturia K et al. (2003). "Childhood obsessive-compulsive personality traits in adult women with eating disorders: defining a broader eating disorder phenoty" — The American journal of psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=100 | bps=(0.35/0.55/0.10) | val=not_addressed
  findings: (interdisciplinary_interfaces) In a retrospective case-control study, the odds ratio for eating disorders rose by a factor of 6.9 for each additional childhood obsessive-compulsive personalit; (nosology_heterogeneity) Women with eating disorders who recalled childhood perfectionism and rigidity had higher later rates of OCPD and OCD than those who did not.
  quotes: "Childhood traits reflecting obsessive-compulsive personality appear to be important risk factors for the development of eating disorders" (Childhood traits and eating disorders)
[P-277F412C35] Skodol AE, Pagano ME et al. (2005). "Stability of functional impairment in patients with schizotypal, borderline, avoidant, or obsessive-compulsive personality disorde" — Psychological medicine | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=600 | bps=(0.15/0.50/0.35) | val=mixed_critical
  findings: (validity_state_of_research) Over two years, patients with borderline or obsessive-compulsive personality disorder showed no overall improvement in functioning.; (controversy_fault_lines) Diagnoses of personality disorder have shown considerable instability, whereas impairment, especially social, may be the enduring component.
  quotes: "Follow-up and follow-along studies have shown considerable diagnostic instability of PDs" (Diagnostic instability)
[P-A0B99B7C95] Strober M, Freeman R et al. (2007). "The association of anxiety disorders and obsessive compulsive personality disorder with anorexia nervosa: evidence from a family s" — The International journal of eating disorders | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=1221 | bps=(0.70/0.25/0.05) | val=not_addressed
  findings: (interdisciplinary_interfaces) First-degree relatives of probands with anorexia nervosa had higher prevalence of OCPD and several anxiety disorders than relatives of never-ill controls.; (biopsychosocial_balance) Anorexia nervosa may share familial liability factors with various anxiety phenotypes.
  quotes: "Anorexia nervosa may share familial liability factors in common with various anxiety phenotypes." (Shared familial liability)
[P-D147BA54ED] Cavedini P, Erzegovesi S et al. (1997). "Predictive value of obsessive-compulsive personality disorder in antiobsessional pharmacological treatment" — European neuropsychopharmacology : the journal of the Europe | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=30 | bps=(0.75/0.20/0.05) | val=not_addressed
  findings: (treatment_landscape) In 30 OCD patients given ten weeks of serotonin reuptake inhibitor treatment, the presence of OCPD predicted poorer response, as did the total number of persona
  quotes: "did predict poorer response to pharmacological treatment in OCD" (OCPD as predictor of response)
[P-8DA1DD199A] Fineberg NA, Day GA et al. (2015). "The neuropsychology of obsessive-compulsive personality disorder: a new analysis" — CNS spectrums | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=36 | bps=(0.55/0.40/0.05) | val=supportive
  findings: (biopsychosocial_balance) Twenty-one nonclinical people meeting OCPD criteria made more set-shifting errors and showed slower planning than 15 controls, while decision-making did not dif; (nosology_heterogeneity) The authors interpret the impairment profile as overlapping with that of OCD.
  quotes: "This profile of impairment overlaps with that of OCD" (Overlap with OCD profile)
[P-AA76CED11F] Mancebo MC, Eisen JL et al. (2005). "Obsessive compulsive personality disorder and obsessive compulsive disorder: clinical characteristics, diagnostic difficulties, an" — Annals of clinical psychiatry : official journal of the Amer | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.45/0.45/0.10) | val=mixed_critical
  findings: (nosology_heterogeneity) Using DSM-IV criteria, most people with OCD (75%) did not have OCPD, and most people with OCPD (80%) did not have OCD.; (controversy_fault_lines) The literature does not support either condition as a necessary or sufficient component of the other.
  quotes: "the literature does not support either one as a necessary or sufficient component of the other" (Boundary with OCD)
[P-D87672EB76] Pinto A, Teller J et al. (2022). "Obsessive-Compulsive Personality Disorder: A Review of Symptomatology, Impact on Functioning, and Treatment" — Focus (American Psychiatric Publishing) | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.20/0.65/0.15) | val=supportive
  findings: (validity_state_of_research) OCPD is described as one of the most common personality disorders, with estimated prevalence from 1.9% to 7.8%.; (treatment_landscape) There is little empirical research on treatment and no definitive empirically supported treatment.
  quotes: "there is no definitive empirically supported treatment for the condition" (Treatment gap)
[P-4F03A6B4AB] Jaffe AE, Deep-Soboslay A et al. (2014). "Genetic neuropathology of obsessive psychiatric syndromes" — Translational psychiatry | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=active_debate | design=genetics_gwas | n=None | bps=(0.95/0.03/0.02) | val=not_addressed
  findings: (biopsychosocial_balance) Prefrontal expression of 286 genes differed between controls and a combined OCD/OCPD/tic group (N=16), and of 6 genes between controls and eating disorder cases; (evidence_quality_replication) No clinical risk SNPs were associated with expression in the obsessive cohort, suggesting that larger samples or other brain regions may be required; OCPD was n
  quotes: "none of the clinical risk SNPs were among the eQTLs and none were significantly associated with gene expression within the broad obsessive cohort" (Null genetic association)
[P-E3FBCE7DC3] Diaconu G, Turecki G (2009). "Obsessive-compulsive personality disorder and suicidal behavior: evidence for a positive association in a sample of depressed pati" — The Journal of clinical psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=311 | bps=(0.30/0.55/0.15) | val=supportive
  findings: (interdisciplinary_interfaces) In a sample of 311, depressed patients with OCPD had more current and lifetime suicide ideation (P = .004) and more past attempts (P = .04) than comparison grou; (evidence_quality_replication) Limitations were the cross-sectional design, retrospective sample and limited generalizability.
  quotes: "Limitations of this study were its cross-sectional design, retrospective sample, and limited generalizability to the population at large." (Study limitations)
[P-D96FCCECBD] Dimaggio G, Carcione A et al. (2011). "Progressively promoting metacognition in a case of obsessive-compulsive personality disorder treated with metacognitive interperso" — Psychology and psychotherapy | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=qualitative | n=1 | bps=(0.02/0.83/0.15) | val=not_addressed
  findings: (treatment_landscape) Session transcripts from one good-outcome case are used to illustrate how metacognitive interpersonal therapy promotes metacognition in OCPD.; (evidence_quality_replication) Generalizing the procedure and testing it empirically are discussed as future steps.
  quotes: "Qualitative analysis of session transcript excerpts from a good-outcome case treated with metacognitive interpersonal therapy." (Single-case design)
[P-C50EBA3613] Lei H, Huang L et al. (2020). "Altered spontaneous brain activity in obsessive-compulsive personality disorder" — Comprehensive psychiatry | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=neuroimaging | n=74 | bps=(0.90/0.08/0.02) | val=supportive
  findings: (biopsychosocial_balance) In 37 patients and 37 controls, OCPD showed increased low-frequency activity in caudate, precuneus, insula and medial superior frontal gyrus and decreased activ; (evidence_quality_replication) Patients with comorbidity were excluded, cognition was not assessed and the analysis was cross-sectional.
  quotes: "The ALFF values in the left precuneus correlated with OCPD severity scores." (Severity correlate)
[P-C8D1F238D4] Riddle MA, Maher BS et al. (2016). "OBSESSIVE-COMPULSIVE PERSONALITY DISORDER: EVIDENCE FOR TWO DIMENSIONS" — Depression and anxiety | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=active_debate | design=genetics_gwas | n=844 | bps=(0.70/0.25/0.05) | val=mixed_critical
  findings: (nosology_heterogeneity) Factor analysis identified two OCPD dimensions, order/control and hoarding/indecision, in adults from OCD-affected families.; (biopsychosocial_balance) The hoarding/indecision factor was familial (rICC = .354) and showed modest linkage to a region on chromosome 10.
  quotes: "The results indicate two factors of OCPD, order/control and hoarding/indecision." (Two-dimensional structure)
[P-1159251B91] Marincowitz C, Lochner C et al. (2022). "The neurobiology of obsessive-compulsive personality disorder: a systematic review" — CNS spectrums | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.85/0.10/0.05) | val=mixed_critical
  findings: (biopsychosocial_balance) Across 49 articles, executive and flexibility deficits suggest a continuum with OCD, but neuroimaging implicating precuneus and amygdala suggests important diff; (evidence_quality_replication) No well-powered genetic studies of OCPD were found and data are insufficient for a comprehensive neurobiological model.
  quotes: "there are insufficient data on which to base a comprehensive model of the neurobiology of OCPD" (Limits of neurobiological evidence)
[P-039CE46976] Gecaite-Stonciene J, Lochner C et al. (2021). "Obsessive-Compulsive (Anankastic) Personality Disorder in the ICD-11: A Scoping Review" — Frontiers in psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.30/0.50/0.20) | val=supportive
  findings: (nosology_heterogeneity) Across 19 included articles, the ICD-11 anankastia domain overlapped with DSM-5 OCPD traits, and factor analyses supported its diagnostic validity.; (evidence_quality_replication) There is only some support for clinical utility, and further studies are needed.
  quotes: "There is some support for the clinical utility of the ICD-11 PD model of anankastia but further studies are needed" (Clinical utility)
[P-A2D4E93328] Gecaite-Stonciene J, Fineberg NA et al. (2020). "Mental Fatigue, But Not other Fatigue Characteristics, as a Candidate Feature of Obsessive Compulsive Personality Disorder in Pati" — International journal of environmental research and public h | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=85 | bps=(0.35/0.55/0.10) | val=not_addressed
  findings: (interdisciplinary_interfaces) In 85 patients with anxiety and mood disorders, OCPD was linked to mental fatigue (OR 1.27; 95% CI 1.02-1.58) but not to other fatigue dimensions or executive f
  quotes: "there was a significant link between OCPD and mental fatigue (OR, 1.27; 95% CI, 1.02 to 1.58; p = 0.033)" (Mental fatigue association)
[P-BFEE982B3B] Kılıçaslan AK (2025). "Orthorexia in obsessive-compulsive personality disorder: the impact of perfectionism and metacognition" — BMC psychiatry | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=146 | bps=(0.05/0.85/0.10) | val=supportive
  findings: (interdisciplinary_interfaces) Compared with 73 matched controls, 73 patients with OCPD scored higher on perfectionism, orthorexia and metacognitive activity and had lower BMIs.; (treatment_landscape) The authors suggest that metacognitive therapy may reduce orthorexic behaviours; the study did not test treatment.
  quotes: "metacognition was found to have a partial mediating effect on the relationship between perfectionism and orthorexia" (Partial mediation)
[P-2D7F158C1A] Arena L, Peñate W et al. (2025). "Gray and white matter alterations in Obsessive-Compulsive Personality Disorder: a data fusion machine learning approach" — Frontiers in human neuroscience | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=neuroimaging | n=64 | bps=(0.92/0.06/0.02) | val=supportive
  findings: (biopsychosocial_balance) In 30 people with OCPD and 34 controls, two gray matter networks and one white matter network differed, including Default Mode and Salience Network regions.; (evidence_quality_replication) The neural bases of OCPD are understudied, and the contribution of white matter abnormalities is still unclear.
  quotes: "unlike OCD, the neural bases of OCPD are understudied" (Evidence gap)
[P-89D5E326E1] Gecaite-Stonciene J, Williams T et al. (2022). "Efficacy and tolerability of pharmacotherapy for obsessive-compulsive personality disorder: a systematic review of randomized cont" — Expert opinion on pharmacotherapy | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.85/0.10/0.05) | val=not_addressed
  findings: (treatment_landscape) Only two randomized trials of pharmacotherapy were found: citalopram outperformed sertraline in depressed patients with comorbid OCPD (n = 71), and fluvoxamine ; (evidence_quality_replication) Risk of bias could not be assessed and findings have very low certainty.
  quotes: "Risk of bias and quality assessment of these studies was not possible, and findings have very low levels of certainty." (Certainty of evidence)
[P-DE2F0039ED]  (2012). "Obsessive–compulsive personality disorder: a review of current empirical findings" — Personality and Mental Health | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.34/0.33/0.33) | val=not_addressed
  findings: (evidence_quality_replication) The packet identifies this only as a review of empirical findings on OCPD; no specific finding is available because the abstract was not read.
