# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`schizotypal_personality_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/schizotypal_personality_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 7 scouted landmarks) across 13 disciplines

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

# TARGET DIAGNOSIS: Schizotypal Personality Disorder (`schizotypal_personality_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `personality` | **Prevalence:** ~1.0–1.8% community
- **DSM-5-TR:** F21 | **ICD-11:** 6A22 | **HiTOP:** Thought Disorder / Detachment
- **Summary:** Eccentric cognition, perceptual distortions, and interpersonal discomfort; classified under psychotic spectrum in ICD-11 and dual-listed in DSM-5-TR.
- **Total Corpus Surveyed:** 293 works | **Core Packet:** 44 works across 13 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 4, core_primary: 39
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Bioethics & Mental Health Law: 1, Clinical Psychology: 4, Cognitive Psychology & Science: 2, Developmental Psychology: 3, Epidemiology: 4, Genetics & Genomics: 1, History of Psychiatry: 1, Neuroscience: 4, Phenomenology: 3, Philosophy of Psychiatry: 3, Psychiatry & Clinical Medicine: 11, Psychopharmacology: 6

Write ONLY the valid JSON array to: `outputs/schizotypal_personality_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-8F36D7462B`
- **paper_id:** `P-8F36D7462B`
- **Title:** Schizotypal Disorder: Phenomenological Perspectives on Diagnosis, Psychopathology, and Psychotherapy
- **Authors:** Borut Škodlar, Mads Gram Henriksen (2023) · **Venue:** Springer eBooks
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Addresses diagnosis, psychopathology and psychotherapy of schizotypal disorder from a phenomenological perspective. Verified at citation level only; no abstract was available, so its arguments are not reported here.
```

### Paper 2/44 — `P-C7056B8C4E`
- **paper_id:** `P-C7056B8C4E`
- **Title:** Antipsychotic treatment of schizotypy and schizotypal personality disorder: a systematic review
- **Authors:** Klaus D. Jakobsen, Eva Skyum, Nasseh Hashemi, Ole Schjerning et al. (2017) · **Venue:** Journal of Psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 22 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Found 16 studies from 1972 to 2012, of which only four were randomised, double-blind, placebo-controlled trials in well-defined diagnoses. Only amisulpride, risperidone and thiothixene had been studied at the highest evidence level used.
```

### Paper 3/44 — `P-371CE5795F`
- **paper_id:** `P-371CE5795F`
- **Title:** Treatment of schizotypal disorder: A systematic review and GRADE evaluation of the certainty of evidence
- **Authors:** Gundersen, Kristina Ballestad, Arnfred, Benjamin, Albert, Nikolai, Rasmussen, Andreas Rosén et al. (2026) · **Venue:** Schizophrenia Research
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Twenty-one studies suggested possible benefits of some antipsychotics, cognitive gains with dopamine agonists and alpha-2A agonists, and symptom reductions with some psychotherapies. Overall certainty of evidence was very low to low.
```

### Paper 4/44 — `P-C1AEBC4E83`
- **paper_id:** `P-C1AEBC4E83`
- **Title:** Comparisons of schizotypal traits across 12 countries: Results from the International Consortium for Schizotypy Research
- **Authors:** Eduardo Fonseca‐Pedrero, Raymond C. K. Chan, Martin Debbané, David Colin Cicero et al. (2018) · **Venue:** Schizophrenia Research
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 57 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Among 27,001 participants, questionnaire scores differed by country, with the highest totals in Tunisia and the UK and the lowest in Italy. Country explained more variance than sex or age, though differences may reflect measurement. The author list given here is partial.
```

### Paper 5/44 — `P-BD9C598F3E`
- **paper_id:** `P-BD9C598F3E`
- **Title:** Heritability and longitudinal stability of schizotypal traits during adolescence
- **Authors:** Ericson, Marissa, Tuvblad, Catherine, Raine, Adrian, Young-Wolff, Kelly et al. (2011) · **Venue:** Behavior Genetics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Three trait factors were each heritable (about 42-53% at ages 11-13 and 38-57% at ages 14-16). A latent schizotypy factor correlated 0.58 over time, with about 81% of the stability attributed to genetic influences.
```

### Paper 6/44 — `P-E0F561A7BF`
- **paper_id:** `P-E0F561A7BF`
- **Title:** General Approach to Forensic Evaluation of Different Forms of Schizotypal Disorders
- **Authors:** E.V. Klembovskaya (2010) · **Venue:** European Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviewed 82 offenders diagnosed with forms of schizotypal disorder. Those with schizotypal personality disorder were mostly judged responsible, while milder schizophrenia forms more often led to diminished or absent responsibility. This is a conference abstract, not a full paper.
```

### Paper 7/44 — `P-405066B71F`
- **paper_id:** `P-405066B71F`
- **Title:** Schizotypal Personality: Neurodevelopmental and Psychosocial Trajectories
- **Authors:** Raine, Adrian (2006) · **Venue:** Annual Review of Clinical Psychology
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that genetic and early environmental influences act together on brain development to produce cognitive-perceptual, interpersonal and disorganized features. Proposes two subtypes, neurodevelopmental schizotypy and pseudoschizotypy. Only the abstract was seen.
```

### Paper 8/44 — `P-8EC83C1534`
- **paper_id:** `P-8EC83C1534`
- **Title:** Schizotypal personality disorder in the alternative model for personality disorders
- **Authors:** Kwapil TR, Barrantes-Vidal N (2022) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Schizotypal personality disorder (SPD) first appeared in the American Psychiatric Association diagnostic nosology in 1980, although its roots stretch back more than 100 years under labels such as borderline, ambulatory, and latent schizophrenia. SPD is unique in that it is conceptualized both as stable personality pathology and also as a milder manifestation of schizophrenia-spectrum psychopathology. The categorical operationalization of SPD has remained largely unchanged for the last 40 years, with emphasis on interpersonal deficits, cognitive and perceptual distortions, and odd and eccentric behaviors. The alternative model for personality disorders (AMPD) retained many of the aspects of SPD while offering a hybrid model that includes both disturbances in personality functioning and specific pathological personality traits. The present review examined the empirical literature on the success of the AMPD model in capturing SPD. Although research specifically examining AMPD SPD is limited, there is converging evidence that the six trait facets proposed for the AMPD SPD provide good coverage of SPD and correspond closely to criterion counts from the categorical SPD diagnosis. Furthermore, most studies find that the inclusion of additional facets not proposed for SPD do not account for appreciable variance. However, SPD offers a rather heterogeneous construct, and future studies should consider whether specifying positive, negative, and disorganized traits within the disorder might improve the clarity of the diagnosis. (PsycInfo Database Record (c) 2022 APA, all rights reserved).
```

### Paper 9/44 — `P-6A50B8D627`
- **paper_id:** `P-6A50B8D627`
- **Title:** Transition rates from schizotypal disorder to psychotic disorder for first-contact patients included in the OPUS trial. A randomized clinical trial of integrated treatment and standard treatment
- **Authors:** Nordentoft M, Thorup A, Petersen L, Ohlenschlaeger J et al. (2006) · **Venue:** Schizophrenia research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `rct` | **Citations:** 109 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Only a few randomized clinical trials have tested the effect on transition rates of intervention programs for patients with sub-threshold psychosis-like symptoms. Aim To examine whether integrated treatment reduced transition to psychosis for first-contact patients diagnosed with schizotypal disorder. Methods Seventy-nine patients were randomized to integrated treatment or standard treatment. Survival analysis with multivariate Cox-regression was used to identify factors determinant for transition to psychotic disorder. Results In the multivariate model, male gender increased risk for transition to psychotic disorder (relative risk=4.47, (confidence interval 1.30-15.33)), while integrated treatment reduced the risk (relative risk=0.36 (confidence interval 0.16-0.85)). At two-year follow-up, the proportion diagnosed with a psychotic disorder was 25.0% for patients randomized to integrated treatment compared to 48.3% for patients randomized to standard treatment. Conclusion Integrated treatment postponed or inhibited onset of psychosis in significantly more cases than standard treatment.
```

### Paper 10/44 — `P-0DA27BEAF1`
- **paper_id:** `P-0DA27BEAF1`
- **Title:** The SPQ: a scale for the assessment of schizotypal personality based on DSM-III-R criteria
- **Authors:** Raine A (1991) · **Venue:** Schizophrenia bulletin
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 1412 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Existing self-report measures of schizotypal personality assess only one to three of the nine traits of schizotypal personality disorder. This study describes the development of the Schizotypal Personality Questionnaire (SPQ), a self-report scale modeled on DSM-III-R criteria for schizotypal personality disorder and containing subscales for all nine schizotypal traits. Two samples of normal subjects (n = 302 and n = 195) were used to test replicability of findings. The SPQ was found to have high sampling validity, high internal reliability (0.91), test-retest reliability (0.82), convergent validity (0.59 to 0.81), discriminant validity, and criterion validity (0.63, 0.68), findings which were replicated across samples. Fifty-five percent of subjects scoring in the top 10 percent of SPQ scores had a clinical diagnosis of schizotypal personality disorder. Thus, the SPQ may be useful in screening for schizotypal personality disorder in the general population and also in researching the correlates of individual schizotypal traits.
```

