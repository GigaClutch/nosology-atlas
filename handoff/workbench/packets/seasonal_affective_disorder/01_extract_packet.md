# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`seasonal_affective_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/seasonal_affective_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 10 scouted landmarks) across 17 disciplines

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

# TARGET DIAGNOSIS: Major Depressive Disorder with Seasonal Pattern (`seasonal_affective_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `mood` | **Prevalence:** ~0.5–3% (latitude-dependent)
- **DSM-5-TR:** F33.x (Seasonal specifier) | **ICD-11:** 6A71 (Seasonal specifier) | **HiTOP:** Internalizing (Distress)
- **Summary:** Recurrent seasonal onset and remission of depressive episodes; ongoing debate over whether epidemiological prevalence was historically inflated by recall bias.
- **Total Corpus Surveyed:** 291 works | **Core Packet:** 44 works across 17 disciplines
- **Relevance Mix:** comorbidity_interface: 1, core_primary: 43
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Bioethics & Mental Health Law: 1, Clinical Psychology: 4, Cognitive Psychology & Science: 3, Critical Psychiatry: 1, Developmental Psychology: 1, Epidemiology: 5, Genetics & Genomics: 6, History of Psychiatry: 1, Lived Experience & Mad Studies: 1, Neuroscience: 4, Phenomenology: 1, Philosophy of Psychiatry: 3, Psychiatry & Clinical Medicine: 4, Psychopharmacology: 3, Public Health & Policy: 3, Sociology: 1

Write ONLY the valid JSON array to: `outputs/seasonal_affective_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-FF498598C7`
- **paper_id:** `P-FF498598C7`
- **Title:** Seasonality and symptoms of depression: A systematic review of the literature
- **Authors:** Simon Nygaard Øverland, Wojtek Woicik, Lindsey Sikora, Kristoffer J. Whittaker et al. (2019) · **Venue:** Epidemiology and Psychiatric Sciences
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 158 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Across 41 heterogeneous studies there is some support for seasonal variation in clinical depression. The results contest a general population shift towards lower mood at regular intervals.
```

### Paper 2/44 — `P-0B6ED23D7B`
- **paper_id:** `P-0B6ED23D7B`
- **Title:** In a positive light? experiencing Seasonal Affective Disorder (SAD) and the promise of biosolidarity
- **Authors:** Shawn Bodden, H Lorimer, H. Parr (2024) · **Venue:** Social & Cultural Geography
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Treats the condition as idiopathic and idiographic, and discusses low light and social relations. Describes shared experience arising from embodied depression in low light rather than from diagnosis itself.
```

### Paper 3/44 — `P-FC28BFB402`
- **paper_id:** `P-FC28BFB402`
- **Title:** Genome-wide association study of seasonal affective disorder
- **Authors:** Kwo Wei David Ho, Shizhong Han, Jakob Vennike Nielsen, Dubravka Jancic et al. (2018) · **Venue:** Translational Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 31 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Family and twin studies have shown a genetic component to seasonal affective disorder (SAD). A number of candidate gene studies have examined the role of variations within biologically relevant genes in SAD susceptibility, but few genome-wide association studies (GWAS) have been performed to date. The authors aimed to identify genetic risk variants for SAD through GWAS. The authors performed a GWAS for SAD in 1380 cases and 2937 controls of European-American (EA) origin, selected from samples for GWAS of major depressive disorder and of bipolar disorder. Further bioinformatic analyses were conducted to examine additional genomic and biological evidence associated with the top GWAS signals. No susceptibility loci for SAD were identified at a genome-wide significant level. The strongest association was at an intronic variant (rs139459337) within ZBTB20 (odds ratio (OR) = 1.63, p = 8.4 × 10−7), which encodes a transcriptional repressor that has roles in neurogenesis and in adult brain. Expression quantitative trait loci (eQTL) analysis showed that the risk allele “T” of rs139459337 is associated with reduced mRNA expression of ZBTB20 in human temporal cortex (p = 0.028). Zbtb20 is required for normal murine circadian rhythm and for entrainment to a shortened day. Of the 330 human orthologs of murine genes directly repressed by Zbtb20, there were 32 associated with SAD in our sample (at p < 0.05), representing a significant enrichment of ZBTB20 targets among our SAD genetic association signals (fold = 1.93, p = 0.001). ZBTB20 is a candidate susceptibility gene for SAD, based on a convergence of genetic, genomic, and biological evidence. Further studies are necessary to confirm its role in SAD.

INTRODUCTION:
Seasonal affective disorder (SAD) is a form of mood disorder that typically occurs in late fall and winter when periods of daylight are shortest. The hypothesis that light-sensitivity is a core feature of this disorder is supported by the efficacy of bright light and dawn simulation therapies1. Family and twin studies of SAD have suggested a genetic component to its etiology. Studies of the relatives of SAD probands have shown higher than expected rates of the disorder in these family members, with rates in the range of 14–26%2–4. A twin study demonstrated that genetic effects account for at least 29% of the variance in seasonality, including mood variation5.Association studies using the candidate gene approach have been applied to investigate the role of genetic variation within biologically relevant genes in SAD susceptibility. For example, variants in genes related to serotonergic transmission, such as the serotonin transporter gene SLC6A46 and the 5-HT2A receptor gene HTR2A, have been associated with SAD at a suggestive level of significance7,8. Variants in the circadian genes ARNTL, PER2, and NPAS2 have been reported to be associated with SAD9,10. A variant in the melanopsin gene, OPN4, which encodes a retinal protein essential for registering light intensity, was nominally associated with SAD in one report11.Genome-wide association studies (GWAS) have been widely used for identifying common variants associated with complex diseases. In contrast to the candidate gene approach, GWAS allows for testing genetic variants across the genome without reliance on prior knowledge about disease biology. Genetic findings from GWAS are shedding new light on psychiatric disorders, such as depression, schizophrenia, and bipolar disorder12–14. However, GWAS of SAD has to date been limited to one study, which did not report any promising candidate genes15.In the current study, we performed a meta-analysis of GWAS for SAD in 1380 cases and 2937 controls of European-American (EA) origin, selected from samples for GWAS of major depressive disorder (MDD) and of bipolar disorder (BD). We report that ZBTB20 is a candidate susceptibility gene for SAD, based on a convergence of genetic, genomic, and biological evidence.

METHODS:
Study samplesCase-control samples for SAD GWAS were selected from those originally ascertained and assessed for MDD or BD. Informed consent for participation in genetic studies was obtained from all subject
```

### Paper 4/44 — `P-C7422F1AC3`
- **paper_id:** `P-C7422F1AC3`
- **Title:** The Recent History of Seasonal Affective Disorder (SAD)
- **Authors:** Overy, C., Tansey, E. M. (2014) · **Venue:** Wellcome Witnesses to Contemporary Medicine, vol. 51, Queen Mary, University of London
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Clinicians, chronobiologists and patient-organisation representatives discuss causation, melatonin, prevalence and light treatment. The introduction presents the diagnosis as an opportunity to explore how a psychopathological entity is constructed.
```

### Paper 5/44 — `P-E61F39EEFD`
- **paper_id:** `P-E61F39EEFD`
- **Title:** Rates of seasonal affective disorder in children and adolescents
- **Authors:** Susan E. Swedo, J D Pleeter, Dan Richter, C. Hoffman et al. (1995) · **Venue:** American Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 104 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Of 1,835 surveys analysed from a middle and a high school near Washington, D.C., 3.3% were probable cases by questionnaire. Frequency rose with age and was higher in postpubertal girls.
```

### Paper 6/44 — `P-72032CFE72`
- **paper_id:** `P-72032CFE72`
- **Title:** Feeling SAD: embodied geographies of seasonal affective disorder
- **Authors:** Bodden, Shawn, Lorimer, Hayden, Parr, Hester (2025) · **Venue:** Routledge Handbook on spaces of mental health and wellbeing (chapter 16)
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Citation seen, abstract not read during scouting: Chapter on embodied geographies of the condition. No findings are summarised here; another listing dates it 2024.
```

### Paper 7/44 — `P-F1401CE796`
- **paper_id:** `P-F1401CE796`
- **Title:** Seasonal Affective Disorders: Relevance of Icelandic and Icelandic-Canadian Evidence to Etiologic Hypotheses
- **Authors:** Jóhann Axelsson, Jón G. Stefánsson, Andrés Magnússon, Helgi Sigvaldason et al. (2002) · **Venue:** The Canadian Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 61 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Rates were markedly lower in the Icelandic than the non-Icelandic population, apparently not explained by light or climate. The authors infer a genetic contribution and also point to environmental factors unrelated to latitude.
```

### Paper 8/44 — `P-CB78BC7641`
- **paper_id:** `P-CB78BC7641`
- **Title:** Rumination and Vegetative Symptoms: A Test of the Dual Vulnerability Model of Seasonal Depression
- **Authors:** Michael A. Young, Annemarie F. Reardon, Omar A. Azam (2008) · **Venue:** Cognitive Therapy and Research
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 41 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Two within-subject studies used daily data on vegetative and mood symptoms. Rumination moderated the link between vegetative and cognitive-affective symptoms, as the dual vulnerability model predicts.
```

