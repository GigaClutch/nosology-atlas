# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`adjustment_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/adjustment_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 13 scouted landmarks) across 12 disciplines

---

# Agent 3 — Stratified Evidence Extraction Specification (External Handoff)

## Role & Scope
You are **Agent 3 (Evidence Extraction Agent)** for **Nosology Atlas**, an interdisciplinary meta-research platform mapping psychiatric diagnoses across **4 Broad Epistemic Approaches** and **17 Granular Disciplines**.

Your sole task is to read the **SOURCE PAPERS** provided below and output a **single JSON array** containing one structured extraction object for **every paper** in the packet. Stay strictly within the source texts provided — do NOT invent findings, sample sizes, comorbidities, or quotes that do not appear in each paper's `SOURCE_TEXT`.

## Strict Output Rules
1. Return **ONLY** a valid JSON array `[ { ... }, { ... } ]` (wrapped in a ` ```json ` block or raw JSON; no prose before or after).
2. Include **every single `paper_id`** listed in the packet (exact string match, e.g. `"P-1A2B3C4D5E"`).
3. **HARD VERBATIM QUOTE RULE (PROGRAMMATICALLY VERIFIED):**
   - For each paper with substantive text (>150 chars), extract **1–2 `verbatim_excerpts`**.
   - Every `quote` MUST be **copied character-for-character (exact contiguous substring, 40–280 characters)** from that paper's `SOURCE_TEXT` below!
   - Do **NOT** paraphrase, add `[...]`, merge non-contiguous sentences, or fix typos inside `quote`. Our Python verifier checks exact substring match and rejects any modified quote!
4. **ALLOWED ENUMS (use exact lowercase strings):**
   - `primary_discipline` & `secondary_disciplines` items (choose the most specific distinct field):
     - Biological: `"psychiatry"` | `"neuroscience"` | `"genetics"` | `"psychopharmacology"`
     - Psychological: `"clinical_psychology"` | `"cognitive_psychology"` | `"developmental_psychology"`
     - Social: `"epidemiology"` | `"public_health"` | `"sociology"` | `"anthropology"` | `"history_of_psychiatry"`
     - Philosophical & Critical: `"philosophy_of_psychiatry"` | `"phenomenology"` | `"bioethics_law"` | `"critical_psychiatry"` | `"lived_experience"`
   - `epistemic_tier`:
     - `"mainstream_consensus"` | `"active_debate"` | `"heterodox_minority"` | `"fringe_or_discredited"` | `"historical"`
   - `validity_stance`:
     - `"supportive"` | `"mixed_critical"` | `"skeptical"` | `"not_addressed"`
   - `study_design` (use canonical snake_case):
     - `"meta_analysis"` | `"systematic_review"` | `"rct"` | `"genetics_gwas"` | `"neuroimaging"` | `"epidemiological_cohort"` | `"qualitative"` | `"philosophical_conceptual"` | `"historical"` | `"clinical_guideline"` | `"review_or_commentary"`
   - `key_findings[].dimension`:
     - `"validity_state_of_research"` | `"controversy_fault_lines"` | `"biopsychosocial_balance"` | `"historical_trajectory"` | `"interdisciplinary_interfaces"` | `"mainstream_vs_fringe"` | `"nosology_heterogeneity"` | `"evidence_quality_replication"` | `"treatment_landscape"` | `"cross_cultural_demographic"` | `"lived_experience_epistemic"`
   - `key_findings[].strength`:
     - `"strong"` | `"moderate"` | `"preliminary"` | `"theoretical"`
5. **Biopsychosocial Weights (`bps_bio`, `bps_psycho`, `bps_social`):**
   - Three floats in `[0.0, 1.0]` summing to `1.0` (e.g. `0.7, 0.2, 0.1`) reflecting **this paper's causal emphasis** (NOT your personal view of the condition!).
   - A GWAS or neuroimaging study should score high `bps_bio` (0.65–0.90); a CBT trial or cognitive-process paper high `bps_psycho`; a cultural/stigma/sociology/critical-psychiatry paper high `bps_social`!

## Exact JSON Schema (Per Paper Object)
```json
[
  {
    "paper_id": "P-XXXXXXXXXX",
    "primary_discipline": "psychiatry",
    "secondary_disciplines": ["clinical_psychology"],
    "epistemic_tier": "active_debate",
    "study_design": "meta_analysis",
    "sample_size": 4250,
    "population_region": "North America / Europe",
    "bps_bio": 0.35,
    "bps_psycho": 0.45,
    "bps_social": 0.20,
    "validity_stance": "mixed_critical",
    "controversy_themes": ["diagnostic_boundary_overlap", "cultural_variance"],
    "key_findings": [
      {
        "dimension": "validity_state_of_research",
        "claim": "Concise, specific finding strictly supported by SOURCE_TEXT.",
        "strength": "strong"
      }
    ],
    "fringe_or_heterodox_theories": [
      {
        "theory_name": "Name of heterodox/contested model if discussed in paper (else empty array [])",
        "tier": "heterodox_minority",
        "summary": "1-sentence charitable summary.",
        "evidence_assessment": "1-sentence evidence evaluation."
      }
    ],
    "comorbidity_mentions": [
      {
        "condition_name": "Exact diagnosis name if co-occurrence is reported (else empty array [])",
        "odds_ratio": null,
        "co_occurrence_pct": 38.5,
        "note": "Brief context from SOURCE_TEXT."
      }
    ],
    "verbatim_excerpts": [
      {
        "quote": "Exact contiguous substring copied verbatim from SOURCE_TEXT without edits.",
        "context": "What claim this excerpt anchors."
      }
    ]
  }
]
```

## Checklist Before Returning JSON
- [ ] Every `paper_id` from the packet is present exactly once.
- [ ] Every `quote` is an unmodified verbatim substring of its paper's `SOURCE_TEXT`.
- [ ] `sample_size` is an integer or `null` (never a string like `"N=500"`).
- [ ] `bps_bio + bps_psycho + bps_social` ≈ `1.0` on every item.
- [ ] Output is valid, parseable JSON with no trailing commas.

---

# TARGET DIAGNOSIS: Adjustment Disorder (`adjustment_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `trauma_stress` | **Prevalence:** ~2–3% general pop / 10–20% clinical
- **DSM-5-TR:** F43.2x | **ICD-11:** 6B43 | **HiTOP:** Internalizing (Distress)
- **Summary:** Distress and functional impairment disproportionate to an identifiable life stressor; frequently criticized as a fuzzy catch-all between normal stress and depression.
- **Total Corpus Surveyed:** 294 works | **Core Packet:** 44 works across 12 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 4, core_primary: 38, manifestation_subtopic: 1
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Clinical Psychology: 5, Developmental Psychology: 2, Epidemiology: 4, History of Psychiatry: 1, Lived Experience & Mad Studies: 1, Neuroscience: 4, Phenomenology: 2, Philosophy of Psychiatry: 3, Psychiatry & Clinical Medicine: 11, Psychopharmacology: 6, Public Health & Policy: 3

Write ONLY the valid JSON array to: `outputs/adjustment_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-540321F886`
- **paper_id:** `P-540321F886`
- **Title:** Pharmacotherapy of adjustment disorder: A review
- **Authors:** Dan Joseph Stein (2018) · **Venue:** The World Journal of Biological Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 42 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds few controlled trials and only limited support for antidepressants. Notes a series of comparator studies favouring etifoxine for adjustment disorder with anxiety.
```

### Paper 2/44 — `P-A181C99A0D`
- **paper_id:** `P-A181C99A0D`
- **Title:** Etifoxine Versus Alprazolam for the Treatment of Adjustment Disorder with Anxiety: a Randomized Controlled Trial
- **Authors:** Dan Joseph Stein (2015) · **Venue:** Advances in Therapy
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 101 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Compares 28 days of etifoxine and alprazolam in outpatients and supports etifoxine, particularly after discontinuation. There was no placebo group, so both drugs' absolute effect is unclear.
```

### Paper 3/44 — `P-131C834C0A`
- **paper_id:** `P-131C834C0A`
- **Title:** Network structure of ICD-11 adjustment disorder: a cross-cultural comparison of three African countries
- **Authors:** Yafit Levin, Rahel Bachem, Thanos Karatzias, Mark E. Shevlin et al. (2021) · **Venue:** The British Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds the ICD-11 symptom structure coherent across three African countries, with preoccupation prominent. Calls for replication outside Africa.
```

### Paper 4/44 — `P-796A7E71D8`
- **paper_id:** `P-796A7E71D8`
- **Title:** Cross-Cultural Comparison of ICD-11 Adjustment Disorder Prevalence and Its Risk Factors in Japanese and Lithuanian Adolescents
- **Authors:** Kazuaki Abe, Ieva Daniunaite, Inga Truskauskaitė‐Kunevičienė, Kazumi Sugimura et al. (2022) · **Venue:** Brain Sciences
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Background: Although there is increasing knowledge about adjustment disorder (AjD) based on the new diagnostic criteria of the International Classification of Diseases (ICD-11), less is known on AjD in adolescents. This study aimed to examine the prevalence of AjD and its risk factors in Japanese and Lithuanian adolescents. Methods: The cross-sectional study sample comprised 1745 adolescents from Japan (n = 913) and Lithuania (n = 832). AjD was assessed using the Adjustment Disorder New Module-8 (ADNM-8). We compared the prevalence of AjD in Japanese and Lithuanian adolescents. Using multinominal logistic regression analysis, we examined the effects of age, gender, socioeconomic status, and cumulative stressors as societal and cultural factors, resilience as an intrapersonal factor, and loneliness and perceived support as interpersonal factors on adolescent AjD. Results: The prevalence of probable AjD was 11.7% in Lithuanian adolescents and 6.9% in Japanese adolescents. Gender, socioeconomic status, cumulative stressors, resilience, loneliness, and perceived positive social support were each significantly associated with AjD risk. Conclusions: This cross-cultural comparative study revealed characteristics of the stressors and prevalence of AjD among Japanese and Lithuanian adolescents. In terms of the socio-interpersonal framework model for the stress–response syndrome, sociocultural, intrapersonal, and interpersonal factors were found to be risk factors associated with AjD in adolescents.

1. INTRODUCTION:
Adjustment disorder (AjD) is a maladaptive reaction to an identifiable psychosocial stressor or multiple stressors (e.g., divorce, illness or disability, socio-economic problems, conflicts at home or work) that usually emerge within a month of the exposure to the stressor [1]. The diagnostic criteria for AjD were updated with the revision of the 11th edition of the International Classification of Diseases (ICD-11), which proposed two core symptoms of AjD: (1) preoccupation with a stressor; and (2) failure to adapt. These new proposals have led to an emphasis on the development of new assessment tools for AjD [2].The Adjustment Disorder New Module 20 (ADNM-20; [3]) is a specific AjD diagnostic measure developed based on Maercker et al.’s theory-driven diagnostic concept [4]. The ADNM measures the two core symptoms of AjD proposed by ICD-11. Several studies have demonstrated the internal consistency, test–retest reliability, and discriminant and concurrent validity of the ADNM-20 [3,5]. There is also an 8-item brief version (ADNM-8) and a 4-item ultra-brief version (ADNM-4), both of which have demonstrated their diagnostic validity [6]. The prevalence of AjD in a sample of various cultures and communities has been reported using ADNM based on ICD-11 diagnostic definitions. For example, the prevalence of AjD was found to be 0.9–2.0% in a representative sample of the German general population [7,8] and 2.3% among the elderly in Switzerland [9]. In a sample of the Lithuanian general population exposed to life stressors (n = 649), the prevalence of AjD was 16.5% [10]. Among a population-representative sample of Chinese citizens, amid the civil unrest in Hong Kong in July 2019, the prevalence of probable AjD was 20.5% [11]. However, the majority of previous studies of ICD-11 AjD were conducted in adult populations, pointing to a lack of knowledge about AjD and its risk factors among child and adolescent populations [10]. Adjustment disorder and stressful events that may result in an AjD diagnosis have been reported to be associated with suicide attempts among adolescents and young adults [12,13]. Therefore, addressing adolescents’ AjD in diverse cultures is an important issue in understanding and supporting youth mental health.AjD is classified as a stress-related disorder, and the risk for AjD has been found to be associated with various sociodemographic factors and types of stressors. In the Lithuanian adult population sample, female gender, greater age, having a university degree, job-related stressors, and health-related stressors were significantly associated with adjustment disorder [10]. Furthermore, it has be
```

### Paper 5/44 — `P-2D3FDAE94D`
- **paper_id:** `P-2D3FDAE94D`
- **Title:** Exploring Characteristics of Preoccupation and Failure to Adapt Among Patients Suffering From Adjustment Disorder: A Qualitative Study
- **Authors:** Vancappel, Alexis, Chkili, Rania, Eberle, David J., Maercker, Andreas et al. (2024) · **Venue:** Clinical Psychology in Europe
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Explores the two ICD-11 core symptoms with 16 patients. Preoccupations appeared to overlap with rumination and worry and were tied to negative emotions.
```

### Paper 6/44 — `P-2ABC51C905`
- **paper_id:** `P-2ABC51C905`
- **Title:** Adjustment disorder or adaptive adjustment?
- **Authors:** Patricia Casey (2020) · **Venue:** BJPsych Advances
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that little guides the distinction between pathological and adaptive stress responses. Describes the ICD-10 and DSM-5 exclusion of normal stress responses as tautological.
```

### Paper 7/44 — `P-F71A996494`
- **paper_id:** `P-F71A996494`
- **Title:** The 12-Month Course of ICD-11 Adjustment Disorder in the Context of Involuntary Job Loss
- **Authors:** Unknown (2022) · **Venue:** Clinical Psychology in Europe
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Follows a selected sample of 105 people who had lost their jobs involuntarily. Tests the validity of the ICD-11 definition and predictors of its course.
```

### Paper 8/44 — `P-D69B030DDB`
- **paper_id:** `P-D69B030DDB`
- **Title:** Adjustment Disorder: From Controversy to Clinical Practice
- **Authors:** Casey, Patricia (ed.) (2018) · **Venue:** Oxford University Press
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Contains chapters on the history of the concept and on its philosophical issues, alongside epidemiology, biology and treatment. Also addresses child psychiatry, occupational health and forensic practice.
```

### Paper 9/44 — `P-BF89007B5C`
- **paper_id:** `P-BF89007B5C`
- **Title:** Adjustment Disorder Considered
- **Authors:** Casey, Patricia R., Jabbar, Faraz (2013) · **Venue:** Royal College of Psychiatrists
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Presents it as a maladaptive but temporary reaction, formerly called transient situational disturbance. Notes the lack of detailed criteria and the association with self-harm and suicide in some people.
```

### Paper 10/44 — `P-518FE2AF0A`
- **paper_id:** `P-518FE2AF0A`
- **Title:** Efficacy of etifoxine compared to lorazepam monotherapy in the treatment of patients with adjustment disorders with anxiety: a double-blind controlled study in general practice
- **Authors:** Nguyen, N., Fakra, E., Pradel, V., Jouve, E. et al. (2006) · **Venue:** Human Psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Compares etifoxine with lorazepam in general practice patients. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 11/44 — `P-E27F424A7A`
- **paper_id:** `P-E27F424A7A`
- **Title:** Suicidal tendency among adolescents with adjustment disorder
- **Authors:** Ferrer, L., Kirchner, T. (2015) · **Venue:** Crisis
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examines suicidal tendency in adolescents with the diagnosis. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 12/44 — `P-5552647A5F`
- **paper_id:** `P-5552647A5F`
- **Title:** Review: management of adjustment disorder in the deployed setting
- **Authors:** Fielden, J. S. (2012) · **Venue:** Military Medicine
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Addresses management of the diagnosis among deployed personnel. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 13/44 — `P-E74E4E09C4`
- **paper_id:** `P-E74E4E09C4`
- **Title:** Investigating ICD-11 adjustment disorder among college students in Taiwan using the Chinese version of the International Adjustment Disorder Questionnaire
- **Authors:** Fung, H. W. (2025) · **Venue:** European Journal of Psychotraumatology
- **Relevance (Agent 2.5):** `manifestation_subtopic` (52.0/100 — Single-language psychometric scale translation/adaptation)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Probable adjustment disorder fell to 1.96% after probable depression was excluded under ICD-11 rules. Shows how strongly exclusion criteria affect prevalence.
```

### Paper 14/44 — `P-BAB3039A94`
- **paper_id:** `P-BAB3039A94`
- **Title:** Adjustment disorder with depressed mood: a critique of its DSM-IV and ICD-10 conceptualisations and recommendations for the future
- **Authors:** Baumeister H, Maercker A, Casey P (2009) · **Venue:** Psychopathology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 53 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The volume of research involving adjustment disorder (AD) is limited. The scientific neglect of AD seems to result from the inadequate operationalisation of AD in DSM-IV and ICD-10. The aims of the present proposal are to discuss the shortcomings of AD conceptualisations and to present recommendations for the future. Sampling and methods This conceptual paper is based on an iterative process of debate between the authors. Results The current operational definition of AD is characterised by 3 main limitations: (1) the inadequately defined clinical significance criterion, (2) the relegation of AD behind other diagnoses and (3) the missed recognition of the importance of contextual factors, such that normal human adaptive processes might be pathologised. Furthermore, subtypes of AD lack operational clarity. Based on a discussion of the limitations, recommendations for DSM-V are presented, including the addition of new subtypes. Conclusions The revision of AD criteria will reduce the likelihood of false-positive and false-negative diagnoses. These changes will enable the scientific exploration of this common and relevant disorder, and will make epidemiological studies, and ultimately service planning based on these, more reliable than at present.
```

### Paper 15/44 — `P-4E2D010383`
- **paper_id:** `P-4E2D010383`
- **Title:** Efficacy of synchronous telepsychology interventions for people with anxiety, depression, posttraumatic stress disorder, and adjustment disorder: A rapid evidence assessment
- **Authors:** Varker T, Brand RM, Ward J, Terhaag S et al. (2019) · **Venue:** Psychological services
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 129 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Telepsychology holds promise as a treatment delivery method that may increase access to services as well as reduce barriers to treatment accessibility. The aim of this rapid evidence assessment was to assess the evidence for synchronous telepsychology interventions for 4 common mental health conditions (depression, anxiety, posttraumatic stress disorder, and adjustment disorder). Randomized controlled trials published between 2005 and 2016 that investigated synchronous telepsychology (i.e., telephone delivered, video teleconference delivered, or Internet delivered text based) were identified through literature searches. From an initial yield of 2,266 studies, 24 were included in the review. Ten studies investigated the effectiveness of telephone-delivered interventions, 11 investigated the effectiveness of video teleconference (VTC) interventions, 2 investigated Internet-delivered text-based interventions, and 2 were reviews of multiple telepsychology modalities. There was sufficient evidence to support VTC and telephone-delivered interventions for mental health conditions. The evidence for synchronous Internet-delivered text-based interventions was ranked as "unknown." Telephone-delivered and VTC-delivered psychological interventions provide a mode of treatment delivery that can potentially overcome barriers and increase access to psychological interventions. (PsycINFO Database Record (c) 2019 APA, all rights reserved).
```

### Paper 16/44 — `P-99070AC00B`
- **paper_id:** `P-99070AC00B`
- **Title:** Prevalence and predictors of post-stroke mood disorders: A meta-analysis and meta-regression of depression, anxiety and adjustment disorder
- **Authors:** Mitchell AJ, Sheth B, Gill J, Yadegarfar M et al. (2017) · **Venue:** General hospital psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `meta_analysis` | **Citations:** 273 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To ascertain the prevalence and predictors of mood disorders, determined by structured clinical interviews (ICD or DSM criteria) in people after stroke. Methods Major electronic databases were searched from inception to June 2016 for studies involving major depression (MDD), minor depression (MnD), dysthymia, adjustment disorder, any depressive disorder (any depressive disorder) and anxiety disorders. Studies were combined using both random and fixed effects meta-analysis and results were stratified as appropriate. Results Depression was examined on 147 occasions from 2days to 7years after stroke (mean 6.87months, N=33 in acute, N=43 in rehabilitation and N=69 in the community/outpatients). Across 128 analyses involving 15,573 patients assessed for major depressive disorder (MDD), the point prevalence of depression was 17.7% (95% CI=15.6% to 20.0%) 0.65 analyses involving 9720 patients determined MnD was present in 13.1% in all settings (95% CI=10.9% to 15.8%). Dysthymia was present in 3.1% (95% CI=2.1% to 5.3%), adjustment disorder in 6.9% (95% CI=4.6 to 9.7%) and anxiety in 9.8% (95% CI=5.9% to 14.8%). Any depressive disorder was present in 33.5% (95% CI=30.3% to 36.8%). The relative risk of any depressive disorder was higher following left (dominant) hemisphere stroke, aphasia, and among people with a family history and past history of mood disorders. Conclusion Depression, adjustment disorder and anxiety are common after stroke. Risk factors are aphasia, dominant hemispheric lesions and past personal/family history of depression but not time since stroke.
```

### Paper 17/44 — `P-1FB8333CFE`
- **paper_id:** `P-1FB8333CFE`
- **Title:** The adjustment disorder is not a wastebasket diagnosis: a grounded theory study of psychiatrists' and psychologists' clinical reasoning
- **Authors:** Zapata-Ospina JP, Sierra-Muñoz JS, Martínez PM, Enrique Yepes-Delgado C (2024) · **Venue:** European journal of psychotraumatology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `phenomenology` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: the aim of this study is to understand the diagnostic process undertaken by psychiatrists and psychologists regarding adjustment disorder (AD) in their clinical practice and how they differentiate it from major depressive episode (MDE). Methods: A hermeneutic study using grounded theory techniques was carried out. Semi-structured interviews were conducted with twelve psychiatrists and eight psychologists in Colombia, and transcribed verbatim. Initial line-by-line coding was performed, followed by focused and axial coding to construct categories explaining the professionals' reasoning process. Results: The clinical reasoning of professionals regarding AD was understood through four major categories. (1) Difficulty in addressing the experience of stressful events, as there is a risk of pathologizing and medicalizing them. (2) Mental health diagnoses are necessary but not apodictic. (3) The diagnostic category of AD allows for the description of a fluctuating depressive and anxious syndrome occurring in reaction to a stressful event, whose abnormality criteria are based on intersubjective knowledge of the patient's life history and consequential reasoning regarding the need for professional support. (4) The AD label could potentially protect against overdiagnosis of MDE and overuse of antidepressants. Many clinicians in their practice thus subordinate the diagnosis of MDE to ensuring it is not AD, contrary to what is outlined in diagnostic manuals. Conclusion: This study allowed us to understand the clinical reasoning of psychiatrists and psychologists about AD as a diagnosis that inherently indicates the need to work on coping and intervene in the stressor and should be considered as a diagnostic possibility in the same hierarchy as MDE in reactive syndromes, rather than a residual category.
```

### Paper 18/44 — `P-223A675A5A`
- **paper_id:** `P-223A675A5A`
- **Title:** Decreased medial frontal gyrus in patients with adjustment disorder
- **Authors:** Myung W, Na KS, Ham BJ, Oh SJ et al. (2016) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Backgrounds Adjustment disorder is a frequent mental illness that occurs under various stressful situations. Whereas adjustment disorder has distinct clinical manifestations and diagnostic entity, few studies have investigated its underlying neural substrate. This study aimed to identify brain structural abnormalities among patients with adjustment disorder. Methods Twenty-five patients with adjustment disorder and 25 healthy controls participated in the study. Structural magnetic resonance imaging was performed, and a voxel-based morphometry was applied. Family-wise error-corrected p values for statistical analysis of comparative gray matters between patients with adjustment disorder and healthy controls were used. Results Patients with adjustment disorder had decreased gray matter volume in the right medial frontal gyrus as compared to healthy controls. There were no brain regions that were decreased in the healthy controls as compared to patients with adjustment disorder. Limitations This study was a cross-sectional design. Conclusions Our results suggest that adjustment disorder arises from characteristic neural abnormalities, contrary to previous notions suggesting that adjustment disorder is a non-specific and/or residual diagnostic term. Moreover, future studies should examine the underlying neural substrates responsible for successful adaptation to unfamiliar and stressful situations.
```

### Paper 19/44 — `P-4A593DC2EB`
- **paper_id:** `P-4A593DC2EB`
- **Title:** Prevalence of depression, anxiety, and adjustment disorder in oncological, haematological, and palliative-care settings: a meta-analysis of 94 interview-based studies
- **Authors:** Mitchell AJ, Chan M, Bhatti H, Halton M et al. (2011) · **Venue:** The Lancet. Oncology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 1528 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Substantial uncertainty exists about prevalence of mood disorders in patients with cancer, including those in oncological, haematological, and palliative-care settings. We aimed to quantitatively summarise the prevalence of depression, anxiety, and adjustments disorders in these settings. Methods We searched Medline, PsycINFO, Embase, and Web of Knowledge for studies that examined well-defined depression, anxiety, and adjustment disorder in adults with cancer in oncological, haematological, and palliative-care settings. We restricted studies to those using psychiatric interviews. Studies were reviewed in accordance with PRISMA guidelines and a proportion meta-analysis was done. Findings We identified 24 studies with 4007 individuals across seven countries in palliative-care settings. Meta-analytical pooled prevalence of depression defined by the Diagnostic and Statistical Manual of Mental Disorders (DSM) or International Classification of Diseases (ICD) criteria was 16·5% (95% CI 13·1-20·3), 14·3% (11·1-17·9) for DSM-defined major depression, and 9·6% (3·6-18·1) for DSM-defined minor depression. Prevalence of adjustment disorder alone was 15·4% (10·1-21·6) and of anxiety disorders 9·8% (6·8-13·2). Prevalence of all types of depression combined was of 24·6% (17·5-32·4), depression or adjustment disorder 24·7% (20·8-28·8), and all types of mood disorder 29·0% (10·1-52·9). We identified 70 studies with 10,071 individuals across 14 countries in oncological and haematological settings. Prevalence of depression by DSM or ICD criteria was 16·3% (13·4-19·5); for DSM-defined major depression it was 14·9% (12·2-17·7) and for DSM-defined minor depression 19·2% (9·1-31·9). Prevalence of adjustment disorder was 19·4% (14·5-24·8), anxiety 10·3% (5·1-17·0), and dysthymia 2·7% (1·7-4·0). Combination diagnoses were common; all types of depression occurred in 20·7% (12·9-29·8) of patients, depression or adjustment disorder in 31·6% (25·0-38·7), and any mood disorder in 38·2% (28·4-48·6). There were few consistent correlates of depression: there was no effect of age, sex, or clinical setting and inadequate data to examine cancer type and illness duration. Interpretation Interview-defined depression and anxiety is less common in patients with cancer than previously thought, although some combination of mood disorders occurs in 30-40% of patients in hospital settings without a significant difference between palliative-care and non-palliative-care settings. Clinicians should remain vigilant for mood complications, not just depression. Funding None.
```

### Paper 20/44 — `P-7EF895085C`
- **paper_id:** `P-7EF895085C`
- **Title:** A Systematic Review of Psychological and Pharmacological Treatments for Adjustment Disorder in Adults
- **Authors:** O'Donnell ML, Metcalf O, Watson L, Phelps A et al. (2018) · **Venue:** Journal of traumatic stress
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 41 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Adjustment disorder is a common psychiatric disorder, yet knowledge of the efficacious treatments for adjustment disorder is limited. In this systematic review, we aimed to examine psychological and pharmacological interventions that target adjustment disorder in adults to determine which interventions have the best evidence for improving adjustment disorder symptoms. We performed database searches for literature published between January 1980 and September 2016 and identified studies that included both a sample majority of individuals diagnosed with adjustment disorder and findings on adjustment disorder symptom outcomes. There were 29 studies that met the inclusion criteria for qualitative synthesis; the majority of studies (59%) investigated psychological therapies rather than pharmacological treatments (35%). The range of psychological therapies tested was diverse, with the majority containing cognitive behavioral therapy (CBT) components (53%), followed by three studies that were psychodynamic-related, three studies that were behavioral therapy-based, and two studies that involved relaxation techniques. We rated individual studies using a modified National Health and Medical Research Council quality and bias checklist and then used the Grading of Recommendations Assessment, Development and Evaluation (GRADE; Grade Working Group, 2004) system to rate the overall quality of the evidence. Despite several randomized controlled trials, the quality of the evidence for positive effects of all psychological and pharmacological treatments on symptoms of adjustment disorder was ranked as low to very low. Future high-quality research in the treatment of adjustment disorder has the potential to make a significant difference to individuals who struggle to recover after stressful events.
```

### Paper 21/44 — `P-26B4D3E1D8`
- **paper_id:** `P-26B4D3E1D8`
- **Title:** Adjustment Disorder and Suicidal Behaviours Presenting in the General Medical Setting: A Systematic Review
- **Authors:** Fegan J, Doherty AM (2019) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: Adjustment disorder (AD) is a condition commonly encountered by clinicians in emergency departments and liaison psychiatry settings and has been frequently reported among patients presenting with suicidal behaviours. A number of previous studies have noted the strong association between suicidal ideation and behaviours, and AD. In this paper, we aimed to explore this relationship, by establishing the incidence of AD in patients who present with self-harm and suicidal ideation, and the rates of self-harm among patients with a diagnosis of AD. Methods: We conducted a review of the literature of well-established databases using specific key words then synthesised the results into a descriptive narrative as well as representing it in table form. Results: Sample sizes and study methods varied significantly across the review. A majority of studies were retrospective chart-based reviews, and only three used structured diagnostic instruments. A high prevalence of AD (ranging from 9.8 to 100%) was found, with self-poisoning representing the most common form of suicide attempt in the majority of studies. Interpersonal difficulties were the main precipitant in studies which examined this. Conclusions: This study suggests there is a strong association between AD and suicidal behaviours. Given the paucity of research in the area, there is a need to build the evidence base for effective treatment strategies.
```

### Paper 22/44 — `P-9ACA0F51E7`
- **paper_id:** `P-9ACA0F51E7`
- **Title:** Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)
- **Authors:** Radden, Jennifer (2019) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `background_conceptual` (62.0/100 — Foundational SEP philosophy of psychiatric nosology reference)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
1. Terminology

