# WORKBENCH TASK — STAGE 2: EXECUTIVE HUB SYNTHESIS (`adjustment_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Ground every number and claim strictly in the Analytics & Verified Paper Catalog below.
- **Exact Output Path (write ONLY this file):** `outputs/adjustment_disorder/02_hub_draft.json`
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
Name: Adjustment Disorder | Status: core_dsm_icd | Cluster: trauma_stress
DSM-5-TR: F43.2x | ICD-11: 6B43 | HiTOP: Internalizing (Distress)
Prevalence: ~2–3% general pop / 10–20% clinical (Rank #14; source: Maercker & Lorenz / ICD-11 field studies)
Summary: Distress and functional impairment disproportionate to an identifiable life stressor; frequently criticized as a fuzzy catch-all between normal stress and depression.

=== AGENT 5 COMPUTED ANALYTICS (EXACT — DO NOT CONTRADICT) ===
{"corpus_stats": {"total_papers": 294, "extracted_papers": 44, "extracted_full_text_count": 2, "full_text_count": 20, "abstract_only_count": 274, "metadata_only_count": 0, "full_text_pct": 6.8, "total_citations": 23649, "median_citations": 42.0, "median_sample_size": 753, "empirical_with_sample_n": 23, "year_min": 1981, "year_max": 2026, "unclassified_reference_edges": 130, "bps_framing_divergence": 58.7, "extracted_evidence_pyramid": {"review_or_commentary": 7, "rct": 2, "epidemiological_cohort": 16, "qualitative": 3, "philosophical_conceptual": 3, "systematic_review": 5, "meta_analysis": 4, "neuroimaging": 4}}, "approach_counts_surveyed": {"biological": 169, "psychological": 49, "social": 69, "philosophical": 7}, "discipline_counts_surveyed": {"psychiatry": 131, "neuroscience": 17, "genetics": 5, "psychopharmacology": 16, "clinical_psychology": 40, "cognitive_psychology": 1, "developmental_psychology": 8, "epidemiology": 57, "public_health": 9, "sociology": 1, "anthropology": 2, "history_of_psychiatry": 0, "philosophy_of_psychiatry": 4, "phenomenology": 2, "bioethics_law": 0, "critical_psychiatry": 0, "lived_experience": 1}, "cross_discipline_cohesion_score": 67.8, "cross_discipline_resolved_links": 180, "approach_cohesion_score": 50.0, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.385, "neuroscience": 0.615, "genetics": 0.154, "psychopharmacology": 0.219, "clinical_psychology": 0.0, "epidemiology": 0.529, "public_health": 0.438, "anthropology": 0.0}, "strongest_citation_bridges": [{"source_discipline": "psychiatry", "target_discipline": "clinical_psychology", "citation_share": 0.246, "count": 16}, {"source_discipline": "psychopharmacology", "target_discipline": "psychiatry", "citation_share": 0.406, "count": 13}, {"source_discipline": "clinical_psychology", "target_discipline": "psychiatry", "citation_share": 1.0, "count": 9}, {"source_discipline": "psychopharmacology", "target_discipline": "public_health", "citation_share": 0.25, "count": 8}, {"source_discipline": "anthropology", "target_discipline": "clinical_psychology", "citation_share": 0.467, "count": 7}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 294 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"biological": 20, "social": 9, "psychological": 9, "philosophical": 6}, "bps_n_by_discipline": {"psychopharmacology": 4, "anthropology": 2, "developmental_psychology": 2, "lived_experience": 1, "philosophy_of_psychiatry": 3, "clinical_psychology": 7, "psychiatry": 11, "public_health": 1, "phenomenology": 2, "neuroscience": 5, "epidemiology": 6}, "bps_n_by_era": {"2015–Present": 35, "2000–2014": 9}, "bps_overall": {"bio": 0.307, "psycho": 0.396, "social": 0.297}, "bps_by_approach": {"biological": {"bio": 0.504, "psycho": 0.305, "social": 0.191}, "psychological": {"bio": 0.15, "psycho": 0.494, "social": 0.356}, "social": {"bio": 0.117, "psycho": 0.428, "social": 0.455}, "philosophical": {"bio": 0.172, "psycho": 0.502, "social": 0.326}}, "bps_by_discipline": {"psychopharmacology": {"bio": 0.812, "psycho": 0.135, "social": 0.053}, "anthropology": {"bio": 0.075, "psycho": 0.55, "social": 0.375}, "developmental_psychology": {"bio": 0.125, "psycho": 0.45, "social": 0.425}, "lived_experience": {"bio": 0.05, "psycho": 0.75, "social": 0.2}, "philosophy_of_psychiatry": {"bio": 0.277, "psycho": 0.353, "social": 0.37}, "clinical_psychology": {"bio": 0.157, "psycho": 0.507, "social": 0.336}, "psychiatry": {"bio": 0.24, "psycho": 0.453, "social": 0.307}, "public_health": {"bio": 0.2, "psycho": 0.4, "social": 0.4}, "phenomenology": {"bio": 0.075, "psycho": 0.6, "social": 0.325}, "neuroscience": {"bio": 0.84, "psycho": 0.118, "social": 0.042}, "epidemiology": {"bio": 0.117, "psycho": 0.392, "social": 0.491}}, "bps_by_era": {"2000–2014": {"bio": 0.444, "psycho": 0.314, "social": 0.242}, "2015–Present": {"bio": 0.272, "psycho": 0.417, "social": 0.311}}, "evidence_pyramid": {"review_or_commentary": 149, "epidemiological_cohort": 57, "qualitative": 32, "meta_analysis": 11, "rct": 23, "systematic_review": 11, "neuroimaging": 4, "historical": 3, "philosophical_conceptual": 4}, "weird_analysis": {"weird_pct": 83.6, "non_weird_pct": 16.4, "unknown_geo_count": 44, "known_geo_count": 250, "by_region": {"Western & Northern Europe": 97, "North America": 69, "East & Southeast Asia": 28, "Southern & Eastern Europe": 20, "Middle East & North Africa": 14, "Oceania": 13, "South Asia": 6, "Sub-Saharan Africa": 3}, "top_countries": [{"country": "US", "count": 57}, {"country": "DE", "count": 30}, {"country": "GB", "count": 16}, {"country": "CH", "count": 13}, {"country": "SE", "count": 12}, {"country": "AU", "count": 12}, {"country": "CA", "count": 12}, {"country": "IT", "count": 11}, {"country": "IL", "count": 11}, {"country": "JP", "count": 9}]}, "epistemic_distribution": {"active_debate": 21, "mainstream_consensus": 23}, "validity_index": 72.2, "controversy_index": 65.2, "literature_comorbidity_updates": []}