### Paper 9/44 — `P-8EAA7A97E2`
- **paper_id:** `P-8EAA7A97E2`
- **Title:** Seasonality of mood and behavior in the Old Order Amish
- **Authors:** Uttam K. Raheja, Sarah H. Stephens, Braxton D. Mitchell, Kelly J. Rohan et al. (2012) · **Venue:** Journal of Affective Disorders
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 22 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND/OBJECTIVE: We examined seasonality and winter seasonal affective disorder (SAD) in the Old Order Amish of Lancaster County, Pennsylvania, a unique population that prohibits use of network electric light in their homes. METHODS: We estimated SAD using the seasonal pattern assessment questionnaire (SPAQ) in 1306 Amish adults and compared the frequencies of SAD and total SAD (i.e., presence of either SAD or subsyndromal-SAD) between men and women, young and old, and awareness of (ever vs. never heard about) SAD. Heritability of global seasonality score (GSS) was estimated using the maximum likelihood method, including a household effect to capture shared environmental effects. RESULTS: The mean (±SD) GSS was 4.36 (±3.38). Prevalence was 0.84% (95% CI: 0.36-1.58) for SAD and 2.59% (95% CI: 1.69-3.73) for total SAD. Heritability of GSS was 0.14±0.06 (SE) (p=0.002) after adjusting for age, gender, and household effects. LIMITATIONS: Limitations include likely overestimation of the rates of SAD by SPAQ, possible selection bias and recall bias, and limited generalizability of the study. CONCLUSIONS: In the Amish, GSS and SAD prevalence were lower than observed in earlier SPAQ-based studies in other predominantly Caucasian populations. Low heritability of SAD suggests dominant environmental effects. The effects of awareness, age and gender on SAD risk were similar as in previous studies. Identifying factors of resilience to SAD in the face of seasonal changes in the Amish could suggest novel preventative and therapeutic approaches to reduce the impact of SAD in the general population.
```

### Paper 10/44 — `P-CDB39E2835`
- **paper_id:** `P-CDB39E2835`
- **Title:** Major Depression With Seasonal Variation: Is It a Valid Construct?
- **Authors:** Megan K. Traffanstedt, Sheila Mehta, Steven G. LoBello (2016) · **Venue:** Clinical Psychological Science
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with major depression)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 65 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): In a cross-sectional US survey, depression was unrelated to latitude, season or sunlight. The authors suggest seasonal depression may be rooted in folk psychology and that the modifier is not supported by objective data.
```

### Paper 11/44 — `P-71A0C28FBF`
- **paper_id:** `P-71A0C28FBF`
- **Title:** Sleep and circadian rhythm profiles in seasonal depression
- **Authors:** Wescott DL, Wallace ML, Hasler BP, Klevens AM et al. (2022) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Sleep and circadian rhythm disruptions are symptoms of, and hypothesized underlying mechanisms in, seasonal depression. Discrepant observational findings and mixed responses to sleep/circadian-based treatments suggest heterogenous sleep and circadian disruptions in seasonal depression, despite these disruptions historically conceptualized as delayed circadian phase and hypersomnia. This study used a data-driven cluster analysis to characterize sleep/circadian profiles in seasonal depression to identify treatment targets for future interventions. Biobehavioral measures of sleep and circadian rhythms were assessed during the winter in individuals with Seasonal Affective Disorder (SAD), subsyndromal-SAD (S-SAD), or nonseasonal, never depressed controls (total sample N = 103). The following variables were used in the cluster analysis: circadian phase (from dim light melatonin onset), midsleep timing, total sleep time, sleep efficiency, regularity of midsleep timing, and nap duration (all from wrist actigraphy). Sleep and circadian variables were compared across clusters and controls. Despite limited sleep/circadian differences between diagnostic groups, there were two reliable (Jaccard Coefficients >0.75) sleep/circadian profiles in SAD/S-SAD individuals: a 'Disrupted sleep' cluster, characterized by irregular and fragmented sleep and an 'Advanced' cluster, characterized by early sleep and circadian timing and longer total sleep times (>7.5 h). Clusters did not differ by depression severity. Midsleep correlated with DLMO (r = 0.56), irregularity (r = 0.3), and total sleep time (r = -0.27). Sleep and circadian disruptions in seasonal depression are not uniformly characterized by hypersomnia and circadian phase delay. Presence of distinct sleep and circadian subgroups in seasonal depression may predict successful treatment response. Prospective assessment and tailoring of individual sleep and circadian disruptions may reduce treatment failures.
```

### Paper 12/44 — `P-FBF1CB6E32`
- **paper_id:** `P-FBF1CB6E32`
- **Title:** Seasonality in seeking mental health information on Google
- **Authors:** Ayers JW, Althouse BM, Allem JP, Rosenquist JN et al. (2013) · **Venue:** American journal of preventive medicine
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `sociology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 123 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Population mental health surveillance is an important challenge limited by resource constraints, long time lags in data collection, and stigma. One promising approach to bridge similar gaps elsewhere has been the use of passively generated digital data. Purpose This article assesses the viability of aggregate Internet search queries for real-time monitoring of several mental health problems, specifically in regard to seasonal patterns of seeking out mental health information. Methods All Google mental health queries were monitored in the U.S. and Australia from 2006 to 2010. Additionally, queries were subdivided among those including the terms ADHD (attention deficit-hyperactivity disorder); anxiety; bipolar; depression; anorexia or bulimia (eating disorders); OCD (obsessive-compulsive disorder); schizophrenia; and suicide. A wavelet phase analysis was used to isolate seasonal components in the trends, and based on this model, the mean search volume in winter was compared with that in summer, as performed in 2012. Results All mental health queries followed seasonal patterns with winter peaks and summer troughs amounting to a 14% (95% CI=11%, 16%) difference in volume for the U.S. and 11% (95% CI=7%, 15%) for Australia. These patterns also were evident for all specific subcategories of illness or problem. For instance, seasonal differences ranged from 7% (95% CI=5%, 10%) for anxiety (followed by OCD, bipolar, depression, suicide, ADHD, schizophrenia) to 37% (95% CI=31%, 44%) for eating disorder queries in the U.S. Several nonclinical motivators for query seasonality (such as media trends or academic interest) were explored and rejected. Conclusions Information seeking on Google across all major mental illnesses and/or problems followed seasonal patterns similar to those found for seasonal affective disorder. These are the first data published on patterns of seasonality in information seeking encompassing all the major mental illnesses, notable also because they likely would have gone undetected using traditional surveillance.
```

### Paper 13/44 — `P-DB93010681`
- **paper_id:** `P-DB93010681`
- **Title:** The Efficacy of Light Therapy in the Treatment of Seasonal Affective Disorder: A Meta-Analysis of Randomized Controlled Trials
- **Authors:** Pjrek E, Friedrich ME, Cambioli L, Dold M et al. (2020) · **Venue:** Psychotherapy and psychosomatics
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 99 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Bright light therapy (BLT) has been used as a treatment for seasonal affective disorder (SAD) for over 30 years. This meta-analysis was aimed to assess the efficacy of BLT in the treatment of SAD in adults. Method We performed a systematic literature search including randomized, single- or double-blind clinical trials investigating BLT (≥1,000 lx, light box or light visor) against dim light (≤400 lx) or sham/low-density negative ion generators as placebo. Only first-period data were used from crossover trials. The primary outcome was the post-treatment depression score measured by validated scales, and the secondary outcome was the rate of response to treatment. Results A total of 19 studies finally met our predefined inclusion criteria. BLT was superior over placebo with a standardized mean difference of -0.37 (95% CI: -0.63 to -0.12) for depression ratings (18 studies, 610 patients) and a risk ratio of 1.42 (95% CI: 1.08-1.85) for response to active treatment (16 studies, 559 patients). We found no evidence for a publication bias, but moderate heterogeneity of the studies and a moderate-to-high risk of bias. Conclusions BLT can be regarded as an effective treatment for SAD, but the available evidence stems from methodologically heterogeneous studies with small-to-medium sample sizes, necessitating larger high-quality clinical trials.
```

### Paper 14/44 — `P-141C796132`
- **paper_id:** `P-141C796132`
- **Title:** Calibration of response and remission cut-points on the Beck Depression Inventory-Second Edition for monitoring seasonal affective disorder treatment outcomes
- **Authors:** Reeves GM, Rohan KJ, Langenberg P, Snitker S et al. (2012) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `qualitative` | **Citations:** 33 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundThe purpose of this study is to define treatment response and remission cut-point scores for the Beck Depression Inventory-Second Edition (BDI-II) when used to monitor a seasonal affective disorder (SAD) episode.MethodsData from two published randomized clinical trials for SAD were utilized to complete a ROC analysis to define response and remission thresholds for the BDI-II. The Structured Interview Guide for the Hamilton Rating Scale for Depression-Seasonal Affective Disorder Version (SIGH-SAD) was used as a reference standard. Data from the two trials included BDI-II and SIGH-SAD scores for patients at baseline, 6 weeks (post-treatment), and 1 year (next winter).ResultsBDI-II score of ≤9 was the derived criterion for remission of SAD, and BDI-II score decrease of 50% from baseline was the criterion for treatment response.LimitationsStudy participants were primarily female (94%) and Caucasian (80%) so demographic diversity of the sample was limited.ConclusionThis study validated BDI-II scores compared to the SIGH-SAD reference standard. The BDI-II has greater potential for widespread use by clinicians than the SIGH-SAD to monitor SAD patients because it is a brief self-report instrument that can be conveniently administered in the waiting room.

