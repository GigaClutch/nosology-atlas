# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`delirium`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/delirium/01_extractions.json`
- **Papers in Packet:** 41 (including 20 scouted landmarks) across 16 disciplines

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

# TARGET DIAGNOSIS: Delirium (`delirium`)
- **Status:** `core_dsm_icd` | **Cluster:** `neurocognitive` | **Prevalence:** ~1–2% older community / 20–50% hospitalized elderly
- **DSM-5-TR:** F05 | **ICD-11:** 6D70 | **HiTOP:** Neurocognitive
- **Summary:** Acute, fluctuating disturbance in attention, awareness, and cognition driven by physiological insult; critical differential for late-onset psychosis and dementia.
- **Total Corpus Surveyed:** 64 works | **Core Packet:** 41 works across 16 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 1, core_primary: 39
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Bioethics & Mental Health Law: 3, Cognitive Psychology & Science: 1, Critical Psychiatry: 1, Developmental Psychology: 1, Epidemiology: 3, Genetics & Genomics: 1, History of Psychiatry: 2, Lived Experience & Mad Studies: 2, Neuroscience: 3, Phenomenology: 1, Philosophy of Psychiatry: 4, Psychiatry & Clinical Medicine: 10, Psychopharmacology: 5, Public Health & Policy: 2, Sociology: 1

Write ONLY the valid JSON array to: `outputs/delirium/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/41 — `P-94CB30379D`
- **paper_id:** `P-94CB30379D`
- **Title:** Delirium in neurosurgery: a systematic review and meta-analysis
- **Authors:** P R Kappen, E Kakar, C M F Dirven, M van der Jagt et al. (2022) · **Venue:** Neurosurgical review
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 50 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Delirium is a frequent occurring complication in surgical patients. Nevertheless, a scientific work-up of the clinical relevance of delirium after intracranial surgery is lacking. We conducted a systematic review (CRD42020166656) to evaluate the current diagnostic work-up, incidence, risk factors and health outcomes of delirium in this population. Five databases (Embase, Medline, Web of Science, PsycINFO, Cochrane Central) were searched from inception through March 31st, 2021. Twenty-four studies (5589 patients) were included for qualitative analysis and twenty-one studies for quantitative analysis (5083 patients). Validated delirium screening tools were used in 70% of the studies, consisting of the Confusion Assessment Method (intensive care unit) (45%), Delirium Observation Screening Scale (5%), Intensive Care Delirium Screening Checklist (10%), Neelon and Champagne Confusion Scale (5%) and Nursing Delirium Screening Scale (5%). Incidence of post-operative delirium after intracranial surgery was 19%, ranging from 12 to 26% caused by variation in clinical features and delirium assessment methods. Meta-regression for age and gender did not show a correlation with delirium. We present an overview of risk factors and health outcomes associated with the onset of delirium. Our review highlights the need of future research on delirium in neurosurgery, which should focus on optimizing diagnosis and assessing prognostic significance and management.Supplementary InformationThe online version contains supplementary material available at 10.1007/s10143-021-01619-w.

INTRODUCTION:
Delirium is characterized by a temporary decline in the patient’s mental status affecting attention, awareness, cognition, language and/or visuospatial ability, [1] caused by dysregulation of neuronal activity [2]. Intracranial surgery evokes a parenchymal inflammatory reaction resulting in oxidative stress, which is subsequently aggravated by impaired oxygenation of the surrounding tissue due to the formation of oedema. Hypotheses describing the pathophysiology of delirium include neuro-inflammatory and oxidative reactions within the brain. Considering this, neurosurgical patients are vulnerable to delirium [2].Unfortunately, delirium in the neurosurgical population has been under-investigated. This may be explained by the lack of consensus on definition and challenge with respect to its diagnosis [3–5]. Therefore, reported incidences vary, especially in case of hypoactive delirium 6]. Delirium is considered a severe complication in other populations, being a traumatic experience for patients and contributing to prolonged hospital stay, higher risk for re-operation, mortality and cognitive decline [7–10]. These consequences of delirium led to increased research on delirium, including in the neurosurgical population [5, 7, 9, 11].In order to assess the current knowledge regarding the diagnostic work-up, incidence, risk factors and health outcomes associated with post-operative delirium in hospitalized neurosurgical patients with primary brain pathologies, we conducted a systematic review and meta-analysis.

METHODS:
Protocol and registrationThis study follows the guideline from Meta-Analysis of Observational Studies in Epidemiology (MOOSE) [12] and is registered in the PROSPERO database (CRD42020166656).Search strategyThe literature search was conducted with a dedicated biomedical information specialist. The electronic databases Embase, Medline, Web of Science, PsycINFO and Cochrane Central were searched from date of inception through March 31st, 2021 (Appendix 1).Study selection and eligibility criteriaTwo reviewers (PK/EK) independently screened the title/abstract according to a standardized protocol [13]. Of note, we have decided to only include patients that underwent intracranial surgery (with and/or without requirement of bone flap removal) to assess delirium as a post-operative complication to improve the uniformity of the study population, which is a minor adaptation from the original protocol as registered in PROSPERO. Prospective, retrospective cohort studies and randomized controlled trials (RCTs) were included. Exclusion criteria were
```

### Paper 2/41 — `P-0EDDB118E2`
- **paper_id:** `P-0EDDB118E2`
- **Title:** Diagnostic accuracy of the 4AT for delirium detection in older adults: systematic review and meta-analysis
- **Authors:** Zoë Tieges, Alasdair M J Maclullich, Atul Anand, Claire Brookes et al. (2021) · **Venue:** Age and ageing
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 172 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractObjectiveDetection of delirium in hospitalised older adults is recommended in national and international guidelines. The 4 ‘A’s Test (4AT) is a short (<2 minutes) instrument for delirium detection that is used internationally as a standard tool in clinical practice. We performed a systematic review and meta-analysis of diagnostic test accuracy of the 4AT for delirium detection.MethodsWe searched MEDLINE, EMBASE, PsycINFO, CINAHL, clinicaltrials.gov and the Cochrane Central Register of Controlled Trials, from 2011 (year of 4AT release on the website www.the4AT.com) until 21 December 2019. Inclusion criteria were: older adults (≥65 years); diagnostic accuracy study of the 4AT index test when compared to delirium reference standard (standard diagnostic criteria or validated tool). Methodological quality was assessed using the Quality Assessment of Diagnostic Accuracy Studies-2 tool. Pooled estimates of sensitivity and specificity were generated from a bivariate random effects model.ResultsSeventeen studies (3,702 observations) were included. Settings were acute medicine, surgery, a care home and the emergency department. Three studies assessed performance of the 4AT in stroke. The overall prevalence of delirium was 24.2% (95% CI 17.8–32.1%; range 10.5–61.9%). The pooled sensitivity was 0.88 (95% CI 0.80–0.93) and the pooled specificity was 0.88 (95% CI 0.82–0.92). Excluding the stroke studies, the pooled sensitivity was 0.86 (95% CI 0.77–0.92) and the pooled specificity was 0.89 (95% CI 0.83–0.93). The methodological quality of studies varied but was moderate to good overall.ConclusionsThe 4AT shows good diagnostic test accuracy for delirium in the 17 available studies. These findings support its use in routine clinical practice in delirium detection.PROSPERO Registration numberCRD42019133702.

KEY POINTS:
The 4AT is a short delirium assessment tool that is widely used internationally in clinical practice and research.This systematic review and meta-analysis of diagnostic accuracy studies of the 4AT included 3,702 observations in 17 studies from nine countries.Studies recruited from a range of settings including the emergency department, and medical, stroke and surgical wards.The 4AT had a pooled sensitivity of 0.88 and pooled specificity of 0.88.The methodological quality of studies varied but was moderate to good overall.

