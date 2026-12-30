# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`excoriation_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/excoriation_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 9 scouted landmarks) across 14 disciplines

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

# TARGET DIAGNOSIS: Excoriation (Skin-Picking) Disorder (`excoriation_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `obsessive_compulsive` | **Prevalence:** ~1.4–2.1% adults
- **DSM-5-TR:** L98.1 | **ICD-11:** 6B25.1 | **HiTOP:** Internalizing / Compulsivity
- **Summary:** Recurrent skin picking resulting in lesions and functional distress; newly added as an independent OC-related diagnosis in DSM-5.
- **Total Corpus Surveyed:** 189 works | **Core Packet:** 44 works across 14 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 4, core_primary: 39
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Clinical Psychology: 5, Cognitive Psychology & Science: 2, Developmental Psychology: 4, Epidemiology: 4, Genetics & Genomics: 4, Lived Experience & Mad Studies: 1, Neuroscience: 4, Phenomenology: 3, Philosophy of Psychiatry: 4, Psychiatry & Clinical Medicine: 5, Psychopharmacology: 4, Public Health & Policy: 1, Sociology: 1

Write ONLY the valid JSON array to: `outputs/excoriation_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-0194F3C7C4`
- **paper_id:** `P-0194F3C7C4`
- **Title:** Feeling uncomfortable in your own skin: a qualitative study of problematic skin picking in Italian women
- **Authors:** Lorenzo Montali, Sara Garnieri (2023) · **Venue:** Current Psychology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Interviews with 21 Italian women from an online forum. Describes a self-reinforcing cycle, shame and social withdrawal, dismissive responses from some dermatologists, and the value of the online peer group. Online 2023, volume dated 2024.
```

### Paper 2/44 — `P-40765ADEFF`
- **paper_id:** `P-40765ADEFF`
- **Title:** Skin Stories and Family Feelings: The Contradictions of Skin Picking in Mother and Daughter
- **Authors:** Jacinto, Katrina (2023) · **Venue:** Crossings: Swarthmore Undergraduate Feminist Research Journal
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that skin picking is a bodily technique pathologised through stigma, and that the same practice means different things in different bodies. Based on the author and her mother. Undergraduate journal, so limited scholarly weight.
```

### Paper 3/44 — `P-18395F8D98`
- **paper_id:** `P-18395F8D98`
- **Title:** “You get good at becoming secretive, at hiding it.” Shame and loneliness: the mental health impacts of skin picking disorder
- **Authors:** Marta Isibor, Olivia Sagan (2023) · **Venue:** Mental Health and Social Inclusion
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Highlights shame, secrecy and loneliness, reluctance to seek help, low treatment access and distrust of health providers. Argues that the disorder should be treated as a public health issue.
```

### Paper 4/44 — `P-FAD2C7B285`
- **paper_id:** `P-FAD2C7B285`
- **Title:** Etiology of Skin Picking Disorder in Monozygotic and Dizygotic Twins (An Integrated Genetic, Environmental, and Behavioral Model)
- **Authors:** Khorramdel, Kazem, Brahmand, Usha, Abolghasemi, Abbas, Zare, Shiva (2022) · **Venue:** Sadra Medical Sciences Journal (مجله علوم پزشکی صدرا)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Applied twin modelling to 672 twins recruited in Iran in 2019. Shared environmental factors were negligible, and results are related to theories of obsessive-compulsive disorder. Journal title translated from Persian.
```

### Paper 5/44 — `P-76FB6EA39F`
- **paper_id:** `P-76FB6EA39F`
- **Title:** Motor inhibition and cognitive flexibility in pathologic skin picking
- **Authors:** Brian L. Odlaug, Samuel Robin Chamberlain, Jon Edgar Grant (2009) · **Venue:** Progress in Neuro-Psychopharmacology and Biological Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 91 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Primary experimental study (no exact study-type enum fits). Compared with 20 controls, participants had impaired stop-signal inhibition but intact set-shifting. The pattern resembles trichotillomania and differs from OCD.
```

### Paper 6/44 — `P-5F628335C1`
- **paper_id:** `P-5F628335C1`
- **Title:** Why couldn’t I stop picking my skin?
- **Authors:** Isibor, Marta (2025) · **Venue:** The Psychologist (British Psychological Society)
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Describes onset in adolescence, worsening under stress, being refused a dermatology referral because the damage was seen as self-inflicted, and the help gained from peers. Aims to raise awareness and reduce stigma. Magazine article.
```

### Paper 7/44 — `P-3DE4E7B7AC`
- **paper_id:** `P-3DE4E7B7AC`
- **Title:** Cognitive dysfunction in childhood-onset pathologic skin picking
- **Authors:** Jon Edgar Grant, Brian L. Odlaug, Samuel Robin Chamberlain (2012) · **Venue:** Journal of Obsessive-Compulsive and Related Disorders
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Primary experimental study (no exact study-type enum fits). Compared groups on response impulsivity and cognitive flexibility tasks. Suggests exploring subgroups by age of onset; detailed results were not seen.
```

### Paper 8/44 — `P-AD8C6717F2`
- **paper_id:** `P-AD8C6717F2`
- **Title:** Self-Injurious Skin Picking: Clinical Characteristics and Comorbidity
- **Authors:** Wilhelm, Sabine, Keuthen, Nancy J., Deckersbach, Thilo, Engelhard, Iris M. et al. (1999) · **Venue:** Journal of Clinical Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Primary clinical study (no exact study-type enum fits). Notes that the behaviour was described in dermatology under various names but had received little empirical attention. Characterises it as often a grooming ritual that can cause severe tissue damage. Author list may be incomplete.
```

### Paper 9/44 — `P-59F1BCCBB2`
- **paper_id:** `P-59F1BCCBB2`
- **Title:** A genomic study of trichotillomania and excoriation disorder in families
- **Authors:** Samantha R. Greenspun, Isabella Milanes, Luis Carlos Farhat, Sarah B. Abdallah et al. (2026) · **Venue:** Translational Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with trichotillomania)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Genome-wide array data from 110 families showed excess transmission of OCD polygenic risk to affected offspring, not fully explained by co-occurring OCD. Rare copy number variants were also found. Mixed sample with trichotillomania; URL is a news page giving the journal reference.
```

### Paper 10/44 — `P-8341789ED3`
- **paper_id:** `P-8341789ED3`
- **Title:** 'Wanting' and 'liking' skin picking: A validation of the Skin Picking Reward Scale
- **Authors:** Snorrason I, Olafsson RP, Houghton DC, Woods DW et al. (2015) · **Venue:** Journal of behavioral addictions
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `philosophical_conceptual` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background and aims Excoriation (skin-picking) disorder (SPD) is often conceptualized as a behavioral addiction in which aberrant reward processing may play an important role. The current study sought to develop a self-report instrument--the Skin Picking Reward Scale (SPRS)--that measures how strongly skin picking is 'liked' (i.e., the degree of pleasurable feelings while receiving the reward) and 'wanted' (i.e., the degree of the motivation to seek the reward). Methods We administered the SPRS to individuals who endorsed excessive skin picking in online surveys and examined the scale's factor structure (Studies 1 and 2). We then asked individuals with documented pathological skin picking to complete the SPRS and other relevant questionnaires on two occasions one week apart (Study 3). Results Exploratory (Study 1; n = 330) and confirmatory (Study 2; n = 144) factor analyses consistently supported a two-factor structure reflecting the 'liking' and 'wanting' constructs. Results from Study 3 (N = 36) indicated that the Wanting and the Liking scales had adequate internal consistency and test-retest reliability. Additionally, consistent with predictions, the Wanting scale, but not the Liking scale, was associated with picking urges the following week, greater cue-reactivity, and more picking-related routines/habits. Discussion These initial findings suggest that SPRS is a psychometrically sound measure of 'wanting' and 'liking' in pathological skin picking. The SPRS may facilitate research on reward processing anomalies in SPD and serve as a useful clinical instrument (e.g., to identify those at risk for cue-induced relapse).
```