=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===
[P-9ACA0F51E7] Radden, Jennifer (2019). "Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)" — Stanford Encyclopedia of Philosophy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=full_text
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.34/0.33/0.33) | val=mixed_critical
  findings: (controversy_fault_lines) Terms for mental disorder and particular diagnostic labels are contested, and some question whether these mental differences are illnesses or disorders at all.; (historical_trajectory) DSM and ICD revisions of titles and terminology have often aimed solely at reducing negative and stigmatizing associations.
  quotes: "Controversy attaches to these terms, as it does to particular" (Contested terminology (general, not adjustment-disorder-specific))
[P-4A593DC2EB] Mitchell AJ, Chan M et al. (2011). "Prevalence of depression, anxiety, and adjustment disorder in oncological, haematological, and palliative-care settings: a meta-an" — The Lancet. Oncology | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=14078 | bps=(0.40/0.35/0.25) | val=supportive
  findings: (interdisciplinary_interfaces) Interview-based prevalence of adjustment disorder was 19.4% (95% CI 14.5-24.8) in oncological and haematological settings and 15.4% (10.1-21.6) in palliative ca; (nosology_heterogeneity) Combination diagnoses were common; depression or adjustment disorder occurred in 31.6% (25.0-38.7) of oncology and haematology patients.
  quotes: "Interview-defined depression and anxiety is less common in patients with cancer than previously thought" (Lower than earlier estimates)
[P-BAB3039A94] Baumeister H, Maercker A et al. (2009). "Adjustment disorder with depressed mood: a critique of its DSM-IV and ICD-10 conceptualisations and recommendations for the future" — Psychopathology | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.15/0.40/0.45) | val=mixed_critical
  findings: (validity_state_of_research) The authors identify three limitations of the DSM-IV/ICD-10 definition: an inadequate clinical significance criterion, relegation behind other diagnoses, and ne; (controversy_fault_lines) Neglecting context means that normal human adaptive processes might be pathologised.; (nosology_heterogeneity) Subtypes of adjustment disorder are said to lack operational clarity.
  quotes: "The scientific neglect of AD seems to result from the inadequate operationalisation of AD in DSM-IV and ICD-10." (Neglect tied to poor operationalisation) | "such that normal human adaptive processes might be pathologised." (Pathologisation risk)
