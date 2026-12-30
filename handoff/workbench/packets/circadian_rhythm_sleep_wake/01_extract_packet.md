# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`circadian_rhythm_sleep_wake`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/circadian_rhythm_sleep_wake/01_extractions.json`
- **Papers in Packet:** 44 (including 14 scouted landmarks) across 15 disciplines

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

# TARGET DIAGNOSIS: Circadian Rhythm Sleep-Wake Disorders (`circadian_rhythm_sleep_wake`)
- **Status:** `core_dsm_icd` | **Cluster:** `sleep_wake` | **Prevalence:** ~3% adults (up to 7–16% adolescents for DSPD)
- **DSM-5-TR:** G47.2x | **ICD-11:** 7A60–7A65 | **HiTOP:** Sleep-Wake / Mood boundary
- **Summary:** Misalignment between endogenous circadian timing and socially required sleep-wake schedules; deeply entangled with bipolar disorder, ADHD, and modern work schedules.
- **Total Corpus Surveyed:** 223 works | **Core Packet:** 44 works across 15 disciplines
- **Relevance Mix:** comorbidity_interface: 3, core_primary: 41
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Bioethics & Mental Health Law: 1, Clinical Psychology: 5, Cognitive Psychology & Science: 2, Developmental Psychology: 3, Epidemiology: 4, Genetics & Genomics: 5, History of Psychiatry: 1, Lived Experience & Mad Studies: 2, Neuroscience: 4, Philosophy of Psychiatry: 1, Psychiatry & Clinical Medicine: 5, Psychopharmacology: 6, Public Health & Policy: 3, Sociology: 1

Write ONLY the valid JSON array to: `outputs/circadian_rhythm_sleep_wake/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-7BD40D1131`
- **paper_id:** `P-7BD40D1131`
- **Title:** Why Does the History of Circadian Rhythms Matter for Sleep Today?
- **Authors:** Caroline Skolnik, Sabra M. Abbott (2024) · **Venue:** The AMA Journal of Ethic
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Confronts medicine's neglect and ableism in understanding circadian disorders, noting the greater stigma attached to delayed types. Calls for stigma, justice and accommodation to become part of care and for a place within the disability movement.
```

### Paper 2/44 — `P-2AC7491620`
- **paper_id:** `P-2AC7491620`
- **Title:** How do youth with Delayed Sleep-Wake Phase Disorder experience a chronobiological treatment protocol? An interview study
- **Authors:** Ane Wilhelmsen‐Langeland, Ingrid Dundas, Ståle Pallesen, Bjørn Bjorvatn et al. (2025) · **Venue:** Frontiers in Sleep
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Eleven young adults described phase advance and better self-evaluation from light and melatonin treatment. They also reported costs and losses from adhering to the protocol and shifting their rhythm.
```

### Paper 3/44 — `P-9A650A3D53`
- **paper_id:** `P-9A650A3D53`
- **Title:** Desynchronised times? Chronobiology, (bio)medicalisation and the rhythms of life itself
- **Authors:** Simon Johnson Williams, Robert P. Meadows, Catherine M. Coveney (2021) · **Venue:** Sociology of Health & Illness
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Critically examines chronobiology's role in society and its entanglement with medicine. Describes a complex picture extending within and beyond medicalisation.
```

### Paper 4/44 — `P-37F39A7452`
- **paper_id:** `P-37F39A7452`
- **Title:** Psychosocial Challenges Related to Delayed Sleep Phase Disorder
- **Authors:** Wilhelmsen-Langeland, Ane, Dundas, Ingrid, Saxvig, Ingvild West, Pallesen, Ståle et al. (2012) · **Venue:** The Open Sleep Journal
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Interviews nine people aged 16 to 23 and finds coping with varied challenges to be the core theme. Situates the disorder as delay relative to conventional norms that brings school, work and emotional difficulties.
```

### Paper 5/44 — `P-A07C151A2D`
- **paper_id:** `P-A07C151A2D`
- **Title:** Delayed sleep phase syndrome in adolescents
- **Authors:** Michael J. Thorpy, Elisa Korman, Arthur J. Spielman, Paul B. Glovinsky (1988) · **Venue:** Journal of Adolescent Health Care
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 221 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Describes 22 adolescents with difficulty falling asleep at a socially acceptable time and waking in the morning. Links the pattern to sleepiness, poor school performance and behaviour problems.
```

### Paper 6/44 — `P-8D69E2DCF5`
- **paper_id:** `P-8D69E2DCF5`
- **Title:** Cognitive behavioral therapy as an adjunct treatment to light therapy for delayed sleep phase disorder in young adults: A randomized controlled feasibility study
- **Authors:** Danielsson, K., Jansson-Fröjmark, M., Broman, J., Markström, A. (2015) · **Venue:** Behavioral Sleep Medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Tests the feasibility of adding CBT to light therapy for young adults with DSPD. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 7/44 — `P-47057DD4EA`
- **paper_id:** `P-47057DD4EA`
- **Title:** Tasimelteon for treating non-24-h sleep-wake rhythm disorder
- **Authors:** Shohei Nishimon, Mari Nishimon, Seiji Nishino (2019) · **Venue:** Expert Opinion on Pharmacotherapy
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviews tasimelteon as a dual melatonin receptor agonist and compares it with related drugs. Presents treatment as resynchronising a free-running rhythm to the light-dark cycle.
```

### Paper 8/44 — `P-E5584ADD41`
- **paper_id:** `P-E5584ADD41`
- **Title:** Difficult morning awakening from rapid eye movement sleep and impaired cognitive function in delayed sleep phase disorder patients
- **Authors:** Solheim, B., Langsrud, K., Kallestad, H., Olsen, A. et al. (2014) · **Venue:** Sleep Medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reports difficult morning awakening from REM sleep and impaired cognitive function in patients with DSPD. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 9/44 — `P-93096BE123`
- **paper_id:** `P-93096BE123`
- **Title:** Legal implications of circadian rhythm sleep disorders
- **Authors:** Lee, C. J., Jones, C. B., Rajaratnam, S. M. W. (n.d.) · **Venue:** Book chapter (Monash University research repository record)
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Surveys civil and criminal liability, workplace regulation, workers' compensation and disability law as they apply to impaired performance. Illustrates them with commercial road transport in common law countries.
```

### Paper 10/44 — `P-AD83796AA9`
- **paper_id:** `P-AD83796AA9`
- **Title:** Delayed sleep phase syndrome in adolescents: prevalence and correlates in a large population-based study
- **Authors:** Sivertsen, B., Pallesen, S., Stormark, K. M., Bøe, T. et al. (2013) · **Venue:** BMC Public Health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Estimates prevalence and correlates of the syndrome in a large adolescent population. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 11/44 — `P-06C55BFA98`
- **paper_id:** `P-06C55BFA98`
- **Title:** Tasimelteon for non-24-hour sleep–wake disorder in totally blind people (SET and RESET): two multicentre, randomised, double-masked, placebo-controlled phase 3 trials
- **Authors:** Lockley, Steven W., Dressman, Marlene A., Licamele, Louis, Xiao, Changfu (2015) · **Venue:** The Lancet
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Tests once-daily tasimelteon in totally blind people with non-24. Assesses safety, circadian entrainment and maintenance of effect in two consecutive placebo-controlled trials.
```