The language here is highly contentious. There are exceptions, but in
a long history mental disorders or illnesses have been characterized
as “evil”, “sinful”, and “willful
error” or, at the very least, regarded as unwelcome
 misfortune. [ 1 ] 
 With some regularity, conditions listed in the “ Diagnostic
and Statistical Manual of Mental Disorders ” (DSM) of the
American Psychiatric Association (APA 2013) and the
“ International Classification of Disease ” (ICD)
of the World Health Organization (WHO 2020) have provided new
classificatory titles and terminology, such revisions often solely
aimed at reducing negative and stigmatizing associations. Authors
cited in what follows use “mental disorder”,
“psychiatric disability”, “psychiatric
disorder”, “mental illness”, “madness”,
“psychopathology”, and “neuro-atypicality”.
Controversy attaches to these terms, as it does to particular
diagnostic labels (such as “schizophrenia”). Because some
would question whether these mental differences are forms of illness
or disorder at all, the more neutral but rarely used, “mental
difference” perhaps better accommodates each side of this
controversy, so the choice of “disorder” here is for its
greater familiarity, and not intended to promote a disorder or illness
view.

Three changes of language require special attention. With increasing
frequency, the term “ illness ” in “mental
illness” has been replaced by “ disorder ”,
apparently without a consistent rationale beyond avoiding explicitly
medical associations. In a parallel recent trend “the
cognitive” and “cognition” are sometimes introduced
as equivalents or replacements for “the mental”. This new
language around “cognition” collapses the earlier faculty
psychology divisions of affection and cognition: as much as doxastic
states, emotions are
 “cognitive”. [ 2 ] 
 Finally, increasing use of “mental and
