# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`cyclothymic_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/cyclothymic_disorder/01_extractions.json`
- **Papers in Packet:** 27 (including 18 scouted landmarks) across 11 disciplines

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

# TARGET DIAGNOSIS: Cyclothymic Disorder (`cyclothymic_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `mood` | **Prevalence:** ~0.4–1.0% lifetime
- **DSM-5-TR:** F34.0 | **ICD-11:** 6A62 | **HiTOP:** Internalizing
- **Summary:** Chronic fluctuating subthreshold hypomanic and depressive symptoms over two or more years; debates center on whether it reflects temperament vs. bipolar spectrum.
- **Total Corpus Surveyed:** 62 works | **Core Packet:** 27 works across 11 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 3, core_primary: 23
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Clinical Psychology: 4, Cognitive Psychology & Science: 2, Developmental Psychology: 3, Epidemiology: 3, Genetics & Genomics: 1, History of Psychiatry: 2, Phenomenology: 1, Philosophy of Psychiatry: 1, Psychiatry & Clinical Medicine: 6, Psychopharmacology: 3

Write ONLY the valid JSON array to: `outputs/cyclothymic_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/27 — `P-9F7B8A37EE`
- **paper_id:** `P-9F7B8A37EE`
- **Title:** Cyclothymic Disorder: A Cognitive Behavioral Case Formulation
- **Authors:** Ilaria Bertolucci (2024) · **Venue:** Journal of Psychology and Psychotherapy Research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Cyclothymia)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cyclothymic disorder is recognized as a mild, less severe and subthreshold form of bipolar disorder. The complexity of the disorder leads to difficulties in diagnosis and treatment. A dimensional approach to diagnosis may help identify the goals, and the planning of the psychological intervention. In this paper, a case of cyclothymic disorder is presented, focusing on the cognitive-behavioral conceptualization of the case and its treatment planning.
```