[P-F69396B524] Lotzin A, Acquarini E et al. (2020). "Stressors, coping and symptoms of adjustment disorder in the course of the COVID-19 pandemic - study protocol of the European Soci" — European journal of psychotraumatology | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=None | bps=(0.05/0.35/0.60) | val=not_addressed
  findings: (cross_cultural_demographic) This protocol describes a longitudinal online study planning 1,000 to 2,000 participants in each of ten European countries; no results are reported.; (biopsychosocial_balance) The design estimates contributions of risk factors, resilience factors, stressors and coping behaviours, using a framework based on the WHO's social framework o
  quotes: "Participants will be assessed at two timepoints with a six-month interval." (Planned design)
[P-6F6EE08E10] Ben-Ezra M, Mahat-Shamir M et al. (2018). "Screening of adjustment disorder: Scale based on the ICD-11 and the Adjustment Disorder New Module" — Journal of psychiatric research | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=1003 | bps=(0.05/0.65/0.30) | val=supportive
  findings: (evidence_quality_replication) In a representative sample of 1003 Israelis, the brief ADNM-8 and ultra-brief ADNM-4 correlated highly with the original instrument and had Cronbach's alpha abo; (validity_state_of_research) The authors conclude that both can serve as brief screening tools for ICD-11 adjustment disorder symptoms.
  quotes: "Cronbach's Alpha for the Brief ADNM-8 and the Ultra-Brief ADNM-4 were above 0.800." (Reliability)
[P-31C080E74E] Lotzin A, Krause L et al. (2021). "Risk and protective factors, stressors, and symptoms of adjustment disorder during the COVID-19 pandemic - First results of the ES" — European journal of psychotraumatology | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=15563 | bps=(0.10/0.30/0.60) | val=supportive
  findings: (cross_cultural_demographic) Among 15,563 adults in eleven European countries, self-reported probable adjustment disorder prevalence was 18.2%.; (biopsychosocial_balance) Higher symptoms were associated with factors including female gender, older age, trauma exposure and housing difficulties; higher income, retirement and more fa
  quotes: "The prevalence of self-reported probable adjustment disorder was 18.2%." (Self-reported prevalence)
[P-131C834C0A] Yafit Levin, Rahel Bachem et al. (2021). "Network structure of ICD-11 adjustment disorder: a cross-cultural comparison of three African countries" — The British Journal of Psychiatry | disc=Discipline.ANTHROPOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=epidemiological_cohort | n=None | bps=(0.05/0.55/0.40) | val=supportive
  findings: (cross_cultural_demographic) The ICD-11 symptom structure was coherent across three African countries, with preoccupation prominent; replication outside Africa is called for.
[P-F02857D25E] Zelviene P, Kazlauskas E et al. (2020). "Risk factors of ICD-11 adjustment disorder in the Lithuanian general population exposed to life stressors" — European journal of psychotraumatology | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=649 | bps=(0.05/0.35/0.60) | val=supportive
  findings: (cross_cultural_demographic) Among 649 Lithuanian adults with recent significant stressors, ICD-11 adjustment disorder prevalence was 16.5%; female gender, greater age and university educat; (biopsychosocial_balance) Job-related and health-related stressors were significantly associated with adjustment disorder.
  quotes: "Job-related stressors and health-related stressors were significantly associated with adjustment disorder." (Stressor types)
[P-8CA8021477] Ben-Ezra M, Hou WK et al. (2021). "Investigating the relationship between COVID-19-related and distress and ICD-11 adjustment disorder: two cross-sectional studies" — BJPsych open | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=2366 | bps=(0.05/0.35/0.60) | val=supportive
  findings: (biopsychosocial_balance) In the second UK study (N = 1073), cumulative COVID-19-related stressful events were associated with probable ICD-11 adjustment disorder (OR 2.45; 95% CI 1.27-4; (evidence_quality_replication) The data come from two separate cross-sectional internet surveys (N = 1293 and N = 1073).
  quotes: "Cumulative COVID-19-related stressful events were associated with elevated risk of serious mental illness in study 1" (Cumulative stress association)
[P-2ABC51C905] Patricia Casey (2020). "Adjustment disorder or adaptive adjustment?" — BJPsych Advances | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.34/0.33/0.33) | val=mixed_critical
  findings: (controversy_fault_lines) Little guides the distinction between pathological and adaptive stress responses.; (validity_state_of_research) The ICD-10 and DSM-5 exclusion of normal stress responses is described as tautological.
  quotes: "Describes the ICD-10 and DSM-5 exclusion of normal stress responses as tautological." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-BFAC08DE48] Zapata-Ospina JP, Jiménez-Benítez M et al. (2023). ""I was very sad, but not depressed": phenomenological differences between adjustment disorder and a major depressive episode" — Frontiers in psychiatry | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only
  tier=active_debate | design=qualitative | n=4 | bps=(0.05/0.70/0.25) | val=supportive
  findings: (lived_experience_epistemic) Four patients who had been diagnosed with both conditions described differences in attribution, thought content, variability of course, mood modulation, severit; (nosology_heterogeneity) Adjustment disorder was described as a dynamic reaction to a stressful event with preserved hope, and major depressive episode as a generalized shutdown with li
  quotes: "Phenomenological differences were found in the subjective experience of MDE and AD." (Boundary with depression)