### Paper 11/44 — `P-BB86535A96`
- **paper_id:** `P-BB86535A96`
- **Title:** The Self in the Spectrum: A Meta-analysis of the Evidence Linking Basic Self-Disorders and Schizophrenia
- **Authors:** Raballo A, Poletti M, Preti A, Parnas J (2021) · **Venue:** Schizophrenia bulletin
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (schizophrenia) with secondary mention)
- **Discipline Hint:** `phenomenology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 93 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Disturbed self-experience has been reported as a characteristic feature of schizophrenia since the first formulation of its diagnostic concept; however, only in the last 2 decades an explicit notion of basic Self-disturbance, or Self-Disorders (SD), has emerged as target for a systematic research program. We conducted systematic searches in bibliographical databases to identify cross-sectional studies that explored SD across different diagnostic groups and explored diagnostic ascription within or outside schizophrenia spectrum disorders (SSD) as main outcome. Data were pooled using fixed- and random-effects meta-analysis models. Heterogeneity was assessed using stratified meta-analyses and meta-regression. Of 218 identified studies, 32 were included in the systematic review and 27 in the meta-analysis. Patients diagnosed with SSD scored higher on measures of SD than healthy controls (HC) (Hedges' g = 1.8; 95% CI = 1.5 to 2.0), individuals diagnosed with other mental illness (OMI) (1.9; 1.6 to 2.2), bipolar or affective disorders (1.8; 1.4 to 2.2), and clinical high risk for psychosis (CHR) (1.6; 0.9 to 2.4). Patients with schizotypy or schizotypal personality disorder scored higher on measures of SD than OMI (1.5; 1.3 to 1.8) and HC (1.4; 1.1 to 1.7). Patients with first-episode psychosis scored higher on measures of SD than HC (2.5; 2.1 to 2.9) and OMI (1.6; 1.2 to 2.1). Subjects at CHR scored higher on measures of SD than HC (2.0; 1.7 to 2.2) and OMI (19; 1.6 to 2.2). Overall, heterogeneity ranged from negligible to high, especially in comparisons of the target group with OMI, probably as a reflection of the immanent diagnostic heterogeneity of this group. The findings suggest that SD selectively aggregate within schizophrenia spectrum disorders as compared to other mental disorders and that they could be a central phenotypic marker of vulnerability to schizophrenia across the different shades of severity of its spectrum of disorders.
```

### Paper 12/44 — `P-184A88E71D`
- **paper_id:** `P-184A88E71D`
- **Title:** The MATRICS consensus cognitive battery for the assessment of cognitive impairment in schizotypal personality disorder
- **Authors:** Challman KN, Rosell DR, Barch D, Koenigsberg HW et al. (2024) · **Venue:** Schizophrenia research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cognitive deficits are a core impairment across the range of schizophrenia (SZ) spectrum disorders, including schizotypal personality disorder (SPD). The MATRICS Consensus Cognitive Battery (MCCB) was developed to be a robust, specific, and valid cognitive assessment battery to assess cognition in clinical trials for treating cognitive impairments in SZ. Despite the similarity of cognitive impairments shown in SPD and SZ and the clear relevance of uniform assessment across a diagnostic spectrum, the MCCB has yet to be validated in SPD. As such, this is the first study to evaluate the sensitivity of the MCCB for the assessment of cognitive function in individuals with SPD. Participants were 30 individuals with SPD and 54 healthy controls (HC) assessed with the MCCB and supplemental neurocognitive assessments (Trails B, DOT test, Paced Auditory Serial Addition Test (PASAT), AX Continuous Performance Task (AX-CPT), and N-back). Individuals with SPD performed worse than HC participants on all MCCB subtests, as well as on converging supplemental tasks including Trails B, DOT test, PASAT, AX-CPT, and N-back. These results indicate that the MCCB was sensitive to cognitive impairment in SPD compared to controls. SPD participants demonstrate impairments similar to data of SZ participants within the literature, although to a slightly lesser degree of severity. Taken together, these results highlight the generalizability of using the MCCB across SZ spectrum diagnostic groups to assess cognition. Such findings allow for further comparison across disorders, greater understanding of the cognitive characteristics in the spectrum, and use of uniform assessment within cognitive intervention research.
```

### Paper 13/44 — `P-F86A73D5DE`
- **paper_id:** `P-F86A73D5DE`
- **Title:** Cognitive Processes and Resting-State Functional Neuroimaging Findings in High Schizotypal Individuals and Schizotypal Personality Disorder Patients: A Systematic Review
- **Authors:** Zouraraki C, Karamaouna P, Giakoumaki SG (2023) · **Venue:** Brain sciences
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Ample research findings indicate that there is altered brain functioning in the schizophrenia spectrum. Nevertheless, functional neuroimaging findings remain ambiguous for healthy individuals expressing high schizotypal traits and patients with schizotypal personality disorder (SPD). The purpose of this systematic review was to identify patterns of task-related and resting-state neural abnormalities across these conditions. MEDLINE-PubMed and PsycINFO were systematically searched and forty-eight studies were selected. Forty studies assessed healthy individuals with high schizotypal traits and eight studies examined SPD patients with functional neuroimaging techniques (fNIRS; fMRI; Resting-state fMRI). Functional alterations in striatal, frontal and temporal regions were found in healthy individuals with high schizotypal traits. Schizotypal personality disorder was associated with default mode network abnormalities but further research is required in order to better conceive its neural correlates. There was also evidence for functional compensatory mechanisms associated with both conditions. To conclude, the findings suggest that brain dysfunctions are evident in individuals who lie along the subclinical part of the spectrum, further supporting the continuum model for schizophrenia susceptibility. Additional research is required in order to delineate the counterbalancing processes implicated in the schizophrenia spectrum, as this approach will provide promising insights for both conversion and protection from conversion into schizophrenia.
```

### Paper 14/44 — `P-0A0E62DFB2`
- **paper_id:** `P-0A0E62DFB2`
- **Title:** Diagnostic approaches to schizotypal personality disorder: a historical perspective
- **Authors:** Kendler KS (1985) · **Venue:** Schizophrenia bulletin
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 105 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The goal of this article is to provide a historical perspective on the DSM-III concept of schizotypal personality disorder. It is argued that two major traditions have influenced our conceptualization of this diagnostic entity. The first or familial approach emphasizes the characteristic traits found in the deviant but nonpsychotic relatives of schizophrenics. The second or clinical approach focuses on patients who appear to demonstrate the fundamental symptoms of schizophrenia without psychotic symptoms or severe personality deterioration. A review of these two traditions concludes that while similar in some regards, they also differ in important ways in their views on the characteristics of the true "schizotype." The impact of these two traditions is then traced through the Danish Adoption Studies of Kety et al. to the development of the DSM-III criteria for schizotypal personality by Spitzer, Endicott, and Gibbon. Finally, the article reviews recent studies on the validity of specific criteria for schizotypal personality disorder (SPD) and reassesses the conceptual issue about the nature of the relationship of SPD to schizophrenia on the one hand and to other personality disorders on the other.
```

### Paper 15/44 — `P-1EF5E326A4`
- **paper_id:** `P-1EF5E326A4`
- **Title:** [Assessment of the initial period of schizotypal disorder in childhood]
- **Authors:** Goryunov AV, Kaleda VG (2022) · **Venue:** Zhurnal nevrologii i psikhiatrii imeni S.S. Korsakova
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To identify developmental features, the presence of hereditary burden, social adaptation, the structure of early psychopathological disorders in pediatric patients with schizotypal disorder (STD) and their relationship with the age of manifestation and the clinical structure of the disease. Material and methods The study included 150 patients aged 7 to 16 years with a diagnosis of SD, of which 48 were female and 102 were male. Based on the age of onset of the first stable psychopathological disorders, at the stage preceding the diagnosis of SD, 5 groups of patients were identified: up to 3 years ( n =38), from 4 to 6 years ( n =36), from 7 to 10 years ( n =15), 11-13 ( n =41), 14-16 years old ( n =20). The study used clinical-psychopathological, clinical-catamnestic, with a retrospective analysis, neurological, pathopsychological, psychometric and statistical research methods. Results A high frequency of deviations from normative parameters in early psychomotor development was found in 99 (65%) patients with STD. Mental retardation was observed in 23 (15%) patients, dissociation in mental development was detected in a significant number of patients - 62 (41%). At the same time, the most significantly more frequent and pronounced were violations in the two youngest groups with the onset of psychopathological disorders up to 6 years. In these groups, there was also more often a deficit in three areas at once - emotional, motivational and volitional (38%) compared with the 4 th group (13%). In groups 1 and 2, a deficit in intellectual development was also characteristic, which was reflected in academic indicators. High performance in the primary grades was observed in 16% of patients in the 1 st group versus 60% in the 5 th , and poor performance was found in 37% in the 1 st group and only 5% in the 5 th . The relationship of clinical variants of STD with the selected groups was revealed. The diagnosis of schizotypal personality disorder was significantly more often (66%) diagnosed in patients from group 1 compared with groups 3 and 5. In group 2, this diagnosis was established in a third of cases. The diagnosis of the psychopathic variant of STD was predominant in patients with the onset of the disorder between 7 and 13 years of age. The neurosis-like variant had a clear tendency to become more frequent with older age, reaching statistically significant differences in group 5 compared to group 1. Conclusion The age of onset and duration of persistence of psychopathological disorders determines the level of negative changes that have formed at the stage of the disease preceding the onset of distinct clinical symptoms of STD. Age at onset determines the predominant positive disorder.
```

