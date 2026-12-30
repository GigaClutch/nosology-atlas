# WORKBENCH TASK — STAGE 2: EXECUTIVE HUB SYNTHESIS (`paranoid_personality_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Ground every number and claim strictly in the Analytics & Verified Paper Catalog below.
- **Exact Output Path (write ONLY this file):** `outputs/paranoid_personality_disorder/02_hub_draft.json`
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
Name: Paranoid Personality Disorder | Status: core_dsm_icd | Cluster: personality
DSM-5-TR: F60.0 | ICD-11: 6D10 (Trait-based) | HiTOP: Thought Disorder / Antagonism
Prevalence: ~1.8–2.3% community (Rank #25; source: Volkert et al. / DSM-5-TR)
Summary: Pervasive distrust and suspiciousness of others' motives; illustrates difficulties separating maladaptive traits from adaptive hypervigilance in hostile environments.

=== AGENT 5 COMPUTED ANALYTICS (EXACT — DO NOT CONTRADICT) ===
{"corpus_stats": {"total_papers": 143, "extracted_papers": 44, "extracted_full_text_count": 8, "full_text_count": 19, "abstract_only_count": 120, "metadata_only_count": 4, "full_text_pct": 13.3, "total_citations": 3342, "median_citations": 7, "median_sample_size": 93, "empirical_with_sample_n": 28, "year_min": 1982, "year_max": 2026, "unclassified_reference_edges": 44, "bps_framing_divergence": 73.3, "extracted_evidence_pyramid": {"qualitative": 11, "philosophical_conceptual": 3, "review_or_commentary": 11, "epidemiological_cohort": 17, "neuroimaging": 1, "systematic_review": 1}}, "approach_counts_surveyed": {"biological": 95, "psychological": 22, "social": 19, "philosophical": 7}, "discipline_counts_surveyed": {"psychiatry": 74, "neuroscience": 3, "genetics": 13, "psychopharmacology": 5, "clinical_psychology": 16, "cognitive_psychology": 3, "developmental_psychology": 3, "epidemiology": 18, "public_health": 1, "sociology": 0, "anthropology": 0, "history_of_psychiatry": 0, "philosophy_of_psychiatry": 4, "phenomenology": 1, "bioethics_law": 1, "critical_psychiatry": 0, "lived_experience": 1}, "cross_discipline_cohesion_score": 68.5, "cross_discipline_resolved_links": 143, "approach_cohesion_score": 40.6, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.516, "neuroscience": 0.0, "genetics": 0.204, "clinical_psychology": 0.286, "phenomenology": 0.0}, "strongest_citation_bridges": [{"source_discipline": "genetics", "target_discipline": "psychiatry", "citation_share": 0.673, "count": 33}, {"source_discipline": "phenomenology", "target_discipline": "psychiatry", "citation_share": 0.4, "count": 8}, {"source_discipline": "psychiatry", "target_discipline": "clinical_psychology", "citation_share": 0.125, "count": 8}, {"source_discipline": "psychiatry", "target_discipline": "bioethics_law", "citation_share": 0.078, "count": 5}, {"source_discipline": "phenomenology", "target_discipline": "clinical_psychology", "citation_share": 0.2, "count": 4}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 143 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"philosophical": 4, "biological": 25, "psychological": 13, "social": 2}, "bps_n_by_discipline": {"lived_experience": 1, "psychiatry": 17, "phenomenology": 1, "clinical_psychology": 10, "cognitive_psychology": 2, "epidemiology": 2, "philosophy_of_psychiatry": 2, "genetics": 4, "developmental_psychology": 1, "neuroscience": 1, "psychopharmacology": 3}, "bps_n_by_era": {"2015–Present": 19, "2000–2014": 21, "Pre-2000": 4}, "bps_overall": {"bio": 0.312, "psycho": 0.444, "social": 0.244}, "bps_by_approach": {"biological": {"bio": 0.448, "psycho": 0.301, "social": 0.251}, "psychological": {"bio": 0.076, "psycho": 0.718, "social": 0.206}, "social": {"bio": 0.25, "psycho": 0.325, "social": 0.425}, "philosophical": {"bio": 0.263, "psycho": 0.5, "social": 0.237}}, "bps_by_discipline": {"lived_experience": {"bio": 0.05, "psycho": 0.55, "social": 0.4}, "psychiatry": {"bio": 0.325, "psycho": 0.378, "social": 0.297}, "phenomenology": {"bio": 0.0, "psycho": 0.85, "social": 0.15}, "clinical_psychology": {"bio": 0.079, "psycho": 0.719, "social": 0.202}, "cognitive_psychology": {"bio": 0.075, "psycho": 0.875, "social": 0.05}, "epidemiology": {"bio": 0.25, "psycho": 0.325, "social": 0.425}, "philosophy_of_psychiatry": {"bio": 0.5, "psycho": 0.3, "social": 0.2}, "genetics": {"bio": 0.623, "psycho": 0.145, "social": 0.232}, "developmental_psychology": {"bio": 0.05, "psycho": 0.4, "social": 0.55}, "neuroscience": {"bio": 0.9, "psycho": 0.08, "social": 0.02}, "psychopharmacology": {"bio": 0.767, "psycho": 0.15, "social": 0.083}}, "bps_by_era": {"Pre-2000": {"bio": 0.203, "psycho": 0.628, "social": 0.169}, "2000–2014": {"bio": 0.28, "psycho": 0.431, "social": 0.289}, "2015–Present": {"bio": 0.371, "psycho": 0.418, "social": 0.211}}, "evidence_pyramid": {"philosophical_conceptual": 7, "epidemiological_cohort": 29, "review_or_commentary": 70, "qualitative": 29, "rct": 1, "genetics_gwas": 1, "neuroimaging": 1, "historical": 4, "systematic_review": 1}, "weird_analysis": {"weird_pct": 79.8, "non_weird_pct": 20.2, "unknown_geo_count": 39, "known_geo_count": 104, "by_region": {"North America": 43, "Western & Northern Europe": 21, "Southern & Eastern Europe": 16, "East & Southeast Asia": 13, "Middle East & North Africa": 4, "Latin America": 3, "Oceania": 3, "South Asia": 1}, "top_countries": [{"country": "US", "count": 41}, {"country": "IT", "count": 9}, {"country": "ES", "count": 7}, {"country": "CN", "count": 7}, {"country": "NO", "count": 4}, {"country": "IR", "count": 4}, {"country": "GB", "count": 4}, {"country": "DK", "count": 4}, {"country": "BR", "count": 3}, {"country": "KR", "count": 2}]}, "epistemic_distribution": {"active_debate": 35, "mainstream_consensus": 8, "historical": 1}, "validity_index": 61.9, "controversy_index": 81.1, "literature_comorbidity_updates": [{"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-4DBC308F9E"], "description": "Dimensional PPD was independently associated with increased risk for MDD; genetic correlation +0.40."}, {"target_id": "antisocial_personality_disorder", "target_name": "Antisocial Personality Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-361C60775E"], "description": "Comorbid in the single case described."}, {"target_id": "alcohol_use_disorder", "target_name": "Alcohol Use Disorder", "odds_ratio": null, "co_occurrence_pct": 26.0, "likelihood_score": 0.51, "supporting_paper_count": 1, "supporting_paper_ids": ["P-582397256D"], "description": "History of alcohol abuse, 26% in both forensic groups."}, {"target_id": "post_traumatic_stress_disorder", "target_name": "Post-Traumatic Stress Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-C85685543F"], "description": "Higher rate of comorbid PTSD in PPD than in outpatients without PPD; no percentage given."}, {"target_id": "conduct_disorder", "target_name": "Conduct Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-4649B33777"], "description": "Childhood or adolescent conduct disorder was associated with all Axis II disorders in adulthood; no PPD-specific odds ratio in the text provided."}]}

