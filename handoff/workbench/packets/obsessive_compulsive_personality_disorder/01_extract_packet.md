# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`obsessive_compulsive_personality_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/obsessive_compulsive_personality_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 6 scouted landmarks) across 12 disciplines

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

# TARGET DIAGNOSIS: Obsessive-Compulsive Personality Disorder (`obsessive_compulsive_personality_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `personality` | **Prevalence:** ~2.1–3.2% community
- **DSM-5-TR:** F60.5 | **ICD-11:** 6D11.4 (Anankastia) | **HiTOP:** Internalizing / Low Disinhibition (Compulsivity)
- **Summary:** Rigid preoccupation with orderliness, perfectionism, and control; conceptually distinct from ego-dystonic OCD yet frequently conflated in popular usage.
- **Total Corpus Surveyed:** 249 works | **Core Packet:** 44 works across 12 disciplines
- **Relevance Mix:** comorbidity_interface: 3, core_primary: 41
- **Discipline Mix:** Clinical Psychology: 4, Cognitive Psychology & Science: 3, Epidemiology: 5, Genetics & Genomics: 4, History of Psychiatry: 1, Lived Experience & Mad Studies: 1, Neuroscience: 4, Phenomenology: 3, Philosophy of Psychiatry: 5, Psychiatry & Clinical Medicine: 6, Psychopharmacology: 4, Public Health & Policy: 4

Write ONLY the valid JSON array to: `outputs/obsessive_compulsive_personality_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-9E67EC97E9`
- **paper_id:** `P-9E67EC97E9`
- **Title:** Experience of Living With Patients With Obsessive-Compulsive Personality Disorder: A Qualitative Study
- **Authors:** Amir‐Abbas Keshavarz‐Akhlaghi, Somayeh Azarnik, Behnam Shariati, Zahra Torabi Goodarzi et al. (2018) · **Venue:** Iranian Journal of Psychiatry and Behavioral Sciences
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Interviews 15 daughters of fathers with OCPD and finds severe mental pressure. Recommends preventive support; it does not record patients' own accounts.
```

### Paper 2/44 — `P-265D1B2D8C`
- **paper_id:** `P-265D1B2D8C`
- **Title:** The Myth of Perfection: Perfectionism in the Obsessive Personality
- **Authors:** Allan E. Mallinger (2009) · **Venue:** American Journal of Psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Proposes a nuclear adaptive and defensive 'myth of perfection'. Sets out the phenomenology of problematic perfectionism, including inhibition and excessive concern with detail.
```

### Paper 3/44 — `P-2E029FBF7D`
- **paper_id:** `P-2E029FBF7D`
- **Title:** Anankastic personality in historical and contemporary perspective: a literature review
- **Authors:** Unknown (2025) · **Venue:** Psychiatria Polska
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Roots OCPD in Janet's psychasthenia, Freud's anal character and Schneider's anankastia. Describes it as common yet rarely diagnosed, with frequent comorbidity.
```

### Paper 4/44 — `P-1581CB7785`
- **paper_id:** `P-1581CB7785`
- **Title:** Mental health literacy and obsessive–compulsive personality disorder
- **Authors:** Iakovina Koutoufa, Adrian F Furnham (2013) · **Venue:** Psychiatry Research
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 30 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Concludes that greater public awareness and psychoeducation are needed for people with OCPD to seek treatment successfully.
```

### Paper 5/44 — `P-E0E1A635A4`
- **paper_id:** `P-E0E1A635A4`
- **Title:** Mental Health Literacy of OCD and OCPD in a Rural Area
- **Authors:** McIntosh, Patricia, Paulson, Lauren (2019) · **Venue:** Journal of Counseling Research and Practice
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Among 89 rural participants, mental health literacy was low, specifically for OCPD.
```

### Paper 6/44 — `P-DE2F0039ED`
- **paper_id:** `P-DE2F0039ED`
- **Title:** Obsessive–compulsive personality disorder: a review of current empirical findings
- **Authors:** Unknown (2012) · **Venue:** Personality and Mental Health
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Summarises empirical findings on the disorder. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 7/44 — `P-FEFE2C271A`
- **paper_id:** `P-FEFE2C271A`
- **Title:** Validity of a Revised Obsessive-Compulsive Personality Disorder (OCPD) Trait Profile and Its Relationship with Social Interaction Anxiety and Coping
- **Authors:** Seretis D, Hart CM, Maguire T (2023) · **Venue:** Journal of personality assessment
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There is evidence suggesting that the conceptualization and operationalization of Obsessive-Compulsive Personality Disorder (OCPD) is not satisfactory (Watters et al., 2019). In this study, we used an online sample (N = 1008) to investigate the construct validity of the PID-5 OCPD trait measure. Regression analyses supported our hypothesis that rigid perfectionism captured the core phenomenology of OCPD whereas restricted affectivity and intimacy avoidance were not conceptually related to the OCPD construct. Based on the biosocial theory for overcontrol (Lynch, 2018), we introduced anxiousness and workaholism to the PID-5 OCPD trait profile. In establishing the validity of the revised OCPD trait profile, we investigated, for the first time, the role of social interaction anxiety and maladaptive coping in OCPD. Our revised OCPD profile showed good validity and was characterized by marked social interaction anxiety and dysfunctional coping mechanisms. The findings may lead to a new conceptualization of OCPD which prioritizes deficits in social interaction and coping. We identify areas that need to be prioritized in the evaluation of OCPD by mental health professionals and offer avenues for new clinical research in the field.
```

### Paper 8/44 — `P-E6124C5F00`
- **paper_id:** `P-E6124C5F00`
- **Title:** Obsessive-compulsive personality disorder in radically open dialectical behavior therapy for treatment-refractory depression
- **Authors:** Steinhoff MF, Baudinet J, Hempel RJ, Tillman R et al. (2026) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `rct` | **Citations:** 3 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Obsessive-Compulsive Personality Disorder (OCPD) is commonly comorbid with major depressive disorder (MDD) and their comorbidity is associated with worsened outcomes and treatment-refraction. Radically Open Dialectical Behavior Therapy (RO DBT) is a novel transdiagnostic psychosocial intervention. RO DBT targets OCPD-related traits (e.g., maladaptive perfectionism, inflexibility) and has been theorized as an OCPD treatment. This study examined RO DBT efficacy for treatment-refractory depression (TRD), with and without comorbid OCPD.RefraMED was a multi-site randomized controlled trial (RCT) of treatment as usual (TAU) versus RO DBT+TAU for TRD (N=250). In this secondary data analysis, linear regression predicted 7-month (end-of-treatment) and 12-month (follow-up) symptoms, controlling for baseline symptoms. Three models examined: (1) outcomes for participants with OCPD (n=117) comparing RO DBT+TAU and TAU, (2) outcomes among participants receiving RO DBT (n=162) comparing OCPD and no OCPD, and (3) OCPD diagnosis moderating treatment effects for all participants (N=250).At 12-months, participants with OCPD had significantly improved emotional approach coping (emotion recognition and communication) and psychological flexibility in RO DBT+TAU (versus TAU alone; psFDR=0.008), with no significant differences observed for depression or interpersonal functioning. OCPD presence did not predict any outcomes within the RO DBT group, nor moderate the effect of treatment on outcomes, suggesting treatment effects were not significantly inhibited by OCPD presence.In conclusion, RO DBT shows promise as a potential evidence-based treatment for OCPD, particularly when comorbid with TRD. Treatment effects were equivalent for those with and without OCPD. Moreover, RO DBT may be particularly beneficial for improving emotional approach coping and flexibility.