### Paper 11/44 — `P-468420B161`
- **paper_id:** `P-468420B161`
- **Title:** Skin Picking Disorder in India: A Systematic Review of Clinical Characteristics, Comorbidities, and Treatment Outcomes from Published Case Reports and Case Series
- **Authors:** Bandodcar AS, Valke MV (2026) · **Venue:** Indian journal of psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Excoriation Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `meta_analysis` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose of the review To characterize the clinical features, comorbidity patterns, and treatment outcomes of skin picking disorder (SPD) in Indian populations based on published case reports and case series. Collection and analysis of data A systematic review and exploratory descriptive meta-analysis of case reports and case series. PubMed/MEDLINE, Embase, PsycINFO, IndMed, Shodhganga, and Google Scholar were searched through 10 December 2025. Titles, abstracts, and full texts were screened independently by two reviewers; disagreements were resolved by consensus. Methodological quality was assessed using the Joanna Briggs Institute (JBI) Critical Appraisal Checklists for case reports (8 items) and case series (10 items). The primary outcome was pooled treatment response, analyzed using the Freeman-Tukey double arcsine transformation and a DerSimonian-Laird random-effects model, with results treated as exploratory and hypothesis-generating only. Certainty of evidence (CoE) was evaluated using GRADE. Results Six studies ( k = 6) comprising 10 patients ( n = 10) were included. The JBI appraisal indicated that most included studies satisfied most relevant signaling questions; however, most domains could not be assessed for one anonymous conference abstract due to format limitations. Narrative synthesis revealed a 90% anxiety comorbidity rate and a mean diagnostic delay of 2.6 years. The exploratory meta-analysis ( k = 5, n = 9) yielded a pooled SSRI treatment response rate of 81% (95% CI: 54%-97%; I 2 = 0%), which should be interpreted as hypothesis-generating only given the critically small evidence base. CoE was VERY LOW for all outcomes. Conclusions The SPD in Indian populations is characterized by elevated, culturally mediated anxiety comorbidity and protracted diagnostic delays. All quantitative estimates are strictly hypothesis-generating, given that the evidence base comprises 10 patients across six case-level studies. Adequately powered prospective trials and integrated psychodermatology services are urgently needed.
```

### Paper 12/44 — `P-54147D9A83`
- **paper_id:** `P-54147D9A83`
- **Title:** Excoriation (skin-picking) disorder: a systematic review of treatment options
- **Authors:** Lochner C, Roos A, Stein DJ (2017) · **Venue:** Neuropsychiatric disease and treatment
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Excoriation Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 73 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Although pathological skin-picking has been documented in the medical literature since the 19th century, it has only recently been included as a distinct entity in psychiatric classification systems. In the Diagnostic and Statistical Manual of Mental Disorders, 5th Edition and the proposed International Classification of Diseases, Eleventh Revision, excoriation (skin-picking) disorder (ED), also known as neurotic excoriation, psychogenic excoriation, or dermatillomania), is described as recurrent picking of skin, leading to skin lesions and significant distress or functional impairment. ED is listed as one of the obsessive–compulsive and related disorders, given its overlap with conditions such as trichotillomania (hair-pulling disorder). Arguably, its inclusion and delineation in the diagnostic nomenclature will lead to increased awareness of the condition, more research, and ultimately in treatment advances. This systematic review aims to provide readers with an up-to-date view of current treatment options for ED. A MEDLINE search of the ED treatment literature was conducted to collate relevant articles published between 1996 and 2017. The findings indicate that a number of randomized controlled trails on ED have now been published, and that current management options include behavioral therapy (habit reversal or acceptance-enhanced behavior therapy), and medication (selective serotonin reuptake inhibitors or N-acetyl cysteine).

BACKGROUND:
Excoriation (skin-picking) disorder (ED), also known as dermatillomania, psychogenic excoriation, or neurotic excoriation, is characterized by recurrent picking of skin, leading to skin lesions and significant distress or functional impairment.1 Although documented in the medical literature since the 19th century,2 ED has only recently been included as a distinct entity in mainstream psychiatric nosology. In the Diagnostic and Statistical Manual of Mental Disorders, 5th Edition (DSM-5) and the proposed International Classification of Diseases, Eleventh Revision (ICD-11), ED is listed as one of the obsessive–compulsive and related disorders (OCRDs), given its overlap with conditions such as trichotillomania (TTM or hair-pulling disorder).Arguably, the inclusion and delineation of ED in the updated diagnostic nomenclature will give impetus to increased recognition of this condition. Skin-picking is quite common, with prevalence estimates of ED ranging between 1.4% and 5.4%.3,4 ED may occur at any age, but it generally has its onset in adolescence, typically coinciding with the onset of puberty.5 The majority of individuals seeking treatment for ED are female.6 Dermatological conditions such as acne or eczema often trigger the onset of ED. Skin-picking triggers can be multiple, and may vary across individuals, but include emotions such as stress, anger, and anxiety, sedentary activities such as watching television and reading, and boredom and feeling tired.7–9 Skin-picking may be from any area of the body, and usually occurs in multiple sites, most commonly in the face, followed by the hands, fingers, arms, and legs. Healthy skin and minor skin irregularities are also picked.An inability to stop picking despite repeated efforts to do so is typical10 and may lead to shame, anxiety, and depression. Indeed, the clinical impact of the disorder should not be underestimated; individuals with ED often spend a significant amount of time on repetitive picking and/or camouflaging (adding up to several hours per day in severe cases), leading them to miss or be late for work, school, or social activities.11 Different psychosocial sequelae, such as social embarrassment, avoidance of situations or activities where skin lesions can be detected, and loss of productivity in multiple settings, have also been reported.12 Possible medical sequelae include infections, lesions, scarring, and even serious physical disfigurement.13 ED is also associated with substantial comorbidity including other body-focused repetitive behavior disorders – with TTM being the most common. Obsessive–compulsive disorder (OCD) and body dysmorphic disorder (BDD) are more prevalent in individuals with ED than in the gene
```

### Paper 13/44 — `P-824676F1B2`
- **paper_id:** `P-824676F1B2`
- **Title:** Psychodermatology of skin picking (excoriation disorder): A comprehensive review
- **Authors:** Torales J, Díaz NR, Barrios I, Navarro R et al. (2020) · **Venue:** Dermatologic therapy
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `phenomenology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 23 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Excoriation disorder (ED) is a primary psychiatric disorder characterized by recurrent skin picking, which may lead to self-induced cutaneous lesions and significant distress or functional impairment. The affected patient is aware of his/her self-destructive behavior but feels unable to give up this habit, despite having made repeated attempts to decrease or stop it. ED is a relatively frequent disorder, of notable heterogeneity and phenomenological complexity, accompanied by significant emotional and physical consequences. Therefore, further research is necessary to enhance the knowledge on its clinical manifestations, epidemiology, and comorbidities. This article presents an update regarding the etiopathogenesis, clinical aspects, and treatment options of ED to provide an up-to-date review for psychiatrists, dermatologists, and general practitioners.
```

