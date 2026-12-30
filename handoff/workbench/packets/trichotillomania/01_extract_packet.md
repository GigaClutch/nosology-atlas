# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`trichotillomania`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/trichotillomania/01_extractions.json`
- **Papers in Packet:** 44 (including 11 scouted landmarks) across 15 disciplines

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

# TARGET DIAGNOSIS: Trichotillomania (Hair-Pulling Disorder) (`trichotillomania`)
- **Status:** `core_dsm_icd` | **Cluster:** `obsessive_compulsive` | **Prevalence:** ~1.1% (12-mo) / ~1.7% lifetime
- **DSM-5-TR:** F63.3 | **ICD-11:** 6B25.0 | **HiTOP:** Internalizing / Compulsivity
- **Summary:** Recurrent hair-pulling resulting in hair loss despite repeated attempts to stop; grouped among body-focused repetitive behaviors.
- **Total Corpus Surveyed:** 291 works | **Core Packet:** 44 works across 15 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 4, core_primary: 39
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Clinical Psychology: 4, Cognitive Psychology & Science: 2, Developmental Psychology: 4, Epidemiology: 4, Genetics & Genomics: 3, History of Psychiatry: 1, Lived Experience & Mad Studies: 2, Neuroscience: 4, Phenomenology: 5, Philosophy of Psychiatry: 4, Psychiatry & Clinical Medicine: 4, Psychopharmacology: 3, Public Health & Policy: 1, Sociology: 1

Write ONLY the valid JSON array to: `outputs/trichotillomania/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-34EFB522A3`
- **paper_id:** `P-34EFB522A3`
- **Title:** Cognition in trichotillomania: a meta-analysis
- **Authors:** Ali, Aliza (2024) · **Venue:** CNS Spectrums
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): People with the disorder did worse on motor inhibition (g = 0.45) and extradimensional set-shifting (g = 0.38). Other domains did not differ, and the authors urge caution because samples were small.
```

### Paper 2/44 — `P-D08A506436`
- **paper_id:** `P-D08A506436`
- **Title:** The Role of Cognitions and Beliefs in Trichotillomania: A Qualitative Study Using Interpretative Phenomenological Analysis
- **Authors:** Imogen C. Rehm, Maja Nedeljkovic, Anna Christina Thomas, Richard Moulding (2015) · **Venue:** Behaviour Change
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Eight women described six themes: negative self-beliefs, control beliefs, coping, negative emotions, permission-giving and perfectionism. The authors call the findings preliminary.
```

### Paper 3/44 — `P-1B409529E2`
- **paper_id:** `P-1B409529E2`
- **Title:** Disentangling Family Life and Hair Pulling: Trichotillomania and Relatedness
- **Authors:** Bridget Bradley, Stefan Ecks (2018) · **Venue:** Medical Anthropology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Fieldwork in the UK and US shows that stigma and concealment strain even close family relationships. The authors argue that ethnography reveals effects that structured assessments miss.
```

### Paper 4/44 — `P-1B10569DC9`
- **paper_id:** `P-1B10569DC9`
- **Title:** Trichotillomania: a journey of personal empowerment: a qualitative study of women who engage in chronic hair pulling
- **Authors:** Dixon, Melissa Marie (2016) · **Venue:** University of Utah (J. Willard Marriott Library, thesis or dissertation)
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Describes how other people's ideas of the condition blocked accountability and acceptance. Women gained power by defining what hair pulling meant in their lives. Student work, not a journal article.
```

### Paper 5/44 — `P-4188A11007`
- **paper_id:** `P-4188A11007`
- **Title:** Natural recovery in trichotillomania
- **Authors:** Jon Edgar Grant, Samuel Robin Chamberlain (2021) · **Venue:** Australian & New Zealand Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): In a survey of 10,169 adults, 24.9% of those with a lifetime history no longer had symptoms and had never been treated. Natural recovery went with fewer related disorders.
```

### Paper 6/44 — `P-C6A99D741C`
- **paper_id:** `P-C6A99D741C`
- **Title:** Trichotillomania in ethnic and racial minority groups: a narrative review
- **Authors:** Ilsin, Nisa (2026) · **Venue:** Archives of Dermatological Research
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Points to the cultural meaning of hair, distinct hair properties and stigma around psychiatric care. Treatments were developed mainly in non-Hispanic White samples, which may add to unequal outcomes.
```

### Paper 7/44 — `P-7618EB31CF`
- **paper_id:** `P-7618EB31CF`
- **Title:** Genomic Analysis of Trichotillomania
- **Authors:** Halvorsen, Matthew W. (2025) · **Venue:** American Journal of Medical Genetics Part B: Neuropsychiatric Genetics
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): No common variant reached genome-wide significance. Cases carried a higher polygenic load for psychiatric disorders (p = 0.008), and some known neuropsychiatric copy number variants were found.
```

### Paper 8/44 — `P-10663852C1`
- **paper_id:** `P-10663852C1`
- **Title:** Trichotillomania: Impulsive, compulsive or both?
- **Authors:** Starcevic, Vladan (2015) · **Venue:** Australian & New Zealand Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that both impulsivity and compulsivity are needed to conceptualise the disorder. It warns against overlooking differences from OCD in what precedes pulling, automaticity and treatment response.
```

### Paper 9/44 — `P-395B316C2A`
- **paper_id:** `P-395B316C2A`
- **Title:** Untroubled pullers: An examination of nonclinical hair-pulling
- **Authors:** Flannery, Meghan K. (2023) · **Venue:** Journal of Obsessive-Compulsive and Related Disorders
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Compares people who pull hair without distress or impairment with those diagnosed. Differences in disability and perfectionism remained after controlling for symptom severity. (Empirical survey analysis; no matching study-type value exists.)
```

### Paper 10/44 — `P-A4407EC71D`
- **paper_id:** `P-A4407EC71D`
- **Title:** On trichotillomania and its hairy history
- **Authors:** Kim, W. B. (2014) · **Venue:** JAMA Dermatology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Citation only: seen in the reference list of Bradley and Ecks (JAMA Dermatology 150(11):1179). No abstract or text was seen, so no findings are reported.
```

### Paper 11/44 — `P-CABF050D99`
- **paper_id:** `P-CABF050D99`
- **Title:** The genetics of trichotillomania and excoriation disorder: A systematic review
- **Authors:** Reid, Madison (2024) · **Venue:** Comprehensive Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with excoriation disorder)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Across 109 studies, genetic factors appear important and may be partly shared across the OCD spectrum. No high-confidence specific risk gene is known.
```

### Paper 12/44 — `P-5267AD16A9`
- **paper_id:** `P-5267AD16A9`
- **Title:** Tourette's syndrome, trichotillomania, and obsessive-compulsive disorder: how closely are they related?
- **Authors:** Ferrão YA, Miguel E, Stein DJ (2009) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with obsessive-compulsive disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 71 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The question of whether Tourette's syndrome (TS) and trichotillomania (TTM) are best conceptualized as obsessive-compulsive spectrum disorders was raised by family studies demonstrating a close relationship between TS and obsessive-compulsive disorder (OCD), and by psychopharmacological research indicating that both TTM and OCD respond more robustly to clomipramine than to desipramine. A range of studies have subsequently allowed comparison of the phenomenology, psychobiology, and management of TS and TTM, with that of OCD. Here we briefly review this literature. The data indicate that there is significant psychobiological overlap between TS and OCD, supporting the idea that TS can be conceptualized as an OCD spectrum disorder. TTM and OCD have only partial overlap in their phenomenology and psychobiology, but there are a number of reasons for why it may be useful to classify TTM and other habit disorders as part of the obsessive-compulsive spectrum of disorders.
```