### Paper 2/27 — `P-FCED760D90`
- **paper_id:** `P-FCED760D90`
- **Title:** Cyclothymic disorder: validating criteria for inclusion in the bipolar affective group
- **Authors:** Hagop Souren Akiskal, Armen Djenderedjian, Renate H. Rosenthal, Munir K. Khani (1977) · **Venue:** American Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cyclothymia (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 621 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The authors identified 46 cyclothymic probands from a random pool of 500 psychiatric outpatients and prospectively followed them over a 2-3 year period. They used 50 bipolar patients with a definite history of mania and 50 patients with personality disorders as control groups. Although 66% of the cyclothymic outpatients had previously received the diagnosis of hysteria or sociopathy, their pedigrees were similar to those seen in classical bipolar manic-depressive illness; furthermore, 44% of the cyclothymic group experienced brief hypomanic episodes while taking tricyclic drugs, and 35% developed full-blown hypomanic, manic, or depressive episodes during drug-free follow-up. The authors conclude that these findings provide evidence for a cyclothymic-bipolar spectrum.
```

### Paper 3/27 — `P-F5667B6E20`
- **paper_id:** `P-F5667B6E20`
- **Title:** Longitudinal course and characteristics of cyclothymic disorder in youth
- **Authors:** Anna R Van Meter, Eric A Youngstrom, Boris Birmaher, Mary A Fristad et al. (2017) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Cyclothymia)
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVES: Epidemiological studies suggest that cyclothymic disorder is the most prevalent subtype of bipolar disorder (BD). However, it is rarely diagnosed, especially in youth. This may be because it can be difficult to ascertain whether a youth meets diagnostic criteria. Clearer, easy-to-apply criteria could reduce misdiagnosis. The objective oftable this study was to determine whether proposed research diagnostic criteria for cyclothymic disorder (RDCyc), based on DSM-5 criteria, could be quantified and validated in youth. METHODS: Participants from the Longitudinal Assessment of Manic Symptoms (LAMS) study were recruited based on symptoms of mania and followed prospectively. RDCyc criteria were: 1) At least one core symptom each of mania and depression; 2) one additional symptom of mania and of depression; 3) persistence over two consecutive six-month periods, and 4) impairment. Exclusionary criteria were having a [hypo]manic or depressive episode. Outcomes at the two-year follow-up were compared between RDCyc youth and other diagnostic groups (BD I/II, BD NOS/non-RDCyc cyclothymic disorder, disruptive behavior disorders [DBD], depression). RESULTS: Thirty-seven youth met RDCyc criteria. There were no consistent differences between the RDCyc youth and youth with other BD subtypes (ps=0.001-0.960, with all-but-one p value >0.02). RDCyc youth had higher depression (p<0.0005) and mania scores (p=0.001), lower functioning (p=0.012), and higher suicide risk than DBD youth (p=0.001). They had higher mania scores than depressed youth (p.018). LIMITATIONS: The majority of youth in the sample were recruited due to elevated symptoms of mania, which may limit the generalizability of the results. Youth were followed for two years, which may not be long enough to determine whether or not they will eventually develop a manic or depressive episode. CONCLUSIONS: Applying RDCyc criteria identified youth who were similar to others with BD and were more impaired than those with DBD. Using these criteria could reduce misdiagnosis and increase our understanding of this prevalent, but largely ignored, diagnosis.
```

### Paper 4/27 — `P-09C02F24D7`
- **paper_id:** `P-09C02F24D7`
- **Title:** Bipolar and Related Disorders
- **Authors:** Unknown (2022) · **Venue:** American Psychiatric Association Publishing eBooks
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 23 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Bipolar and related disorders are found between the chapters on schizophrenia spectrum and other psychotic disorders and depressive disorders in DSM-5-TR in recognition of their place as a bridge between those two diagnostic classes in terms of symptomatology, family history, and genetics. The diagnoses included in this chapter are bipolar I disorder , bipolar II disorder , cyclothymic disorder , substance/medication-induced bipolar and related disorder , bipolar and related disorder due to another medical condition , other specified bipolar and related disorder , and unspecified bipolar and related disorder . The bipolar I disorder criteria represent the modern understanding of the classic manic-depressive disorder or affective psychosis described in the nineteenth century, differing from that classic description only to the extent that neither psychosis nor the lifetime experience of a major depressive episode is a requirement. However, the vast majority of individuals whose symptoms meet the criteria for a fully syndromal manic episode also experience major depressive episodes during the course of their lives. Bipolar II disorder , requiring the lifetime experience of at least one major depressive episode and at least one hypomanic episode (but no history of mania), is no longer thought to be a less severe condition than bipolar I disorder , largely because of the burden of depression in bipolar II disorder and because the instability of mood experienced by individuals with bipolar II disorder is often accompanied by serious impairment in work and social functioning. The diagnosis of cyclothymic disorder is given to adults who experience at least 2 years (for children, a full year) of both hypomanic and depressive periods without ever fulfilling the criteria for an episode of mania, hypomania, or major depression. A large number of substances of abuse, some prescribed medications, and several medical conditions can be associated with manic-like phenomena. This fact is recognized in the diagnoses of substance/medication-induced bipolar and related disorder and bipolar and related disorder due to another medical condition. The recognition that there are individuals who experience bipolar-like phenomena with symptoms that do not meet the criteria for bipolar I, bipolar II, or cyclothymic disorder is reflected in the availability of the other specified bipolar and related disorder category. Specific criteria for a disorder involving short-duration hypomania are provided in Section III in the hope of encouraging further study of this presentation of bipolar disorder symptomatology and its course.
```

### Paper 5/27 — `P-F3CCEE6BF6`
- **paper_id:** `P-F3CCEE6BF6`
- **Title:** The prevalence of cyclothymic disorder among first-year students at a health sciences university in Central India
- **Authors:** Anam Quazi, Svanjita Berry, Rachel Logue, Shilpa Gaidhane et al. (2023) · **Venue:** F1000Research
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Cyclothymia (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: Cyclothymic disorder includes hypomanic and depressive symptoms that do not meet standards for hypomanic episodes and major depressive symptoms. Objectives: To assess the prevalence of cyclothymic disorders in medical, physiotherapy, and dental 1st-year students aged 18–22 years old in Datta Meghe Institute of Higher Education and Research (DMIHER), Wardha. Methods: The study is designed as a cross-sectional study where a web-based survey will be used to evaluate the prevalence of the cyclothymic disorder in 154 first-year Health Professional Education (HPE) students at a university in Central India. Conclusions: This study will assess the prevalence of cyclothymic disorders in HPE students and investigate relationships between different fields of study, age, gender, socio-economic status, place of temporary residence (home/hostel/paying guest), history of addiction (smoking/alcohol/substance abuse/other), past medical history (physical and/or mental), and family history (divorced parents/history of childhood abuse).
```

### Paper 6/27 — `P-9ACA0F51E7`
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

### Paper 7/27 — `P-C26B82AC14`
- **paper_id:** `P-C26B82AC14`
- **Title:** A comprehensive review of cyclothymic disorder
- **Authors:** R H Howland, M E Thase (1993) · **Venue:** The Journal of nervous and mental disease
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cyclothymia (landmark/synthesis design))
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `historical` | **Citations:** 30 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Chronic affective disorders have generated much interest during the past decade due to increasing recognition of their clinical importance and because of controversy about their appropriate classification and treatment. The purpose of this paper was to review cyclothymic disorder. This review will include historical concepts, clinical phenomenology, family history, biological studies, and treatment of cyclothymia. In addition, the relationship of cyclothymia to other psychiatric disorders, such as bipolar, dysthymic, and personality disorders, is examined. The results suggest that some forms of cyclothymia are strongly associated with bipolar disorder, but that the condition is clinically heterogeneous. The problems of existing research in this area and future directions for research are also discussed.
```

### Paper 8/27 — `P-99D3528692`
- **paper_id:** `P-99D3528692`
- **Title:** Holistic Management of Cyclothymic Disorder
- **Authors:** Sree Lekshmi G A, T U Yadukrishna, K Satheesh, R Vinod (2025) · **Venue:** AYUSHDHARA
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Cyclothymia)
- **Discipline Hint:** `epidemiology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cyclothymic disorder, sometimes referred to as cyclothymia disorder, characterised by recurrent episodes of depression hypomania and depression. Because cyclothymic disorder is not very severe, it is frequently underdiagnosed. Although the prevalence of this condition is almost equal among men and women, women seem to seek therapy more frequently. Approximately 50% of those with depression who are assessed at outpatient mental health institutions are diagnosed with this disease. This paper deals with a 36-year female patient having presenting complaints of rapid mood changes, not interested in job and irritability every day. The symptoms met the DSM 5 cyclothymia diagnosis criteria. Upon assessment, symptoms predominantly indicative of Kapha dosha imbalance are observed. Consequently, the cyclothymic disorder is considered to be Kaphaja unmada. The HAM A and HAM D scales were used for assessment both before and after therapy. The patient was admitted to the inpatient department of Manorogavijana evam manasika roga and treated with a combination of Panchakarma therapies (internal bio-cleansing therapies), internal medications, motivational counselling, Yogasana (yogic posture), Pranayama (breathing exercise) and relaxation therapy. Patient showed improvement in symptoms after treatment and marked changes noticed on assessment scales.
```

### Paper 9/27 — `P-2684B86FC0`
- **paper_id:** `P-2684B86FC0`
- **Title:** Prevalence of Cyclothymic Disorder Among University Students in the Iraqi and Lebanese Communities: A Cross-Cultural Study
- **Authors:** Mai Zaki Yahya, Ahmed Latif Jassim (2026) · **Venue:** Journal of Cultural Analysis and Social Change
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cyclothymia (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cyclothymic disorder is classified within the group of bipolar and related disorders in the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition, Text Revision (DSM-5-TR) issued by the American Psychiatric Association in 2022. Its prevalence rate is estimated at approximately 0.4%–2.5% of the world population, and no differences have been found between males and females in the likelihood of developing the disorder, although females appear to have a higher predisposition than males. The present study aims to examine the scientific methodology of cross-cultural comparative research, which focuses on systematic comparisons across cultures and seeks to answer questions related to the prevalence, distribution, and determinants of cultural diversity, as well as complex social and psychological issues across broad contexts—often on a global scale. Cross-cultural research strives to develop reliable explanations for why phenomena appear in certain ways. Cultural comparison does not negate cultural uniqueness; cross-cultural scholars do not deny the distinctiveness of cultures, as uniqueness and similarity always coexist. Cross-cultural research, therefore, engages with what is universal or shared among some or all human cultures. Accordingly, this study seeks to identify the prevalence of cyclothymic disorder among university students in both Iraqi and Lebanese societies.
```