=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===
[P-4649B33777] Morcillo C, Duarte CS et al. (2012). "Conduct disorder and adult psychiatric diagnoses: associations and gender differences in the U.S. adult population" — Journal of psychiatric research | disc=Discipline.EPIDEMIOLOGY (social) | depth=full_text
  tier=mainstream_consensus | design=epidemiological_cohort | n=34000 | bps=(0.30/0.35/0.35) | val=not_addressed
  findings: (cross_cultural_demographic) In a national sample of more than 34,000 US adults, a history of conduct disorder was associated with all Axis I and II disorders studied after adjustment.; (cross_cultural_demographic) After adjusting for gender differences in the general population, men with conduct disorder had significantly greater odds of PPD.
  quotes: "men had significantly greater odds of social anxiety disorder and paranoid personality disorder" (Gender difference in later PPD)
[P-9ACA0F51E7] Radden, Jennifer (2019). "Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)" — Stanford Encyclopedia of Philosophy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=full_text
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.30/0.35/0.35) | val=not_addressed
  findings: (controversy_fault_lines) The entry describes the terminology of mental disorder as highly contentious and notes that some question whether such differences are disorders at all. The tex; (nosology_heterogeneity) It notes that 'mental disorder' as used there covers conditions such as addictions and personality disorders.
  quotes: "Controversy attaches to these terms, as it does to particular" (Contested diagnostic language (general, not about PPD))
[P-E5818C7DA1] Lenzenweger MF (2015). "Thinking clearly about schizotypy: hewing to the schizophrenia liability core, considering interesting tangents, and avoiding conc" — Schizophrenia bulletin | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.70/0.25/0.05) | val=not_addressed
  findings: (nosology_heterogeneity) The paper presents schizotypy as an organising framework for schizophrenia-related psychopathology, in which it includes PPD.; (controversy_fault_lines) It warns that misunderstanding of the schizotypy model calls for care in methodology.
  quotes: "The concept of schizotypy represents a rich and complex psychopathology construct." (Status of the schizotypy construct)