### Paper 12/44 — `P-03FE18D19A`
- **paper_id:** `P-03FE18D19A`
- **Title:** Delayed sleep phase syndrome: a review of its clinical aspects
- **Authors:** Regestein, Q. R., Monk, T. H. (1995) · **Venue:** American Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviews the clinical features of the syndrome at an early stage of its psychiatric uptake. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 13/44 — `P-270D3DE67A`
- **paper_id:** `P-270D3DE67A`
- **Title:** Significant association of the arylalkylamine N-acetyltransferase (AA-NAT) gene with delayed sleep phase syndrome
- **Authors:** Hohjoh, H., Takasu, M., Shishikura, K., Takahashi, Y. et al. (2003) · **Venue:** Neurogenetics
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reports an association between the AA-NAT gene and the syndrome. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 14/44 — `P-3C7D42C330`
- **paper_id:** `P-3C7D42C330`
- **Title:** Are cognitive "insomnia" processes involved in the development and maintenance of delayed sleep wake phase disorder?
- **Authors:** Richardson, C. E., Gradisar, M., Barbero, S. C. (2016) · **Venue:** Sleep Medicine Reviews
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with insomnia)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examines whether processes associated with insomnia are involved in DSWPD, challenging a purely chronobiological account. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 15/44 — `P-4B1DEB802C`
- **paper_id:** `P-4B1DEB802C`
- **Title:** Sleep Physiology, Circadian Rhythms, Waking Performance and the Development of Sleep-Wake Therapeutics
- **Authors:** Dijk DJ, Landolt HP (2019) · **Venue:** Handbook of experimental pharmacology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `philosophical_conceptual` | **Citations:** 49 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Disturbances of the sleep-wake cycle are highly prevalent and diverse. The aetiology of some sleep disorders, such as circadian rhythm sleep-wake disorders, is understood at the conceptual level of the circadian and homeostatic regulation of sleep and in part at a mechanistic level. Other disorders such as insomnia are more difficult to relate to sleep regulatory mechanisms or sleep physiology. To further our understanding of sleep-wake disorders and the potential of novel therapeutics, we discuss recent findings on the neurobiology of sleep regulation and circadian rhythmicity and its relation with the subjective experience of sleep and the quality of wakefulness. Sleep continuity and to some extent REM sleep emerge as determinants of subjective sleep quality and waking performance. The effects of insufficient sleep primarily concern subjective and objective sleepiness as well as vigilant attention, whereas performance on higher cognitive functions appears to be better preserved albeit at the cost of increased effort. We discuss age-related, sex and other trait-like differences in sleep physiology and sleep need and compare the effects of existing pharmacological and non-pharmacological sleep- and wake-promoting treatments. Successful non-pharmacological approaches such as sleep restriction for insomnia and light and melatonin treatment for circadian rhythm sleep disorders target processes such as sleep homeostasis or circadian rhythmicity. Most pharmacological treatments of sleep disorders target specific signalling pathways with no well-established role in either sleep homeostasis or circadian rhythmicity. Pharmacological sleep therapeutics induce changes in sleep structure and the sleep EEG which are specific to the mechanism of action of the drug. Sleep- and wake-promoting therapeutics often induce residual effects on waking performance and sleep, respectively. The need for novel therapeutic approaches continues not at least because of the societal demand to sleep and be awake out of synchrony with the natural light-dark cycle, the high prevalence of sleep-wake disturbances in mental health disorders and in neurodegeneration. Novel approaches, which will provide a more comprehensive description of sleep and allow for large-scale sleep and circadian physiology studies in the home environment, hold promise for continued improvement of therapeutics for disturbances of sleep, circadian rhythms and waking performance.
```

### Paper 16/44 — `P-BB6295ED58`
- **paper_id:** `P-BB6295ED58`
- **Title:** Individual vulnerability to insomnia, excessive sleepiness and shift work disorder amongst healthcare shift workers. A systematic review
- **Authors:** Booker LA, Magee M, Rajaratnam SMW, Sletten TL et al. (2018) · **Venue:** Sleep medicine reviews
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 140 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Shift workers often experience reduced sleep quality, duration and/or excessive sleepiness due to the imposed conflict between work and their circadian system. About 20-30% of shift workers experience prominent insomnia symptoms and excessive daytime sleepiness consistent with the circadian rhythm sleep disorder known as shift work disorder. Individual factors may influence this vulnerability to shift work disorder or sleep-related impairment associated with shift work. This paper was registered with Prospero and was conducted using recommended standards for systematic reviews and meta-analyses. Published literature that measured sleep-related impairment associated with shift work including reduced sleep quality and duration and increased daytime sleepiness amongst healthcare shift workers and explored characteristics associated with individual variability were reviewed. Fifty-eight studies were included. Older age, morning-type, circadian flexibility, being married or having children, increased caffeine intake, higher scores on neuroticism and lower on hardiness were related to a higher risk of sleep-related impairment in response to shift work, whereas physical activity was a protective factor. The review highlights the diverse range of measurement tools used to evaluate the impact of shift work on sleep. Use of standardised and validated tools would enable cross-study comparisons. Longitudinal studies are required to establish causal relationships between individual factors and the development of shift work disorder.
```

### Paper 17/44 — `P-21701D33A7`
- **paper_id:** `P-21701D33A7`
- **Title:** Use of Actigraphy for the Evaluation of Sleep Disorders and Circadian Rhythm Sleep-Wake Disorders: An American Academy of Sleep Medicine Systematic Review, Meta-Analysis, and GRADE Assessment
- **Authors:** Smith MT, McCrae CS, Cheung J, Martin JL et al. (2018) · **Venue:** Journal of clinical sleep medicine : JCSM : official publication of the American Academy of Sleep Medicine
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 392 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction The purpose of this systematic review is to provide supporting evidence for a clinical practice guideline on the use of actigraphy. Methods The American Academy of Sleep Medicine commissioned a task force of experts in sleep medicine. A systematic review was conducted to identify studies that compared the use of actigraphy, sleep logs, and/or polysomnography. Statistical analyses were performed to determine the clinical significance of using actigraphy as an objective measure of sleep and circadian parameters. Finally, the Grading of Recommendations Assessment, Development, and Evaluation (GRADE) process was used to assess the evidence for making recommendations. Results The literature search resulted in 81 studies that met inclusion criteria; all 81 studies provided data suitable for statistical analyses. These data demonstrate that actigraphy provides consistent objective data that is often unique from patient-reported sleep logs for some sleep parameters in adult and pediatric patients with suspected or diagnosed insomnia, circadian rhythm sleep-wake disorders, sleep-disordered breathing, central disorders of hypersomnolence, and adults with insufficient sleep syndrome. These data also demonstrate that actigraphy is not a reliable measure of periodic limb movements in adult and pediatric patients. The task force provided a detailed summary of the evidence along with the quality of evidence, the balance of benefits and harms, patient values and preferences, and resource use considerations.
```

### Paper 18/44 — `P-D147C5A808`
- **paper_id:** `P-D147C5A808`
- **Title:** Identifying advanced and delayed sleep phase disorders in the general population: a national survey of New Zealand adults
- **Authors:** Paine SJ, Fink J, Gander PH, Warman GR (2014) · **Venue:** Chronobiology international
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `anthropology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 59 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim was to estimate the prevalence of, and identify independent risk factors for, Advanced (ASPD) and Delayed Sleep Phase Disorder (DSPD) among Māori (indigenous New Zealanders) and non-Māori adults using a self-report questionnaire. The Munich Chronotype Questionnaire was mailed to a stratified sample of 9100 adults (5100 Māori and 4000 non-Māori) aged 20-59 years randomly selected from the electoral rolls (54% response rate). Different definitions for ASPD and DSPD were developed using combinations of symptoms including self-reported bed and rising times, current chronotype, and a desire to change sleep schedule. Logistic regression models were used to model the likelihood of reporting ASPD or DSPD separately after adjusting for ethnicity (Māori versus non-Māori), sex (males versus females), age (in decades), socio-economic deprivation (NZDep2006 deciles) and employment status (unemployed, night work versus employed with no night work). The prevalence of ASPD ranged from 0.25% to 7.13% whereas the prevalence of DSPD was 1.51 to 8.90% depending on the definition used. The prevalence of ASPD was higher among men and increased with age. The prevalence of DSPD was higher among those living in more deprived areas and decreased with age. After controlling for ethnicity, gender, age, socio-economic deprivation and employment status, people with ASPD were more likely to report excessive daytime sleepiness, whereas those with DSPD were more likely to report poor or fair self-rated health. Reporting ASPD and DSPD were associated with self-reported night work. In this large sleep timing survey, we found no differences in the prevalence of self-identified ASPD and DSPD between Maori and non-Maori. This has implications for the development and provision of sleep health services and strategies for managing the significant impact of work patterns on sleep.
```

### Paper 19/44 — `P-AC5C69B7CF`
- **paper_id:** `P-AC5C69B7CF`
- **Title:** Circadian Rhythm Sleep-Wake Disorders: a Contemporary Review of Neurobiology, Treatment, and Dysregulation in Neurodegenerative Disease
- **Authors:** Steele TA, St Louis EK, Videnovic A, Auger RR (2021) · **Venue:** Neurotherapeutics : the journal of the American Society for Experimental NeuroTherapeutics
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `historical` | **Citations:** 62 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Circadian rhythms oscillate throughout a 24-h period and impact many physiological processes and aspects of daily life, including feeding behaviors, regulation of the sleep-wake cycle, and metabolic homeostasis. Misalignment between the endogenous biological clock and exogenous light-dark cycle can cause significant distress and dysfunction, and treatment aims for resynchronization with the external clock and environment. This article begins with a brief historical context of progress in the understanding of circadian rhythms, and then provides an overview of circadian neurobiology and the endogenous molecular clock. Various tools used in the diagnosis of circadian rhythm sleep-wake disorders, including sleep diaries and actigraphy monitoring, are then discussed, as are the therapeutic applications of strategically timed light therapy, melatonin, and other behavioral and pharmacological therapies including the melatonin agonist tasimelteon. Management strategies towards each major human circadian sleep-wake rhythm disorder, as outlined in the current International Classification of Sleep Disorders - Third Edition, including jet lag and shift work disorders, delayed and advanced sleep-wake phase rhythm disorders, non-24-h sleep-wake rhythm disorder, and irregular sleep-wake rhythm disorder are summarized. Last, an overview of chronotherapies and the circadian dysregulation of neurodegenerative diseases is reviewed.
```