INTRODUCTION:
Standardized outcome tools help the practicing clinician distinguish response (partial symptom reduction) from remission (full return to healthy functioning). This distinction is important in depression treatment, since patients often fail to achieve remission after an adequate treatment trial (Trivedi et al. 2006). A prospective, naturalistic study of individuals with a first lifetime major depressive episode found that patients with incomplete remission of depression experienced more rapid depression recurrence and had more chronic major depressive episodes (>2 years) compared to patients with full remission (Judd et al. 2000). Patients with residual depression symptoms have also demonstrated worse social/relationship and occupational outcomes compared to patients who achieved remission (Kennedy and Paykel 2004).A challenge, however, in using outcome measures to determine treatment response and remission is that scores may not be validated for specific depression subgroups. One subtype of major depressive disorder is seasonal affective disorder (SAD). Patients with SAD experience marked changes in mood and activity over the fall/winter months and spontaneous remission of symptoms in the spring/summer. These patients often present with significant atypical depressive symptoms, including low energy, increased appetite/weight gain, hypersomnia, and carbohydrate craving (Rosenthal et al. 1984). Individuals with SAD often require ongoing monitoring because of the highly recurrent nature of this disorder (Sakamoto et al. 1995; Schwartz et al. 1996), and the seasonal pattern of symptoms allows for a more predictable time frame to assess for recurrence of symptoms. Prevention of subsequent mood episodes and early intervention is a major public health concern in SAD management (Rohan et al. 2009). In one study of over 1000 SAD patients, individuals reported an average of 13 previous seasonal depression episodes (Modell et al. 2005).A standard clinical research tool to assess SAD symptom severity and treatment response is the Structured Interview Guide for the Hamilton Rating Scale for Depression-Seasonal Affective Disorder Version (SIGH-SAD; Williams et al. 1992). This semi-structured interview tool is not useful for widespread use in community treatment because of lengthy administration time and required training.The Beck Depression Inventory-Second Edition (BDI-II; Beck et al. 1996b) is a commonly used treatment outcome measure for non-seasonal depression. The BDI-II can be used in both primary and specialty care settings because it is a self-report measure and takes only 5-10 minutes to complete.To our knowledge, the BDI-II has never been calibrated to the SIGH-SAD, the reference standard in SAD research, in order to establish appropriate cut-point scores for SAD treatment response and remission. The purpose of this study was to identify appropriate
```

### Paper 15/44 — `P-493E033D81`
- **paper_id:** `P-493E033D81`
- **Title:** Understanding seasonal affective disorder and experiences in northern Norway
- **Authors:** Stuhlmiller CM (1998) · **Venue:** Image--the journal of nursing scholarship
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `anthropology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose To better understand a diagnosis corresponding to mental distress and sleep disturbance associated with seasonal change known as seasonal affective disorder (SAD). Design This ethnographically guided investigation, conducted from 1993 through 1995 in Tromsøo, Norway at a latitude of 69 degrees north describes how the residents experience extreme seasonal change. Method Qualitative interview data from 28 participants plus observation, folk wisdom, and literature were used to describe local understanding of seasonality and illustrate how cultural values, meanings, and practices can contribute to alternative experiences that differ from scientists' expectations. Findings While there is evidence that human physiologic alterations occur in response to the changing seasonal patterns of light and dark and to a greater extent, at latitudes further from the equator, the findings related to psychological changes and their causes remain inconsistent and controversial. Conclusion Investigators concerned with the effects of seasonal change should be aware of and develop an appreciation of cultural perception and adaptation.
```

### Paper 16/44 — `P-8B3CF1B5F8`
- **paper_id:** `P-8B3CF1B5F8`
- **Title:** Declarative Memory Impairment and Emotional Bias in Recurrent Depression with a Seasonal Pattern: The Interplay between Emotion and Cognition in Seasonal Affective Disorder
- **Authors:** Iorio C, Pacitti F, Rossi A, Iorio P et al. (2022) · **Venue:** Brain sciences
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Seasonal Affective Disorder (SAD) is a subtype of Major Depressive Disorder (MDD) with a seasonal pattern. Although it is a pathological condition limited to specific seasons of the year, during the symptomatic period, patients may experience a significant impairment of well-being and daily quality of life as a result of the depressed mood, associated with other symptoms defined as atypical of MDD. While extensive evidence of memory deficits has been found in MDD, explicit memory impairments in SAD are insufficiently studied. This study aims to investigate the cognitive processing of emotional stimuli in women with SAD, in particular the interplay between emotions and declarative memory. One hundred and twenty young women, screened from an initial number of 1125 university students, were divided into two groups, an experimental one that included 60 medically untreated women affected by “winter type SAD” and a control group of 60 non-SAD women. Different subjects were randomly submitted to two types of audio−visual stories, neutral or arousal, and then their memory performances were analyzed by means of a free-recall test and a recognition memory test. In both the free-recall test (p < 0.008) and in the recognition memory test (p < 0.002), the SAD group showed impaired memory performances. Taken together, our novel key findings suggest that SAD is characterized by impairment in declarative memory and attentional bias for emotional negative stimuli.
```

### Paper 17/44 — `P-9E3FA9D29A`
- **paper_id:** `P-9E3FA9D29A`
- **Title:** Pathophysiology of seasonal affective disorder: a review
- **Authors:** Lam RW, Levitan RD (2000) · **Venue:** Journal of psychiatry & neuroscience : JPN
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `historical` | **Citations:** 107 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The study of the pathophysiology of seasonal affective disorder (SAD, also known as winter depression) has historically been intimately linked to investigations into the mechanisms of action of light therapy. This paper reviews the studies on the pathophysiology of SAD with emphasis on circadian, neurotransmitter, and genetic hypotheses. There is substantial evidence for circadian phase shift and serotonergic hypotheses, but conflicting results may indicate that SAD is a biologically heterogeneous condition. Recent progress in defining the molecular mechanisms of the human circadian clock and retinal phototransduction of light will provide important new directions for future studies of the etiology and pathophysiology of SAD.
```

### Paper 18/44 — `P-DF6E6301D4`
- **paper_id:** `P-DF6E6301D4`
- **Title:** A missense variant (P10L) of the melanopsin (OPN4) gene in seasonal affective disorder
- **Authors:** Roecklein KA, Rohan KJ, Duncan WC, Rollag MD et al. (2009) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `historical` | **Citations:** 104 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Melanopsin, a non-visual photopigment, may play a role in aberrant responses to low winter light levels in Seasonal Affective Disorder (SAD). We hypothesize that functional sequence variation in the melanopsin gene could contribute to increasing the light needed for normal functioning during winter in SAD. Methods Associations between alleles, genotypes, and haplotypes of melanopsin in SAD participants (n=130) were performed relative to controls with no history of psychopathology (n=90). Results SAD participants had a higher frequency of the homozygous minor genotype (T/T) for the missense variant rs2675703 (P10L) than controls, compared to the combined frequencies of C/C and C/T. Individuals with the T/T genotype were 5.6 times more likely to be in the SAD group than the control group, and all 7 (5%) of individuals with the T/T genotype at P10L were in the SAD group. Limitations The study examined only one molecular component of the non-visual light input pathway, and recruitment methods for the comparison groups differed. Conclusion These findings support the hypothesis that melanopsin variants may predispose some individuals to SAD. Characterizing the genetic basis for deficits in the non-visual light input pathway has the potential to define mechanisms underlying the pathological response to light in SAD, which may improve treatment.
```