[P-717EFB8558] Birkeland, Søren Fryd (2011). "Paranoid Personality Disorder and Sociodemography: a 25-year Study of First Admissions to a Danish General Psychiatric Hospital" — Nordic Psychology | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=10400 | bps=(0.20/0.30/0.50) | val=mixed_critical
  findings: (cross_cultural_demographic) Among 10,400 first-admission patients from 1975 to 2000, only 15 met criteria for PPD.; (historical_trajectory) Most of these patients were admitted in the first third of the study period.
  quotes: "Among 10,400 patients only 15 met the criteria, and most were admitted in the first third of the period." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-27C28D379A] Mahdi Shamloo Kazemi, Anahita Khodabakhshi‐Koolaee et al. (2025). "Living in the Shadow of Fear and Threat: A Descriptive Phenomenological Exploration of Life Experiences of Male Adolescents with F" — Iranian Journal of Psychiatry and Behavioral Sciences | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=16 | bps=(0.05/0.55/0.40) | val=not_addressed
  findings: (lived_experience_epistemic) Interviews with 16 adolescent sons of fathers diagnosed with PPD yielded two main themes: mentally distressing and emotionally distressing experiences.; (biopsychosocial_balance) The authors link these experiences to poorer parent-child relationship quality, emotional deprivation, fear and anger in the sons.
  quotes: "Data analysis revealed 21 primary categories, 6 subthemes, and two main themes: (1) Mentally distressing experiences and (2) emotionally distressing experiences" (Main qualitative themes)
[P-545D8BCF8A] Soroko, Emilia (2013). "Self-Narrative Analysis Methods in Clinical Diagnosis: The Example of Paranoid Personality Disorder" — Roczniki Psychologiczne / Annals of Psychology | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.00/0.85/0.15) | val=not_addressed
  findings: (lived_experience_epistemic) The paper argues that a patient's self-narrative shows how they construe their own disorder.; (nosology_heterogeneity) Paranoid narratives are described as coherent but maladaptive, casting others as persecutors and the self as victim.
  quotes: "Paranoid narratives are described as coherent but maladaptive, casting others as persecutors and the self as victim." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-B8336D5F0D] Esterberg ML, Goulding SM et al. (2010). "Cluster A Personality Disorders: Schizotypal, Schizoid and Paranoid Personality Disorders in Childhood and Adolescence" — Journal of psychopathology and behavioral assessment | disc=Discipline.PSYCHIATRY (biological) | depth=full_text
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.50/0.30/0.20) | val=mixed_critical
  findings: (nosology_heterogeneity) Cluster A disorders are said to be grouped for common symptom patterns and shared genetic and environmental risk factors.; (controversy_fault_lines) Controversy remains about diagnosing personality disorders in youth, and less is known about these disorders at that age.; (cross_cultural_demographic) The review cites a general-population prevalence of about 2 to 4% for PPD.
  quotes: "controversy remains regarding diagnosis of personality disorders in general in youth" (Debate over youth diagnosis)
[P-BADF9200DE] Lee R (2017). "Mistrustful and Misunderstood: A Review of Paranoid Personality Disorder" — Current behavioral neuroscience reports | disc=Discipline.PSYCHIATRY (biological) | depth=full_text
  tier=active_debate | design=review_or_commentary | n=115 | bps=(0.25/0.40/0.35) | val=supportive
  findings: (validity_state_of_research) The review argues that available data point to PPD being more closely related to trauma than to schizophrenia.; (biopsychosocial_balance) Descriptive data on 115 individuals with PPD, compared with a borderline personality disorder group, largely confirm links with childhood trauma, violence and r; (nosology_heterogeneity) ICD-10 PPD adds excessive self-importance and hostility to suspiciousness and proposes expansive, fanatic, querulant and sensitive subtypes.
  quotes: "Available data lead to a reconsideration of the disorder as more closely related to trauma than to schizophrenia." (Trauma-based reconceptualisation) | "Science has neglected PPD; individuals with PPD are slow to volunteer for research studies and it has not been a priority for research funding." (Why evidence is thin)
[P-4DBC308F9E] Reichborn-Kjennerud T, Czajkowski N et al. (2010). "Major depression and dimensional representations of DSM-IV personality disorders: a population-based twin study" — Psychological medicine | disc=Discipline.GENETICS (biological) | depth=full_text
  tier=mainstream_consensus | design=epidemiological_cohort | n=2801 | bps=(0.65/0.10/0.25) | val=mixed_critical
  findings: (biopsychosocial_balance) In 2801 young adult twins, the genetic correlation between major depressive disorder and dimensional PPD was +0.40 and the environmental correlation +0.27.; (nosology_heterogeneity) Dimensional representations of PPD, borderline and avoidant PD were each independently associated with increased risk of major depression.; (controversy_fault_lines) The authors suggest that comorbidity patterns might result from just a few liability factors.
  quotes: "one latent factor accounted for the genetic covariance between MDD and the three PDs" (Shared genetic liability)