### Paper 20/44 — `P-597054843D`
- **paper_id:** `P-597054843D`
- **Title:** Delayed sleep wake phase disorder in adolescents: an updated review
- **Authors:** Narala B, Ahsan M, Ednick M, Kier C (2024) · **Venue:** Current opinion in pediatrics
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose of review This review examines the most common circadian rhythm disorder in adolescents, delayed sleep phase disorder. It explores the etiology, prevalence, clinical features, diagnostic tools and criteria, and treatment options to identify sleep disorders early in the course. This is important to help improve youths in terms of education and quality of life. Recent findings Recent studies indicate that delayed sleep wake phase disorder has a range of prevalence between 1% and 16%. It is often associated with neurodevelopmental disorders (i.e. attention deficit hyperactivity disorder and autism spectrum disorder) as well as psychopathology (i.e. substance use, anxiety, and depression). It can present with a myriad of symptoms, such as insomnia, restless sleep, and poor daytime cognitive function, often seen in pediatric practice. Important diagnostic measures incorporate history-taking, sleep logs, actigraphy (i.e. Apple watches) and measurement of dim light melatonin onset. Treatments include improved sleep hygiene, chronotherapy, exogenous melatonin administration, and bright light therapy. Summary There are many environmental and genetic factors that can predispose an individual to circadian rhythm disorders. Delayed sleep phase disorder has detrimental effects on overall health, cognition, and behavior. It is important to screen for this disorder in routine pediatric clinic visits. The goal of early intervention is to prevent health and behavioral complications and treat adolescents using a multimodal approach, especially those with affective/neurodevelopmental conditions, who are prone to having delayed sleep wake phase disorder.
```

### Paper 21/44 — `P-795A231AF6`
- **paper_id:** `P-795A231AF6`
- **Title:** Polymorphism in the PER3 promoter associates with diurnal preference and delayed sleep phase disorder
- **Authors:** Archer SN, Carpen JD, Gibson M, Lim GH et al. (2010) · **Venue:** Sleep
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `genetics` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 90 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Study objectives To screen the PER3 promoter for polymorphisms and investigate the phenotypic associations of these polymorphisms with diurnal preference, delayed sleep phase disorder/syndrome (DSPD/DSPS), and their effects on reporter gene expression. Design Interspecific comparison was used to define the approximate extent of the PER3 promoter as the region between the transcriptional start site and nucleotide position -874. This region was screened in DNA pools using PCR and direct sequencing, which was also used to screen DNA from individual participants. The different promoter alleles were cloned into a luciferase expression vector and a deletion library created. Promoter activation was measured by chemiluminescence. Setting N/A. Patients or participants DNA samples were obtained from volunteers with defined diurnal preference (3 x 80, selected from a pool of 1,590), and DSPD patients (n=23). Interventions N/A. Measurements and results We verified three single nucleotide polymorphisms (G -320T, C -319A, G -294A), and found a novel variable number tandem repeat (VNTR) polymorphism (-318 1/2 VNTR). The -320T and -319A alleles occurred more frequently in DSPD compared to morning (P = 0.042 for each) or evening types (P = 0.006 and 0.033). The allele combination TA2G was more prevalent in DSPD compared to morning (P 0.033) or evening types (P = 0.002). Luciferase expression driven by the TA2G combination was greater than for the more common GC2A (P Conclusions Polymorphisms in the PER3 promoter could affect its expression, leading to potential differences in the observed functions of PER3.
```