[P-1FB8333CFE] Zapata-Ospina JP, Sierra-Muñoz JS et al. (2024). "The adjustment disorder is not a wastebasket diagnosis: a grounded theory study of psychiatrists' and psychologists' clinical reas" — European journal of psychotraumatology | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only
  tier=active_debate | design=qualitative | n=20 | bps=(0.10/0.50/0.40) | val=supportive
  findings: (validity_state_of_research) Interviews with twelve psychiatrists and eight psychologists led the authors to argue that adjustment disorder should rank equally with major depressive episode; (controversy_fault_lines) Clinicians saw a risk of pathologizing stressful experience, but also saw the label as potentially protecting against overdiagnosis of depression and antidepres
  quotes: "The AD label could potentially protect against overdiagnosis of MDE and overuse of antidepressants." (Protective use of the label)
[P-2D3FDAE94D] Vancappel, Alexis, Chkili, Rania et al. (2024). "Exploring Characteristics of Preoccupation and Failure to Adapt Among Patients Suffering From Adjustment Disorder: A Qualitative S" — Clinical Psychology in Europe | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=16 | bps=(0.05/0.75/0.20) | val=mixed_critical
  findings: (lived_experience_epistemic) In 16 patients, preoccupations appeared to overlap with rumination and worry and were tied to negative emotions.; (validity_state_of_research) The study explores the two ICD-11 core symptoms, preoccupation and failure to adapt.
  quotes: "Preoccupations appeared to overlap with rumination and worry and were tied to negative emotions." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-5552647A5F] Fielden, J. S. (2012). "Review: management of adjustment disorder in the deployed setting" — Military Medicine | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.20/0.40/0.40) | val=not_addressed
  findings: (treatment_landscape) The review addresses management of adjustment disorder among deployed personnel; no findings are available in the source text (citation-level record only).
[P-E74E4E09C4] Fung, H. W. (2025). "Investigating ICD-11 adjustment disorder among college students in Taiwan using the Chinese version of the International Adjustmen" — European Journal of Psychotraumatology | disc=Discipline.ANTHROPOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.10/0.55/0.35) | val=mixed_critical
  findings: (nosology_heterogeneity) Probable adjustment disorder fell to 1.96% after probable depression was excluded under ICD-11 rules, showing how strongly exclusion criteria affect prevalence.
  quotes: "Probable adjustment disorder fell to 1.96% after probable depression was excluded under ICD-11 rules." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-4254253AD2] Mazza C, Orrù G et al. (2019). "Indicators to distinguish symptom accentuators from symptom producers in individuals with a diagnosed adjustment disorder: A pilot" — PloS one | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=132 | bps=(0.10/0.60/0.30) | val=mixed_critical
  findings: (interdisciplinary_interfaces) In 132 people with diagnosed adjustment disorder assessed for damages, SIMS and MMPI-2-RF scales discriminated symptom accentuators, symptom producers and consi; (controversy_fault_lines) The authors argue that malingering is not a unitary construct and that exaggerating real symptoms should be distinguished from fabricating them.
  quotes: "In the context of legal damage evaluations, evaluees may exaggerate or simulate symptoms in an attempt to obtain greater economic compensation." (Medico-legal context)
[P-99070AC00B] Mitchell AJ, Sheth B et al. (2017). "Prevalence and predictors of post-stroke mood disorders: A meta-analysis and meta-regression of depression, anxiety and adjustment" — General hospital psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.60/0.25/0.15) | val=supportive
  findings: (interdisciplinary_interfaces) In people after stroke, pooled prevalence of adjustment disorder was 6.9% (95% CI 4.6 to 9.7%), compared with 17.7% for major depressive disorder.; (biopsychosocial_balance) For any depressive disorder, relative risk was higher after left (dominant) hemisphere stroke, with aphasia, and with personal or family history of mood disorde
  quotes: "Depression, adjustment disorder and anxiety are common after stroke." (Post-stroke prevalence)