[P-EFC8088DB5] Edens JF, Marcus DK et al. (2009). "Paranoid personality has a dimensional latent structure: taxometric analyses of community and clinical samples" — Journal of abnormal psychology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.10/0.80/0.10) | val=skeptical
  findings: (nosology_heterogeneity) Taxometric analyses of interview data from 731 patients and of separate self-report community and clinical data supported a dimensional structure, not a discret; (validity_state_of_research) Dimensional models showed stronger validity coefficients with criterion measures than dichotomous models.; (cross_cultural_demographic) In the study 1 clinical sample, 13% met criteria for PPD.
  quotes: "Analyses across both self-report and interview-based indicators offered compelling support for a dimensional structure." (Dimensional latent structure)
[P-34782778CB] Natsuaki MN, Cicchetti D et al. (2009). "Examining the developmental history of child maltreatment, peer relations, and externalizing problems among adolescents with sympt" — Development and psychopathology | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=174 | bps=(0.05/0.40/0.55) | val=not_addressed
  findings: (biopsychosocial_balance) In 174 children followed to adolescence, those with higher PPD symptoms had higher odds of a history of child maltreatment.; (validity_state_of_research) Children with high later PPD symptoms showed faster growth in peer bullying and externalizing problems and were rated by peers as less cooperative and more like
  quotes: "children who manifested higher levels of PPD symptoms in adolescence had higher odds of having a history of child maltreatment" (Maltreatment and later PPD symptoms)
[P-864C54B874] Iacovino JM, Jackson JJ et al. (2014). "The relative impact of socioeconomic status and childhood trauma on Black-White differences in paranoid personality disorder sympt" — Journal of abnormal psychology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=711 | bps=(0.02/0.23/0.75) | val=mixed_critical
  findings: (cross_cultural_demographic) In adults aged 55 to 64, Black participants had higher PPD symptom levels, and the effect of race operated mainly through socioeconomic status.; (biopsychosocial_balance) Childhood trauma was also greater among Black participants; the indirect effect through SES was stronger for males.
  quotes: "the effect of race on PPD symptoms operated mainly through SES" (SES as main pathway) | "racial differences in PPD symptoms are partly explained by problems more commonly experienced by Black individuals" (Authors' interpretation)
[P-C85685543F] Golier JA, Yehuda R et al. (2003). "The relationship of borderline personality disorder to posttraumatic stress disorder and traumatic events" — The American journal of psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=180 | bps=(0.10/0.40/0.50) | val=mixed_critical
  findings: (biopsychosocial_balance) Among 180 outpatients with personality disorders, those with PPD had higher rates of comorbid PTSD and of physical abuse and assault than those without PPD.; (nosology_heterogeneity) The authors conclude that associations with trauma were modest and not unique to borderline personality disorder.
  quotes: "The associations with both trauma and PTSD were not unique to borderline personality disorder" (Trauma link extends to PPD)
[P-C56F0BC178] Andrew Carroll (2009). "Are you looking at me? Understanding and managing paranoid personality disorder" — Advances in Psychiatric Treatment | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.20/0.55/0.25) | val=not_addressed
  findings: (interdisciplinary_interfaces) The review covers violence risk and safe treatment and notes medico-legal issues such as involuntary treatment and criminal responsibility.; (nosology_heterogeneity) It treats clinical paranoia as an overgeneralised form of a common adaptive process.
  quotes: "Treats clinical paranoia as an overgeneralised form of a common adaptive process." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-9F9A21EF28] Kendler KS, Gruenberg AM (1982). "Genetic relationship between paranoid personality disorder and the "schizophrenic spectrum" disorders" — The American journal of psychiatry | disc=Discipline.GENETICS (biological) | depth=metadata_only
  tier=historical | design=review_or_commentary | n=None | bps=(0.34/0.33/0.33) | val=not_addressed
  findings: (interdisciplinary_interfaces) Title-level record only: the paper addresses the genetic relationship between PPD and schizophrenic spectrum disorders, and no findings can be reported. BPS wei
[P-82C6587DD3] McGurk SR, Mueser KT et al. (2013). "Vocational functioning in schizotypal and paranoid personality disorders" — Psychiatry research | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=174 | bps=(0.30/0.35/0.35) | val=supportive
  findings: (validity_state_of_research) Among 174 individuals, PPD and/or schizotypal PD were associated with lower current employment and a history of less cognitively complex jobs.; (nosology_heterogeneity) PPD remained a significant predictor of work history after controlling for symptoms and cognitive functioning.
  quotes: "impaired vocational functioning is an important characteristic of SPD and PPD" (Functional impairment)