INTRODUCTION:
Delirium is a serious acute neuropsychiatric disorder of consciousness, attention and cognition triggered by general medical conditions, drugs, surgery or a combination of causes. It manifests through acute and fluctuating cognitive, psychomotor and perceptual disturbances which develop over hours to days [1]. Delirium is common in hospitalised older adults, with a recent meta-analysis of 33 studies of medical inpatients finding an overall delirium occurrence of 23% (95% CI 19–26%) [2]. It is also common in surgical patients, in care homes and palliative care settings [3]. Delirium is associated with significant adverse outcomes including functional decline and mortality, and patient and carer distress [4, 5].Detection of delirium at the earliest possible time point is important for several reasons, including prompting the search for acute triggers, gaining access to recommended treatment pathways, in managing delirium-associated risks such as falls, in identifying and treating distress, in providing prognostic information and in communicating the diagnosis to patients and carers. Detection has been recommended in multiple guidelines including the Scottish Intercollegiate Guidelines Network (SIGN) guidelines on delirium [6]. More than 30 delirium assessment tools exist, though these vary considerably in purpose and clinical applicability [7,8]. Categories of tools include: those intended for episodic use at first presentation or at other points when delirium is suspected; regular use (that is, daily or more frequently) in monitoring for new onset delirium in inpatients; ‘ultra-brief’ screening tools; intensive care unit tools; measurement of delirium severity; informant-based; and detailed phenomenological assessment.The 4 ‘A’s Test or 4AT was developed as a short delirium
```

### Paper 3/41 — `P-C4CA1AAA75`
- **paper_id:** `P-C4CA1AAA75`
- **Title:** Outcome of delirium in critically ill patients: systematic review and meta-analysis
- **Authors:** Jorge I F Salluh, Han Wang, Eric B Schneider, Neeraja Nagaraja et al. (2015) · **Venue:** BMJ (Clinical research ed.)
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 754 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Objectives To determine the relation between delirium in critically ill patients and their outcomes in the short term (in the intensive care unit and in hospital) and after discharge from hospital.Design Systematic review and meta-analysis of published studies.Data sources PubMed, Embase, CINAHL, Cochrane Library, and PsychINFO, with no language restrictions, up to 1 January 2015.Eligibility criteria for selection studies Reports were eligible for inclusion if they were prospective observational cohorts or clinical trials of adults in intensive care units who were assessed with a validated delirium screening or rating system, and if the association was measured between delirium and at least one of four clinical endpoints (death during admission, length of stay, duration of mechanical ventilation, and any outcome after hospital discharge). Studies were excluded if they primarily enrolled patients with a neurological disorder or patients admitted to intensive care after cardiac surgery or organ/tissue transplantation, or centered on sedation management or alcohol or substance withdrawal. Data were extracted on characteristics of studies, populations sampled, identification of delirium, and outcomes. Random effects models and meta-regression analyses were used to pool data from individual studies.Results Delirium was identified in 5280 of 16 595 (31.8%) critically ill patients reported in 42 studies. When compared with control patients without delirium, patients with delirium had significantly higher mortality during admission (risk ratio 2.19, 94% confidence interval 1.78 to 2.70; P<0.001) as well as longer durations of mechanical ventilation and lengths of stay in the intensive care unit and in hospital (standard mean differences 1.79 (95% confidence interval 0.31 to 3.27; P<0.001), 1.38 (0.99 to 1.77; P<0.001), and 0.97 (0.61 to 1.33; P<0.001), respectively). Available studies indicated an association between delirium and cognitive impairment after discharge.Conclusions Nearly a third of patients admitted to an intensive care unit develop delirium, and these patients are at increased risk of dying during admission, longer stays in hospital, and cognitive impairment after discharge.

INTRODUCTION:
A high proportion of adults admitted to hospital experience delirium, a pathological alteration in cognition associated with inattention, a fluctuating course, and an underlying systemic illness, metabolic imbalance, or association with a drug (or withdrawal).1 2 Delirium has been linked to adverse short term outcomes, including up to threefold increases hospital mortality and length of stay,3 4 5 which place considerable burdens on caregivers6 7 and healthcare services.8 9 Delirium can also have long term consequences, with studies indicating an association between delirium and a higher likelihood of death,10 functional disability,11 admission to residential care, cognitive impairment,12 and dementia after discharge.13 The risk of delirium is particularly high in selected subsets of hospital patients such as elderly people and those with pre-existing cognitive impairments,14 people with terminal illnesses,15 patients undergoing major surgery,16 and those who are admitted to an intensive care unit.17The identification, prevention, and treatment of delirium are increasingly regarded as major public health priorities.18 Delirium has been described as one of the most common types of organ dysfunction encountered in intensive care, though its prevalence is variable across studies.3 19 Delirium can be overlooked, misdiagnosed, and its significance underestimated by healthcare providers working in intensive care.20 21 Studies evaluating the relation between delirium and mortality have yielded inconsistent results, some reporting a significant association4 22 23 24 and others not.25 26 27Knowledge of the true magnitude of delirium and its associated burdens in critically ill patients would allow clinicians, researchers, and policymakers to allocate much needed resources towards reducing morbidity and mortality associated with delirium. We therefore conducted a systematic review of studies evaluating delirium in intensive care.
```

### Paper 4/41 — `P-DADFF80D73`
- **paper_id:** `P-DADFF80D73`
- **Title:** Prevalence and incidence of ICU delirium and pain: a systematic review and meta-analysis
- **Authors:** Amanda Y Leong, Stefan Edginton, Laurie A Lee, Natalia Jaworska et al. (2025) · **Venue:** Intensive care medicine
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
PURPOSE: We performed a secondary analysis of a prior systematic review and meta-analysis to examine the prevalence and incidence of ICU delirium and pain. METHODS: The original search examined MEDLINE, EMBASE, CINAHL, and the Cochrane Central Register of Controlled trials from inception to May 15, 2023 (PROSPERO ID: CRD42022367715). Articles eligible for the current study derived from those previously reviewed at full text review. Included in the current study were randomised or observational studies among critically ill adults, that reported delirium or pain incidence or prevalence. Proportion data was transformed using the Freeman-Tukey double arcsine method prior to pooling using a random effects meta-analysis model. Joanna Briggs' Institute prevalence checklist was used for risk of bias. RESULTS: From 517 full-text articles, 213 original studies, 226 publications (183,285 patients) were included. The pooled delirium prevalence (173 studies) was 35.7% (95%CI 32.4-39.0%). The most common delirium subtype was hypoactive (16.5%, 95%CI 12.1-21.4%). The pooled delirium incidence (41 studies) was 28.8% (95%CI 23.2-34.8%). The pooled pain prevalence (11 studies) was 43.5% (95%CI 28.6-58.9%). Delirium prevalence but not incidence decreased since 2013 (before: 39.9%, 95%CI 34.7-45.3% vs. after: 32.3%, 95%CI 28.2-36.5%, p = 0.02). Pain prevalence decreased significantly since publication of pain, agitation and delirium guidelines in 2013 (before: 64.6%, 95%CI 41.6-84.6% vs. after: 35.8%, 95%CI 20.5-52.6%, p = 0.046). CONCLUSIONS: Delirium and pain prevalence among adults admitted to ICUs have decreased since publication of pain, agitation and delirium guidelines. However, both remain common, occurring in up to one-half of patients.
```

### Paper 5/41 — `P-E5062090FA`
- **paper_id:** `P-E5062090FA`
- **Title:** The effect of the ABCDE/ABCDEF bundle on delirium, functional outcomes, and quality of life in critically ill patients: A systematic review and meta-analysis
- **Authors:** Kellie Sosnowski, Frances Lin, Wendy Chaboyer, Kristen Ranse et al. (2023) · **Venue:** International journal of nursing studies
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 91 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: The effect of the ABCDEF bundle (Assess, prevent, and manage pain; Both spontaneous awakening and spontaneous breathing trials; Choice of analgesia and sedation; Delirium: assess, prevent, and manage; Early mobility and exercise; and Family engagement and empowerment) on patient outcomes such as delirium is potentially optimised when the bundle is implemented in its entirety. OBJECTIVE: To systematically synthesise the evidence on the effectiveness of the ABCDEF bundle delivered in its entirety on delirium, function, and quality of life in adult intensive care unit patients. DESIGN: Systematic review and meta-analysis. DATA SOURCE: Electronic databases including MEDLINE, CINAHL, PsycINFO, Web of Science, Cochrane Library, Joanna Briggs Institute's Evidence Based Practice, Australian New Zealand Clinical Trials Registry, and Embase were searched from 2000 until December 2021. REVIEW METHODS: Inclusion criteria included (1) adult intensive care unit patients (2) studies that described the ABCDE or ABCDEF bundle in its entirety (3) studies that evaluated delirium, functional outcomes, or quality of life. Studies were excluded if they investigated long-term intensive care unit rehabilitation patients. Two reviewers independently screened records and full text, extracted data, and undertook quality appraisals with discrepancies discussed until consensus was reached. Random effects meta-analyses were conducted for delirium but was not possible for other outcomes. The Grading of Recommendations, Assessment, Development and Evaluation approach was used to assess the certainty of the synthesised findings of the body of evidence. The study protocol was registered on PROSPERO (CRD 42019126407). RESULTS: A total of 18 studies (29,576 patients) were included in the descriptive synthesis. Meta-analysis of six studies (2000 patients) identified decreased delirium incidence following implementation of the ABCDEF bundle when compared with standard practice, (risk ratio = 0.57; CI, 0.36-0.90 p = 0.02) although heterogeneity was high (I2 = 92%). When compared with standard practice, a meta-analysis of five studies (3418 patients) showed the ABCDEF bundle statistically significantly reduced the duration of intensive care unit delirium (mean difference (days) - 1.37, 95% CI -2.61 to -0.13 p = 0.03; I2 96%). Valid functional assessments were included in two studies, and quality of life assessment in one. CONCLUSIONS: Although the evidence on the effect of the ABCDEF bundle delivered in its entirety is limited, positive patient delirium outcomes have been shown in this meta-analysis. As this meta-analysis was based on only 4736 patients in eight studies, further evidence is required to support its use in the adult intensive care unit. REGISTRATION DETAILS: PROSPERO (CRD 42019126407).
```