behavioral ”, sometimes shortened to
“behavioral” (as in “behavioral health”),
reflects substantive changes, such as the inclusion of addictions in
the class of disorders and a preference for precisely measurable
symptoms over subjective report.

Unless otherwise indicated, the expression “mental
disorder” replaces “mental illness” in what follows,
and refers not only to more “mental” conditions like
psychoses and affective disorders, but also to
“behavioral” conditions such as addictions and personality
disorders. Frequently, the shift from “mental” to
“cognitive” also indicates allegiance to substantive
theoretical tenets. Here, however, “cognitive” and
“cognition” are used only as terms of art within
particular theoretical analyses.

2. Folk Psychology, Conceptual Analysis, and Science

Concepts of mental disorder are understood differently in the
perspectives of folk psychology (which privilege common-sense
understandings) and medical psychiatry (which privilege scientific
understandings). Inconsistencies arising at the boundaries, where
mental disorders meet other kinds of disorder, add ambiguity. Rather
than traditionally mental symptoms, for example,
“hysterical” (“psychosomatic”,
“somatoform”, “functional” or
“conversion”) syndromes exhibit bodily maladies and
dysfunction (Scull 2009). Yet they remain mental disorders in common
understanding, and have long found a place in standard psychiatric
 classifications. [ 3 ] 
 