### Paper 10/27 — `P-A0EED1D182`
- **paper_id:** `P-A0EED1D182`
- **Title:** Cyclothymia reloaded: A reappraisal of the most misconceived affective disorder
- **Authors:** Perugi G, Hantouche E, Vannucchi G, Pinto O (2015) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Cyclothymia)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 45 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Data emerging from both academic centers and from public and private outpatient facilities indicate that from 20% to 50% of all subjects that seek help for mood, anxiety, impulsive and addictive disorders turn out, after careful screening, to be affected by cyclothymia. The proportion of patients who can be classified as cyclothymic rises significantly if the diagnostic rules proposed by the DSM-5 are reconsidered and a broader approach is adopted. Unlike the DSM-5 definition based on the recurrence of low-grade hypomanic and depressive symptoms, cyclothymia is best identified as an exaggeration of cyclothymic temperament (basic mood and emotional instability) with early onset and extreme mood reactivity linked with interpersonal and separation sensitivity, frequent mixed features during depressive states, the dark side of hypomanic symptoms, multiple comorbidities, and a high risk of impulsive and suicidal behavior. Epidemiological and clinical research have shown the high prevalence of cyclothymia and the validity of the concept that it should be seen as a distinct form of bipolarity, not simply as a softer form. Misdiagnosis and consequent mistreatment are associated with a high risk of transforming cyclothymia into severe complex borderline-like bipolarity, especially with chronic and repetitive exposure to antidepressants and sedatives. The early detection and treatment of
```

### Paper 11/27 — `P-89676E39AB`
- **paper_id:** `P-89676E39AB`
- **Title:** Diagnosis and Treatment of Cyclothymia: The "Primacy" of Temperament
- **Authors:** Perugi G, Hantouche E, Vannucchi G (2017) · **Venue:** Current neuropharmacology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Cyclothymia (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 81 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Contrary to DSM-5 definition based on recurrence of low grade hypomanic and depressive symptoms, cyclothymia is better defined in a neurodevelopmental perspective as an exaggeration of cyclothymic temperament. Emotional dysregulation with extreme mood instability and reactivity is the core features of the complex symptomatology. Method In the present article, we critically reviewed the literature on the diagnosis and treatment of cyclothymia, focusing on the temperamental and neurodevelopmental perspectives. Results Current epidemiological and clinical research showed the high prevalence and the validity of cyclothymia as a distinct form of bipolarity, frequently associated with multiple comorbidities with anxiety, impulse control, substance use, and so called "personality" disorders. Many patients receive correct diagnosis and treatments after many years of illness, when the superposition of complications reduces the possibility of complete remission. A therapeutic model combining the focus on symptomatic presentations with a temperamental perspective seems to represent an effective approach for cyclothymic patients with complex clinical presentations. Conclusion Cyclothymic mood instability is an understudied issue despite the evidence of its clinical relevance. Unresolved issues concern its diagnostic delimitation and the possible relationships with emotional dys
```