### Paper 6/41 — `P-312B439B7D`
- **paper_id:** `P-312B439B7D`
- **Title:** Effects of nonpharmacological interventions on sleep improvement and delirium prevention in critically ill patients: A systematic review and meta-analysis
- **Authors:** Jiyeon Kang, Young Shin Cho, Minju Lee, Seonyoung Yun et al. (2023) · **Venue:** Australian critical care : official journal of the Confederation of Australian Critical Care Nurses
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 69 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVE: Sleep disturbance and delirium are common problems experienced by critically ill patients in the intensive care unit (ICU). These interrelated issues increase the length of stay in the ICU but might also negatively affect long-term health outcomes. The objective of this study was to identify the nonpharmacological interventions provided to improve sleep or prevent delirium in ICU patients or both and integrate their effect sizes. REVIEW METHODS: This study was a registered systematic review and meta-analysis. We searched MEDLINE, CINAHL, EMBASE, Web of Science, and Cochrane Library from their inception until December 2021. We included randomised controlled trials and nonrandomised controlled trials-(RCT) that provided nonpharmacological interventions and reported sleep or delirium as outcome variables. Studies not published in English or whose full text was not available were excluded. The quality of the evidence was assessed with version 2 of the Cochrane risk-of-bias tool for RCTs and the Risk Of Bias In Non-randomised Studies of Interventions (ROBINS-I). RESULTS: The systematic review included 118 studies, and the meta-analysis included 100 studies. Overall nonpharmacological interventions had significant effects on subjective sleep quality (standardised mean difference = 0.30, 95% confidence interval [CI] = 0.05 to 0.56), delirium incidence (odds ratio = 0.62, 95% CI = 0.53 to 0.73), and delirium duration (standardised mean difference = -0.68, 95% CI = -0.93 to -0.43). In individual interventions, aromatherapy, music, and massage effectively improved sleep. Exercise, family participation, information giving, cognitive stimulation, bright light therapy, architectural intervention, and bundles/protocols effectively reduced delirium. Light/noise blocking was the only intervention that ensured both sleep improvement and delirium prevention. CONCLUSIONS: Our results suggest nonpharmacological interventions improve sleep and prevent delirium in ICU patients. We recommend that ICU nurses use nonpharmacological interventions that promote person-environment compatibility in their clinical practice. The results of our review can guide nurses in adopting interventions related to sleep and delirium. PROSPERO REFERENCE NUMBER: CRD42021230815.
```

### Paper 7/41 — `P-D0DD502C71`
- **paper_id:** `P-D0DD502C71`
- **Title:** Early mobilisation for prevention and treatment of delirium in critically ill patients: Systematic review and meta-analysis
- **Authors:** Peter Nydahl, Marie-Madlen Jeitziner, Vanessa Vater, Sayantha Sivarajah et al. (2023) · **Venue:** Intensive & critical care nursing
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 64 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVE: Does early mobilisation as standalone or part of a bundle intervention, compared to usual care, prevent and/or shorten delirium in adult patients in Intensive Care Units? BACKGROUND: Early mobilisation is recommended for the prevention and treatment of delirium in critically ill patients, but the evidence remains inconclusive. METHOD: Systematic literature search in Pubmed, CINAHL, PEDRo, Cochrane from inception to March 2022, and hand search in previous meta-analysis. Included were randomized trials or quality-improvement projects. meta-analysis was performed for Odds Ratios or mean differences including 95% Confidence Intervals for presence/duration of delirium. Risk of bias was assessed by using Joanna Briggs Quality criteria. meta-regression was performed to analyse heterogeneity. RESULTS: The search led to 13 studies of low-moderate risk of bias including 2,164 patients. Early mobilisation reduced the risk of delirium by 47 % (13 studies, 2,164 patients, low to moderate risk of bias: Odds Ratio 0.53 (95 % Confidence Interval 0.34 till 0.83, p = 0.01), with significant heterogeneity (I2 = 78 %, p < 0.001). Early mobilisation also reduced the duration of delirium by 1.8 days (3 studies, 296 patients, low-moderate risk of bias: Mean difference -1.78 days (95 % Confidence Interval -2.73 till -0.83 days, p < 0.001), heterogeneity 0 % (p = 0.41). Other analyses such as low risk of bias studies, randomised trials, studies published ≥ 2017, high intensity, and mobilisation as stand-alone intervention showed no significant results, with conflicting certainty of evidence and high heterogeneity. meta-regression could not explain heterogeneity. CONCLUSION: There is an uncertain effect of mobilisation on delirium. Provision of early mobilisation to critical ill patients might prevent delirium. There is a possible effect of early mobilisation to shorten the duration of delirium. Due to the heterogeneity in the findings, further research to define the best method and dosage of early rehabilitation is required.
```

### Paper 8/41 — `P-30BE9570AE`
- **paper_id:** `P-30BE9570AE`
- **Title:** Association of Delirium With Long-term Cognitive Decline: A Meta-analysis
- **Authors:** Terry E. Goldberg, Chen Chen, Yuanjia Wang, Eunice Jung et al. (2020) · **Venue:** JAMA Neurology
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 735 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance: Delirium is associated with increased hospital costs, health care complications, and increased mortality. Long-term consequences of delirium on cognition have not been synthesized and quantified via meta-analysis. Objective: To determine if an episode of delirium was an independent risk factor for long-term cognitive decline, and if it was, whether it was causative or an epiphenomenon in already compromised individuals. Data Sources: A systematic search in PubMed, Cochrane, and Embase was conducted from January 1, 1965, to December 31, 2018. A systematic review guided by Preferred Reporting Items for Systematic Reviews and Meta-analyses was conducted. Search terms included delirium AND postoperative cognitive dysfunction; delirium and cognitive decline; delirium AND dementia; and delirium AND memory. Study Selection: Inclusion criteria for studies included contrast between groups with delirium and without delirium; an objective continuous or binary measure of cognitive outcome; a final time point of 3 or more months after the delirium episode. The electronic search was conducted according to established methodologies and was executed on October 17, 2018. Data Extraction and Synthesis: Three authors extracted data on individual characteristics, study design, and outcome, followed by a second independent check on outcome measures. Effect sizes were calculated as Hedges g. If necessary, binary outcomes were also converted to g. Only a single effect size was calculated for each study. Main Outcomes and Measures: The planned main outcome was magnitude of cognitive decline in Hedges g effect size in delirium groups when contrasted with groups that did not experience delirium. Results: Of 1583 articles, data subjected from the 24 studies (including 3562 patients who experienced delirium and 6987 controls who did not) were included in a random-effects meta-analysis for pooled effect estimates and random-effects meta-regressions to identify sources of study variance. One study was excluded as an outlier. There was a significant association between delirium and long-term cognitive decline, as the estimated effect size (Hedges g) for 23 studies was 0.45 (95% CI, 0.34-0.57; P < .001). In all studies, the group that experienced delirium had worse cognition at the final time point. The I2 measure of between-study variability in g was 0.81. A multivariable meta-regression suggested that duration of follow-up (longer with larger gs), number of covariates controlled (greater numbers were associated with smaller gs), and baseline cognitive matching (matching was associated with larger gs) were significant sources of variance. More specialized subgroup and meta-regressions were consistent with predictions that suggested that delirium may be a causative factor in cognitive decline. Conclusions and Relevance: In this meta-analysis, delirium was significantly associated with long-term cognitive decline in both surgical and nonsurgical patients.
```

### Paper 9/41 — `P-C9D5FB42C2`
- **paper_id:** `P-C9D5FB42C2`
- **Title:** How We Prevent and Treat Delirium in the ICU
- **Authors:** Jessica A Palakshappa, Catherine L Hough (2021) · **Venue:** Chest
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 48 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Delirium is a serious and complex problem facing critically ill patients, their families, and the health care system. When delirium develops, it is associated with prolonged hospital stays, increased costs, and long-term cognitive impairment in many patients. This article uses a clinical case to discuss our approach to delirium prevention and treatment in the ICU. We believe that an effective strategy to combat delirium requires implementation and adherence to a pain and sedation protocol as part of bundled care, use of a validated tool to detect delirium when present, and a focus on nonpharmacologic care strategies, including reorientation, early mobility, and incorporating family into care when possible. At present, the evidence does not support the routine administration of medications to prevent or treat delirium. A pharmacologic approach may be needed for agitated delirium, and we discuss our evaluation of the evidence for and against particular medications. Although delirium can be a distressing problem, there is evidence that it can be addressed through careful attention to prevention, detection, and minimizing the long-term impact on patients and their families.
```

### Paper 10/41 — `P-244368A454`
- **paper_id:** `P-244368A454`
- **Title:** Delirium-related distress in the ICU: A qualitative meta-synthesis of patient and family perspectives and experiences
- **Authors:** Leanne M Boehm, Abigail C Jones, Abeer A Selim, Claudia Virdun et al. (2021) · **Venue:** International journal of nursing studies
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `systematic_review` | **Citations:** 87 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Better understanding of patient and family member experiences of delirium and related distress during critical care is required to inform the development of targeted nonpharmacologic interventions. OBJECTIVE: To examine and synthesize qualitative data on patient and family member delirium experiences and relieving factors in the Intensive Care Unit (ICU). DESIGN: We conducted a systematic review and qualitative meta-synthesis. Eligible studies contained adult patient or family quotes about delirium during critical care, published in English in a peer-reviewed journal since 1980. Data sources included PubMed, Embase, CINAHL, PsycINFO, Web of Science, Cochrane and Clinicaltrials.gov. METHODS: Systematic searches yielded 3238 identified articles, of which 14 reporting 13 studies were included. Two reviewers independently extracted data into a Microsoft Excel spreadsheet. Qualitative meta-synthesis was performed through line-by-line coding of relevant quotes, organization of codes into descriptive themes, and development of analytical themes. Five patients/family members with experience of ICU delirium contributed to the thematic analysis. RESULTS: Qualitative meta-synthesis resulted in four major themes and two sub-themes. Key new patient and family-centric insights regarding delirium-related distress in the ICU included articulation of the distinct emotions experienced during and after delirium (for patients, predominantly fear, anger and shame); its 'whole-person' nature; and the value that patients and family members placed on clinicians' compassion, communication, and connectedness. CONCLUSIONS: Distinct difficult emotions and other forms of distress are experienced by patients and families during ICU delirium, during which patients and families highly value human kindness and empathy. Future studies should further explore and address the many facets of delirium-related distress during critical care using these insights and include patient-reported measures of the predominant difficult emotions.
```

### Paper 11/41 — `P-D6EB767B71`
- **paper_id:** `P-D6EB767B71`
- **Title:** Delirium Reduction via Scripted Family Voice Recordings in Critically Ill Patients Receiving Mechanical Ventilation
- **Authors:** Cindy L Munro, Zhan Liang, Maya N Elias, Ming Ji et al. (2025) · **Venue:** American journal of critical care : an official publication, American Association of Critical-Care Nurses
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `rct` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Delirium affects many critically ill patients receiving mechanical ventilation and is an independent predictor of death, length of stay, cost of care, and acquired dementia. More evidence is needed for nonpharmacological interventions that reduce delirium in patients receiving mechanical ventilation in intensive care units (ICUs). OBJECTIVES: A structured intervention, Family Automated Voice Recording (FAVoR), used recorded voices of family members to provide patients receiving mechanical ventilation with hourly reorientation to the ICU environment during daytime hours. The primary aim was to compare the effect of the FAVoR intervention vs usual care on delirium in adults receiving mechanical ventilation in the ICU. METHODS: This prospective, 2-arm, blinded randomized controlled trial included 178 adults receiving mechanical ventilation in 9 ICUs at 2 large hospitals in south Florida. Delirium was measured with the Confusion Assessment Method for the ICU, administered by study personnel twice daily for 7 days or until ICU discharge. Data analyses included descriptive statistics, χ2 tests, and multivariable modeling analysis following the intent-to-treat principle. RESULTS: Clinical characteristics and demographics were similar between groups. Patients in the FAVoR group (n = 89) had more delirium-free days than did those in the usual-care group (n = 89) (P < .001). Response to the intervention was dose dependent; more doses of intervention were associated with less delirium (P < .001). CONCLUSIONS: The FAVoR intervention is a nonpharmacological, low-resource-using intervention to reorient ICU patients receiving mechanical ventilation. In this trial, FAVoR was effective in preventing delirium among these patients. ClinicalTrials.gov identifier: NCT03128671.
```