### Paper 19/44 — `P-BA3D8829FC`
- **paper_id:** `P-BA3D8829FC`
- **Title:** Global prevalence of seasonal affective disorder by latitude: A systematic review and meta-analysis
- **Authors:** Kim K, Kim J, Jung S, Kim HW et al. (2025) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `meta_analysis` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Seasonal affective disorder (SAD) has been reported globally, yet no comprehensive meta-analysis has systematically examined the association between latitude and SAD prevalence. This study aimed to investigate the relationship between latitude and the prevalence of SAD, subsyndromal SAD (SSAD), and summer-type SAD. Methods A systematic search was conducted in Medline, Embase, Web of Science, Scopus, and ScienceDirect on May 23, 2025. Eligible studies were cross-sectional and used the Seasonal Pattern Assessment Questionnaire (SPAQ) to diagnose SAD. Data were extracted on prevalence, latitude, age, sex, region, income level, and Köppen climate zones. Pooled prevalence rates were calculated using a random-effects model. Meta-regression and subgroup analyses were performed to assess the influence of latitude and other moderators. Results Twenty-four studies with 32,866 participants were included. The pooled prevalence of SAD was 5.01% [4.15-5.86], SSAD was 9.37% [7.55-11.18], and summer-type SAD was 0.57% [0.36-0.79]. Meta-regression revealed a significant positive association between latitude and both SAD (β = 0.2, p Conclusion This meta-analysis provides quantitative evidence that higher latitude is significantly associated with increased prevalence of SAD and SSAD. These findings underscore the potential role of seasonal light variation in the pathogenesis of winter-pattern depressive disorders. Systematic review registration CRD42023413121.
```

### Paper 20/44 — `P-9D6142392F`
- **paper_id:** `P-9D6142392F`
- **Title:** Treatment measures for seasonal affective disorder: A network meta-analysis
- **Authors:** Chen ZW, Zhang XF, Tu ZM (2024) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The purpose of this study was to assess the potential effectiveness of several mainstream therapies, including phototherapy, antidepressants, cognitive-behavioral therapy, and negative ion generators, in the treatment of Seasonal Affective Disorder (SAD). Methods A systematic search of PubMed, Embase, Cochrane, and WOS databases was conducted from January 1975 to December 3, 2022. Randomized controlled trials meeting predefined selection criteria for the treatment of SAD using mainstream therapeutic approaches were identified. After reviewing abstracts, data were synthesized and categorized based on the type of intervention and the targeted disorder. Results A total of 21 randomized controlled trials, involving 1037 participants, were included. The standardized mean difference of depression scores and corresponding 95 % confidence intervals were calculated to assess the efficacy of phototherapy for Seasonal Affective Disorder. The meta-analysis revealed that phototherapy was significantly more effective than other intervention groups or control therapies, with an effect size of 4.64(2.38,7.03). Subgroup analysis demonstrated that no factors could explain the significant heterogeneity observed. Phototherapy exhibited statistically significant mild to moderate therapeutic effects in alleviating depressive symptoms and can be considered as a clinical therapy for treating Seasonal Affective Disorder. However, the quality of evidence remains low, and further well-designed, larger sample size, and high-quality studies are needed to confirm the efficacy of phototherapy in treating Seasonal Affective Disorder. Conclusion In conclusion, our systematic review and meta-analysis indicate that bright light therapy is a promising first-line non-pharmacological treatment for Seasonal Affective Disorder (SAD), showing significant improvement in mood symptoms compared to placebo. The findings support the use of bright light therapy as an effective and well-tolerated intervention for SAD. However, further large-scale, multicenter randomized controlled trials with long-term follow-up are needed to assess the long-term efficacy and safety of different treatment approaches for SAD.
```

### Paper 21/44 — `P-3BCAB2B336`
- **paper_id:** `P-3BCAB2B336`
- **Title:** Ethics analysis of light and vitamin D therapies for seasonal affective disorder
- **Authors:** Stanak M, Strohmaier C (2020) · **Venue:** International journal of technology assessment in health care
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `bioethics_law` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The aim of this ethics analysis was to highlight the overt and covert value issues with regard to two health technologies (light therapy and vitamin D therapy), the health technology assessment (HTA) and the disease of seasonal affective disorder (SAD). The present ethics analysis served as a chapter of a full HTA report that aimed to assist decision makers concerning the two technologies. Method First, we used the revised Socratic approach of Hofmann et al. to build overarching topics of ethical issues, and then, we conducted a hand search and a comprehensive systematic literature search on between 12 and 14 February 2019 in seven databases. Results The concrete ethical issues found concerned vulnerability of the target population and the imperative to treat depressive symptoms for the sake of preventing future harm. Further disease-related ethical issues concerned the questionable nature of SAD as a disease, autonomy, authenticity, and capacity for decision making of SAD patients, and the potential stigma related to the underdiagnosis of SAD, which is contrasted with the concern over unnecessary medicalization. Regarding the interventions and comparators, the ethical issues found concerned their benefit-harm ratios and the question of social inequality. The ethical issues related to the assessment process relate to the choice of comparators and the input data for the selected health economic studies. Conclusions The concrete ethical issues related to the interventions, the disease, and the assessment process itself were made overt in this ethics analysis. The ethics analysis provided an (additional) value context for making future decisions regarding light and vitamin D therapies.
```

### Paper 22/44 — `P-E3FA669BE6`
- **paper_id:** `P-E3FA669BE6`
- **Title:** A protocol for the Hamilton Rating Scale for Depression: Item scoring rules, Rater training, and outcome accuracy with data on its application in a clinical trial
- **Authors:** Rohan KJ, Rough JN, Evans M, Ho SY et al. (2016) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `public_health` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 72 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background We present a fully articulated protocol for the Hamilton Rating Scale for Depression (HAM-D), including item scoring rules, rater training procedures, and a data management algorithm to increase accuracy of scores prior to outcome analyses. The latter involves identifying potentially inaccurate scores as interviews with discrepancies between two independent raters on the basis of either scores >=5-point difference) or meeting threshold for depression recurrence status, a long-term treatment outcome with public health significance. Discrepancies are resolved by assigning two new raters, identifying items with disagreement per an algorithm, and reaching consensus on the most accurate scores for those items. Methods These methods were applied in a clinical trial where the primary outcome was the Structured Interview Guide for the Hamilton Rating Scale for Depression-Seasonal Affective Disorder version (SIGH-SAD), which includes the 21-item HAM-D and 8 items assessing atypical symptoms. 177 seasonally depressed adult patients were enrolled and interviewed at 10 time points across treatment and the 2-year followup interval for a total of 1589 completed interviews with 1535 (96.6%) archived. Results Inter-rater reliability ranged from ICCs of .923-.967. Only 86 (5.6%) interviews met criteria for a between-rater discrepancy. HAM-D items "Depressed Mood", "Work and Activities", "Middle Insomnia", and "Hypochondriasis" and Atypical items "Fatigability" and "Hypersomnia" contributed most to discrepancies. Limitations Generalizability beyond well-trained, experienced raters in a clinical trial is unknown. Conclusions Researchers might want to consider adopting this protocol in part or full. Clinicians might want to tailor it to their needs.
```

### Paper 23/44 — `P-FAC4C0E8DD`
- **paper_id:** `P-FAC4C0E8DD`
- **Title:** Emotion (Stanford Encyclopedia of Philosophy)
- **Authors:** Scarantino, Andrea (2018) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — SEP philosophy entry directly discussing Seasonal Affective (SAD))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
1. Defining the Emotions: What are the Desiderata?

Two broad desiderata have governed the project of defining emotions in
both philosophy and affective science: (a) Achieving compatibility
with ordinary linguistic usage, and (b) Achieving theoretical
fruitfulness. A definition that aims exclusively at (a) is a
 descriptive definition. A definition that aims at (b) at the
cost of possibly violating some ordinary intuitions is
 prescriptive . To secure ordinary language compatibility,
traditional philosophers have relied on introspection, thought
experiments, casual observation, gleaning of insights from literary
texts and other artistic sources, and more recently, experimental
tests of ordinary intuitions and of the psychological processes
underlying them performed within “experimental
philosophy”.

Scientists have also been interested in the study of folk emotion
concepts, and they have applied to them experimental techniques common
in the psychology of concepts. These techniques have revealed that
emotion concepts, like most ordinary concepts, are prototypically
organized (Fehr & Russell 1984). There are better and worse
examples of emotions as ordinarily understood (e.g., fear is a better
example of emotion than awe) and there are borderline cases, such as
boredom: on those, ordinary language users are split as to whether
they qualify as emotions. A variety of psychological structures have
been proposed by concept theorists to account for membership in folk
emotion categories, including similarity to prototypes, exemplars,
perceptual symbols and others (Fehr & Russell 1984; Wilson-Mendenhall et al.
2011).

What philosophers and affective scientists aim to offer are
prescriptive definitions of emotions that preserve as much ordinary
language compatibility as it is compatible with serving
interest-dependent theoretical objectives. One reason why
theoreticians are not merely interested in outlining the contours of
folk emotion concepts through descriptive definitions is that they
suspect that such concepts may include widely diverse items that are
not amenable to any robust theoretical generalizations.

At first blush, the things we ordinarily call emotions differ from one
another along several dimensions. For example, some emotions are
occurrences (e.g., panic), and others are dispositions (e.g.,
hostility); some are short-lived (e.g., anger) and others are
long-lived (e.g., grief); some involve primitive cognitive processing
(e.g., fear of a suddenly looming object), and others involve
sophisticated cognitive processing (e.g., fear of losing a chess
match); some are conscious (e.g., disgust about an insect in the
mouth) and others are unconscious (e.g., unconscious fear of failing
in life); some have prototypical facial expressions (e.g., surprise)
and others lack them (e.g., regret). Some involve strong motivations
to act (e.g., rage) and others do not (e.g., sadness). Some are
present across species (e.g., fear) and others are exclusively human
(e.g., schadenfreude). And so on.

This multi-dimensional heterogeneity has led some to conclude that
folk emotion categories do not designate natural kinds, either with
respect to the generic category of emotion (Rorty 1980b, 2003; Griffiths 1997;
Russell 2003; Zachar 2006; Kagan 2007, 2010) or with respect to
specific emotion categories such as anger, fear, happiness, disgust,
and so on (Scarantino 2012; Barrett 2006, 2017). Others have
argued that there is, nevertheless, enough homogeneity among instances
of folk emotion categories to allow them to qualify as natural kinds
(e.g., Charland 2002; Prinz 2004; Zinck & Newen 2008).