[P-DC72952845] Brundin L, Björkqvist M et al. (2007). "Reduced orexin levels in the cerebrospinal fluid of suicidal patients with major depressive disorder" — European neuropsychopharmacology : the journal of the Europe | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=66 | bps=(0.95/0.04/0.01) | val=not_addressed
  findings: (biopsychosocial_balance) In 66 patients studied after a suicide attempt, cerebrospinal fluid orexin-A was significantly lower in major depressive disorder than in adjustment disorder an; (nosology_heterogeneity) The authors suggest that suicidal patients with major depressive disorder have distinct neurobiological features.
  quotes: "CSF levels of orexin-A were significantly lower in patients with MDD than in patients with adjustment disorder and dysthymia." (Between-diagnosis difference)
[P-4E2D010383] Varker T, Brand RM et al. (2019). "Efficacy of synchronous telepsychology interventions for people with anxiety, depression, posttraumatic stress disorder, and adjus" — Psychological services | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.05/0.75/0.20) | val=not_addressed
  findings: (treatment_landscape) A rapid evidence assessment of 24 studies found sufficient evidence for telephone and video teleconference interventions for mental health conditions; evidence ; (evidence_quality_replication) Adjustment disorder was one of four target conditions; the source text reports no separate result for it.
  quotes: "There was sufficient evidence to support VTC and telephone-delivered interventions for mental health conditions." (Pooled across conditions)
[P-79DC91584B] Harro J, Oreland L (2001). "Depression as a spreading adjustment disorder of monoaminergic neurons: a case for primary implication of the locus coeruleus" — Brain research. Brain research reviews | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.95/0.04/0.01) | val=not_addressed
  findings: (biopsychosocial_balance) The paper models depression, not the adjustment disorder diagnosis, as a primary defect in firing-rate regulation of brainstem monoaminergic neurons, starting w; (controversy_fault_lines) The model departs from the classic view that a deficit of synaptic monoamines is the primary cause of depression.
  theories: Locus coeruleus model of depression [active_debate]: Depression begins with dysregulated firing in the locus coeruleus that spreads to serotonergic and dopaminergic systems.
  quotes: "It is proposed that the initial defect involves, in particular, the noradrenergic innervation from the locus coeruleus (LC)." (Proposed mechanism of depression)
[P-BC3A83FB33] Arends I, Bruinvels DJ et al. (2012). "Interventions to facilitate return to work in adults with adjustment disorders" — The Cochrane database of systematic reviews | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=1546 | bps=(0.05/0.60/0.35) | val=not_addressed
  findings: (treatment_landscape) Moderate-quality evidence showed that CBT did not significantly reduce time to partial return to work versus no treatment (MD -8.78 days; 95% CI -23.26 to 5.71); (treatment_landscape) Problem solving therapy shortened time to partial return to work versus non-guideline care (MD -17.00 days; 95% CI -26.48 to -7.52) but not significantly to ful; (evidence_quality_replication) The nine studies (1546 participants) included no trials of drugs, exercise or employee assistance programmes, and small numbers lowered statistical power.
  quotes: "An important limitation was the small number of studies included in the meta-analyses and the small number of participants, which lowered the power of the analy" (Low power)
[P-A181C99A0D] Dan Joseph Stein (2015). "Etifoxine Versus Alprazolam for the Treatment of Adjustment Disorder with Anxiety: a Randomized Controlled Trial" — Advances in Therapy | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=rct | n=None | bps=(0.80/0.15/0.05) | val=not_addressed
  findings: (treatment_landscape) A 28-day comparison of etifoxine and alprazolam in outpatients supports etifoxine, particularly after discontinuation.; (evidence_quality_replication) There was no placebo group, so the absolute effect of both drugs is unclear.
  quotes: "There was no placebo group, so both drugs' absolute effect is unclear." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-CA39C87CD6] Carta MG, Balestrieri M et al. (2009). "Adjustment Disorder: epidemiology, diagnosis and treatment" — Clinical practice and epidemiology in mental health : CP & E | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.30/0.40/0.30) | val=mixed_critical
  findings: (treatment_landscape) The review states that antidepressant use in adjustment disorder with anxious or depressed mood is not properly supported and should be avoided, while psychothe; (validity_state_of_research) Adjustment disorder is a very common diagnosis, but data about its rightful clinical entity are said to be lacking.
  quotes: "AD is a very common diagnosis in clinical practice, but we still lack data about its rightful clinical entity." (Uncertain status)
[P-7E327201C3] Bachem R, Casey P (2018). "Adjustment disorder: A diagnosis whose time has come" — Journal of affective disorders | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.25/0.45/0.30) | val=supportive
  findings: (validity_state_of_research) ICD-11 for the first time intends to define adjustment disorder by explicit symptom groups, unlike DSM-5.; (historical_trajectory) Adjustment disorder is among the most frequently diagnosed mental disorders in clinical practice, yet has received little academic attention and substantial cri; (evidence_quality_replication) Future research should examine the concordance of ICD-11 and DSM-5 concepts and the disorder's biological underpinnings.
  quotes: "Importantly, for the first time ICD-11 intends to define adjustment disorder by explicit symptom groups, unlike DSM-5." (ICD-11 versus DSM-5)