### Paper 12/27 — `P-A3779AAF7A`
- **paper_id:** `P-A3779AAF7A`
- **Title:** Treatment of cyclothymic disorder: commentary
- **Authors:** Baldessarini RJ, Vázquez G, Tondo L (2011) · **Venue:** Psychotherapy and psychosomatics
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cyclothymia (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 33 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): States that it remains ambiguous whether cyclothymia is a distinct disorder, a temperament or personality type, a precursor of bipolar disorder or part of a bipolar spectrum. Comments on what appears to be the first randomized psychotherapy trial in cyclothymic disorder and reads it as evidence that the condition is treatable.
```

### Paper 13/27 — `P-DA3A7E3AC8`
- **paper_id:** `P-DA3A7E3AC8`
- **Title:** Dysthymia and cyclothymia: historical origins and contemporary development
- **Authors:** Brieger P, Marneros A (1997) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with dysthymia)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 74 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of this article is to review and put in their historical context today's data, methodologies and concepts concerning subaffective disorders. The historic roots of dysthymic and cyclothymic disorders--part of the subaffective spectrum--are essentially Greek, but the first use of the word 'dysthymia' in psychiatry was by C.F. Flemming in 1844. E. Hecker introduced the term 'cyclothymia' in 1877. K.L. Kahlbaum (1882) further developed the concepts of hyperthymia, cyclothymia and dysthymia--with possible subthreshold symptomatology--in 1882. After Kraepelin's rubric of 'manic-depressive insanity', the term 'dysthymia' was widely forgotten, and 'cyclothymia' became ill defined. Nowadays the latter term is used in three, partially contradictory, senses: (1) a synonym for bipolar disorder (K. Schneider), (2) a temperament (E. Kretschmer) and (3) a subaffective disorder (DSM-IV, ICD-10). A renaissance of subaffective disorders began with the development of DSM-III. Therapeutically important research has focused on dysthymic disorder and its relationship to major depressive disorder, while cyclothymic disorder is relatively neglected; nonetheless, operationalized as a subaffective dimension or temperament, cyclothymia appears to be a likely precursor or ingredient of the construct of bipolar II disorder.
```