The concept of a natural kind is itself contentious and
probably more suitable for discussing the categories affective
scientists are interested in, so we will speak of theoretical
kinds instead, understood as groupings of entities that
participate in a body of philosophically or scientifically interesting
generalizations due to some set of properties they have in common.

Whether folk emotion categories are homogeneous enough to qualify as
theoretical kinds has important methodological implications. To the
extent that they are, the prescriptive defini
```

### Paper 24/44 — `P-E890E23A8E`
- **paper_id:** `P-E890E23A8E`
- **Title:** Polysomnography in seasonal affective disorder: A systematic review and meta-analysis
- **Authors:** Bertrand L, d'Ortho MP, Reynaud E, Lejoyeux M et al. (2021) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background . Although sleep disturbances are ubiquitous in depression, studies assessing sleep architecture lead to conflicting results, possibly because of the heterogeneity in this disorder. We aimed to focus on Seasonal Affective Disorder (SAD), which is directly associated with circadian and sleep homeostasis impairments. Methods . A systematic search was conducted in July 2019. Original papers reporting data about night sleep architecture using polysomnography (PSG), in SAD or remitted-SAD and controls, were included. Results . Seven studies were retained and included 183 individuals, including 109 patients with SAD and 74 healthy controls. The random-effects meta-analysis showed that rapid eye movement sleep (REM) was significantly increased in SAD compared to controls (REM amount: SMD=1[0.11,1.88], p = 0.027; REM percentage: SMD=0.71[0.02,1.40], p = 0.045). Remitted SAD patients, compared to controls, also had a significantly increased REM sleep (REM amount: SMD=1.84[0.78,2.90], p Limitations . Most studies had small sample size, with no placebo group and with open designs. Conclusions . REM sleep amount and latency appear altered both during the acute and remitted phase of SAD, representing trait markers with interesting diagnosis and therapeutic implications.
```

### Paper 25/44 — `P-8EB74A90E0`
- **paper_id:** `P-8EB74A90E0`
- **Title:** Light therapy in non-seasonal depression: An update meta-analysis
- **Authors:** Tao L, Jiang R, Zhang K, Qian Z et al. (2020) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 89 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The effect of light therapy in treating seasonal affective disorder has been demonstrated amongst previous studies. However, the effect of light therapy in treating non-seasonal depression remains unclear. This meta-analysis aimed to determine the efficacy of light therapy in non-seasonal depression. We searched for randomized controlled trials (RCTs) in the PubMed, Web of Science, Chinese National Knowledge Infrastructure, and Chinese Biomedical Database up to February 2020. The pooled post-trial standardized mean difference in depression scores with corresponding 95% confidence intervals was calculated to evaluate the efficacy of light therapy in non-seasonal depression. A total of 23 RCTs with 1120 participants were included. The meta-analysis demonstrated the light therapy was significantly more effective than comparative treatments. Subgroup analyses revealed that none of the factors explained the significantly heterogeneity. Light therapy has a statistically significant mild to moderate treatment effect in reducing depressive symptoms, can be used as a clinical therapy in treating non-seasonal depression. But the quality of evidence is still low, more well-designed studies with larger sample size and high quality are needed to confirm the efficiency of light therapy in treating non-seasonal depression.
```

### Paper 26/44 — `P-DAC13C5110`
- **paper_id:** `P-DAC13C5110`
- **Title:** Childhood maltreatment reports in adult seasonal affective disorder: Associations with sleep disturbances, maladaptive cognitions, and brooding
- **Authors:** Wang YS, Friedman AL, Jakubowski KP, Wescott DL et al. (2021) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Although childhood maltreatment has been studied in multiple psychopathologies, its role in Seasonal Affective Disorder (SAD) is unknown. The current study examined possible mediators of the relationship between retrospectively-reported childhood maltreatment and adult SAD symptom severity during a major depressive episode in winter. Methods Participants (N = 113), ages 18 to 65, completed measures of childhood maltreatment, SAD severity, sleep disturbances, ruminative brooding, and maladaptive cognitions. Mediation analyses testing the relationship between childhood maltreatment and SAD symptom severity via sleep and cognitive factors were conducted using PROCESS (Hayes, 2012). Results Mediation analyses suggested that insomnia, hypersomnia, brooding, and seasonal maladaptive beliefs may account for the association between childhood maltreatment and SAD symptom severity. Limitations Analyses were cross-sectional and should be interpreted with caution. Participants completed self-report childhood trauma measure retrospectively as adults. Conclusion The present study is the first to examine childhood maltreatment in SAD, a disorder commonly viewed with circadian etiology. Covariance between childhood maltreatment and SAD symptom severity is indirectly explained by sleep difficulties, cognitive factors, and brooding, which may suggest therapeutic targets if replicated in longitudinal or experimental manipulations of sleep and cognition.
```

### Paper 27/44 — `P-E87F2E1103`
- **paper_id:** `P-E87F2E1103`
- **Title:** The Role of Water-Soluble Vitamins and Vitamin D in Prevention and Treatment of Depression and Seasonal Affective Disorder in Adults
- **Authors:** Jahan-Mihan A, Stevens P, Medero-Alfonso S, Brace G et al. (2024) · **Venue:** Nutrients
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Depression is a major global health concern expected to worsen by 2030. In 2019, 28 million individuals were affected by depressive disorders. Dietary and supplemental vitamins show overall favorable preventative and therapeutic effects on depression. B vitamins are crucial for neurological function and mood regulation. Deficiencies in these vitamins are linked to depression. Studies on individual B vitamins show promise in improving depressive symptoms, particularly thiamin, riboflavin, niacin, and folate. Vitamin C deficiency may heighten depressive symptoms, but its exact role is not fully understood. Seasonal Affective Disorder (SAD) is associated with insufficient sunlight exposure and vitamin D deficiency. Vitamin D supplementation for SAD shows inconsistent results due to methodological variations. Further investigation is needed to understand the mechanisms of vitamins in depression treatment. Moreover, more research on SAD and light therapy's efficacy and underlying mechanisms involving photoreceptors, enzymes, and immune markers is needed. Although dietary and supplemental vitamins show overall favorable preventative and therapeutic effects on depression, dietitians treating psychiatric disorders face challenges due to diverse study designs, making direct comparisons difficult. Therefore, this article reviews the current literature to assess the role of dietary and supplemental vitamins in the prevention and treatment of depression. This review found that, although evidence supports the role of B vitamins and vitamins C and D in preventing and treating depression, further research is needed to clarify their mechanisms of action and determine the most effective intervention strategies.
```

### Paper 28/44 — `P-378D064F3D`
- **paper_id:** `P-378D064F3D`
- **Title:** Risk for Seasonal Affective Disorder (SAD) Linked to Circadian Clock Gene Variants
- **Authors:** Dang T, Russel WA, Saad T, Dhawka L et al. (2023) · **Venue:** Biology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Molecular pathways affecting mood are associated with circadian clock gene variants and are influenced, in part, by the circadian clock, but the molecular mechanisms underlying this link are poorly understood. We use machine learning and statistical analyses to determine the circadian gene variants and clinical features most highly associated with symptoms of seasonality and seasonal affective disorder (SAD) in a deeply phenotyped population sample. We report sex-specific clock gene effects on seasonality and SAD symptoms; genotypic combinations of CLOCK3111/ZBTB20 and PER2/PER3B were significant genetic risk factors for males, and CRY2/PER3C and CRY2/PER3-VNTR were significant risk factors for females. Anxiety, eveningness, and increasing age were significant clinical risk factors for seasonality and SAD for females. Protective factors for SAD symptoms (in females only) included single gene variants: CRY1-GG and PER3-VNTR-4,5. Clock gene effects were partially or fully mediated by diurnal preference or chronotype, suggesting multiple indirect effects of clock genes on seasonality symptoms. Interestingly, protective effects of CRY1-GG, PER3-VNTR-4,5, and ZBTB20 genotypes on seasonality and depression were not mediated by chronotype, suggesting some clock variants have direct effects on depressive symptoms related to SAD. Our results support previous links between CRY2, PER2, and ZBTB20 genes and identify novel links for CLOCK and PER3 with symptoms of seasonality and SAD. Our findings reinforce the sex-specific nature of circadian clock influences on seasonality and SAD and underscore the multiple pathways by which clock variants affect downstream mood pathways via direct and indirect mechanisms.
```