### Paper 22/44 — `P-FF709E34AA`
- **paper_id:** `P-FF709E34AA`
- **Title:** Prevalence of Shift Work Disorder: A Systematic Review and Meta-Analysis
- **Authors:** Pallesen S, Bjorvatn B, Waage S, Harris A et al. (2021) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 105 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives: No systematic review or meta-analysis concerning the prevalence of shift work disorder (SWD) has been conducted so far. The aim was thus to review prevalence studies of SWD, to calculate an overall prevalence by a random effects meta-analysis approach and investigate correlates of SWD prevalence using a random-effects meta-regression. Methods: Systematic searches were conducted in ISI Web of Science, PsycNET, PubMed, and Google Scholar using the search terms "shift work disorder" and "shift work sleep disorder." No restrictions in terms of time frame were used. Included studies had to present original data on the prevalence of SWD in an occupational sample published in English. A total of 349 unique hits were made. In all, 29 studies were finally included from which two authors independently extracted data using predefined data fields. The meta-regression included four predictors (diagnostic criteria, study country, type of workers, and sample size). Results: The overall prevalence of SWD was 26.5% (95% confidence interval = 21.0-32.8). Cochran Q was 1,845.4 ( df = 28, p I 2 was 98.5%, indicating very high heterogeneity across the observed prevalence estimates. Diagnostic criteria (International Classification of Sleep Disorders-2 = 0, International Classification of Sleep Disorders-3 = 1) and sample size were inversely related to SWD prevalence. Conclusions: The prevalence of SWD was high across the included studies. The between-study disparity was large and was partly explained by diagnostic criteria and sample size. In order to facilitate comparative research on SWD, there is a need for validation and standardization of assessment methodology as well as agreement in terms of sample restrictions.
```

### Paper 23/44 — `P-E522380E7C`
- **paper_id:** `P-E522380E7C`
- **Title:** Treatment of Circadian Rhythm Sleep-Wake Disorders
- **Authors:** Sun SY, Chen GH (2022) · **Venue:** Current neuropharmacology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 67 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Circadian rhythm sleep-wake disorders (CRSWDs) are a distinct class of sleep disorders caused by alterations to the circadian time-keeping system, its entrainment mechanisms, or a mismatch between the endogenous circadian rhythm and the external environment. The main clinical manifestations are insomnia and excessive daytime sleepiness that often lead to clinically meaningful distress or cause mental, physical, social, occupational, educational, or other functional impairment. CRSWDs are easily mistaken for insomnia or early waking up, resulting in inappropriate treatment. CRSWDs can be roughly divided into two categories, namely, intrinsic CRSWDs, in which sleep disturbances are caused by alterations to the endogenous circadian rhythm system due to chronic changes in the regulation or capture mechanism of the biological clock, and extrinsic circadian rhythm sleep-wake disorders, in which sleep disorders, such as jet lag or shift-work disorder, result from environmental changes that cause a mismatch between sleep-wakefulness times and internal circadian rhythms. Sleep diaries, actigraphy, and determination of day and night phase markers (dim light melatonin onset and core body temperature minimum) have all become routine diagnostic methods for CRSWDs. Common treatments for CRSWD currently include sleep health education, time therapy, light therapy, melatonin, and hypnotic drug therapy. Here, we review the progress in the epidemiology, etiology, diagnostic evaluation, diagnostic criteria, and treatment of intrinsic CRSWD, with emphasis on the latter, in the hope of bolstering the clinical diagnosis and treatment of CRSWDs.
```

### Paper 24/44 — `P-31826D9675`
- **paper_id:** `P-31826D9675`
- **Title:** Validation of a questionnaire to screen for shift work disorder
- **Authors:** Barger LK, Ogeil RP, Drake CL, O'Brien CS et al. (2012) · **Venue:** Sleep
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `public_health` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 78 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Study objective At least 15% of the full-time work force is shift workers. Working during the overnight hours, early morning start times, and variable or rotating schedules present a challenge to the circadian system, and these shifts are associated with adverse health and safety consequences. Shift work disorder (SWD), a primary (circadian rhythm) sleep disorder indicated by excessive daytime sleepiness and/or insomnia associated with a shiftwork schedule, is under-recognized by primary care physicians. We sought to develop and validate a questionnaire to screen for high risk of SWD in a shift working population. Design Shift workers completed a 26-item questionnaire and were evaluated by a sleep specialist (physician) who diagnosed them as either positive or negative for SWD. The physician assessment of SWD was guided by a flow chart that operationalized the ICSD-2 criteria for SWD. Setting 18 sleep clinics in the USA. Patients or participants 311 shift workers. Interventions Not applicable. Measurements and results Responses to the items in the questionnaire were entered into a series of discrimination function analyses to determine the diagnostic value of the items and the fewest number of questions with the best predictive value. The function was then cross-validated. A final 4-item questionnaire has 89% positive predictive value and 62% negative predictive value (sensitivity = 0.74; specificity = 0.82). Conclusions This Shiftwork Disorder Screening Questionnaire may be appropriate for use in primary care settings to aid in the diagnosis of SWD.
```

### Paper 25/44 — `P-21A8ABC4FA`
- **paper_id:** `P-21A8ABC4FA`
- **Title:** Effects of light on human circadian rhythms, sleep and mood
- **Authors:** Blume C, Garbazza C, Spitschan M (2019) · **Venue:** Somnologie : Schlafforschung und Schlafmedizin = Somnology : sleep research and sleep medicine
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 433 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Humans live in a 24-hour environment, in which light and darkness follow a diurnal pattern. Our circadian pacemaker, the suprachiasmatic nuclei (SCN) in the hypothalamus, is entrained to the 24-hour solar day via a pathway from the retina and synchronises our internal biological rhythms. Rhythmic variations in ambient illumination impact behaviours such as rest during sleep and activity during wakefulness as well as their underlying biological processes. Rather recently, the availability of artificial light has substantially changed the light environment, especially during evening and night hours. This may increase the risk of developing circadian rhythm sleep–wake disorders (CRSWD), which are often caused by a misalignment of endogenous circadian rhythms and external light–dark cycles. While the exact relationship between the availability of artificial light and CRSWD remains to be established, nocturnal light has been shown to alter circadian rhythms and sleep in humans. On the other hand, light can also be used as an effective and noninvasive therapeutic option with little to no side effects, to improve sleep, mood and general well-being. This article reviews our current state of knowledge regarding the effects of light on circadian rhythms, sleep, and mood.

ANATOMICAL ARCHITECTURE OF THE CIRCADIAN SYSTEM:
The central master-clock in mammalian species, including humans, is the suprachiasmatic nuclei (SCN), a paired structure in the hypothalamus with a volume just about 0.25 mm3 per nucleus (e.g. [45, 57, 84]). Within the mammalian SCN, a molecular oscillator keeps the clock oscillating at its normal pace. The basis of this oscillator is two interconnected molecular feedback loops of clock gene expression, a detailed description of which is beyond the scope of this review though (see [12] for a detailed explanation).Successful interaction between body and environment however needs more than just a central clock; it also requires input pathways relaying information about the environment and the body to the SCN to achieve adequate entrainment as well as output pathways communicating timing information to the body to synchronise bodily processes with the circadian phase (Fig. 1).Fig. 1Input and output pathways to/from the suprachiasmatic nuclei (SCN). The photic input pathways that relay information about the intensity and spectral composition of ambient light are the retinohypothalamic tract (RHT) and the geniculohypothalamic tract (GHT), which connects retina and SCN via the intergeniculate leaflet (IGL) in the thalamus. Additionally, the SCN also receive non-photic information from the raphe nuclei (RN) via the raphe-hypothalamic tract (raphe-HT) and from the pineal gland. The main output is from the SCN to the serotonergic raphe nuclei (RN, receive information about the phase of the circadian clock and regulate vigilance state of the body) and the pineal gland, where melatonin is produced. Input and output pathways form reciprocal loopsThe most important zeitgeber (from German, something that “gives time”) reaching the SCN is ambient light in the environment. In addition to processing visual stimuli in the environment, allowing us to see, the retina carries this photic information via the retinohypothalamic tract (RHT) to the SCN. The SCN also receive non-photic information from within the body. Here, the involved pathways comprise the geniculohypothalamic tract (GHT), which communicates both non-photic and photic information (via the intergeniculate leaflet; IGL), and the raphe-hypothalamic tract (raphe-HT). Additionally, SCN activity is also modulated by non-photic information via neurotransmitters and hormones such as serotonin [54] and melatonin [23], and from peripheral clocks in other tissues (see [55] for an overview).SCN neurons adjust their circadian phase (of neural activity) according to the input of ambient light levels and its spectral composition and communicate this information via humoral and autonomic nervous system signals to the rest of the body. These output pathways are also reciprocal and thus feed information back to the SCN: The SCN-serotonin-producing raphe nuclei(RN)-SCN loop as well
```

### Paper 26/44 — `P-3935231BE7`
- **paper_id:** `P-3935231BE7`
- **Title:** The use of exogenous melatonin in delayed sleep phase disorder: a meta-analysis
- **Authors:** van Geijlswijk IM, Korzilius HP, Smits MG (2010) · **Venue:** Sleep
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 164 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Study objectives To perform a meta-analysis of the efficacy and safety of exogenous melatonin in advancing sleep-wake rhythm in patients with delayed sleep phase disorder. Design Meta analysis of papers indexed for PubMed, Embase, and the abstracts of sleep and chronobiologic societies (1990-2009). Patients Individuals with delayed sleep phase disorder. Interventions Administration of melatonin. Measurements and results A meta-analysis of data of randomized controlled trials involving individuals with delayed sleep phase disorder that were published in English, compared melatonin with placebo, and reported 1 or more of the following: endogenous melatonin onset, clock hour of sleep onset, wake-up time, sleep-onset latency, and total sleep time. The 5 trials including 91 adults and 4 trials including 226 children showed that melatonin treatment advanced mean endogenous melatonin onset by 1.18 hours (95% confidence interval [CI]: 0.89-1.48 h) and clock hour of sleep onset by 0.67 hours (95% CI: 0.45-0.89 h). Melatonin decreased sleep-onset latency by 23.27 minutes (95% CI: 4.83 -41.72 min). The wake-up time and total sleep time did not change significantly. Conclusions Melatonin is effective in advancing sleep-wake rhythm and endogenous melatonin rhythm in delayed sleep phase disorder.
```

### Paper 27/44 — `P-626875F6A1`
- **paper_id:** `P-626875F6A1`
- **Title:** Clinical Practice Guideline for the Treatment of Intrinsic Circadian Rhythm Sleep-Wake Disorders: Advanced Sleep-Wake Phase Disorder (ASWPD), Delayed Sleep-Wake Phase Disorder (DSWPD), Non-24-Hour Sleep-Wake Rhythm Disorder (N24SWD), and Irregular Sleep-Wake Rhythm Disorder (ISWRD). An Update for 2015: An American Academy of Sleep Medicine Clinical Practice Guideline
- **Authors:** Auger RR, Burgess HJ, Emens JS, Deriy LV et al. (2015) · **Venue:** Journal of clinical sleep medicine : JCSM : official publication of the American Academy of Sleep Medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 282 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A systematic literature review and meta-analyses (where appropriate) were performed and the GRADE approach was used to update the previous American Academy of Sleep Medicine Practice Parameters on the treatment of intrinsic circadian rhythm sleep-wake disorders. Available data allowed for positive endorsement (at a second-tier degree of confidence) of strategically timed melatonin (for the treatment of DSWPD, blind adults with N24SWD, and children/ adolescents with ISWRD and comorbid neurological disorders), and light therapy with or without accompanying behavioral interventions (adults with ASWPD, children/adolescents with DSWPD, and elderly with dementia). Recommendations against the use of melatonin and discrete sleep-promoting medications are provided for demented elderly patients, at a second- and first-tier degree of confidence, respectively. No recommendations were provided for remaining treatments/ populations, due to either insufficient or absent data. Areas where further research is needed are discussed.
```

### Paper 28/44 — `P-F7813F6EC8`
- **paper_id:** `P-F7813F6EC8`
- **Title:** Sleep Problems in Autism Spectrum Disorder
- **Authors:** Sidhu N, Wong Z, Bennett AE, Souders MC (2024) · **Venue:** Pediatric clinics of North America
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (autism spectrum disorder) with secondary mention)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Sleep problems are common in children with autism spectrum disorder (ASD), with 40% to 80% prevalence. Common disorders include insomnia, parasomnias, and circadian rhythm sleep-wake disorders. These problems have a multifactorial etiology and can both exacerbate and be exacerbated by core ASD symptoms. Sleep problems also impact the health and quality of life of both patients and their caregivers. All children with autism should be regularly screened for sleep problems and evaluated for co-occurring medical contributors. Behavioral interventions with caregiver training remain first-line treatment for sleep disorders in both neurotypical and neurodiverse youth.
```

### Paper 29/44 — `P-9AA9D619EB`
- **paper_id:** `P-9AA9D619EB`
- **Title:** Differential DNA methylation in recovery from shift work disorder
- **Authors:** Lahtinen A, Häkkinen A, Puttonen S, Vanttola P et al. (2021) · **Venue:** Scientific reports
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `genetics` | **Track:** `broad_landscape` | **Design Hint:** `genetics_gwas` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The human DNA methylome is responsive to our environment, but its dynamics remain underexplored. We investigated the temporal changes to DNA methylation (DNAme) in relation to recovery from a shift work disorder (SWD) by performing a paired epigenome-wide analysis in an occupational cohort of 32 shift workers (25 men, age = 43.8 ± 8.8 years, 21 SWD cases). We found that the effect of vacation on DNAme was more prominent in the SWD-group as compared to controls, with respect to the amount of significantly differentially methylated positions (DMPs; P unadj FDR unadj < 0.05). Our findings provide evidence for the dynamic nature of DNAme in relation to the recovery process from a circadian disorder, with biological relevance of the emerging pathways.
```