METHOD:
Transparency and OpennessWe report sensitivity analyses for the sample size and all manipulations below. We follow the JARS criteria consistent with secondary data analysis (Appelbaum et al., 2018). The original dataset papers follow JARS criteria for clinical trial research, report all measures, and note the original sample size determinations (Lynch et al., 2018, 2020). All non-confidential data, as well as the syntax for analyses reported for the original study, have been made publicly available online (https://zenodo.org/record/1442883). Pre-registration of this study was done via open science framework (OSF) at https://osf.io/2rxkj/ prior to analyses (Steinhoff et al., 2024). Code is available on the OSF page. Analyses utilized SAS software, version 9.4 (SAS Institute Inc). The third proposed aim in the pre-registration, examining perfectionism as a treatment moderator, was moved to another paper investigating various treatment moderators in RefraMED (Steinhoff et al., in prep). Additionally, the paper’s current third aim was not pre-registered, but was added as an exploratory analysis. Aim 3 was added to examine the relationship between treatment group and OCPD diagnostic status across all participants, as aim 1 only includes those with OCPD and aim 2 only includes those in the RO DBT group.ParticipantsInformed consent was given by all participants. Participants were eligible if they spoke English and were age 18 or older. A current MDD diagnosis was necessary, based on the Structured Clinical Interview for Diagnostic and Statistical Manual-IV-Text Revision (SCID; First et al., 2007). Treatment-refractory depression (TRD) was also necessary, defined as either depression lasting 2+ years or consisting of 2+ depressive episodes that did not respond to 6 weeks of antidepressants, plus a Hamilton Depression Rating Scale (HAM-D; Hamilton, 1967) score of at least 15. Participants were excluded if they met criteria for psychosis, bipolar disorder, Cluster B personality disorder, or a primary substance use diagnosis. Additionally, participants in the RO DBT condition were excluded if they were receiving, or on the waitlist for, dialectical behavior therapy (DBT; Linehan, 1993).Participants were recruited via various methods from March 2012 to March 2015. Posters and leafl
```

### Paper 9/44 — `P-D9B1D73A75`
- **paper_id:** `P-D9B1D73A75`
- **Title:** Childhood obsessive-compulsive personality traits in adult women with eating disorders: defining a broader eating disorder phenotype
- **Authors:** Anderluh MB, Tchanturia K, Rabe-Hesketh S, Treasure J (2003) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 233 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The authors retrospectively examined a spectrum of childhood traits that reflect obsessive-compulsive personality in adult women with eating disorders and assessed the predictive value of the traits for the development of eating disorders. Method In a case-control design, 44 women with anorexia nervosa, 28 women with bulimia nervosa, and 28 healthy female comparison subjects were assessed with an interview instrument that asked them to recall whether they had experienced various types of childhood behavior suggesting traits associated with obsessive-compulsive personality. The subjects also completed a self-report inventory of obsessive-compulsive disorder (OCD) symptoms. Results Childhood obsessive-compulsive personality traits showed a high predictive value for development of eating disorders, with the estimated odds ratio for eating disorders increasing by a factor of 6.9 for every additional trait present. Subjects with eating disorders who reported perfectionism and rigidity in childhood had significantly higher rates of obsessive-compulsive personality disorder and OCD comorbidity later in life, compared with eating disorder subjects who did not report those traits. Conclusions Childhood traits reflecting obsessive-compulsive personality appear to be important risk factors for the development of eating disorders and may represent markers of a broader phenotype for a specific subgroup of patients with anorexia nervosa.
```

### Paper 10/44 — `P-FA7E3BEE4B`
- **paper_id:** `P-FA7E3BEE4B`
- **Title:** Does obsessive-compulsive personality disorder belong within the obsessive-compulsive spectrum?
- **Authors:** Fineberg NA, Sharma P, Sivakumaran T, Sahakian B et al. (2007) · **Venue:** CNS spectrums
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `phenomenology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 51 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
It has been proposed that certain Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition Axis I disorders share overlapping clinical features, genetic contributions, and treatment response and fall within an "obsessive-compulsive" spectrum. Obsessive-compulsive personality disorder (OCPD) resembles obsessive-compulsive disorder (OCD) and other spectrum disorders in terms of phenomenology, comorbidity, neurocognition, and treatment response. This article critically examines the nosological profile of OCPD with special reference to OCD and related disorders. By viewing OCPD as a candidate member of the obsessive-compulsive spectrum, we gain a fresh approach to understanding its neurobiology, etiology, and potential treatments.
```

### Paper 11/44 — `P-8DA1DD199A`
- **paper_id:** `P-8DA1DD199A`
- **Title:** The neuropsychology of obsessive-compulsive personality disorder: a new analysis
- **Authors:** Fineberg NA, Day GA, de Koenigswarter N, Reghunandanan S et al. (2015) · **Venue:** CNS spectrums
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 50 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Obsessive compulsive personality disorder (OCPD) is characterized by perfectionism, need for control, and cognitive rigidity. Currently, little neuropsychological data exist on this condition, though emerging evidence does suggest that disorders marked by compulsivity, including obsessive-compulsive disorder (OCD), are associated with impairment in cognitive flexibility and executive planning on neurocognitive tasks. Aim The current study investigated the neurocognitive profile in a nonclinical community-based sample of people fulfilling diagnostic criteria for OCPD in the absence of major psychiatric comorbidity. Method Twenty-one nonclinical subjects who fulfilled Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition (DSM-IV) criteria for OCPD were compared with 15 healthy controls on selected clinical and neurocognitive tasks. OCPD was measured using the Compulsive Personality Assessment Scale (CPAS). Participants completed tests from the Cambridge Automated Neuropsychological Test Battery including tests of set shifting (Intra-Extra Dimensional [IED] Set Shifting) executive planning (Stockings of Cambridge [SOC]), and decision making (Cambridge Gamble Task [CGT]). Results The OCPD group made significantly more IED-ED shift errors and total shift errors, and also showed longer mean initial thinking time on the SOC at moderate levels of difficulty. No differences emerged on the CGT. Conclusions Nonclinical cases of OCPD showed significant cognitive inflexibility coupled with executive planning deficits, whereas decision-making remained intact. This profile of impairment overlaps with that of OCD and implies that common neuropsychological changes affect individuals with these disorders.
```

### Paper 12/44 — `P-1159251B91`
- **paper_id:** `P-1159251B91`
- **Title:** The neurobiology of obsessive-compulsive personality disorder: a systematic review
- **Authors:** Marincowitz C, Lochner C, Stein DJ (2022) · **Venue:** CNS spectrums
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background A number of recent investigations have focused on the neurobiology of obsessive-compulsive personality disorder (OCPD). However, there have been few reviews of this literature with no detailed model proposed. We therefore undertook a systematic review of these investigations, aiming to map the available evidence and investigate whether it is possible to formulate a detailed model of the neurobiology of OCPD. Methods OCPD can be considered from both categorical and dimensional perspectives. An electronic search was therefore conducted using terms that would address not only OCPD as a category, but also related constructs, such as perfectionism, that would capture research on neuropsychology, neuroimaging, neurochemistry, and neurogenetics. Results A total of 1059 articles were retrieved, with 87 ultimately selected for abstract screening, resulting in a final selection of 49 articles focusing on neurobiological investigations relevant to OCPD. Impaired executive function and cognitive inflexibility are common neuropsychological traits in this condition, and suggest that obsessive-compulsive disorder (OCD) and OCPD may lie on a continuum. However, neuroimaging studies in OCPD indicate the involvement of specific neurocircuitry, including the precuneus and amygdala, and so suggest that OCD and OCPD may have important differences. Although OCPD has a heritable component, we found no well-powered genetic studies of OCPD. Conclusion Although knowledge in this area has advanced, there are insufficient data on which to base a comprehensive model of the neurobiology of OCPD. Given the clinical importance of OCPD, further work to understand the mechanisms that underpin this condition is warranted.
```

### Paper 13/44 — `P-C8D1F238D4`
- **paper_id:** `P-C8D1F238D4`
- **Title:** OBSESSIVE-COMPULSIVE PERSONALITY DISORDER: EVIDENCE FOR TWO DIMENSIONS
- **Authors:** Riddle MA, Maher BS, Wang Y, Grados M et al. (2016) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background To determine possible dimensions that underlie obsessive-compulsive personality disorder (OCPD) and to investigate their clinical correlates, familiality, and genetic linkage. Methods Participants were selected from 844 adults assessed with the Structured Instrument for the Diagnosis of DSM-IV Personality Disorders (SIDP) in the OCD Collaborative Genetics Study (OCGS) that targeted families with obsessive-compulsive disorder (OCD) affected sibling pairs. We conducted an exploratory factor analysis, which included the eight SIDP-derived DSM-IV OCPD traits and the indecision trait from the DSM-III, assessed clinical correlates, and estimated sib-sib correlations to evaluate familiality of the factors. Using MERLIN and MINX, we performed genome-wide quantitative trait locus (QTL) linkage analysis to test for allele sharing among individuals. Results Two factors were identified: Factor 1: order/control (perfectionism, excessive devotion to work, overconscientiousness, reluctance to delegate, and rigidity); and Factor 2: hoarding/indecision (inability to discard and indecisiveness). Factor 1 score was associated with poor insight, whereas Factor 2 score was associated with task incompletion. A significant sib-sib correlation was found for Factor 2 (rICC = .354, P Conclusions The results indicate two factors of OCPD, order/control and hoarding/indecision. The hoarding/indecision factor is familial and shows modest linkage to a region on chromosome 10.
```

### Paper 14/44 — `P-A899EA718F`
- **paper_id:** `P-A899EA718F`
- **Title:** A meta-analysis and meta-regression analysis of the global prevalence of obsessive-compulsive personality disorder
- **Authors:** Clemente MJ, Martins Silva AS, Pozzolo Pedro MO, Paiva HS et al. (2022) · **Venue:** Heliyon
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 19 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There is a relative dearth of research on Obsessive-Compulsive Personality Disorder (OCPD), even if it has been recognized for over 100 years. Thus, the present study aims to review the worldwide prevalence of OCPD in different populations. The search was conducted employing the PubMed database of the US National Library of Medicine and Biblioteca Virtual em Saúde (BVS) to detect available studies showing OCPD prevalence rates. All the prevalence rates were extracted and aggregated through random-effects models. Meta-regression and sensitivity analyses were performed. The final sample was composed of 46 articles, including 89,264 individuals. We found that OCPD reports a high prevalence rate, with 6.5% (95%CI = 4.3-9.1%), and reaching even higher among psychiatric and clinical patient population. OCPD has presented stable prevalence rates worldwide throughout the past 28 years. There was no gender-related effect, but OCPD prevalence rates may decrease with age increase. There is a need to investigate personality disorders epidemiology based on the recently updated classification systems (i.e., DSM-5 and ICD-11). The present meta-analysis may suggest that the current diagnostic tools may detect OCPD in a cross-sectional assessment but not throughout the life of the person.
```

### Paper 15/44 — `P-89D5E326E1`
- **paper_id:** `P-89D5E326E1`
- **Title:** Efficacy and tolerability of pharmacotherapy for obsessive-compulsive personality disorder: a systematic review of randomized controlled trials
- **Authors:** Gecaite-Stonciene J, Williams T, Lochner C, Hoffman J et al. (2022) · **Venue:** Expert opinion on pharmacotherapy
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Although obsessive-compulsive personality disorder (OCPD) is one of the most prevalent personality disorders, it is one of the least studied. There is debate as to whether pharmacotherapy is efficacious for OCPD. We aimed to systematically evaluate the efficacy and tolerability of pharmacotherapy for OCPD. Areas covered This systematic review found two randomized controlled trials investigating pharmacotherapy of OCPD. In a study of major depression (n = 308) with comorbid OCPD (n = 71), citalopram was more effective for OCPD than sertraline with fewer drop-outs from treatment. In a small study of OCPD (n = 24), fluvoxamine was more effective than placebo, and there was a low drop-out rate. Risk of bias and quality assessment of these studies was not possible, and findings have very low levels of certainty. Expert opinion Two studies provide preliminary evidence in support of citalopram and fluvoxamine for OCPD. Further randomized controlled trials are required before firm conclusions can be drawn regarding efficacy of pharmacotherapy for OCPD.
```

### Paper 16/44 — `P-E96E2CA369`
- **paper_id:** `P-E96E2CA369`
- **Title:** Work Addiction, Obsessive-Compulsive Personality Disorder, Burn-Out, and Global Burden of Disease: Implications from the ICD-11
- **Authors:** Atroszko PA, Demetrovics Z, Griffiths MD (2020) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 69 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Occupational stress and high workload are being increasingly recognized as significant contributors to the diseases and disorders constituting major components of the global burden of disease. A more detailed definition of burn-out was recently included by the World Health Organization (WHO) in the eleventh revision of the International Classification of Diseases (ICD-11) which reflects a growing acknowledgment of the role of professional work in mental health. One of the symptoms of obsessive-compulsive personality disorder/anankastic personality disorder (OCPD/APD) is an undue preoccupation with productivity to the exclusion of pleasure and interpersonal relationships. This compulsive overworking is closely related to the concept of work addiction, and OCPD/APD was suggested to be its major risk factor. OCPD/APD is the most prevalent personality disorder and one that appears to produce the highest direct and indirect medical costs. At the same time, it is vastly understudied. In recent years, it has been repeatedly emphasized that it requires consistent conceptualization and clarification of its overlapping with similar conditions. Even though the limited existing studies suggest its strong relationship with burn-out and depression among employed individuals, there has been no systematic effort to investigate its role in the consequences of occupational stress and high workload. This paper identifies several substantial gaps in the current understanding of the relationships between work addiction, OCPD/APD, burn-out, and the global burden of disease within the context of the WHO's plan of developing evidence-based guidelines on mental wellbeing in the workplace.
```

### Paper 17/44 — `P-5D0C1BF339`
- **paper_id:** `P-5D0C1BF339`
- **Title:** Intolerance of uncertainty and obsessive-compulsive personality disorder
- **Authors:** Wheaton MG, Ward HE (2020) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `epidemiology_public_health` | **Design Hint:** `philosophical_conceptual` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Obsessive-compulsive personality disorder (OCPD) remains understudied despite its high community prevalence and substantial societal burden. Elucidating the factors involved in OCPD traits and behaviors could improve conceptual models of OCPD and guide treatment development. Intolerance of uncertainty (IU) has been investigated as a transdiagnostic factor linked to many conditions, including anxiety disorders and obsessive-compulsive disorder (OCD). Despite OCPD's links to OCD, very little research has investigated whether IU may also be a relevant factor in OCPD. The present study administered measures of IU and OCPD to a large community sample of adults ( n = 534) as well as a group of individuals with self-identified OCPD ( n = 76). The OCPD measure assessed five OCPD trait dimensions as well as overall OCPD severity. We also included measures of other symptoms (OCD, depression, anxiety, and stress) as well as quality of life. Results revealed that the OCPD group reported heightened IU compared with the community sample, even when controlling for group differences in anxiety, depression, stress, and OCD symptoms. IU was significantly correlated with OCPD trait severity, and regression analyses demonstrated that IU predicted severity of OCPD traits controlling for distress symptoms. Moreover, IU significantly mediated the relationship between OCPD traits and reduced quality of life. These results highlight the importance of considering IU in the context of OCPD, with possible implications for improving treatment. Limitations and future directions for research are discussed. (PsycInfo Database Record (c) 2020 APA, all rights reserved).
```

### Paper 18/44 — `P-717ECEAFAC`
- **paper_id:** `P-717ECEAFAC`
- **Title:** Mediating Effects of Emotion Dysregulation and Negative Perfectionism on the Link Between Adverse Parenting and Obsessive-Compulsive Personality Disorder Traits
- **Authors:** Cao W, Bao Y (2026) · **Venue:** Psychology research and behavior management
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectivePrevious research has established adverse parental rearing as a significant risk factor for obsessive-compulsive personality disorder (OCPD). This study investigated whether maladaptive emotion regulation strategies and negative perfectionism serve as psychological mechanisms underlying this association, with particular attention to potential sequential mediation pathways.MethodsThis study adopted a cross-sectional design and multi-channel convenience sampling approach. A sample of 827 Chinese university students completed standardized measures assessing OCPD features (OCPD subscale of Personality Diagnostic Questionnaire‐4+, PDQ‐4+), parental rearing styles (short-form Egna Minnenav Barndoms Uppfostran, s-EMBU), emotion regulation strategies (Cognitive Emotion Regulation Questionnaire, CERQ), and perfectionism traits (Frost Multidimensional Perfectionism Scale, FMPS). We employed structural equation modeling based on Mplus 8.3 to examine both direct effects of adverse parenting on OCPD and indirect effects mediated through emotion regulation and perfectionism.ResultsPath analysis revealed a significant direct effect of adverse parenting on OCPD features (β=0.160, p<0.001). The primary indirect pathway demonstrated sequential mediation: adverse parenting was associated with maladaptive emotion regulation, which predicted increased negative perfectionism, ultimately contributing to OCPD (β=0.041, p=0.006). Parallel pathways were also observed through either maladaptive emotion regulation (β=0.085, p=0.007) or negative perfectionism (β=0.052, p=0.012). The proposed mediation model explained a substantial proportion (52.66%) of the variance in OCPD features, underscoring the critical role of these psychological mechanisms in the development of OCPD pathology.ConclusionThese findings reveal that adverse parenting contributes to OCPD both directly and through a sequential emotional-cognitive pathway where poor emotion regulation fosters perfectionist attitudes. This study identifies modifiable psychological processes—emotion regulation and perfectionism—as promising targets for early intervention aimed at reducing OCPD risk in individuals exposed to negative parenting.

INTRODUCTION:
Obsessive-compulsive personality disorder (OCPD) stands as one of the most prevalent personality disorder, distinguished by an overpowering fixation on orderliness, perfectionism, and exerting control both mentally and interpersonally.1 This preoccupation often comes at the detriment of flexibility, openness to new experiences, and overall efficiency in daily functioning and relationships.2 The approximate lifetime prevalence of OCPD ranges from 2.1% to 7.9%.1 The prevalence of personality disorders among university students is higher than in the general population, with OCPD being the second most common personality disorder within this demographic.3 Although OCPD is a clinical diagnosis, subclinical OCPD traits are prevalent in non-clinical populations, particularly among college students who often exhibit perfectionistic tendencies and heightened emotional reactivity due to academic and social pressures.4 Investigating these traits in a college sample allows for the identification of early manifestations of OCPD and the underlying mechanisms in a developmentally relevant context, potentially informing early intervention strategies.There is accumulating evidence suggesting that parental rearing practices may influence the development of OCPD.5,6 Parental rearing is generally categorized into positive aspects (eg, emotional warmth) and negative aspects (eg, rejection, over-protection, over-intervention and controlling behavior).7 A systematic review of the literature indicated that individuals with obsessive-compulsive symptoms demonstrate significantly lower levels of parental care and higher levels of parental control during childhood compared to healthy controls.8 Huang et al found that parental style, low family income and low social status contribute to the development of personality disorders in Chinese college students.9 It was suggested that parental rejection and over-protection were significantly correlated with the occ
```

### Paper 19/44 — `P-AA76CED11F`
- **paper_id:** `P-AA76CED11F`
- **Title:** Obsessive compulsive personality disorder and obsessive compulsive disorder: clinical characteristics, diagnostic difficulties, and treatment
- **Authors:** Mancebo MC, Eisen JL, Grant JE, Rasmussen SA (2005) · **Venue:** Annals of clinical psychiatry : official journal of the American Academy of Clinical Psychiatrists
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The overlap between obsessive compulsive personality disorder (OCPD) and obsessive compulsive disorder (OCD) has received increasing recognition and continues to be a source of much debate. With the advent of new research methodologies, researchers have attempted to distinguish whether OCPD and OCD are two distinct phenomena that can co-occur or whether they are similar, overlapping constructs. Methods MEDLINE was used to systematically review the OCPD and OCD literature published between 1991 and 2004. Results Using the more stringent DSM-IV criteria, results from OCD clinical samples suggest that the majority of individuals with OCD (75%) do not have OCPD. Similarly, results from personality disorder samples suggest that the majority of individuals with OCPD (80%) do not have OCD. Conclusions While there is evidence that OCD and OCPD are linked, the literature does not support either one as a necessary or sufficient component of the other.
```

### Paper 20/44 — `P-765DCE11B4`
- **paper_id:** `P-765DCE11B4`
- **Title:** Misophonia: Phenomenology, comorbidity and demographics in a large sample
- **Authors:** Jager I, de Koning P, Bost T, Denys D et al. (2020) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (misophonia) with secondary mention)
- **Discipline Hint:** `phenomenology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 190 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectiveAnalyze a large sample with detailed clinical data of misophonia subjects in order to determine the psychiatric, somatic and psychological nature of the condition.MethodsThis observational study of 779 subjects with suspected misophonia was conducted from January 2013 to May 2017 at the outpatient-clinic of the Amsterdam University Medical Centers, location AMC, the Netherlands. We examined DSM-IV diagnoses, results of somatic examination (general screening and hearing tests), and 17 psychological questionnaires (e.g., SCL-90-R, WHOQoL).ResultsThe diagnosis of misophonia was confirmed in 575 of 779 referred subjects (74%). In the sample of misophonia subjects (mean age, 34.17 [SD = 12.22] years; 399 women [69%]), 148 (26%) subjects had comorbid traits of obsessive-compulsive personality disorder, 58 (10%) mood disorders, 31 (5%) attention-deficit (hyperactivity) disorder, and 14 (3%) autism spectrum conditions. Two percent reported tinnitus and 1% hyperacusis. In a random subgroup of 109 subjects we performed audiometry, and found unilateral hearing loss in 3 of them (3%). Clinical neurological examination and additional blood test showed no abnormalities. Psychological tests revealed perfectionism (97% CPQ>25) and neuroticism (stanine 7 NEO-PI-R). Quality of life was heavily impaired and associated with misophonia severity (rs (184) = -.34 p = < .001, p = < .001).LimitationsThis was a single site study, leading to possible selection–and confirmation bias, since AMC-criteria were used.ConclusionsThis study with 575 subjects is the largest misophonia sample ever described. Based on these results we propose a set of revised criteria useful to diagnose misophonia as a psychiatric disorder.

INTRODUCTION:
Misophonia is a recently recognized condition, characterized by an impulsive aversive physical reaction of irritation, anger, or disgust when confronted with specific, repetitive stimuli (for instance, eating sounds). The word was first used in audiology literature as a hatred of sounds[1]. In 2013 our research group at the Amsterdam University Medical Centers (Amsterdam UMC, location AMC) proposed the first diagnostic criteria for misophonia as a psychiatric disorder[2] (Table 1). Thereafter, research on misophonia has increased vastly. The Amsterdam viewpoint is misophonia is definitely a psychiatric disorder, though there’s no agreement among different research teams. For a recent descriptive overview, we refer to Taylor[3] or Brout et al.[4].10.1371/journal.pone.0231390.t001Table 1AMC 2013 diagnostic criteria for misophonia.AMC 2013 criteria for misophoniaA. The presence or anticipation of a specific sound, produced by a human being (e.g. eating sounds, breathing sounds), provokes an impulsive aversive physical reaction which starts with irritation or disgust that instantaneously becomes anger.B. This anger initiates a profound sense of loss of self-control with rare but potentially aggressive outbursts.C. The person recognizes that the anger or disgust is excessive, unreasonable, or out of proportion to the circumstances or the provoking stressor.D. The individual tends to avoid the misophonic situation, or if he/she does not avoid it, endures encounters with the misophonic sound situation with intense discomfort, anger or disgust.E. The individual’s anger, disgust or avoidance causes significant distress (i.e. it bothers the person that he or she has the anger or disgust) or significant interference in the person’s day-to-day life. For example, the anger or disgust may make it difficult for the person to perform important tasks at work, meet new friends, attend classes, or interact with others.F. The person’s anger, disgust, and avoidance are not better explained by another disorder, such as obsessive-compulsive disorder (e.g. disgust in someone with an obsession about contamination) or post-traumatic stress disorder (e.g. avoidance of stimuli associated with a trauma related to threatened death, serious injury or threat to the physical integrity of self or others).Currently, a total of 797 misophonia subjects has been described in 26 clinical research papers, including five sample studies [2,5,6,7,8]
```

### Paper 21/44 — `P-BFEE982B3B`
- **paper_id:** `P-BFEE982B3B`
- **Title:** Orthorexia in obsessive-compulsive personality disorder: the impact of perfectionism and metacognition
- **Authors:** Kılıçaslan AK (2025) · **Venue:** BMC psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Obsessive‒compulsive personality disorder (OCPD) is characterized by a rigid need for control, orderliness, and perfectionism, often impairing functionality. Traits such as striving for an "ideal" figure can lead to orthorexic tendencies, characterized by an obsessive focus on healthy eating, which can result in significant social, psychological, and physical complications. This study investigates the presence of orthorexic tendencies in individuals with OCPD and examines whether these tendencies are predicted by metacognition and perfectionism, with a focus on the mediating role of metacognition. Methods The study included 73 patients diagnosed with OCPD through the DSM-5 Structured Clinical Interview (SCID-5-PD) and 73 healthy controls matched by age, sex, and education level. Perfectionism, orthorexia, and metacognition were assessed via the Frost Multidimensional Perfectionism Scale (FMPS), Meta-Cognition Questionnaire-30 (MCQ-30), and ORTO-11 scale. Pearson correlation, linear regression, and mediation analyses were conducted to explore these relationships. Results OCPD patients had lower BMIs and higher scores for perfectionism, orthorexia, and metacognitive activity than did the control group. A negative correlation was found between the FMPS and ORTO-11 scores. MCQ scores were positively correlated with FMPS scores and negatively correlated with ORTO-11 scores. In the mediation analysis, metacognition was found to have a partial mediating effect on the relationship between perfectionism and orthorexia. Conclusion Perfectionism and dysfunctional metacognition significantly contribute to orthorexic tendencies in individuals with OCPD. These findings suggest that metacognitive therapy may effectively address and reduce orthorexic behaviors in this population.
```

### Paper 22/44 — `P-25F2732ACE`
- **paper_id:** `P-25F2732ACE`
- **Title:** Obsessive-compulsive personality disorder in rapid eye movement sleep behavior disorder
- **Authors:** Luca A, Cicero CE, Giuliano L, Sgroi R et al. (2022) · **Venue:** Scientific reports
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `neuroscience` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Rapid eye movement sleep behavior disorder (RBD) is a common prodromic non-motor symptom of Parkinson’s disease (PD). Only few studies have evaluated the personality of RBD patients with conflicting results. Aim of the study was to evaluate the frequency of Personality Disorders (PeDs)in RBD. RBD patients, PD patients and healthy controls (HC) were enrolled. All the enrolled subjects underwent a full neurological examination. Motor symptoms were evaluated with the UPDRS-Motor Examination. PeDs were assessed with the Structured Clinical Interview for DSM-IV Personality Disorders (SCID-II). Twenty-nine RBD patients [14 men (48.3%); mean age 55.6 ± 11.1], 30 PD patients [17 men (56.7%); mean age 65.7 ± 10.7] and 30 HC [12 men (40%); mean age 65.7 ± 5.4] were enrolled in the study. PD patients had a disease duration of 4.5 ± 4.6 and presented a mean UPDRS-ME score of 26.7 ± 9.4. The most frequent PeDs was the Obsessive–Compulsive one (OCPeD); OCPeD was significantly more frequent in RBD (55.2%) patients than HC (13.3%; p-value < 0.001). No significant differences were found comparing the frequency of OCPeD in RBD patients to that in PD. In the present study, the prevalence of OCPeD in RBD patients was close to that reported in PD patients. Our data could suggest the existence of a common disease-specific RBD-PD personality profile.

INTRODUCTION:
Rapid eye movement (REM) sleep behavior disorder (RBD) is a parasomnia characterized by dream contents enactment and excessive motor activity, such as punching, gesturing, crying and kicking, due to the loss of the physiological REM sleep muscle atonia1. Even if the exact prevalence of RBD is still unclear, a recent metanalysis reported that the pooled estimate prevalence of probable RBD (pRBD, without a polysomnographic recording confirmation) is 5.65%2. According to the International Classification of Sleep Disorders, RBD can be classified in “symptomatic”, accompanying some neurodegenerative disorders, brain lesions, autoimmune disorders or drugs, and “idiopathic” RBD (iRBD)1. Notably, longitudinal studies have demonstrated a strong association between the latter and the occurrence of synucleinopathies, such as Parkinson’s disease (PD), Multiple System Atrophy, Lewy Bodies Dementia, with a risk of phenoconversion increasing proportionally to follow-up duration. On the other hand, from 46 to 80% of patients with synucleinopathy have RBD and, in almost all disorders, it has anticipated by several years the onset of motor symptoms. Actually, RBD has been so consistently associated with the presence of an underlying synucleinopathy that is now probably considered the strongest non-motor symptom predictor of PD, representing an early warning3. Hence, in the perspective of an early diagnosis and treatment, the interest in the assessment of potential prodromal markers of PD such as constipation, hyposmia, cognitive impairment and personality changes in iRBD patients is growing.Interestingly, some neuropsychiatric disorders, including mood disorders4, attention-deficit/hyperactivity disorder5, and personality characteristics6, have been associated with risk of PD occurrence. Concerning personality, since earlier observations, parkinsonian patients have been described as extremely industrious, introvert, rigid, punctual, moralistic. More recently, parkinsonian personality has been evaluated according to different models of personality assessment7. In particular, as reported by a recent metanalysis, studies based on the Big Five Model (BFM) of personality described parkinsonian personality as characterized by high Neuroticism and low Openness and Extraversion, while studies based on the Cloninger's Psychobiological Model (CPM) described it as characterized by low Novelty Seeking (NS) and high Harm Avoidance (HA) levels8. Finally, studies applying the Diagnostic and Statistical Manual for Mental Disorders (DSM) criteria, reported that more than 40% of PD patients had Obsessive–Compulsive Personality Disorder (OCPeD), even at the time of PD diagnosis9.Although the existence of a parkinsonian personality has been demonstrated over the years, nowadays only few studies have evaluated wh
```

### Paper 23/44 — `P-4F03A6B4AB`
- **paper_id:** `P-4F03A6B4AB`
- **Title:** Genetic neuropathology of obsessive psychiatric syndromes
- **Authors:** Jaffe AE, Deep-Soboslay A, Tao R, Hauptman DT et al. (2014) · **Venue:** Translational psychiatry
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `genetics_gwas` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Anorexia nervosa (AN), bulimia nervosa (BN) and obsessive-compulsive disorder (OCD) are complex psychiatric disorders with shared obsessive features, thought to arise from the interaction of multiple genes of small effect with environmental factors. Potential candidate genes for AN, BN and OCD have been identified through clinical association and neuroimaging studies; however, recent genome-wide association studies of eating disorders (ED) so far have failed to report significant findings. In addition, few, if any, studies have interrogated postmortem brain tissue for evidence of expression quantitative trait loci (eQTLs) associated with candidate genes, which has particular promise as an approach to elucidating molecular mechanisms of association. We therefore selected single-nucleotide polymorphisms (SNPs) based on candidate gene studies for AN, BN and OCD from the literature, and examined the association of these SNPs with gene expression across the lifespan in prefrontal cortex of a nonpsychiatric control cohort (N=268). Several risk-predisposing SNPs were significantly associated with gene expression among control subjects. We then measured gene expression in the prefrontal cortex of cases previously diagnosed with obsessive psychiatric disorders, for example, ED (N=15) and OCD/obsessive-compulsive personality disorder or tics (OCD/OCPD/Tic; N=16), and nonpsychiatric controls (N=102) and identified 6 and 286 genes that were differentially expressed between ED compared with controls and OCD cases compared with controls, respectively (false discovery rate (FDR) <5%). However, none of the clinical risk SNPs were among the eQTLs and none were significantly associated with gene expression within the broad obsessive cohort, suggesting larger sample sizes or other brain regions may be required to identify candidate molecular mechanisms of clinical association in postmortem brain data sets.
```

### Paper 24/44 — `P-1B01E53530`
- **paper_id:** `P-1B01E53530`
- **Title:** Functional impairment in patients with schizotypal, borderline, avoidant, or obsessive-compulsive personality disorder
- **Authors:** Skodol AE, Gunderson JG, McGlashan TH, Dyck IR et al. (2002) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 392 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The purpose of this study was to compare psychosocial functioning in patients with schizotypal, borderline, avoidant, or obsessive-compulsive personality disorder and patients with major depressive disorder and no personality disorder. Method Patients (N=668) were recruited by the four clinical sites of the Collaborative Longitudinal Personality Disorders Study. The carefully diagnosed study groups were compared on an array of domains of psychosocial functioning, as measured by the Longitudinal Interval Follow-Up Evaluation--Baseline Version and the Social Adjustment Scale. Results Patients with schizotypal personality disorder and borderline personality disorder were found to have significantly more impairment at work, in social relationships, and at leisure than patients with obsessive-compulsive personality disorder or major depressive disorder; patients with avoidant personality disorder were intermediate. These differences were found across assessment modalities and remained significant after covarying for demographic differences and comorbid axis I psychopathology. Conclusions Personality disorders are a significant source of psychiatric morbidity, accounting for more impairment in functioning than major depressive disorder alone.
```

### Paper 25/44 — `P-30F49DBA29`
- **paper_id:** `P-30F49DBA29`
- **Title:** Probing compulsive and impulsive behaviors, from animal models to endophenotypes: a narrative review
- **Authors:** Fineberg NA, Potenza MN, Chamberlain SR, Berlin HA et al. (2010) · **Venue:** Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 457 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Failures in cortical control of fronto-striatal neural circuits may underpin impulsive and compulsive acts. In this narrative review, we explore these behaviors from the perspective of neural processes and consider how these behaviors and neural processes contribute to mental disorders such as obsessive-compulsive disorder (OCD), obsessive-compulsive personality disorder, and impulse-control disorders such as trichotillomania and pathological gambling. We present findings from a broad range of data, comprising translational and human endophenotypes research and clinical treatment trials, focussing on the parallel, functionally segregated, cortico-striatal neural projections, from orbitofrontal cortex (OFC) to medial striatum (caudate nucleus), proposed to drive compulsive activity, and from the anterior cingulate/ventromedial prefrontal cortex to the ventral striatum (nucleus accumbens shell), proposed to drive impulsive activity, and the interaction between them. We suggest that impulsivity and compulsivity each seem to be multidimensional. Impulsive or compulsive behaviors are mediated by overlapping as well as distinct neural substrates. Trichotillomania may stand apart as a disorder of motor-impulse control, whereas pathological gambling involves abnormal ventral reward circuitry that identifies it more closely with substance addiction. OCD shows motor impulsivity and compulsivity, probably mediated through disruption of OFC-caudate circuitry, as well as other frontal, cingulate, and parietal connections. Serotonin and dopamine interact across these circuits to modulate aspects of both impulsive and compulsive responding and as yet unidentified brain-based systems may also have important functions. Targeted application of neurocognitive tasks, receptor-specific neurochemical probes, and brain systems neuroimaging techniques have potential for future research in this field.
```

### Paper 26/44 — `P-A2D4E93328`
- **paper_id:** `P-A2D4E93328`
- **Title:** Mental Fatigue, But Not other Fatigue Characteristics, as a Candidate Feature of Obsessive Compulsive Personality Disorder in Patients with Anxiety and Mood Disorders-An Exploratory Study
- **Authors:** Gecaite-Stonciene J, Fineberg NA, Podlipskyte A, Neverauskas J et al. (2020) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `public_health` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Obsessive compulsive personality disorder (OCPD) is commonly associated with anxiety and mood disorders (AMDs), in which fatigue and executive dysfunction represent key symptoms. Executive dysfunction has also been demonstrated in subjects with OCPD, and is additionally found to be a cardinal feature of fatigue. This study aimed to investigate the associations between fatigue, executive dysfunction, and OCPD in patients with AMDs. Methods In this cross-sectional study, 85 AMD patients (78% females, mean age 39 ± 11 years) were evaluated for OCPD traits by using the observer-rated Compulsive Personality Assessment Scale. The Multidimensional Fatigue Inventory-20 was used to measure different aspects of fatigue, and the Trail Making Test was employed to assess executive functioning. The Hamilton rating scales were used to evaluate anxiety and depression symptoms. Results Controlling for potential confounders, there was a significant link between OCPD and mental fatigue (OR, 1.27; 95% CI, 1.02 to 1.58; p = 0.033). No associations were found between the presence of OCPD and other relevant fatigue characteristics, including general fatigue, physical fatigue, reduced activity, and reduced motivation, as well as executive functions. Conclusions To the best of our knowledge, this study is the first to report associations between OCPD and mental fatigue in patients with AMDs, suggesting mental fatigue as a clinically important symptom when considering particular personality pathologies.
```

### Paper 27/44 — `P-F8ED33A0F1`
- **paper_id:** `P-F8ED33A0F1`
- **Title:** The alternative model of personality disorder is inadequate for capturing obsessive-compulsive personality disorder
- **Authors:** Samuel DB, Balling CE, Bucher MA (2022) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The alternative model of personality disorder (AMPD) included in Section III of the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition (DSM-5) reconceptualized personality pathology in terms of pathological traits and impairments in functioning. For example, the construct of obsessive-compulsive personality disorder (OCPD) was reconceptualized via the traits of rigid perfectionism as well as at least 2 of perseveration, intimacy avoidance, and restricted affectivity. We review the literature to summarize how effectively the legacy construct of OCPD is captured by the AMPD. We conclude that although the trait of rigid perfectionism is highly related to scores on OCPD measures, the AMPD as a whole fails to adequately account for the broader features of the legacy OCPD construct. Specifically, the AMPD trait model lacks a number of traits, such as workaholism, excessive deliberation, and moral scrupulousness, which are necessary for a fulsome dimensional trait system. These limitations in the inclusion of important traits stem from the AMPD's development process that left out crucial content. We outline how the AMPD could be improved in its ability to account for problems of overcontrolled behavior. (PsycInfo Database Record (c) 2022 APA, all rights reserved).
```

### Paper 28/44 — `P-277F412C35`
- **paper_id:** `P-277F412C35`
- **Title:** Stability of functional impairment in patients with schizotypal, borderline, avoidant, or obsessive-compulsive personality disorder over two years
- **Authors:** Skodol AE, Pagano ME, Bender DS, Shea MT et al. (2005) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 187 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background A defining feature of personality disorder (PD) is an enduring pattern of inner experience and behavior that is stable over time. Follow-up and follow-along studies have shown considerable diagnostic instability of PDs, however, even over short intervals. What, then, about personality disorder is stable? The purpose of this study was to determine the stability of impairment in psychosocial functioning in patients with four different PDs, in contrast to patients with major depressive disorder (MDD) and no PD, prospectively over a 2-year period. Method Six hundred treatment-seeking or treated patients were recruited primarily from clinical services in four metropolitan areas of the Northeastern USA. Patients were assigned to one of five diagnostic groups: schizotypal (STPD) (n=81), borderline (BPD) (n=155), avoidant (AVPD) (n=137), or obsessive-compulsive (OCPD) (n=142) personality disorders or MDD and no PD (n=85), based on the results of semi-structured interview assessments and self-report measures. Impairment in psychosocial functioning was measured using the Longitudinal Interval Follow-up Evaluation (LIFE) at baseline and at three follow-up assessments. Results Significant improvement in psychosocial functioning occurred in only three of seven domains of functioning and was largely the result of improvements in the MDD and no PD group. Patients with BPD or OCPD showed no improvement in functioning overall, but patients with BPD who experienced change in personality psychopathology showed some improvement in functioning. Impairment in social relationships appeared most stable in patients with PDs. Conclusion Impairment in functioning, especially social functioning, may be an enduring component of personality disorder.
```

### Paper 29/44 — `P-D87672EB76`
- **paper_id:** `P-D87672EB76`
- **Title:** Obsessive-Compulsive Personality Disorder: A Review of Symptomatology, Impact on Functioning, and Treatment
- **Authors:** Pinto A, Teller J, Wheaton MG (2022) · **Venue:** Focus (American Psychiatric Publishing)
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Obsessive-compulsive personality disorder (OCPD) is a chronic condition that involves a maladaptive pattern of excessive perfectionism, preoccupation with orderliness and details, and the need for control over one's environment. It is one of the most common personality disorders in the general population, with an estimated prevalence ranging from 1.9% to 7.8%. Despite the fact that patients with OCPD often present for treatment, there is little empirical research on treatments for OCPD, and there is no definitive empirically supported treatment for the condition. This review provides an overview of OCPD, its core features, its common presentation style types, and its impact on functioning. We review the limited treatment research to date and focus on cognitive-behavioral approaches targeting core aspects of OCPD that directly affect functioning in these patients, emphasizing take-home points for clinicians. We also address questions and controversies related to OCPD and its treatment.
```

### Paper 30/44 — `P-D96FCCECBD`
- **paper_id:** `P-D96FCCECBD`
- **Title:** Progressively promoting metacognition in a case of obsessive-compulsive personality disorder treated with metacognitive interpersonal therapy
- **Authors:** Dimaggio G, Carcione A, Salvatore G, Nicolò G et al. (2011) · **Venue:** Psychology and psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Many persons with personality disorders (PD) have problems contemplating mental states and using psychological knowledge to cope with their suffering and solve social problems, the skill termed metacognition in this article. Therapists can focus on metacognitive dysfunctions in order to tailor PD treatment to clients' metacognitive skills. AIMS: To briefly summarize procedures for promoting clients' abilities to define problems in mentalistic terms and use this knowledge to develop new paths towards living an adapted social life, within the context of a continuous regulation of the therapy relationship. METHOD: Qualitative analysis of session transcript excerpts from a good-outcome case treated with metacognitive interpersonal therapy. CONCLUSION: A therapeutic focus on metacognitive dysfunctions and a regulation of the therapy relationship can lead to improvements in symptoms and interpersonal functioning. The possibility of generalizing the procedure and testing it empirically is discussed.
```

### Paper 31/44 — `P-C50EBA3613`
- **paper_id:** `P-C50EBA3613`
- **Title:** Altered spontaneous brain activity in obsessive-compulsive personality disorder
- **Authors:** Lei H, Huang L, Li J, Liu W et al. (2020) · **Venue:** Comprehensive psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 22 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Obsessive-compulsive personality disorder (OCPD) is one of the most prevalent personality disorders in general population. However, neural mechanisms underlying OCPD remain elusive. The aim of this study is to use functional magnetic resonance imaging (fMRI) to examine whether OCPD patients will exhibit altered spontaneous brain activity as compared to healthy controls (HC). Methods Resting-state fMRI data were acquired in 37 OCPD patients and 37 matched HC. Amplitudes of low-frequency fluctuation (ALFF) were calculated and compared between the two groups. Correlation analysis was performed between regional ALFF values and OCPD severity scores. Results Significant group differences in regional ALFF were found in multiple brain regions. Compared to HCs, OCPD subjects had increased ALFF in bilateral caudate, left precuneus, left insula, and left medial superior frontal gyrus, and decreased ALFF in the right fusiform gyrus and left lingual gyrus. The ALFF values in the left precuneus correlated with OCPD severity scores. Limitations We excluded patients with comorbidity and did not conduct cognitive function assessments. Our findings are also limited to cross-sectional analysis. Conclusions OCPD patients exhibit altered spontaneous neural activity as compared to healthy controls in multiple brain regions, which may reflect different characteristic symptoms of OCPD pathophysiology, including cognitive inflexibility, excessive self-control, lower empathy, and visual attention bias.
```

### Paper 32/44 — `P-65702D69E6`
- **paper_id:** `P-65702D69E6`
- **Title:** A family study of obsessive-compulsive disorder
- **Authors:** Nestadt G, Samuels J, Riddle M, Bienvenu OJ 3rd et al. (2000) · **Venue:** Archives of general psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with obsessive-compulsive disorder)
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 379 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The causes of obsessive-compulsive disorder (OCD) are as yet unknown. Evidence of familial aggregation is one approach for investigating the role of genetics in the etiology of this condition. The current study was conducted to determine ifOCD is familial and to investigate possible familial subtypes. Methods Eighty case probands were identified in 5 specialty OCD clinics and 73 community control probands were identified by random-digit dialing. These probands and their first-degree relatives (343 case and 300 control relatives) were blinded to group and evaluated by psychiatrists and doctoral-level clinical psychologists using semistructured instruments. Final diagnoses were assigned by a blinded-consensus procedure. The results were analyzed using logistic regression by the method of generalized estimating equations. Results The lifetime prevalence of OCD was significantly higher in case compared with control relatives (11.7% vs 2.7%) (P Conclusions Obsessive-compulsive disorder is a familial disorder. Obsessions are more specific to the phenotype than are compulsions. Age at onset of OCD is valuable in characterizing a familial subtype.
```

### Paper 33/44 — `P-FD73E60C78`
- **paper_id:** `P-FD73E60C78`
- **Title:** Two-year prevalence and stability of individual DSM-IV criteria for schizotypal, borderline, avoidant, and obsessive-compulsive personality disorders: toward a hybrid model of axis II disorders
- **Authors:** McGlashan TH, Grilo CM, Sanislow CA, Ralevski E et al. (2005) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 182 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective This study tracked the individual criteria of four DSM-IV personality disorders-borderline, schizotypal, avoidant, and obsessive-compulsive personality disorders-and how they change over 2 years. Method This clinical sample of patients with personality disorders was derived from the Collaborative Longitudinal Personality Disorders Study and included all participants with borderline, schizotypal, avoidant, or obsessive-compulsive personality disorder for whom complete 24-month blind follow-up assessments were obtained (N=474). The authors identified and rank-ordered criteria for each of the four personality disorders by their variation in prevalence and changeability (remission) over time. Results The most prevalent and least changeable criteria over 2 years were paranoid ideation and unusual experiences for schizotypal personality disorder, affective instability and anger for borderline personality disorder, feeling inadequate and feeling socially inept for avoidant personality disorder, and rigidity and problems delegating for obsessive-compulsive personality disorder. The least prevalent and most changeable criteria were odd behavior and constricted affect for schizotypal personality disorder, self-injury and behaviors defending against abandonment for borderline personality disorder, avoiding jobs that are interpersonal and avoiding potentially embarrassing situations for avoidant personality disorder, and miserly behaviors and strict moral behaviors for obsessive-compulsive personality disorder. Conclusions These patterns highlight that within personality disorders the relatively fixed criteria are more trait-like and attitudinal, whereas the relatively intermittent criteria are more behavioral and reactive. These patterns suggest that personality disorders are hybrids of traits and symptomatic behaviors and that the interaction of these elements over time helps determine diagnostic stability. These patterns may also inform criterion selection for DSM-V.
```

### Paper 34/44 — `P-D147BA54ED`
- **paper_id:** `P-D147BA54ED`
- **Title:** Predictive value of obsessive-compulsive personality disorder in antiobsessional pharmacological treatment
- **Authors:** Cavedini P, Erzegovesi S, Ronchi P, Bellodi L (1997) · **Venue:** European neuropsychopharmacology : the journal of the European College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 58 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Previous reports have stressed the implication of Personality Disorders as predictors of a poorer treatment outcome in Obsessive-Compulsive Disorder (OCD). The aim of this study was to see whether or not Obsessive-Compulsive Personality Disorder in Obsessive-Compulsive Disorder may be predictive for a poorer outcome to antiobsessive pro-serotonergic pharmacological treatment. For this purpose, 30 OCD patients were divided into two groups according to the presence or absence of Obsessive-Compulsive Personality Disorder. Ten-week standardized treatments with oral SRI drugs were given to look for different outcomes between the two groups in Obsessive-Compulsive symptom severity. At the end of the study we found that the presence of Obsessive-Compulsive Personality Disorder, along with the total number of Personality Disorders, did predict poorer response to pharmacological treatment in OCD.
```

### Paper 35/44 — `P-F98FABFE07`
- **paper_id:** `P-F98FABFE07`
- **Title:** Obsessive-compulsive (anankastic) personality disorder: toward the ICD-11 classification
- **Authors:** Fineberg NA, Reghunandanan S, Kolli S, Atmaca M (2014) · **Venue:** Revista brasileira de psiquiatria (Sao Paulo, Brazil : 1999)
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Obsessive-compulsive personality disorder (OCPD) is an early-onset disorder characterized by perfectionism, need for control, and cognitive rigidity. Its nosological status is currently under review. Historically, OCPD has been conceptualized as bearing a close relationship with obsessive-compulsive disorder (OCD). In this article, we discuss the diagnosis of OCPD in anticipation of its review for the ICD-11, from the perspective of clinical utility, global applicability, and research planning. Considering the recent establishment of an obsessive-compulsive and related disorders (OCRD) category in DSM-5, we focus on the relationship between OCPD and the disorders that are currently thought to bear a close relationship with OCD, including DSM-5 OCRD, and other compulsive disorders such as eating disorder and autistic spectrum disorder (that were not included in the DSM-5 OCRD category), as well as with the personality disorders, focusing on nosological determinants such as phenomenology, course of illness, heritability, environmental risk factors, comorbidity, neurocognitive endophenotypes, and treatment response. Based on this analysis, we attempt to draw conclusions as to its optimal placement in diagnostic systems and draw attention to key research questions that could be explored in field trials.
```

### Paper 36/44 — `P-BA5FF9B87A`
- **paper_id:** `P-BA5FF9B87A`
- **Title:** The Association Between Oral Health and the Tendencies to Obsessive-Compulsive Behavior in Biomedical Students-A Questionnaire Based Study
- **Authors:** Martinovic D, Cernak M, Lasic S, Puizina E et al. (2025) · **Venue:** Medicina (Kaunas, Lithuania)
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Background and Objectives: Oral health is a critical component of overall well-being, and it is highly influenced by psychological factors. While mental health disorders are often associated with poor oral health, the impact of obsessive–compulsive personality disorder (OCPD) tendencies on oral hygiene behaviors remains underexplored. This study aimed to investigate the relationship between OCPD tendencies and oral health behaviors among biomedical students. Materials and Methods: A cross-sectional survey was conducted among 384 biomedical students aged 18–30 years. Participants completed the Hiroshima University Dental Behavior Inventory (HU-DBI) to assess oral health behaviors and the Five Factor Obsessive–Compulsive Inventory—Short Form (FFOCI-SF) to evaluate OCPD tendencies, and they were divided into high and low tendencies groups. Sociodemographic data were also collected. Statistical analysis of all collected data was performed using the MedCalc computer software for Windows®. Results: The higher OCPD tendencies group was older (p = 0.003), with predominantly female students (p = 0.005), and with higher academic grades (p < 0.001). These participants exhibited significantly better HU-DBI total scores compared to the group with the lower tendencies (8.0 (7.0–8.0) vs. 7.0 (6.0–8.0); p < 0.001). Traits such as perfectionism, fastidiousness, and punctiliousness were significantly associated with better oral hygiene practices (p < 0.001). Conclusions: Our results suggest that OCPD tendencies in biomedical students positively influence oral health behaviors through traits like perfectionism and attention to detail, though excessive rigidity may pose risks such as over-brushing. However, future longitudinal larger-scale studies need to address these findings.

1. INTRODUCTION:
Recently oral health has gained a new and comprehensive definition published by the FDI World Dental Federation. What now constitutes oral health is the overall well-being of the mouth, teeth, gums, and related structures, encompassing the ability to perform essential functions such as speaking, smiling, chewing, swallowing, and conveying emotions through facial expressions with confidence and without discomfort, pain, or disease. It is recognized now that oral health exists in a continuum according to the values and attitudes of individuals and communities, reflecting physiological, social, and psychological attributes, and is essential for the overall quality of life [1,2,3]. The oral cavity is often referred to as the “window to health”, and an idea of the brain–stomatognathic axis provides more evidence that the bidirectional effect of oral health and somatic health can be translated also to psychiatric and neurological health [4]. Mental health disorders have a strong association with poor oral health and vice versa [4]. Disorders such as anxiety, depression, schizophrenia, dementia, and personality disorders are often associated with inadequate oral health, increased dental decay, as well as greater tooth loss and temporomandibular disorders [4,5,6].Obsessive–compulsive personality disorder (OCPD) is a mental disorder categorized under Cluster C personality disorders according to DSM V [7]. It is a maladaptive chronic personality disorder characterized by excessive perfectionism and the need for control of the environment and oneself. Even though OCPD and OCD sometimes co-occur, with 25% of persons with OCD having OCPD, these are distinct mental disorders [7,8]. OCD is a mental disorder characterized by obsessions (recurring distressing ideas) and compulsions (recurring actions used to decrease anxiety caused by obsessions) categorized independently from anxiety disorders [7]. The difference is in the ego-syntonic symptoms of OCPD compared to the ego-dystonic symptoms of OCD; in other words, persons with OCPD exhibit their symptoms out of the need for perfection, order, and control while persons with OCD do it to alleviate the anxiety of obsessions [7,8,9]. OCPD constitutes eight personality traits: rigidity, perfectionism, over-attention to detail, miserliness, excessive devotion to work, hyper morality, inability to discard worn or
```

### Paper 37/44 — `P-E3FBCE7DC3`
- **paper_id:** `P-E3FBCE7DC3`
- **Title:** Obsessive-compulsive personality disorder and suicidal behavior: evidence for a positive association in a sample of depressed patients
- **Authors:** Diaconu G, Turecki G (2009) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 28 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To explore the association between obsessive-compulsive personality disorder (OCPD) and suicidal behavior. Method Subjects referred for a psychiatric consultation were evaluated with structured interviews for mood and personality disorders (the Structured Clinical Interview for DSM-III-R and the Structured Clinical Interview for DSM-III-R Axis II Disorders), a history of suicidal behavior, and levels of coping. A total of 311 subjects were investigated using a 3-group design to test the association between OCPD and suicidal behavior, controlling for the presence of depression. Subjects with OCPD and a history of depression were compared to depressed subjects without any Axis II diagnosis and to subjects without depression or personality disorders. The study was conducted at Verdun Community Psychiatric Clinic, Douglas Hospital, McGill University, in Montreal, Quebec, Canada, and subjects were recruited from 2003 until 2005. Results Subjects in the comorbid OCPD-depression group presented increased current and lifetime suicide ideation compared to the groups with depression alone or without depression or personality disorders (P = .004); they also had increased history of suicide attempts (P = .04), which were often multiple attempts (P = .01). They also scored lower on the Reasons for Living Inventory (RFL) and the Death Anxiety Questionnaire. Interestingly, comorbid OCPD-depression patients differed from patients with depression alone on the Moral Objections items of the RFL, on which individuals with OCPD-depression scored lowest. Limitations of this study were its cross-sectional design, retrospective sample, and limited generalizability to the population at large. Conclusions Obsessive-compulsive personality disorder is a factor increasing risk for nonfatal suicidal behavior independently of risk conferred by depressive disorders.
```

### Paper 38/44 — `P-2D7F158C1A`
- **paper_id:** `P-2D7F158C1A`
- **Title:** Gray and white matter alterations in Obsessive-Compulsive Personality Disorder: a data fusion machine learning approach
- **Authors:** Arena L, Peñate W, Rivero F, Marrero RJ et al. (2025) · **Venue:** Frontiers in human neuroscience
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Obsessive-Compulsive Personality Disorder (OCPD) is a complex mental condition marked by excessive perfectionism, orderliness, and rigidity, often starting in adolescence or early adulthood; it affects 1.9% to 7.8% of the population. The disorder differs from Obsessive-Compulsive Disorder (OCD) in an apparent compromise of personality, distorted self-representation, and altered perception of others. Although the two disorders present evident differences, unlike OCD, the neural bases of OCPD are understudied. The few studies conducted so far have identified gray matter alterations in brain regions such as the striatum and prefrontal cortex. However, a comprehensive model of its neurobiology and the eventual contribution of white matter abnormalities are still unclear. One intriguing hypothesis is that regions ascribed to the Default Mode Network are involved in OCPD, similar to what has been shown for OCD and other anxiety disorders. Methods To test this hypothesis, the gray and white matter images of 30 individuals diagnosed with OCPD (73% female, mean age=29.300), and 34 non-OCPD controls (82% female, mean age = 25.599) were analyzed for the first time with a data fusion unsupervised machine learning method known as Parallel Independent Component Analysis (pICA) to detect the joint contribution of these modalities to the OCPD diagnosis. Results Results indicated that two gray matter networks (GM-05 and GM-23) and one white matter network (WM-25) differed between the OCPD and the control group. GM-05 included brain regions belonging to the Default Mode Network and the Salience Network and was significantly correlated with anxiety; GM-23 included portions of the cerebellum, the precuneus, and the fusiform gyrus; WM-25 included white matter portions adjacent to Default Mode Network regions. Discussion These findings shed new light on the gray and white matter contributions to OCPD and may pave the way to developing objective markers of this disorder.
```

### Paper 39/44 — `P-A0B99B7C95`
- **paper_id:** `P-A0B99B7C95`
- **Title:** The association of anxiety disorders and obsessive compulsive personality disorder with anorexia nervosa: evidence from a family study with discussion of nosological and neurodevelopmental implications
- **Authors:** Strober M, Freeman R, Lampert C, Diamond J (2007) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with anorexia nervosa)
- **Discipline Hint:** `genetics` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 97 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background To investigate the association of anorexia nervosa with anxiety disorders through use of a case-control family study design. Method Lifetime prevalence of anxiety disorders and obsessive compulsive personality disorder was determined among 574 first-degree relatives of 152 probands with anorexia nervosa and compared to rates observed among 647 first-degree relatives of 181 never-ill control probands. Results Adjusting for comorbidity of the same illness in the proband, relatives of probands with anorexia nervosa, had a significantly higher prevalence of generalized anxiety, obsessive compulsive disorder, separation anxiety disorder, social phobia, panic disorder, and obsessive compulsive personality disorder compared to relatives of never-ill control probands. Conclusion Anorexia nervosa may share familial liability factors in common with various anxiety phenotypes. In suggesting that a transmitted propensity for anxiety is a key aspect of vulnerability in anorexia nervosa, the findings point to research developments in the affective neurosciences, specifically the neurocircuitry of fear and anxiety, as a heuristic framework in which to interpret aspects of premorbid temperamental anxieties and clinical symptoms.
```

### Paper 40/44 — `P-34C9132790`
- **paper_id:** `P-34C9132790`
- **Title:** Is the road to burnout paved with perfectionism? The prevalence of obsessive-compulsive personality disorder in a clinical longitudinal sample of female patients with stress-related exhaustion
- **Authors:** Reinhardt P, Ellbin S, Carlander A, Hadzibajramovic E et al. (2024) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `broad_landscape` | **Design Hint:** `epidemiological_cohort` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives Few studies have investigated the relationship between stress-related mental health problems and obsessive-compulsive personality disorder (OCPD). Similarly, little research has focused on the moderating effect of OCPD on recovery in clinical patients with stress-related mental health problems. The general aim of this study was to investigate the prevalence of OCPD and the associations between OCPD and level of burnout, anxiety, and depression symptoms, during a 7-years follow-up in a clinical longitudinal sample of female patients with stress-related exhaustion. Method The included patients (n = 84) were referred to a specialist outpatient clinic for patients with stress-related exhaustion between 2006 and 2011. Data was collected at the initial examination and during a 7-year treatment follow-up. Results OCPD was the most common personality disorder in the present clinical sample, with 40% of patients fulfilling the criteria. There was a significant association between OCPD and the degree of burnout symptoms as well as the degree of depression, both at baseline and during the 7-year follow-up. No significant association between OCPD and levels of anxiety was observed. Conclusion The results support the hypothesis that there might be an association between OCPD and stress-related exhaustion, including preservation of symptoms over time. OCPD and its related traits, such as perfectionism, may be important factors to consider when constructing effective treatment and rehabilitation plans for these patients.
```

### Paper 41/44 — `P-D6AD78AEBB`
- **paper_id:** `P-D6AD78AEBB`
- **Title:** Pharmacological interventions for obsessive-compulsive personality disorder
- **Authors:** Alex R, Ferriter M, Jones H, Huband N et al. (2010) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
This is the protocol for a review and there is no abstract. The objectives are as follows:To evaluate the potential beneficial and adverse effects of pharmacological interventions for people with obsessive-compulsive personality disorder and to make recommendations for future areas of research.

BACKGROUND:
Description of the conditionObsessive compulsive personality disorder is a subcategory of personality disorder. The current edition of the Diagnostic and Statistical Manual of Mental Disorders (DSM-IV-TR; APA 2000) defines personality disorder as: “an enduring pattern of inner experience and behaviour that deviates markedly from the expectations of the person’s culture, is pervasive and inflexible, has an onset in adolescence or early adulthood, is stable over time, and leads to distress or impairment”.Obsessive-compulsive personality disorder is identified by traits that include perfectionism, rigidity and stubbornness, and miserliness. It is diagnosed, according to DSM-IV-TR (APA 2000), as follows. Individuals demonstrate a pervasive pattern of preoccupation with orderliness, perfectionism, and mental and interpersonal control, at the expense of flexibility, openness and efficiency, beginning by early adulthood and present in a variety of contexts, as indicated by four (or more) of the following: is preoccupied with details, rules, lists, order, organisation or schedules to the extent that the major point of the activity is lost;shows perfectionism that interferes with task completion (e.g. is unable to complete a project because his or her own overly strict standards are not met);is excessively devoted to work and productivity to the exclusion of leisure activities and friendships (not accounted for by obvious economic necessity);is over conscientious, scrupulous and inflexible about matters of morality, ethics or values (not accounted for by cultural or religious identification);is unable to discard worn-out or worthless objects even when they have no sentimental value;is reluctant to delegate tasks or to work with others unless they submit to exactly his or her way of doing things;adopts a miserly spending style toward both self and others; money is viewed as something to be hoarded for future catastrophes;shows rigidity and stubbornness.The tenth revision of the International Classification of Diseases (ICD-10) refers to this disorder as ‘anankastic personality’ (WHO 1992).According to DSM-IV-TR (APA 2000) the prevalence of obsessive-compulsive personality disorder has been estimated from community samples to be around 1% and from clinical samples around 3% to 10%. Samuels 2002 calculated the prevalence of obsessive-compulsive personality disorder using DSM-IV criteria in a community sample to be 1.2% (Samuels 2002). As is the case with many other personality disorders, the prevalence of obsessive-compulsive personality disorder is generally higher in clinical populations (Zimmerman 2005). Those most likely to receive a diagnosis are white, married, employed males (Nestadt 1991).Nigg 1994 noted in their reviews that while evidence concerning the inheritance of obsessive-compulsive personality disorder is mixed, some research suggests that trait obsessiveness in the normal range is moderately heritable. The condition is associated with other Axis II personality disorders such as paranoid, avoidant and borderline personality disorder (Pfohl B 1995). However, Zimmerman 2005 found an elevated odds ratio of comorbidity with obsessive compulsive personality disorder for paranoid, schizoid and narcissistic but not borderline personality disorder. A common question in the literature on obsessive-compulsive personality disorder concerns the nature of its relationship to the similarly named obsessive-compulsive disorder (OCD) (DSM-IV and ICD-10). The classic distinction between these disorders is that obsessions and compulsions in OCD are thought to be egodystonic (i.e. perceived as originating from outside the self or unacceptable to the self) whereas obsessive-compulsive personality disorder character traits are thought to be ego-syntonic (i.e. perceived as originating from within the self and consistent with an
```

### Paper 42/44 — `P-4FC556CB36`
- **paper_id:** `P-4FC556CB36`
- **Title:** Obsessive-Compulsive Disorder With Co-Occurring Obsessive-Compulsive Personality Disorder: A Practice Focused Review
- **Authors:** Wheaton MG, Ward HE, Pinto A (2022) · **Venue:** Journal of cognitive psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This review article addresses the frequently noted comorbidity between obsessive-compulsive disorder (OCD) and obsessive-compulsive personality disorder (OCPD). We begin by reviewing the recent empirical literature on the co-occurrence of these two conditions and the functional consequences of comorbid OCPD on OCD. We describe theoretical conceptualizations of the links between these disorders, including shared mechanisms that may drive the association between these two distinct conditions. We then provide an overview of diagnostic measures for OCPD and differential diagnosis. We also review data on the impact of comorbid OCPD on cognitive-behavioral treatment for OCD, including how to address potential treatment barriers through which OCPD may complicate OCD treatment. Lastly, we conclude with directions for future research.
```

### Paper 43/44 — `P-039CE46976`
- **paper_id:** `P-039CE46976`
- **Title:** Obsessive-Compulsive (Anankastic) Personality Disorder in the ICD-11: A Scoping Review
- **Authors:** Gecaite-Stonciene J, Lochner C, Marincowitz C, Fineberg NA et al. (2021) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on OCPD)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction: With the shift from a categorical to a dimensional model, ICD-11 has made substantial changes to the diagnosis of personality disorders (PDs), including obsessive-compulsive (anankastic) personality disorder (OCPD). The ICD-11 PD model proposes a single diagnosis of PD with specifications regarding severity and domains. However, a systematic overview of ICD-11 anankastia is lacking. In this review we address the reformulation of the OCPD diagnosis in the ICD-11, and draw comparisons with the DSM-5, with a particular focus on diagnostic validity and clinical utility. We hypothesized that the ICD-11 PD model provides a diagnostically valid and clinically useful approach to OCPD, with specific emphasis on the anankastia domain as the primary trait qualifier. Methods: Literature published from 2010 to 2020 was systematically searched using the PubMed/MEDLINE, PsychInfo, Cochrane, and Web of Sciences search engines, in order to find all articles that addressed ICD-11 anankastia. Relevant articles were collated, and themes of these articles subsequently extracted. Results: Out of the 264 publications identified, 19 articles were included in this review. Four themes were identified, namely (a) overlap of DSM-5 OCPD with the ICD-11 PD model, (b) the factorial structure of the ICD-11 PD model with respect to the anankastia domain, (c) the clinical utility of the ICD-11 PD model, and (d) comparison of the ICD-11 PD model of anankastia with the DSM-5 alternative model for OCPD. Conclusions: The ICD-11 anankastia domain overlaps with DSM-5 OCPD traits, and the factor analyses of the ICD-11 PD model further support the diagnostic validity of this domain. There is some support for the clinical utility of the ICD-11 PD model of anankastia but further studies are needed, including of its relationship to obsessive-compulsive and related disorders.
```

### Paper 44/44 — `P-DADDFD9923`
- **paper_id:** `P-DADDFD9923`
- **Title:** Prevalence, correlates, and comorbidity of DSM-IV obsessive-compulsive personality disorder: results from the National Epidemiologic Survey on Alcohol and Related Conditions
- **Authors:** Grant JE, Mooney ME, Kushner MG (2012) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on OCPD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `epidemiological_cohort` | **Citations:** 55 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although recognized for over 100 years, there is a relative dearth of empirical research on obsessive compulsive personality disorder (OCPD). The goal of the current study is to present nationally representative findings on prevalence, sociodemographic correlates, and comorbidity of OCPD among men and women. The current study uses nationally representative data to examine sociodemographic correlates and comorbidity of OCPD. Face-to-face interviews were conducted with 43,093 adults in the United States. The prevalence of lifetime OCPD was 7.8%, with rates the same for men and women. OCPD was significantly less common in younger adults and in Asians and Hispanics but was significantly more common in individuals with a high school education or less. When sociodemographic variables and other comorbidities were controlled for, current associations remained significant for all mood and anxiety disorders as well as lifetime personality disorders among both men and women. OCPD is a prevalent personality disorder in the US population and is equally represented in men and women. The results highlight the need for further research to identify common pathophysiological elements common to OCPD and associated disorders.
```