### Paper 29/44 — `P-99B8AB7342`
- **paper_id:** `P-99B8AB7342`
- **Title:** Melatonin and agomelatine for preventing seasonal affective disorder
- **Authors:** Nussbaumer-Streit B, Greenblatt A, Kaminski-Hartenthaler A, Van Noord MG et al. (2019) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `systematic_review` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Seasonal affective disorder (SAD) is a seasonal pattern of recurrent major depressive episodes that most commonly starts in autumn or winter and remits in spring. The prevalence of SAD depends on latitude and ranges from 1.5% to 9%. The predictable seasonal aspect of SAD provides a promising opportunity for prevention in people who have a history of SAD. This is one of four reviews on the efficacy and safety of interventions to prevent SAD; we focus on agomelatine and melatonin as preventive interventions. Objectives To assess the efficacy and safety of agomelatine and melatonin (in comparison with each other, placebo, second-generation antidepressants, light therapy, psychological therapy or lifestyle interventions) in preventing SAD and improving person-centred outcomes among adults with a history of SAD. Search methods We searched Ovid MEDLINE (1950- ), Embase (1974- ), PsycINFO (1967- ) and the Cochrane Central Register of Controlled Trials (CENTRAL) to 19 June 2018. An earlier search of these databases was conducted via the Cochrane Common Mental Disorders Controlled Trial Register (CCMD-CTR) (all years to 11 August 2015). Furthermore, we searched the Cumulative Index to Nursing and Allied Health Literature, Web of Science, the Cochrane Library, the Allied and Complementary Medicine Database and international trial registers (to 19 June 2018). We also conducted a grey literature search and handsearched the reference lists of included studies and pertinent review articles. Selection criteria To examine efficacy, we included randomised controlled trials (RCTs) on adults with a history of winter-type SAD who were free of symptoms at the beginning of the study. For adverse events, we intended also to include non-randomised studies. We planned to include studies that compared agomelatine versus melatonin, or agomelatine or melatonin versus placebo, any second-generation antidepressant, light therapy, psychological therapies or lifestyle changes. We also intended to compare melatonin or agomelatine in combination with any of the comparator interventions mentioned above versus the same comparator intervention as monotherapy. Data collection and analysis Two review authors screened abstracts and full-text publications, abstracted data and assessed risk of bias of included studies independently. We intended to pool data in a meta-analysis using a random-effects model, but included only one study. Main results We identified 3745 citations through electronic searches and reviews of reference lists after deduplication of search results. We excluded 3619 records during title and abstract review and assessed 126 full-text papers for inclusion in the review. Only one study, providing data of 225 participants, met our eligibility criteria and compared agomelatine (25 mg/day) with placebo. We rated it as having high risk of attrition bias because nearly half of the participants left the study before completion. We rated the certainty of the evidence as very low for all outcomes, because of high risk of bias, indirectness, and imprecision.The main analysis based on data of 199 participants rendered an indeterminate result with wide confidence intervals (CIs) that may encompass both a relevant reduction as well as a relevant increase of SAD incidence by agomelatine (risk ratio (RR) 0.83, 95% CI 0.51 to 1.34; 199 participants; very low-certainty evidence). Also the severity of SAD may be similar in both groups at the end of the study with a mean SIGH-SAD (Structured Interview Guide for the Hamilton Depression Rating Scale, Seasonal Affective Disorders) score of 8.3 (standard deviation (SD) 9.4) in the agomelatine group and 10.1 (SD 10.6) in the placebo group (mean difference (MD) -1.80, 95% CI -4.58 to 0.98; 199 participants; very low-certainty evidence). The incidence of adverse events and serious adverse events may be similar in both groups. In the agomelatine group, 64 out of 112 participants experienced at least one adverse event, while 61 out of 113 did in the placebo group (RR 1.06, 95% CI 0.84 to 1.34; 225 participants; very low-certainty evidence). Three out of 112 patients experienced serious adverse events in the ago
```

### Paper 30/44 — `P-02405719ED`
- **paper_id:** `P-02405719ED`
- **Title:** Second-generation antidepressants for treatment of seasonal affective disorder
- **Authors:** Nussbaumer-Streit B, Thaler K, Chapman A, Probst T et al. (2021) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `meta_analysis` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Seasonal affective disorder (SAD) is a seasonal pattern of recurrent depressive episodes that is often treated with second-generation antidepressants (SGAs), light therapy, or psychotherapy. Objectives To assess the efficacy and safety of second-generation antidepressants (SGAs) for the treatment of seasonal affective disorder (SAD) in adults in comparison with placebo, light therapy, other SGAs, or psychotherapy. Search methods This is an update of an earlier review first published in 2011. We searched the Cochrane Central Register of Controlled Trials (CENTRAL; 2020, Issue 1) in the Cochrane Library (all years), Ovid MEDLINE, Embase, and PsycINFO (2011 to January 2020), together with the Cochrane Common Mental Disorders Controlled Trials Register (CCMDCTR) (all available years), for reports of randomised controlled trials (RCTs). We hand searched the reference lists of all included studies and other systematic reviews. We searched ClinicalTrials.gov for unpublished/ongoing trials. We ran a separate update search for reports of adverse events in the Ovid databases. SELECTION CRITERIA: For efficacy we included RCTs of SGAs compared with other SGAs, placebo, light therapy, or psychotherapy in adult participants with SAD. For adverse events we also included non-randomised studies. Data collection and analysis Two review authors independently screened abstracts and full-text publications against the inclusion criteria. Data extraction and 'Risk of bias' assessment were conducted individually. We pooled data for meta-analysis where the participant groups were similar, and the studies assessed the same treatments with the same comparator and had similar definitions of outcome measures over a similar duration of treatment. Main results In this update we identified no new RCT on the effectiveness of SGAs in SAD patients. We included 2 additional single-arm observational studies that reported on adverse events of SGAs. For efficacy we included three RCTs of between five and eight weeks' duration with a total of 204 participants. For adverse events we included two RCTs and five observational (non-randomised) studies of five to eight weeks' duration with a total of 249 participants. All participants met the DSM (Diagnostic and Statistical Manual of Mental Disorders) criteria for SAD. The average age ranged from 34 to 42 years, and the majority of participants were female (66% to 100%). Results from one trial with 68 participants showed that fluoxetine (20/36) was numerically superior to placebo (11/32) in achieving clinical response; however, the confidence interval (CI) included both a potential benefit as well as no benefit of fluoxetine (risk ratio (RR) 1.62, 95% CI 0.92 to 2.83, very low-certainty evidence). The number of adverse events was similar in both groups (very low-certainty evidence). Two trials involving a total of 136 participants compared fluoxetine versus light therapy. Meta-analysis showed fluoxetine and light therapy to be approximately equal in treating seasonal depression: RR of response 0.98 (95% CI 0.77 to 1.24, low-certainty evidence), RR of remission 0.81 (95% CI 0.39 to 1.71, very low-certainty evidence). The number of adverse events was similar in both groups (low-certainty evidence). We did not identify any eligible study comparing SGA with another SGA or with psychotherapy. Two RCTs and five non-randomised studies reported adverse event data on a total of 249 participants who received bupropion, fluoxetine, escitalopram, duloxetine, nefazodone, reboxetine, light therapy, or placebo. We were only able to obtain crude rates of adverse events, therefore caution is advised regarding interpretation of this information. Between 0% and 100% of participants who received an SGA suffered an adverse event, and between 0% and 25% of participants withdrew from the study due to adverse events. Authors' conclusions Evidence for the effectiveness of SGAs is limited to one small trial of fluoxetine compared with placebo showing a non-significant effect in favour of fluoxetine, and two small trials comparing fluoxetine against light therapy suggesting equivalence between the two interventions. The lack of avail
```

### Paper 31/44 — `P-79D0213C84`
- **paper_id:** `P-79D0213C84`
- **Title:** Daily and Seasonal Variation in Light Exposure among the Old Order Amish
- **Authors:** Lee EE, Amritwar A, Hong LE, Mohyuddin I et al. (2020) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `public_health` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Exposure to artificial bright light in the late evening and early night, common in modern society, triggers phase delay of circadian rhythms, contributing to delayed sleep phase syndrome and seasonal affective disorder. Studying a unique population like the Old Order Amish (OOA), whose lifestyles resemble pre-industrial societies, may increase understanding of light's relationship with health. Thirty-three participants (aged 25-74, mean age 53.5; without physical or psychiatric illnesses) from an OOA community in Lancaster, PA, were assessed with wrist-worn actimeters/light loggers for at least 2 consecutive days during winter/spring (15 January-16 April) and spring/summer (14 May-10 September). Daily activity, sleep-wake cycles, and their relationship with light exposure were analyzed. Overall activity levels and light exposure increased with longer photoperiod length. While seasonal variations in the amount and spectral content of light exposure were equivalent to those reported previously for non-Amish groups, the OOA experienced a substantially (~10-fold) higher amplitude of diurnal variation in light exposure (darker nights and brighter days) throughout the year than reported for the general population. This pattern may be contributing to lower rates of SAD, short sleep, delayed sleep phase, eveningness, and metabolic dysregulation, previously reported among the OOA population.
```

### Paper 32/44 — `P-9ACA0F51E7`
- **paper_id:** `P-9ACA0F51E7`
- **Title:** Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)
- **Authors:** Radden, Jennifer (2019) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — SEP philosophy entry directly discussing Seasonal Affective (SAD))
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

### Paper 33/44 — `P-2FD4F198F0`
- **paper_id:** `P-2FD4F198F0`
- **Title:** Diet and depression: A systematic review of whole dietary interventions as treatment in patients with depression
- **Authors:** Swainson J, Reeson M, Malik U, Stefanuk I et al. (2023) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 76 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background & rationale Depression is a common mental illness that afflicts over 300 million individuals worldwide. Despite a variety of therapeutic options available, a significant number of depressed patients fail to respond to treatment. Current guidelines for treating depression suggest that supplementation of essential nutrients may be an appropriate adjunctive to treatment, but research investigating full dietary interventions for depressed patients is scarce. Study objective The primary aim of this study was to systematically review published scientific literature investigating full dietary interventions as treatment for individuals with a diagnosis of depression. In doing so, we assessed existing evidence for recommendation of a dietary intervention and reviewed theory of how diet may be important in this context. Methods A systematic search was conducted using OVID to search Medline, PsychINFO, and EMBASE, and PubMed for relevant publications. Only studies including full dietary interventions for patients with Major Depressive Episode, Major Depressive Disorder, Persistent Depressive Disorder, Seasonal Affective Disorder, or Dysthymia, as diagnosed using criteria defined in the chapter of "Depressive Disorders" in the DSM, were included. Results Only five studies met the inclusion criteria for this review. All five studies included in this review reported improvements in mood following dietary intervention as compared to the comparison group. However, heterogeneity in both the dietary intervention and the outcome(s) measured made it difficult to compare these studies against each other and to generalize them to larger populations. Conclusion The findings of this review provide preliminary evidence for the positive impact of dietary interventions in the treatment of depressed patients. However, the mechanism by which particular diets induce positive changes in mood, be it through anti-inflammatory mechanisms or via weight loss in overweight patients, is unclear. Future research investigating the impact of dietary interventions on a large-scale is warranted and needed.
```