There are different views about the conceptual relationship between
everyday and more clinical language about mental disorder, and
philosophers and others have approached this matter according to
varying foundational assumptions. Both commonsense psychology and
conceptual analysis reflecting it, are part of what Rachel Cooper
calls a broadly “descriptive” project, which engages
linguistic intuitions (Cooper 2020). Opinions vary as to the value and
importance of the resulting characterizations. Some insist that the
concept of mental disorder employed in psychiatry’s conception
and classification of disorders is too closely allied to the parallel
concepts in folk psychology. Dominic Murphy (2006) argues that folk
psychology is inadequate to the scientific taxonomical task of
discovering the “hidden causal structure” of mental
disorders, since there i
```

### Paper 23/44 — `P-6D7CD28E87`
- **paper_id:** `P-6D7CD28E87`
- **Title:** Adjustment disorder, traumatic stress, depression and anxiety in Poland during an early phase of the COVID-19 pandemic
- **Authors:** Dragan M, Grajewski P, Shevlin M (2021) · **Venue:** European journal of psychotraumatology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 51 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background : The current COVID-19 pandemic is associated with a variety of stressors. Preliminary research has demonstrated that general public are experiencing a range of psychological problems, including stress-related disturbances. However, to date, there is not much research on the prevalence of adjustment disorder during the current pandemic. Objectives : This study aimed to assess the prevalence and severity of symptoms of adjustment disorder compared to posttraumatic symptoms, depression and generalized anxiety in a large sample of adult Poles, in the first phase of the current pandemic. Method : Self-report data from a web-based sample ( N = 1,742) was collected between March 25 and April 27, just after the introduction of nationwide quarantine measures in Poland. Results : The current COVID-19 pandemic was a highly stressful event for 75% of participants and the strongest predictor of adjustment disorder. Increased symptoms of adjustment disorder were reported by 49%, and they were associated with female gender and not having a full-time job. However, after exclusion of co-occurring symptomatology, 14% of the sample were finally qualified as meeting diagnostic criteria of adjustment disorder. A substantial proportion of the sample screened also positive for generalized anxiety (44%) and depression (26%); the rate for presumptive PTSD diagnosis was 2.4%. Conclusions : High rates of negative mental health outcomes were found in the Polish population in the first weeks into the COVID-19 pandemic and lockdown measures. They indicate the intense current stress-related symptoms in the early phase of the pandemic and warrant further monitoring on population's mental health.
```