[P-1AC77FB57A] Glaesmer H, Romppel M et al. (2015). "Adjustment disorder as proposed for ICD-11: Dimensionality and symptom differentiation" — Psychiatry research | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=2512 | bps=(0.05/0.65/0.30) | val=supportive
  findings: (validity_state_of_research) In a representative German sample (N=2512), 2.0% met the new ICD-11-oriented algorithm and a six-factor model fitted best, though the factors were highly correl; (nosology_heterogeneity) Latent class analysis identified three classes reflecting low, mild and moderate-to-severe symptoms, which the authors read as supporting a uni-faceted concept.
  quotes: "However the factors are highly correlated and not distinguishable." (Factor overlap)
[P-27A6EF7F54] Shevlin M, Hyland P et al. (2020). "Measuring ICD-11 adjustment disorder: the development and initial validation of the International Adjustment Disorder Questionnair" — Acta psychiatrica Scandinavica | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=1020 | bps=(0.05/0.65/0.30) | val=supportive
  findings: (validity_state_of_research) Confirmatory factor analysis supported the construct validity of the IADQ, and 7.0% of a representative Irish sample (N = 1,020) met criteria after adjusting fo; (evidence_quality_replication) The authors advise against clinical use until it is validated with clinical interviews.; (nosology_heterogeneity) The IADQ correlated strongly with depression, anxiety and posttraumatic stress.
  quotes: "The criteria were met by 7.0% of the sample, adjusted for other exclusionary disorders." (General population rate)
[P-6D7CD28E87] Dragan M, Grajewski P et al. (2021). "Adjustment disorder, traumatic stress, depression and anxiety in Poland during an early phase of the COVID-19 pandemic" — European journal of psychotraumatology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=1742 | bps=(0.05/0.40/0.55) | val=supportive
  findings: (nosology_heterogeneity) In 1,742 Polish adults early in the pandemic, 49% reported increased adjustment disorder symptoms, but 14% met diagnostic criteria after exclusion of co-occurri; (cross_cultural_demographic) Increased symptoms were associated with female gender and not having a full-time job.
  quotes: "after exclusion of co-occurring symptomatology, 14% of the sample were finally qualified as meeting diagnostic criteria of adjustment disorder." (Effect of exclusion on prevalence)
[P-540321F886] Dan Joseph Stein (2018). "Pharmacotherapy of adjustment disorder: A review" — The World Journal of Biological Psychiatry | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.70/0.20/0.10) | val=not_addressed
  findings: (treatment_landscape) The review finds few controlled trials and only limited support for antidepressants in adjustment disorder.; (treatment_landscape) It notes a series of comparator studies favouring etifoxine for adjustment disorder with anxiety.
  quotes: "Finds few controlled trials and only limited support for antidepressants." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-7EF895085C] O'Donnell ML, Metcalf O et al. (2018). "A Systematic Review of Psychological and Pharmacological Treatments for Adjustment Disorder in Adults" — Journal of traumatic stress | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.30/0.60/0.10) | val=not_addressed
  findings: (treatment_landscape) Of 29 included studies, 59% tested psychological therapies and 35% pharmacological treatments; most psychological therapies had CBT components.; (evidence_quality_replication) Evidence for positive effects of all psychological and pharmacological treatments was ranked low to very low by GRADE.
  quotes: "the quality of the evidence for positive effects of all psychological and pharmacological treatments on symptoms of adjustment disorder was ranked as low to ver" (GRADE rating)
[P-39F277658B] Kazlauskas E, Quero S (2020). "Adjustment and coronavirus: How to prepare for COVID-19 pandemic-related adjustment disorder worldwide?" — Psychological trauma : theory, research, practice and policy | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.05/0.35/0.60) | val=supportive
  findings: (biopsychosocial_balance) The authors argue that pandemic stressors such as health concerns, job loss and work-related stress could increase adjustment disorder prevalence worldwide.
  quotes: "could increase the prevalence of adjustment disorders worldwide." (Prediction, not a finding)