### Paper 14/27 — `P-17D557D0CB`
- **paper_id:** `P-17D557D0CB`
- **Title:** Cyclothymia, a circular mood disorder
- **Authors:** Baethge C, Salvatore P, Baldessarini RJ (2003) · **Venue:** History of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cyclothymia (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Ewald Hecker (1843-1909) was a collaborator of Karl Ludwig Kahlbaum (1828-1899). Both worked outside the university and public mental institutions of Germany. By meticulously observing clinical signs and illness-course, they laid the groundwork for modern descriptive psychiatry. Their clinical approach influenced Kraepelin and continues to dominate psychiatric classification. Hecker popularized several of Kahlbaum's syndromal concepts, including hebephrenia. Another was cyclothymia, a relatively benigh form of manic-depressive illness, introduced by Kahlbaum, in 1882. It included depressive (dysthymia), hypomanic (hyperthymia), and mixed hypomanic-depressive phases. The Kahlbaum-Hecker syndrome of cyclothymia survives in DSM-IV bipolar II disorder and cyclothymia. An annotated English translation of Hecker's 1898 paper is provided, with historical notes on Hecker and the significance of his work.
```

### Paper 15/27 — `P-EC9F04581C`
- **paper_id:** `P-EC9F04581C`
- **Title:** Are atypical depression, borderline personality disorder and bipolar II disorder overlapping manifestations of a common cyclothymic diathesis?
- **Authors:** Perugi G, Fornaro M, Akiskal HS (2011) · **Venue:** World psychiatry : official journal of the World Psychiatric Association (WPA)
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with borderline personality disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 158 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The constructs of atypical depression, bipolar II disorder and borderline personality disorder (BPD) overlap. We explored the relationships between these constructs and their temperamental underpinnings. We examined 107 consecutive patients who met DSM-IV criteria for major depressive episode with atypical features. Those who also met the DSM-IV criteria for BPD (BPD+), compared with those who did not (BPD-), had a significantly higher lifetime comorbidity for body dysmorphic disorder, bulimia nervosa, narcissistic, dependent and avoidant personality disorders, and cyclothymia. BPD+ also scored higher on the Atypical Depression Diagnostic Scale items of mood reactivity, interpersonal sensitivity, functional impairment, avoidance of relationships, other rejection avoidance, and on the Hopkins Symptoms Check List obsessive-compulsive, interpersonal sensitivity, anxiety, anger-hostility, paranoid ideation and psychoticism factors. Logistic regression revealed that cyclothymic temperament accounted for much of the relationship between atypical depression and BPD, predicting 6 of 9 of the defining DSM-IV attributes of the latter. Trait mood lability (among BPD patients) and interpersonal sensitivity (among atypical depressive patients) appear to be related as part of an underlying cyclothymic temperamental matrix.
```

### Paper 16/27 — `P-73F0EBA355`
- **paper_id:** `P-73F0EBA355`
- **Title:** The sequential combination of cognitive behavioral treatment and well-being therapy in cyclothymic disorder
- **Authors:** Fava GA, Rafanelli C, Tomba E, Guidi J et al. (2011) · **Venue:** Psychotherapy and psychosomatics
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Cyclothymia (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 159 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background There is a lack of controlled studies of psychological treatment of cyclothymic disorder. The aim of this investigation was to examine the benefits of the sequential combination of cognitive behavioral therapy (CBT) and well-being therapy (WBT) compared to clinical management (CM) in DSM-IV cyclothymic disorder. Methods Sixty-two patients with DSM-IV cyclothymic disorder were randomly assigned to CBT/WBT (n = 31) or CM (n = 31). Both CBT/WBT and CM consisted of ten 45-min sessions every other week. An independent blind evaluator assessed the patients before treatment, after therapy, and at 1- and 2-year follow-ups. The outcomes included total score of the change version of the Clinical Interview for Depression, and the Mania Scale. All analyses were performed on an intent-to-treat basis. Results Significant differences were found in all outcome measures, with greater improvements after treatment in the CBT/WBT group compared to the CM group. Therapeutic gains were maintained at 1- and 2-year follow-ups. Conclusions A sequential combination of CBT and WBT, which addresses both polarities of mood swings and comorbid anxiety, was found to yield significant and persistent benefits in cyclothymic disorder.
```

### Paper 17/27 — `P-A4882776EF`
- **paper_id:** `P-A4882776EF`
- **Title:** Restructuring mood in cyclothymia using cognitive behavior therapy: an intensive time-sampling study
- **Authors:** Totterdell P, Kellett S (2008) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cyclothymia)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Hypotheses predicting how cognitive behavioral therapy (CBT) would change the daily pattern of mood and sleep in a patient with cyclothymia were formulated based on circadian processes. Using a prospective single-case experimental design, the patient provided mood ratings every 4 hours and sleep reports daily for 49 weeks, including a 4-week baseline, a 20-session CBT intervention, and a follow-up period. Improvements in mood during and after therapy were accounted for by reduced daily mood variability and extended sleep. The patient's energy at different times of day was explained by adjusting the endogenous rhythm in a mathematical circadian model. Treatment of cyclothymia and related bipolar disorders may be enhanced by integrating understanding of circadian mood regulation into CBT treatment.
```

### Paper 18/27 — `P-7215A1508B`
- **paper_id:** `P-7215A1508B`
- **Title:** Cognitive behavioural therapy for cyclothymia: cognitive regulatory control as a mediator of mood change
- **Authors:** Totterdell P, Kellett S, Mansell W (2012) · **Venue:** Behavioural and cognitive psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Cyclothymia)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Regulatory control of cognition is implicated in the amplification of mood variability in cyclothymia. Aims This study examined whether cognitive behavioural therapy (CBT) directed at enhanced awareness and mood change could change global functioning, mood variability and regulatory control. Method Using a prospective single case experimental design, mood and cognitive control ratings were recorded every 4 hours for 51 weeks by a patient diagnosed with cyclothymia, including a 5-week baseline, a 35-week (19 session) CBT intervention period and an 11-week follow-up period. Results Findings indicated that the patient experienced reduced mood variability and greater regulatory control, became happier and less anxious but felt less energetic. Following CBT, high energy became negatively associated with positive mood, and this change was mediated by an increase in control over thoughts. Conclusions The results suggest that CBT directed at cognitive control and mindfulness skills may help in the treatment of cyclothymia.
```

### Paper 19/27 — `P-19B2B279F9`
- **paper_id:** `P-19B2B279F9`
- **Title:** Lifestyle regularity and cyclothymic symptomatology
- **Authors:** Shen GH, Sylvia LG, Alloy LB, Barrett F et al. (2008) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Cyclothymia)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 33 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The social zeitgeber theory emphasizes the importance that social rhythm regularity may play in promoting internal synchronization of circadian rhythms in individuals with or at risk for bipolar spectrum disorders. This study examined the relationship of lifestyle regularity, affective symptomatology, and sleep in 71 individuals exhibiting cyclothymic mood and behavior patterns. Participants were randomly assigned to either an experimental group in which they were encouraged to regulate their daily routines or to a control group. Participants in the experimental group were able to successfully regulate their daily schedules. Although relationships between regularity and severity of depressive symptoms, across-day variances in mood and behavior, and sleep duration were identified during baseline, increased lifestyle regularity did not differentially result in changes in these variables.
```

### Paper 20/27 — `P-1A80A0E77E`
- **paper_id:** `P-1A80A0E77E`
- **Title:** Cyclothymic disorder: a critical review
- **Authors:** Van Meter AR, Youngstrom EA, Findling RL (2012) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Cyclothymia)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cyclothymic disorder is a subtype of bipolar disorder included in the Diagnostic and Statistical Manual of Mental Disorders since 1980, but largely neglected in research. Additionally, it is rarely diagnosed clinically, in spite of evidence that it may be the most prevalent form of bipolar disorder. Neglect has contributed to confusion about the diagnosis and clinical presentation of cyclothymic disorder. Its status as a mood disorder is also ambiguous due to overlap in terminology and symptoms with temperament and personality disorders. Subthreshold bipolar disorder appears more prevalent among young people than previously thought, and follows a range of trajectories from remission to escalation-raising questions about risk factors and traits associated with the varied course. Cyclothymic disorder may be an important diathesis for major mood disorders. Constructs such as cyclothymic disorder link major mood disorder and peri-clinical fluctuations of mood, thus warranting a prominent role in dimensional models of mood and psychopathology. Current evidence indicates that cyclothymic disorder is a prevalent and highly impairing disorder on the bipolar spectrum, with the potential to make unique contributions to our understanding of the risk factors and outcomes associated with bipolar disorder. The inclusion of cyclothymic disorder in future research studies is essential to accur
```

### Paper 21/27 — `P-708162554A`
- **paper_id:** `P-708162554A`
- **Title:** Cyclothymic disorder in youth: why is it overlooked, what do we know and where is the field headed?
- **Authors:** Van Meter AR, Youngstrom EA (2012) · **Venue:** Neuropsychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Cyclothymia)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cyclothymic disorder is a chronic and impairing subtype of bipolar disorder, largely neglected in pediatric research. Consequently, it is rarely diagnosed clinically despite potentially being the most prevalent form of bipolar disorder. Lack of attention has added to confusion about the diagnosis and clinical presentation of cyclothymic disorder. In pediatric studies, cyclothymic disorder is commonly grouped with 'subthreshold' presentations of bipolar disorder under the undifferentiated label 'bipolar disorder not otherwise specified'. However, research indicates that cyclothymic disorder can be reliably distinguished from the other forms of bipolar disorder and from other childhood disorders. Importantly, cyclothymic disorder may be a diathesis for more acute presentations of bipolar disorder, warranting a prominent role in dimensional models of mood and psychopathology. Current evidence suggests that cyclothymic disorder has the potential to make unique contributions to our understanding of the risk factors and outcomes associated with bipolar disorder. This potential has yet to be fully realized, limiting our knowledge and ability to intervene in a meaningful way with youth who are exhibiting symptoms of a major mood disorder. Including cyclothymic disorder in future research studies of children - particularly longitudinal outcome studies - is essential for understanding th
```