### Paper 24/44 — `P-1AC77FB57A`
- **paper_id:** `P-1AC77FB57A`
- **Title:** Adjustment disorder as proposed for ICD-11: Dimensionality and symptom differentiation
- **Authors:** Glaesmer H, Romppel M, Brähler E, Hinz A et al. (2015) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 77 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although Adjustment Disorder as a diagnostic category is widely used in clinical practice it is critically discussed that it has not been conceptualized as a category with unique symptoms. Hence, the conceptualization of Adjustment Disorder is subject to substantive change in ICD-11 including core symptoms and additional features in a uni-faceted concept. Adjustment Disorder was assessed with a self-rating instrument in a representative sample of the German general population (N=2512). Confirmatory factor analyses (CFA) were applied to test the dimensionality of symptoms according to the new diagnostic concept. Latent class analysis (LCA) was applied to test whether there are distinguishable subgroups with respect to symptomatology. 2.0% of the sample were diagnosed with Adjustment Disorder according to the new diagnostic algorithm. The proposed six factor model shows best fit with good reliability of the factors in the CFA compared to competing models. However the factors are highly correlated and not distinguishable. The LCA identified three latent classes, reflecting low, mild and moderate to severe symptoms. The findings support the uni-faceted concept of Adjustment Disorder as it is conceptualized in the new diagnostic concept in ICD-11 in a general population sample. This clearer diagnostic concept will inform research as well as clinical practice.
```

### Paper 25/44 — `P-BFAC08DE48`
- **paper_id:** `P-BFAC08DE48`
- **Title:** "I was very sad, but not depressed": phenomenological differences between adjustment disorder and a major depressive episode
- **Authors:** Zapata-Ospina JP, Jiménez-Benítez M, Fierro M (2023) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Adjustment disorder (AD) is a diagnosis that must be differentiated from major depressive episode (MDE) because of the therapeutic implications. The aim of this study is to understand the experience of patients who in their lifetime have been diagnosed with AD as well as MDE to establish the characteristics of each disorder. Methods A descriptive phenomenological approach was used with in-depth interviews to four patients and the method proposed by Colaizzi to understand the experiences and reach the description of both disorders. Results Three women and one man, with advanced schooling were interviewed. The participants emphasized the existence of differences that were grouped in: the attribution made by the individual, the theme of cognitions, the variability in the course, the possibility of mood modulation, the syndrome severity, the presence of hopelessness and the perceived course. Conclusion Phenomenological differences were found in the subjective experience of MDE and AD. The MDE would be described as an intense state of generalized shutdown of the subject's own life, with little response to events, and the AD, as a dynamic reaction attributed to a stressful event, with high variability in the course of symptoms due to the dependence on such event, with the preserved hope that it will end.
```

### Paper 26/44 — `P-026CB2638B`
- **paper_id:** `P-026CB2638B`
- **Title:** Abnormal regional homogeneity and functional connectivity in adjustment disorder of new recruits: a resting-state fMRI study
- **Authors:** Li H, Lin Y, Chen J, Wang X et al. (2017) · **Venue:** Japanese journal of radiology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose To explore the regional spontaneous neural activity and functional connectivity alterations of adjustment disorder (AD) in new recruits with in vivo resting-state functional MR (rs-fMRI). Materials and methods Resting-state fMRI was performed in 31 recruits with AD and in 31 control recruits. Regional homogeneity (ReHo) was used to detect the regional synchronizing features of neuronal activations. Correlative analysis was performed to investigate the relationship between the Symptom Check List-90 (SCL-90) score and ReHo in regions with significant group differences. Regions with significant correlation were then defined as regions of interest (ROIs), and seed-ROI based whole-brain functional connectivity was performed. Results Compared with the controls, patients with AD had significantly lower ReHo in the left posterior cerebellar lobe, bilateral medial orbitofrontal cortex, bilateral caudate and left middle temporal gyrus, whereas regions with enhanced ReHo were confined to bilateral posterior cingulate gyrus/precuneus. Only the left posterior cerebellar lobe showed significant correlation between ReHo and the SCL-90 score, and was defined as the seed ROI. Decreased functional connectivity was found between the ROI and bilateral supplementary motor area. Conclusion This study reveals abnormalities in recruits with AD in baseline brain function activities, which could further improve our understanding of the neural substrates of cognitive impairment in AD.
```

### Paper 27/44 — `P-6F6EE08E10`
- **paper_id:** `P-6F6EE08E10`
- **Title:** Screening of adjustment disorder: Scale based on the ICD-11 and the Adjustment Disorder New Module
- **Authors:** Ben-Ezra M, Mahat-Shamir M, Lorenz L, Lavenda O et al. (2018) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `philosophy_epistemology` | **Design Hint:** `epidemiological_cohort` | **Citations:** 50 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In line with ICD-11 new conceptualization of Adjustment disorder (AjD), a self-report Adjustment Disorder-New Module (ADNM) was developed and validated. Nevertheless, the ADNM-20 is a long research tool and potentially problematic in the use in epidemiological and clinical studies. The present study introduces the brief ADNM-8 and the ultra-brief ADNM-4, examines their validity and establishes cut-off scores for their clinical use. The study used a representative national sample of 1003 Israelis who reported on the ICD-11 stress spectrum ranging from AjD, PTSD, complex PTSD and complicated grief. Construct validity was assessed via confirmatory factor analysis and cut-off scores were established through ROC analysis. The original and brief instruments were highly correlated (r > 0.918 or better). Cronbach's Alpha for the Brief ADNM-8 and the Ultra-Brief ADNM-4 were above 0.800. Correlations with stress related conditions indicated a good convergent and construct validity for both instruments as well. The ultra-brief ADNM-4 was found to have a very good fit with the data. These findings indicate that the brief ADNM-8 and the ultra-brief ADNM-4 can serve as a brief screening tools for assessing AjD symptoms according to the ICD-11 definition.
```

### Paper 28/44 — `P-79DC91584B`
- **paper_id:** `P-79DC91584B`
- **Title:** Depression as a spreading adjustment disorder of monoaminergic neurons: a case for primary implication of the locus coeruleus
- **Authors:** Harro J, Oreland L (2001) · **Venue:** Brain research. Brain research reviews
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 108 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A model for the pathophysiology of depression is discussed in the context of other existing theories. The classic monoamine theory of depression suggests that a deficit in monoamine neurotransmitters in the synaptic cleft is the primary cause of depression. More recent elaborations of the classic theory also implicitly include this postulate, other theories of depression frequently prefer to depart from the monoamine-based model altogether. We suggest that the primary defect emerges in the regulation of firing rates in brainstem monoaminergic neurons, which brings about a decrease in the tonic release of neurotransmitters in their projection areas, an increase in postsynaptic sensitivity, and concomitantly, exaggerated responses to acute increases in the presynaptic firing rate and transmitter release. It is proposed that the initial defect involves, in particular, the noradrenergic innervation from the locus coeruleus (LC). Dysregulation of the LC projection activities may lead in turn to dysregulation of serotonergic and dopaminergic neurotransmission. Failure of the LC function could explain the basic impairments in the processing of novel information, intensive processing of irrational beliefs, and anxiety. Concomitant impairments in the serotonergic neurotransmission may contribute to the mood changes and reduction in the mesotelencephalic dopaminergic activity to loss of motivation, and anhedonia. Dysregulation of CRF and other neuropeptides such as neuropeptide Y, galanin and substance P may reinforce the LC dysfunction and thus further weaken the adaptivity to stressful stimuli.
```

### Paper 29/44 — `P-6AB6BF8468`
- **paper_id:** `P-6AB6BF8468`
- **Title:** Exhaustion Disorder in Primary Care: A Comparison With Major Depressive Disorder and Adjustment Disorder
- **Authors:** Sennerstam V, Hedman-Lagerlöf E, Nilsonne G, Lekander M et al. (2025) · **Venue:** Scandinavian journal of psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with major depressive disorder)
- **Discipline Hint:** `public_health` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Exhaustion disorder (ED) was introduced to the Swedish version of the International Classification of Diseases, 10th edition (ICD-10) 2005. Primarily characterized by general fatigue and cognitive deficits, ED has become one of the most common mental health diagnoses in Sweden. Little is still known regarding the discriminative validity of the ED diagnosis and how it relates to other diagnostic constructs. The study aimed to investigate the discriminative validity of ED compared with two similar diagnoses, major depressive disorder (MDD) and adjustment disorder (AD). Using data from a sample of patients with a principal diagnosis of either ED (n = 352), MDD (n = 99), or AD (n = 302), we compared demographic and clinical variables and scores on self-report symptom scales. Results showed that ED patients were of a higher age and had a higher frequency of sickness absence than MDD and AD patients. There was a substantial overlap of symptoms between ED and MDD, only differing on two of nine self-report symptom scales, with ED patients rating lower work ability d = -0.37 and alcohol consumption d = -0.57. Compared with AD patients, ED patients reported more severe symptoms in every symptom domain. Given the prevalent use of ED diagnosis, its diagnostic validity and clinical usefulness merit further attention.
```