### Paper 14/44 — `P-9580F4AED0`
- **paper_id:** `P-9580F4AED0`
- **Title:** Excoriation (skin-picking) disorder in adults: a cross-cultural survey of Israeli Jewish and Arab samples
- **Authors:** Leibovici V, Koran LM, Murad S, Siam I et al. (2015) · **Venue:** Comprehensive psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective We sought to estimate the lifetime prevalence of Excoriation (Skin-Picking) Disorder (SPD) in the Israeli adult population as a whole and compare SPD prevalence in the Jewish and Arab communities. We also explored demographic, medical and psychological correlates of SPD diagnosis. Methods Questionnaires and scales screening for SPD, and assessing the severity of perceived stress, depression, obsessive-compulsive disorder (OCD), body dysmorphic disorder (BDD), alcohol use, illicit drug use, and medical disorders were completed in a sample of 2145 adults attending medical settings. Results The lifetime prevalence of SPD was 5.4% in the total sample; it did not differ between genders or within Jewish and Arab subsamples. Severity of depression (p Conclusion Lifetime SPD appears to be relatively common in Israeli adults and associated with other mental disorders. Differences in the self-reported medical and psychiatric comorbidities between the Jewish and Arab subsamples suggest the possibility of cross-cultural variation in the correlates of this disorder.
```

### Paper 15/44 — `P-07E5796711`
- **paper_id:** `P-07E5796711`
- **Title:** Emotion regulation and executive functions in adolescents with skin picking disorder
- **Authors:** Kamberoğlu Turan I, Turan S (2023) · **Venue:** Applied neuropsychology. Child
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aim This study aimed to investigate emotion regulation difficulties and executive functions of adolescent outpatients with skin picking disorder (SPD). Method Ninety six adolescents with SPD and ninety healthy controls were included in the study. All patients were diagnosed with SPD as per the diagnostic criteria of DSM-5. A battery of tests were implemented to evaluate emotional regulation strategies (i.e. acceptance,), as well as associations between those strategies and executive functions, and clinical variables (anxiety, depressive symptoms, impulsivity and illness characteristics). Results The SPD group had significantly higher scores in inhibition ( t = 2.982, p = 0.030), emotional control ( t = 2.461, p = 0.016), and planning-organization ( t = 2.139, p = 0.038) Multiple linear regression model explained a considerable amount of variance of executive functions in the patient group (Adjusted R 2 =66.4%). In the patient group, age at illness-onset and the severity of inhibiton were significantly associated with the disruptions in emotional control functions (For age at illness-onset, β = -0.45, t =-3.0, p = 0.012 and for BRIEF Inhibition scores, β = 0.31, t = 2.8, p = 0.008). Conclusion The results of this study suggest that those with SPD have more emotion regulation problems and poorer executive function skills compared to those without SPD. Deficits in emotional control were associated with inhibition process and age-onset of the illness.
```

### Paper 16/44 — `P-599832CD80`
- **paper_id:** `P-599832CD80`
- **Title:** Abnormal brain activation in excoriation (skin-picking) disorder: evidence from an executive planning fMRI study
- **Authors:** Odlaug BL, Hampshire A, Chamberlain SR, Grant JE (2016) · **Venue:** The British journal of psychiatry : the journal of mental science
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `neuroimaging` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Excoriation (skin-picking) disorder (SPD) is a relatively common psychiatric condition whose neurobiological basis is unknown. Aims To probe the function of fronto-striatal circuitry in SPD. Method Eighteen participants with SPD and 15 matched healthy controls undertook an executive planning task (Tower of London) during functional magnetic resonance imaging (fMRI). Activation during planning was compared between groups using region of interest and whole-brain permutation cluster approaches. Results The SPD group exhibited significant functional underactivation in a cluster encompassing bilateral dorsal striatum (maximal in right caudate), bilateral anterior cingulate and right medial frontal regions. These abnormalities were, for the most part, outside the dorsal planning network typically activated by executive planning tasks. Conclusions Abnormalities of neural regions involved in habit formation, action monitoring and inhibition appear involved in the pathophysiology of SPD. Implications exist for understanding the basis of excessive grooming and the relationship of SPD with putative obsessive-compulsive spectrum disorders.
```

### Paper 17/44 — `P-EB25B32E88`
- **paper_id:** `P-EB25B32E88`
- **Title:** Improvement in Excoriation (Skin-Picking) with use of Risperidone in a Patient with Developmental Disability
- **Authors:** Roi C, Bazzano A (2017) · **Venue:** Pediatric reports
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractPatients with Autism Spectrum Disorder present with a heterogeneous mix of features beyond the core symptoms of the disorder. These features can be emotional, cognitive or behavioral. Behavioral symptoms often include self-injury, and this may take the form of repetitive skin-picking. The prevalence of skin-picking disorder in Autism is unknown. Skin-picking may lead to significant medical and psychosocial complications. Recent data suggest that behavioral interventions may be more effective than medications at reducing skin-picking in neurotypical patients. In this case, an 11-year-old male with intellectual disability and autistic spectrum disorder, with self-injurious skin-picking, was treated with risperidone with complete resolution of skin-picking symptoms. risperidone has been approved for irritability and aggression in Autistic spectrum disorder, and may be a valuable treatment option for skin-picking in pediatric patients with developmental disabilities.Key words: risperidone, skin-picking, excoriation, intellectual disability, autism

INTRODUCTION:
Autism spectrum disorder (DSM-5) is a condition defined by significant deficits in social communication and interaction as well as restrictive or repetitive behaviors and activities.1 In addition to these core features, individuals with Autism may demonstrate self-injurious behaviors including head banging, biting, and skin-picking, also known as excoriation. The incidence of skin-picking in Autism is not reported. This behavior can present as an independent diagnosis (Excoriation (skin-picking) Disorder) or as comorbid with many other psychiatric conditions. Excoriation (skin-picking) Disorder is currently categorized under the Obsessive compulsive and Related Disorders (DSM-5).1 Excoriation may be common and presents along a continuum from mild to severe.2 Excoriation (skin-picking) Disorder has a prevalence of 1-5% and can present at any age.2 Compulsive skin-picking can be defined as repetitive, or ritualistic behavior, occurring regularly during the day for a sustained period leading to damage of the skin or its appendages by pulling, scratching, lancing, digging, or gouging of one’s own body.3,4 Negative consequences associated with excoriation include social shame, embarrassment, guilt and potential for serious infection.2,3 Skin-picking is often conceptualized as a compulsive behavior and may serve as a method of reducing anxiety or self-soothing, potentially as the result of elevated arousal induced by contextual events in the absence of adaptive coping behaviour.5 Triggers vary greatly, and may include: stress, anxiety, interruption of routine, boredom, perceived skin blemishes, feeling tired or angry, emotion regulation deficits and emotional reactivity.2 Prevalence of skin-picking is commonly higher in individuals with developmental disabilities and, despite the disproportionate prevalence in this population, knowledge about effective treatment approaches is sparse3. Most studies to date have indicated that behavioral interventions are more efficacious that pharmacologic interventions,3,6,7 however, little, if any, of this data comes from populations with developmental disabilities. Medications that have been studied for treatment of skin-picking include: selective serotonin reuptake inhibitors (SSRIs), lamotragine, the tricyclic antidepressants doxepin and clomipramine, naltrexone, pimozide and olanzapine; these medications have demonstrated mixed or inconclusive efficacy.8 Additionally, N-acteylcysteine has demonstrated some preliminary success in reducing irritability and improve skin-picking in Autism.9In the case described herein, an 11-year-old male with intellectual disability and autistic spectrum disorder, exhibiting repetitive skin-picking behavior, was treated with risperidone – a second generation, or atypical, neuroleptic. risperidone interacts at many receptor sites including: Alpha-1, Alpha-2, D2, D3, H1, and 5HT2A. risperidone’s activities as a D2 receptor antagonist and 5HT2A receptor agonist are recognized as the drug’s most important interactions, contributing to antipsychotic and antidepressant activity, respectively.10
```

### Paper 18/44 — `P-8902320AB5`
- **paper_id:** `P-8902320AB5`
- **Title:** Prevalence and heritability of skin picking in an adult community sample: a twin study
- **Authors:** Monzani B, Rijsdijk F, Cherkas L, Harris J et al. (2012) · **Venue:** American journal of medical genetics. Part B, Neuropsychiatric genetics : the official publication of the International Society of Psychiatric Genetics
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `epidemiological_cohort` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Skin-picking disorder (SPD) is a disabling psychiatric condition that can lead to skin damage and other medical complications. Epidemiological data is scarce and its causes are unknown. The present study examined the prevalence and heritability of skin-picking symptoms in a large sample of twins. A total of 2,518 twins completed a valid and reliable self-report measure of skin-picking behavior. The prevalence of clinically significant skin picking was established using empirically derived cut-offs. Twin modeling methods were employed to decompose the variance in the liability to skin picking into additive genetic and shared and non-shared environmental factors. A total of 1.2% of twins scored above the cut-off, indicative of clinically significant skin picking. All these participants were women. Univariate model-fitting analyses (female twins only, N = 2,191) showed that genetic factors accounted for approximately 40% (95% CI 19-58%) of the variance in skin picking, with non-shared environmental factors and measurement error accounting for the remaining variance (60% [95% CI 42-81%]). Shared environmental factors were negligible. It is concluded that pathological skin picking is relatively prevalent problem, particularly among women, and that it tends to run in families primarily due to genetic factors. Non-shared environmental factors are also likely to play an important role in its etiology.
```

### Paper 19/44 — `P-58B2A35EF9`
- **paper_id:** `P-58B2A35EF9`
- **Title:** Prevalence and gender distribution of excoriation (skin-picking) disorder: A systematic review and meta-analysis
- **Authors:** Farhat LC, Reid M, Bloch MH, Olfson E (2023) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Excoriation Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Epidemiological studies of excoriation disorder have reported different prevalence estimates for this condition, limiting our understanding of its public health impact. We performed a systematic review and meta-analysis to collate epidemiological studies of excoriation disorder. We aimed to estimate the pooled prevalence and the female-to-male ratio of excoriation disorder in the general population. We searched Embase, PsycInfo, and PubMed up to May 2020 and updated the PubMed search in October 2021. Studies which reported the frequency of excoriation disorder in a sample from the general population were included in our meta-analyses. We made no restrictions regarding the definition or assessment of excoriation disorder. Data were pooled through random-effects meta-analyses. Of the 677 records identified through database searches, 19 studies involving 38,038 participants met our inclusion criteria. Meta-analyses demonstrated that excoriation disorder has an overall prevalence of 3.45% (95% CI 2.55, 4.65%) and impacts women more than men (female-to-male OR = 1.45; 95% CI 1.15, 1.81, p = 0.001). These findings underscore the public health impact of excoriation disorder, which will hopefully motivate future research focused on advancing our understanding and management of this condition.
```

### Paper 20/44 — `P-458C861EC4`
- **paper_id:** `P-458C861EC4`
- **Title:** Drug Treatment of Trichotillomania (Hair-Pulling Disorder), Excoriation (Skin-picking) Disorder, and Nail-biting (Onychophagia)
- **Authors:** Sani G, Gualtieri I, Paolini M, Bonanni L et al. (2019) · **Venue:** Current neuropharmacology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Excoriation Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 33 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundTrichotillomania (TTM), excoriation (or skin-picking) disorder and some severe forms of onychophagia are classified under obsessive-compulsive and related disorders. There are different interacting neurotransmitter systems involved in the pathophysiology of impulse-control disorders, implicating noradrenaline, serotonin, dopamine, opioid peptides and glutamate, hence investigators focused on drugs able to act on these transmitters. Our aim was to critically review the efficacy of the drugs employed in impulse-control disorders.MethodsWe searched for controlled drug trials to treat TTM, excoriation, and/or nail-biting six databases (PubMed, Cochrane, Scopus, CINAHL, PsycINFO/PsycARTICLES, and Web of Science), using the search strategy: (trichotillomania OR “excoriation disorder” OR “face picking” OR “skin picking” OR “hair pulling” OR onychophagia OR “nail-biting”) AND drug treatment on 12 March 2018 for all databases. We followed in our method of identifying relevant literature the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) statement.ResultsSSRIs and clomipramine are considered first-line in TTM. In addition, family members of TTM patients are often affected by obsessive-compulsive spectrum disorders. Other drugs used in the treatment of TTM are lamotrigine, olanzapine, N-Acetylcysteine, inositol, and naltrexone.ConclusionThe treatment of TTM, excoriation disorder and nail-biting is still rather disappointing. Conjectures made from preclinical studies and the relative pathophysiological hypotheses found poor confirmations at a clinical level. There is a need for further studies and the integration of pharmacological and psychotherapeutic. Our results point to the need of integrating personalised medicine principles in the treatment of these patients.