[P-8054AC3A90] Kellett S, Hardy G (2014). "Treatment of paranoid personality disorder with cognitive analytic therapy: a mixed methods single case experimental design" — Clinical psychology & psychotherapy | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=qualitative | n=1 | bps=(0.03/0.80/0.17) | val=supportive
  findings: (treatment_landscape) In one patient given a 24-session contract of cognitive analytic therapy, five of six daily rated paranoia target complaints were extinguished during treatment.; (lived_experience_epistemic) In interview, the patient attributed change to the therapy.; (evidence_quality_replication) The authors acknowledge methodological shortcomings and call for a PPD outcome evidence base.
  quotes: "five out of the six daily rated paranoia target complaint measures were extinguished during the treatment phase" (Single-case outcome) | "Qualitatively, the patient attributed change to the therapy conducted." (Patient's view of change)
[P-8A1CE40102] Falkum E, Pedersen G et al. (2009). "Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition, paranoid personality disorder diagnosis: a unitary or a two" — Comprehensive psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=930 | bps=(0.10/0.80/0.10) | val=skeptical
  findings: (validity_state_of_research) In 930 patients with personality disorders (114 with PPD), PPD criteria showed no distinct boundary between those with and without PPD.; (nosology_heterogeneity) Confirmatory factor analysis indicated two dimensions, suspiciousness and hostility, and the unitary scale's reliability was only 0.70.; (validity_state_of_research) Doubts about friends' loyalty had the highest diagnostic efficiency, while accusations of partner infidelity had particularly poor indicator properties.
  quotes: "The distribution of PPD criteria revealed no distinct boundary between patients with and without PPD." (No natural threshold) | "The reliability and validity of the unitary PPD construct may be questioned." (Authors' conclusion)
[P-361C60775E] Cheli S, Cavalletti V et al. (2021). "A case study on a severe paranoid personality disorder client treated with metacognitive interpersonal therapy" — Journal of clinical psychology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=qualitative | n=1 | bps=(0.03/0.85/0.12) | val=supportive
  findings: (treatment_landscape) After 6 months of Metacognitive Interpersonal Therapy, a 61-year-old man with severe PPD no longer met criteria, though some paranoid and antisocial characteris; (evidence_quality_replication) The authors state that PPD lacks specialized and empirically supported treatment.
  quotes: "he could no longer be diagnosed as PPD and only some paranoid and antisocial characteristics remained" (Single-case outcome)
[P-AE507FFBE5] Salvatore G, Nicolò G et al. (2005). "Impoverished dialogical relationship patterns in paranoid personality disorder" — American journal of psychotherapy | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=qualitative | n=1 | bps=(0.00/0.95/0.05) | val=supportive
  findings: (nosology_heterogeneity) The authors hypothesise that patients with PPD have impoverished inner dialogue, in which an inadequate self always feels attacked by a hostile other.; (treatment_landscape) The hypothesis is illustrated with diary extracts from one patient, with strategies suggested to avoid drop-out.
  quotes: "the inadequate part of self feels under attack by a hostile other" (Stereotyped inner dialogue)
[P-14A532740F] Zhang D, Yu L et al. (2023). "Connectome-based predictive modeling predicts paranoid ideation in young men with paranoid personality disorder: a resting-state f" — Cerebral cortex (New York, N.Y. : 1991) | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=neuroimaging | n=18 | bps=(0.90/0.08/0.02) | val=supportive
  findings: (validity_state_of_research) In 18 young men with PPD, a model based on a negative network involving the limbic system and temporal lobe predicted paranoia scores.; (evidence_quality_replication) Models using the positive and combined networks had no significant predictive ability, and the authors call the study preliminary.
  quotes: "the model constructed using the positive and combined prediction network had no significant predictive ability" (Partial null result)
[P-0C6F7AB9C6] Wang Q, Liu G et al. (2020). "Effects of interaction of NOS1AP gene polymorphisms and childhood abuse on paranoid personality disorder features among male viole" — Journal of psychiatric research | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=423 | bps=(0.60/0.10/0.30) | val=not_addressed
  findings: (biopsychosocial_balance) Among 423 male prisoners, emotional abuse and NOS1AP SNPs rs348624 and rs4145621 predicted self-reported PPD features.; (evidence_quality_replication) This is a candidate-gene association in violent offenders with PPD features rated by the PDQ-4 questionnaire; the authors limit their conclusion to male violent
  quotes: "emotional abuse, NOS1AP SNPs rs348624 and rs4145621 predicted PPD features" (Genetic and abuse predictors)
[P-77606775D9] Akhtar S (1990). "Paranoid personality disorder: a synthesis of developmental, dynamic, and descriptive features" — American journal of psychotherapy | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.02/0.93/0.05) | val=supportive
  findings: (nosology_heterogeneity) The paper proposes that a split between outer persona and inner world matters more in paranoid personality than the classical triad of suspiciousness, feeling p; (controversy_fault_lines) It argues that this view is superior to ordinary check-list methods for differential diagnosis and psychotherapy.
  quotes: "a more important feature appears to be the discrepancy between the outer persona and the inner world of such individuals" (Core psychodynamic claim)
[P-BAA5B073B6] Raza GT, DeMarce JM et al. (2014). "Paranoid personality disorder in the United States: the role of race, illicit drug use, and income" — Journal of ethnicity in substance abuse | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=180 | bps=(0.10/0.15/0.75) | val=not_addressed
  findings: (cross_cultural_demographic) In 180 people seeking substance use treatment, results supported the hypothesis that Black individuals would be diagnosed with PPD at higher rates.; (biopsychosocial_balance) Cannabis use disorder status and income did not predict PPD diagnoses.
  quotes: "Cannabis use disorder status and income did not predict paranoid personality disorder diagnoses." (Null predictors)
[P-54E3F6C56A] Völlm BA, Farooq S et al. (2011). "Pharmacological interventions for paranoid personality disorder" — The Cochrane database of systematic reviews | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.80/0.10/0.10) | val=not_addressed
  findings: (treatment_landscape) This is a protocol for a Cochrane review of pharmacological interventions for PPD and reports no results.
  quotes: "This is the protocol for a review and there is no abstract." (Protocol only, no findings)