### Paper 30/44 — `P-578C99409E`
- **paper_id:** `P-578C99409E`
- **Title:** The prevalence and risk factors of shift work disorder among nurses: A systematic review and meta-analysis
- **Authors:** Zhao X, Zhang L, Zhang X, Guo J et al. (2026) · **Venue:** International journal of nursing studies
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Shift work disorder is common among nurses, marked by circadian rhythm disruption, excessive sleepiness, and cognitive impairment. It increases the risk of cardiovascular and metabolic diseases and contributes to clinical errors from fatigue, endangering patient safety. Its prevalence is notably higher in nurses than in other shift-working populations. Objectives This systematic review and meta-analysis aimed to determine the prevalence of and risk factors for shift work disorder among nurses. The ultimate aim was to provide evidence-based guidance for optimizing scheduling system and developing health intervention strategies. Methods Nine databases were comprehensively searched up to February 20, 2025, in accordance with the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) guidelines. A random-effects model was used for the meta-analysis, which was performed using Stata software. The quality of the studies was evaluated using the Joanna Briggs Institute (JBI) tool, and heterogeneity was assessed using the I 2 test. Publication bias was examined using funnel plots and the Egger test. Results A total of 24 observational studies involving 15,479 nurses were included for analysis. The pooled prevalence of shift work disorder among nurses was 45.5 % (95 % CI: 39.2-51.8 %). Subgroup analysis revealed that Africa (51.0 %) and Asia (46.5 %) had the highest prevalence rates, with a 61.7 % prevalence among nurses working in a "three-shift" model. Risk factors for shift work disorder included high stress (OR = 1.019, 95 % CI: 1.003-1.036), the number of night shifts in the past year (OR = 1.010, 95 % CI: 1.010-1.020), increasing age (OR = 1.025, 95 % CI: 1.002-1.047), the number of quick shifts (OR = 2.593, 95 % CI: 1.979-3.397), anxiety (OR = 1.073, 95 % CI: 1.039-1.108), depression (OR = 1.178, 95 % CI. 1.135-1.223) and fatigue (OR = 1.145, 95 % CI: 1.096-1.197). Heterogeneity analysis of the assessment tools revealed that scales and questionnaires (54.2 %) yielded higher prevalence rates than did the International Classification of Sleep Disorders -3 (40.2 %) and International Classification of Sleep Disorders -2 (32.9 %) criteria. Conclusions The prevalence of shift work disorder in the nurse population is high although there is substantial heterogeneity across studies. The risk of shift work disorder should be reduced by decreasing the frequency of rapid shifts and night shifts, optimizing scheduling stability, enhancing mental health support, and using standardized assessment tools. The findings provide key evidence for healthcare organizations to develop evidence-based intervention strategies. Registration This review was registered with PROSPERO (CRD 42023494210).
```

### Paper 31/44 — `P-7B546ED9CD`
- **paper_id:** `P-7B546ED9CD`
- **Title:** Comparative Review of Approved Melatonin Agonists for the Treatment of Circadian Rhythm Sleep-Wake Disorders
- **Authors:** Williams WP 3rd, McLin DE 3rd, Dressman MA, Neubauer DN (2016) · **Venue:** Pharmacotherapy
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 66 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Circadian rhythm sleep-wake disorders (CRSWDs) are characterized by persistent or recurrent patterns of sleep disturbance related primarily to alterations of the circadian rhythm system or the misalignment between the endogenous circadian rhythm and exogenous factors that affect the timing or duration of sleep. These disorders collectively represent a significant unmet medical need, with a total prevalence in the millions, a substantial negative impact on quality of life, and a lack of studied treatments for most of these disorders. Activation of the endogenous melatonin receptors appears to play an important role in setting the circadian clock in the suprachiasmatic nucleus of the hypothalamus. Therefore, melatonin agonists, which may be able to shift and/or stabilize the circadian phase, have been identified as potential therapeutic candidates for the treatment of CRSWDs. Currently, only one melatonin receptor agonist, tasimelteon, is approved for the treatment of a CRSWD: non-24-hour sleep-wake disorder (or non-24). However, three additional commercially available melatonin receptor agonists-agomelatine, prolonged-release melatonin, and ramelteon-have been investigated for potential use for treatment of CRSWDs. Data indicate that these melatonin receptor agonists have distinct pharmacologic profiles that may help clarify their clinical use in CRSWDs. We review the pharmacokinetic and pharmacodynamic properties of these melatonin agonists and summarize their efficacy profiles when used for the treatment of CRSWDs. Further studies are needed to determine the therapeutic potential of these melatonin agonists for most CRSWDs.
```

### Paper 32/44 — `P-0B82E75E76`
- **paper_id:** `P-0B82E75E76`
- **Title:** Prevalence and associated factors of circadian rhythm sleep-wake disorders and insomnia among visually impaired Japanese individuals
- **Authors:** Tamura N, Sasai-Sakuma T, Morita Y, Okawa M et al. (2021) · **Venue:** BMC public health
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with insomnia)
- **Discipline Hint:** `public_health` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Although earlier studies have demonstrated that circadian rhythm sleep-wake disorders (CRSWD) are more prevalent in visually impaired individuals, the actual prevalence of CRSWD and insomnia among the visually impaired Japanese population remains unclear. The aim of this cross-sectional, telephone-based study was to estimate the prevalence of CRSWD and insomnia, and explore factors associated with CRSWD and insomnia among visually impaired Japanese individuals. Methods A nationwide telephone survey was conducted among visually-impaired individuals through local branches of the Japan Federation of the Blind. In total, 157 visually impaired individuals were eligible for this study. Demographic information and information about visual impairments, lifestyle, and sleep patterns were assessed using questionnaires and subsequent telephone interviews. CRSWD and insomnia were defined according to the International Classification of Sleep Disorders-Third Edition criteria. Results The prevalence of CRSWD in visually impaired individuals was 33.1%. Among those with CRSWD, a non-24-h/irregular sleep-wake rhythm type was the most frequently observed (26.8%), followed by an advanced sleep-wake phase type and a delayed sleep-wake phase type (3.8 and 2.5%, respectively). Furthermore, 28.7% of the visually impaired individuals were found to have insomnia. In the visually impaired individuals, the absence of light perception, unemployment, living alone, and use of hypnotics were significantly associated with CRSWD, whereas only the use of hypnotics was extracted as a marginally associated factor of insomnia. Conclusions CRSWD and insomnia were highly prevalent in visually impaired Japanese individuals. The presence of CRSWD among the visually impaired individuals was associated with a lack of light perception and/or social zeitgebers.
```

### Paper 33/44 — `P-9FD274A506`
- **paper_id:** `P-9FD274A506`
- **Title:** Exploring the associations between shift work disorder, depression, anxiety and sick leave taken amongst nurses
- **Authors:** Booker LA, Sletten TL, Alvaro PK, Barnes M et al. (2020) · **Venue:** Journal of sleep research
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 94 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study aimed to evaluate the association between shift work disorder and mental health in hospital-based nurses. Staff completed an online survey comprising demographic questions, the Shift Work Disorder Questionnaire, Patient Health-9 and the General Anxiety Disorder-7 scale. Sick leave data were collected from archival records from the Human Resources Department. Two hundred and two nurses (95% female; age M = 35.28 years ± SD = 12) participated (42% of eligible staff). Those at high risk of shift work disorder had higher depression (M = 7.54 ± SD = 4.28 vs. M = 3.78 ± SD = 3.24; p 2 = 0.188, adjusted R 2 = 0.184, F(1, 200) = 46.20, p 2 = 0.497, adjusted R 2 = 0.453, F(3, 35) = 11.51, p 2 = 0.189, adjusted R 2 = 0.180, F(2, 175) = 20.36, p < 0.001). Shift work disorder is strongly associated with depression and anxiety, providing a potential target to improve mental health in shift workers. Depression, in turn, is a significant contributing factor to sick leave.
```