### Paper 12/41 — `P-DADF3D8C11`
- **paper_id:** `P-DADF3D8C11`
- **Title:** Geriatric syndromes: clinical, research, and policy implications of a core geriatric concept
- **Authors:** Sharon K Inouye, Stephanie Studenski, Mary E Tinetti, George A Kuchel (2007) · **Venue:** Journal of the American Geriatrics Society
- **Relevance (Agent 2.5):** `background_conceptual` (64.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1201 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Geriatricians have embraced the term "geriatric syndrome," using it extensively to highlight the unique features of common health conditions in older people. Geriatric syndromes, such as delirium, falls, incontinence, and frailty, are highly prevalent, multifactorial, and associated with substantial morbidity and poor outcomes. Nevertheless, this central geriatric concept has remained poorly defined. This article reviews criteria for defining geriatric syndromes and proposes a balanced approach of developing preliminary criteria based on peer-reviewed evidence. Based on a review of the literature, four shared risk factors-older age, baseline cognitive impairment, baseline functional impairment, and impaired mobility-were identified across five common geriatric syndromes (pressure ulcers, incontinence, falls, functional decline, and delirium). Understanding basic mechanisms involved in geriatric syndromes will be critical to advancing research and developing targeted therapeutic options, although given the complexity of these multifactorial conditions, attempts to define relevant mechanisms will need to incorporate more-complex models, including a focus on synergistic interactions between different risk factors. Finally, major barriers have been identified in translating research advances, such as preventive strategies of proven effectiveness for delirium and falls, into clinical practice and policy initiatives. National strategic initiatives are required to overcome barriers and to achieve clinical, research, and policy advances that will improve quality of life for older persons.
```

### Paper 13/41 — `P-9ACA0F51E7`
- **paper_id:** `P-9ACA0F51E7`
- **Title:** Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)
- **Authors:** Radden, Jennifer (2019) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — SEP philosophy entry directly discussing Delirium)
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

### Paper 14/41 — `P-85F0168656`
- **paper_id:** `P-85F0168656`
- **Title:** Consciousness (Stanford Encyclopedia of Philosophy)
- **Authors:** Van Gulick, Robert (2004) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — SEP philosophy entry directly discussing Delirium)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
1. History of the issue 

Questions about the nature of conscious awareness have likely been
asked for as long as there have been humans. Neolithic burial practices
appear to express spiritual beliefs and provide early evidence for at
least minimally reflective thought about the nature of human
consciousness (Pearson 1999, Clark and Riel-Salvatore 2001).
Preliterate cultures have similarly been found invariably to embrace
some form of spiritual or at least animist view that indicates a degree
of reflection about the nature of conscious awareness.

Nonetheless, some have argued that consciousness as we know it today
is a relatively recent historical development that arose sometime after
the Homeric era (Jaynes 1974). According to this view, earlier humans
including those who fought the Trojan War did not experience themselves
as unified internal subjects of their thoughts and actions, at least
not in the ways we do today. Others have claimed that even during the
classical period, there was no word of ancient Greek that corresponds
to “consciousness” (Wilkes 1984, 1988, 1995). Though the
ancients had much to say about mental matters, it is less clear whether
they had any specific concepts or concerns for what we now think of as 
consciousness.

Although the words “conscious” and
“conscience” are used quite differently today, it is likely
that the Reformation emphasis on the latter as an inner source of truth
played some role in the inward turn so characteristic of the modern
reflective view of self. The Hamlet who walked the stage in 1600
already saw his world and self with profoundly modern eyes.

By the beginning of the early modern era in the seventeenth century,
consciousness had come full center in thinking about the mind. Indeed
from the mid-17th through the late 19th century, consciousness was
widely regarded as essential or definitive of the mental. René
Descartes defined the very notion of thought ( pensée ) in terms of
reflexive consciousness or self-awareness. In the Principles of
Philosophy (1640) he wrote,

By the word ‘thought’
(‘ pensée ’) I understand all that of which we are
conscious as operating in us.

Later, toward the end of the 17th century, John Locke offered a
similar if slightly more qualified claim in An Essay on Human
Understanding (1688),

I do not say there is no soul in man because he is not
sensible of it in his sleep. But I do say he can not think at any time,
waking or sleeping, without being sensible of it. Our being sensible of
it is not necessary to anything but our thoughts, and to them it is and
to them it always will be necessary.

Locke explicitly forswore making any hypothesis about the
substantial basis of consciousness and its relation to matter, but he
clearly regarded it as essential to thought as well as to personal
identity.

Locke's contemporary G.W. Leibniz, drawing possible inspiration from
his mathematical work on differentiation and integration, offered a
theory of mind in the Discourse on Metaphysics (1686) that
allowed for infinitely many degrees of consciousness and perhaps even
for some thoughts that were unconscious, the so called “petites
perceptions”. Leibniz was the first to distinguish explicitly
between perception and apperception, i.e., roughly between awareness
and self-awareness. In the Monadology (1720) he also offered
his famous analogy of the mill to express his belief that consciousness
could not arise from mere matter. He asked his reader to imagine
someone walking through an expanded brain as one would walk through a
mill and observing all its mechanical operations, which for Leibniz
exhausted its physical nature. Nowhere, he asserts, would such an
observer see any conscious thoughts.

Despite Leibniz's recognition of the possibility of unconscious
thought, for most of the next two centuries the domains of thought and
consciousness were regarded as more or less the same. Associationist
psychology, whether pursued by Locke or later in the eighteenth century
by David Hume (1739) or in the nineteenth by James Mill (1829), aimed
to discover the principles by which conscious thoughts or ideas
interacted or affected each other. James Mill's son, John Stuart Mi
```

### Paper 15/41 — `P-1D579EC8BC`
- **paper_id:** `P-1D579EC8BC`
- **Title:** Delirium
- **Authors:** Jo Ellen Wilson, Matthew F. Mart, Colm M. Cunningham, Yahya Shehabi et al. (2020) · **Venue:** Nature Reviews Disease Primers
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 1634 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Delirium, a condition characterized by an acute change in attention, awareness and cognition, is caused by a medical condition that cannot be better explained by a pre-existing neurocognitive disorder. Multiple predisposing factors (for example, pre-existing cognitive impairment) and precipitating factors (for example, urinary tract infection) for delirium have been described, with most patients having both types. Because multiple factors are implicated in the aetiology of delirium, there are likely several neurobiological processes contributing to delirium pathogenesis, including neuroinflammation, brain vascular dysfunction, altered brain metabolism, neurotransmitter imbalance and impaired neuronal network connectivity. The Diagnostic and Statistical Manual of Mental Disorders, 5th edition (DSM-5) is the most commonly used diagnostic system upon which a reference standard diagnosis is made, although many other delirium screening tools have been developed owing to the impracticality of using DSM-5 in many settings. Pharmacological treatments for delirium (such as antipsychotic drugs) are not effective, reflecting substantial gaps in our understanding of pathophysiology. Currently, the best management strategies are multidomain interventions that focus on treating precipitating conditions, medication review, managing distress, mitigating complications, and maintaining engagement to environmental issues. Effective implementation of delirium detection, treatment and prevention strategies remains a major challenge for healthcare organizations globally.

INTRODUCTION:
The term ‘delirium’ is derived from the Latin word delirare, meaning ‘to go out of the furrow’, that is, to deviate from a straight line, to be deranged1. Delirium is a severe neuropsychiatric syndrome that is characterized by acute onset of deficits in attention and other aspects of cognition. Patients also often have altered arousal, from reduced responsiveness at the level of near-coma to hypervigilance and severe agitation. They may also experience highly distressing symptoms of psychosis, including delusions and hallucinations, and altered mood. The features of delirium tend to fluctuate in presence and severity. Delirium is associated with considerable distress in patients and caregivers2.Delirium is triggered by multiple potential causes, including acute medical illness, drug use or withdrawal, trauma or surgery. Most causes originate outside of the brain, but delirium with primary neurological causes, such as stroke, is also recognized. Delirium is variable in duration, with most episodes lasting a few days but with episodes persisting for weeks or months in up to 20% of individuals3–5. The term ‘subsyndromal delirium’ has been used to describe patients who have some delirium features but do not fulfill all criteria for a delirium diagnosis6,7.Historically, various terms have been used to refer to an acute, global disturbance in mental functioning occurring in the context of medical illness, including encephalopathy, acute brain failure, acute confusional state and organic brain syndrome. The lack of consistent terminology has negatively affected research, with an almost complete segregation of the literature on delirium from that on encephalopathy8, despite the manifest overlap in the clinical features of the two syndromes. In addition, clinical communication and coding is adversely affected, with a lack of formal labelling of delirium leading to massive under-representation in hospital discharge data9. These issues prompted a consensus statement on nomenclature from an interdisciplinary group which has been endorsed by ten major professional societies and might help to remove some obstacles to research and clinical care in these inter-related states8. The statement advocates using only two terms: delirium and acute encephalopathy. Delirium is defined as the clinical state characterized by a combination of features defined by standard diagnostic systems, such as the Diagnostic and Statistical Manual of Mental Disorders, 5th edition (DSM-5)4. Acute encephalopathy is not a clinical syndrome; rather it is defined as a rapidly developing (usually w
```

### Paper 16/41 — `P-7A6B295DC2`
- **paper_id:** `P-7A6B295DC2`
- **Title:** The inter-relationship between delirium and dementia: the importance of delirium prevention
- **Authors:** Tamara G. Fong, Sharon K. Inouye (2022) · **Venue:** Nature Reviews Neurology
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with dementia)
- **Discipline Hint:** `neuroscience` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 497 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Delirium and dementia are two frequent causes of cognitive impairment among older adults and have a distinct, complex and interconnected relationship. Delirium is an acute confusional state characterized by inattention, cognitive dysfunction and an altered level of consciousness, whereas dementia is an insidious, chronic and progressive loss of a previously acquired cognitive ability. People with dementia have a higher risk of developing delirium than the general population, and the occurrence of delirium is an independent risk factor for subsequent development of dementia. Furthermore, delirium in individuals with dementia can accelerate the trajectory of the underlying cognitive decline. Delirium prevention strategies can reduce the incidence of delirium and associated adverse outcomes, including falls and functional decline. Therefore, delirium might represent a modifiable risk factor for dementia, and interventions that prevent or minimize delirium might also reduce or prevent long-term cognitive impairment. Additionally, understanding the pathophysiology of delirium and the connection between delirium and dementia might ultimately lead to additional treatments for both conditions. In this Review, we explore mechanisms that might be common to both delirium and dementia by reviewing evidence on shared biomarkers, and we discuss the importance of delirium recognition and prevention in people with dementia.

INTRODUCTION:
Cognitive impairment is frequent among older adults, with delirium and dementia being two of the most common causes. Delirium refers to a disturbance in attention and awareness that is acute in onset and represents a change from baseline cognitive function1. At least one additional cognitive disturbance is required for diagnosis, for example, disturbance of memory, orientation, language, visuospatial ability or perception; fluctuations in mental status throughout the day are also present. For a diagnosis of delirium, these disturbances cannot be better explained by another neurocognitive disorder and there must be evidence that the disturbances are a consequence of a medical condition, substance intoxication or withdrawal, a toxin, or multiple aetiologies. Often precipitated by illness or hospitalization in older adults, delirium is associated with poor short-term and long-term outcomes, including prolonged length of hospital stay, institutionalization, functional and cognitive decline, and death2. In the United States, more than 2.6 million adults aged 65 years and older develop delirium each year3. The health-care costs associated with delirium are estimated at more than US$ 164 billion per year in the United States4 and over US$ 182 billion per year in 18 European countries combined5,6.Dementia refers to a progressive loss of a previously acquired cognitive skill and can be used as an umbrella term for many types of progressive cognitive decline. Alzheimer disease (AD), which presents as a progressive loss of cognitive ability, often memory, but including language, orientation and the ability to perform daily tasks, is the most common form of dementia7. An estimated 50 million people have dementia worldwide and this figure is projected to triple by 2050 (ref.8). Associated costs are also expected to rise from the estimated US$ 1 trillion globally in 2018 to US$ 2 trillion by 2030 (ref.8).Despite the global impact of delirium and dementia, treatment options for these common conditions are limited. For example, although symptomatic treatments for dementia are available, the benefit of these strategies has been modest for most patients9. Much effort has been devoted to finding disease-modifying drugs for dementia, but until 2021 no new dementia treatments had been approved by the FDA since 2003 (ref.10). For delirium, pharmacological treatment strategies, including haloperidol, second-generation antipsychotics11, melatonin12 or cholinesterase inhibitors13, have been tested but were not found to be effective either for prevention or treatment. Current practice guidelines reflect the consensus that drugs should not be used as a treatment for delirium2, with the exception of antipsychotic medicati
```

### Paper 17/41 — `P-5B9899B380`
- **paper_id:** `P-5B9899B380`
- **Title:** Phenomenology of a Biographical Disruption: Delirium in the Critically Ill Patient
- **Authors:** Alfonso Canabal Berlanga, Claudia Alvargonzález Riera, Beatriz Abad Santamaría, Emilia Rosas Carvajal (2026) · **Venue:** Journal of Evaluation in Clinical Practice
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
RATIONALE: Delirium in the Intensive Care Unit (ICU) is an acute neurocognitive syndrome affecting up to 80% of patients on mechanical ventilation. While traditionally defined by biomedical criteria (DSM-5), these metrics often overlook the profound ontological rupture and subjective alienation experienced by the patient. AIMS AND OBJECTIVES: This study aims to integrate clinical evidence with phenomenological reflection to evaluate how delirium alters patient identity and to define the resulting ethical responsibilities for the clinical team. METHOD: An interdisciplinary conceptual analysis was conducted, merging pathophysiological data and clinical meta-analyses with philosophical frameworks, including the phenomenology of perception, narrative identity and the ethics of vulnerability. RESULTS: Delirium suspends the 'intentional arc', leading to a collapse of the lived world, fragmented temporality and distorted otherness. Subphenotypes like hypoactive delirium often result in 'epistemic injustice' by silencing the patient's subjective testimony. Post-Intensive Care Syndrome (PICS) is identified as a 'biographical disruption' and a wound to selfhood. CONCLUSION: Clinical evaluation must transcend pathophysiology to include 'narrative competence', enabling the reconstruction of the patient's fractured history. Bioethics should shift from abstract rational autonomy toward a model of 'relational autonomy' grounded in vulnerability.
```

### Paper 18/41 — `P-21B31243B4`
- **paper_id:** `P-21B31243B4`
- **Title:** ABCDE and ABCDEF care bundles: A systematic review of the implementation process in intensive care units
- **Authors:** Fabio da Silva Moraes, Lívia Luize Marengo, Mariana Del Grossi Moura, Cristiane de Cássia Bergamaschi et al. (2022) · **Venue:** Medicine
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (4 mentions))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `meta_analysis` | **Citations:** 40 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: The ABCDE (Awakening and Breathing Coordination of daily sedation and ventilator removal trials, Delirium monitoring and management, and Early mobility and exercise) and ABCDEF (Assessment, prevent and manage pain, Both spontaneous awakening and spontaneous breathing trials, Choice of analgesia and sedation, assess, prevent and manage Delirium, Early mobility and exercise, Family engagement) care bundles consist of small sets of evidence-based interventions and are part of the science behind Intensive Care Unit (ICU) liberation. This review sought to analyse the process of implementation of ABCDE and ABCDEF care bundles in ICUs, identifying barriers, facilitators and changes in perception and attitudes of healthcare professionals; and to estimate care bundle effectiveness and safety. METHODS: We selected qualitative and quantitative studies addressing the implementation of ABCDE and ABCDEF bundles in the ICU, identified on MEDLINE, Embase, CINAHL, The Cochrane Library, Web of Science, Epistemonikos, PsycINFO, Virtual Health Library and Open Grey, without restriction on language or date of publication, up to June 2018. The outcomes measured were ICU and hospital length of stay; mechanical ventilation time; incidence and prevalence of delirium or coma; level of agitation and sedation; early mobilization; mortality in ICU and hospital; change in perception, attitude or behaviour of the stakeholders; and change in knowledge of health professionals. Two reviewers independently selected the studies, performed data extraction, and assessed risk of bias and methodological quality. A meta-analysis of random effects was performed. RESULTS: Twenty studies were included, 13 of which had a predominantly qualitative and 7 a quantitative design (31,604 participants). The implementation strategies were categorized according to the taxonomy developed by the Cochrane Effective Practice and Organization of Care Group and eighty strategies were identified. The meta-analysis results showed that implementation of the bundles may reduce length of ICU stay, mechanical ventilation time, delirium, ICU and hospital mortality, and promoted early mobilization in critically-ill patients. CONCLUSIONS: : This study can contribute to the planning and execution of the implementation process of ABCDE and ABCDEF care bundles in ICUs. However, the effectiveness and safety of these bundles need to be corroborated by further studies with greater methodological rigor. PROTOCOL REGISTRATION: PROSPERO CRD42019121307.
```

### Paper 19/41 — `P-F3E2F8CFB7`
- **paper_id:** `P-F3E2F8CFB7`
- **Title:** A mobile app for delirium screening
- **Authors:** Brett Armstrong, Daniel Habtemariam, Erica Husser, Douglas L Leslie et al. (2021) · **Venue:** JAMIA open
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `epidemiology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `epidemiological_cohort` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVE: The objective of this study is to describe the algorithm and technical implementation of a mobile app that uses adaptive testing to assess an efficient mobile app for the diagnosis of delirium. MATERIALS AND METHODS: The app was used as part of a NIH-funded project to assess the feasibility, effectiveness, administration time, and costs of the 2-step delirium identification protocol when performed by physicians and nurses, and certified nursing assistants (CNA). The cohort included 535 hospitalized patients aged 79.7 (SD = 6.6) years enrolled at 2 different sites. Each patient was assessed on 2 consecutive days by the research associate who performed the reference delirium assessment. Thereafter, physicians, nurses, and CNAs performed adaptive delirium assessments using the app. Qualitative data to assess the experience of administering the 2-step protocol, and the app usability were also collected and analyzed from 50 physicians, 189 nurses, and 83 CNAs. We used extensible hypertext markup language (XHTML) and JavaScript to develop the app for the iOS-based iPad. The App was linked to Research Electronic Data Capture (REDCap), a relational database system, via a REDCap application programming interface (API) that sent and received data from/to the app. The data from REDCap were sent to the Statistical Analysis System for statistical analysis. RESULTS: The app graphical interface was successfully implemented by XHTML and JavaScript. The API facilitated the instant updating and retrieval of delirium status data between REDCap and the app. Clinicians performed 881 delirium assessments using the app for 535 patients. The transmission of data between the app and the REDCap system showed no errors. Qualitative data indicated that the users were enthusiastic about using the app with no negative comments, 82% positive comments, and 18% suggestions of improvement. Delirium administration time for the 2-step protocol showed similar total time between nurses and physicians (103.9 vs 106.5 seconds). Weekly enrollment reports of the app data were generated for study tracking purposes, and the data are being used for statistical analyses for publications. DISCUSSION: The app developed using iOS could be easily converted to other operating systems such as Android and could be linked to other relational databases beside REDCap, such as electronic health records to facilitate better data retrieval and updating of patient's delirium status. CONCLUSION: Our app operationalizes an adaptive 2-step delirium screening protocol. Its algorithm and cross-plat formed code of XHTML and JavaScript can be easily exported to other operating systems and hardware platforms, thus enabling wider use of the efficient delirium screening protocol that we have developed. The app is currently implemented as a research tool, but with adaptation could be implemented in the clinical setting to facilitate widespread delirium screening in hospitalized older adults.
```

### Paper 20/41 — `P-F7BEF4B831`
- **paper_id:** `P-F7BEF4B831`
- **Title:** Delirium in older hospitalized patients-signs and actions: a retrospective patient record review
- **Authors:** Yvonne A Johansson, Ingrid Bergh, Iréne Ericsson, Elisabeth Kenne Sarenmalm (2018) · **Venue:** BMC geriatrics
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 33 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Delirium is common in older hospitalized patients, and is associated with negative consequences for the patients, next of kin, healthcare professionals and healthcare costs. It is important to understand its clinical features, as almost 40% of all cases in hospitals may be preventable. Yet, delirium in hospitalized patients is often unrecognized and untreated. Few studies describe thoroughly how delirium manifests itself in older hospitalized patients and what actions healthcare professionals take in relation to these signs. Therefore, the aim of this study was to describe signs of delirium in older hospitalized patients and action taken by healthcare professionals, as reported in patient records. METHODS: Patient records from patients aged ≥65 (n = 286) were retrospectively reviewed for signs of delirium, which was found in 78 patient records (27%). Additionally, these records were reviewed for action taken by healthcare professionals in relation to the patients' signs of delirium. The identified text was analyzed with qualitative content analysis in two steps. RESULTS: Healthcare professionals responded only in part to older hospitalized patients' needs of care in relation to their signs of delirium. The patients displayed various signs of delirium that led to a reduced ability to participate in their own care and to keep themselves free from harm. Healthcare professionals met these signs with a variation of actions and the care was adapted, deficient and beyond the usual care. A systematic and holistic perspective in the care of older hospitalized patients with signs of delirium was missing. CONCLUSION: Improved knowledge about delirium in hospitals is needed in order to reduce human suffering, healthcare utilization and costs. It is important to enable older hospitalized patients with signs of delirium to participate in their own care and to protect them from harm. Delirium has to be seen as a preventable adverse event in all hospitals units. To improve the prevention and management of older hospitalized patients with signs of delirium, person-centered care and patient safety may be important issues.
```

### Paper 21/41 — `P-C0DBA0EE9C`
- **paper_id:** `P-C0DBA0EE9C`
- **Title:** Lived experience of the intensive care unit for patients who experienced delirium
- **Authors:** Karen Whitehorne, Alice Gaudine, Robert Meadus, Shirley Solberg (2015) · **Venue:** American journal of critical care : an official publication, American Association of Critical-Care Nurses
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Delirium is a common occurrence for patients in the intensive care unit and can have a profound and lasting impact on them. Few studies describe the experience of intensive care patients who have had delirium. OBJECTIVE: To understand the lived experience of intensive care for critically ill patients who experienced delirium. METHODS: The study participants consisted of 7 men and 3 women, 46 to 70 years old, who had delirium according to the Confusion Assessment Method for the Intensive Care Unit. The van Manen method of hermeneutic phenomenology was used, and data collection entailed audio recorded semistructured interviews. RESULTS: Four themes were detected: "I can't remember," "Wanting to make a connection," "Trying to get it straight," and "Fear and safety concerns." CONCLUSION: Nurses working in intensive care units need to assess patients for delirium, assess the mental status of patients who have delirium, and help patients and patients' families learn about and deal with the psychological effects of the intensive care unit experience.
```

### Paper 22/41 — `P-B15647CAD8`
- **paper_id:** `P-B15647CAD8`
- **Title:** Delirium and confusion in the 19th century: a conceptual history
- **Authors:** Berrios GE (1981) · **Venue:** The British journal of psychiatry : the journal of mental science
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Delirium remained a stable psychiatric category until the early 19th century when it underwent aetiological and phenomenological redefinition, precipitating the transformation of the functional insanities into psychoses. Confusion, introduced by French workers during the second half of the century, referred to a syndrome wider than (but including) delirium. It emphasized chaotic thinking and cognitive failure. The notion of clouding of consciousness (and temporo-spatial disorientation) established a common denominator for the two concepts, while Chaslin and Bonhoeffer redefined confusion and delirium as the stereotyped manifestations of acute brain failure.
```

### Paper 23/41 — `P-65EDC02837`
- **paper_id:** `P-65EDC02837`
- **Title:** A brief review of the history of delirium as a mental disorder
- **Authors:** Adamis D, Treloar A, Martin FC, Macdonald AJ (2007) · **Venue:** History of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 175 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
We review the most important concepts about delirium, from ancient times until the twentieth century. We also focus on the question of how these concepts have dealt with the particular problems posed by prognosis and outcome. Althought different terms have been used, a robust description of delirium has existed since antiquity--at some times as a symptom and at others as a syndrome. It is clear that, throughout the millennia, delirium has been--and still is--a highly lethal syndrome; a poor mental outcome for survivors was often noted. Not until the twentieth century was it thought that delirium was marked by a full recovery among survivors, and this was probably due to the desire for a clear distinction from dementia.
```

### Paper 24/41 — `P-257600E89C`
- **paper_id:** `P-257600E89C`
- **Title:** Definitions of delirium/wakeful impaired consciousness versus madness, and the concept of ‘disease’
- **Authors:** Andrés D. Pelavski (2025) · **Venue:** Cambridge University Press eBooks
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that delirium is a cluster of symptoms that appears in many conditions and should not be equated with mental illness. Challenges classicists who read every ancient account of cognitive impairment as madness, and says ancient theories of disease shaped how such states were described.
```

### Paper 25/41 — `P-D72CA7D232`
- **paper_id:** `P-D72CA7D232`
- **Title:** Updated nomenclature of delirium and acute encephalopathy: statement of ten Societies
- **Authors:** Slooter AJC, Otte WM, Devlin JW, Arora RC et al. (2020) · **Venue:** Intensive care medicine
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `clinical_guideline` | **Citations:** 416 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Shows that delirium and encephalopathy literatures rarely cite each other: 98.77% of citations were between papers using the same term. Recommends 'acute encephalopathy' for the brain process and 'delirium' for one of its clinical expressions. Only the first three authors were confirmed.
```

### Paper 26/41 — `P-9EFF796698`
- **paper_id:** `P-9EFF796698`
- **Title:** An Interdisciplinary Reappraisal of Delirium and Proposed Subtypes
- **Authors:** Oldham MA, Slooter AJC, Ely EW, Crone C et al. (2023) · **Venue:** Journal of the Academy of Consultation-Liaison Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
An interdisciplinary plenary session entitled "Rethinking and Rehashing Delirium" was held during the 2021 Annual Meeting of the Academy of Consultation-Liaison Psychiatry to facilitate dialog on the prevalent approach to delirium. Panel members included a psychiatrist, neurointensivist, and critical care specialist, and attendee comments were solicited with the goal of developing a statement. Discussion was focused on a reappraisal of delirium and, in particular, its disparate terminology and history in relation to acute encephalopathy. The authors endorse a recent joint position statement that describes acute encephalopathy as a rapidly evolving (<4 weeks) pathobiological brain process that presents as subsyndromal delirium, delirium, or coma and suggest the following points of refinement: (1) to suggest that "delirium disorder" describe the diagnostic construct including its syndrome, precipitant(s), and unique pathophysiology; (2) to restrict the term "delirium" to describing the clinical syndrome encountered at the bedside; (3) to clarify that the disfavored term "altered mental status" may occasionally be an appropriate preliminary designation where the diagnosis cannot yet be specified further; and (4) to provide rationale for rejecting the terms acute brain injury, failure, or dysfunction. The final common pathway of delirium appears to involve higher-level brain networ
```

### Paper 27/41 — `P-ECB36E4900`
- **paper_id:** `P-ECB36E4900`
- **Title:** Delirium Management: Anything's Possible
- **Authors:** Eeles E, England R, Teodorczuk A, Pandy S et al. (2020) · **Venue:** Canadian journal on aging = La revue canadienne du vieillissement
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Le délirium est un problème de santé majeur aux conséquences potentiellement graves. Malheureusement, la prise en charge de ce trouble est souvent sous-optimale. Nous considérons que les lacunes dans les soins offerts aux patients avec délirium sont liées aux particularités de cette condition, qui affecte la perception du « soi » de la personne qui en souffre. Cette atteinte entraîne un comportement hors de contrôle chez la personne avec délirium et l'expose à une déshumanisation mécaniste. Une solution consisterait à favoriser une vision élargie du « soi », inspirée de la philosophie et des sciences cognitives récentes, afin d'aider les cliniciens dans la compréhension du comportement pathologique en tant que manifestation de la perturbation de la pensée. Une approche centrée sur l'éthique des soins, intégrant un nouveau cadre pour la relation patient-soignant, est proposée. Considérées dans leur ensemble, les propositions novatrices émises pourraient faciliter l'élaboration d'un cadre de pratiques et de relations plus attentionnées et plus efficaces pour le traitement du délirium.Delirium is a major health care problem with potentially serious consequences. Sub-optimal management is an unfortunate but pervasive hallmark of the disorder. We argue that lapses in the care of delirious patients are related to the peculiarities of delirium as a disorder that affects the “self” of
```

### Paper 28/41 — `P-30B0668378`
- **paper_id:** `P-30B0668378`
- **Title:** Delirium in the older adult: A critical gerontological approach
- **Authors:** Neville, Stephen John (2005) · **Venue:** PhD thesis, Massey University
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Contends that a biomedical discourse of delirium as a syndrome casts older bodies as unruly and at risk, and marginalises personal accounts. Sets against it a personal discourse based on the narratives of people who had delirium. A doctoral thesis, not a journal article.
```

### Paper 29/41 — `P-EA2C4CAFE1`
- **paper_id:** `P-EA2C4CAFE1`
- **Title:** How nurses understand and care for older people with delirium in the acute hospital: a Critical Discourse Analysis
- **Authors:** Schofield I, Tolson D, Fleming V (2012) · **Venue:** Nursing inquiry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 28 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Delirium is a common presentation of deteriorating health in older people. It is potentially deleterious in terms of patient experience and clinical outcomes. Much of what is known about delirium is through positivist research, which forms the evidence base for disease-based classification systems and clinical guidelines. There is little systematic study of nurses' day-to-day practice of nursing patients with delirium. The aim was to uncover the kinds of knowledge that informs nurses' care and to explicate the basis of that knowledge. Critical Discourse Analysis is underpinned by the premise that powerful interests within society mediate how social practices are constructed. Links were made between the grammatical and lexical features of nurses' language about care in interviews and naturalistic settings, and the healthcare context. Care focused on the continuous surveillance of patients with delirium by nurses themselves or vicariously through other patients, and containment. Nurses influenced by major discourses of risk reduction and safety, constructed patients with delirium as risk objects. The philosophy of person-centred and dignified care advocated in nursing literature and government policy is an emerging discourse, though little evident in the data. The current dominant discourses on safety must give space to discourses of dignity and compassion.
```

### Paper 30/41 — `P-6A60578D60`
- **paper_id:** `P-6A60578D60`
- **Title:** Delirium prevention in hospices: Opportunities and limitations - A focused ethnography
- **Authors:** Featherstone I, Johnson MJ, Sheldon T, Kelley R et al. (2025) · **Venue:** Palliative medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Delirium is common and distressing for hospice in-patients. Hospital-based research shows delirium may be prevented by targeting its risk factors. Many preventative strategies address patients' fundamental care needs. However, there is little research regarding how interventions need to be tailored to the in-patient hospice setting. Aim To explore the behaviours of hospice in-patient staff in relation to delirium prevention, and the influences that shape these behaviours. Design Focused ethnography supported by behaviour change theory. Observation, semi-structured interviews and document review were conducted. Setting/participants A total of 89 participants (multidisciplinary staff, volunteers, patients and relatives) at two UK in-patient hospice units. Results Hospice clinicians engaged in many behaviours associated with prevention of delirium as part of person-centred fundamental care, without delirium prevention as an explicit aim. Carrying out essential care tasks was highly valued and supported by adequate staffing levels, multidisciplinary team engagement and role clarity. Patients' reduced physical capability limited some delirium prevention behaviours, as did clinicians' behavioural norms related to prioritising patient comfort. Delirium prevention was not embedded into routine assessment and care decision-making, despite its potential to reduce patient dist
```

### Paper 31/41 — `P-A021F99BC3`
- **paper_id:** `P-A021F99BC3`
- **Title:** Delirium superimposed on dementia: A quantitative and qualitative evaluation of patient experience
- **Authors:** Morandi A, Lucchi E, Turco R, Morghen S et al. (2015) · **Venue:** Journal of psychosomatic research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 99 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Delirium superimposed on dementia is common and is associated with adverse outcomes. Yet little is known about the patients' personal delirium experiences. We used quantitative and qualitative methods to assess the delirium superimposed on dementia experience among older patients. Methods We conducted a prospective cohort study among patients with delirium superimposed on dementia who were admitted to a rehabilitation ward. Delirium was diagnosed using DSM-IV-TR criteria. Delirium severity and symptoms were evaluated with the Delirium-O-Meter (D-O-M). The experience of delirium was assessed after delirium resolution (T0) and one month later (T1) with a standardized questionnaire and a qualitative interview. Level of distress was measured with the Delirium Experience Questionnaire. Results Of the 30 patients included in the study, 50% had mild dementia; 33% and 17% had moderate and severe dementia. Half of the patients had evidence of the full range of D-O-M delirium symptoms. We evaluated 30 patients at T0 and 20 at T1. At T0, half of the patients remembered being confused as part of the delirium episode, and reported an overall moderate level of related distress. Patients reported high distress related to memories of anxiety/fear, delusions, restlessness, hypokinesia, and impaired orientation. Qualitative interviews revealed six main aspects of patient delirium expe
```

### Paper 32/41 — `P-2CE5D5A32C`
- **paper_id:** `P-2CE5D5A32C`
- **Title:** The informed consent process in older patients who developed delirium: a clinical epidemiologic study
- **Authors:** Auerswald KB, Charpentier PA, Inouye SK (1997) · **Venue:** The American journal of medicine
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 52 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose Delirium, defined as an acute, fluctuating disorder of attention and cognition, is a serious and increasingly common problem for hospitalized older persons. Delirium poses unique ethical challenges for the informed consent process, notably the preservation of patient autonomy in the face of potentially fluctuating decision-making capacity. To clarify these issues, we examined the informed consent process in a group of hospitalized older patients who developed delirium. Patients Eighty-four hospitalized patients aged >70 years who developed delirium during hospitalization at a large urban teaching hospital. Methods We conducted a clinical epidemiologic investigation of informed consent in 173 medical and surgical procedures performed in 84 patients. Clinical researchers carried out detailed cognitive evaluation of patients on or near the consent date. A separate blinded researcher extracted medical record information on the procedures and informed consent process variables. Results Of 173 procedures, 33 (19%) had no documentation of any consent, and 34 (20%) used surrogate consent. There were no documented assessments of competency/ decisional capacity; cognitive assessments were done in 7 (4%) cases, and legal consults in 2 (1%) cases. Discussion of potential risks of the procedure with patient or surrogate were documented in 61 (35%) cases. In multivariable analysis,
```

### Paper 33/41 — `P-651518449B`
- **paper_id:** `P-651518449B`
- **Title:** Capacity, consent, and selection bias in a study of delirium
- **Authors:** Adamis D, Martin FC, Treloar A, Macdonald AJ (2005) · **Venue:** Journal of medical ethics
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 79 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives To investigate whether different methods of obtaining informed consent affected recruitment to a study of delirium in older, medically ill hospital inpatients. Design Open randomised study. Setting Acute medical service for older people in an inner city teaching hospital. Participants Patients 70 years or older admitted to the unit within three days of hospital admission randomised into two groups. Intervention Attempted recruitment of subjects to a study of the natural history of delirium. This was done by either (a) a formal test of capacity, followed by either a request for consent or an attempt at obtaining assent from a proxy, or (b) a combined informal capacity/consent process. Main outcome measures Prevalence and severity of delirium, and, as case mix measures, length of hospital stay and destination on discharge. Results Recruitment of subjects through establishing formal capacity and then informed consent was less successful (43.9% v 74% of those approached) and, compared with those recruited through the usual combined capacity/consent approach, yielded a sample with less cognitive impairment, lower severity of delirium, lower probability of case note diagnosis of delirium and lower rate of entering a care home. Conclusions Methods of obtaining informed consent may significantly influence the case mix of subjects recruited to a study of delirium. Stringent
```

### Paper 34/41 — `P-4CF9CF0ACE`
- **paper_id:** `P-4CF9CF0ACE`
- **Title:** Why We Must Prevent and Appropriately Manage Delirium
- **Authors:** Connell JM, Duggan MC, Wilson JE (2023) · **Venue:** AMA journal of ethics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Delirium is common and increases in prevalence with age and medical complexity. A form of acute brain dysfunction, its presence is associated with significant morbidity, such as cognitive impairment, decreased mobility, depression, and institutionalization, as well as mortality. Many organizations have developed clinical protocols to prevent and treat delirium and what are called "cognitive-friendly" policies to care for elderly patients.
```

### Paper 35/41 — `P-96109F5997`
- **paper_id:** `P-96109F5997`
- **Title:** Dissecting the genetic and proteomic risk factors for delirium
- **Authors:** Raptis V, Bhak Y, Cannings TI, MacLullich AMJ et al. (2026) · **Venue:** Nature aging
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Delirium is an acute change in cognition, common in hospitalized older adults, and associated with high healthcare and human cost; however, delirium's genetic and proteomic background remains poorly understood. Here we conducted a genetic meta-analysis on delirium using multi-ancestry data from the UK Biobank, FinnGen, All of Us Research Program and Michigan Genomics Initiative cohorts (n = 1,059,130; 11,931 cases), yielding the Apolipoprotein E (APOE) gene as a strong delirium risk factor independently of dementia. A multi-trait analysis of delirium with Alzheimer disease identified five delirium genetic risk loci. Plasma proteins associated with up to 16-year incident delirium in UK Biobank (n = 32,652; 541 cases) revealed protein biomarkers implicating brain vulnerability, inflammation and immune response processes. Incorporating proteomic and genetic evidence via Mendelian randomization, colocalization and druggability analyses, we indicate potentially useful drug target proteins for delirium. Combining proteins, APOE-ε4 status and demographics significantly improved incident delirium prediction compared to demographics alone. Our results provide insight into delirium's etiology and may guide further research on clinically relevant biomarkers.
```

### Paper 36/41 — `P-915ECBC1C8`
- **paper_id:** `P-915ECBC1C8`
- **Title:** Brain network disintegration as a final common pathway for delirium: a systematic review and qualitative meta-analysis
- **Authors:** van Montfort SJT, van Dellen E, Stam CJ, Ahmad AH et al. (2019) · **Venue:** NeuroImage. Clinical
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 58 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Delirium is an acute neuropsychiatric syndrome characterized by altered levels of attention and awareness with cognitive deficits. It is most prevalent in elderly hospitalized patients and related to poor outcomes. Predisposing risk factors, such as older age, determine the baseline vulnerability for delirium, while precipitating factors, such as use of sedatives, trigger the syndrome. Risk factors are heterogeneous and the underlying biological mechanisms leading to vulnerability for delirium are poorly understood. We tested the hypothesis that delirium and its risk factors are associated with consistent brain network changes. We performed a systematic review and qualitative meta-analysis and included 126 brain network publications on delirium and its risk factors. Findings were evaluated after an assessment of methodological quality, providing N=99 studies of good or excellent quality on predisposing risk factors, N=10 on precipitation risk factors and N=7 on delirium. Delirium was consistently associated with functional network disruptions, including lower EEG connectivity strength and decreased fMRI network integration. Risk factors for delirium were associated with lower structural connectivity strength and less efficient structural network organization. Decreased connectivity strength and efficiency appear to characterize structural brain networks of patients at risk for
```

### Paper 37/41 — `P-ADA1CD5CC6`
- **paper_id:** `P-ADA1CD5CC6`
- **Title:** Haloperidol and Ziprasidone for Treatment of Delirium in Critical Illness
- **Authors:** Girard TD, Exline MC, Carson SS, Hough CL et al. (2018) · **Venue:** The New England journal of medicine
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Delirium (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 653 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background There are conflicting data on the effects of antipsychotic medications on delirium in patients in the intensive care unit (ICU). Methods In a randomized, double-blind, placebo-controlled trial, we assigned patients with acute respiratory failure or shock and hypoactive or hyperactive delirium to receive intravenous boluses of haloperidol (maximum dose, 20 mg daily), ziprasidone (maximum dose, 40 mg daily), or placebo. The volume and dose of a trial drug or placebo was halved or doubled at 12-hour intervals on the basis of the presence or absence of delirium, as detected with the use of the Confusion Assessment Method for the ICU, and of side effects of the intervention. The primary end point was the number of days alive without delirium or coma during the 14-day intervention period. Secondary end points included 30-day and 90-day survival, time to freedom from mechanical ventilation, and time to ICU and hospital discharge. Safety end points included extrapyramidal symptoms and excessive sedation. Results Written informed consent was obtained from 1183 patients or their authorized representatives. Delirium developed in 566 patients (48%), of whom 89% had hypoactive delirium and 11% had hyperactive delirium. Of the 566 patients, 184 were randomly assigned to receive placebo, 192 to receive haloperidol, and 190 to receive ziprasidone. The median duration of exposure to
```

### Paper 38/41 — `P-CB06A82A4A`
- **paper_id:** `P-CB06A82A4A`
- **Title:** The neuropsychology of delirium: advancing the science of delirium assessment
- **Authors:** Tieges Z, Evans JJ, Neufeld KJ, MacLullich AMJ (2018) · **Venue:** International journal of geriatric psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 82 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The diagnosis of delirium depends on eliciting its features through mental status examination and informant history. However, there is marked heterogeneity in how these features are assessed, from binary subjective clinical judgement to more comprehensive methods supported by cognitive testing. The aim of this article is to review the neuropsychological research in delirium and suggest future directions in research and clinical practice. Methods We reviewed the neuropsychological literature on formal assessment and quantification of the different domains in delirium, focusing on the core feature of inattention. Results Few studies have characterised and quantified the features of delirium using objective methods commonly employed in neuropsychological research. The existing evidence confirms that patients with delirium usually show impairments on objective tests of attention compared with cognitively intact controls and, in most cases, compared with patients with dementia. Further, abnormal level of arousal appears to be a specific indicator of delirium. The neuropsychological evidence base for impairments in other cognitive domains in delirium, including visual perception, language and thought processes, is small. Conclusions Delirium diagnosis requires accurate testing for its features, but there is little neuropsychological research examining the nature of these f
```

### Paper 39/41 — `P-A84FD9A1D4`
- **paper_id:** `P-A84FD9A1D4`
- **Title:** Pediatric delirium and associated risk factors: a single-center prospective observational study
- **Authors:** Silver G, Traube C, Gerber LM, Sun X et al. (2015) · **Venue:** Pediatric critical care medicine : a journal of the Society of Critical Care Medicine and the World Federation of Pediatric Intensive and Critical Care Societies
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 234 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To describe a single-institution pilot study regarding prevalence and risk factors for delirium in critically ill children. Design A prospective observational study, with secondary analysis of data collected during the validation of a pediatric delirium screening tool, the Cornell Assessment of Pediatric Delirium. Setting This study took place in the PICU at an urban academic medical center. Patients Ninety-nine consecutive patients, ages newborn to 21 years. Intervention Subjects underwent a psychiatric evaluation for delirium based on the Diagnostic and Statistical Manual IV criteria. Measurements and main results Prevalence of delirium in this sample was 21%. In multivariate analysis, risk factors associated with the diagnosis of delirium were presence of developmental delay, need for mechanical ventilation, and age 2-5 years. Conclusions In our institution, pediatric delirium is a prevalent problem, with identifiable risk factors. Further large-scale prospective studies are required to explore multi-institutional prevalence, modifiable risk factors, therapeutic interventions, and effect on long-term outcomes.
```

### Paper 40/41 — `P-91A429E828`
- **paper_id:** `P-91A429E828`
- **Title:** A multicomponent intervention to prevent delirium in hospitalized older patients
- **Authors:** Inouye SK, Bogardus ST Jr, Charpentier PA, Leo-Summers L et al. (1999) · **Venue:** The New England journal of medicine
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 3300 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Since in hospitalized older patients delirium is associated with poor outcomes, we evaluated the effectiveness of a multicomponent strategy for the prevention of delirium. Methods We studied 852 patients 70 years of age or older who had been admitted to the general-medicine service at a teaching hospital. Patients from one intervention unit and two usual-care units were enrolled by means of a prospective matching strategy. The intervention consisted of standardized protocols for the management of six risk factors for delirium: cognitive impairment, sleep deprivation, immobility, visual impairment, hearing impairment, and dehydration. Delirium, the primary outcome, was assessed daily until discharge. Results Delirium developed in 9.9 percent of the intervention group as compared with 15.0 percent of the usual-care group, (matched odds ratio, 0.60; 95 percent confidence interval, 0.39 to 0.92). The total number of days with delirium (105 vs. 161, P=0.02) and the total number of episodes (62 vs. 90, P=0.03) were significantly lower in the intervention group. However, the severity of delirium and recurrence rates were not significantly different. The overall rate of adherence to the intervention was 87 percent, and the total number of targeted risk factors per patient was significantly reduced. Intervention was associated with significant improvement in the degree of co
```

### Paper 41/41 — `P-1EA74EBFF0`
- **paper_id:** `P-1EA74EBFF0`
- **Title:** The importance of delirium: economic and societal costs
- **Authors:** Leslie DL, Inouye SK (2011) · **Venue:** Journal of the American Geriatrics Society
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delirium)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 475 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although a number of studies have documented the negative clinical and economic consequences of delirium, interventions to prevent and treat delirium are infrequently implemented. The importance of delirium may continue to be underestimated until its societal and economic effects are documented. The current article outlines the existing literature related to long-term sequelae and costs associated with delirium and stresses the importance of such research in prompting recognition, prevention, and treatment efforts that could reduce the effect of delirium and improve quality of life for older adults and their caregivers.
```