INTRODUCTION:
1INTRODUCTIONTrichotillomania (also known as a hair-pulling disorder, TTM), excoriation (or skin-picking) disorder and some severe forms of onychophagia (nail-biting) are classified under obsessive-compulsive and related disorders in the American Psychiatric Association’s (APA)-DSM-5 [1]. The APA DSM-5 Task Force decided to pull-out obsessive-compulsive disorder (OCD) from the chapter on anxiety disorders and to create a brand new chapter, obsessive-compulsive and related disorders, flanking it by other disorders that could be related to one another in terms of diagnostic validators and clinical affinity. Thus, they pooled out hoarding disorder from OCD and put it as a self-standing disorder, created substance-/medication-induced obsessive-compulsive and related disorder, and obsessive-compulsive and related disorder due to another medical condition while moving trichotillomania (hair-pulling disorder, TTM) and excoriation (skin-picking) disorder the DSM-IV impulse-control disorders to the OCD spectrum. While onychophagia is currently an ill-defined diagnostic entity, TTM and skin picking disorder have their own diagnostic criteria in the latest version of the manual. However, there are three features that all these three entities share: a) continuous repetition of a specific behaviour (i.e., tearing-off hair in TTM, skin picking in excoriation disorder, and nail-biting in onychophagia; b) repeated attempts to reduce or eliminate the behaviour (recognised as dysfunctional); and c) clinically significant impairment on the psychological, social, and occupational levels. Lip chewing is also considered along this spectrum, but its occurrence is so rare outside from the genetically determined Lesch-Nyhan syndrome, that no randomised clinical trials (RCTs) have dealt with its drug treatment to date. In this review, we will not focus on other Obsessive-Compulsive and Related Disorders (OCD spectrum), like body dysmorphic, hoarding, substance/medication-induced, other specified and unspecified disorders or OCD spectrum disorder due to another medical condition, nor will we deal with impulse control disorder like fire setting (pyromania) or shop-lifting (kleptomania) (both currently grouped under the umbrella term “disruptive, impulse-control, and conduct disorders”). The reason for this exclusion is that all these con
```

### Paper 21/44 — `P-E29FBE2837`
- **paper_id:** `P-E29FBE2837`
- **Title:** The Potential of <i>N</i>-Acetylcysteine for Treatment of Trichotillomania, Excoriation Disorder, Onychophagia, and Onychotillomania: An Updated Literature Review
- **Authors:** Lee DK, Lipner SR (2022) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Excoriation Disorder (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Trichotillomania (TTM), excoriation disorder, onychophagia, and onychotillomania are categorized as body focused repetitive behavior (BFRB) disorders, causing damage to the skin, hair, and/or nails with clinically significant psychosocial consequences. Currently, there are no standardized treatments for these compulsive, self-induced disorders. Studies on treatment of these disorders using psychotropic drugs (i.e., selective serotonin reuptake inhibitors, tricyclic antidepressants, anticonvulsants) have shown variable efficacy. Recently, there is a growing interest in N -acetylcysteine (NAC) for treating BFRBs. NAC is a glutamate modulator that has shown promise in successfully reducing the compulsive behaviors in BFRB disorders. This article provides an updated review of the literature on the use of NAC in TTM, excoriation disorder, onychophagia, and onychotillomania. Methods Relevant articles were searched in the PubMed/MEDLINE database. Results Twenty-four clinical trials, retrospective cohort studies, and case reports assessing the efficacy of NAC in TTM, excoriation disorder, and onychophagia were included. No studies for onychotillomania were found in our search. Conclusions Although NAC has proven successful for treatment of BFRB disorders, data is derived from few clinical trials and case reports assessing small numbers of patients. Larger studies with longer durations are needed to fully establish the efficacy of NAC in these disorders.
```

### Paper 22/44 — `P-219C793651`
- **paper_id:** `P-219C793651`
- **Title:** Skin picking disorder is associated with other body-focused repetitive behaviors: findings from an internet study
- **Authors:** Snorrason I, Ricketts EJ, Flessner CA, Franklin ME et al. (2012) · **Venue:** Annals of clinical psychiatry : official journal of the American Academy of Clinical Psychiatrists
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background There is a lack of consensus on how to conceptualize skin picking disorder (SPD). It has been proposed that SPD is related to other problematic body-focused repetitive behaviors (BFRBs), such as hair pulling disorder (HPD) and problematic nail biting and cheek biting. Methods We compared rates of BFRBs in online samples of SPD sufferers and college students. We also examined family history of HPD and skin picking problems and correlates of BFRB comorbidity in the SPD sample. Results Prevalence of BFRBs was significantly higher in the SPD sample compared with the college student sample. One-half (50.8%) of the SPD sample had a first-degree relative with problematic skin picking, and 7.9% had a first-degree relative with diagnosed HPD. Finally, correlates of BFRB comorbidity indicated that when multiple habits co-occur in an individual, they tend to involve the same body area. Conclusions These findings are the first to show that SPD and BFRBs other than HPD frequently co-occur. Furthermore, they extend previous work showing that SPD has a family component and suggest that SPD and HPD may run in the same families. Given the recruitment method and the self-report nature of the comorbidity data, replication in clinical samples is needed.
```

### Paper 23/44 — `P-D3135A4999`
- **paper_id:** `P-D3135A4999`
- **Title:** Hair pulling disorder and skin picking disorder have relatively limited associations with negative emotionality: A meta-analytic comparison across obsessive-compulsive and related disorders
- **Authors:** Snorrason I, Kuckertz JM, Swisher VS, Pendo K et al. (2023) · **Venue:** Journal of anxiety disorders
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `meta_analysis` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The obsessive-compulsive and related disorders (OCRD) chapter in DSM-5 includes two relatively distinct groups of disorders: (1) Compulsive disorders [i.e., obsessive-compulsive disorder (OCD), body dysmorphic disorder (BDD), hoarding disorder (HD)] and (2) grooming disorders [i.e., skin picking disorder (SPD) and hair pulling disorder (HPD)]. The two groups may relate differently with negative emotionality; however, the literature has produced mixed findings. The current study sought to quantify the concurrent association between negative emotionality and each of the five OCRDs. We conducted systematic reviews of research reporting correlations between (1) negative emotionality (i.e., depression, anxiety, stress, negative affect, and neuroticism) and (2) severity of OCRD symptoms in both clinical and non-clinical adult samples. We used three-level meta-analytic models to estimate the size of the correlations. Negative emotionality had robust positive correlation with symptoms of OCD [k = 156, r = 0.44, 95% CI= 0.43-0.46], BDD [k = 58, r = 0.45, 95% CI= 0.43-48], and HD [k = 67, r = 0.39, 95% CI= 0.36-0.42] but significantly smaller correlation with SPD [k = 31, r = 0.31, 95% CI= 0.27-0.34] and HPD [k = 24, r = 0.28, 95% CI= 0.25-0.32]. Overall, the results indicate that grooming disorders have relatively limited associations with negative emotionality. Implications for classification of OCRDs within the broader taxonomy of psychopathology are discussed.
```