### Paper 16/44 — `P-7F75D35293`
- **paper_id:** `P-7F75D35293`
- **Title:** A genome-wide search for schizophrenia susceptibility genes
- **Authors:** Shaw SH, Kelly M, Smith AB, Shields G et al. (1998) · **Venue:** American journal of medical genetics
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (schizophrenia) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `psychology_therapy` | **Design Hint:** `genetics_gwas` | **Citations:** 198 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
We completed a systematic genome-wide search for evidence of loci linked to schizophrenia using a collection of 70 pedigrees containing multiple affected individuals according to three phenotype classifications: schizophrenia only (48 pedigrees; 70 sib-pairs); schizophrenia plus schizoaffective disorder (70 pedigrees; 101 sib-pairs); and a broad category consisting of schizophrenia, schizoaffective disorder, paranoid or schizotypal personality disorder, psychosis not otherwise specified (NOS), delusional disorder, and brief reactive psychosis (70 pedigrees; 111 sib-pairs). All 70 families contained at least one individual affected with chronic schizophrenia according to DSM-III-R criteria. Three hundred and thirty-eight markers spanning the genome were typed in all pedigrees for an average resolution of 10.5 cM (range, 0-31 cM) and an average heterozygosity of 74.3% per marker. The data were analyzed using multipoint nonparametric allele-sharing and traditional two-point lod score analyses using dominant and recessive, affecteds-only models. Twelve chromosomes (1, 2, 4, 5, 8, 10, 11, 12, 13, 14, 16, and 22) had at least one region with a nominal P value 2.0, allowing for heterogeneity. These regions will be saturated with additional markers and investigated in a new, larger set of families to test for replication.
```

### Paper 17/44 — `P-455A3FB846`
- **paper_id:** `P-455A3FB846`
- **Title:** Association between cannabis use, psychosis, and schizotypal personality disorder: findings from the National Epidemiologic Survey on Alcohol and Related Conditions
- **Authors:** Davis GP, Compton MT, Wang S, Levin FR et al. (2013) · **Venue:** Schizophrenia research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 65 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundStudies to date showing an association between cannabis use and schizophrenia-spectrum disorders are of relatively small sample sizes with limitations in generalizability. The present study addresses this gap by examining the relationship between cannabis use and psychotic-like symptoms in a large representative community sample.MethodData were derived from the 2004 – 2005 National Epidemiologic Survey on Alcohol and Related Conditions (NESARC, Wave 2), a large, nationally representative sample of 34 653 adults from the United States population. We evaluated the association between lifetime cannabis use, psychosis, and schizotypal personality features.ResultsThe prevalence of psychosis and schizotypal personality disorder increased significantly with greater cannabis use in a dose-dependent manner. The association between cannabis use and psychosis was 1.27 (95% CI 1.03–1.57) for lifetime cannabis use, 1.79 (95% CI 1.35–2.38) for lifetime cannabis abuse, and 3.69 (95% CI 2.49–5.47) for lifetime cannabis dependence. There was a similar dose-response relationship between the extent of cannabis use and schizotypal personality disorder (OR = 2.02 for lifetime cannabis use, 95% CI 1.69–2.42; OR = 2.83 for lifetime cannabis abuse, 95% CI 2.33–2.43; OR = 7.32 for lifetime cannabis dependence, 95% CI 5.51–9.72). Likelihood of individual schizotypal features increased significantly with increased extent of cannabis use in a dose-dependent manner.ConclusionThis is the first population-based study to examine the association between lifetime cannabis use, psychosis, and schizotypal personality traits. These results add to evidence that cannabis use may be a risk factor for psychosis liability.

1. INTRODUCTION:
Cannabis is the most widely used illicit substance in the United States (Substance Abuse and Mental Health Services Administration, 2010) and the most commonly used illicit drug among patients with schizophrenia. Accumulating evidence from longitudinal epidemiologic studies also suggests that cannabis use may increase the risk of schizophrenia (Andreasson et al., 1987; Arseneault et al., 2002; Degenhardt et al., 2001; Fergusson et al., 2003; Henquet et al., 2005; Tien and Anthony, 1990; van Os et al., 2002; Zammit et al., 2002), serving as a component cause of the disorder, meaning one of a constellation of complex factors that may hasten the development of psychotic symptoms while neither necessary nor sufficient to do so alone (Compton et al., 2009).One approach to explore the relationship between cannabis use and psychotic symptoms is to examine cannabis use as a correlate of schizotypal personality disorder (SPD), characterized by a set of dimensional traits that are thought to contribute to risk for psychosis. SPD traits have been reported to be more prevalent in relatives of patients with schizophrenia (Appels et al., 2004; Kendler et al., 1995) and may share some of the same genetic underpinnings as schizophrenia (Fanous et al., 2007). Individuals with SPD also exhibit social deficits similar to, but less prominent than, those found in schizophrenia (Dickey et al., 2005).An emerging body of research suggests an association between schizotypy and cannabis use. Several small studies of university students have found associations between cannabis use and positive schizotypal features (Bailey and Swallow, 2004; Barkus and Lewis, 2008; Dumas et al., 2002; Esterberg et al., 2009; Mass et al., 2001; Najolia et al., 2012; Nunn et al., 2001; Schiffman et al., 2005; Skosnik et al., 2001; Williams et al., 1996). One study of 40 college undergraduates found a significant positive correlation between schizotypy scores and cannabis use (Skosnik et al., 2001). Another study (Bailey and Swallow, 2004) found an association between cannabis use and the presence of positive, negative, and disorganized schizotypal traits among 60 undergraduates. However, other studies have shown that cannabis users have lower negative schizotypal traits than non-users (Nunn et al., 2001; Schiffman et al., 2005).Understanding the relationship between cannabis use and SPD is important for enhancing our understanding of cannabis use as a ri
```

### Paper 18/44 — `P-6C2590475D`
- **paper_id:** `P-6C2590475D`
- **Title:** Diagnosis and treatment of schizotypal personality disorder: evidence from a systematic review
- **Authors:** Kirchner SK, Roeh A, Nolden J, Hasan A (2018) · **Venue:** NPJ schizophrenia
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 30 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The main objective of this review was to evaluate studies on the diagnosis, treatment, and course of schizotypal personality disorder and to provide a clinical guidance on the basis of that evaluation. A systematic search in the PubMed/MEDLINE databases was conducted. Two independent reviewers extracted and assessed the quality of the data. A total of 54 studies were eligible for inclusion: 18 were on diagnostic instruments; 22, on pharmacological treatment; 3, on psychotherapy; and 13, on the longitudinal course of the disease. We identified several suitable and reliable questionnaires for screening (PDQ-4+ and SPQ) and diagnosing (SIDP, SIDP-R, and SCID-II) schizotypal personality disorder. Second-generation antipsychotics (mainly risperidone) were the most often studied drug class and were described as beneficial. Studies on the longitudinal course described a moderate remission rate and possible conversion rates to other schizophrenia spectrum disorders. Because of the heterogeneity of the studies and the small sample sizes, it is not yet possible to make evidence-based recommendations for treatment. This is a systematic evaluation of diagnostic instruments and treatment studies in schizotypal personality disorder. We conclude that there is currently only limited evidence on which to base treatment decisions in this disorder. Larger interventional trials are needed to provide the data for evidence-based recommendations.

INTRODUCTION:
Schizotypy is a heterogenous syndrome that is expressed across multiple dimensions, including cognitive-perceptual, disorganized, and interpersonal symptoms1 or according to the symptomology of schizophrenia, positive, negative, and disorganized factors.2–4 Raine1 described two types of schizotypy: (1) neurodevelopmental schizotypy with relatively stable traits and significant brain and neurocognitive impairments that predispose to schizophrenia, and (2) pseudoschizotypy, a pronounced psychosocial entity with more symptom fluctuation that is unrelated to schizophrenia. Schizotypy, as a broader collection of both clinical and nonclinical traits, is assessed by psychometric inventories such as the Wisconsin Scales of Schizotypy.3 The assessments for schizotypal traits are mainly used to define a high-risk group and its proneness to psychosis.5 Mason described 16 different schizotypy scales that were based on clinical concepts or definitions and six scales for psychometric/personality measures of schizotypy.5According to the theoretical models of Meehl,6,7 Lenzenweger,8 Chapman,9 and Kwapil,10 schizotypy is a premorbid condition. The term schizotypy refers to both people with schizotypal personality disorder (STPD) and healthy individuals in the general population with certain personality traits and a latent liability for psychosis.1 Consequently, research has been performed in both clinical patients and healthy schizotypal individuals. Several authors argue for a dimensional approach and a continuum between schizotypal traits and schizophrenia spectrum disorder1,11,12; support for their argument is provided by genetic and linkage studies showing a considerable overlap between genetic association profiles in schizotypy and schizophrenia.13,14Since the introduction of the diagnosis of STPD in Diagnostic and Statistical Manual of Mental Disorders, Third Edition (DSM-III) in 1980, the diagnosis and treatment of STPD have remained difficult because of the lack of evidence-based algorithms. The original STPD item set was derived from the criteria of borderline schizophrenia seen in the relatives of schizophrenia patients. The differentiation between schizotypal traits and STPD is clinically important and reflects the degree of impairment in occupational and interpersonal functioning and the severity of symptom presentation.14 This review focuses on the diagnosis of and therapeutic approaches in patients with a disease severity that fulfills the criteria of STPD not only as a premorbid condition or risk state but also as a separate diagnostic entity.For years, the International Classification of Diseases (ICD) from the World Health Organization (WHO) and other classification instruments,
```

### Paper 19/44 — `P-84C88F1247`
- **paper_id:** `P-84C88F1247`
- **Title:** Double bookkeeping and schizophrenia spectrum: divided unified phenomenal consciousness
- **Authors:** Parnas J, Urfer-Parnas A, Stephensen H (2021) · **Venue:** European archives of psychiatry and clinical neuroscience
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (schizophrenia) with secondary mention)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Eugen Bleuler, the founder of the concept of schizophrenia, pointed out that psychotic patients were able to live in two disjoint worlds (namely, the social, intersubjective world and the delusional world). He termed this phenomenon "double bookkeeping," but did not provide any conceptual elaboration of this phenomenon or its possible mechanisms. Double bookkeeping has been neglected in mainstream psychiatry, but it has been addressed in recent theoretical work, however mainly concerned with the issue of delusion. In this article, we present clinical material that supports the view that double bookkeeping manifests itself across various psychotic phenomena and its antecedent may be observed in premorbid (pre-onset) phases as well as in the schizotypal disorder. We try to conceptualize double bookkeeping to concretize an often atmospheric perception of paradoxicality in the encounter with the patient. A phenomenological analysis of double bookkeeping suggests an instability in the affective ("auto-affection") articulation of selfhood. We point to four main implications of our presentation: (1) diagnostic, (2) epistemological, (3) therapeutic and (4) pathogenetic research.
```