### Paper 13/44 — `P-60036E81DF`
- **paper_id:** `P-60036E81DF`
- **Title:** Awareness Enhancing and Monitoring Device plus Habit Reversal in the Treatment of Trichotillomania: An Open Feasibility Trial
- **Authors:** Himle JA, Bybee D, O'Donnell LA, Weaver A et al. (2018) · **Venue:** Journal of obsessive-compulsive and related disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Habit Reversal Therapy (HRT) is helpful for many persons suffering from trichotillomania. However successful habit reversal therapy requires awareness of hair pulling behaviors. Available methods to monitor hair pulling behaviors are less than ideal, particularly when sufferers are unaware of their pulling-related behaviors. This open feasibility trial included 20 persons with trichotillomania who were treated with nine weeks of HRT with experienced clinicians following a well-established HRT protocol. HRT was augmented with an electronic Awareness Enhancing and Monitoring Device (AEMD) designed to alert users of hand to head contact and to monitor the frequency of pulling-related behaviors. The AEMD included a neck unit and two wrist units, each equipped with vibrating alert functions. The results of the open trial revealed significant improvements in trichotillomania symptoms as measured by clinician and self-report rating scales. Most participants met study criteria for HRT completion and treatment effects were large. Participants reported that the AEMD, when operational, was effective in alerting participants to TTM-related behaviors. The monitoring function of the AEMD did not operate as designed. Subjective feedback focused on the AEMD concept was positive but AEMD reliability problems and complaints about the wearability the units were common. Recommendations for AEMD design modifications were included.

METHOD:
ParticipantsParticipants were 4 men and 17 women aged 19–53 (M = 31.67, SD = 9.37) who met diagnostic criteria for TTM and other study-related inclusion criteria. Participants were recruited through the usual clinical flow of TTM patients seeking treatment at the University of Michigan Anxiety Disorders Program (ADP) and through an advertising initiative. ADP is a clinic designed to serve adults with a range of disorders including trichotillomania.All participants must have experienced active hair pulling over the month prior to enrollment, had noticeable hair loss, and experienced significant distress related to TTM. Only potential participants who primarily pulled from the head area were included since the AEMD used in this study was designed only for those who pull from the head. Participants taking medications were included and no attempt was made to modify the use of their medication throughout the trial. Participants with either current HRT or a past history of at least 5 sessions of HRT were excluded given that the purpose of this trial was not to evaluate the utility of the AEMD for treatment-resistant TTM. Participants were asked to restrict all psychotherapy for TTM during the active phase of the study and throughout the follow-up period. Medication use was not restricted during the follow-up period.Exclusion criteria were the presence of any of the following: the inability to read/write English, current substance use diagnosis, chronic neurological disorder (other than chronic tics), mental retardation, schizophrenia and other psychotic disorders, bipolar I disorder, or prominent suicidal/homicidal ideation with imminent risk.Assessment and MeasuresParticipants were assessed at baseline, at the end of the 9-session treatment, and at 12-weeks post-treatment.Clinical DiagnosesThe primary diagnostic measure was the Structured Clinical Interview (SCID) for DSM-IV Axis-I Disorders – Patient Edition (First, Spitzer, Gibbon, & Williams, 1995). The SCID does not include questions about TTM. Hence, the SCID was supplemented with the Trichotillomania Diagnostic Interview (Rothbaum & Ninan, 1994) modified to fit DSM-IV criteria for TTM. Although no psychometric information is available regarding this diagnostic instrument, it allows for careful review of the DSM-5 diagnostic criteria and is modeled after the SCID.DemographicsDemographic information including gender, date of birth, race/ethnicity, educational level, family characteristics, and other relevant variables were collected at baseline.Measures of TTM symptomsThe AEMD was designed to provide baseline and treatment frequencies of hand-to-head contact. The AEMD was also designed for patient self-characterization of hand to head alerts as an a
```

### Paper 14/44 — `P-05BDEF28F5`
- **paper_id:** `P-05BDEF28F5`
- **Title:** Sex Differences in Age at Onset and Presentation of Trichotillomania and Trichobezoar: A 120-Year Systematic Review of Cases
- **Authors:** Snorrason I, Ricketts EJ, Stein AT, Thamrin H et al. (2022) · **Venue:** Child psychiatry and human development
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Trichotillomania (hair-pulling disorder) has high female preponderance. It has been suggested that onset in early childhood represents a distinct developmental subtype that is characterized by higher prevalence of males compared to later onset cases. However, the empirical literature is scarce. We conducted a systematic review of case reports to examine the distribution of age at onset/presentation in males and females with trichotillomania or trichobezoar (a mass of hair in the gastrointestinal tract resulting from ingesting hair). We identified 1065 individuals with trichotillomania and 1248 with trichobezoar. In both samples, males, compared to females, had earlier age at presentation and greater proportion of cases in early childhood. These sex differences remained after potential confounding variables were accounted for. The results showed similar sex differences for age at onset, which was reported in 734 and 337 of the trichotillomania and trichobezoar cases, respectively. The findings may reflect neurodevelopmental underpinnings in early childhood trichotillomania.
```

### Paper 15/44 — `P-6539514C14`
- **paper_id:** `P-6539514C14`
- **Title:** Trichotillomania and skin-picking: a phenomenological comparison
- **Authors:** Lochner C, Simeon D, Niehaus DJ, Stein DJ (2002) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `phenomenology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 77 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although trichotillomania and pathological skin-picking are both characterized by repetitive self-injurious stereotypic behaviors, the former is classified as an impulse control disorder, while the latter is not given a specific diagnostic category in the Diagnostic and Statistical Manual of Mental Disorders (4th edition) [APA, 1994]. There are, however, few empirical data on phenomenological similarities and differences between these disorders. Patients with trichotillomania and pathological skin-picking were compared in terms of several demographic (age, gender), clinical (comorbid axis I and II disorders), and personality variables. Trichotillomania and pathological skin-picking were very similar in demographics, psychiatric comorbidity, and personality dimensions. Dissociative symptoms may be more common in trichotillomania than in pathological skin-picking. These data support the concept of phenomenological overlap between trichotillomania and pathological skin-picking. Future work to assess the implications of overlap for clinical evaluation and intervention in the two conditions may be useful.
```