[P-D5C2DF559D] Forcen FE, Martinez FL et al. (2012). "Varenicline precipitating psychosis in a patient with no previous psychiatric history: a case report of a Spanish patient who was " — Clinical schizophrenia & related psychoses | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=active_debate | design=qualitative | n=1 | bps=(0.80/0.15/0.05) | val=not_addressed
  findings: (treatment_landscape) A patient with no psychiatric history had a first psychotic episode after starting varenicline and was later diagnosed with PPD.; (nosology_heterogeneity) The authors advise checking for paranoid and other cluster A traits before prescribing varenicline.
  quotes: "the clinician must identify possible paranoid and other cluster A personality traits" (Prescribing caution from one case)
[P-303E41C150] O'Higgins M, Benito A et al. (2023). "Relationship of DRD5 and MAO-B VNTR polymorphisms with paranoid and antisocial personality disorders in polydrug users" — Personality and mental health | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=303 | bps=(0.90/0.05/0.05) | val=not_addressed
  findings: (biopsychosocial_balance) In 303 polydrug-consuming patients, a DRD5 VNTR polymorphism (bp 279) was associated with PPD (OR 2.186, 95% CI 1.074 to 4.449).; (evidence_quality_replication) This is a cross-sectional candidate-gene study in people with addictions, so its wider applicability is untested in the text.
  quotes: "A significant relationship was observed between the bp 279 DRD5 variable number of tandem repeat (VNTR) polymorphism and paranoid personality disorder" (Candidate-gene association)
[P-A73410F167] Birkeland SF (2013). "Paranoid personality disorder and the schizophrenia spectrum-Where to draw the line?" — Personality and mental health | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=qualitative | n=1 | bps=(0.50/0.25/0.25) | val=mixed_critical
  findings: (nosology_heterogeneity) One patient diagnosed with PPD had symptoms extending considerably beyond the usual concept and criteria, showing the difficulty of drawing a line with the schi; (treatment_landscape) Psychosocial functioning stayed poor despite pharmacological and non-pharmacological management.
  quotes: "psychopathological symptoms extended considerably beyond the common concept and diagnostic criteria of the disorder" (Blurred boundary in a case)
[P-56514E6540] Birkeland SF (2013). "Psychopharmacological treatment and course in paranoid personality disorder: a case series" — International clinical psychopharmacology | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=15 | bps=(0.70/0.20/0.10) | val=mixed_critical
  findings: (treatment_landscape) Of 15 patients, three improved markedly, eight showed only minor changes and four worsened during admissions.; (treatment_landscape) At six weeks, four patients given antipsychotics appeared to improve considerably compared with six not given them; the authors advise caution.; (evidence_quality_replication) The findings are said to support the view of PPD as a relatively chronic condition.
  quotes: "three patients improved markedly, eight showed only minor changes, and four worsened" (Course during admission) | "antipsychotics appeared to be safe and possibly had an effect in the short term" (Tentative drug effect)
[P-5BB442730F] Barbieri C, Di Vella G et al. (2022). "A firearm double homicide committed by a paranoid neigh- bor: a psychopathological study" — La Clinica terapeutica | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=qualitative | n=1 | bps=(0.20/0.45/0.35) | val=not_addressed
  findings: (interdisciplinary_interfaces) A forensic case of a double homicide by a 50-year-old neighbour is explained through a delusional mindset, life history, a key event and constant conflict with ; (biopsychosocial_balance) The authors argue that assessment must cover the perpetrator-victim relationship and context as well as clinical aspects.
  quotes: "the "key event" and the "triggering environment" (constant conflictual and dysfunctional rela-tions with others) led to the violence" (Contextual account of the offence)