### Paper 24/44 — `P-F47621ED39`
- **paper_id:** `P-F47621ED39`
- **Title:** A systematic review and meta-analysis of psychiatric treatments for excoriation (skin-picking) disorder
- **Authors:** Selles RR, McGuire JF, Small BJ, Storch EA (2016) · **Venue:** General hospital psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Excoriation Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 52 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective While individual trials suggest benefit of interventions for excoriation (skin-picking) disorder (ExD), limited systematic evaluation of treatments, or their collective benefit, exists. Methods The present study examined the current state of treatments for ExD in a systematic review and meta-analysis and explored potential treatment moderators. Twelve trials were identified for review, including five with a control condition. Of these, nine were eligible to be included in the meta-analysis (three with a control). Results A fixed-effects meta-analysis found a large overall treatment effect size (g=1.13), comprised of large effects for behavioral treatments (g=1.19), lamotrigine (g=0.98) and selective serotonin reuptake inhibitors (g=1.09). Clinician-rated measures did not significantly differ from self-rated measures; however, larger effects were observed on self-rated measures of severity, as compared to impairment [Q(1)=4.63, P=.03]. Treatment type, trial length and trial methodological quality were not significant moderators. For controlled trials, the comparative efficacy of treatments for ExD was in the moderate range (g=0.47). Conclusion Findings suggest that treatment for ExD has benefit; however, the meta-analysis did not provide strong evidence to support any specific treatment or to suggest its unique clinical benefit over control conditions. Overall, there is a lack of study on treatments for ExD and additional randomized controlled trials with inclusion of multiple informants in assessment is needed.
```

### Paper 25/44 — `P-F3AD1CDB0A`
- **paper_id:** `P-F3AD1CDB0A`
- **Title:** Patterns of Skin Picking in Skin Picking Disorder: Ecological Momentary Assessment Study
- **Authors:** Gallinat C, Moessner M, Wilhelm M, Keuthen N et al. (2024) · **Venue:** Interactive journal of medical research
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `phenomenology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Skin picking disorder (SPD) is an understudied mental illness that is classified as a body-focused repetitive behavior disorder. Literature suggests that pathological skin picking is strongly integrated into the daily lives of affected individuals and may involve a high degree of variability in terms of episode characteristics, frequency, and intensity. However, existing data on the phenomenology of SPD are limited and typically involve retrospective assessments, which may fail to accurately capture the behavior's variability. Objective This study aimed to investigate skin picking in the daily lives of individuals with SPD by using ecological momentary assessment (EMA). The first aim focused on the description of skin picking patterns (eg, characteristics, intensity, and distribution of episodes and urges), and the second aim explored differences in characteristics and patterns between automatic and focused skin picking. Methods Participants were recruited online and underwent a web-based screening, a diagnostic telephone interview, and a comprehensive online self-report questionnaire before participating in an EMA protocol. The latter included 10 consecutive days with 7 pseudorandom, time-contingent assessments per day between 8 AM and 10 PM. The EMA questionnaire assessed the current skin picking urge, the occurrence of the behavior, and a detailed assessment of the episodes' characteristics (eg, length, intensity, and consciousness) if applicable. Results The final sample consisted of 57 participants, who completed at least 70% of the scheduled assessments (n=54, 94.7% female: mean age 29.3, SD 6.77 years). They completed 3758 EMAs and reported 1467 skin picking episodes. Skin picking occurred frequently (mean 2.57, SD 1.12 episodes per day and person) in relatively short episodes (10-30 min; 10 min: n episodes =642, 43.8%; 20 min: n episodes =312, 21.3%; 30 min: n episodes =217, 14.8%), and it was distributed quite evenly throughout the day and across different days of the week. Focused and automatic episodes were relatively balanced across all reported episodes (focused: n episodes =806, 54.9%) and over the course of the day. The analyses showed statistically significant differences between self-reported triggers for the different styles. Visual or tactile cues and the desire to pick the skin were more important for the focused style (visual or tactile cues: mean focused style [M f ]=4.01, SD 0.69 vs mean automatic style [M a ]=3.47, SD 0.99; P f =2.61, SD 1.06 vs M a =1.94, SD 1.03; P f =1.69, SD 0.89 vs M a =1.84, SD 0.89; P=.03; SMD=-0.31; concentration problems: M f =2.06, SD 0.87 vs M a =2.31, SD 1.06; P=.006; SMD=-0.41). Conclusions These results contribute to an enhanced understanding of the phenomenology of SPD using a more rigorous assessment methodology. Our findings underscore that picking can impact affected persons multiple times throughout their daily lives. Trial registration German Clinical Trials Register DRKS00025168; https://tinyurl.com/mr35pdwh.
```

### Paper 26/44 — `P-AF169A736B`
- **paper_id:** `P-AF169A736B`
- **Title:** Repetitive Transcranial Magnetic Stimulation in the Treatment of Skin Picking Disorder: An Exploratory Trial
- **Authors:** Aydin EP, Kenar JG, Altunay İK, Kaymak D et al. (2020) · **Venue:** The journal of ECT
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives Skin picking disorder (SPD) falls into the category of "obsessive-compulsive disorder and related disorders" in the Diagnostic and Statistical Manual of Mental Disorders (Fifth Edition). Repetitive transcranial magnetic stimulation (rTMS) treatment has been reported to be a promising therapy in obsessive-compulsive disorder-related disorders. The purpose of this study was to demonstrate the efficacy of rTMS treatment in patients with SPD. Methods Fifteen patients with SPD were assigned to receive 3 weeks' treatment with either active (n = 8) or sham rTMS targeting the pre-supplementary motor area. Patients were evaluated using the Beck Depression Inventory, Beck Anxiety Inventory, Skin Picking Impact Scale, and the Yale-Brown Obsessive Compulsive Scale Modified for Neurotic Excoriation. Response to treatment was defined as a ≥35% decrease on Yale-Brown Obsessive Compulsive Scale modified for Neurotic Excoriation. Results Treatment response was achieved in 62.5% of patients (5/8) in the active group and 33.3% of patients (2/6) in the sham group. However, there were no significant differences between the groups in terms of primary and secondary outcomes. Conclusions In this exploratory study, active rTMS could not be demonstrated to be superior over sham in treatment of SPD. The results of this study indicate the need for further rTMS studies to be conducted with larger sample sizes and subtypes of SPD.
```

### Paper 27/44 — `P-8BC2500275`
- **paper_id:** `P-8BC2500275`
- **Title:** Pediatric skin picking disorder: A review of management
- **Authors:** Nemeh MN, Hogeling M (2022) · **Venue:** Pediatric dermatology
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Skin picking disorder (SPD) commonly presents in childhood; often, families will first turn to dermatologists for evaluation. It is imperative that dermatologists accurately diagnose and treat the disorder as children are vulnerable to face significant negative psychosocial impacts. This article reviews the limited literature on the management of SPD in pediatric patients to better prepare dermatologists for educating families and recommending treatment options. We discuss studies evaluating behavioral and pharmacologic therapies, as well as emerging skin barrier treatments.
```

### Paper 28/44 — `P-C8580B05BC`
- **paper_id:** `P-C8580B05BC`
- **Title:** The genetics of trichotillomania and excoriation disorder: A systematic review
- **Authors:** Reid M, Lin A, Farhat LC, Fernandez TV et al. (2024) · **Venue:** Comprehensive psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with trichotillomania)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Trichotillomania (TTM) and excoriation disorder (ED) are impairing obsessive-compulsive related disorders that are common in the general population and for which there are no clear first-line medications, highlighting the need to better understand the underlying biology of these disorders to inform treatments. Given the importance of genetics in obsessive-compulsive disorder (OCD), evaluating genetic factors underlying TTM and ED may advance knowledge about the pathophysiology of these body-focused repetitive behaviors. Aim In this systematic review, we summarize the available evidence on the genetics of TTM and ED and highlight gaps in the field warranting further research. Method We systematically searched Embase, PsycInfo, PubMed, Medline, Scopus, and Web of Science for original studies in genetic epidemiology (family or twin studies) and molecular genetics (candidate gene and genome-wide) published up to June 2023. Results Of the 3536 records identified, 109 studies were included in this review. These studies indicated that genetic factors play an important role in the development of TTM and ED, some of which may be shared across the OCD spectrum, but there are no known high-confidence specific genetic risk factors for either TTM or ED. Conclusions Our review underscores the need for additional genome-wide research conducted on the genetics of TTM and ED, for instance, genome-wide association and whole-genome/whole-exome DNA sequencing studies. Recent advances in genomics have led to the discovery of risk genes in several psychiatric disorders, including related conditions such as OCD, but to date, TTM and ED have remained understudied.
```