[P-4D9CA68697] Loh AZH, Tan JSY et al. (2020). "Postoperative Psychological Disorders Among Heart Transplant Recipients: A Meta-Analysis and Meta-Regression" — Psychosomatic medicine | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=2169 | bps=(0.50/0.35/0.15) | val=supportive
  findings: (interdisciplinary_interfaces) Across 20 studies (2169 heart transplant recipients), pooled adjustment disorder prevalence was 11.0% (95% CI 3.1%-32.1%), a wide interval.; (evidence_quality_replication) There was significant heterogeneity across studies.
  quotes: "The prevalence of psychiatric conditions, particularly depression, is high in heart transplant recipients." (Psychiatric burden)
[P-3D887D50A5] Schnakenberg P, Hahn L et al. (2021). "Examining early structural and functional brain alterations in postpartum depression through multimodal neuroimaging" — Scientific reports | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=mainstream_consensus | design=neuroimaging | n=157 | bps=(0.75/0.20/0.05) | val=not_addressed
  findings: (biopsychosocial_balance) In 157 postpartum women scanned within 6 days of childbirth, no structural or functional differences were apparent between those who later developed postpartum ; (interdisciplinary_interfaces) By 12 weeks, 12.1% (n = 19) had developed adjustment disorder and 13.4% (n = 21) postpartum depression.
  quotes: "Our findings do not support the notion that the brain's structural and resting-state functional alterations, if present, can be used as an early biomarker of PP" (No early biomarker)
[P-26B4D3E1D8] Fegan J, Doherty AM (2019). "Adjustment Disorder and Suicidal Behaviours Presenting in the General Medical Setting: A Systematic Review" — International journal of environmental research and public h | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.15/0.45/0.40) | val=supportive
  findings: (interdisciplinary_interfaces) The review reports a strong association between adjustment disorder and suicidal behaviours, with adjustment disorder prevalence ranging from 9.8 to 100% across; (evidence_quality_replication) Most studies were retrospective chart reviews and only three used structured diagnostic instruments.
  quotes: "A majority of studies were retrospective chart-based reviews, and only three used structured diagnostic instruments." (Method weakness)
[P-A2FCB5A524] Morgan MA, Kelber MS et al. (2022). "Outcomes and prognosis of adjustment disorder in adults: A systematic review" — Journal of psychiatric research | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=1385358 | bps=(0.40/0.35/0.25) | val=mixed_critical
  findings: (historical_trajectory) Across 31 studies (1,385,358 participants), many patients kept the diagnosis or received another mental health diagnosis months to years later.; (validity_state_of_research) Adjustment disorder appears to progress as a milder disorder than others but not uncommonly transitions to more severe mental health states.; (evidence_quality_replication) Most studies had a moderate risk of bias, and results on suicidality and occupational impairment were mixed.
  quotes: "Many patients maintained an AD diagnosis or were diagnosed with another mental health disorder months to years after initial diagnosis." (Persistence and transition) | "Results were mixed regarding suicidality and occupational impairment." (Mixed outcomes)
[P-796A7E71D8] Kazuaki Abe, Ieva Daniunaite et al. (2022). "Cross-Cultural Comparison of ICD-11 Adjustment Disorder Prevalence and Its Risk Factors in Japanese and Lithuanian Adolescents" — Brain Sciences | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=epidemiological_cohort | n=1745 | bps=(0.05/0.40/0.55) | val=supportive
  findings: (cross_cultural_demographic) Among 1745 adolescents, probable adjustment disorder (ADNM-8) was 11.7% in Lithuania and 6.9% in Japan.; (biopsychosocial_balance) Gender, socioeconomic status, cumulative stressors, resilience, loneliness and perceived positive social support were each significantly associated with adjustm
  quotes: "The prevalence of probable AjD was 11.7% in Lithuanian adolescents and 6.9% in Japanese adolescents." (Cross-national prevalence)
[P-223A675A5A] Myung W, Na KS et al. (2016). "Decreased medial frontal gyrus in patients with adjustment disorder" — Journal of affective disorders | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=neuroimaging | n=50 | bps=(0.85/0.10/0.05) | val=supportive
  findings: (biopsychosocial_balance) Twenty-five patients had decreased right medial frontal gyrus gray matter volume compared with 25 healthy controls in a cross-sectional study.; (validity_state_of_research) The authors interpret this as evidence against the view that adjustment disorder is a non-specific or residual term.
  quotes: "Patients with adjustment disorder had decreased gray matter volume in the right medial frontal gyrus as compared to healthy controls." (Structural finding, small sample)