### Paper 20/44 — `P-72A57C5401`
- **paper_id:** `P-72A57C5401`
- **Title:** Gesture behavior in unmedicated schizotypal adolescents
- **Authors:** Mittal VA, Tessner KD, McMillan AL, Delawalla Z et al. (2006) · **Venue:** Journal of abnormal psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `epidemiology_public_health` | **Design Hint:** `qualitative` | **Citations:** 55 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Schizotypal personality disorder is characterized by interpersonal and verbal communication deficits. Despite the important role of gesture in social communication, no published reports examine the use of gesture by individuals with SPD. In this study, raters code gesture from videotaped interviews of unmedicated adolescents with SPD, other personality disorders, or no Axis II disorder. Results indicate that SPD adolescents show significantly fewer gestures but do not differ from the other groups in overall rate of movement. The findings are discussed in light of brain regions involved in dysfunction, parallels to schizophrenia, and treatment implications.
```

### Paper 21/44 — `P-2722849AC1`
- **paper_id:** `P-2722849AC1`
- **Title:** Facial emotion recognition and schizotypal traits: A systematic review of behavioural studies
- **Authors:** Zouraraki C, Karamaouna P, Giakoumaki SG (2023) · **Venue:** Early intervention in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 19 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aim Previous research has indicated that individuals expressing high schizotypal traits and patients with Schizotypal Personality Disorder (SPD), show deficits in facial emotion recognition, compared to low schizotypal or control groups. On the other hand, non-significant findings also exist and the association of facial emotion recognition deficits with the different schizotypal dimensions is not well defined, thus limiting any conclusive outcomes. Therefore, the aim of this systematic review was to further clarify this relationship. Methods PsychInfo, Web of Science, Scopus and PubMed were systematically searched, and 23 papers with a cross-sectional design were selected. Nineteen studies examined individuals with high schizotypal traits and four studies evaluated SPD individuals with behavioural facial emotion recognition paradigms and self-report measures or clinical interviews for schizotypal traits. All selected studies were published between 1994 and August 2020. Results According to the evidence of studies, high schizotypal individuals and SPD patients have poorer performance in facial emotion recognition tasks. Negative schizotypy was related to lower accuracy for positive and negative emotions and faster emotion labeling while positive schizotypy was associated with worse accuracy for positive, negative and neutral emotions and more biases. Disorganized schizotypy was associated with poorer accuracy for negative emotions and suspiciousness with higher accuracy for disgust faces but lower total accuracy. Conclusions These findings are consistent with the vulnerability for schizophrenia spectrum disorders and support the idea that emotion recognition deficits are trait markers for these conditions. Thus, the effectiveness of early-intervention programmes could increase by also targeting this class of deficits.
```

### Paper 22/44 — `P-77C3E89897`
- **paper_id:** `P-77C3E89897`
- **Title:** A Tale of Three Spectra: Basic Symptoms in Clinical-High-Risk of Psychosis Vary Across Autism Spectrum Disorder, Schizotypal Personality Disorder, and Borderline Personality Disorder
- **Authors:** Martin JC, Clark SR, Hartmann S, Schubert KO (2024) · **Venue:** Schizophrenia bulletin open
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside autism spectrum disorder)
- **Discipline Hint:** `phenomenology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractBackground and HypothesisThe clinical-high-risk (CHR) approach was developed to prevent psychosis through the detection of psychosis risk. CHR services are transdiagnostic in nature, therefore the appropriate management of comorbidity is a central part of care. Differential diagnosis is particularly challenging across 3 common comorbidities, schizotypal personality disorder (SPD), autism spectrum disorder (ASD), and borderline personality disorder (BPD). Phenomenological research indicates a disturbance of “basic self” may differentiate between these commonly comorbid disorders and can be captured by Huber’s basic symptoms (BS) concept. We investigated whether BS vary across these disorders and may inform differential diagnosis in young person’s meeting CHR criteria.Study DesignA total of 685 participants meeting CHR criteria from the NAPLS-3 cohort completed the COGDIS items of the schizophrenia proneness instrument, a measure of BS, as well as the structured interview for DSM-5 (SCID-5). A logistic regression model was used to investigate the variation of COGDIS across SPD, ASD, and BPD, while controlling for age and SIPs positive severity.Study ResultsMeeting COGDIS criteria was positively associated with SPD (OR = 1.72, CI = [1.31–2.28], P = .001) but not ASD nor BPD.ConclusionsOur results indicate that “basic self-disturbance” as indicated by COGDIS differs across SPD, ASD, and BPD. COGDIS may be useful to inform the management of comorbidities in CHR services, by providing insight into subtle subjective experiences that may benefit from disorder-specific interventions.

INTRODUCTION:
The clinical-high-risk (CHR)/ultra-high-risk (UHR) approach was developed to screen for psychosis risk in individuals seeking help for mental ill-health. The ultimate goal of the UHR/CHR approach is to prevent the onset of psychosis through the early detection of risk, with the aim of ameliorating a person’s functional decline. While psychosis prediction remains a crucial target for research and clinical practice1,2 and substantial progress has been made,2–4 less attention has been given to patient outcomes following CHR “treatment”. For example, in a meta-analysis of 10 studies evaluating CHR intervention, only 6 included a secondary measure of global or social functioning and all but one study reported no significant improvement in functioning at 12 months follow-up.5By design, screening for CHR is transdiagnostic and research suggests that overlapping symptoms and clinical heterogeneity contribute to the variability of outcomes.6,7 One systematic review concluded that treating comorbidities should be considered the primary focus of intervention.8 Consequently, the detection and management of comorbidities which present alongside psychosis risk, is a key therapeutic objective.2,9Over 3 quarters of CHR subjects report comorbid psychiatric disorders, the most prevalent being major depressive disorder (30%), social anxiety disorder (14%), and schizotypal personality disorder (SPD) (12%).10 Two further common comorbidities, autism spectrum disorder (ASD) and borderline personality disorder (BPD), have prevalence rates as high as 11.6% and 11.9%, respectively.11,12Amongst common comorbidities, the identification of SPD, ASD, and BPD may be particularly relevant in CHR services. Unlike mood and anxiety disorders, there is strong evidence to suggest the core features of ASD and BPD are less responsive to pharmacological treatments.13,14 Moreover, distinct psychosocial interventions are recommended, such as dialectical behavior therapy for BPD and developmental interventions for ASD.2,15,16 In contrast, there is some evidence supporting the use of anti-psychotic medication in SPD, but further research is needed to guide the management of SPD symptoms.17DSM-5-TR defines SPD, BPD, and ASD as each belonging to separate spectra of psychopathology.18–20 ASD is recognized as a neurodevelopmental disorder, therefore specialized assessments are used to detect symptoms in early development and diagnosis is often established prior to adolescence.21 In contrast, DSM-5-TR places restrictions on the diagnosis of SPD and BPD before 18 year
```