### Paper 22/27 — `P-2425922110`
- **paper_id:** `P-2425922110`
- **Title:** Examining the validity of cyclothymic disorder in a youth sample
- **Authors:** Van Meter A, Youngstrom EA, Youngstrom JK, Feeny NC et al. (2011) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Cyclothymia (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Four subtypes of bipolar disorder (BP) - bipolar I, bipolar II, cyclothymia and bipolar not otherwise specified (NOS) - are defined in DSM-IV-TR. Though the diagnostic criteria for each subtype are intended for both adults and children, research investigators and clinicians often stray from the DSM when diagnosing pediatric bipolar disorder (PBD) (Youngstrom, 2009), resulting in a lack of agreement and understanding regarding the PBD subtypes. Methods The present study uses the diagnostic validation method first proposed by Robins and Guze (1970) to systematically evaluate cyclothymic disorder as a distinct diagnostic subtype of BP. Using a youth (ages 5-17) outpatient clinical sample (n=827), participants with cyclothymic disorder (n=52) were compared to participants with other BP spectrum disorders and to participants with non-bipolar disorders. Results Results indicate that cyclothymic disorder shares many characteristics with other bipolar subtypes, supporting its inclusion on the bipolar spectrum. Additionally, cyclothymia could be reliably differentiated from non-mood disorders based on irritability, sleep disturbance, age of symptom onset, comorbid diagnoses, and family history. Limitations There is little supporting research on cyclothymia in young people; these analyses may be considered exploratory. Gaps in this and other studies are highlighted as areas i
```

### Paper 23/27 — `P-8CF35C261F`
- **paper_id:** `P-8CF35C261F`
- **Title:** Examining the validity of cyclothymic disorder in a youth sample: replication and extension
- **Authors:** Van Meter A, Youngstrom EA, Demeter C, Findling RL (2013) · **Venue:** Journal of abnormal child psychology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Cyclothymia (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
DSM-IV-TR defines four subtypes of bipolar disorder (BP): bipolar I, bipolar II, cyclothymic disorder and bipolar not otherwise specified (NOS). However, cyclothymic disorder in children is rarely researched, or often subsumed in an "NOS" category. The present study tests the replicability of findings from an earlier study, and expands on the criterion validity of cyclothymic disorder in youth. Using the Robins and Guze (1970) framework we examined the validity of cyclothymic disorder as a subtype of BP. Using a youth (ages 5-17) outpatient clinical sample (N = 894), participants with cyclothymic disorder (n = 53) were compared to participants with other BP spectrum disorders (n = 399) and to participants with non-bipolar disorders (n = 442). Analyses tested differences in youth with cyclothymic disorder and bipolar disorder not otherwise specified who do, and those who do not, have a parent with BP. Compared to youth with non-bipolar disorders, youth with cyclothymic disorder had higher irritability (p < 0.001), more comorbidity (p < 0.001), greater sleep disturbance (p < 0.005), and were more likely to have a family history of BP (p < 0.001). Cyclothymic disorder was associated with a younger age of onset compared to depression (p < 0.001) and bipolar II (p = 0.05). Parental BP status was not significantly associated with any variables. Results support that cyclothymic disord
```

### Paper 24/27 — `P-F859FABB80`
- **paper_id:** `P-F859FABB80`
- **Title:** Suggestive linkage of a chromosomal locus on 18p11 to cyclothymic temperament in bipolar disorder families
- **Authors:** Evans LM, Akiskal HS, Greenwood TA, Nievergelt CM et al. (2008) · **Venue:** American journal of medical genetics. Part B, Neuropsychiatric genetics : the official publication of the International Society of Psychiatric Genetics
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Cyclothymia)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 42 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Attempts to identify bipolar disorder (BP) genes have only enjoyed limited success. One potential cause for this problem is that the traditional categorical BP phenotypes currently used in genetic linkage studies are not the most informative, efficient, or biologically relevant. An alternative to these strict categorical BP phenotypes is quantitative BP phenotypes. By isolating one aspect of a complex trait such as BP into a simple, intermediate, quantitative trait, genes that contribute to the larger complex trait can be more readily identified. Along these lines, we utilized a temperament-based measure (cyclothymic temperament) as a quantitative, intermediate BP phenotype in linkage analyses and hypothesized that this measure might more efficiently detect loci for BP or temperamental traits that predispose to BP. A total of 158 individuals with temperament data from 28 BP families were used in the linkage analyses. All pedigrees had a proband diagnosed with BPI or BPII and at least two other family members with a mood disorder diagnosis. An 8 cM genome scan was performed and analyzed using MERLIN nonparametric multipoint regression linkage for a cyclothymic temperament trait. The highest overall LOD score was on chromosome 18 (LOD = 2.71, P = 0.0002). Other linkage peaks which may indicate potential regions of interest were found on chromosomes 3 and 7. The temperament-based
```

### Paper 25/27 — `P-4A1EE589E7`
- **paper_id:** `P-4A1EE589E7`
- **Title:** Low-dose valproate: a new treatment for cyclothymia, mild rapid cycling disorders, and premenstrual syndrome
- **Authors:** Jacobsen FM (1993) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cyclothymia (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 55 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Valproate has proved useful in the treatment of manic-depressive and schizoaffective disorders, usually in daily doses above 500 mg with corresponding blood levels in the range established for treatment of epilepsy (50-100 micrograms/mL). Since milder bipolar disorders may be more prevalent than bipolar I disorder, a prospective study was undertaken to determine whether lower doses of valproate might be useful for stabilization of mood cycling in patients having primary diagnoses of cyclothymia or rapid cycling bipolar II disorder. Additionally, open trials of low-dose valproate were conducted in a small number of women complaining of premenstrual syndrome. Method Over a 3-year period, outpatients with non-menstrually-related rapid cycling who had fulfilled DSM-III-R criteria for cyclothymia or bipolar II disorder were started on open trials of valproate at daily doses of 125 or 250 mg. Doses were adjusted upward on approximately a monthly basis depending upon clinical response, and valproate blood levels were obtained. Results Twenty-six (79%) of 33 patients (15 cyclothymics, 11 bipolar II) reported sustained partial or complete stabilization of mood cycling with valproate doses ranging from 125 to 500 mg (mean = 351.0 mg) corresponding to serum valproate levels (mean = 32.5 micrograms/mL) substantially below the current recommended range. Cyclothymics required sig
```