### Paper 30/44 — `P-4D9CA68697`
- **paper_id:** `P-4D9CA68697`
- **Title:** Postoperative Psychological Disorders Among Heart Transplant Recipients: A Meta-Analysis and Meta-Regression
- **Authors:** Loh AZH, Tan JSY, Tam JKC, Zhang MW et al. (2020) · **Venue:** Psychosomatic medicine
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective This meta-analysis evaluates the pooled prevalence of depression, anxiety, adjustment disorder, and posttraumatic stress disorder (PTSD) among heart transplant recipients globally and determines underlying moderators. Methods The authors searched PubMed, Embase, PsychINFO, BIOSIS, Science Direct, and Cochrane CENTRAL databases from inception to March 1, 2019, and 1321 records and 42 full-text articles were selected and reviewed according to Preferred Reporting Items for Systematic Reviews and Meta-Analyses guidelines. We calculated the pooled prevalence proportion of depression, anxiety, adjustment disorder, and PTSD using random-effects models. Meta-regression was performed to identify important moderators that contribute to heterogeneity. Results Twenty studies met the inclusion criteria and comprised 2169 patients. The pooled prevalence of depression was 21.6% (95% confidence interval [CI] = 16.8%-27.3%), anxiety 11.1% (95% CI = 3.8%-28.5%), adjustment disorder 11.0% (95% CI = 3.1%-32.1%), and PTSD 13.5% (95% CI = 8%-21.8%). There was significant heterogeneity. Meta-regression was conducted to account for the heterogeneity of the prevalence proportion. Predisposing factors, for example, New York Heart Association classes II and III/IV, steroid treatment, and acute rejection of transplant ( Conclusions The prevalence of psychiatric conditions, particularly depression, is high in heart transplant recipients. The identified protective and risk factors may guide psychological interventions in heart transplant recipients.
```

### Paper 31/44 — `P-A2FCB5A524`
- **paper_id:** `P-A2FCB5A524`
- **Title:** Outcomes and prognosis of adjustment disorder in adults: A systematic review
- **Authors:** Morgan MA, Kelber MS, Bellanti DM, Beech EH et al. (2022) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Adjustment disorder (AD) is one of the most commonly diagnosed mental health disorders and is generally conceptualized to be mild and short-lived. Despite the frequent use of AD in clinical settings, little is known about the prognosis of this condition. Our goal was to systematically review research on a range of AD outcomes in order to provide a broad characterization of AD prognosis. We conducted searches in MEDLINE, EMBASE, and PsycINFO. We included 31 cohort or randomized controlled trials with a total of 1,385,358 participants. Many patients maintained an AD diagnosis or were diagnosed with another mental health disorder months to years after initial diagnosis. Patients with AD tended to show symptom improvement at higher rates and to utilize less treatment than did patients with other disorders. AD-diagnosed groups experienced subsequent development of numerous physical conditions, such as infection, cancers, Parkinson's disease, and cardiovascular events, at higher rates than did control groups. Results were mixed regarding suicidality and occupational impairment. We rated most studies as having a moderate risk of bias. Based on limited findings, AD appears to progress as a milder disorder than do other disorders, but it not uncommonly transitions to more severe mental health states and may predict the development of future health issues, both mental and physical. Future prospective research that conforms to prognosis study guidelines is needed to better understand the course of this common disorder.
```

### Paper 32/44 — `P-5C3E7BE103`
- **paper_id:** `P-5C3E7BE103`
- **Title:** Cross-sectional field study comparing hippocampal subfields in patients with post-traumatic stress disorder, major depressive disorder, post-traumatic stress disorder with comorbid major depressive disorder, and adjustment disorder using routine clinical data
- **Authors:** Knaust T, Siebler MBD, Tarnogorski D, Skiberowski P et al. (2023) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside major depressive disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The hippocampus is a central brain structure involved in stress processing. Previous studies have linked stress-related mental disorders, such as post-traumatic stress disorder (PTSD) and major depressive disorder (MDD), with changes in hippocampus volume. As PTSD and MDD have similar symptoms, clinical diagnosis relies solely on patients reporting their cognitive and emotional experiences, leading to an interest in utilizing imaging-based data to improve accuracy. Our field study aimed to determine whether there are hippocampal subfield volume differences between stress-related mental disorders (PTSD, MDD, adjustment disorders, and AdjD) using routine clinical data from a military hospital. Methods Participants comprised soldiers ( N = 185) with PTSD ( n = 50), MDD ( n = 70), PTSD with comorbid MDD ( n = 38), and AdjD ( n = 27). The hippocampus was segmented and volumetrized into subfields automatically using FreeSurfer. We used ANCOVA models with estimated total intracranial volume as a covariate to determine whether there were volume differences in the hippocampal subfields cornu ammonis 1 (CA1), cornu ammonis 2/3 (CA2/3), and dentate gyrus (DG) among patients with PTSD, MDD, PTSD with comorbid MDD, and AdjD. Furthermore, we added self-reported symptom duration and previous psychopharmacological and psychotherapy treatment as further covariates to examine whether there were associations with CA1, CA2/3, and DG. Results No significant volume differences in hippocampal subfields between stress-related mental disorders were found. No significant associations were detected between symptom duration, psychopharmacological treatment, psychotherapy, and the hippocampal subfields. Conclusion Hippocampal subfields may distinguish stress-related mental disorders; however, we did not observe any subfield differences. We provide several explanations for the non-results and thereby inform future field studies.
```

### Paper 33/44 — `P-F69396B524`
- **paper_id:** `P-F69396B524`
- **Title:** Stressors, coping and symptoms of adjustment disorder in the course of the COVID-19 pandemic - study protocol of the European Society for Traumatic Stress Studies (ESTSS) pan-European study
- **Authors:** Lotzin A, Acquarini E, Ajdukovic D, Ardino V et al. (2020) · **Venue:** European journal of psychotraumatology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 51 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background During the current COVID-19 pandemic, the people in Europe are exposed to self-isolation, quarantine, job loss, risk of contracting COVID-19, or grief of loved ones. Such a complex array of stressors may lead to symptoms of adjustment disorder or posttraumatic stress disorder. This research protocol describes a study launched by the European Society of Traumatic Stress Studies (ESTSS) to investigate the impact of the COVID-19 pandemic on symptoms of adjustment disorder across European countries. Objective The longitudinal online cohort study aims (1) to explore psychosocial reactions to the COVID-19 pandemic across ten European countries; (2) to examine the relationships between risk and resilience factors, stressors and symptoms of adjustment disorder during the pandemic; and (3) to investigate whether these relationships are moderated by coping behaviours. Method In ten countries (Austria, Croatia, Georgia, Germany, Italy, Lithuania, Netherlands, Poland, Portugal, and Sweden), between 1,000 and 2,000 participants will be recruited, depending on the size of the country. Participants will be assessed at two timepoints with a six-month interval. Following a conceptual framework based on the WHO's social framework of health, an assessment of risk and resilience factors, COVID-19 related stressors and pandemic-specific coping behaviours will be measured to estimate their contribution to symptoms of adjustment disorder. The Adjustment Disorder New Module 8 (ADNM-8) will be used to assess symptoms of adjustment disorder. As a secondary measure, symptoms of posttraumatic stress disorder will be measure using the Primary Care PTSD Screen for DSM-5 (PC-PTSD-5). Data analysis The relative contribution of risk factors, resilience factors, and stressors on symptoms of adjustment disorder or symptoms of posttraumatic stress disorder will be estimated using multilevel analysis. To determine the moderating effects of different types of coping behaviours on these relationships, a multilevel mediation analysis will be carried out.
```

### Paper 34/44 — `P-DC72952845`
- **paper_id:** `P-DC72952845`
- **Title:** Reduced orexin levels in the cerebrospinal fluid of suicidal patients with major depressive disorder
- **Authors:** Brundin L, Björkqvist M, Petersén A, Träskman-Bendz L (2007) · **Venue:** European neuropsychopharmacology : the journal of the European College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (major depressive disorder) with secondary mention)
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 173 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Orexins are neuropeptides selectively expressed in a small number of neurons in the lateral-posterior hypothalamus. We measured orexin-A in the cerebrospinal fluid (CSF) of 66 patients with major depressive disorder (MDD), dysthymia and adjustment disorder after a suicide attempt. Blood samples confirmed that the patients were free from antidepressive and neuroleptic medication at the time of the lumbar punctures. CSF levels of orexin-A were significantly lower in patients with MDD than in patients with adjustment disorder and dysthymia. Orexin correlated significantly with CSF levels of somatostatin, delta sleep inducing peptide-like immunoreactivity (DSIP-LI) and corticotrophin releasing factor (CRF), but not with leptin or vasopressin. Plasma levels of thyroid-stimulating hormone (TSH) were not reduced in MDD patients, and did not correlate with CSF-orexin. Our results suggest that suicidal patients with MDD have distinct neurobiological features, involving compromised levels of hypothalamic peptides regulating the state of arousal.
```

### Paper 35/44 — `P-39F277658B`
- **paper_id:** `P-39F277658B`
- **Title:** Adjustment and coronavirus: How to prepare for COVID-19 pandemic-related adjustment disorder worldwide?
- **Authors:** Kazlauskas E, Quero S (2020) · **Venue:** Psychological trauma : theory, research, practice and policy
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
As the 2019 novel coronavirus (COVID-19) is spreading worldwide in 2020, there is a growing concern about the impact of the pandemic on mental health. Multiple stressors associated with the pandemic, such as health-related stressors, job loss, and work-related stressors, could increase the prevalence of adjustment disorders worldwide. The present article acknowledges adjustment disorder as a highly relevant mental health outcome of the pandemic that should be addressed by mental health professionals. (PsycInfo Database Record (c) 2020 APA, all rights reserved).
```