### Paper 23/44 — `P-43178A317F`
- **paper_id:** `P-43178A317F`
- **Title:** Comparison of executive functions in individuals with high and low levels of schizotypal trait
- **Authors:** Abbasi Sarajehlou S, Khajeh S, Masrour C, Azizi M (2022) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The dimensional approach to Schizotypal Personality Disorder (SPD) indicates that SPD includes a constellation of maladaptive personality traits on a continuum with general personality functioning. This study aimed to compare executive functions (EFs) in low and high-level schizotypal individuals. Using a convenient sampling method, we recruited 120 individuals, from which 30 individuals with high schizotypal trait levels (fourth quartile) and 30 participants with lower schizotypal trait levels (first quartile) were selected based on their scores on the schizotypal personality disorder questionnaire. Then, participants from the two groups were administered the Corsi Block-Tapping Test (CBTT), Wisconsin Card Sorting Test (WCST), and Continuance Performance Test (CPT). The results indicated individuals with higher schizotypy trait levels performed significantly poorer in tasks measuring working-visual-spatial memory, cognitive flexibility, sustained attention, and response inhibition. This pattern of results indicated that EF dysfunctions in individuals with higher schizotypy trait levels would cause significant disturbances in multiple areas of life. The practical implications of the findings are further discussed.
```

### Paper 24/44 — `P-B4AC9EC828`
- **paper_id:** `P-B4AC9EC828`
- **Title:** Neural Correlates of Schizotypal Personality Disorder: A Systematic Review of Neuroimaging and EEG Studies
- **Authors:** Attademo L, Bernardini F, Verdolini N (2021) · **Venue:** Current medical imaging
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Schizotypal Personality Disorder (SPD) is a cluster A personality disorder affecting 1.0% of the general population, characterised by disturbances in cognition and reality testing dimensions, affected regulation, and interpersonal function. SPD shares similar but attenuated phenomenological, genetic, and neurobiological abnormalities with Schizophrenia (SCZ) and is described as part of schizophrenia spectrum disorders. Objective The aim of this work was to identify major neural correlates of SPD. Methods This is a systematic review conducted according to PRISMA statement. The protocol was prospectively registered in PROSPERO - International prospective register of systematic reviews. The review was performed to summarise the most comprehensive and updated evidence on functional neuroimaging and neurophysiology findings obtained through different techniques (DW- MRI, DTI, PET, SPECT, fMRI, MRS, EEG) in individuals with SPD. Results Of the 52 studies included in this review, 9 were on DW-MRI and DTI, 11 were on PET and SPECT, 11 were on fMRI and MRS, and 21 were on EEG. It was complex to synthesise all the functional abnormalities found in a single, unified, pathogenetic pathway, but a common theme emerged: the dysfunction of brain circuits including striatal, frontal, temporal, limbic regions (and their networks) together with a dysregulation along the dopaminergic pathways. Conclusion Brain abnormalities in SPD are similar, but less marked, than those found in SCZ. Furthermore, different patterns of functional abnormalities in SPD and SCZ have been found, confirming the previous literature on the 'presence' of possible compensatory factors, protecting individuals with SPD from frank psychosis and providing diagnostic specificity.
```