### Paper 26/27 — `P-C94270267D`
- **paper_id:** `P-C94270267D`
- **Title:** Low-dose quetiapine for patients with dysregulation of hyperthymic and cyclothymic temperaments
- **Authors:** Bisol LW, Lara DR (2010) · **Venue:** Journal of psychopharmacology (Oxford, England)
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Cyclothymia)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Patients with hyperthymic and cyclothymic temperaments often develop symptoms that fail to meet diagnostic criteria for bipolar disorders. These patients can be conceived as having bipolar disorder NOS (not otherwise specified), a bipolar spectrum disorder, cyclothymic disorder or cluster B personality traits. Here, we describe four of these patients with mild to moderate symptoms affecting mood, behaviour, emotional reactivity and sleep. Treatment with low-dose quetiapine (25-75 mg/day at night) lead to sustained symptom remission. Two of them were on quetiapine monotherapy. Such low doses occupy a minority of D2 and 5-HT2 receptors, which may nevertheless be of therapeutic value in mild cases. Alternatively, other mechanisms more likely to occur at low doses, such as antagonism of H1, alpha(1B)-adrenergic and other serotonin receptors, as well as reduction cortisol secretion, may be involved in the therapeutic efficacy of quetiapine.
```

### Paper 27/27 — `P-2F01E07C0F`
- **paper_id:** `P-2F01E07C0F`
- **Title:** Comparison of Emotional Dysregulation Features in Cyclothymia and Adult ADHD
- **Authors:** Brancati GE, Barbuti M, Schiavi E, Colombini P et al. (2021) · **Venue:** Medicina (Kaunas, Lithuania)
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside adhd)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 22 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background and Objectives : Emotional dysregulation is central to the problem of the overlap between attention-deficit/hyperactivity disorder (ADHD) and cyclothymia. The aim of the study was to evaluate comorbidity rates between ADHD and cyclothymic disorder and to explore demographic and clinical differences among the groups, focusing on affective temperament and emotional dysregulation.  Materials and Methods : One hundred sixty-five outpatients attending the Second Psychiatry Unit at the Santa Chiara University Hospital (Pisa) were consecutively recruited: 80 were diagnosed with ADHD, 60 with cyclothymic disorder, and 25 with both conditions. Temperament Evaluation of Memphis, Pisa, Paris, and San Diego (TEMPS-M) and the 40-item version of Reactivity, Intensity, Polarity, and Stability questionnaire (RI-PoSt-40) were administered.  Results : Cyclothymic patients were more frequently female and older with respect to the ADHD groups. Both comorbid and non-comorbid ADHD patients showed significantly lower educational attainment and more frequently had substance use disorders. Panic disorder was common in non-comorbid cyclothymic patients, who showed significantly higher rates of familial panic disorder, major depressive disorder and suicide attempts in comparison with patients only diagnosed with ADHD. Cyclothymic patients without ADHD were also characterized by fewer hyperthy
```