### Paper 34/44 — `P-A56BB78299`
- **paper_id:** `P-A56BB78299`
- **Title:** Blue-Light Therapy for Seasonal and Non-Seasonal Depression: A Systematic Review and Meta-Analysis of Randomized Controlled Trials
- **Authors:** Do A, Li VW, Huang S, Michalak EE et al. (2022) · **Venue:** Canadian journal of psychiatry. Revue canadienne de psychiatrie
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives To determine the efficacy and safety of blue-light therapy in seasonal and non-seasonal major depressive disorder (MDD), by comparison to active and inactive control conditions. Methods We searched Web of Science, EMBASE, Medline, PsycInfo, and Clinicaltrials.gov through January 17, 2022, for randomized controlled trials (RCTs) using search terms for blue/blue-enhanced, light therapy, and depression/seasonal affective disorder. Two independent reviewers extracted data. The primary outcome was the difference in endpoint scores on the Structured Interview Guide for the Hamilton Depression Rating Scale - Seasonal Affective Disorder (SIGH-SAD) or the Structured Interview Guide for the Hamilton Depression Rating Scale with Atypical Depression Supplement (SIGH-ADS) between blue light and comparison conditions. Secondary outcomes were response (≥ 50% improvement from baseline to endpoint on a depression scale) and remission rates (endpoint score in the remission range). Results Of 582 articles retrieved, we included nine RCTs ( n = 347 participants) assessing blue-light therapy. Seven studies had participants with seasonal MDD and two studies included participants with non-seasonal MDD. Four studies compared blue light to an inactive light condition (efficacy studies), and five studies compared it to an active condition (comparison studies). For the primary outcome, a meta-analysis with random-effects models found no evidence for the efficacy of blue-light conditions compared to inactive conditions (mean difference [MD] = 2.43; 95% confidence interval [CI], -1.28 to 6.14, P = 0.20); however, blue-light also showed no differences compared to active conditions (MD = -0.11; 95% CI, -2.38 to 2.16, P = 0.93). There were no significant differences in response and remission rates between blue-light conditions and inactive or active light conditions. Blue-light therapy was overall well-tolerated. Conclusions The efficacy of blue-light therapy in the treatment of seasonal and non-seasonal MDD remains unproven. Future trials should be of longer duration, include larger sample sizes, and attempt to better standardize the parameters of light therapy.
```

### Paper 35/44 — `P-F5025EFC3E`
- **paper_id:** `P-F5025EFC3E`
- **Title:** Melanopsin-driven pupil response in summer and winter in unipolar seasonal affective disorder
- **Authors:** Roecklein KA, Franzen PL, Wescott DL, Hasler BP et al. (2021) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `historical` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A retinal subsensitivity to environmental light may trigger Seasonal Affective Disorder (SAD) under low wintertime light conditions. The main aim of this study was to assess the responses of melanopsin-containing retinal ganglion cells in participants (N= 65) diagnosed with unipolar SAD compared to controls with no history of depression. Participants attended a summer visit, a winter visit, or both. Retinal responses to light were measured using the post-illumination pupil response (PIPR) to assess melanopsin-driven responses in the non-visual light input pathway. Linear mixed-effects modeling was used to test a group*season interaction on the Net PIPR (red minus blue light response, percent baseline). We observed a significant group*season interaction such that the PIPR decreased from summer to winter significantly in the SAD group while not in the control group. The SAD group PIPR was significantly lower in winter compared to controls but did not differ between groups in summer. Only 60% of the participants underwent an eye health exam, although all participants reported no history of retinal pathology, and eye exam status was neither associated with outcome nor different between groups. This seasonal variation in melanopsin driven non-visual responses to light may be a risk factor for SAD, and further highlights individual differences in responses to light for direct or indirect effects of light on mood.
```

### Paper 36/44 — `P-A1B1314AB5`
- **paper_id:** `P-A1B1314AB5`
- **Title:** Seasonality in affective disorders
- **Authors:** Wirz-Justice A (2018) · **Venue:** General and comparative endocrinology
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `genetics` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 68 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Humans retain neurobiological responses to circadian day-night cycles and seasonal changes in daylength in spite of a life-style usually independent of dawn-dusk signals. Seasonality has been documented in many functions, from mood to hormones to gene expression. Research on seasonal affective disorder initiated the first use of timed bright light as therapy, a treatment since extended to non-seasonal major depression and sleep-wake cycle disturbances in many psychiatric and medical illnesses. The growing recognition that sufficient light is important for psychological and somatic well-being is leading to the development of novel lighting solutions in architecture as well as focus on a more conscious exposure to natural daylight.
```

### Paper 37/44 — `P-C977EFB837`
- **paper_id:** `P-C977EFB837`
- **Title:** The diagnosis, symptomatology, and epidemiology of seasonal affective disorder
- **Authors:** Magnusson A, Partonen T (2005) · **Venue:** CNS spectrums
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `philosophy_epistemology` | **Design Hint:** `epidemiological_cohort` | **Citations:** 105 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The operational criteria for seasonal affective disorder (SAD) have undergone several changes since first proposed in 1984. SAD is currently included as a specifier of either bipolar or recurrent major depressive disorder in the Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition. The International Classification of Diseases, Tenth Edition has provisional diagnostic criteria for SAD. The most characteristic quality of SAD is that the symptoms usually present during winter and remit in the spring. Furthermore, the symptoms tend to remit when the patients are exposed to daylight or bright light therapy. The cognitive and emotional symptoms are as in other types of depression but the vegetative symptoms are the reverse of classic depressive vegetative symptoms, namely increased sleep and increased appetite. SAD is a common condition, but the exact prevalence rates vary between different studies and countries and is consistently found to be more common in women and in youth. SAD probably possibly occurs in children although not as commonly as in young adults. Some studies have found that certain ethnic groups who live at high northern latitudes may have adapted to the long arctic winter.
```

### Paper 38/44 — `P-ED6E2F782E`
- **paper_id:** `P-ED6E2F782E`
- **Title:** Efficacy of light therapy in nonseasonal depression: a systematic review
- **Authors:** Even C, Schröder CM, Friedman S, Rouillon F (2008) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 142 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The efficacy of bright light therapy is well established for winter depression but its status in depression without seasonal pattern is unclear. Methods We systematically evaluated available data on the efficacy of light therapy in nonseasonal depression. Results We identified 62 reports among which 15 met our predefined selection criteria. The available data show evidence for the efficacy of light therapy as an adjuvant treatment to antidepressants. Trials that evaluated light therapy alone (without antidepressants) in nonseasonal depression yielded inconsistent results. Limitations Most of the studies extracted poorly controlled the issue of blindness and were limited by small sample sizes. Publication bias may have distorted our estimation of the effect of light therapy. Conclusions Overall, bright light therapy is an excellent candidate for inclusion into the therapeutic inventory available for the treatment of nonseasonal depression today, as adjuvant therapy to antidepressant medication. Future clinical trials of light therapy should distinguish homogenous subgroups of depressed patients in order to evaluate whether light therapy may eventually be considered as stand-alone treatment for specific subgroups of patients with nonseasonal depression.
```

### Paper 39/44 — `P-C28DA93508`
- **paper_id:** `P-C28DA93508`
- **Title:** Can vitamin D supplementation prevent winter-time blues? A randomised trial among older women
- **Authors:** Dumville JC, Miles JN, Porthouse J, Cockayne S et al. (2006) · **Venue:** The journal of nutrition, health & aging
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `public_health` | **Track:** `psychology_therapy` | **Design Hint:** `rct` | **Citations:** 66 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Seasonal Affective Disorder (SAD) is a sub-type of depression that only occurs during the winter months. A reduction in vitamin D may be linked to SAD. Since vitamin D deficiency has been reported to be common in older people, vitamin D supplementation may be expected to reduce seasonal mood disturbance in this group. Objective To assess the effect of vitamin D supplementation on the mental health of older women. Setting Primary care in three areas of the UK (Herts, Newcastle, York). Subjects Women aged 70 years or more recruited to the trial in the months May-October. Intervention Eligible women were randomised to receive calcium and vitamin D supplementation or no supplementation. Outcome measure At baseline and the six monthly assessment the mental component score (MCS), calculated from the SF-12 questionnaire was used to assess participants' subjective psychological well-being. Results A total of 2117 women recruited to the trial had their baseline measures taken between the months of May-October (1205 woman in the control group and 912 women in the intervention group). Of these women, 1621 had a MCS score at baseline and six months. Comparison of the six month mean MCS scores, adjusting for baseline MCS score and age, showed there was no significant difference between the two scores (p = 0.262). Conclusions Supplementing elderly women with 800 IU of vitamin D daily did not lead to an improvement in mental health scores.
```