### Paper 25/44 — `P-E803C42844`
- **paper_id:** `P-E803C42844`
- **Title:** Prevalence, correlates, disability, and comorbidity of DSM-IV schizotypal personality disorder: results from the wave 2 national epidemiologic survey on alcohol and related conditions
- **Authors:** Pulay AJ, Stinson FS, Dawson DA, Goldstein RB et al. (2009) · **Venue:** Primary care companion to the Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 93 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To present nationally representative findings on the prevalence, correlates, and comorbidity of and disability associated with DSM-IV schizotypal personality disorder (SPD). Method This study used the 2004-2005 Wave 2 National Epidemiologic Survey on Alcohol and Related Conditions, which targeted a nationally representative sample of the adult civilian population of the United States aged 18 years and older and residing in households and group quarters. In Wave 2, attempts were made to conduct face-to-face reinterviews with all respondents to the Wave 1 interview. Results Lifetime prevalence of SPD was 3.9%, with significantly greater rates among men (4.2%) than women (3.7%) (p Conclusions Common and unique factors may underlie associations of SPD with narcissistic and borderline personality disorders, whereas much of the comorbidity between SPD and most mood and anxiety disorders appears to reflect factors common to these disorders. Some of the associations with SPD were sex specific. Schizotypal personality disorder and dependent, avoidant, and borderline personality disorders were associated with the occurrence of schizophrenia or psychotic episode. Schizotypal personality disorder is a prevalent, fairly stable, highly disabling disorder in the general population. Sex differences in associations of SPD with other specific Axis I and II disorders can inform more focused, hypothesis-driven investigations of factors underlying the comorbid relationships. Schizotypal as well as borderline, dependent, and avoidant personality disorders may be components of the schizophrenia spectrum.
```

### Paper 26/44 — `P-B0C7BCE293`
- **paper_id:** `P-B0C7BCE293`
- **Title:** A pilot randomized controlled trial comparing a novel compassion and metacognition approach for schizotypal personality disorder with a combination of cognitive therapy and psychopharmacological treatment
- **Authors:** Cheli S, Cavalletti V, Lysaker PH, Dimaggio G et al. (2023) · **Venue:** BMC psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `rct` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Schizotypal personality disorder is characterized by a pervasive pattern of maladaptive behavior that has been associated with the liability for schizophrenia. Little is known about effective psychosocial interventions. This pilot non-inferiority randomized controlled trial aimed to compare a novel form of psychotherapy tailored for this disorder and a combination of cognitive therapy and psychopharmacological treatment. The former treatment - namely, Evolutionary Systems Therapy for Schizotypy-integrated evolutionary, metacognitively oriented, and compassion focused approaches. Methods Thirty-three participants were assessed for eligibility, twenty-four randomized on a 1:1 ratio, nineteen included in the final analysis. The treatments lasted 6 months (24 sessions). The primary outcome was change across nine measurements in personality pathology, the secondary outcomes were remission from diagnosis and pre-post changes in general symptomatology and metacognition. Results Primary outcome suggested a non-inferiority of the experimental treatment in respect to control condition. Secondary outcomes reported mixed results. There was no significant difference in terms of remission, but experimental treatment showed a larger reduction of general symptomatology (η 2 = 0.558) and a larger increase in metacognition (η 2 = 0.734). Conclusions This pilot study reported promising results about the effectiveness of the proposed novel approach. A confirmatory trial on large sample size is needed to provide evidence about relative effectiveness of the two treatment conditions. Trial registration ClinicalTrials.gov; NCT04764708; Registration day 21/02/2021.
```

### Paper 27/44 — `P-9ACA0F51E7`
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

### Paper 28/44 — `P-122241E3B6`
- **paper_id:** `P-122241E3B6`
- **Title:** The Performance of Visual Perceptual Tasks in Patients with Schizotypal Personality Disorder
- **Authors:** Chepeliuk AA, Vinogradova MG (2021) · **Venue:** Psychology in Russia : state of the art
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundThe most significant features for clinical diagnosis of schizotypal personality disorder (SPD) are cognitive-perceptual and disorganized symptoms. Experimental study of visual perceptual processes is important to elucidate the psychological mechanisms of cognitive-perceptual impairment in SPD.ObjectiveTo research the performance of visual perceptual tasks in SPD.DesignSeries I and II presented the subjects with visual perceptual tasks with different types of instructions (vague, verbal, or visual perceptual cues). The Wechsler Adult Intelligence Scale (WAIS-R) was also administered. The participants were 39 SPD patients, 36 obsessive-compulsive personality disorder (OCPD) patients (F.21.8, F.60.5 in ICD-10, respectively), and 102 healthy controls.ResultsSPD patients had a significantly lower number of correct answers in conditions of vague instruction and verbal cues in Series I of a visual-perceptual task in comparison with healthy subjects (p < 0.01). With visual perceptual cues in Series II, patients with SPD had the same number of correct answers as controls, whereas OCPD patients had the same number of correct answers as controls with verbal cues in Series I. SPD patients had significantly lower scores in most verbal and nonverbal WAIS-R subtests in comparison with controls. SPD patients differed from OCPD patients in that they had lower scores in the “Information” (p < 0.05) and “Comprehension” (p < 0.05) subtests.ConclusionWith visual-perceptual cues, SPD patients were able to achieve normative results in the performance of visual-perceptual tasks, whereas patients with OCPD demonstrated lower productivity. In SPD patients, the basic impairments were associated with difficulties in inhibition of peculiar responses, stability of a subjective manner of performance and inability to revise it, low orientation to the model, and slipping into subjective associations with the stimuli.

INTRODUCTION:
Psychiatric research on cognitive deficits in schizophrenia and in non-psychotic disorders within the schizophrenia spectrum is considered to be a promising approach for understanding mental dysfunction (Carruthers, Van Rheenen, Gurvich, Sumner, & Rossell, 2019; Rosell, Futterman, McMaster, & Siever, 2014). Schizotypal personality disorder (SPD) shares many biological features with schizophrenia and represents an intermediate schizophrenia-spectrum phenotype. This makes it possible to study mental disorders that do not reach the level of psychosis, to better understand the genetics, pathogenesis, and cognitive symptoms related to psychotic illnesses. At the same time, clinicians and researchers are uncertain about the boundaries on the continuum of personality pathology and psychotic pathology in SPD (Anderson & Sellbom, 2018; Smulevich, Romanov, Mukhorina, & Atadzhikova, 2017). There are different mechanisms and factors that could lead to a transition from constitutional traits to susceptibility to the development of psychotic disorders: neuroanatomical peculiarities (Dickey et al., 2005; Dickey, McCarley, & Shenton, 2002; Liu et al., 2016), genetic factors (Zouraraki, Karamaouna, Karagiannopoulou, & Giakoumaki, 2017), psycho-physiological mechanisms (Ahn, Lustenberger, Jarskog, & Fröhlich, 2020; Hazlett et al., 2015; Rabella et al., 2016), etc.Cognitive dysfunction is an essential line of modern clinical and psychological research into schizophrenia-spectrum disorders as one of the levels of the disease (Rodriguez et al., 2019; Siddi, Petretto, & Preti, 2017). Moreover, cognitive impairment in SPD is considered a prognostic indicator for the development of schizophrenia. For instance, the severity of impairment of visual perceptual processes is associated with earlier onset of the disease, the development of delusions and hallucinations, bizarre behavior, depressive symptoms, and a low level of social functioning in childhood and adolescence. In addition, a number of disturbances of the visual-perceptual processes (altered perception of one’s face, body, the faces of other people, pseudo-movement, reversions, etc.) are stable and don’t depend on the duration of the disease or the type of pharmacotherapy (K
```

### Paper 29/44 — `P-077C8A70AB`
- **paper_id:** `P-077C8A70AB`
- **Title:** Co-occurrence of borderline and schizotypal personality disorders: a scoping review
- **Authors:** Meisner MW, Lenzenweger MF, Storebø OJ, Petersen LS et al. (2024) · **Venue:** Nordic journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The historical concept of borderline conditions refers to the pathology on the border between neurosis and psychosis. In DSM-III the conditions were divided into specific but also somewhat overlapping diagnostic criteria for Borderline Personality Disorder (BPD) and Schizotypal Personality Disorder (SPD). This phenomenological overlap, which results in co-occurrence of the two diagnoses, remains a clinical challenge to this day. Methods To address this issue we examined the co-occurrence of SPD and BPD according to the established DSM-IV/-5 diagnostic criteria. A literature search was conducted including studies that employed a structured interview with defined BPD and SPD criteria. Results Studies from 20 samples were included (i.e. 15 patients, 3 community and 2 forensic samples). For patients diagnosed primarily with BPD, 1-27% also met the criteria for SPD and for patients diagnosed primarily with SPD, 5 - 33% showed co-occurrence with BPD. In the forensic samples, co-occurrence for primary BPD was 10% and 67 - 82% for primary SPD. In the community samples, co-occurrence for primary BPD was 29% and 50% for primary SPD. The pattern of co-occurrence across community samples was particularly heterogeneous. Conclusion The identified co-occurrences for BPD and SPD were considerably sample-dependent, and samples and measurements were generally too heterogeneous for a precise meta-analysis. Forensic and community samples generally showed higher co-occurrences, but these findings were characterized by potential methodological limitations.
```

### Paper 30/44 — `P-641DCAFD3A`
- **paper_id:** `P-641DCAFD3A`
- **Title:** The Schizotypal Personality Questionnaire for Children (SPQ-C): Factor Structure, Child Abuse, and Family History of Schizotypy
- **Authors:** Raine A, Wong KK, Liu J (2021) · **Venue:** Schizophrenia bulletin
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `historical` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There is a relative dearth of research on features of schizotypal personality in children, in part due to lack of instrumentation. This study tests 5 competing models of the factor structure of the self-report Schizotypal Personality Questionnaire for Children (SPQ-C) and examines its relationship with a family history of schizotypal personality disorder (SPD), child abuse, and stability over time. Hypotheses were tested on 454 11- to 12-year-old schoolchildren and their caregivers. Confirmatory factor analyses supported a 3-factor structure of the SPQ-C (cognitive-perceptual, interpersonal, and disorganized). Test-retest stability was relatively robust over 3 months (r = .67), 6 months (r = .64), and 12 months (r = .55), with acceptable internal reliabilities (r = .84 to .91). Regarding construct validity, children with a biological family history of SPD had higher scores on all 3 factors (d =.51). Abused children had higher schizotypy scores (d = .55). A genetic × environment interaction was observed, with schizotypy highest in those with both a family history of schizotypy and also child abuse. Findings are the first in the child schizotypy field to document a gene × environment interaction and the independence of child abuse from confounding genetic influences. Results support the utility of the SPQ-C in future family and clinical studies of schizotypal personality and provide an avenue for much-needed and neglected research into the early antecedents of child schizotypal personality.
```

### Paper 31/44 — `P-87CCFF2202`
- **paper_id:** `P-87CCFF2202`
- **Title:** Costs of schizotypal disorder: A matched-controlled nationwide register-based study of patients and spouses
- **Authors:** Hastrup LH, Jennum P, Ibsen R, Kjellberg J et al. (2021) · **Venue:** Acta psychiatrica Scandinavica
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `epidemiological_cohort` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Information on societal cost of patients with schizotypal disorder is limited. The aim was to investigate the societal costs of schizotypal disorder before and after initial diagnosis including both patients and their spouses. Methods A register-based cohort study of 762 patients with incident schizotypal disorder (ICD-10; F21) including their spouses and 3048 matched controls, during 2002 to 2016. Total healthcare costs, home care costs, and costs of lost productivity of patients and spouses were included in the analysis. Results Total costs amounted €47,215 per year for patients with schizotypal disorder, which was fifteen times higher than the matched controls. Of these, 41% were healthcare and home care costs and 59% were costs of lost productivity. Healthcare costs and costs of lost productivity were increased during five years before initial diagnosis of schizotypal disorder. Total costs of spouses to patients were €21,384 compared with € 2519 among spouses of controls. 75% of the total costs of spouses to patients were related to lost productivity. The total costs were higher than the costs of borderline personality disorder, but on the same level as the costs of schizophrenia identified in earlier comparable studies. Conclusions The total societal costs of patients with schizotypal disorder drawn from national registers differed substantially from the controls representing the general population. As evidence-based recommendations for diagnoses and treatment of patients with schizotypal disorder do not exist, future research should focus on developing effective treatment for this group of patients to reduce cost of illness.
```

### Paper 32/44 — `P-32EDBC208E`
- **paper_id:** `P-32EDBC208E`
- **Title:** Effects of the D1 dopamine receptor agonist dihydrexidine (DAR-0100A) on working memory in schizotypal personality disorder
- **Authors:** Rosell DR, Zaluda LC, McClure MM, Perez-Rodriguez MM et al. (2015) · **Venue:** Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `rct` | **Citations:** 73 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Pharmacological enhancement of prefrontal D1 dopamine receptor function remains a promising therapeutic approach to ameliorate schizophrenia-spectrum working memory deficits, but has yet to be rigorously evaluated clinically. This proof-of-principle study sought to determine whether the active enantiomer of the selective and full D1 receptor agonist dihydrexidine (DAR-0100A) could attenuate working memory impairments in unmedicated patients with schizotypal personality disorder (SPD). We performed a randomized, double-blind, placebo-controlled trial of DAR-0100A (15 mg/150 ml of normal saline administered intravenously over 30 min) in medication-free patients with SPD (n=16) who met the criteria for cognitive impairment (ie, scoring below the 25th percentile on tests of working memory). We employed two measures of verbal working memory that are salient to schizophrenia-spectrum cognitive deficits, and that clinical data implicate as being associated with prefrontal D1 availability: (1) the Paced Auditory Serial Addition Test (PASAT); and (2) the N-back test (ratio of 2-back:0-back scores). Study procedures occurred over four consecutive days, with working memory testing on Days 1 and 4, and DAR-0100A/placebo administration on Days 2-4. Treatment with DAR-0100A was associated with significantly improved PASAT performance relative to placebo, with a very large effect size (Cohen's d=1.14). Performance on the N-back ratio was also significantly improved; however, this effect rested on both a non-significant enhancement and diminution of 2-back and 0-back performance, respectively; therefore interpretation of this finding is more complicated. DAR-0100A was generally well tolerated, with no serious medical or psychiatric adverse events; common side effects were mild to moderate and transient, consisting mainly of sedation, lightheadedness, tachycardia, and hypotension; however, we were able to minimize these effects, without altering the dose, with supportive measures, eg, co-administered normal saline. Although preliminary, these findings lend further clinical support to the potential of D1 receptor agonists to treat schizophrenia-spectrum working memory impairments. These data suggest a need for further studies with larger group sizes, serum DAR-0100A levels, and a more comprehensive neuropsychological battery.
```

### Paper 33/44 — `P-8A5A6480F1`
- **paper_id:** `P-8A5A6480F1`
- **Title:** Psychotherapy for patients with schizotypal personality disorder: A scoping review
- **Authors:** Nielsen KD, Hovmand OR, Jørgensen MS, Meisner M et al. (2023) · **Venue:** Clinical psychology & psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Treatment of schizotypal personality disorder is complex. Currently, there are no clear evidence-based recommendations for use of psychotherapy for individuals suffering from this mental illness, and studies are sparse. Our aim in this review is to map and describe the existing research and to answer the research question: What do we know about the use of psychotherapy for people with schizotypal personality disorder? Methods We conducted a scoping review using systematic searches in the Embase, MEDLINE and PsycINFO databases. Two reviewers screened possible studies and extracted data on subject samples, type of psychotherapy, outcomes and suggested mechanisms of change. The review is based on the PRISMA checklist for scoping reviews. Results Twenty-three papers were included, and we found a wide variety of study types, psychotherapeutic orientations and outcomes. Few studies emerged that focused solely on schizotypal personality disorder. Conclusion Psychotherapy as a treatment for schizotypal personality disorder is understudied compared with diagnoses such as schizophrenia and borderline personality disorder. Our results included two randomized controlled studies, as well as mainly smaller studies with different approaches to diagnostic criteria, psychotherapeutic orientation and outcome measures. The findings are too sparse and too diverse to make any evidence-based recommendations. We found some indications that psychotherapy may support and assist individuals with schizotypal personality disorder.
```

### Paper 34/44 — `P-1C0A763A96`
- **paper_id:** `P-1C0A763A96`
- **Title:** Comparison of self-report and clinician-rated schizotypal traits in schizotypal personality disorder and community controls
- **Authors:** Chan CC, Bulbena-Cabre A, Rutter S, Benavides C et al. (2019) · **Venue:** Schizophrenia research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Given the common use of self-report questionnaires to assess schizotypy in personality pathology and schizophrenia research, it is important to determine the concordance between self-report and clinician ratings. 250 individuals with schizotypal personality disorder (SPD) and 116 community controls (CTR) were assessed on schizotypal traits using a clinical interview, the Structured Interview for DSM-IV Personality disorders (SIDP), and a self-report questionnaire, the Schizotypal Personality Questionnaire (SPQ). Ordinal logistic regressions examined concordance between self-reported and clinician-rated scores in CTR and SPD separately. Analyses of variance examined how the SPQ performed on differentiating between CTR with low schizotypy, CTR with high schizotypy, and SPD. For both CTR and SPD, higher SPQ subscale scores were significantly associated with higher clinician ratings on the respective SIDP items for the Ideas of Reference, Magical Thinking, Unusual Perceptual Experience, Suspiciousness, and Social Anxiety items, but not the Odd Speech or Limited Affect items. Higher SPQ subscale scores for Odd Behavior and Lack of Close Friends were significantly associated with the clinician-rated SIDP item scores in CTR but not SPD. CTR with low schizotypy scored lower on all SPQ subscales than CTR with high schizotypy, who did not differ from SPD. Self-report ratings are concordant with clinician ratings for positive schizotypal traits, whereas certain disorganization and interpersonal traits are not, particularly for individuals with SPD. The SPQ can differentiate between high and low schizotypy controls, but not between high schizotypy controls and individuals with SPD. Assessment of schizotypal traits should include both self-report questionnaires and clinician ratings.
```

### Paper 35/44 — `P-B3A98641F9`
- **paper_id:** `P-B3A98641F9`
- **Title:** Hyperreactivity and Impaired Habituation of Startle Amplitude During Unpleasant Pictures in Borderline but Not Schizotypal Personality Disorder: Quantifying Emotion Dysregulation
- **Authors:** Hazlett EA, Goldstein KE, Haznedar MM, McClure MM et al. (2022) · **Venue:** Biological psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Borderline personality disorder (BPD) is characterized by greater intensity of reactions to unpleasant emotional cues and a slower-than-normal return of these responses to baseline. Habituation is defined as decreased response to repeated stimulation. Affect-modulated startle (AMS), a translational psychophysiological approach, is mediated by the amygdala and used to study emotion processing in both humans and animals. This is the first study to examine the specificity of habituation anomalies in BPD during passive emotional and neutral picture processing. Methods A total of 90 participants were studied: patients with BPD (n = 35), patients with schizotypal personality disorder (n = 26; included as a psychopathological comparison group), and healthy control subjects (n = 29). Participants received rigorous clinical assessments, and patients were unmedicated. AMS was examined during a series of intermixed unpleasant, neutral, and pleasant pictures. Results Compared with the other groups, patients with BPD showed greater overall AMS during unpleasant pictures and prolonged habituation of startle amplitude during unpleasant pictures from early to later trials. The groups did not differ in AMS during neutral or pleasant pictures or self-reported picture valence. Among the patients with BPD, prolonged habituation to unpleasant pictures was associated with greater symptom severity and suicidal/self-harming behavior. Conclusions These findings 1) indicate that abnormal processing of and habituation to unpleasant pictures is observed in BPD but not schizotypal personality disorder, suggesting that these deficits are not simply characteristics of personality disorders in general; 2) are consistent with studies showing deficient amygdala habituation to unpleasant pictures in BPD; and 3) have significant implications for clinical assessment and treatment of BPD, e.g., alternative therapies for BPD such as gradual exposure to unpleasant emotional stimuli or amygdala neurofeedback may aid habituation deficits.
```

### Paper 36/44 — `P-ECD6057F1B`
- **paper_id:** `P-ECD6057F1B`
- **Title:** Schizotypal personality disorder: a current review
- **Authors:** Rosell DR, Futterman SE, McMaster A, Siever LJ (2014) · **Venue:** Current psychiatry reports
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `epidemiology` | **Track:** `neurobiology_genetics` | **Design Hint:** `epidemiological_cohort` | **Citations:** 81 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The study of schizotypal personality disorder (SPD) is important clinically, as it is understudied, challenging to treat, often under-recognized or misdiagnosed, and associated with significant functional impairment. SPD also represents an intermediate schizophrenia-spectrum phenotype, and therefore, can provide a better understanding of the genetics, pathogenesis, and treatment of related psychotic illnesses. In this review we discuss recent findings of SPD related to epidemiology and functional impairment, heritability and genetics, working memory and cognitive impairments, social-affective disturbances, and neurobiology. Additionally, we examine the challenges associated with treating patients with SPD, as well as clinical recommendations. Finally, we address future directions and areas in need of further exploration.
```

### Paper 37/44 — `P-CA83DBAD4C`
- **paper_id:** `P-CA83DBAD4C`
- **Title:** Amphetamine-induced striatal dopamine release in schizotypal personality disorder
- **Authors:** Thompson JL, Rosell DR, Slifstein M, Xu X et al. (2020) · **Venue:** Psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Rationale Previous research has suggested that schizotypal personality disorder (SPD), a condition that shares clinical and cognitive features with schizophrenia, may be associated with elevated striatal dopamine functioning; however, there are no published studies of dopamine release within subregions of the striatum in SPD. Objectives To characterize dopamine release capacity in striatal subregions and its relation to clinical and cognitive features in SPD. Methods We used positron emission tomography with [ 11 C]raclopride and an amphetamine challenge to measure dopamine D2-receptor availability (binding potential, BP ND ), and its percent change post-amphetamine (∆BP ND ) to index amphetamine-induced dopamine release, in subregions of the striatum in 16 SPD and 16 healthy control participants. SPD participants were evaluated with measures of schizotypal symptom severity and working memory. Results There were no significant group differences in BP ND or ∆BP ND in any striatal subregion or whole striatum. Among SPD participants, cognitive-perceptual symptoms were associated at trend level with ∆BP ND in the ventral striatum, and disorganized symptoms were significantly negatively related to ∆BP ND in several striatal subregions. Conclusions In contrast to previous findings, SPD was not associated with elevated striatal dopamine release. However, in SPD, there was a moderate positive association between ventral striatal dopamine release and severity of cognitive-perceptual symptoms, and negative associations between striatal dopamine release and severity of disorganized symptoms. Future larger scale investigations that allow for the separate examination of subgroups of participants based on clinical presentation will be valuable in further elucidating striatal DA functioning in SPD.
```

### Paper 38/44 — `P-772EA9C5FF`
- **paper_id:** `P-772EA9C5FF`
- **Title:** Assessment and treatment planning for schizotypal personality disorder: A metacognitively oriented point of view
- **Authors:** Cheli S (2020) · **Venue:** Psychiatric rehabilitation journal
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The aim of this study was to pilot test a novel assessment and treatment plan for patients with a schizotypal personality disorder by integrating the Diagnostic and Statistical Manual of Mental Disorders (5th ed.) alternative model of personality disorders, metacognitively oriented psychotherapies, and recovery approaches. Method I recruited 12 patients diagnosed with schizotypal personality disorder. I report results from the global assessment including measures on symptoms, maladaptive traits, Big Five personality traits, schizophrenia proneness, and metacognition. I also describe how I planned treatment to promote an individualized understanding of a person's agenda and recovery. The treatment plans were also evaluated through in-depth qualitative interviews at the end of the intervention. Interviews were analyzed through a phenomenological framework and a computer-aided qualitative analysis software. Results Assessment results and qualitative interviews highlight the importance of a multilevel, progressive treatment plan aimed at considering the personality functioning from a recovery-oriented, nonpathologizing approach. On 1 hand, an assessment that focuses on both healthy and maladaptive traits fosters a progressive redefinition of the therapeutic agenda. On the other hand, a constant and recursive evaluation of metacognition and personality traits offers a treatment strategy that supports my core assumption that recovery from schizotypal personality disorder is possible. Conclusions and implications for practice A twofold focus on personality traits and metacognition seems to represent a viable strategy for treating patients with schizotypal personality disorder. A metacognitively oriented rehabilitation may be a flexible, personalized and effective approach toward recovery. (PsycInfo Database Record (c) 2020 APA, all rights reserved).
```

### Paper 39/44 — `P-E813C4BAC6`
- **paper_id:** `P-E813C4BAC6`
- **Title:** Excess mortality and suicide risk in treatment-seeking individuals with schizotypal disorder: A population-based study using Swedish national registers
- **Authors:** Berge J, Nordgaard J, Lindstrom S (2024) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study investigates the excess mortality, both all-cause and due to suicide, among individuals with schizotypal disorder (SD) compared to the general population. Using individual-level data from the Swedish National Patient Register and the Cause of Death Register, we analyzed mortality in 998 patients diagnosed with SD from 2006 to 2017. Our primary outcomes were all-cause mortality and suicide mortality, with baseline variables including sex, age, and psychiatric comorbidities. Results indicated significantly elevated mortality rates for both all-cause mortality (Standardized Mortality Ratio (SMR) 5.2) and suicide (SMR 23.4). Substance use disorders, personality disorders, and ADHD were identified as significant predictors of increased all-cause mortality. Notably, having a personality disorder in conjunction with schizotypal disorder resulted in a markedly increased risk of suicide. The study underscores the urgent need for targeted interventions and improved diagnostic precision to reduce premature mortality in this vulnerable population. Additionally, the relatively low prevalence of SD diagnoses in Sweden highlights a potential underdiagnosis or misclassification issue. These findings have critical implications for clinical practice and public health efforts, emphasizing the necessity for comprehensive care strategies and suicide prevention interventions to improve outcomes for individuals with schizotypal disorder.
```

### Paper 40/44 — `P-FF4A6315A5`
- **paper_id:** `P-FF4A6315A5`
- **Title:** Impaired eye tracking in undergraduates with schizotypal personality disorder
- **Authors:** Lencz T, Raine A, Scerbo A, Redmon M et al. (1993) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Qualitative ratings of smooth pursuit eye movements were significantly worse for 14 undergraduates with DSM-III-R schizotypal personality disorder than for 18 comparison subjects. The groups did not differ on IQ, indicating that deficits in smooth pursuit eye movements in schizotypal personality disorder are not a function of cognitive deficits.
```

### Paper 41/44 — `P-A93498997C`
- **paper_id:** `P-A93498997C`
- **Title:** Schizotypal personality disorder in individuals with and without schizophrenic relatives: similarities and contrasts in neurocognitive and clinical functioning
- **Authors:** Condray R, Steinhauer SR (1992) · **Venue:** Schizophrenia research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 50 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Schizophrenia-spectrum disorders may reflect the genotype for schizophrenia. One such disorder, Schizotypal Personality Disorder (SPD), was examined as a function of family history of schizophrenia. Clinical profiles and neurocognitive functioning were evaluated in 25 schizotypal subjects (10 SPD with schizophrenic relatives and 15 SPD without schizophrenic relatives), and in 24 normal controls. The primary finding is that vigilance performance was similarly impaired in both SPD groups. An additional neurocognitive impairment, comprehension of grammatical constructions, was observed only in the SPD group with schizophrenic relatives. Of interest, the clinical profiles of the two SPD groups did not differ significantly. These results suggest that schizotypal personality disorder is associated with a continuum of neurocognitive vulnerability that increases as a function of family history of schizophrenia.
```

### Paper 42/44 — `P-D695ADC9CC`
- **paper_id:** `P-D695ADC9CC`
- **Title:** Clinical characteristics of first-admitted patients with ICD-10 schizotypal disorder
- **Authors:** Handest P, Parnas J (2005) · **Venue:** The British journal of psychiatry. Supplement
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Schizotypal PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 54 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The clinical picture of schizotypal disorders is rarely comprehensively described. Aims To describe psychopathological profiles of patients with ICD-10 schizotypal disorder. Method A total of 151 first-admitted patients (with affective and somatic disorders excluded) were given a comprehensive psychopathological evaluation, including the Bonn Scale for the Assessment of Basic Symptoms. Patients with schizotypal disorder (n=50) were compared with those with psychosis (n=51) and those outside the schizophrenia spectrum (other diagnoses, n=50) on a number of psychopathological scales. Results Patients with schizotypal disorder scored intermediately between patients with psychosis and other diagnoses on scales related to positive and negative symptoms, disorders of emotional contact and formal thought disorder, but had the same scores as patients with schizophrenia for subtle aberrations of subjective experience. Schizotypal criteria were not normally distributed with an excess of patients between 2 and 6 criteria. Family history of schizophrenia was equally elevated among those with schizotypal disorder and those with psychosis. Conclusions ICD-10 schizotypy represents a milder, less psychotic, variant of schizophrenia but there is no clear-cut division between the two disorders.
```

### Paper 43/44 — `P-848EAD8081`
- **paper_id:** `P-848EAD8081`
- **Title:** Functional outcomes, functional capacity, and cognitive impairment in schizotypal personality disorder
- **Authors:** McClure MM, Harvey PD, Bowie CR, Iacoviello B et al. (2013) · **Venue:** Schizophrenia research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 38 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundIndividuals with schizotypal personality disorder (SPD) exhibit impaired cognitive functioning in a pattern similar to that found in schizophrenia; less clear is the extent to which these individuals also share schizophrenia patients’ impairments in functional capacity and real-world functioning.MethodWe evaluated 46 SPD patients, as well as 38 individuals with avoidant personality disorder (AvPD) and 55 healthy controls (HC) on: cognitive functioning, real-world functioning (employment and residential status), and functional capacity (indexed by the UPSA, a performance-based skills assessment).ResultsWe found that individuals with SPD exhibited worse performance on both the cognitive battery and the UPSA than the other groups; they were also less likely to be employed and to be living independently. Additionally, cognitive and UPSA performance in the SPD group was intercorrelated to a degree comparable to what has been found in schizophrenia, and this relationship was not present in the AvPD group. Finally, real-world functioning was related to UPSA performance for both patient groups.ConclusionsSPD patients exhibit impaired real-world functioning suggesting that these deficits extend across the schizophrenia spectrum. In addition, there is supportive evidence for the validity and importance of performance-based measures such as the UPSA to predict everyday outcomes across the schizophrenia spectrum.

MATERIALS AND METHODS:
ParticipantsParticipants were 46 individuals with DSM-IV Schizotypal Personality Disorder (SPD), 38 with Avoidant PD (AvPD), and 55 healthy controls (HC). All participants were recruited from the community and resided within the New York City metro area. Recruitment, diagnosis, and exclusion criteria for the SPD and HC participants in our program of research have been presented in previous publications (Mitropoulou et al., 2005), and participants with AvPD were recruited with similar strategies. Consensus diagnoses were reached in a meeting of all raters with an expert diagnostician after administration of structured psychiatric interviews. All participants were without abuse of illicit substances or alcohol within the past 6 months or a past history of substance dependence and had been free of psychotropic medication for at least 2 weeks. Participants with lifetime histories of psychosis or head trauma with significant neurological sequelae (unconscious >10 minutes) were also excluded from participation. Demographic characteristics as well as scores on everyday functioning variables are presented in Table 1. All participants signed informed consent in accordance with the IRB approvals of this study at both the James J. Peters VAMC and Mt. Sinai School of Medicine.ProcedureFollowing enrollment, participants met with a clinical psychologist who assessed current real-world functioning (living situation, social and educational history, employment status, wages earned) using a structured interview, which required detailed questions and substantive examples in answering questions. Participants who received clinical services at either of the research sites also released their medical records for confirmation of their self-report. Participants were administered the cognitive assessment battery and the UCSD Performance-Based Skills Assessment (UPSA) by a trained research technician within three weeks of enrollment and the everyday functioning assessment. This assessment technician was unaware of the results of the other assessments.Cognitive AssessmentsThis cognitive assessment was developed on the basis of previous work in schizotypal personality disorder. As a result, it is focused on processing speed and working memory, two of the abilities previously found (Mitropoulou et al. 2005) to be most impaired in this condition. As this study was initiated prior to the finalization of the MATRICS Consensus cognitive battery (MCCB), we were not able to select a battery that was informed by these developments.Wechsler Abbreviated Scale of IntelligenceThe WASI is a brief measure of overall intelligence (Wechsler, 1999). We administered three subtests of the 4-subtest version: Vocabulary, Block Desi
```

### Paper 44/44 — `P-981C74E681`
- **paper_id:** `P-981C74E681`
- **Title:** Sensory gating deficits assessed by the P50 event-related potential in subjects with schizotypal personality disorder
- **Authors:** Cadenhead KS, Light GA, Geyer MA, Braff DL (2000) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizotypal PD)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 267 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The schizophrenia spectrum includes individuals with schizophrenia, their relatives, and individuals with schizotypal personality disorder. Subjects in the schizophrenia spectrum have disorders of attention, cognition, and information processing. Attention and information processing can be assessed by testing suppression of the P50 event-related potential; the amplitude of the P50 wave is measured in response to each of two auditory clicks. In normal subjects, the P50 wave following the second click is suppressed, or "gated." Schizophrenic patients and their relatives show less suppression of the second P50 wave. Deficits in P50 suppression have high heritability and show linkage to the alpha-7 subunit of the nicotinic cholinergic receptor gene in families with schizophrenia, suggesting that deficits in P50 suppression are trait markers for gating abnormalities in schizophrenia spectrum subjects. Although schizotypal subjects have been shown to have deficits in sensorimotor gating as measured by prepulse inhibition, to the authors' knowledge P50 sensory gating in schizotypal personality disorder has yet to be reported. Method P50 suppression in 26 subjects with schizotypal personality disorder and 23 normal subjects was assessed through auditory conditioning and testing. Results The subjects with schizotypal personality had significantly less P50 suppression than did the normal subjects. Conclusions Subjects with schizotypal personality disorder may have trait-linked sensory gating deficits similar to those in patients with schizophrenia and their relatives. Because these subjects may manifest sensory gating deficits without overt psychotic symptoms, it is likely that these deficits represent a core cognitive dysfunction of the schizophrenia spectrum.
```