### Paper 34/44 — `P-E2A49AB74C`
- **paper_id:** `P-E2A49AB74C`
- **Title:** Adherence and acceptability of light therapies to improve sleep in intrinsic circadian rhythm sleep disorders and neuropsychiatric illness: a systematic review
- **Authors:** Faulkner SM, Dijk DJ, Drake RJ, Bee PE (2020) · **Venue:** Sleep health
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Sleep problems and circadian misalignment affect health and well-being and are highly prevalent in those with co-morbid neuropsychiatric disorders. Interventions altering light exposure patterns of affected individuals are a promising non-pharmacological treatment option, shown by previous meta-analyses to improve sleep, and often described as minimally invasive. To best translate laboratory-based mechanistic research into effective treatments, acceptability and barriers to adherence should be understood, but these have not yet been systematically evaluated. Here, we examined evidence regarding adherence and acceptability in studies of light or dark interventions using various delivery devices and protocols to improve sleep in intrinsic circadian rhythm sleep-wake disorders and neuropsychiatric illness. Attrition during intervention was low, and reported experiences were largely positive, but measurement and reporting of self-reported experiences, expectations, and adverse effects were poor. Approaches to management and measurement of adherence were varied, and available light monitoring technology appeared under-exploited, as did mobile technology to prompt or track adherence. Based on these findings we suggest recommended reporting items on acceptability and adherence for future investigations. Few studies assessed baseline light exposure patterns, and few personalised interventions. Overall, many applied studies exhibited an approach to light schedule interventions still reminiscent of laboratory protocols; this is unlikely to maximise acceptability and clinical effectiveness. For the next phase of translational research, user acceptability and adherence should receive increased attention during intervention design and study design. We suggest framing light therapies as complex interventions, and emphasise the occupationally embedded (daily activity routine embedded) context in which they occur.
```

### Paper 35/44 — `P-BDBF314205`
- **paper_id:** `P-BDBF314205`
- **Title:** Sleep and alertness in shift work disorder: findings of a field study
- **Authors:** Vanttola P, Härmä M, Viitasalo K, Hublin C et al. (2019) · **Venue:** International archives of occupational and environmental health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `neuroscience` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 29 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
PurposeAlthough shift work disorder (SWD) affects a major part of the shift working population, little is known about its manifestation in real life. This observational field study aimed to provide a detailed picture of sleep and alertness among shift workers with a questionnaire-based SWD, by comparing them to shift workers without SWD during work shifts and free time.MethodsSWD was determined by a questionnaire. Questionnaires and 3-week field monitoring, including sleep diaries, actigraphy, the Karolinska Sleepiness Scale (KSS), EEG-based sleep recordings, and Psychomotor Vigilance Tasks (PVT), were used to study 22 SWD cases and 9 non-SWD workers.ResultsThe SWD group had a shorter subjective total sleep time and greater sleep debt before morning shifts than the non-SWD group. Unlike the non-SWD group, the SWD group showed little compensatory sleep on days off. The SWD group had lower objective sleep efficiency and longer sleep latency on most days, and reported poorer relaxation at bedtime and sleep quality across all days than the non-SWD group. The SWD group’s average KSS-sleepiness was higher than the non-SWD group’s sleepiness at the beginning and end of morning shifts and at the end of night shifts. The SWD group also had more lapses in PVT at the beginning of night shifts than the non-SWD group.ConclusionsThe results indicate that SWD is related to disturbed sleep and alertness in association with both morning and night shifts, and to less compensatory sleep on days off. SWD seems to particularly associate with the quality of sleep.Electronic supplementary materialThe online version of this article (10.1007/s00420-018-1386-4) contains supplementary material, which is available to authorized users.

INTRODUCTION:
In the European Union, 21% of the workforce do some form of shift work (Eurofound 2017) and are potentially exposed to disruption of circadian rhythms. Shift workers are forced to be awake, concentrate, eat, and move against the body’s natural rhythms, which disrupts circadian rhythms and the homeostatic regulation of sleep. The timing of work shifts has an impact on the timing and structure of sleep (Erren et al. 2017). Both night and morning shifts shorten main sleep, reduce the amount of stage R and stage 2 sleep, and are associated with taking naps in the afternoon (Åkerstedt 2003). Sleepiness is common in these shifts (Härmä et al. 2002). Night and evening shifts postpone bedtime, and main sleep after a night shift is typically perceived as insufficient. In comparison, main sleep is cut short before morning shifts and is perceived as unrefreshing (Åkerstedt 2003). All this predisposes employees to various health issues, including insomnia, sleepiness, and shift work disorder (SWD) (Puttonen et al. 2010; Kecklund and Axelsson 2016).Depending on the studied population, its shift schedules, and the instruments used to define the disorder, as much as 23–63% of shift workers have been reported as having SWD (Waage et al. 2009; Rajaratnam et al. 2011; Flo et al. 2012; Di Milia et al. 2013; Taniyama et al. 2015) based on the International Classification of Sleep Disorders-2 (ICSD-2) criteria. The ICSD-2 defines SWD as insomnia and/or excessive sleepiness that associates with a prolonged shift work schedule which overlaps habitual sleeping time (AASM 2005). The condition should not be better explained by another disorder or medication (AASM 2005). The revised edition, ICSD-3, (1) adds reduced total sleep time (TST) as an accompanying symptom, (2) increases the minimum manifestation time of the shift work schedule-associated symptoms from 1 to 3 months, and (3) increases the duration of sleep diary and actigraphy monitoring (whenever possible), demonstrating a disturbed sleep and wake pattern, from 1 to 2 weeks (AASM 2014).The ICSD criteria are not particularly specific. As a result, previous studies have defined SWD in various ways. For example, Waage et al. (2009) used three dichotomous questions to define whether the symptoms of SWD associated with a work schedule that overlaps habitual sleeping time. In comparison, Rajaratnam et al. (2011) used a series of questions to define whether night shift
```

### Paper 36/44 — `P-E996389A03`
- **paper_id:** `P-E996389A03`
- **Title:** Twisting the night away: a review of the neurobiology, genetics, diagnosis, and treatment of shift work disorder
- **Authors:** Morrissette DA (2013) · **Venue:** CNS spectrums
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although not all individuals who work outside of standard daytime hours develop physical and psychiatric issues, there is a substantial portion of shift workers who develop shift work disorder. Shift work disorder is due to a misalignment between an individual's endogenous circadian rhythms and environmental stimuli, and can have potentially serious consequences to an individual's health and quality of life. This article reviews the neurobiological and genetic underpinnings of shift work disorder, and describes how desynchronization of the molecular clock may lead to both physical and psychiatric illnesses. Diagnostic tools and treatment guidelines to address the circadian misalignment, excessive sleepiness, and insomnia experienced by patients with shift work disorder are also discussed.
```

### Paper 37/44 — `P-22FC6B929E`
- **paper_id:** `P-22FC6B929E`
- **Title:** Shift work disorder in nurses--assessment, prevalence and related health problems
- **Authors:** Flo E, Pallesen S, Magerøy N, Moen BE et al. (2012) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 186 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundThis study investigates the prevalence of symptoms of shift work disorder in a sample of nurses, and its association to individual, health and work variables.Methodology/Principal FindingsWe investigated three different shift work disorder assessment procedures all based on current diagnostic criteria and employing symptom based questions. Crude and adjusted logistic regression analyses were performed with symptoms of shift work disorder as the dependent variable. Participants (n = 1968) reported age, gender, work schedule, commuting time, weekly work hours, children in household, number of nights and number of shifts separated by less than 11 hours worked the last year, use of bright light therapy, melatonin and sleep medication, and completed the Bergen Insomnia Scale, Epworth Sleepiness Scale, Global Sleep Assessment Questionnaire, Diurnal Scale, Revised Circadian Type Inventory, Dispositional Resilience (Hardiness) Scale – Revised, Fatigue Questionnaire, questions about alcohol and caffeine consumption, as well as the Hospital Anxiety and Depression Scale.Conclusions/SignificancePrevalence rates of symptoms of shift work disorder varied from 32.4–37.6% depending on the assessment method and from 4.8–44.3% depending on the work schedule. Associations were found between symptoms of shift work disorder and age, gender, circadian type, night work, number of shifts separated by less than 11 hours and number of nights worked the last year, insomnia and anxiety. The different assessment procedures yielded similar results (prevalence and logistic regression analyses). The prevalence of symptoms indicative of shift work disorder was high. We argue that three symptom-based questions used in the present study adequately assess shift work disorder in epidemiological studies.

INTRODUCTION:
In modern-day Western societies, round- the-clock performance is expected in many occupations. Census data show that a large segment of the workforce is employed on non-standard work schedules which may include shift work [1]. Such work schedules have been related to numerous health problems, among which are cardiovascular disease, digestive troubles, fatigue, cancer, depression/anxiety and, last but not least, sleep problems [2].Individuals differ in terms of how they tolerate shift work, with effects on sleep and other health parameters varying correspondingly. Gender, age and personality traits such as diurnal type (morningness/eveningness, i.e. preference for going to bed and getting up early/late), circadian type (flexibility, i.e. ability to sleep and work at odd times, and languidity, i.e. lacking the ability to overcome drowsiness) and hardiness (resilience against environmental stressors) have been related to how, as well as the degree to which, individuals tolerate shift work [3].Awareness of the mechanisms behind shift work related sleep problems could be essential regarding shift work scheduling, employment routines, clinical treatment as well as for employee selection [3]. However, it can be difficult to distinguish between the sleep issues related to shift work and those which are most likely unrelated [4]. Consequently, there is a need to conceptually differentiate between sleep problems associated with, and those bearing no relation to the work schedule [4], [5].Shift work disorder (SWD) is a sleep disorder characterized by sleepiness and insomnia, which can be attributed to the person's work schedule. The diagnostic criteria for SWD, as defined by the American Academy of Sleep Medicine (AASM)'s International Classification of Sleep Disorders-2 (ICSD-2) [6], include: (i) complaints of insomnia or excessive sleepiness temporally associated with a recurring work schedule in which work hours overlap with the usual time for sleep, (ii) symptoms must be associated with the shift work schedule over the course of at least one month, (iii) sleep log or actigraphic monitoring for ≥7 days demonstrates circadian and sleep-time misalignment; (iv) sleep disturbance is not better explained by another sleep disorder, mental disorder, a medical or neurological disorder, medication use or substance use disorder [6]. As of toda
```