### Paper 16/44 — `P-F704C8D268`
- **paper_id:** `P-F704C8D268`
- **Title:** A neuropsychological comparison of obsessive-compulsive disorder and trichotillomania
- **Authors:** Chamberlain SR, Fineberg NA, Blackwell AD, Clark L et al. (2007) · **Venue:** Neuropsychologia
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with obsessive-compulsive disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 141 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Obsessive-compulsive disorder (OCD) and trichotillomania (compulsive hair-pulling) share overlapping co-morbidity, familial transmission, and phenomenology. However, the extent to which these disorders share a common cognitive phenotype has yet to be elucidated using patients without confounding co-morbidities. Aim To compare neurocognitive functioning in co-morbidity-free patients with OCD and trichotillomania, focusing on domains of learning and memory, executive function, affective processing, reflection-impulsivity and decision-making. Method Twenty patients with OCD, 20 patients with trichotillomania, and 20 matched controls undertook neuropsychological assessment after meeting stringent inclusion criteria. Results Groups were matched for age, education, verbal IQ, and gender. The OCD and trichotillomania groups were impaired on spatial working memory. Only OCD patients showed additional impairments on executive planning and visual pattern recognition memory, and missed more responses to sad target words than other groups on an affective go/no-go task. Furthermore, OCD patients failed to modulate their behaviour between conditions on the reflection-impulsivity test, suggestive of cognitive inflexibility. Both clinical groups showed intact decision-making and probabilistic reversal learning. Conclusions OCD and trichotillomania shared overlapping spatial working memory problems, but neuropsychological dysfunction in OCD spanned additional domains that were intact in trichotillomania. Findings are discussed in relation to likely fronto-striatal neural substrates and future research directions.
```

### Paper 17/44 — `P-1CEFC951A9`
- **paper_id:** `P-1CEFC951A9`
- **Title:** Trichotillomania: neurobiology and treatment
- **Authors:** Chamberlain SR, Odlaug BL, Boulougouris V, Fineberg NA et al. (2009) · **Venue:** Neuroscience and biobehavioral reviews
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `psychology_therapy` | **Design Hint:** `historical` | **Citations:** 72 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Trichotillomania is a disorder characterized by repetitive hair pulling, leading to noticeable hair loss and functional impairment. This paper provides an overview of what is known of trichotillomania from several perspectives. We begin by considering historical descriptions of hair pulling that ultimately contributed to the inclusion of trichotillomania as a formal diagnostic entity in the Diagnostic and Statistical Manual. Psychological factors involved in the mediation of symptoms are examined, including positive and negative reinforcement. The relationships between trichotillomania, other body-focused repetitive behaviours, and disorders of the putative obsessive-compulsive (OC) spectrum are surveyed. The review then explores findings from the available controlled treatment trials that utilized psychotherapy, pharmacotherapy, or both. Neural circuitry involved in the manifestation of hair pulling is then identified by considering data from animal models of the condition, along with neurocognitive and neuroimaging results from patients. Finally, we highlight important areas for future neurobiological and treatment research.
```

### Paper 18/44 — `P-7CFF836D62`
- **paper_id:** `P-7CFF836D62`
- **Title:** Age and gender correlates of pulling in pediatric trichotillomania
- **Authors:** Panza KE, Pittenger C, Bloch MH (2013) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 47 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Our goals were to examine clinical characteristics and age and gender correlates in pediatric trichotillomania. Method A total of 62 children (8-17 years of age) were recruited for a pediatric trichotillomania treatment trial and characterized using structured rating scales of symptoms of hairpulling and common comorbid conditions. We analyzed the association between qualitative and quantitative characteristics of pulling, comorbidities, and age and gender. We also examined the type of treatments these children previously received in the community. Results We found lower rates of comorbid depression and anxiety disorders than have been reported in adult trichotillomania samples. Focused hairpulling significantly increased with age, whereas automatic pulling remained constant. Older children with hairpulling experienced more frequent urges and a decreased ability to refrain from pulling. Female participants reported greater distress and impairment associated with hairpulling, even though the severity of pulling did not differ from that of male participants. Conclusion These results confirm several findings from the Children and Adolescent Trichotillomania Impact Project (CA-TIP). Our cross-sectional findings suggest there may be a developmental progress of symptoms in trichotillomania. Children appeared to develop more focused pulling, to become more aware of their urges, and to experience more frequent urges to pull, as they get older. Although these are important findings, they need to be confirmed in prospective longitudinal studies.
```

### Paper 19/44 — `P-226CCC010D`
- **paper_id:** `P-226CCC010D`
- **Title:** The relationship of obsessive-compulsive disorder to possible spectrum disorders: results from a family study
- **Authors:** Bienvenu OJ, Samuels JF, Riddle MA, Hoehn-Saric R et al. (2000) · **Venue:** Biological psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (obsessive-compulsive disorder) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 295 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The familial relationship between obsessive-compulsive disorder (OCD) and "obsessive-compulsive spectrum" disorders is unclear. This study investigates the relationship of OCD to somatoform disorders (body dysmorphic disorder [BDD] and hypochondriasis), eating disorders (e.g., anorexia nervosa and bulimia nervosa), pathologic "grooming" conditions (e.g., nail biting, skin picking, trichotillomania), and other impulse control disorders (e.g., kleptomania, pathologic gambling, pyromania) using blinded family study methodology. Methods Eighty case and 73 control probands, as well as 343 case and 300 control first-degree relatives, were examined by psychiatrists or Ph.D. psychologists using the Schedule for Affective Disorders and Schizophrenia-Lifetime Anxiety version. Two experienced psychiatrists independently reviewed all diagnostic information and made final consensus diagnoses using DSM-IV criteria. Results Body dysmorphic disorder, hypochondriasis, any eating disorder, and any grooming condition occurred more frequently in case probands. In addition, BDD, either somatoform disorder, and any grooming condition occurred more frequently in case relatives, whether or not case probands also had the same diagnosis. Conclusions These findings indicate that certain somatoform and pathologic grooming conditions are part of the familial OCD spectrum. Though other "spectrum" conditions may resemble OCD, they do not appear to be important parts of the familial spectrum.
```

### Paper 20/44 — `P-1E2D2A6292`
- **paper_id:** `P-1E2D2A6292`
- **Title:** Trichotillomania: a perspective synthesised from neuroscience and lived experience
- **Authors:** Mackay CE (2023) · **Venue:** BMJ mental health
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 5 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Trichotillomania, or hair-pulling disorder, is one of a family of disorders called body-focused repetitive behaviours (BFRBs), which also include disordered skin-picking (dermotillomania) and nail-biting (onychophagia). The disorders affect 1%–2% of the population, cause high levels of distress and have high levels of comorbidity with other psychiatric diagnoses. The key facts and figures are briefly reviewed and some important points are further explored: (1) BFRBs are associated with psychological distress, but are distinct from other diagnoses, (2) The pathological behaviours mirror excessive self-grooming behaviours in other species, and may relate to immune-system mediated feedback loops, and (3) The resulting behaviours are stigmatised and cause intense shame and isolation for those who suffer, which might in itself maintain the feedback loop. These observations lead to the hypothesis that the core disorder is one of pathological grooming, which may have a basis in an immune response, with shame being both a consequence and a maintainer of the disorder. The major barrier to testing the hypotheses and potential interventions remains the stigma that keeps these disorders, and those who suffer from them, in the shadows.