### Paper 29/44 — `P-B338B47244`
- **paper_id:** `P-B338B47244`
- **Title:** Skin picking disorder: prevalence, correlates, and associations with quality of life in a large sample
- **Authors:** Machado MO, Köhler CA, Stubbs B, Nunes-Neto PR et al. (2018) · **Venue:** CNS spectrums
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Evidence suggests that skin picking disorder (SPD) could be a prevalent condition associated with comorbidity and psychosocial dysfunction. However, just a few studies have assessed the prevalence and correlates of SPD in samples from low- and middle-income countries. In addition, the impact of SPD on quality of life (QoL) dimension after multivariable adjustment to potential confounders remains unclear. Methods Data were obtained from a Brazilian anonymous Web-based research platform. Participants provided sociodemographic data and completed the modified Skin Picking-Stanford questionnaire, the Hypomania Checklist (HCL-32), the Patient Health Questionnaire-9 (PHQ-9), the Fagerström Test for Nicotine Dependence, Alcohol Use Disorder Identification Test (AUDIT), Symptom Checklist-90-Revised inventory (SCL-90R), early trauma inventory self report-short form, and the World Health Organization quality of life abbreviated scale (WHOQOL-Bref). Associations were adjusted to potential confounders through multivariable models. Results For our survey, 7639 participants took part (71.3% females; age: 27.2±7.9 years). The prevalence of SPD was 3.4% (95% CI: 3.0-3.8%), with a female preponderance (P Conclusions In this large sample, SPD was a prevalent condition associated with co-occurring depression, nicotine, and alcohol dependence. In addition, SPD was independently associated with impaired physical and psychological QoL. Public health efforts toward the early recognition and treatment of SPD are warranted.
```

### Paper 30/44 — `P-2C01E89FCE`
- **paper_id:** `P-2C01E89FCE`
- **Title:** Systematic Review of Pharmacological and Behavioral Treatments for Skin Picking Disorder
- **Authors:** Schumer MC, Bartley CA, Bloch MH (2016) · **Venue:** Journal of clinical psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Excoriation Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 48 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Skin Picking Disorder (SPD) is a newly recognized psychiatric disorder in DSM-5. A systematic review was conducted to assess the efficacy of pharmacological and behavioral interventions for SPD. Electronic databases were searched for randomized controlled trials (RCTs) or uncontrolled trials involving at least 10 subjects that examined the efficacy of pharmacological and behavioral interventions for SPD. We examined the improvement associated with interventions compared to inactive control conditions in RCTs and improvement over time in uncontrolled trials and within the treatment arms of RCTs. We stratified studies based on intervention type. Meta-analysis included 11 studies. All interventions (including inactive control conditions) demonstrated significant improvement over the course of short-term clinical trials in SPD. Only behavioral treatments demonstrated significant benefits compared to inactive control conditions. There was no evidence from RCTs that pharmacotherapy with selective serotonin reuptake inhibitors or lamotrigine were more effective at treating SPD than placebo. Our meta-analysis suggests that SPD subjects show significant improvement during short-term trials, regardless of the efficacy of the underlying intervention. This finding suggests that uncontrolled trials are of particularly limited utility for assessing efficacy of treatments in SPD. Future research should concentrate on developing larger placebo-controlled RCTs to examine efficacy of novel pharmacological agents. Additionally, research should focus on improving accessibility of behavioral treatments with demonstrated efficacy for SPD.

INTRODUCTION:
Skin picking disorder (SPD) is a newly recognized Obsessive-Compulsive Spectrum Disorder in the Diagnostic and Statistical Manual of Mental Disorders (DSM-5) and has an estimated lifetime prevalence of 1.4% or higher (1).It was previously described as dermatillomania, skin picking, skin excoriation or psychogenic excoriation. People afflicted by SPD can experience recurrent and repetitive skin picking that can eventually lead to tissue damage, scarring, and skin lesions. Individuals with SPD often spend hours a day picking their skin, causing significant impairment in their social life, work life and self-esteem and leading to an avoidance of activities that expose picked regions (2). SPD is similar to trichotillomania (TTM; hair-pulling disorder), in that it can shift over time from an automatic, trance-like state of picking to a more aware, focused state of picking, incorporating the use of tweezers, pins, etc., often leading to self-injurious behavior (3). SPD, like TTM, is often triggered by stress, anxiety, and boredom, as well as physical sensations (e.g. the feeling of unevenness on the skin) (4). People with SPD are often too ashamed to seek help or come forward about their condition because of social embarrassment and the stigma associated with their condition, feeling that it is a “bad habit,” or untreatable (5).The Skin Picking Impact Project, an Internet survey involving 760 affected adults, represents the largest descriptive study on SPD (6). This study revealed that less than 20% of SPD patients felt that the clinician they were seeing knew “much” about SPD (6) . Only 15% of SPD respondents felt they were “very much” or “much” improved by the treatment they received for SPD (6). Medication management was the most common intervention utilized by SPD patients (35%) and psychiatrists were the health professional most commonly visited by SPD patients (56%) (6).A previous systematic review has been recently published in SPD. This meta-analysis demonstrated significant improvement resulting from both pharmacological and behavioral interventions and concluded that psychological and pharmacological interventions seemed to be comparable for SPD (7). However, this systematic review contained several unusual methodological decisions that may have affected the conclusions of the systematic review. Particular limitations associated with the meta-analysis included (1) not comparing active interventions to inactive controls when possible; (2) including case-report studies that have an e
```

### Paper 31/44 — `P-E10B94F19F`
- **paper_id:** `P-E10B94F19F`
- **Title:** The Relationship Between Chronic Pruritus, Attention-Deficit/Hyperactivity Disorder, and Skin Picking-A Case Series and Narrative Review
- **Authors:** Loos E, Sekar S, Rosin C, Navarini AA et al. (2025) · **Venue:** Journal of clinical medicine
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with attention-deficit/hyperactivity disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `philosophical_conceptual` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Chronic pruritus (CP), attention-deficit/hyperactivity disorder (ADHD), and skin picking disorder (SPD) are medical conditions that involve both somatic and psychosocial dimensions, posing unique challenges in clinical management. While CP and SPD are often observed together, the link between ADHD and these conditions is less recognized. This conceptual work describes three women who suffered from a complex interplay of CP, ADHD, and SPD treated at our specialized bi-disciplinary psychodermatological pruritus clinic. Based on our clinical observation and a narrative review of the literature, we assume a bidirectional, triangular relationship between CP, ADHD, and SPD. To support this assumption, we propose two hypotheses: (1) a neurodevelopmental hypothesis, emphasizing that an underlying neurodevelopmental disorder, in this case, ADHD, might present with symptoms like dysfunction of sensory processing, impulsivity, and attention deficits as shared features that reinforce CP and SPD, and (2) a neuroinflammatory hypothesis, suggesting that similar neuroinflammatory signatures promote the co-occurrence of CP, ADHD, and SPD. In addition, we provide specific suggestions derived from our clinical experience on how to manage patients with this complex combination of conditions. Elucidating the interplay between CP, ADHD, and SPD might help develop personalized treatment strategies and improve outcomes.
```

### Paper 32/44 — `P-5936DC220E`
- **paper_id:** `P-5936DC220E`
- **Title:** The problem with picking: Permittance, escape and shame in problematic skin picking
- **Authors:** Anderson S, Clarke V, Thomas Z (2023) · **Venue:** Psychology and psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVES: Problematic skin picking (SP) is a poorly understood experience characterised by a drive to pick the skin and related psychosocial impact. In the DSM-5, problematic SP is classified as 'excoriation (skin picking) disorder'. The aim of this article is to present a rare qualitative perspective on the lived experience of problematic SP, prioritising participants' voices and sense-making. DESIGN: An in-depth qualitative study of individuals who self-identified as picking their skin problematically and experienced related distress. METHODS: Seventeen UK-based participants were recruited online and interviewed about their SP. Participants were given choice of interview modality, including instant messenger platforms, telephone, email and Skype, to maximise comfort and improve the accessibility of the study. Transcripts were analysed using thematic analysis. RESULTS: Three themes offering novel insight into the phenomenology of participants' SP are highlighted and explored: (1) how cognitions and circumstances drove and permitted SP, (2) how participants 'zoned out' while SP and the escape or relief that this attentional experience offered and (3) participants' feelings of shame and distress in how they felt their SP may appear to others. CONCLUSIONS: This study contributes in-depth and novel ideas to the understanding of SP phenomenology and identifies how environmental factors, cognitions, contextual distress and shame may be considerations in therapeutic intervention. It presents the complexity of SP sense-making and demonstrates the need for individual formulation.
```

### Paper 33/44 — `P-3B4C3A2233`
- **paper_id:** `P-3B4C3A2233`
- **Title:** Prevalence of skin picking (excoriation) disorder
- **Authors:** Grant JE, Chamberlain SR (2020) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 59 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Skin picking (excoriation) disorder is a mental health condition characterized by repetitive picking of one's skin leading to tissue damage as well as functional impairment and/or distress. A convenience sampling of 10,169 adults, aged 18–69 years, representative of the general US population, completed a survey to establish occurrence of skin picking disorder. 213 participants (2.1%) (55.4% female) identified as having current skin picking disorder and 318 (3.1%) (54.1% female) reported lifetime skin picking disorder (i.e. current or past). Those with current skin picking disorder were significantly more likely to be female compared to those who never had skin picking (Likelihood Ratio, LR chi-square = 31.705, p < 0.001). Mental health comorbidities were common with generalized anxiety disorder (63.4%), depression (53.1%), and panic disorder (27.7%) being the most frequently endorsed. This study suggests that skin picking disorder is relatively common in the general population and typically characterized by high rates of comorbidity.

INTRODUCTION:
1IntroductionSkin picking (excoriation) disorder is a psychological condition characterized by the repetitive and compulsive picking of skin, leading to tissue damage (American Psychiatric Association, APA, 2013). Even though discussed in the medical literature for over a century (Grant et al., 2012), skin picking disorder was not officially included as a mental health disorder in the APA's Diagnostic and Statistical Manual until the DSM-5 (2013).To date, no nationwide epidemiological studies of skin picking disorder have been conducted, but there have been several smaller studies of the prevalence of skin picking disorder. The majority of the studies have been conducted in university settings. One recent electronic study examined the self-reported prevalence of past-month skin picking in college students (n = 4335) and found that 5.7% reported a clinical form of skin picking disorder (defined as occurring at least 5 times per day, causing physical damage e.g. skin lesions) and causing significant distress and/or functional impairment (Houghton et al., 2018). Another study, again conducted in students using an online survey, found that of the 1378 students completing the survey, 14% reported skin picking symptoms that indicated probable skin picking disorder (Solley and Turner, 2018). A study of 534 high school and university students in Poland, which used a self-report questionnaire based on the DSM-5, found that 5.43% of the total sample reported feeling significant distress caused by skin picking and 5.8% of the total sample reported functional impairment due to picking (Prochwicz et al., 2016). A study of 2196 Israeli university students used a 13-item self-report survey for skin picking and found that 3.03% reported symptoms consistent with skin picking disorder (Leibovici et al., 2014). Odlaug et al. (2013) surveyed 1916 university students and found a prevalence of 4.2% using questions based on the DSM-5 criteria. A study of 210 medical students (Siddiqui et al., 2012) found a probable prevalence rate of SPD of 9.0% (using criteria that a student must be involved in picking 5 times or more per day for 4 weeks or longer). A study of 439 students (again using a threshold of picking 5 times or more per day for 4 weeks or longer), found that 2.7% reported symptoms consistent with skin picking disorder (Teng et al., 2002). In a study of 245 university students in Turkey, 2.04% met criteria for skin picking on a self-report survey using criteria that mirrored the later DSM-5 criteria (Calikusu et al., 2012). In 2002, Bohne and colleagues studied 133 German students and reported a prevalence of 4.6% (skin picking defined as recurrent picking with significant impairment). To summarize, studies of university students have ranged in size from 245 to 4335, and have reported current prevalence rates ranging from 2.04% to 14%. It is unclear, however, whether these findings would generalize to the community at large.A far smaller number of studies have been conducted in the community. In one study of 354 people randomly selected in public places, 63% of respondents engaged in
```

### Paper 34/44 — `P-0D405ABAA7`
- **paper_id:** `P-0D405ABAA7`
- **Title:** The Role of the Cerebellum in Skin-Picking Disorder
- **Authors:** Wabnegger A, Schienle A (2019) · **Venue:** Cerebellum (London, England)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `neuroimaging` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Previous research indicated that the cerebellum is involved in psychopathologies with body-focused repetitive behaviors. The present study investigated whether patients with a diagnosis of skin-picking disorder (SPD) also show altered cerebellar structure and function. Structural as well as functional MRI data from 30 SPD patients and 31 controls were analyzed. The fMRI approach compared cerebellar activity and connectivity between the two groups during scratching and caressing of a small skin area on the arm. Relative to controls, SPD patients were characterized by reduced gray matter volumes in the left cerebellar lobules V and VI. During picking (relative to caressing), SPD patients displayed increased activation of the left crus I, which showed enhanced coupling with the left ventrolateral prefrontal cortex (VLPFC). This study provides the first evidence that SPD patients display structural as well as functional abnormalities in specific subregions of the cerebellum related to motor (V) and affective-cognitive functions (VI, crus I). The SPD-related altered cerebellar connectivity with an area implicated in affect control (VLPFC) fits nicely to the model of pathological skin picking as a maladaptive emotion regulation strategy.
```

### Paper 35/44 — `P-B241FC0675`
- **paper_id:** `P-B241FC0675`
- **Title:** Posttraumatic stress disorder (PTSD) and the dermatology patient
- **Authors:** Gupta MA, Jarosz P, Gupta AK (2017) · **Venue:** Clinics in dermatology
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (ptsd) with secondary mention)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dermatologic symptoms can be associated with posttraumatic stress disorder (PTSD) in several situations: (1) as features of some core PTSD symptoms, such as intrusion symptoms manifesting as cutaneous sensory flashbacks, as autonomic arousal manifesting as night sweats and idiopathic urticaria, and as dissociation manifesting as numbness and dermatitis artefacta; (2) the cutaneous psychosomatic effects of emotional and physical neglect and sexual abuse (eg, infantile eczema, cutaneous self-injury, and body-focused repetitive behaviors such as trichotillomania and skin picking disorder) and eating disorders, which can have dermatologic effects; (3) the direct effect of physical or sexual abuse or catastrophic life events (eg, earthquakes) on the skin; and (4) as a result of significant alterations in hypothalamic-pituitary-adrenal and sympatho-adrenal medullary axes, which can affect neuroendocrine and immune functions, and can lead to exacerbations of stress-reactive inflammatory dermatoses such as psoriasis, chronic urticaria, and atopic dermatitis. Elevated levels of inflammatory biomarkers and impaired epidermal barrier function have been reported in situations involving sustained psychologic stress and sleep deprivation. Some PTSD patients show hypothalamic-pituitary-adrenal axis hyporesponsiveness and higher circulating T lymphocytes, which can exacerbate immune-mediated dermatologic disorders. PTSD should be considered an underlying factor in the chronic, recurrent, or treatment-resistant stress-reactive dermatoses and in patients with self-induced dermatoses.
```

### Paper 36/44 — `P-6D3836E1EC`
- **paper_id:** `P-6D3836E1EC`
- **Title:** Epidemiology and Comorbidities of Excoriation Disorder: A Retrospective Case-Control Study
- **Authors:** Kwon C, Sutaria N, Khanna R, Almazan E et al. (2020) · **Venue:** Journal of clinical medicine
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Excoriation disorder is a psychocutaneous disorder characterized by repetitive skin-picking and associated with significant morbidity. Currently, epidemiological data in patients with excoriation disorder are lacking so we sought to characterize common patient demographics and comorbidities. We conducted a retrospective case-control study comparing 250 patients with excoriation disorder with 250 age-, race- and sex-matched controls identified between 2007 and 2019 at a single tertiary care center. We found that the majority of excoriation disorder patients were female (76%), Caucasian (82%) and unmarried (62%), with a mean age of 49 years. Compared to the matched controls, patients with excoriation disorder had increased odds of several psychiatric illnesses, including obsessive compulsive disorder (odds ratio (OR) 28.48, 95% confidence interval (CI): 1.68, 481.75), substance use disorder (OR 24.33, 95% CI: 5.81, 101.77), post-traumatic stress disorder (OR 8.23, 95% CI: 2.24, 129.40), depression (OR 8.19, 95% CI: 4.86, 13.80), bipolar disorder (OR 7.55, 95% CI: 2.22, 25.65), attention-deficit/hyperactivity disorder (OR 5.63, 95% CI: 1.62, 19.57), and anxiety (OR 5.01, 95% CI: 2.92, 8.62). Only a minority (42%) of patients were given psychiatry referrals and of those referred, a majority (64%) did not follow-up with psychiatry. The outcomes were also generally unfavorable as only 21% of patients experienced a resolution or improvement in their symptoms. This highlights the need for a multidisciplinary approach to manage patients with excoriation disorder, involving both dermatologists and psychiatrists.
```