### Paper 38/44 — `P-C529CD0446`
- **paper_id:** `P-C529CD0446`
- **Title:** The etiology of delayed sleep phase disorder
- **Authors:** Micic G, Lovato N, Gradisar M, Ferguson SA et al. (2016) · **Venue:** Sleep medicine reviews
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 55 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
According to classification manuals for sleep disorders, nine disorders are directly related to biological clock timing misalignments. Of all, delayed sleep phase disorder (DSPD) is the most commonly diagnosed, predominantly affecting adolescents, young adults, and insomnia patients. It is a persistent inability to fall asleep at earlier, more desirable and socially conventional times, coupled with extreme difficulty awakening in the morning. Considerable evidence shows a delay in the circadian clock to be associated with DSPD. Therefore, treatments have mainly focused on advancing the biological clock and sleep timing through pharmacotherapy, phototherapy and behavioral therapies. The clinical evidence indicates that these treatments are efficacious, at least in the short term. However, follow up studies show frequent patient relapse, leading researchers to speculate that alternative etiologies may be contributing to sleep and circadian clock delays in DSPD. The aim of the present paper is to review and collate current literature related to DSPD etiology in order to outline gaps in current knowledge and suggest future research.
```

### Paper 39/44 — `P-8403B3E722`
- **paper_id:** `P-8403B3E722`
- **Title:** A randomized controlled trial of cognitive-behavior therapy plus bright light therapy for adolescent delayed sleep phase disorder
- **Authors:** Gradisar M, Dohnt H, Gardner G, Paine S et al. (2011) · **Venue:** Sleep
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `rct` | **Citations:** 162 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To evaluate cognitive-behavior therapy plus bright light therapy (CBT plus BLT) for adolescents diagnosed with delayed sleep phase disorder (DSPD). Design Randomized controlled trial of CBT plus BLT vs. waitlist (WL) control with comparisons at pre- and post-treatment. There was 6-month follow-up for the CBT plus BLT group only. Setting Flinders University Child & Adolescent Sleep Clinic, Adelaide, South Australia. Patients 49 adolescents (mean age 14.6 ± 1.0 y, 53% males) diagnosed with DSPD; mean chronicity 4 y 8 months; 16% not attending school. Eighteen percent of adolescents dropped out of the study (CBT plus BLT: N = 23 vs. WL: N = 17). Interventions CBT plus BLT consisted of 6 individual sessions, including morning bright light therapy to advance adolescents' circadian rhythms, and cognitive restructuring and sleep education to target associated insomnia and sleep hygiene. Measurements and results DSPD diagnosis was performed via a clinical interview and 7-day sleep diary. Measurements at each time-point included online sleep diaries and scales measuring sleepiness, fatigue, and depression symptoms. Compared to WL, moderate-to-large improvements (d = 0.65-1.24) were found at post-treatment for CBT plus BLT adolescents, including reduced sleep latency, earlier sleep onset and rise times, total sleep time (school nights), wake after sleep onset, sleepiness, and fatigue. At 6-month follow-up (N = 15), small-to-large improvements (d = 0.24-1.53) continued for CBT plus BLT adolescents, with effects found for all measures. Significantly fewer adolescents receiving CBT plus BLT met DPSD criteria at post-treatment (WL = 82% vs. CBT plus BLT = 13%, P Conclusions CBT plus BLT for adolescent DSPD is effective for improving multiple sleep and daytime impairments in the immediate and long-term. Studies evaluating the treatment effectiveness of each treatment component are needed. Clinical trial information Australia-New Zealand Trials Registry Number: ACTRN12610001041044.
```

### Paper 40/44 — `P-9FC77C1D32`
- **paper_id:** `P-9FC77C1D32`
- **Title:** Mutation of the Human Circadian Clock Gene CRY1 in Familial Delayed Sleep Phase Disorder
- **Authors:** Patke A, Murphy PJ, Onat OE, Krieger AC et al. (2017) · **Venue:** Cell
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 305 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
SUMMARYPatterns of daily human activity are controlled by an intrinsic circadian clock that promotes ~24 hour rhythms in many behavioral and physiological processes. This system is altered in Delayed Sleep Phase Disorder (DSPD), a common form of insomnia where sleep episodes are shifted to later times misaligned with the societal norm. Here, we report a hereditary form of DSPD associated with a dominant coding variation in the core circadian clock gene CRY1, which creates a transcriptional inhibitor with enhanced affinity for circadian activator proteins Clock and Bmal1. This gain-of-function CRY1 variant causes reduced expression of key transcriptional targets and lengthens the period of circadian molecular rhythms, providing a mechanistic link to DSPD symptoms. The allele has a frequency of up to 0.6% and reverse phenotyping of unrelated families corroborates late and/or fragmented sleep patterns in carriers, suggesting that it affects sleep behavior in a sizeable portion of the human population.

INTRODUCTION:
The circadian clock is an internal self-sustained oscillator that operates in organisms’ tissues and cells to align recurrent daily changes in physiology and behavior with 24-hour environmental cycles. In humans, dysfunction or misalignment of the circadian clock with environmental cues alters the timing of the sleep-wake cycle, leading to a variety of circadian rhythm sleep disorders (American Academy of Sleep Medicine., 2005). Delayed Sleep Phase Disorder (DSPD), which is characterized by a persistent and intractable delay of sleep onset and offset times relative to the societal norm, represents the most commonly diagnosed type of circadian rhythm sleep disorder with an estimated prevalence of 0.2–10% in the general population (Zee et al., 2013). The wide range of prevalence estimates reflects heterogeneity in the manifestation of the disorder as well as variation in the stringency with which clinical diagnosis criteria are applied (Sack et al., 2007; Weitzman et al., 1981). The pathophysiology of DSPD remains obscure with suspected causes including a differential susceptibility of an individual’s circadian clock to environmental entrainment cues such as the light/dark cycle, and altered properties of the oscillator itself that affect its period length (Aoki et al., 2001; Campbell and Murphy, 2007; Chang et al., 2009; Duffy et al., 2001; Micic et al., 2013).The circadian clock is genetically encoded and susceptible to modification by spontaneous or targeted mutation of the respective factors in animal models (Crane and Young, 2014; Lowrey and Takahashi, 2011). In humans, rare genetic variations that shorten circadian period are linked to Familial Advanced Sleep Phase Disorder (FASPD), a type of circadian rhythm sleep disorder with habitual sleep times earlier than the societal norm (Hirano et al., 2016; Toh et al., 2001; Xu et al., 2005; Xu et al., 2007). No comparable evidence has yet emerged for DSPD and the association of proposed genetic polymorphisms with late chronotype and DSPD has remained controversial (Kripke et al., 2014). Yet, many classical twin studies have found a strong hereditary component to chronotype preference in the range of 40–50%, arguing for an important role of genetic predisposition to DSPD etiology (Barclay et al., 2010; Hur et al., 1998; Koskenvuo et al., 2007; Vink et al., 2001). Here, we report a case of familial DSPD linked to a dominant coding variation in cryptochrome circadian clock 1 (CRY1). This association is maintained in unrelated carrier families of the CRY1 variant. The studied allele encodes a CRY1 protein with an internal deletion, affecting its function as a transcriptional inhibitor and causing lengthening of the circadian period.