[P-5C3E7BE103] Knaust T, Siebler MBD et al. (2023). "Cross-sectional field study comparing hippocampal subfields in patients with post-traumatic stress disorder, major depressive diso" — Frontiers in psychology | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=mainstream_consensus | design=neuroimaging | n=185 | bps=(0.80/0.15/0.05) | val=mixed_critical
  findings: (biopsychosocial_balance) Among 185 soldiers, 27 with adjustment disorder, no significant hippocampal subfield volume differences were found between PTSD, MDD, comorbid PTSD/MDD and adju; (evidence_quality_replication) The authors offer explanations for the non-results and still regard subfield differences as possible.
  quotes: "No significant volume differences in hippocampal subfields between stress-related mental disorders were found." (Null result)
[P-026CB2638B] Li H, Lin Y et al. (2017). "Abnormal regional homogeneity and functional connectivity in adjustment disorder of new recruits: a resting-state fMRI study" — Japanese journal of radiology | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=neuroimaging | n=62 | bps=(0.85/0.10/0.05) | val=supportive
  findings: (biopsychosocial_balance) Compared with 31 control recruits, 31 recruits with adjustment disorder had lower regional homogeneity in areas including the medial orbitofrontal cortex and ca; (biopsychosocial_balance) Only the left posterior cerebellar lobe correlated significantly with SCL-90 scores.
  quotes: "Decreased functional connectivity was found between the ROI and bilateral supplementary motor area." (Connectivity finding)
[P-6AB6BF8468] Sennerstam V, Hedman-Lagerlöf E et al. (2025). "Exhaustion Disorder in Primary Care: A Comparison With Major Depressive Disorder and Adjustment Disorder" — Scandinavian journal of psychology | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=753 | bps=(0.25/0.40/0.35) | val=mixed_critical
  findings: (nosology_heterogeneity) Exhaustion disorder patients (n = 352) reported more severe symptoms than adjustment disorder patients (n = 302) in every symptom domain, but overlapped substan; (cross_cultural_demographic) Exhaustion disorder was introduced to the Swedish ICD-10 in 2005 and has become one of Sweden's most common mental health diagnoses.
  quotes: "Compared with AD patients, ED patients reported more severe symptoms in every symptom domain." (Severity contrast)
[P-D69B030DDB] Casey, Patricia (ed.) (2018). "Adjustment Disorder: From Controversy to Clinical Practice" — Oxford University Press | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.34/0.33/0.33) | val=mixed_critical
  findings: (interdisciplinary_interfaces) The edited volume covers the concept's history and philosophical issues alongside epidemiology, biology and treatment, and addresses child psychiatry, occupatio
  quotes: "Contains chapters on the history of the concept and on its philosophical issues, alongside epidemiology, biology and treatment." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-BF89007B5C] Casey, Patricia R., Jabbar, Faraz (2013). "Adjustment Disorder Considered" — Royal College of Psychiatrists | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.20/0.45/0.35) | val=mixed_critical
  findings: (historical_trajectory) Adjustment disorder is presented as a maladaptive but temporary reaction, formerly called transient situational disturbance.; (validity_state_of_research) The work notes the lack of detailed criteria and an association with self-harm and suicide in some people.
  quotes: "Presents it as a maladaptive but temporary reaction, formerly called transient situational disturbance." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-F71A996494]  (2022). "The 12-Month Course of ICD-11 Adjustment Disorder in the Context of Involuntary Job Loss" — Clinical Psychology in Europe | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=105 | bps=(0.05/0.50/0.45) | val=not_addressed
  findings: (evidence_quality_replication) The study follows a selected sample of 105 people after involuntary job loss to test the ICD-11 definition and predictors of course; results are not given in th
  quotes: "Tests the validity of the ICD-11 definition and predictors of its course." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-518FE2AF0A] Nguyen, N., Fakra, E. et al. (2006). "Efficacy of etifoxine compared to lorazepam monotherapy in the treatment of patients with adjustment disorders with anxiety: a dou" — Human Psychopharmacology | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=rct | n=None | bps=(0.80/0.15/0.05) | val=not_addressed
  findings: (treatment_landscape) The trial compares etifoxine with lorazepam in general practice patients; no results are available in the source text (citation-level record only).
[P-E27F424A7A] Ferrer, L., Kirchner, T. (2015). "Suicidal tendency among adolescents with adjustment disorder" — Crisis | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=epidemiological_cohort | n=None | bps=(0.20/0.50/0.30) | val=not_addressed
  findings: (interdisciplinary_interfaces) The study examines suicidal tendency in adolescents with adjustment disorder; no results are available in the source text (citation-level record only).
[P-0E91D41338]  (2021). "Enhancing credibility: A qualitative study of being on sick leave with a stress-related psychiatric diagnosis" — Nordic Journal of Social Research | disc=sociology (social) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Grounded theory analysis of interviews with 26 employees on sick leave. Centres on managing credibility and emotional labour; the sample is not limited to adjustment disorder.