### Paper 37/44 — `P-5AC5E920E0`
- **paper_id:** `P-5AC5E920E0`
- **Title:** Structural neuroimaging of skin-picking disorder
- **Authors:** Schienle A, Wabnegger A (2024) · **Venue:** Progress in neuro-psychopharmacology & biological psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Skin-picking disorder (SPD) is conceptualized as an obsessive-compulsive and related disorder (OCRD). Patients with SPD excessively manipulate their skin, which leads to skin lesions, psychological distress, and functional impairment. The neuroanatomical facets of this disorder are still poorly understood. Methods A total of 220 participants (123 patients with a primary diagnosis of SPD and 97 healthy controls; mean age = 30 years, 80% female) were recruited for a voxel-based morphometry (VBM) study. VBM data were compared between patients and controls, and between three SPD subgroups, each characterized by a distinct age of symptom onset (before puberty, during puberty, adulthood). Results Relative to the healthy comparison group, patients with SPD had significantly less grey matter volume (GMV) in regions of interest (ROIs: insula, orbitofrontal cortex, pallidum, cerebellum, supramarginal gyrus) and in the frontal pole and occipital regions (whole-brain findings). Early onset of symptoms (before puberty) was associated with elevated levels of focused skin-picking, in addition to less GMV in specific ROIs (insula, orbitofrontal cortex) as well as in paracingulate/ superior temporal regions (whole-brain findings). Conclusions SPD-related reductions in GMV were identified in brain regions involved in interoception, emotion regulation, and motor control. This partially aligns with findings for OCD. The detection of different age-of-onset groups based on clinical as well as morphometric data points to the heterogeneity of the disorder and warrants further investigation.
```

### Paper 38/44 — `P-9ACA0F51E7`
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

### Paper 39/44 — `P-58FD8D165A`
- **paper_id:** `P-58FD8D165A`
- **Title:** [A Self-Report Instrument for the Assessment of Dermatillomania: Reliability and Validity of the German Skin Picking Scale-Revised]
- **Authors:** Gallinat C, Keuthen NJ, Backenstrass M (2016) · **Venue:** Psychotherapie, Psychosomatik, medizinische Psychologie
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Excoriation Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
At least since the introduction of the official diagnosis Excoriation (Skin-Picking) Disorder in the DSM-5 [1], dermatillomania is an important and growing field of research. Despite the high importance currently a huge lack of German assessment instruments exists. Aim of the present study was the examination of the psychometric properties of the German translation of the Skin Picking Scale-Revised [2]. For this purpose an open online study has been conducted. The analysis of N=2 065 data sets indicated a high internal consistency with Cronbachs Alpha being 0.93. Furthermore positive associations with the 3 problem areas psychological impairment, general physical condition, social problems as well as with reduced competence skills, general life satisfaction and social support indicate a good constructvalidity. Another sign for validity is a significant effect in terms of gender: As expected women showed higher skin picking scores than men. Overall the results of the present study suggest that the German version of the SPS-R can be seen as a reliable and valid instrument for the assessment of dermatillomania.
```