RESULTS:
Characterization of intrinsic circadian rhythmicity in the DSPD probandThe clinical diagnosis of DSPD in the proband, subject ‘TAU11’ (female, aged 46), was based on a sleep history and diagnostic interview, chronotype questionnaires and actigraphy combined with a sleep log (Figure 1A). To better characterize the intrinsic circadian behavior, the subject completed an in-laboratory study during which sleep and core body t
```

### Paper 41/44 — `P-11F87417F2`
- **paper_id:** `P-11F87417F2`
- **Title:** Blood transcriptome based biomarkers for human circadian phase
- **Authors:** Laing EE, Möller-Levet CS, Poh N, Santhi N et al. (2017) · **Venue:** eLife
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 140 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Diagnosis and treatment of circadian rhythm sleep-wake disorders both require assessment of circadian phase of the brain's circadian pacemaker. The gold-standard univariate method is based on collection of a 24-hr time series of plasma melatonin, a suprachiasmatic nucleus-driven pineal hormone. We developed and validated a multivariate whole-blood mRNA-based predictor of melatonin phase which requires few samples. Transcriptome data were collected under normal, sleep-deprivation and abnormal sleep-timing conditions to assess robustness of the predictor. Partial least square regression (PLSR), applied to the transcriptome, identified a set of 100 biomarkers primarily related to glucocorticoid signaling and immune function. Validation showed that PLSR-based predictors outperform published blood-derived circadian phase predictors. When given one sample as input, the R 2 of predicted vs observed phase was 0.74, whereas for two samples taken 12 hr apart, R 2 was 0.90. This blood transcriptome-based model enables assessment of circadian phase from a few samples.
```

### Paper 42/44 — `P-42FED2F8BE`
- **paper_id:** `P-42FED2F8BE`
- **Title:** A missense variant in PER2 is associated with delayed sleep-wake phase disorder in a Japanese population
- **Authors:** Miyagawa T, Hida A, Shimada M, Uehara C et al. (2019) · **Venue:** Journal of human genetics
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Delayed sleep-wake phase disorder (DSWPD) is a subtype of circadian rhythm sleep-wake disorders, and is characterized by an inability to fall asleep until late at night and wake up at a socially acceptable time in the morning. The study aim was to identify low-frequency nonsense and missense variants that are associated with DSWPD. Candidate variants in circadian rhythm-related genes were extracted by integration of genetic variation databases and in silico assessment. We narrowed down the candidates to six variants. To examine whether the six variants are associated with DSWPD, we performed an association study in 236 Japanese patients with DSWPD and 1436 controls. A low-frequency missense variant (p.Val1205Met) in PER2 showed a significant association with DSWPD (2.5% in cases and 1.1% in controls, P = 0.026, odds ratio (OR) = 2.32). The variant was also associated with idiopathic hypersomnia known to have a tendency toward phase delay (P = 0.038, OR = 2.07). PER2 forms a heterodimer with CRY, and the heterodimer plays an important role in the regulation of circadian rhythms. Val1205 is located in the CRY-binding domain of PER2 and was hypothesized to interact with CRY. The p.Val1205Met substitution could be a potential genetic marker for DSWPD.
```

### Paper 43/44 — `P-CBF07692C0`
- **paper_id:** `P-CBF07692C0`
- **Title:** Prevalence of Circadian Misalignment and Its Association With Depressive Symptoms in Delayed Sleep Phase Disorder
- **Authors:** Murray JM, Sletten TL, Magee M, Gordon C et al. (2017) · **Venue:** Sleep
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Circadian Rhythm Disorders (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 90 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Study objective To examine the prevalence of circadian misalignment in clinically diagnosed delayed sleep phase disorder (DSPD) and to compare mood and daytime functioning in those with and without a circadian basis for the disorder. Methods One hundred and eighty-two DSPD patients aged 16-64 years, engaged in regular employment or school, underwent sleep-wake monitoring in the home, followed by a sleep laboratory visit for assessment of salivary dim light melatonin onset (DLMO). Based on the DLMO assessments, patients were classified into two groups: circadian DSPD, defined as DLMO occurring at or after desired bedtime (DBT), or non-circadian DSPD, defined as DLMO occurring before DBT. Results One hundred and three patients (57%) were classified as circadian DSPD and 79 (43%) as non-circadian DSPD. DLMO occurred 1.66 hours later in circadian DSPD compared to non-circadian DSPD (p Conclusions Almost half of patients clinically diagnosed with DSPD did not show misalignment between the circadian pacemaker and the DBT, suggesting that the reported difficulties initiating sleep at the DBT are unlikely to be explained by the (mis)timing of the circadian rhythm of sleep propensity. Circadian misalignment in DSPD is associated with increased depressive symptoms and DSPD symptom severity.
```

### Paper 44/44 — `P-0A99D6D163`
- **paper_id:** `P-0A99D6D163`
- **Title:** Chinese formula Guben-Jiannao Ye alleviates the dysfunction of circadian and sleep rhythms in APP/PS1 mice implicated in activation of the PI3K/AKT/mTOR signaling pathway
- **Authors:** Mao JQ, Cheng L, Zhang YD, Xie GJ et al. (2024) · **Venue:** Journal of ethnopharmacology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Circadian Rhythm Disorders)
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Ethnopharmacological relevance The Chinese formula Guben-Jiannao Ye (GBJNY) formula has a long history of usage in traditional Chinese medicine (TCM) for the treatment of learning and memory disorders as well as senile insomnia. This formulation is derived from Sun Simiao's five tonic pills. Furthermore, modern pharmacological investigations have revealed its ability to improve cognitive impairment and ameliorate sleep-wake circadian rhythm disorders. However, the precise mechanism underlying its efficacy remains elusive. Aim of the study The current research explored the modulatory effects and possible mechanisms of GBJNY in circadian rhythm sleep-wake disorders and cognitive dysfunction in Alzheimer's disease using transcriptome sequencing and experimental validation. Materials and methods The LC-MS/MS tandem technology was utilized to qualitatively discern the active components present in GBJNY. The APP/PS1 mice received continuous treatment with GBJNY or Melatonin for 3 months. The learning and memory abilities of mice were assessed utilizing the Morris water maze (MWM) test, while sleep changes were studied utilizing the electroencephalogram (EEG) and electromyogram (EMG). Concurrently, mice's hippocampus clock gene rhythmicity was investigated. Subsequently, we employed HE staining, Golgi staining, and immunofluorescence to observe GBJNY's impact on synaptic damage and neuronal loss. We performed high-throughput sequencing to analyze the mRNA expression profiles of mice, aiming to identify differentially expressed genes (DEGs). Subsequently, we conducted GO and KEGG enrichment analyses to explore associated signaling pathways. Furthermore, we evaluated the expression levels of proteins involved in the PI3K/AKT/mTOR pathway and Aβ deposition in the hippocampus of mice. Through this comprehensive approach, we sought to elucidate and validate the potential mechanisms of action of GBJNY in APP/PS1 mice. Results Results showed 216 DEGs. Following this, we conducted GO enrichment and KEGG pathway analyses to delve deeper into the distinctions and fundamental functions of the mRNA target genes. The enrichment analysis underscored the prominence of the PI3K/Akt/mTOR signaling pathway as the most pivotal among them. Through in vivo experiments, it was further demonstrated that the administration of GBJNY enhanced memory and learning capacities in APP/PS1 mice. Additionally, GBJNY treatment resulted in alterations in the sleep-wake circadian rhythm, characterized by reduced wakefulness and an increase in non-rapid eye movement (NREM) sleep. Moreover, alterations in the peak expression of Per1, Per2, Clock, Cry1, Cry2, and Bmal1 mRNA were noted in the hippocampus of treated mice. Particularly noteworthy were the observed reductions in amyloid-beta (Aβ) deposition within the hippocampus, improvements in neuronal synaptic integrity, and upregulation of mTOR, Akt, and PI3K protein expression in the hippocampal region. These findings underscore the critical involvement of the PI3K/Akt/mTOR signaling pathway in mitigating disturbances in sleep-wake circadian rhythms. Conclusions GBJNY enhanced the cognitive performance of APP/PS1 mice and altered clock gene expression patterns, alleviating sleep-wake circadian rhythm disruptions. The fundamental mechanism appears to be linked to the PI3K/Akt/mTOR pathway regulation, offering a foundation for potential clinical applications.
```