A BRIEF REVIEW OF FACTS AND FIGURES:
A comprehensive review of the state of our understanding of trichotillomania is available here1 and is updated here.2 In brief, people who suffer from trichotillomania have irresistible urges to pull out their hair. The sites most commonly affected are the scalp, eyelashes and eyebrows, although any body hair can be targeted, and pulling from multiple sites is common.3 Triggers vary between individuals, with some describing sensory, emotional and cognitive precursors to the pulling behaviour, but many individuals describe being unaware of either the urge to pull or even the pulling behaviour itself, with some even reporting pulling in their sleep.3 Large population surveys do not typically include questions related to disordered hair-pulling, so the only evidence we have for prevalence comes from relatively small samples, often of USA-based university students giving prevalence estimates of between 0.5%–2%.1 One moderately sized community sample (n=10 169) estimated a prevalence of 1.7%,4 which would represent as many as 1.1 million people in the UK. Although samples of treatment/support-seeking individuals have around a 4:1 ratio of women to men,5 the community surveys suggest that disordered hair-pulling affects men and women equally.4 Interestingly, hair-pulling disorders appear to be equally prevalent across cultures and do not differentiate according to socioeconomic status or education level.4 People with these disorders suffer significant impacts to their quality of life. The Trichotillomania Impact Project surveyed 1697 people who self-reported symptoms consistent with a clinical diagnosis of trichotillomania.3 They reported high levels of distress (5.1/7) and mild to moderate impacts on quality of life across social, occupational, academic and psychological domains. Despite this, the majority of patients never seek treatment, and the majority of those who do find that their healthcare provider knows little or nothing about the disorder.3 A range of behavioural and pharmacological treatments have been trialled, mostly in very low numbers of participants. A 2007 review of all available trials from 1980 to 20065 contained a total of 240 participants across 13 trials. More recent reviews of both behavioural6 and pharmacological7 therapies suggest that there is some benefit from habit-reversal based therapy, but that there is little support for any beneficial effects of SSRIs or antipsychotics. Some single placebo controlled RCTs of repurposed agents look more promising.2 For example, a recent RCT of a glutamate modulator (memantine) in 100 adults with either trichotillomania or skin-picking disorder yielded promising results, with 60.5% of the memantine group reporting much improved symptoms after 8 weeks of treatment, relative to only 8.3% of the placebo group.8 Comorbidities are common, particularly with anxiety disorders (55%), depression (43%), obs
```

### Paper 21/44 — `P-82DF52265A`
- **paper_id:** `P-82DF52265A`
- **Title:** Prevalence and gender distribution of trichotillomania: A systematic review and meta-analysis
- **Authors:** Thomson HA, Farhat LC, Olfson E, Levine JLS et al. (2022) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Epidemiological studies have provided varying prevalence estimates of trichotillomania (TTM) and other hair-pulling behaviors. We performed a systematic review and meta-analysis to provide data-driven prevalence estimates of TTM and hair-pulling. PubMed, PsycInfo and Embase were searched on June 2020 (updated in November 2021). Studies reporting the frequency of TTM defined by Diagnostic and Statistical Manual of Mental Disorders (DSM) criteria or hair-pulling behaviors were included. Prevalence data was extracted for both genders, and female-to-male odds ratios (OR) were computed for TTM and any hair-pulling behaviors. Data were pooled through random-effects meta-analyses. Of the 713 records identified through database searches, 30 studies involving 38,526 participants were included. Meta-analyses indicated TTM had a prevalence of 1.14% (95% CI 0.66%, 1.96%), while any hair-pulling behavior had a prevalence of 8.84% (95% CI 6.33%, 12.20%). Meta-analyses demonstrated females were at an increased risk of any hair-pulling when noticeable hair loss was required (OR = 2.23, 95% CI 1.60, 3.10, p 2 = 28%, p = 0.15), although there was considerable heterogeneity across studies. This study demonstrates that TTM impacts ∼1% of the population, while general hair-pulling behaviors affects ∼8%, highlighting the significant public health impact of this understudied condition. Additional research should clarify the gender distribution of TTM in epidemiological samples.
```