### Paper 36/44 — `P-7E327201C3`
- **paper_id:** `P-7E327201C3`
- **Title:** Adjustment disorder: A diagnosis whose time has come
- **Authors:** Bachem R, Casey P (2018) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 92 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Adjustment disorder is among the most frequently diagnosed mental disorders in clinical practice although it has received little academic attention and been the subject of substantial criticism over the past decades. While those suffering with adjustment disorders are often treated by mental health professionals, research interest in the origin of the disorder or the effectiveness of psychotherapeutic and medical interventions has only recently begun to emerge. This article summarizes the empirical literature published on adjustment disorder and points out current diagnostic developments in DSM-5 and ICD-11. Methods Literature for this review was identified through established online search tools, including publications in English, German, and Spanish. Results This paper reviews literature on the evolution of adjustment disorder, and highlights the current state of research with regard to genesis and treatment. Importantly, for the first time ICD-11 intends to define adjustment disorder by explicit symptom groups, unlike DSM-5. Limitations Publications without an English abstract were not included. Conclusions Key directions for future research include investigating the concordance of the ICD-11 and DSM-5 concepts and the effect that the diverging conceptualizations may have. Risk and protective factors specific to AD should be identified and the biological underpinnings of the disorder should be explored. Finally, given the high prevalence of AD in certain clinical settings effective disorder-specific interventions should be developed and evaluated.
```

### Paper 37/44 — `P-3D887D50A5`
- **paper_id:** `P-3D887D50A5`
- **Title:** Examining early structural and functional brain alterations in postpartum depression through multimodal neuroimaging
- **Authors:** Schnakenberg P, Hahn L, Stickel S, Stickeler E et al. (2021) · **Venue:** Scientific reports
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (postpartum depression) with secondary mention)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Postpartum depression (PPD) affects approximately 1 in 10 women after childbirth. A thorough understanding of a preexisting vulnerability to PPD will likely aid the early detection and treatment of PPD. Using a within-sample association, the study examined whether the brain's structural and functional alterations predict the onset of depression. 157 euthymic postpartum women were subjected to a multimodal MRI scan within the first 6 days of childbirth and were followed up for 12 weeks. Based on a clinical interview 12 weeks postpartum, participants were classified as mentally healthy or having either PPD or adjustment disorder (AD). Voxel-based morphometry and resting-state functional connectivity comparisons were performed between the three groups. 13.4% of women in our study developed PPD (n = 21) and 12.1% (n = 19) adjustment disorder (AD). The risk factors for PPD were a psychiatric history and the experience and severity of baby blues and the history of premenstrual syndrome. Despite the different risk profiles, no differences between the PPD, AD and control group were apparent based on structural and functional neuroimaging data immediately after childbirth. At 12 weeks postpartum, a significant association was observed between Integrated Local Correlation (LCor) and the Edinburgh Postnatal Depression Score (EPDS). Our findings do not support the notion that the brain's structural and resting-state functional alterations, if present, can be used as an early biomarker of PPD or AD. However, effects may become apparent if continuous measures of symptom severity are chosen.
```

### Paper 38/44 — `P-CA39C87CD6`
- **paper_id:** `P-CA39C87CD6`
- **Title:** Adjustment Disorder: epidemiology, diagnosis and treatment
- **Authors:** Carta MG, Balestrieri M, Murru A, Hardoy MC (2009) · **Venue:** Clinical practice and epidemiology in mental health : CP & EMH
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `epidemiological_cohort` | **Citations:** 95 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Adjustment Disorder is a condition strongly tied to acute and chronic stress. Despite clinical suggestion of a large prevalence in the general population and the high frequency of its diagnosis in the clinical settings, there has been relatively little research reported and, consequently, very few hints about its treatments. Methods the authors gathered old and current information on the epidemiology, clinical features, comorbidity, treatment and outcome of adjustment disorder by a systematic review of essays published on PUBMED. Results After a first glance at its historical definition and its definition in the DSM and ICD systems, the problem of distinguishing AD from other mood and anxiety disorders, the difficulty in the definition of stress and the implied concept of 'vulnerability' are considered. Comorbidity of AD with other conditions, and outcome of AD are then analyzed. This review also highlights recent data about trends in the use of antidepressant drugs, evidence on their efficacy and the use of psychotherapies. Conclusion AD is a very common diagnosis in clinical practice, but we still lack data about its rightful clinical entity. This may be caused by a difficulty in facing, with a purely descriptive methods, a "pathogenic label", based on a stressful event, for which a subjective impact has to be considered. We lack efficacy surveys concerning treatment. The use of psychotropic drugs such as antidepressants, in AD with anxious or depressed mood is not properly supported and should be avoided, while the usefulness of psychotherapies is more solidly supported by clinical evidence. To better determine the correct course of therapy, randomized-controlled trials, even for the combined use of drugs and psychotherapies, are needed vitally, especially for the resistant forms of AD.
```

### Paper 39/44 — `P-BC3A83FB33`
- **paper_id:** `P-BC3A83FB33`
- **Title:** Interventions to facilitate return to work in adults with adjustment disorders
- **Authors:** Arends I, Bruinvels DJ, Rebergen DS, Nieuwenhuijsen K et al. (2012) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 105 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Adjustment disorders are a frequent cause of sick leave and various interventions have been developed to expedite the return to work (RTW) of individuals on sick leave due to adjustment disorders. Objectives To assess the effects of interventions facilitating RTW for workers with acute or chronic adjustment disorders. Search methods We searched the Cochrane Depression, Anxiety and Neurosis Review Group's Specialised Register (CCDANCTR) to October 2011; the Cochrane Central Register of Controlled Trials (CENTRAL) to Issue 4, 2011; MEDLINE, EMBASE, PsycINFO and ISI Web of Science, all years to February 2011; the WHO trials portal (ICTRP) and ClinicalTrials.gov in March 2011. We also screened reference lists of included studies and relevant reviews. Selection criteria We selected randomised controlled trials (RCTs) evaluating the effectiveness of interventions to facilitate RTW of workers with adjustment disorders compared to no or other treatment. Eligible interventions were pharmacological interventions, psychological interventions (such as cognitive behavioural therapy (CBT) and problem solving therapy), relaxation techniques, exercise programmes, employee assistance programmes or combinations of these interventions. The primary outcomes were time to partial and time to full RTW, and secondary outcomes were severity of symptoms of adjustment disorder, work functioning, generic functional status (i.e. the overall functional capabilities of an individual, such as physical functioning, social function, general mental health) and quality of life. Data collection and analysis Two authors independently selected studies, assessed risk of bias and extracted data. We pooled studies that we deemed sufficiently clinically homogeneous in different comparison groups, and assessed the overall quality of the evidence using the GRADE approach. Main results We included nine studies reporting on 10 psychological interventions and one combined intervention. The studies included 1546 participants. No RCTs were found of pharmacological interventions, exercise programmes or employee assistance programmes. We assessed seven studies as having low risk of bias and the studies that were pooled together were comparable. For those who received no treatment, compared with CBT, the assumed time to partial and full RTW was 88 and 252 days respectively. Based on two studies with a total of 159 participants, moderate-quality evidence showed that CBT had similar results for time (measured in days) until partial RTW compared to no treatment at one-year follow-up (mean difference (MD) -8.78, 95% confidence interval (CI) -23.26 to 5.71). We found low-quality evidence of similar results for CBT and no treatment on the reduction of days until full RTW at one-year follow-up (MD -35.73, 95% CI -113.15 to 41.69) (one study with 105 participants included in the analysis). Based on moderate-quality evidence, problem solving therapy (PST) significantly reduced time until partial RTW at one-year follow-up compared to non-guideline based care (MD -17.00, 95% CI -26.48 to -7.52) (one study with 192 participants clustered among 33 treatment providers included in the analysis), but we found moderate-quality evidence of no significant effect on reducing days until full RTW at one-year follow-up (MD -17.73, 95% CI -37.35 to 1.90) (two studies with 342 participants included in the analysis). Authors' conclusions We found moderate-quality evidence that CBT did not significantly reduce time until partial RTW and low-quality evidence that it did not significantly reduce time to full RTW compared with no treatment. Moderate-quality evidence showed that PST significantly enhanced partial RTW at one-year follow-up compared to non-guideline based care but did not significantly enhance time to full RTW at one-year follow-up. An important limitation was the small number of studies included in the meta-analyses and the small number of participants, which lowered the power of the analyses.
```