### Paper 40/44 — `P-A2BDB52559`
- **paper_id:** `P-A2BDB52559`
- **Title:** Emotion regulation deficits in skin picking (excoriation) disorder: A systematic review
- **Authors:** Barber KE, Fitzgerald JM (2025) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Excoriation Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Skin picking disorder (SPD) is a psychiatric condition characterized by repetitive skin picking that results in skin damage, emotional distress, and functional impairment. Emotion regulation is theorized to play a key role in the development and persistence of SPD, yet no prior review has synthesized findings on this relationship. This systematic review evaluates research on emotion regulation in SPD, specifically examining (1) differences in emotion regulation between individuals with SPD and healthy controls, (2) associations between emotion regulation and SPD symptom severity, and (3) links between emotion regulation and picking styles (focused and automatic). Following PRISMA guidelines, a systematic search of PsycINFO, PubMed, and Embase identified 19 studies that met inclusion criteria. Findings indicate that individuals with SPD consistently exhibit greater emotion regulation difficulties compared to healthy controls. Those with SPD also tend to use certain emotion regulation strategies such as cognitive reappraisal less frequently. Results regarding the relationship between emotion dysregulation and overall SPD symptom severity are mixed. Emotion dysregulation is more strongly associated with focused picking (intentional, affect-driven) than with automatic (occurring outside of immediate awareness). These findings underscore the importance of emotion regulation in SPD and suggest that targeting emotion regulation may be beneficial in therapeutic interventions for SPD.
```

### Paper 41/44 — `P-90B5183D64`
- **paper_id:** `P-90B5183D64`
- **Title:** A structural MRI study of excoriation (skin-picking) disorder and its relationship to clinical severity
- **Authors:** Harries MD, Chamberlain SR, Redden SA, Odlaug BL et al. (2017) · **Venue:** Psychiatry research. Neuroimaging
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Excoriation (skin-picking) disorder (SPD) shares symptomology with other obsessive-compulsive and related disorders. Few studies, however, have examined the neurological profile of patients with SPD. This study examined differences in cortical thickness and basal ganglia structural volumes between 20 individuals with SPD and 16 healthy controls using magnetic resonance imaging (MRI). There were no significant differences in demographic variables (age, gender, education and race) between groups. All subjects completed a structural MRI scan and completed a battery of clinical assessments focusing on SPD symptom severity, depression and anxiety symptoms, and quality of life. No statistically significant differences in basal ganglia (caudate, putamen, and nucleus accumbens) structural volumes were found between groups. In individuals with SPD, increasing impulsiveness correlated positively with increased cortical thickness in the left insula, and skin picking severity correlated negatively with cortical thickness in the left supramarginal gyrus and a region encompassing the right inferior parietal, right temporal and right supramarginal gyrus. This study suggests similarities and differences exist in symptomology between SPD and the other obsessive-compulsive and related disorders. Additional neuroimaging research is needed to better delineate the underlying neurobiology of SPD.
```

### Paper 42/44 — `P-003BFD8028`
- **paper_id:** `P-003BFD8028`
- **Title:** Exploring skin picking disorder: aetiology, treatment, and future directions
- **Authors:** Alfahaad H, Aldehri M, Alsaiari SA, Asiri F et al. (2024) · **Venue:** Postepy dermatologii i alergologii
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `neurobiology_genetics` | **Design Hint:** `epidemiological_cohort` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Skin picking disorder (SPD) is a psychiatric condition characterized by repetitive picking of the skin, causing damage to tissue and significant distress. Despite its prevalence and impact, SPD remains understudied and often overlooked in clinical practice. This review thoroughly examines SPD, including its epidemiology, aetiology, clinical presentation, methods of treatment, challenges, and future directions. The review highlights the multifactorial nature of SPD, involving genetic, neurobiological, and psychological factors. Clinical presentation of SPD includes compulsive skin picking behaviours, emotional distress, and impaired social functioning. This review underscores the importance of recognizing and addressing SPD, emphasizing the need for integrated approaches to assessment, treatment, and research. By advancing our understanding of SPD, we can improve outcomes and quality of life for individuals affected by this disorder.
```

### Paper 43/44 — `P-3D7E827B8D`
- **paper_id:** `P-3D7E827B8D`
- **Title:** Newly Developed Skin Picking After Methylphenidate Treatment in Attention Deficit Hyperactivity Disorder: Possible Mechanisms
- **Authors:** Kara T, Akaltun İ (2018) · **Venue:** Clinical neuropharmacology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Excoriation Disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dermatillomania is characterized by excessive and repeated skin picking sufficient to damage cutaneous tissue, but with no underlying dermatological disease. The condition appears as an independent diagnosis in the Obsessive-Compulsive and Related Disorders category in the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition. A psychiatric pathology is generally reported to accompany this symptom. Attention deficit hyperactivity disorder (ADHD) is a potentially lifelong condition involving inattentiveness, hyperactivity, and impulsiveness. Attention deficit hyperactivity disorder is one of the most common childhood psychiatric disorders. Treatment includes medication, psychotherapy, and psychosocial therapies. Psychostimulants constitute the basis of treatment of children with ADHD worldwide. We describe a case of skin picking developing after methylphenidate therapy for ADHD. Possible explanations of methylphenidate and skin picking are reviewed in the light of the current literature.
```

### Paper 44/44 — `P-0EAAF81331`
- **paper_id:** `P-0EAAF81331`
- **Title:** Prevalence and Correlates of Hair Pulling Disorder and Skin Picking Disorder in an Acute Psychiatric Sample
- **Authors:** Snorrason I, Keuthen NJ, Beard C, Björgvinsson T (2023) · **Venue:** The Journal of nervous and mental disease
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Excoriation Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `qualitative` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Abstract Hair pulling disorder (HPD; trichotillomania) and skin picking disorder (SPD; excoriation disorder) are understudied psychiatric disorders. The aim of this study was to examine the prevalence and correlates of HPD and SPD in an acute psychiatric sample. Semistructured interviews and self-report measures were administered to patients in a psychiatric partial hospital (N = 599). The past-month prevalence of HPD and SPD was 2.3% and 9%, respectively. HPD and SPD had highly similar clinical characteristics and a strong co-occurrence. Patients with HPD/SPD were significantly younger than other patients and more likely to be female. Logistic regression controlling for age and sex showed that diagnosis of HPD/SPD was not significantly associated with suicidal ideation, suicidal behaviors, nonsuicidal self-injury, or emotional disorder diagnoses (e.g., borderline personality disorder, major depressive disorder). HPD/SPD status was significantly associated with an increased risk of generalized anxiety disorder. However, patients with HPD/SPD did not differ from other patients on self-report measures of generalized anxiety, depression, and distress intolerance. HPD and SPD are common and frequently co-occurring disorders in psychiatric settings.
```