### Paper 22/44 — `P-DC2AC80048`
- **paper_id:** `P-DC2AC80048`
- **Title:** Pharmacological and behavioral treatment for trichotillomania: An updated systematic review with meta-analysis
- **Authors:** Farhat LC, Olfson E, Nasir M, Levine JLS et al. (2020) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 61 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Trichotillomania (TTM) is a difficult-to-treat psychiatric condition with no first-line medications approved by the Food and Drug Administration. Individuals with TTM often feel that clinicians know little about this disorder. Here, we present an updated meta-analysis of randomized controlled trials (RCTs) examining treatments for TTM. Methods Pubmed, PsychINFO, Embase, and CENTRAL were searched with the terms "Trichotillomania OR Hair Pulling Disorder" to identify randomized controlled clinical trials evaluating treatments for TTM. Results Twenty-four trials involving 26 comparisons and 857 participants were included in this meta-analysis. Behavioral therapy with habit-reversal training components (BT-HRT) demonstrated a large benefit compared to control conditions (standardized mean difference [SMD] [95% CI] = -1.22 [-1.71, -0.73], p Conclusions BT-HRT has demonstrated the largest treatment effects and has the strongest evidence base for reducing TTM symptoms. In contrast, several pharmacological agents have demonstrated efficacy in single randomized clinical trials that would benefit from replication. Additional trials are needed to identify other effective medications for TTM and determine the relative efficacy of available agents.
```

### Paper 23/44 — `P-E29FBE2837`
- **paper_id:** `P-E29FBE2837`
- **Title:** The Potential of <i>N</i>-Acetylcysteine for Treatment of Trichotillomania, Excoriation Disorder, Onychophagia, and Onychotillomania: An Updated Literature Review
- **Authors:** Lee DK, Lipner SR (2022) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Trichotillomania (TTM), excoriation disorder, onychophagia, and onychotillomania are categorized as body focused repetitive behavior (BFRB) disorders, causing damage to the skin, hair, and/or nails with clinically significant psychosocial consequences. Currently, there are no standardized treatments for these compulsive, self-induced disorders. Studies on treatment of these disorders using psychotropic drugs (i.e., selective serotonin reuptake inhibitors, tricyclic antidepressants, anticonvulsants) have shown variable efficacy. Recently, there is a growing interest in N -acetylcysteine (NAC) for treating BFRBs. NAC is a glutamate modulator that has shown promise in successfully reducing the compulsive behaviors in BFRB disorders. This article provides an updated review of the literature on the use of NAC in TTM, excoriation disorder, onychophagia, and onychotillomania. Methods Relevant articles were searched in the PubMed/MEDLINE database. Results Twenty-four clinical trials, retrospective cohort studies, and case reports assessing the efficacy of NAC in TTM, excoriation disorder, and onychophagia were included. No studies for onychotillomania were found in our search. Conclusions Although NAC has proven successful for treatment of BFRB disorders, data is derived from few clinical trials and case reports assessing small numbers of patients. Larger studies with longer durations are needed to fully establish the efficacy of NAC in these disorders.
```

### Paper 24/44 — `P-9ACA0F51E7`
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

### Paper 25/44 — `P-31D2A0E8AF`
- **paper_id:** `P-31D2A0E8AF`
- **Title:** A qualitative study exploring the role of perfectionism in trichotillomania
- **Authors:** Zarandi AL, Millar JFA, Waites E, Stevenson JL (2025) · **Venue:** Psychology and psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Trichotillomania (TTM) is a condition in which individuals repeatedly pull out their hair despite adverse consequences. Several models have suggested underlying processes, with a central feature of hairpulling being an external means to regulate internal states. The frustrated action model suggests that certain affective states arise from perfectionistic beliefs and an overactive, overprepared style of planning, triggering episodes of hairpulling. To date, there is limited research investigating perfectionism in people with TTM. The current study investigated the experiences of hairpulling behaviour in people with TTM, with specific attention given to perfectionism. Design A qualitative methodology was employed. Method Twenty participants completed online screening questionnaires and were interviewed via an online communication platform. Data were analysed using reflexive thematic analysis. Results The findings identified the role and development of maladaptive perfectionism in hairpulling. Furthermore, a maintenance cycle is proposed, in which hairpulling is maintained via the positive function it plays in preventing confirmation of self-critical cognitions. Conclusions The results indicate that interventions targeting perfectionism specifically in individuals with TTM could be beneficial. Furthermore, clinicians should be sensitive to the positive functions that hairpulling can serve for people with TTM.
```

### Paper 26/44 — `P-AC35A874B3`
- **paper_id:** `P-AC35A874B3`
- **Title:** Treating trichotillomania: a meta-analysis of treatment effects and moderators for behavior therapy and serotonin reuptake inhibitors
- **Authors:** McGuire JF, Ung D, Selles RR, Rahman O et al. (2014) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 79 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Few randomized controlled trials (RCTs) exist examining the efficacy of behavior therapy (BT) or serotonin reuptake inhibitors (SRIs) for the treatment of trichotillomania (TTM), with no examination of treatment moderators. The present meta-analysis synthesized the treatment effect sizes (ES) of BT and SRI relative to comparison conditions, and examined moderators of treatment. A comprehensive literature search identified 11 RCTs that met inclusion criteria. Clinical characteristics (e.g., age, comorbidity, therapeutic contact hours), outcome measures, treatment subtypes (e.g., SRI subtype, BT subtype), and ES data were extracted. The standardized mean difference of change in hair pulling severity was the outcome measure. A random effects meta-analysis found a large pooled ES for BT (ES = 1.41, p < 0.001). BT trials with greater therapeutic contact hours exhibited larger ES (p = 0.009). Additionally, BT trials that used mood enhanced therapeutic techniques exhibited greater ES relative to trials including only traditional BT components (p = 0.004). For SRI trials, a random effects meta-analysis identified a moderate pooled ES (ES = 0.41, p = 0.02). Although clomipramine exhibited larger ES relative to selective serotonin reuptake inhibitors, the difference was not statistically significant. Publication bias was not identified for either treatment. BT yields large treatment effects for TTM, with further examination needed to disentangle confounded treatment moderators. SRI trials exhibited a moderate pooled ES, with no treatment moderators identified. Sensitivity analyses highlighted the need for further RCTs of SRIs, especially among youth with TTM.
```

### Paper 27/44 — `P-E2FD1D041C`
- **paper_id:** `P-E2FD1D041C`
- **Title:** Styles of pulling in trichotillomania: exploring differences in symptom severity, phenomenology, and functional impact
- **Authors:** Flessner CA, Conelea CA, Woods DW, Franklin ME et al. (2008) · **Venue:** Behaviour research and therapy
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 59 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Previous research has examined possible phenomenological differences between "focused" (i.e., with a compulsive quality) and "automatic" (i.e., with decreased awareness) pulling associated with trichotillomania (TTM), but these constructs have not been assessed using psychometrically sound measures. In the current study, differences in TTM severity, phenomenology, comorbid psychiatric symptoms, and functional impact were examined across individuals with varying combinations of "focused" and "automatic" pulling styles. Participants aged 18 and older were recruited via an internet-based survey. Those meeting inclusion criteria and completing the Milwaukee Inventory for Subtypes of Trichotillomania-Adult Version (MIST-A; n=1545) were classified as either high- or low-focused and either high- or low-automatic based on scores obtained from the focused and automatic scales of the MIST-A using a median split procedure. Results showed some significant differences between pulling styles. For example, "high-automatic" pullers reported more severe TTM and greater stress than "low-automatic" pullers, and "high-focused" pullers reported more severe TTM, greater stress and depression, and greater functional impact than "low-focused" pullers. Subsequent analyses suggest that, in comparison to individuals experiencing low levels of both automatic and focused pulling, those experiencing high levels of each pulling style reported greater severity, psychological impact, and functional impact. Clinical and research implications, study limitations, and future areas of research are discussed.
```

### Paper 28/44 — `P-2FD82C2B1D`
- **paper_id:** `P-2FD82C2B1D`
- **Title:** Reward processing in trichotillomania and skin picking disorder
- **Authors:** Grant JE, Peris TS, Ricketts EJ, Bethlehem RAI et al. (2022) · **Venue:** Brain imaging and behavior
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Trichotillomania (hair pulling disorder) and skin picking disorder are common and often debilitating mental health conditions, grouped under the umbrella term of body focused repetitive behaviors (BFRBs). Although the pathophysiology of BFRBs is incompletely understood, reward processing dysfunction has been implicated in the etiology and sustention of these disorders. The purpose of this study was to probe reward processing in BFRBs. 159 adults (125 with a BFRB [83.2% (n = 104) female] and 34 healthy controls [73.5% (n = 25) female]) were recruited from the community for a multi-center between-group comparison using a functional imaging (fMRI) monetary reward task. Differences in brain activation during reward anticipation and punishment anticipation were compared between BFRB patients and controls, with stringent correction for multiple comparisons. All group level analyses controlled for age, sex and scanning site. Compared to controls, BFRB participants showed marked hyperactivation of the bilateral inferior frontal gyrus (pars opercularis and pars triangularis) compared to controls. In addition, BFRB participants exhibited increased activation in multiple areas during the anticipation of loss (right fusiform gyrus, parahippocampal gyrus, cerebellum, right inferior parietal lobule; left inferior frontal gyrus). There were no significant differences in the win-lose contrast between the two groups. These data indicate the existence of dysregulated reward circuitry in BFRBs. The identified pathophysiology of reward dysfunction may be useful to tailor future treatments.
```

### Paper 29/44 — `P-FF474986B0`
- **paper_id:** `P-FF474986B0`
- **Title:** N-Acetylcysteine in the treatment of pediatric trichotillomania: a randomized, double-blind, placebo-controlled add-on trial
- **Authors:** Bloch MH, Panza KE, Grant JE, Pittenger C et al. (2013) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `rct` | **Citations:** 95 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To examine the efficacy of N-acetylcysteine (NAC) for the treatment of pediatric trichotillomania (TTM) in a double-blind, placebo-controlled, add-on study. Method A total of 39 children and adolescents aged 8 to 17 years with pediatric trichotillomania were randomly assigned to receive NAC or matching placebo for 12 weeks. Our primary outcome was change in severity of hairpulling as measured by the Massachusetts General Hospital-Hairpulling Scale (MGH-HPS). Secondary measures assessed hairpulling severity, automatic versus focused pulling, clinician-rated improvement, and comorbid anxiety and depression. Outcomes were examined using linear mixed models to test the treatment×time interaction in an intention-to-treat population. Results No significant difference between N-acetylcysteine and placebo was found on any of the primary or secondary outcome measures. On several measures of hairpulling, subjects significantly improved with time regardless of treatment assignment. In the NAC group, 25% of subjects were judged as treatment responders, compared to 21% in the placebo group. Conclusions We observed no benefit of NAC for the treatment of children with trichotillomania. Our findings stand in contrast to a previous, similarly designed trial in adults with TTM, which demonstrated a very large, statistically significant benefit of NAC. Based on the differing results of NAC in pediatric and adult TTM populations, the assumption that pharmacological interventions demonstrated to be effective in adults with TTM will be as effective in children, may be inaccurate. This trial highlights the importance of referring children with TTM to appropriate behavioral therapy before initiating pharmacological interventions, as behavioral therapy has demonstrated efficacy in both children and adults with trichotillomania.
```

### Paper 30/44 — `P-75B77ED832`
- **paper_id:** `P-75B77ED832`
- **Title:** Exploring the lived experiences of individuals with trichotillomania: a descriptive phenomenological study
- **Authors:** Banafshi Z, Khatony A (2025) · **Venue:** BMC psychology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `lived_experience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Trichotillomania (TTM) is a common psychiatric disorder characterized by a recurrent, irresistible urge to pull out one's hair. This disorder has widespread adverse physical, psychological, social, and emotional effects on the lives of those affected, yet these experiences are under-documented. This study aimed to explore the lived experiences of individuals with TTM in Iran. Methods In this phenomenological study, 12 individuals with TTM (with a mean age of 26.1 ± 6.3 and consisting of seven women and five men) were selected using purposive sampling. Data were collected through in-depth semi-structured interviews and analyzed using Colaizzi's seven-step method. Lincoln and Guba's (2004) criteria were used to ensure trustworthiness, and data management was performed using MAXQDA 2020 software. Results The experiences of individuals with TTM were categorized into six main themes and 23 sub-themes. The main themes included The Compulsion Loop - Trapped in Repetitive Urges, Emotional Struggles, Identity and Socio-Cultural Pressures, The Body as Battlefield - Physical and Psychological Consequences, Journey Towards Recovery and Barriers to the path of recovery. Conclusion Individuals with TTM experience intense internal conflict with wide-ranging psychological and social consequences. They are trapped in this destructive behavior due to the immediate gratification derived from hair pulling and tend to conceal the disorder due to social stigma. While some individuals improve through self-regulation and coping strategies such as cognitive behavioral therapy and habit reversal training, others become trapped in a cycle of failure through self-sabotaging defense mechanisms. Increased public awareness, psychosocial support, and the provision of effective therapeutic interventions, such as cognitive behavioral therapy and habit reversal training, are recommended to facilitate the recovery process for these individuals.
```

### Paper 31/44 — `P-E0B6AC5DA9`
- **paper_id:** `P-E0B6AC5DA9`
- **Title:** Diagnostic Accuracy of Trichoscopy in Trichotillomania: A Systematic Review
- **Authors:** Kaczorowska A, Rudnicka L, Stefanato CM, Waskiel-Burnat A et al. (2021) · **Venue:** Acta dermato-venereologica
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Trichotillomania is formally classified as a mental health disorder, but it is commonly diagnosed by dermatologists. The aim of this systematic review is to assess the diagnostic value of trichoscopy in diagnosing trichotillomania. The analysis identified the 7 most specific trichoscopic features in trichotillomania. These features had the following prevalence and specificity: trichoptilosis (57.5%; 73/127 and 97.5%, respectively), v-sign (50.4%; 63/125 and 99%), hook hairs (43.1%; 28/65 and 100%), flame hairs (37.1%; 52/140 and 96.5%), coiled hairs (36.8%; 46/125 and 99.6%), tulip hairs (36.4%; 28/77 and 89.6%), and hair powder (35.6%; 42/118 and 97.9%). The 2 most common, but least specific, features were broken hairs and black dots. In conclusion, trichoscopy is a reliable new diagnostic method for hair loss caused by hair pulling. Trichoscopy should be included as a standard procedure in the differential diagnosis of trichotillomania in clinical practice.
```

### Paper 32/44 — `P-EE3E0112D6`
- **paper_id:** `P-EE3E0112D6`
- **Title:** Systematic review: pharmacological and behavioral treatment for trichotillomania
- **Authors:** Bloch MH, Landeros-Weisenberger A, Dombrowski P, Kelmendi B et al. (2007) · **Venue:** Biological psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 133 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Trichotillomania is a psychiatric condition characterized by compulsive hair pulling. Three interventions have been studied in the treatment of trichotillomania: habit-reversal therapy (HRT) and pharmacotherapy with either selective-serotonin reuptake inhibitors (SSRI) or clomipramine. This systematic review compared the efficacy of these interventions in blinded, randomized clinical trials. The electronic databases of Medline, Premedline, PsychINFO, Embase, and the Cochrane Central Register of Controlled Trials were searched for relevant trials using the search terms "trichotillomania" or "hair pulling." Trials were eligible for inclusion if they compared habit-reversal therapy, SSRI pharmacotherapy, or clomipramine pharmacotherapy to each other or placebo and employed randomization and blinded assessment of outcome. Our primary outcome measure was mean change in trichotillomania severity. The summary statistic was standardized mean difference. Seven studies were eligible for inclusion in this review. Overall, meta-analysis demonstrated that habit-reversal therapy (effect size [ES] = -1.14, 95% confidence interval [CI] = -1.89, -.38) was superior to pharmacotherapy with clomipramine (ES = -.68, 95% CI = -1.28, -.07) or SSRI (ES = .02, 95% CI = -.32, .35). Clomipramine was more efficacious than placebo, while there was no evidence to demonstrate that SSRI are more efficacious than placebo in the treatment of trichotillomania. Future studies on trichotillomania should seek to determine if HRT can demonstrate efficacy against more rigorous control conditions that account for non-specific effects of therapy and determine if HRT can be an effective intervention for trichotillomania beyond the few sites where it is currently practiced in research studies. Future therapy and pharmacotherapy studies in trichotillomania should employ larger sample sizes and intention-to-treat analysis and seek to validate clinical rating scales of trichotillomania severity.
```

### Paper 33/44 — `P-535A9E30F3`
- **paper_id:** `P-535A9E30F3`
- **Title:** The Role of Online Support Groups in the Management of Trichotillomania Symptoms
- **Authors:** Jenkins D, Roomaney R (2026) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Many individuals with trichotillomania find themselves unable to access effective treatment and are forced to manage symptoms independently. Support groups play an important role in symptom management. Aims This qualitative study aimed to explore experiences with online support groups among hair-pulling individuals (N = 20; 10 women, 7 men, 3 non-binary). Methods Data were collected online via semi-structured interviews. Reflexive thematic analysis yielded four themes: (1) group usage, (2) detrimental group effects, (3) group benefits, and (4) attitudes towards groups. Results A major advantage of online groups over in-person support was the ability for participants to join from home. Participants could join without having to share their appearances, bypassing much of the stigma associated with traditional treatment options. Few participants reported worsening symptoms after joining support groups which they attributed to re-exposure to pulling triggers, but most had positive views of their groups. Conclusions Support groups may play a beneficial role in the management of distress in chronic hair-pullers.
```

### Paper 34/44 — `P-E9163DEE9D`
- **paper_id:** `P-E9163DEE9D`
- **Title:** The association between trichotillomania symptoms and emotion regulation difficulties: A systematic review and meta-analysis
- **Authors:** Crowe E, Staiger PK, Bowe SJ, Rehm I et al. (2024) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Emotion regulation is postulated to play an important role in Trichotillomania (TTM). Whilst a growing number of studies have examined the relationship between emotion regulation difficulties and TTM symptoms, there have been no attempts to evaluate the overall strength of this association or the quality of the evidence base. Method This systematic review and meta-analysis aimed to synthesise findings from studies that have examined the relationship between emotion regulation difficulties and TTM symptoms, to inform future TTM treatment targets. We identified 17 studies that met inclusion criteria. From these studies, 32 correlation coefficients were extracted for meta-analysis. The Joanna Briggs Institute Checklist for Analytical Cross Sectional Studies was used to assess risk of bias amongst the included studies. Results There was a moderately sized association between TTM symptoms and ER difficulties, (r adjusted = 0.32, 95 % CI [0.28, 0.37], t = 15.58 (df = 11.86), p Limitations The data analysed was correlational, therefore causality was unable to be determined. Comorbidities were not able to be examined as a moderator. Conclusion This study provided a preliminary integration of the evidence and demonstrated that individuals with higher levels of TTM severity appear to exhibit decreased overall emotion regulation abilities and strategies.
```

### Paper 35/44 — `P-979BB32F90`
- **paper_id:** `P-979BB32F90`
- **Title:** The Phenomenology of Hair Pulling Urges in Trichotillomania: A Comparative Approach
- **Authors:** Madjar S, Sripada CS (2016) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Trichotillomania is a disorder characterized by recurrent urges to pull out one's hair, but the experiential characteristics of hair pulling urges are poorly understood. This study used a comparative approach to understand the subjective phenomenology of hair pulling: participants with trichotillomania symptoms were asked about their hair pulling urges as well as their urges to eat unhealthy foods. Participants who reported experiencing problematic unhealthy food urges were identified and asked to compare the phenomenological characteristics of their hair pulling and unhealthy food urges across a variety of dimensions. Results revealed significant differences for only some urge properties measured, and differences that existed were small to moderate in magnitude. Qualitative comparisons of the two urges revealed situational characteristics of hair pulling that could explain these small to moderate differences between the two urges. We conclude that hair pulling urges may be more comparable to ordinary urges such as unhealthy food urges than one might expect, but that hair pulling urges may nevertheless be rated as slightly more severe due to situational characteristics of these urges. This conception may improve clinician and lay understanding of the condition, assist with destigmatization efforts, and facilitate the development of treatment strategies.
```

### Paper 36/44 — `P-43CFF0B463`
- **paper_id:** `P-43CFF0B463`
- **Title:** Neurobiology of subtypes of trichotillomania and skin picking disorder
- **Authors:** Grant JE, Bethlehem RAI, Chamberlain SR, Peris TS et al. (2023) · **Venue:** CNS spectrums
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `neuroscience` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Trichotillomania (TTM) and skin picking disorder (SPD) are common and often debilitating mental health conditions, grouped under the umbrella term of body-focused repetitive behaviors (BFRBs). Recent clinical subtyping found that there were three distinct subtypes of TTM and two of SPD. Whether these clinical subtypes map on to any unique neurobiological underpinnings, however, remains unknown. Methods Two hundred and fifty one adults [193 with a BFRB (85.5% [n = 165] female) and 58 healthy controls (77.6% [n = 45] female)] were recruited from the community for a multicenter between-group comparison using structural neuroimaging. Differences in whole brain structure were compared across the subtypes of BFRBs, controlling for age, sex, scanning site, and intracranial volume. Results When the subtypes of TTM were compared, low awareness hair pullers demonstrated increased cortical volume in the lateral occipital lobe relative to controls and sensory sensitive pullers. In addition, impulsive/perfectionist hair pullers showed relative decreased volume near the lingual gyrus of the inferior occipital-parietal lobe compared with controls. Conclusions These data indicate that the anatomical substrates of particular forms of BFRBs are dissociable, which may have implications for understanding clinical presentations and treatment response.
```

### Paper 37/44 — `P-768FBA4545`
- **paper_id:** `P-768FBA4545`
- **Title:** The child and adolescent trichotillomania impact project: descriptive psychopathology, comorbidity, functional impairment, and treatment utilization
- **Authors:** Franklin ME, Flessner CA, Woods DW, Keuthen NJ et al. (2008) · **Venue:** Journal of developmental and behavioral pediatrics : JDBP
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 73 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Trichotillomania (TTM) is associated with significant morbidity, comorbidity, and functional impairment in adults. Despite the fact that TTM is typically a pediatric onset disorder, important questions remain about its phenomenology, comorbid symptoms, functional impact, and treatment utilization in youth. The current study was designed to provide an initial description of these factors using a convenience sample. Method An internet-based survey. Results Surveys completed by 133 youth ages 10 to 17 were analyzed. Scalp hair was the most common pulling site, followed by eyelashes and eyebrows. The majority reported tension before pulling and gratification/relief immediately after pulling. Severity of anxiety and depressive symptoms were somewhat elevated, as measured by standard instruments, and correlated positively with the severity of TTM symptoms. Moderate impairment in social and academic functioning was reported. For those who had received treatment specifically for TTM, parent ratings indicated that few (17%) children and adolescents were either very much improved or much improved after intervention. Conclusions This study represents the largest survey of youth with TTM conducted thus far, and thus provides the most comprehensive description of TTM in youth to date. Limitations Data was obtained from an anonymous, Internet-based sample, and thus may not be generalizable to all youth with TTM.
```

### Paper 38/44 — `P-E92A557EE4`
- **paper_id:** `P-E92A557EE4`
- **Title:** Sociodemographic and clinical characteristics of 1,234 individuals diagnosed with trichotillomania in the Swedish National Patient Register
- **Authors:** Farhat LC, Isomura K, Fernández de la Cruz L, Sidorchuk A et al. (2025) · **Venue:** Scientific reports
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `epidemiology` | **Track:** `philosophy_epistemology` | **Design Hint:** `epidemiological_cohort` | **Citations:** 5 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Trichotillomania is an understudied, underrecognized, and difficult-to-treat psychiatric disorder that affects about 1–2% of the population, predominantly women. This study aimed to characterize the sociodemographic and clinical characteristics of a Swedish cohort of individuals with a diagnosis of trichotillomania assigned in specialist services across the country. Through the Swedish National Patient Register, we identified all individuals with an ICD-10 diagnosis of trichotillomania between January 1st, 1997 and December 31st, 2020. The cohort included 1,234 individuals, with a median age at first diagnosis of 25 years (interquartile range, 16–35). Most individuals were female (85%) and single (82%). Most (79%) individuals had a comorbid psychiatric disorder diagnosed during the study period. Anxiety-related disorders (65%), depressive disorders (48%), and neurodevelopmental disorders (39%) were the most frequent co-occurring diagnoses. Most (72%) individuals were dispensed psychotropic medications during the period ranging from 12 months prior to and 12 months after the first trichotillomania diagnosis. Antidepressants (58%), hypnotics/sedatives (36%), and anxiolytics (31%) were the most frequently dispensed medications. Altogether, the characteristics of individuals diagnosed with trichotillomania in Swedish specialist services were similar to those reported in previous literature, opening the possibility of register-based research into this underdiagnosed and understudied condition.

INTRODUCTION:
Trichotillomania, also known as hair-pulling disorder, is a psychiatric disorder characterized by poor control of, and sustained engagement in, hair pulling of one’s own hair, leading to hair loss and related distress and/or interference1,2. A recent systematic review and meta-analysis of population-based surveys estimated the average lifetime prevalence of the disorder to be between 1 and 2% of the general population, and likely slightly higher in women compared to men3. Those who live with this condition may experience impairments in social and academic or occupational functioning, as well as lower quality of life4,5. Unfortunately, trichotillomania remains surprisingly difficult to treat. Psychotherapeutic interventions have shown to be efficacious against waitlist in a few small randomized controlled trials, but the confidence around their effects is low and there are barriers to their effective implementation in the community4. There are no Food and Drug Administration-approved medications for hair-pulling symptoms6.Trichotillomania is considerably understudied, compared to other psychiatric disorders, including related conditions such as obsessive–compulsive disorder. To date, most studies of trichotillomania have been based on small samples recruited from research-active clinics7–11or Internet-based surveys4,12. Individuals with trichotillomania who respond to advertisements for participation in research studies may not be representative of the pool of individuals with trichotillomania who seek help for their hair-pulling behaviors. Therefore, it is unclear whether the findings from those studies are generalizable to the greater population of treatment-seeking individuals with trichotillomania. Studies with increased sample sizes and wider coverage of recruitment are needed in the field because the generalizability of findings from single-site recruitment efforts to the larger community remains a concern.Population-based registers from Nordic countries (e.g., Sweden and Denmark) have been leveraged to identify and characterize nationwide cohorts of individuals with various psychiatric disorders13 but, to our knowledge, trichotillomania has not been the focus of register-based research. In this study, we sought to identify a Swedish nationwide cohort of individuals diagnosed with trichotillomania in specialist services through the National Patient Register (NPR) and describe their sociodemographic and clinical (i.e., psychiatric comorbidities and dispensed psychotropic medications) characteristics. We predicted that the sociodemographic and clinical characteristics of this nationwide cohort from Sweden would
```

### Paper 39/44 — `P-458C861EC4`
- **paper_id:** `P-458C861EC4`
- **Title:** Drug Treatment of Trichotillomania (Hair-Pulling Disorder), Excoriation (Skin-picking) Disorder, and Nail-biting (Onychophagia)
- **Authors:** Sani G, Gualtieri I, Paolini M, Bonanni L et al. (2019) · **Venue:** Current neuropharmacology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 33 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Trichotillomania (TTM), excoriation (or skin-picking) disorder and some severe forms of onychophagia are classified under obsessive-compulsive and related disorders. There are different interacting neurotransmitter systems involved in the pathophysiology of impulse-control disorders, implicating noradrenaline, serotonin, dopamine, opioid peptides and glutamate, hence investigators focused on drugs able to act on these transmitters. Our aim was to critically review the efficacy of the drugs employed in impulse-control disorders. Methods We searched for controlled drug trials to treat TTM, excoriation, and/or nail-biting six databases (PubMed, Cochrane, Scopus, CINAHL, PsycINFO/PsycARTICLES, and Web of Science), using the search strategy: (trichotillomania OR "excoriation disorder" OR "face picking" OR "skin picking" OR "hair pulling" OR onychophagia OR "nail-biting") AND drug treatment on 12 March 2018 for all databases. We followed in our method of identifying relevant literature the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) statement. Results SSRIs and clomipramine are considered first-line in TTM. In addition, family members of TTM patients are often affected by obsessive-compulsive spectrum disorders. Other drugs used in the treatment of TTM are lamotrigine, olanzapine, N-Acetylcysteine, inositol, and naltrexone. Conclusion The treatment of TTM, excoriation disorder and nail-biting is still rather disappointing. Conjectures made from preclinical studies and the relative pathophysiological hypotheses found poor confirmations at a clinical level. There is a need for further studies and the integration of pharmacological and psychotherapeutic. Our results point to the need of integrating personalised medicine principles in the treatment of these patients.
```

### Paper 40/44 — `P-2FEAC60583`
- **paper_id:** `P-2FEAC60583`
- **Title:** Trichotillomania: a comprehensive behavioral model
- **Authors:** Mansueto CS, Stemberger RM, Thomas AM, Golomb RG (1997) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 65 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
As our knowledge of chronic hair pulling as neither rare nor benign has increased, so has the need for a comprehensive framework to guide our conceptualization of this disorder for both research and clinical work. Such a model is presented which incorporates (a) the varied antecedents that both cue the impulse to pull and facilitate pulling, (b) the wide array of behaviors involved in the actual pulling, and (c) the full range of consequences of pulling. The cyclical nature of pulling episodes is highlighted.
```

### Paper 41/44 — `P-8BFA9EC966`
- **paper_id:** `P-8BFA9EC966`
- **Title:** Prevalence, gender correlates, and co-morbidity of trichotillomania
- **Authors:** Grant JE, Dougherty DD, Chamberlain SR (2020) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Trichotillomania (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 88 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Trichotillomania is a mental health condition characterized by repetitive pulling out of one's hair, often leading to functional impairment and/or distress. A convenience sampling of 10,169 adults, aged 18-69 years, representative of the general US population, completed a survey to establish occurrence of trichotillomania, other mental health concerns, and impact of the illness. 175 (1.7%) identified as having current trichotillomania. Rates of trichotillomania did not differ significantly based on gender (1.8% of males and 1.7% of females). The mean age of onset for trichotillomania was 17.7 years. The mean age of onset differed significantly for males (mean 19.0 years) versus females (mean 14.8 years (p = 0.020). The average amount of distress reported due to trichotillomania was relatively high, and 79% of people with trichotillomania had one or more mental health comorbidities, the most common being anxiety/depressive disorders, OCD, PTSD, and ADHD. This study suggests trichotillomania is relatively common in the general population and typically characterized by moderate-high distress and high rates of comorbidity.
```

### Paper 42/44 — `P-D06BF0A46B`
- **paper_id:** `P-D06BF0A46B`
- **Title:** The phenomenology of hairpulling in a community sample
- **Authors:** Duke DC, Bodzin DK, Tavares P, Geffken GR et al. (2009) · **Venue:** Journal of anxiety disorders
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `phenomenology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 46 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Assessment and treatment of trichotillomania (TTM) has evolved substantially over the past decade. However, standardized assessment and empirically supported treatment for TTM is still in early stages of development. We proposed that information important to the ongoing evolution of assessment and treatment could be obtained through the study of hairpulling across its range of severity. Hairpulling phenomenology was assessed in a large community sample across its range of presentation. Although the estimated prevalence rate of .6% for TTM is congruent with past studies, the 1.2% prevalence estimated for clinically significant hairpulling suggests that the current diagnostic criteria are overly restrictive. Overall, hairpulling occurred at a rate of 6.5%, while age of onset was 15.92 years. Symptoms of depression, anxiety, and history of teasing were positively associated with hairpulling, while self-esteem was negatively related to hairpulling. Cognitions most commonly associated with hairpulling were "feels coarse" (53.3%), "doesn't feel right" (30.0%), "is curly" (26.7%), and "doesn't look right" (23.3%). Environments most commonly associated with hairpulling included "while reading" (38.9%), "while watching television" (37.0%), and "in class" (35.25). Applications of findings to assessment and intervention formulation are suggested, and limitations and future directions are discussed.
```

### Paper 43/44 — `P-57382F5CC5`
- **paper_id:** `P-57382F5CC5`
- **Title:** Reduced basal ganglia volumes in trichotillomania measured via morphometric magnetic resonance imaging
- **Authors:** O'Sullivan RL, Rauch SL, Breiter HC, Grachev ID et al. (1997) · **Venue:** Biological psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `neuroscience` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 105 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A morphometric magnetic resonance imaging (MRI) study compared volumes of brain structures in 10 female subjects with trichotillomania (repetitive hair-pulling) versus 10 normal controls matched for sex, age, handedness, and education. Three-dimensional MRI scans were blindly normalized and segmented using well-characterized semiautomated intensity and differential contour algorithms by signal intensity-frequency histograms. Consistent with one a priori hypothesis, left putamen volume was found to be significantly smaller in trichotillomania subjects as compared with normal matched controls. This is the first report of a structural brain abnormality in trichotillomania. Results are discussed in terms of putative relationships between trichotillomania, Tourette's syndrome, and obsessive-compulsive disorder.
```

### Paper 44/44 — `P-3861BE1F4E`
- **paper_id:** `P-3861BE1F4E`
- **Title:** Novel inflammatory targets for immunotherapies in pediatric patients with trichotillomania
- **Authors:** Kutuk MO, Tufan AE, Kilicaslan F, Mutluer T et al. (2020) · **Venue:** Immunobiology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Trichotillomania)
- **Discipline Hint:** `developmental_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Immune dysregulation may be important in the etiology of obsessive-compulsive and related disordersandbody-focusedrepetitivebehaviors, such as Trichotillomania (TTM). The role of inflammation and inflammatory markers in TTM has received relatively little attention. This study was aimed to determine the expression levels of inflammatory markers (i.e. IL-1β, IL-1α, IL-4, IL-6, IL-17, TNF-α and TGF-β) in peripheral blood mononuclear cells of children with TTM and healthy controls and to evaluate their association with clinical variables. Seventy-seven patients with TTM and 107 healthy controls were enrolled in the study. Peripheral blood was collected in standardized conditions. The mean age of patients and controls did not differ significantly (10.8 ± 4.4 and 12.0 ± 3.2 years; respectively). The majority of patients with TTM and controls were females (n = 55, 71.4 % and n = 55, 51.4 %; respectively); with a greater preponderance of females among TTM. Patients with TTM had significantly elevated expression levels of TNF-α, IL-6 and IL-17 compared to controls. However, the expression level of IL-4 was significantly reduced in TTM patients compared to controls. Accordingly, we found a pro-inflammatory state in TTM and those findings may suggest novel treatment options for TTM and further, cross-disciplinary studies focusing on neuro- inflammation in TTM conducted on larger samples are needed.
```