[P-582397256D] Bouthier M, Mahé V (2019). "[Paranoid personality disorder and criminal offense]" — L'Encephale | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=106 | bps=(0.25/0.50/0.25) | val=not_addressed
  findings: (interdisciplinary_interfaces) Among 106 forensic subjects with PPD, offence types differed significantly between the 79 with PPD alone and the 27 with added delusional disorder.; (nosology_heterogeneity) Violence was more varied in the PPD-only group and frequently included sexual violence; psychiatric history was less common (13% versus 59%).; (evidence_quality_replication) The authors say these retrospective results need confirmation.
  quotes: "Psychiatric history was more frequent in the paranoid delusional disorder group (59%, 16/27) than in the single paranoid personality disorder group (13%, 10/79)" (Group difference in psychiatric history)
[P-805AD0CC00] Fanti E, Di Sarno M et al. (2024). "When the Others Are Dangerous: Paranoid Presentations in Subclinical Forms of Personality Disorders" — Journal of personality disorders | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=270 | bps=(0.05/0.85/0.10) | val=skeptical
  findings: (validity_state_of_research) In 270 nonclinical participants, subclinical borderline PD was the main correlate of a wide range of paranoid presentations.; (nosology_heterogeneity) More severe personality dysfunction strengthened the link between subclinical borderline PD and severe paranoid presentations.; (controversy_fault_lines) The authors note that the discriminant validity of PPD has been questioned and interpret paranoia as relatively transdiagnostic.
  quotes: "The discriminant validity of paranoid personality disorder has been recently questioned" (Challenge to PPD as a separate category) | "the findings demonstrate that paranoid presentations are a relatively transdiagnostic dimension" (Transdiagnostic interpretation)
[P-29E15867E3] Cheli S, Goldzweig G et al. (2024). "Evolutionary systems therapy for paranoid personality disorder: A seven cases series" — Bulletin of the Menninger Clinic | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=qualitative | n=7 | bps=(0.10/0.75/0.15) | val=supportive
  findings: (treatment_landscape) In a seven-patient case series, all completed 10 months of Evolutionary Systems Therapy without drug treatment, and six of seven no longer met criteria for PPD.; (evidence_quality_replication) Changes were maintained at 1-month follow-up; the authors say further research is needed.
  quotes: "Six out of seven patients experienced remission from the diagnosis of paranoid personality disorder." (Uncontrolled case-series outcome)
[P-FEDECED648] Boxer PA (1993). "Assessment of potential violence in the paranoid worker" — Journal of occupational medicine. : official publication of  | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=qualitative | n=3 | bps=(0.35/0.40/0.25) | val=not_addressed
  findings: (interdisciplinary_interfaces) Paranoid workers can react violently to beliefs that colleagues threaten or persecute them, though the vast majority of people with these conditions are not vio; (treatment_landscape) Three cases illustrate presentation and management of PPD, paranoid schizophrenia and delusional disorder at work.
  quotes: "the vast majority of people with these conditions are not violent" (Base-rate caution on violence)
[P-2B012B015D] Søren Birkeland (2017). "Paranoigenic Extremes - a Reappraisal Concerning Paranoid Personality Disorder" — Current Psychiatry Reviews | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.34/0.33/0.33) | val=supportive
  findings: (validity_state_of_research) The review concludes that the PPD concept has substantial support but needs more research. BPS weights are neutral placeholders.; (cross_cultural_demographic) PPD is described as not rare in the community but seldom diagnosed in psychiatric hospitals, with a usually chronic course.
  quotes: "Concludes that the concept has substantial support but needs more research." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-08368486F2] Søren Birkeland (2014). "Delusional Psychosis in Individuals Diagnosed with Paranoid Personality Disorder: A Qualitative Study" — Current Psychology | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=15 | bps=(0.34/0.33/0.33) | val=mixed_critical
  findings: (nosology_heterogeneity) Chart analysis of 15 consecutive patients with PPD examined the occurrence of delusions; the available summary does not give their frequency. BPS weights are ne; (validity_state_of_research) All patients had positive depression ratings, and the paper discusses implications for the concept of the disorder.
  quotes: "All had positive depression ratings, and implications for the concept of the disorder are discussed." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-8E79D9F8F8] Mu X, Xu J et al. (2022). "A Case Report of Leukocytosis During Modified Electroconvulsive Therapy of Paranoid Personality Disorder" — Frontiers in psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=qualitative | n=1 | bps=(0.95/0.03/0.02) | val=not_addressed
  findings: (treatment_landscape) In a 24-year-old woman diagnosed with PPD in whom antipsychotics were ineffective, modified electroconvulsive therapy was followed by fever and leukocytosis tha; (evidence_quality_replication) The report is about an adverse effect in one case and gives no evidence that ECT is effective for PPD.
  quotes: "After MECT, the patient's body temperature increased, and leukocytosis was found." (Adverse event in one case)
[P-BCA55DED1C] Torrico TJ, Sapra A (2024). "Avoidant Personality Disorder" —  | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.30/0.50/0.20) | val=mixed_critical
  findings: (nosology_heterogeneity) PPD is placed in Cluster A, but the cluster system is described as not consistently validated in the literature.
  quotes: "there are limitations when approaching personality disorders in this manner, and it is not consistently validated in the literature" (Limits of the cluster system)