### Paper 40/44 — `P-8D2BFFD47A`
- **paper_id:** `P-8D2BFFD47A`
- **Title:** The Role of Diet, Eating Behavior, and Nutrition Intervention in Seasonal Affective Disorder: A Systematic Review
- **Authors:** Yang Y, Zhang S, Zhang X, Xu Y et al. (2020) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: Seasonal affective disorder (SAD) is a biological and mood disorder with a seasonal pattern. Dietary intervention and nutritional status have been reported to affect SAD severity. The objective of this study was to systematically review the evidence of associations between SAD and diet, eating behavior, and nutrition intervention. Methods: We performed a comprehensive search of MEDLINE, EMBASE, Web of Science, and Google Scholar from inception up to July 1, 2019. Studies that examined diet and eating behaviors in SAD patients and tests of nutrition interventions for SAD were included. Two independent investigators extracted data based on study designs, participants, outcomes, exposures, and association measures. Results: Eleven studies were included: six studies examined distinctive dietary patterns and eating behaviors in SAD patients and five studies explored the efficacy of nutrition interventions for SAD. Vegetarianism and alcoholism were associated with higher SAD prevalence, but normal alcohol intake was not correlated with SAD severity. Compared with non-clinical subjects, SAD patients tended to consume significantly larger dinners and more evening snacks during weekdays and weekends and exhibit a higher frequency of binge eating, external eating, and emotional eating. Additionally, compared to healthy controls, SAD patients presented more cravings for starch-rich food and food with high fiber. However, neither the ingestion of carbohydrate-loaded meals nor Vitamin D/B12 supplementation showed benefit for SAD. Conclusion: Studies suggest that SAD patients may exhibit distinctive diet preferences and eating behaviors, but no current nutrition intervention has demonstrated efficacy for ameliorating SAD symptoms. Further evidence is needed from randomized controlled trials with larger sample sizes and longer durations.
```

### Paper 41/44 — `P-5E86A15470`
- **paper_id:** `P-5E86A15470`
- **Title:** Light therapy for non-seasonal depression: systematic review and meta-analysis
- **Authors:** Perera S, Eisen R, Bhatt M, Bhatnagar N et al. (2016) · **Venue:** BJPsych open
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 92 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Light therapy is a known treatment for patients with seasonal affective disorder. However, the efficacy of light therapy in treating patients with non-seasonal depression remains inconclusive. Aims To provide the current state of evidence for efficacy of light therapy in non-seasonal depressive disorders. Method Systematic review of randomised controlled trials (RCTs) was conducted by searching MEDLINE, EMBASE, PsycINFO, CINAHL, and CENTRAL from their inception to September 2015. Study selection, data abstraction and risk of bias assessment were independently conducted in duplicate. Meta-analyses were performed to provide a summary statistic for the included RCTs. The reporting of this systematic review follows the PRISMA guidelines. Results A meta-analysis including 881 participants from 20 RCTs demonstrated a beneficial effect of light therapy in non-seasonal depression (standardised mean difference in depression score -0.41 (95% CI -0.64 to -0.18)). This estimate was associated with significant heterogeneity ( I 2 =60%, P =0.0003) that was not sufficiently explained by subgroup analyses. There was also high risk of bias in the included trials limiting the study interpretation. Conclusions The overall quality of evidence is poor due to high risk of bias and inconsistency. However, considering that light therapy has minimal side-effects and our meta-analysis demonstrated that a significant proportion of patients achieved a clinically significant response, light therapy may be effective for patients with non-seasonal depression and can be a helpful additional therapeutic intervention for depression. Declaration of interest None. Copyright and usage © The Royal College of Psychiatrists 2016. This is an open access article distributed under the terms of the Creative Commons Non-Commercial, No Derivatives (CC BY-NC-ND) licence.
```

### Paper 42/44 — `P-B2C3C598D8`
- **paper_id:** `P-B2C3C598D8`
- **Title:** Seasonal changes in NRF2 antioxidant pathway regulates winter depression-like behavior
- **Authors:** Nakayama T, Okimura K, Shen J, Guh YJ et al. (2020) · **Venue:** Proceedings of the National Academy of Sciences of the United States of America
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Seasonal changes in the environment lead to depression-like behaviors in humans and animals. The underlying mechanisms, however, are unknown. We observed decreased sociability and increased anxiety-like behavior in medaka fish exposed to winter-like conditions. Whole brain metabolomic analysis revealed seasonal changes in 68 metabolites, including neurotransmitters and antioxidants associated with depression. Transcriptome analysis identified 3,306 differentially expressed transcripts, including inflammatory markers, melanopsins, and circadian clock genes. Further analyses revealed seasonal changes in multiple signaling pathways implicated in depression, including the nuclear factor erythroid-derived 2-like 2 (NRF2) antioxidant pathway. A broad-spectrum chemical screen revealed that celastrol (a traditional Chinese medicine) uniquely reversed winter behavior. NRF2 is a celastrol target expressed in the habenula (HB), known to play a critical role in the pathophysiology of depression. Another NRF2 chemical activator phenocopied these effects, and an NRF2 mutant showed decreased sociability. Our study provides important insights into winter depression and offers potential therapeutic targets involving NRF2.
```

### Paper 43/44 — `P-4CA4E8C80E`
- **paper_id:** `P-4CA4E8C80E`
- **Title:** Genetic Factors Affecting Seasonality, Mood, and the Circadian Clock
- **Authors:** Garbazza C, Benedetti F (2018) · **Venue:** Frontiers in endocrinology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Seasonal Affective (SAD))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `historical` | **Citations:** 41 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In healthy humans, seasonality has been documented in psychological variables, chronotype, sleep, feeding, metabolic and autonomic function, thermoregulation, neurotransmission, and hormonal response to stimulation, thus representing a relevant factor to account for, especially when considering the individual susceptibility to disease. Mood is largely recognized as one of the central aspects of human behavior influenced by seasonal variations. This historical notion, already mentioned in ancient medical reports, has been recently confirmed by fMRI findings, which showed that seasonality in human cognitive brain functions may influence affective control with annual variations. Thus, seasonality plays a major role in mood disorders, affecting psychopathology, and representing the behavioral correlate of a heightened sensitivity to factors influencing circannual rhythms in patients. Although the genetic basis of seasonality and seasonal affective disorder (SAD) has not been established so far, there is growing evidence that factors affecting the biological clock, such as gene polymorphisms of the core clock machinery and seasonal changes of the light-dark cycle, exert a marked influence on the behavior of patients affected by mood disorders. Here we review recent findings about the effects of individual gene variants on seasonality, mood, and psychopathological characteristics.
```

### Paper 44/44 — `P-23E3CC16C0`
- **paper_id:** `P-23E3CC16C0`
- **Title:** Bipolar II disorder has the highest prevalence of seasonal affective disorder in early-onset mood disorders: Results from a prospective observational cohort study
- **Authors:** Yeom JW, Cho CH, Jeon S, Seo JY et al. (2021) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Seasonal Affective (SAD) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `broad_landscape` | **Design Hint:** `epidemiological_cohort` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Many mood disorder patients experience seasonal changes in varying degrees. Studies on seasonality have shown that bipolar disorder has a higher prevalence rate in such patients; however, there is limited research on seasonality in early-onset mood disorder patients. This study estimated the prevalence of seasonality in early-onset mood disorder patients, and examined the association between seasonality and mood disorders. Methods Early-onset mood disorder patients (n = 378; 138 major depressive disorder; 101 bipolar I disorder; 139 bipolar II disorder) of the Mood Disorder Cohort Research Consortium and healthy control subjects (n = 235) were assessed for seasonality with Seasonality Pattern Assessment Questionnaire (SPAQ). Results A higher global seasonality score, an overall seasonal impairment score, and the prevalence of seasonal affective disorder (SAD) and subsyndromal SAD showed that mood disorder subjects had higher seasonality than the healthy subjects. The former subject group had a significantly higher mean overall seasonal impairment score than the healthy subjects (p Conclusions Early-onset mood disorders, especially bipolar II disorder, were associated with high seasonality. A thorough assessment of seasonality in early-onset mood disorders may be warranted for more personalized treatment and proactive prevention of mood episodes.
```