### Paper 40/44 — `P-27A6EF7F54`
- **paper_id:** `P-27A6EF7F54`
- **Title:** Measuring ICD-11 adjustment disorder: the development and initial validation of the International Adjustment Disorder Questionnaire
- **Authors:** Shevlin M, Hyland P, Ben-Ezra M, Karatzias T et al. (2020) · **Venue:** Acta psychiatrica Scandinavica
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 56 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Adjustment disorder (AjD) is one of the most frequently used diagnoses in psychiatry but a diagnostic definition for AjD was only introduced in release of the ICD-11. This study sought to develop and validate a new measure operationalizing the ICD-11's narrative description of AjD, and to determine the current rate of people meeting the symptoms indicative of AjD in the general population of the Republic of Ireland. Methods The International Adjustment Disorder Questionnaire (IADQ) was constructed to measure the core diagnostic criteria of ICD-11 AjD: stressor exposure, preoccupations with, and failure to adapt to, the stressor, timing of symptom onset, and functional impairment. A nationally representative sample (N = 1,020) of adults from Ireland completed the IADQ. Results Confirmatory factor analysis supported construct validity and the reliability estimates were excellent. The IADQ correlated strongly with depression, anxiety, and posttraumatic stress. The criteria were met by 7.0% of the sample, adjusted for other exclusionary disorders. Discussion The IADQ is a measure based on the ICD-11's description and produces reliable scores, however it should not be used for clinical assessment until validated with clinical interviews.
```

### Paper 41/44 — `P-F02857D25E`
- **paper_id:** `P-F02857D25E`
- **Title:** Risk factors of ICD-11 adjustment disorder in the Lithuanian general population exposed to life stressors
- **Authors:** Zelviene P, Kazlauskas E, Maercker A (2020) · **Venue:** European journal of psychotraumatology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background : A new definition of adjustment disorder symptoms has been included in the 11th edition of the International Classification of Diseases (ICD-11). However, little is known about risk factors of ICD-11 adjustment disorder. Objective : The study aimed to analyse risk factors of adjustment disorder in a sample of the Lithuanian general population exposed to life-stressors. Method : In total, the study included 649 adult participants from the general population with various recent significant life-stressor experiences. ICD-11 adjustment disorder symptoms were measured using the Adjustment Disorder New Module-8 (ADNM-8) scale. Results : The prevalence of the ICD-11 adjustment disorder diagnosis in the sample was 16.5%. Job-related stressors and health-related stressors were significantly associated with adjustment disorder. Other risk factors for adjustment disorder in this study were female gender, greater age, and university education. Conclusions : We conclude that stressor type and demographic characteristics are associated with the risk of developing an adjustment disorder.
```

### Paper 42/44 — `P-8CA8021477`
- **paper_id:** `P-8CA8021477`
- **Title:** Investigating the relationship between COVID-19-related and distress and ICD-11 adjustment disorder: two cross-sectional studies
- **Authors:** Ben-Ezra M, Hou WK, Goodwin R (2021) · **Venue:** BJPsych open
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Adjustment Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background To assess the prevalence of elevated risk of serious mental illness and probable ICD-11 adjustment disorder in the UK population at two time points during COVID-19, and their association with COVID-19-related stressful events. Aims To check the dose-response model for stress between the number of COVID-19-related stressful events and mental health indices. Method We conducted two cross-sectional studies, using internet survey samples across the UK ( N = 1293 for study 1; N = 1073 for study 2). Samples used internet panel surveys during March-April 2020 and 3 months later (June 2020), and used random stratified samples. Studies assessed prevalence of serious risk of mental illness and probable ICD-11 adjustment disorder. Results Elevated risk of serious mental illness was found among those with COVID-19-related social life or occupationally stressful events (study 1). Elevated risk of serious mental illness and probable ICD-11 adjustment disorder was evident among those reporting COVID-19-related stressful events (personal health problems and caregiving; study 2). Cumulative COVID-19-related stressful events were associated with elevated risk of serious mental illness in study 1 (odds ratio 1.65; 95% CI 1.03-2.64; P = 0.037), and with both elevated risk of serious mental illness (odds ratio 2.19; 95% CI 1.15-4.15; P = 0.017) and probable ICD-11 adjustment disorder (odds ratio 2.45; 95% CI 1.27-4.72; P = 0.007) in study 2. Conclusions Psychiatrists should be aware that COVID-19-related stressful events can lead to serious psychological problems. Mental health professionals need to pay particular attention to patients who report cumulative COVID-19-related stressful events, and consider them for mental health assessment and treatment.
```

### Paper 43/44 — `P-4254253AD2`
- **paper_id:** `P-4254253AD2`
- **Title:** Indicators to distinguish symptom accentuators from symptom producers in individuals with a diagnosed adjustment disorder: A pilot study on inconsistency subtypes using SIMS and MMPI-2-RF
- **Authors:** Mazza C, Orrù G, Burla F, Monaro M et al. (2019) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 11 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
In the context of legal damage evaluations, evaluees may exaggerate or simulate symptoms in an attempt to obtain greater economic compensation. To date, practitioners and researchers have focused on detecting malingering behavior as an exclusively unitary construct. However, we argue that there are two types of inconsistent behavior that speak to possible malingering—accentuating (i.e., exaggerating symptoms that are actually experienced) and simulating (i.e., fabricating symptoms entirely)—each with its own unique attributes; thus, it is necessary to distinguish between them. The aim of the present study was to identify objective indicators to differentiate symptom accentuators from symptom producers and consistent participants. We analyzed the Structured Inventory of Malingered Symptomatology scales and the Minnesota Multiphasic Personality Inventory-2 Restructured Form validity scales of 132 individuals with a diagnosed adjustment disorder with mixed anxiety and depressed mood who had undergone assessment for psychiatric/psychological damage. The results indicated that the SIMS Total Score, Neurologic Impairment and Low Intelligence scales and the MMPI-2-RF Infrequent Responses (F-r) and Response Bias (RBS) scales successfully discriminated among symptom accentuators, symptom producers, and consistent participants. Machine learning analysis was used to identify the most efficient parameter for classifying these three groups, recognizing the SIMS Total Score as the best indicator.

INTRODUCTION:
Psychic damage (or psychological/ psychiatric damage) can be defined as an alteration of psychic integrity (i.e., a qualitative and quantitative change in psychic elements, including primary mental abilities, affectivity, defense mechanisms, and mood) [1]. Although it is considered biological damage, it is not limited to medically assessable pathology; rather, it involves both objective and subjective elements, linked to an individual’s unique personal history [2]. In the context of legal damage evaluations, individuals obtain economic compensation based on an estimation of damage: the higher the estimate, the higher the indemnity received. A psychopathological condition that is often presented in this context is adjustment disorder. The 5th edition of the Diagnostic and Statistical Manual of Mental Disorders (DSM-5) lists the following diagnostic criteria for this disorder: presentation of emotional or behavioral symptoms within 3 months of a specific stressor; experience of more stress than would normally be expected in response to the stressful life event, and/or stress that causes significant problems in one’s relationships, either at work or at school; and symptoms that are not the result of another mental health disorder or associated with healthy grieving [3]. In the medico-legal context, disorders associated with depression and anxiety, such as chronic adjustment disorder with mixed anxiety and depressed mood, are the most frequently simulated [4], at a rate of over 50% [5].Forensic practitioners are trained to evaluate whether participants might simulate or accentuate distress or a psychic disorder in order to unjustly obtain greater compensation [6]. The DSM-5 defines such behavior as malingering and describes it as the “intentional production of false or grossly exaggerated physical or psychological symptoms, motivated by external incentives” (p. 726) [3]. Overall, malingering is a serious social problem that increases costs for society [7,8]. The precise incidence of the phenomenon is largely unknown; Young [9,10] pointed out that many studies relied on overinclusive criteria leading to an increase in prevalence, but in forensic and disability samples its prevalence has been reported to be between 15±15%.Lipman [11] indicated four types of malingering: invention, or completely fabricating symptoms; perseveration, or fraudulently presenting formerly present symptoms that have since ceased; exaggeration, or making existing symptoms appear worse than they really are; and transference or attributing genuine symptoms to an unrelated cause or accident. Similarly, Resnick [12] described three potential subtypes of
```

### Paper 44/44 — `P-31C080E74E`
- **paper_id:** `P-31C080E74E`
- **Title:** Risk and protective factors, stressors, and symptoms of adjustment disorder during the COVID-19 pandemic - First results of the ESTSS COVID-19 pan-European ADJUST study
- **Authors:** Lotzin A, Krause L, Acquarini E, Ajdukovic D et al. (2021) · **Venue:** European journal of psychotraumatology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Adjustment Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The COVID-19 pandemic exposes individuals to multiple stressors, such as quarantine, physical distancing, job loss, risk of infection, and loss of loved ones. Such a complex array of stressors potentially lead to symptoms of adjustment disorder. Objective This cross-sectional exploratory study examined relationships between risk and protective factors, stressors, and symptoms of adjustment disorder during the first year of the COVID-19 pandemic. Methods Data from the first wave of the European Society of Traumatic Stress Studies (ESTSS) longitudinal ADJUST Study were used. N = 15,563 participants aged 18 years and above were recruited in eleven countries (Austria, Croatia, Georgia, Germany, Greece, Italy, Lithuania, the Netherlands, Poland, Portugal, and Sweden) from June to November 2020. Associations between risk and protective factors (e.g. gender, diagnosis of a mental health disorder), stressors (e.g. fear of infection, restricted face-to-face contact), and symptoms of adjustment disorder (ADNM-8) were examined using multivariate linear regression. Results The prevalence of self-reported probable adjustment disorder was 18.2%. Risk factors associated with higher levels of symptoms of adjustment disorder were female gender, older age, being at risk for severe COVID-19 illness, poorer general health status, current or previous trauma exposure, a current or previous mental health disorder, and longer exposure to COVID-19 news. Protective factors related to lower levels of symptoms of adjustment disorder were higher income, being retired, and having more face-to-face contact with loved ones or friends. Pandemic-related stressors associated with higher levels of symptoms of adjustment disorder included fear of infection, governmental crisis management, restricted social contact, work-related problems, restricted activity, and difficult housing conditions. Conclusions We identified stressors, risk, and protective factors that may help identify individuals at higher risk for adjustment disorder.
```