[P-58E30B7729] Paoli B (2023). "Therapeutic aphorisms for paranoid personality disorder and paranoid ideation treatment: psychological opposites and complementari" — Frontiers in psychology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=metadata_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.34/0.33/0.33) | val=not_addressed
  findings: (treatment_landscape) Title-level record only: the paper concerns therapeutic aphorisms in brief therapy for PPD and paranoid ideation, and no findings can be reported. BPS weights a
[P-09BF634830] Jacobs K (2023). "Changes of intuition in paranoid personality disorder" — Frontiers in psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=metadata_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.34/0.33/0.33) | val=not_addressed
  findings: (nosology_heterogeneity) Title-level record only: the paper addresses changes of intuition in PPD, and no findings can be reported. BPS weights are neutral placeholders.
[P-17D823FBBA] Jain L, Torrico TJ (2024). "Paranoid Personality Disorder" —  | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.40/0.35/0.25) | val=mixed_critical
  findings: (controversy_fault_lines) The overview notes repeated concerns about the validity of PPD as an independent diagnosis and calls for its removal from the DSM.; (historical_trajectory) It traces the concept to Kraepelin's querulous personalities in 1905 and 'paranoid personalities' in 1921, and says PPD has been in every DSM edition since 1952; (evidence_quality_replication) PPD is described as one of the least studied and least understood personality disorders.
  quotes: "Repeated concerns about the validity of PPD as an independent diagnosis existed, and some have called for its removal from the DSM altogether." (Dispute over retaining the diagnosis) | "PPD has been listed in each edition of the Diagnostic and Statistical Manual of Mental Disorders (DSM) since 1952" (DSM continuity)
[P-7C14AC7B7F] West, Jeffrey Allen (1988). "Hypersensitivity to Threat in Paranoid Personality" — Doctoral dissertation (directed by Ira D. Turkat) | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.10/0.85/0.05) | val=supportive
  findings: (validity_state_of_research) In inpatients detoxified from substances, results on Stroop colour-naming variants with threat words supported predicted threat-related hypersensitivity in the 
  quotes: "Results supported the prediction of threat-related hypersensitivity in the paranoid group." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-F377030590] Doustkam, Mohsen, Pourheidari, Sepideh et al. (2017). "Interpretation bias towards vague faces in individuals with paranoid personality disorder traits" — Journal of Fundamentals of Mental Health | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=80 | bps=(0.05/0.90/0.05) | val=not_addressed
  findings: (validity_state_of_research) 40 male university students with paranoid traits showed more interpretation bias when rating ambiguous faces than 40 students without such traits.; (evidence_quality_replication) Participants were not a diagnosed clinical sample, which limits generalisation to PPD.
  quotes: "The trait group showed more interpretation bias when rating ambiguous faces from hostile to friendly" (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-9B6732C490] Agnello, T., Fante, C. et al. (2013). "Paranoid personality disorder: new areas of research in diagnosis and treatment" — Journal of Psychopathology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.10/0.70/0.20) | val=not_addressed
  findings: (validity_state_of_research) A review of six years of PubMed-indexed literature reports lower self-esteem and more experiential avoidance in PPD.; (biopsychosocial_balance) It suggests that childhood trauma increases risk of PPD.
  quotes: "Reports lower self-esteem and more experiential avoidance, and suggests childhood trauma increases risk." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-176F148E05] Kenneth S. Kendler, Nikolai Olavi Czajkowski et al. (2006). "Dimensional representations of DSM-IV Cluster A personality disorders in a population-based sample of Norwegian twins: a multivari" — Psychological Medicine | disc=genetics (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Scout summary (not the abstract): In 1,386 twin pairs, heritability across the three disorders ranged from 21% to 28%. About 43% of the genetic liability to paranoid personality disorder was shared with the other Cluster A disorders.
[P-5E12ECB004] Kenneth S. Kendler, Steven H. Aggen et al. (2014). "A longitudinal twin study of cluster A personality disorders" — Psychological Medicine | disc=genetics (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Scout summary (not the abstract): Assessed 2,793 Norwegian twins and 2,282 about 10 years later. Paranoid criteria were moderately stable (about +0.34), and about 68% of that stability was attributed to genetic factors.
[P-4D67A4DDFF] Lars Wichstrøm, Hanne Grønli et al. (2025). "Childhood predictors of cluster A personality disorder traits in adolescence: a seven-wave birth cohort study" — European Child & Adolescent Psychiatry | disc=developmental_psychology (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Scout summary (not the abstract): Followed 1,077 Norwegian children from age 4 to 16; paranoid personality disorder prevalence at 16 was 1.36%. Oddity, neuroticism and declining self-esteem predicted paranoid and schizotypal traits, while insecure attachment predicted paranoid traits only.
