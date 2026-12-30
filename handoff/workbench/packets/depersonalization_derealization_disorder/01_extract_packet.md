# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`depersonalization_derealization_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/depersonalization_derealization_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 12 scouted landmarks) across 15 disciplines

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

# TARGET DIAGNOSIS: Depersonalization/Derealization Disorder (`depersonalization_derealization_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `somatic_dissociative` | **Prevalence:** ~1.0–2.0% community
- **DSM-5-TR:** F48.1 | **ICD-11:** 6B66 | **HiTOP:** Internalizing / Dissociative
- **Summary:** Persistent or recurrent experiences of unreality or detachment from one's self or surroundings with intact reality testing; rich interface with phenomenology and philosophy of selfhood.
- **Total Corpus Surveyed:** 194 works | **Core Packet:** 44 works across 15 disciplines
- **Relevance Mix:** comorbidity_interface: 1, core_primary: 43
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Bioethics & Mental Health Law: 1, Clinical Psychology: 4, Cognitive Psychology & Science: 4, Developmental Psychology: 3, Epidemiology: 4, History of Psychiatry: 3, Lived Experience & Mad Studies: 1, Neuroscience: 4, Phenomenology: 7, Philosophy of Psychiatry: 3, Psychiatry & Clinical Medicine: 4, Psychopharmacology: 3, Public Health & Policy: 1, Sociology: 1

Write ONLY the valid JSON array to: `outputs/depersonalization_derealization_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-32A82C8298`
- **paper_id:** `P-32A82C8298`
- **Title:** Depersonalization, Alienation, and Depresentation in Husserl and Beyond
- **Authors:** Istvàn Fazakas (2025) · **Venue:** Husserl Studies
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that Husserl was too optimistic in treating depersonalization as a rupture that leaves underlying transcendental genesis intact. Proposes that temporal experience already contains self-estrangement, so the question becomes how personhood arises despite it.
```

### Paper 2/44 — `P-230A35EC9D`
- **paper_id:** `P-230A35EC9D`
- **Title:** No need for mineness: Depersonalization/Derealization Disorder and mental state types
- **Authors:** Franz Ulrich Knappik (2022) · **Venue:** Phenomenology and the Cognitive Sciences
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Criticises accounts that explain DPD through loss of a global feature such as 'mineness'. Argues that most symptoms are local impairments in the ways particular types of mental state relate to the subject.
```

### Paper 3/44 — `P-58711EC950`
- **paper_id:** `P-58711EC950`
- **Title:** On the role of depersonalization in Merleau-Ponty
- **Authors:** Dylan Trigg (2015) · **Venue:** Phenomenology and the Cognitive Sciences
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that depersonalization is instructive for Merleau-Ponty's account of how the subject is constituted. Considers how far his account corresponds to the medical understanding. Only the abstract was seen.
```

### Paper 4/44 — `P-6D0450F1EE`
- **paper_id:** `P-6D0450F1EE`
- **Title:** Bodily Feeling in Depersonalization: A Phenomenological Account
- **Authors:** Giovanna Colombetti, Matthew Ratcliffe (2012) · **Venue:** Emotion Review
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 76 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that not all bodily feelings take the body as their intentional object and separates noematic, noetic and existential feelings. These distinctions are used to clarify what changes in depersonalisation.
```

### Paper 5/44 — `P-612B63949D`
- **paper_id:** `P-612B63949D`
- **Title:** The Effect of Depersonalization Disorder on Quality of Life, the Case of Turkey: A Phenomenological Study
- **Authors:** Uzun, Sevda (2024) · **Venue:** International Journal of Caring Sciences
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Thirteen snowball-sampled participants in Turkey described hopelessness, social isolation, internalised stigma and difficulty with daily living. The author notes that the small sample limits generalisability.
```

### Paper 6/44 — `P-B9F1116246`
- **paper_id:** `P-B9F1116246`
- **Title:** Depersonalization Disorder, Affective Processing and Predictive Coding
- **Authors:** Philip Gerrans (2018) · **Venue:** Review of Philosophy and Psychology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 63 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that 'mineness' or subjective presence emerges from multilevel interaction between emotional, affective and cognitive processing. Only the abstract was seen.
```

### Paper 7/44 — `P-49F8AAF290`
- **paper_id:** `P-49F8AAF290`
- **Title:** Fictions of depersonalization: inauthentic feeling at the fin-de-siècle
- **Authors:** Josh Powell (2023) · **Venue:** Nineteenth Century Contexts
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Follows the concept from Amiel's journal through Dugas's psychiatric account into late-nineteenth-century fiction. Argues that the concept was tied to anxieties about aestheticism and gender, and that depersonalization can be a source of insight as well as a pathology.
```

### Paper 8/44 — `P-516C60100C`
- **paper_id:** `P-516C60100C`
- **Title:** Prevalence and childhood antecedents of depersonalization syndrome in a UK birth cohort
- **Authors:** William E. Lee, Charlie H.T. Kwok, Elaine Catherine Margaret Hunter, Marcus Richards et al. (2010) · **Venue:** Social Psychiatry and Psychiatric Epidemiology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 86 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Among 3,275 participants at age 36, prevalence was 0.95% (95% CI 0.56-1.34). Teacher-rated anxiety at age 13 was the only independent childhood predictor; no link was found with socioeconomic status or parental death or divorce.
```

### Paper 9/44 — `P-F64E8E8B56`
- **paper_id:** `P-F64E8E8B56`
- **Title:** From Alienation to Fictionality: Writing Depersonalization as High Modernism Turns Late
- **Authors:** Josh Powell (2026) · **Venue:** NOVEL: A Forum on Fiction
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reads Woolf and Beckett alongside Edith Jacobson's work on prisoners. High modernism links depersonalization to alienation from social roles, while late modernism turns to the self as a fictional construct.
```

### Paper 10/44 — `P-C2FDE39161`
- **paper_id:** `P-C2FDE39161`
- **Title:** A case series of 223 patients with depersonalization-derealization syndrome
- **Authors:** Matthias Michal, Julia Adler, Jörg Wiltink, Iris Reiner et al. (2016) · **Venue:** BMC Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 93 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Compared 223 patients with 1,129 depressed outpatients. The syndrome group had earlier onset, longer illness, more unemployment and more inpatient treatment, but fewer reported childhood traumas. Largely self-referred sample.
```

### Paper 11/44 — `P-EA4058682E`
- **paper_id:** `P-EA4058682E`
- **Title:** Phenomenon of Depersonalization: the Term of H.-F. Amiel in the Concepts of L. Dugas and P. Janet
- **Authors:** Pyatnitskiy, Nikolay Yu. (2022) · **Venue:** Psychiatry (Moscow) (Psikhiatriya)
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dates Amiel's first use of the term to 1857, earlier than the 1880 entry cited by Sierra and Berrios. Contrasts Dugas's affective, defensive account with Janet's view of depersonalization as a hallmark of psychasthenia.
```

### Paper 12/44 — `P-88CF467234`
- **paper_id:** `P-88CF467234`
- **Title:** Depersonalization and Intent
- **Authors:** Rix, K, Clarkson, A (1994) · **Venue:** Journal of Forensic Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In an English assault case the defence argued that severe depersonalization prevented specific intent. The prosecution argued that it disturbs the perception of volition, not volition itself; the jury convicted. Read from the NCJRS abstract only.
```

### Paper 13/44 — `P-256B721C01`
- **paper_id:** `P-256B721C01`
- **Title:** Confrontation with others' emotions changes bodily resonance differently in those with low and high levels of depersonalization
- **Authors:** Gillmeister H, Šmate I, Savva D, Li H et al. (2024) · **Venue:** Philosophical transactions of the Royal Society of London. Series B, Biological sciences
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
We present novel research on the cortical dynamics of atypical perceptual and emotional processing in people with symptoms of depersonalization-derealization disorder (DP-DR). We used electroencephalography (EEG)/event-related potentials (ERPs) to delineate the early perceptual mechanisms underlying emotional face recognition and mirror touch in adults with low and high levels of DP-DR symptoms (low-DP and high-DP groups). Face-sensitive visual N170 showed markedly less differentiation for emotional versus neutral face-voice stimuli in the high- than in the low-DP group. This effect was related to self-reported bodily symptoms like disembodiment. Emotional face-voice primes altered mirror touch at somatosensory cortical components P45 and P100 differently in the two groups. In the high-DP group, mirror touch occurred only when seeing touch after being confronted with angry face-voice primes. Mirror touch in the low-DP group, however, was unaffected by preceding emotions. Modulation of mirror touch following angry others was related to symptoms of self-other confusion. Results suggest that others' negative emotions affect somatosensory processes in those with an altered sense of bodily self. Our findings are in line with the idea that disconnecting from one's body and self (core symptom of DP-DR) may be a defence mechanism to protect from the threat of negative feelings, which may be exacerbated through self-other confusion. This article is part of the theme issue 'Sensing and feeling: an integrative approach to sensory processing and emotional experience'.
```

### Paper 14/44 — `P-3714DC5763`
- **paper_id:** `P-3714DC5763`
- **Title:** Diagnostic slippage: Medical uncertainty and engaged patienthood in the case of atypical disorders
- **Authors:** Duran E (2021) · **Venue:** Social science & medicine (1982)
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (4 mentions))
- **Discipline Hint:** `sociology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study explores how patients affected by depersonalization/derealization disorder confront clinical uncertainty by investing in their own diagnosis and prognosis. While depersonalization/derealization has been a legitimate medical category within psychiatric nomenclature for decades, those affected by this condition have traditionally embarked on a diagnostic odyssey. As a rare disorder, clinicians have repeatedly misdiagnosed depersonalization/derealization as a byproduct of illnesses such as anxiety disorder, depression, or schizophrenia. Drawing from in-depth interviews, as well the analysis of videos and online posts, I explore the trajectory through which patients affected by depersonalization/derealization, dissatisfied with traditional diagnostic routes, have transformed the process of diagnostic revelation from a clinical prerogative to a lay accomplishment. This study indicates that a multifaceted process, consisting of a dialectical relation between the material reality of information democratization and a heightening cultural orientation towards engaged patienthood, may shorten diagnostic odysseys for people affected by atypical disorders and undermine physicians' authority to diagnose.
```

### Paper 15/44 — `P-A7E84D4A39`
- **paper_id:** `P-A7E84D4A39`
- **Title:** Cognitive Behavior Therapy for Depersonalization-Derealization Disorder (CBT-f-DDD): a feasibility randomized trial
- **Authors:** Hunter ECM, Ring L, Gafoor R, Morant N et al. (2025) · **Venue:** Pilot and feasibility studies
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Depersonalization-derealization disorder (DDD) is characterized by feelings of "unreality" about the self and/or external world. Cognitive Behavioral Therapy adapted for DDD (CBT-f-DDD) has been effective in published clinical audits. This study aimed to provide feasibility and acceptability data. METHODS: An individually randomized design of CBT-f-DDD versus Treatment as Usual (TAU) was carried out with adult DDD participants from NHS Trusts in London. The CBT-f-DDD group received individual sessions over a 6-month period from CBT therapists. Qualitative interviews were conducted with CBT-f-DDD participants and their clinicians. Eight feasibility objectives were evaluated (recruitment, retention, resources, representativeness, acceptability of study design and intervention, preliminary responses to intervention, and health economics). RESULTS: Thirty participants with DDD were recruited over 13 months. Only 63% completed the final assessment, so retention needs improvement. Resources were acceptable. The sample was comparable to previous studies, although younger, with a shorter duration of DDD and lower mean DDD scores. In a post-study questionnaire, no aspect of the study or treatment was rated unacceptable; however, some areas need improvement. Qualitative interviews with participants and clinicians recorded positive responses to CBT-f-DDD. Those in the CBT arm had a mean decrease of 16.9 points (SD 43.6) on the Cambridge Depersonalization Scale versus a mean decrease of 5.5 points (SD = 25.0) for the TAU arm. Health economics analyses found that CBT-f-DDD saved £153 per person. Participants reported an additional 0.08 Quality-Adjusted Life Years at low cost. CONCLUSIONS: This study suggests that a subsequent RCT for CBT-f-DDD is feasible and represents the first step in the process of establishing evidence-based treatments for DDD. However, refinements to the current design and delivery were indicated for a future fully powered definitive RCT of CBT-f-DDD. TRIAL REGISTRATION: ISRCTN, ISRCTN97686121. Retrospectively registered 5 January 2023: https://doi.org/10.1186/ISRCTN97686121.
```

### Paper 16/44 — `P-EB71D16A05`
- **paper_id:** `P-EB71D16A05`
- **Title:** Feeling unreal: 30 cases of DSM-III-R depersonalization disorder
- **Authors:** Simeon D, Gross S, Guralnik O, Stein DJ et al. (1997) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 54 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective In contrast to the recent surge of interest in other dissociative disorders, DSM-III-R depersonalization disorder has not been thoroughly investigated and characterized. The authors systematically elucidated its phenomenology, comorbidity, traumatic antecedents, and treatment history. Method Thirty adult subjects (19 women and 11 men) were consecutively recruited and administered various structured and semistructured interviews as well as the self-rated Dissociative Experiences Scale. An age- and sex-matched normal comparison group was also recruited. Results The mean age at onset of depersonalization disorder was 16.1 years (SD = 5.2). The illness had a chronic course that was usually continuous but sometimes episodic. Severe distress and high levels of interpersonal impairment were characteristic. Unipolar mood and anxiety disorders were common, but none emerged as specifically related to the depersonalization. A wide variety of personality disorders was manifested; avoidant, borderline, and obsessive-compulsive were most common. Although not highly traumatized, the subjects with depersonalization disorder reported significantly more childhood trauma than the normal comparison subjects. Depersonalization had been typically treatment refractory; only serotonin reuptake inhibitors and, to a lesser extent, benzodiazepines had been of any therapeutic benefit. Conclusions This study supports the conceptualization of depersonalization disorder as a distinct disorder with a characteristic course that is independent of mood, anxiety, and personality symptoms. A subtle relationship may exist between childhood trauma and depersonalization disorder that merits further investigation. The disorder appears to be highly treatment refractory, and prospective treatment trials are warranted.
```

### Paper 17/44 — `P-5453B49C57`
- **paper_id:** `P-5453B49C57`
- **Title:** Emotional response in depersonalization: A systematic review of electrodermal activity studies
- **Authors:** Horn M, Fovet T, Vaiva G, Thomas P et al. (2020) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `phenomenology` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Depersonalization is a complex phenomenological experience initially described as a psychological disturbance of self-awareness. Among the different dimensions underlying depersonalization, emotional numbing appears to be a key symptom but remains a poorly understood phenomenon. Method We conducted a systematic review, following PRISMA guidelines, of studies investigating electrodermal activity, a well-documented marker of bodily arousal expression of emotion. Studies were selected from the PubMed, Scopus, Web of Science and PsychINFO databases. Results Among the 64 studies initially identified, 11 were finally included, involving 148 patients with depersonalization disorder and 173 healthy subjects for whom depersonalization symptoms were assessed. The main results of these studies suggest that depersonalization is marked by a high skin conductance level and attenuated skin conductance responses to negative stimuli. Limitations Due to discrepancies in methodology, we were not able to conduct quantitative analyses. Moreover, the studies included had limited sample sizes, restricting the generalizability of the results. Conclusion Though further evidence is required, it appears from electrodermal studies that depersonalization is associated with hypervigilance and emotional detachment during threatening situations. However, because emotional numbing might not be restricted to negative events, we proposed perspectives for future research, stressing the need to explore emotional responses of patients with depersonalization to positive situations.
```

### Paper 18/44 — `P-1E05BDDA94`
- **paper_id:** `P-1E05BDDA94`
- **Title:** Embodying the (Dis)embodiment: Narrating Depersonalization-Derealization Disorder
- **Authors:** Watson O (2022) · **Venue:** Qualitative health research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Depersonalization-Derealization Disorder is an under-researched condition that is often left out of the larger discourse surrounding mental health and mental illness. This autoethnography examines the material and discursive tensions that are a product of my experience with Depersonalization-Derealization Disorder. In this critical self-exploration, I use communication privacy management theory, communication theory of resilience, and stigma management communication theory to unpack the communicative negotiations that accompany my disembodied experience, with the overarching goal of spreading awareness about Depersonalization-Derealization Disorder to help others make sense of their own diagnosis.
```

### Paper 19/44 — `P-0A8BA9F407`
- **paper_id:** `P-0A8BA9F407`
- **Title:** Tracking Potentiating States of Dissociation: An Intensive Clinical Case Study of Sleep, Daydreaming, Mood, and Depersonalization/Derealization
- **Authors:** Poerio GL, Kellett S, Totterdell P (2016) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 13 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
This study examined in real time the role of sleep and daydreaming as potentiating states for subsequent dissociation in depersonalization/derealization disorder (DDD). Research and theory suggests that dissociation may be exacerbated and maintained by a labile sleep-wake cycle in which “dream-like” mentation intrudes into waking life and fuels dissociative symptoms. We explore and extend this idea by examining the state of daydreaming in dissociation. Daydreaming is a state of consciousness between dreaming and waking cognition that involves stimulus-independent and task-unrelated mentation. We report the results of a unique intensive N = 1 study with an individual meeting diagnostic criteria for DDD. Using experience-sampling methodology, the participant rated (six times daily for 40 days) current daydreaming, mood, and dissociative symptoms. At the start of each day sleep quality and duration was also rated. Daydreaming was reported on 45% of occasions and significantly predicted greater dissociation, in particular when daydreams were repetitive and negative (but not fanciful) in content. These relationships were mediated by feelings of depression and anxiety. Sleep quality but not duration was a negative predictor of daily dissociation and also negatively predicted depression but not anxiety. Findings offer initial evidence that the occurrence and content of daydreams may act as potentiating states for heightened, in the moment, dissociation. The treatment implications of targeting sleep and daydreaming for dissociative disorders are discussed.

INTRODUCTION:
Detaching from one's immediate surroundings when engrossed in an exhilarating novel or experiencing the energized focus of “flow” at work, are examples of dissociative experiences that can occur in everyday life. Although, typically viewed on a continuum, clinical forms of dissociation are not simply reflective of psychological absorption. Dissociation in dissociative disorders typically involves substantial ongoing problems in integrating thoughts and feelings into consciousness and memory, with associated poor psychosocial functioning (Waller et al., 1996). Prevalence estimates for dissociative disorders range from 4 to 29% of the population and typically involve two common aspects of dissociation: depersonalization (i.e., feelings of disconnection from one's self such as feeling like a robot or automaton) and derealization (i.e., feeling disconnected from ongoing reality, as if the world is distorted or moving in slow motion; van der Kloet et al., 2012b). Recent research and theory proposes that dissociative disorders are maintained and exacerbated by a labile sleep-wake cycle. In this cycle, imaginative, “dream-like,” mentation intrudes into waking life, which, in turn, contributes to dissociative experiences and symptoms. In this paper, we present an initial test and extension of this theory by examining the role of daydreaming in dissociation. Specifically, we view daydreaming as a form of dream-like mentation and examine its relationship with sleep, mood, and dissociative symptoms in a unique experience-sampling study with an individual meeting diagnostic criteria for depersonalization/derealization disorder (DDD; American Psychiatric Association, 2013).Dissociation and a labile sleep-wake cycleThe etiology of dissociative disorders has historically been proposed to reflect either coping with early childhood adversity/trauma (e.g., Sanders and Giolas, 1991; Gleaves, 1996; Bremner, 2010) or social learning/expectancies (e.g., Lilienfeld et al., 1999). However, more contemporary approaches (e.g., Watson, 2001; Lynn et al., 2012; van der Kloet et al., 2012b; van Heugten–van der Kloet et al., 2014) highlight the important role of sleep experiences for the proximal development and severity of subsequent dissociation. According to this model “sleep-related deficiencies in cognitive control may promote an influx of imaginative, dreamlike mentation in daily life that contributes to dissociative symptoms such as depersonalization and derealization” (van der Kloet et al., 2012b, p. 167). A labile sleep-wake cycle is proposed to promote dissociation by “push
```

### Paper 20/44 — `P-C4114E8164`
- **paper_id:** `P-C4114E8164`
- **Title:** The Treatment of Depersonalization-Derealization Disorder: A Systematic Review
- **Authors:** Wang S, Zheng S, Zhang X, Ma R et al. (2024) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Depersonalization-derealization disorder (DPD) is characterized by persistent or recurrent experiences of detachment from oneself and surroundings, as well as a sense of unreality. Considering the inadequacy of current research on treatment, we performed a systematic review of the available pharmacotherapies, neuromodulations, and psychotherapies for DPD. The systematic review protocol was based on PRISMA 2020 guidelines and pre-registered. The PubMed, Web of Science, PsycINFO, Embase, the Cochrane Library, Scopus, and ScienceDirect databases were searched from inception to June 2021. All treatments for DPD and all study types, including controlled and observational studies as well as case reports, were assessed. Of the identified 17,540 studies, 41 studies (four randomized controlled trials, one non-randomized controlled trial, 10 case series, and 26 case reports) involving 300 participants met the eligibility criteria. We identified 30 methods that have been applied independently or in combination to treat DPD since 1955. The quality of these studies was considered. The relationship between individual differences, such as symptoms, comorbidities, history, and duration since onset, and treatment effects was explored. The results suggest that a series of treatments, such as pharmacotherapies, neuromodulation, and psychotherapies, could be considered in combination. However, the quality and quantity of studies were generally low considering the high prevalence of DPD. The review concludes with suggestions for future research and an urgent call for more high-quality research.
```

### Paper 21/44 — `P-90DE7DF9AD`
- **paper_id:** `P-90DE7DF9AD`
- **Title:** The Multidimensional Inventory of Dissociation (MID) in Depersonalization Disorder: General Findings with a Clinical Emphasis on Memory and Identity Disturbances
- **Authors:** Simeon D, Knutelska M (2023) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `qualitative` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The Multidimensional Inventory of Dissociation (MID) was administered to 23 participants diagnosed with DSM-IV-TR Depersonalization Disorder (DDD) by structured interview. The MID has not been previously examined in DDD and does not generate a diagnostic formula for the disorder. Mean MID score for the sample was modestly elevated at 18.54, and was significantly correlated with Dissociative Experiences Scale, Cambridge Depersonalization Scale, and Childhood Trauma Questionnaire scores. Criterion A (General Dissociation) Depersonalization and Depersonalization scale scores were markedly elevated (41.70 and 40.98 respectively), followed by moderate elevations in the Identity Confusion (36.01), Trance (25.44), and Memory Problems (23.30) scales. Criterion B (Intrusions from partly dissociated self-states) mean score was modestly elevated (19.13) and declined to 13.67 once items overlapping with the Depersonalization and Identity Confusion scales were excluded. Criterion C (fully dissociated manifestations of other self-states) mean score was minimally elevated (6.57). Of the 168 pathological dissociation items, 55 were clinically elevated in DDD. Closer examination of the Intrusions and Amnesia items that were modestly elevated in DDD revealed that these items did not reflect the presence of alters, but rather represented known depersonalization-related phenomena. We propose a preliminary formula, based on cutoff scores for Criterion A Depersonalization and/or Derealization, Criterion B, and Criterion C (≥20, ≤28, ≤11) for the sensitive diagnosis of DDD (82.6% of participants), which would require future investigation for replication and determination of specificity vis-à-vis the other dissociative disorders.
```

### Paper 22/44 — `P-488F0970C9`
- **paper_id:** `P-488F0970C9`
- **Title:** The Prevalence of Depersonalization-Derealization Disorder: A Systematic Review
- **Authors:** Yang J, Millman LSM, David AS, Hunter ECM (2023) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 48 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Depersonalization-Derealization disorder (DDD) is a psychiatric condition characterized by persistent feelings of detachment from one's self and of unreality about the outside world. This review aims to examine the prevalence of DDD amongst different populations. A systematic review protocol was developed before literature searching. Original articles were drawn from three electronic databases and included only studies where prevalence rates of DDD were assessed by standardized diagnostic tools. A narrative synthesis was conducted. Twenty-three papers were identified and categorized into three groups of participants: general population, mixed in/outpatient samples, and patients with specific disorders. The prevalence rates ranged from 0% to 1.9% amongst the general population, 5-20% in outpatients and 17.5-41.9% in inpatients. In studies of patients with specific disorders, prevalence rates varied: 1.8-5.9% (substance abuse), 3.3-20.2% (anxiety), 3.7-20.4% (other dissociative disorders), 16.3% (schizophrenia), 17% (borderline personality disorder), ~50% (depression). The highest rates were found in people who experienced interpersonal abuse (25-53.8%). The prevalence rate of DDD is around 1% in the general population, consistent with previous findings. DDD is more prevalent amongst adolescents and young adults as well as in patients with mental disorders. There is also a possible relationship between interpersonal abuse and DDD, which merits further research.
```

### Paper 23/44 — `P-BE07D895FC`
- **paper_id:** `P-BE07D895FC`
- **Title:** An open trial of naltrexone in the treatment of depersonalization disorder
- **Authors:** Simeon D, Knutelska M (2005) · **Venue:** Journal of clinical psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Depersonalization disorder (DPD) remains one of the few disorders in modern psychiatry for which no treatments are established that are even partially effective, whether pharmacological or psychotherapeutic. Depersonalization disorder is a Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition dissociative disorder characterized by a pervasive subjective sense of unreality and detachment with intact reality testing. Two recent controlled medication trials, one with lamotrigine and one with fluoxetine, failed to show efficacy. There is some evidence for dysregulation of endogenous opioid systems in depersonalization, and a few studies have suggested that opioid antagonists may have efficacy in the treatment of dissociation and depersonalization symptoms. In this prospective open treatment trial, 14 subjects were recruited and treated with naltrexone for 6 weeks to a maximum dose of 100 mg/d (first 7 subjects) or 10 weeks to a maximum dose of 250 mg/d (next 7 subjects). Mean naltrexone dose was 120 mg/d. There was an average 30% reduction of symptoms with treatment, as measured by 3 validated dissociation scales. Three patients were very much improved, and 1 patient was much improved with naltrexone treatment. These findings are potentially promising in a highly treatment-refractory disorder for which no treatment guidelines exist and warrant a randomized controlled trial.
```

### Paper 24/44 — `P-59DBE0C544`
- **paper_id:** `P-59DBE0C544`
- **Title:** Cognitive Behaviour Therapy (CBT) for Depersonalization Derealization Disorder (DDD): a self-controlled cross-over study of waiting list vs. active treatment
- **Authors:** Hunter ECM, Wong CLM, Gafoor R, Lewis G et al. (2023) · **Venue:** Cognitive behaviour therapy
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Depersonalisation-Derealisation Disorder (DDD) has a prevalence of around 1% but is under-recognised and often does not respond to medical intervention. We report on a clinical audit of 36 participants with a diagnosis of chronic DDD who were sequentially recruited from a specialist DDD National Health Service clinic in London, United Kingdom, and who completed Cognitive Behavioural Therapy specifically adapted for DDD. The sample population had a mean age of 38.7 years (s.d. = 13.4), 61% were male and 69% were of White ethnicity. Three outcomes were assessed (Cambridge Depersonalisation Scale [CDS], Beck Depression Inventory [BDI], and the Beck Anxiety Inventory [BAI]) at three time points in a naturalistic, self-controlled, cross-over design. Hierarchical longitudinal analyses for outcome response clustered by patient were performed using scores from baseline, beginning, and end of therapy. All scores showed improvement during the treatment period, with medium effect sizes. CBT may be an effective treatment for DDD. However, treatment was not randomly assigned, and the sample was small. More research is needed, including the use of randomisation to assess the efficacy of CBT for DDD.
```

### Paper 25/44 — `P-5F6594CFF9`
- **paper_id:** `P-5F6594CFF9`
- **Title:** Validity and reliability of the Structured Clinical Interview for Depersonalization-Derealization Spectrum (SCI-DER)
- **Authors:** Mula M, Pini S, Calugi S, Preve M et al. (2008) · **Venue:** Neuropsychiatric disease and treatment
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study evaluates the validity and reliability of a new instrument developed to assess symptoms of depresonalization: the Structured Clinical Interview for the Depersonalization-Derealization Spectrum (SCI-DER). The instrument is based on a spectrum model that emphasizes soft-signs, sub-threshold syndromes as well as clinical and subsyndromal manifestations. Items of the interview include, in addition to DSM-IV criteria for depersonalization, a number of features derived from clinical experience and from a review of phenomenological descriptions. Study participants included 258 consecutive patients with mood and anxiety disorders, 16.7% bipolar I disorder, 18.6% bipolar II disorder, 32.9% major depression, 22.1% panic disorder, 4.7% obsessive compulsive disorder, and 1.5% generalized anxiety disorder; 2.7% patients were also diagnosed with depersonalization disorder. A comparison group of 42 unselected controls was enrolled at the same site. The SCI-DER showed excellent reliability and good concurrent validity with the Dissociative Experiences Scale. It significantly discriminated subjects with any diagnosis of mood and anxiety disorders from controls and subjects with depersonalization disorder from controls. The hypothesized structure of the instrument was confirmed empirically.
```

### Paper 26/44 — `P-F48FFA04AD`
- **paper_id:** `P-F48FFA04AD`
- **Title:** Using Spinoza to Address Experiences of Selfhood within Existential Anxiety and Self-Referential Processing in Depersonalization-Derealization
- **Authors:** Cooper J (2026) · **Venue:** Scholarly source
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Presentations of existential anxiety within depersonalization-derealization disorder both present as symptoms to be reduced and highlight a particular trend for understanding self-referential processes. In offering a possible neurophenomenological conceptualization of how oneself attempts to understand oneself through the course of experiencing existential anxiety, a lens through Spinoza’s conatus may offer insight. This argument seeks to combine Spinoza’s conatus with insights from lived experience in an attempt to better understand the nature of self-referential processes, how one distinguishes who they are as a person amidst the demands of the environment around them. This argument will present a conceptualization of how conatus functions that aligns with the current findings and can be used to inform clinical recommendations and future research into the neurophenomenological program and dissociative disorders as a whole.
```

### Paper 27/44 — `P-E78CA40B9B`
- **paper_id:** `P-E78CA40B9B`
- **Title:** Attention and Memory in Depersonalization-Spectrum Dissociative Disorders: Impact of Selective-Divided Attentional Condition, Stimulus Emotionality, and Stress
- **Authors:** Simeon D, Knutelska M, Putnam FW, Schmeidler J et al. (2023) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
We investigated cognition in depersonalization-spectrum dissociative disorders without comorbid posttraumatic stress disorder to explore evidence for emotionally avoidant information processing. Forty-eight participants with DSM-IV dissociative disorder (DD) (Depersonalization Disorder - 37, Dissociative Disorder NOS -11), 36 participants with Posttraumatic Stress Disorder (PTSD), and 56 healthy controls (HC) were administered the Weschler Adult Intelligence Scale-III (WAIS); the Weschler Memory Scale-III (WMS); and three Stroop tasks: the Standard Stroop, a selective-attention Emotional Stroop using neutral, dissociation, and trauma-related word categories, and a divided-attention Emotional Stroop using comparable words. Participants were also administered a paired-associates explicit and implicit memory test using emotionally neutral and negative words, before and after the Trier Social Stress Test. The DD and HC groups had comparable general intelligence and memory scores, though dissociation severity was inversely related to verbal comprehension and working memory. In the selective-attention condition, DD participants showed greater incidental recall across word categories with comparable interference. However in the divided-attention condition, DD participants significantly favored lesser attentional interference at the expense of remembering words. Across attentional conditions, DD participants had better recall for disorder-related than neutral words. Pre-stress, the DD group demonstrated better explicit memory for neutral versus negative words with reversal after stress, whereas the HC group demonstrated the opposite pattern; implicit memory did not differ. Cognition in the PTSD control group was generally dissimilar to the DD group. The findings in toto provide substantial evidence for emotionally avoidant information processing in DD, vulnerable to the impact of stress, at the level of both attention and memory.
```

### Paper 28/44 — `P-3F10040F3E`
- **paper_id:** `P-3F10040F3E`
- **Title:** How do you feel when you can't feel your body? Interoception, functional connectivity and emotional processing in depersonalization-derealization disorder
- **Authors:** Sedeño L, Couto B, Melloni M, Canales-Johnson A et al. (2014) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 95 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Depersonalization-Derealization Disorder (DD) typically manifests as a disruption of body self-awareness. Interoception −defined as the cognitive processing of body signals− has been extensively considered as a key processing for body self-awareness. In consequence, the purpose of this study was to investigate whether there are systematic differences in interoception between a patient with DD and controls that might explain the disembodiment symptoms suffered in this disease. To assess interoception, we utilized a heartbeat detection task and measures of functional connectivity derived from fMRI networks in interoceptive/exteroceptivo/mind-wandering states. Additionally, we evaluated empathic abilities to test the association between interoception and emotional experience. The results showed patient's impaired performance in the heartbeat detection task when compared to controls. Furthermore, regarding functional connectivity, we found a lower global brain connectivity of the patient relative to controls only in the interoceptive state. He also presented a particular pattern of impairments in affective empathy. To our knowledge, this is the first experimental research that assesses the relationship between interoception and DD combining behavioral and neurobiological measures. Our results suggest that altered neural mechanisms and cognitive processes regarding body signaling might be engaged in DD phenomenology. Moreover, our study contributes experimental data to the comprehension of brain-body interactions and the emergence of self-awareness and emotional feelings.

INTRODUCTION:
Between 0.95% [1] and 2.4% [2] of the general population suffers from Depersonalization-Derealization Disorder (DD) [3], a syndrome characterized by a profound disruption of self-awareness [4]. Four main experiential components are described in this disorder: (1) feelings of disembodiment, which refers to the sense of detachment or disconnection from the body; (2) subjective emotional numbing, an inability to experience emotions and empathy; (3) anomalous subjective recall, a lack of ownership when remembering personal information or imagining things; and (4) derealization, an experience of feeling estranged or alienated from surroundings [4]. The description of a DD patient reflects how severe these symptoms may be: “I feel as though I'm not alive, as though my body is an empty, lifeless shell […] I seem to be walking in a world I recognize but don't feel [5].” Compared to hallucinating and delusional experiences, DD patients retain insight that these are subjective phenomena rather than the objective reality [6], [7].Regarding the emotional and social cognition profile, DD patients rate unpleasant pictures as less emotional [8] or less arousing [9]. Based on a the Empathy Quotient (EQ) [10], a self-reported empathy scale, studies report an overall deficit in empathic abilities [11] in this disease, driven mostly by patients' lower scores in the spontaneous use of social skills and lack of intuitive social understanding [10], [11]. In the same vein, DD patients present a lack of congruent physiological arousal in response to emotive narratives [11], suggesting difficulties in parallel affective empathy (experience an emotion that is congruent to that of a protagonist) [12]. Research using functional magnetic resonance imaging (fMRI) reports decreased activity within neural regions engaged in emotional processing, such as the anterior insular cortex (AIC), amygdala, hippocampus, superior temporal gyrus, and anterior cingulate cortex (ACC) in DD patients while processing emotionally salient stimuli [8], [13]–[15]. Together, these studies converge to indicate that DD patients suffer from deficits in their empathic abilities and that they are unable to imbue perceived objects or concrete situations with emotional feelings [16].In contrast to this lack of subjective emotional feelings, DD patients present an overall adequate emotional expression [4]. This discrepancy between subjective experience and the expression of emotions supports the idea that in DD there is a disruption of the process that allows emotions to gain conscious represent
```

### Paper 29/44 — `P-E1255998AD`
- **paper_id:** `P-E1255998AD`
- **Title:** Implicit self-esteem in borderline personality and depersonalization disorder
- **Authors:** Hedrick AN, Berlin HA (2012) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `developmental_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Self-perception is disrupted in people with borderline personality disorder (BPD) and depersonalization disorder (DPD), fluctuating with sudden shifts in affect in BPD and experienced as detached in DPD. Measures of implicit self-esteem (ISE), free from conscious control and presentation biases, may highlight how such disruptions of self-concept differentially affect these two populations on an unconscious level. We examined ISE using the Implicit Association Test, along with measures of emotion, behavior, and temperament, in BPD (n = 18), DPD (n = 18), and healthy control (n = 35) participants. DPD participants had significantly higher ISE and were more harm avoidant than BPD and control participants, while BPD participants had more "frontal" behaviors and impulsivity and less self-directedness and cooperativeness than DPD and control participants. Thus, while BPD and DPD commonly overlap in terms of dissociative symptoms and emotional irregularities, differences in self-esteem, behavior, and temperament can help identify where they diverge in terms of their cognition, behavior, and ultimately underlying neurobiology.
```

### Paper 30/44 — `P-21D9E94A3E`
- **paper_id:** `P-21D9E94A3E`
- **Title:** Depersonalization-Derealization Disorder: Etiological Mechanism, Diagnosis and Management
- **Authors:** Wilkhoo HS, Islam AW, Reji F, Sanghvi L et al. (2024) · **Venue:** Discoveries (Craiova, Romania)
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This comprehensive review delves into the complexities surrounding Depersonalization-Derealization disorder (DPDR), a dissociative disorder characterized by enduring feelings of detachment from one's self and surroundings. Tracing its historical roots back to 19th-century descriptions and its current classification as a singular disorder, the review meticulously explores the clinical presentation, epidemiology, etiology, diagnosis, and management of DPDR. Despite many trials and studies conducted the exact cause of this condition is still unknown. The best way to understand its etiology is by taking into account its clinical presentations and linking it to different structural and functional alterations of the brain. Alteration in cortical activity and structure associated with white matter, gray matter, caudate nucleus, amygdala, and other areas like Broadman's areas of cortex are analyzed to be potential mechanisms for etiology. With a concerning rise in its prevalence globally and notable impact on adolescents and young adults, DPDR manifests through a spectrum of symptoms including depersonalization, and derealization, and often accompanies comorbidities such as anxiety and depression. While the precise cause remains elusive, factors such as traumatic experiences, stress, and genetic predispositions have been implicated, with modern neuroimaging studies offering insight into potential structural and functional brain alterations. Managing DPDR necessitates a multifaceted approach integrating psychotherapy, pharmacotherapy, and lifestyle interventions, with cognitive-behavioral therapy (CBT) and pharmacological agents like SSRIs and SNRIs emerging as primary interventions. The importance of early detection and intervention is crucial for improving its prognosis. Unfortunately, DPDR is highly understudied to date. Due to a scarcity of scientific literature about DPDR in recent years, it has become very challenging to get a proper in-depth understanding of this. Therefore, this review serves as an all-in-one source to get information about DPDR ranging from etiology to its management strategies.
```

### Paper 31/44 — `P-15ABBDC485`
- **paper_id:** `P-15ABBDC485`
- **Title:** Lamotrigine as an add-on treatment for depersonalization disorder: a retrospective study of 32 cases
- **Authors:** Sierra M, Baker D, Medford N, Lawrence E et al. (2006) · **Venue:** Clinical neuropharmacology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives Depersonalization disorder (DPD) is a chronic condition characterized by the persistent subjective experience of unreality and detachment from the self. To date, there is no known treatment. Lamotrigine as sole agent was not found to be effective in a previous small double-blind, randomized crossover trial. However, evidence from open trials suggests that it may be beneficial as an add-on medication with antidepressants. Methods We report here an extended series of 32 patients with DPD in whom lamotrigine was prescribed as an augmenting medication. Most of the patients were receiving selective serotonin reuptake inhibitors. Results Fifty-six percent (n = 18) of patients had a more than or equal to 30% reduction on the Cambridge Depersonalization Scale score at follow-up. Both maximum dose of lamotrigine used and before treatment Cambridge Depersonalization Scale scores showed positive correlations with the percentage of response. Conclusions The results of this trial suggest that a significant number of patients with DPD may respond to lamotrigine when combined with antidepressant medication. The results are sufficiently positive to prompt a larger controlled evaluation of lamotrigine as "add-on" treatment in DPD.
```

### Paper 32/44 — `P-AEF217D76D`
- **paper_id:** `P-AEF217D76D`
- **Title:** Verbal Abuse, Depersonalization, and the Innate Alarm and Defensive Systems: A Single Case Illustration of Treatment with Deep Brain Reorienting
- **Authors:** Frau C, Corrigan FM (2025) · **Venue:** Journal of child & adolescent trauma
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study aimed to a) discuss the neurobiological mechanisms of depersonalization as arising from activation at the brainstem level and b) assess the effectiveness of deep brain reorienting psychotherapy (DBR) with a patient presenting with depersonalization-derealization disorder (DDD). In the first part of the paper, we discuss verbal abuse as a severe form of relational trauma and how it can be connected to depersonalization. It is argued that suddenly aversive experiences engage the brainstem locus coeruleus in widespread noradrenergic activation of the thalamus and cortex such that the balance of functioning within the cortex becomes disturbed and a subjective experience of chronic depersonalization results. In the second part, the single-case study aims to provide initial evidence of how the patient experienced and responded to DBR therapy. Pre- and post-treatment measures consisted of instruments to measure depersonalization, social anxiety symptoms and quality of life. After 43 DBR sessions, the participant's depersonalization and comorbid symptoms decreased significantly. Patients with DDD may benefit from DBR. Future research is required to address generalizability to a larger population.
```

### Paper 33/44 — `P-668F0AB8DA`
- **paper_id:** `P-668F0AB8DA`
- **Title:** New-onset depersonalization-derealization syndrome following semaglutide therapy
- **Authors:** Prasad S, Sharma A, Sharma A, Parmar V et al. (2027) · **Venue:** JCEM case reports
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractSemaglutide, a glucagon-like peptide-1 receptor agonist prescribed for type 2 diabetes and obesity, acts on central neuropsychiatric pathways beyond its metabolic effects, yet dissociative adverse effects have rarely been reported. We describe a 42-year-old woman with no psychiatric history who developed recurrent, distressing episodes of depersonalization and derealization approximately 7 days after her second 0.5 mg weekly dose of semaglutide prescribed for obesity. The episodes progressed from once daily to 3 to 4 times daily over 10 days, with insight and reality testing preserved throughout. Metabolic, neurological, toxicological, and psychiatric evaluations, including brain imaging, electroencephalography, and laboratory studies, excluded alternative causes. She fulfilled the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition criteria for depersonalization–derealization disorder, and the Naranjo Adverse Drug Reaction Probability Scale score of 6 indicated a probable causal relationship. Semaglutide was discontinued without psychotropic medication, and symptoms resolved completely within 4 weeks, with sustained remission at 3 months. This case suggests that depersonalization–derealization is an underrecognized, reversible neuropsychiatric adverse effect of semaglutide and underscores the need for clinician awareness and patient counseling during therapy.

INTRODUCTION:
Semaglutide, a long-acting glucagon-like peptide-1 (GLP-1) receptor agonist, is among the most widely prescribed agents for type 2 diabetes mellitus and, since 2021, for chronic weight management [1]. Gastrointestinal adverse effects, such as nausea, vomiting, and delayed gastric emptying, are well characterized, whereas rarer complications, including pancreatitis, gallbladder disease, and gastric pneumatosis, have also been described [2, 3]. Recently, attention has been focused on the neuropsychiatric profile of GLP-1 receptor agonists. Pharmacovigilance analyses of large adverse event databases have identified depression, anxiety, and suicidal ideation among reported psychiatric signals, and isolated case reports have described new-onset or recurrent depression and exacerbation of functional neurological symptoms temporally linked to semaglutide initiation or dose escalation [4-6]. However, these signals need to be read in context. Pooled analyses of randomized trials have not shown an excess of psychiatric adverse events or depressive symptoms, most real-world studies have found no increase in suicidality, and GLP-1 receptor agonists are now being investigated as potential therapies for mood, cognitive, and substance use disorders [7]. The central effects of these agents therefore appear largely neutral or even favorable at the population level, while leaving room for uncommon idiosyncratic reactions in susceptible individuals. Such effects are biologically plausible given the dense distribution of GLP-1 receptors within limbic structures, including the hippocampus and amygdala, where the peptide modulates glutamatergic and gamma-aminobutyric acid–mediated neurotransmission and stress axis reactivity [8, 9]. Depersonalization–derealization disorder, a dissociative condition characterized by persistent detachment from oneself or surroundings with preserved reality testing, has an estimated population prevalence of 1% to 2% and is classically triggered by severe stress, cannabis, or other psychoactive substances [10, 11]. To the best of our knowledge, this dissociative presentation has not been previously reported in association with semaglutide. We present a case of new-onset depersonalization–derealization syndrome temporally linked to semaglutide dose escalation, with complete resolution following drug discontinuation, and discuss its plausible mechanism and clinical implications.

CASE PRESENTATION:
A 42-year-old woman with class II obesity (weight 98.7 kg, height 164.5 cm, body mass index 36.4 kg/m2), essential hypertension controlled with amlodipine 5 mg daily, and vitamin D insufficiency treated with cholecalciferol presented to an obesity medicine clinic for pharmacological weight management. Over the precedi
```

### Paper 34/44 — `P-BD7257D6FB`
- **paper_id:** `P-BD7257D6FB`
- **Title:** The phenomenological stability of depersonalization: comparing the old with the new
- **Authors:** Sierra M, Berrios GE (2001) · **Venue:** The Journal of nervous and mental disease
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `phenomenology` | **Track:** `psychology_therapy` | **Design Hint:** `historical` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The view that depersonalization is a stable syndrome became well established during the first half of the 20th century. Current operational definitions restrict depersonalization to the experience of unreality. This is likely to neglect clinical features of potential neurobiological relevance. By using the year 1946 as the dividing line, 200 cases of depersonalization disorder reported in the medical literature since 1898 were divided into two historical groups (1 and 2). The groups were then compared in terms of 18 phenomenological variables with a sample of 45 prospective cases of DSM-IV depersonalization disorder (group 3 or gold standard). Groups 1 and 2 differed in terms of their symptom profile, but the highest frequency that symptoms achieved in either group did not differ from the rates identified in group 3. A core of (invariable) symptoms, including emotional numbing, visual derealization, and altered body experience, was present throughout. These high rates of spontaneous reporting in all three groups may be explained by the fact that they all are accompanied by specific distress. With the exception of heightened self-observation and altered time experiencing, all other symptoms were significantly lower in group 2. The results suggest that the phenomenology of depersonalization has remained stable over the last 100 years. Our study found differences in frequency for some symptoms, but these are likely to have resulted from reporting biases, themselves governed by changing theoretical views. Clinical descriptions became poorer as the present is approached. This cannot be solely explained on the basis of empirical progress, and it is likely that theoretical biases also play a role. Because the neurobiological relevance of the symptoms of depersonalization remains unknown, it makes sense to continue collecting as many symptoms as possible, thereby avoiding both biased selection or premature closure.
```

### Paper 35/44 — `P-DDF9E1205F`
- **paper_id:** `P-DDF9E1205F`
- **Title:** Self-portrait of a stranger: Self-face representation and interoception in depersonalization experiences
- **Authors:** Maister L, Ciaunica A (2025) · **Venue:** Cognition
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Depersonalization is a condition that makes people feel detached from one's self, body and others. The representation of one's own face is a salient bodily aspect of self-awareness and identity, and empirical evidence suggests that individuals with depersonalization disorder experience disrupted perception of their faces when viewing themselves in photographs or in the mirror, which has been corroborated by first-person reports. However, no study had yet explored the state of long-term self-face representations stored in visual memory in the context of depersonalization. By visualizing how individuals saw themselves "in the mind's eye", this study provides the first empirical evidence for a relationship between depersonalization symptoms and impairments in self-face representation. Individuals reporting more frequent and intense depersonalization symptoms had lower self-face representation accuracy, but somewhat counterintuitively, also higher precision and informational content of this representation. These results suggested that individuals with high depersonalization were representing a distinct, but inaccurate, facial identity as themselves. The self-face representations of high-depersonalization participants were rated as visibly more emotionless and younger in appearance than those of low-depersonalisation participants, according to independent raters. These features were found to be specifically related to aspects of depersonalization symptomatology related to anomalous memory experiences. Finally, an intriguing role of interoceptive sensibility was revealed in both self-face representational accuracy and in depersonalization symptoms. These novel results highlight the link between interoceptive and exteroceptive bodily self-awareness and memory processes as important in those individuals who experience distressing feelings of being detached from one's self, body and the world.
```

### Paper 36/44 — `P-CFFC9FE065`
- **paper_id:** `P-CFFC9FE065`
- **Title:** Face processing in depersonalization: an fMRI study of the unfamiliar self
- **Authors:** Ketay S, Hamilton HK, Haas BW, Simeon D (2014) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 24 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Depersonalization disorder (DPD) is characterized by a core sense of unfamiliarity. Nine DPD participants and 10 healthy controls underwent functional magnetic resonance imaging while viewing self and unfamiliar faces. Compared with control subjects, the DPD group exhibited significantly greater activation in several brain regions in response to self vs. stranger faces. Implications are discussed.

1. INTRODUCTION:
Two core clinical features of DSM-IV-TR depersonalization disorder (DPD) are a subjective sense of hypoemotionality and unfamiliarity, despite intact reality testing. Corticolimbic disconnections (Sierra and Berrios, 1998) involving heightened prefrontal cortical activation and reciprocal limbic inhibition may account for the hypoemotionality and has largely been the focus of neuroimaging studies (Medford, 2012). Knowledge of the neural correlates of unfamiliarity in DPD (feeling separate from oneself, unreality of the self), on the other hand, is limited. One positron emission tomography study suggested that disruptions in posterior sensory associative cortical functioning may mediate multimodal perceptual disturbances leading to altered self-perception (Simeon et al., 2000).The self-face paradigm has been used to examine the neural basis of the self. A review of neuroimaging studies indicates a right-dominated yet distributed network of self-processing with consistent involvement of the left fusiform gyrus, bilateral middle and inferior frontal gyri, and parietal cortical regions (Devue and Bredart, 2011). Further studies reveal the superior parietal lobe, right inferior temporal gyrus and the occipital face area, consisting of the superior parietal lobule and the inferior occipital gyrus, are associated with self-face recognition in healthy populations (Uddin et al., 2005; Apps et al., 2012). There is also evidence for a left-hemisphere-dominated network for self-face recognition when viewing a self-face transitioning to a familiar face (Turk et al., 2002). Activation in the medial prefrontal cortex (MedPFC) is consistently reported in neuroimaging studies of self vs. other judgments, yet the precise role of this region is unclear. Greater activity in ventral MedPFC was shown during trait judgments of self vs. other (Kelley et al., 2002), and MedPFC regions involved in making judgments for self and other may overlap (Ochsner et al., 2005). Activation has been found in the right prefrontal cortex during explicit discrimination between self and other (Platek et al., 2006). Furthermore, the right anterior cingulate and bilateral prefrontal cortices were found to activate during active vs. passive self-face processing (Sugiura et al., 2000).To date, there are limited neuroimaging studies examining self-recognition in patient populations. One study highlights the neural systems underlying shared representation of self and other in children with autism (Uddin et al., 2008). In response to a self-recognition task involving morphed images, the right frontal region was activated in typically developing children for self and other faces. This region was activated for self faces, but not other faces, suggesting that children with autism lack a shared neural representation for self and others.Interpreting and integrating these activations has proved difficult due to varying control stimuli (e.g., familiar, unfamiliar, famous, romantic partner face, trait judgments) and experimental tasks (e.g., photograph content, stimuli presentation, implicit vs. explicit tasks). Most neuroimaging research on self to date involves supraliminal or explicit tasks. Recent research on self-processing at multiple levels of awareness, using both subliminal and supraliminal self-face stimuli, shows that self-related stimuli enjoy the self-advantage of a more robust neural response even when processed subliminally (Geng et al., 2012).The present functional magnetic resonance imaging (fMRI) study is the first to examine unfamiliarity of self in DPD during implicit self vs. other (stranger) face processing. We hypothesized that DPD participants would demonstrate altered activation in “self” brain regions compared with healthy controls
```

### Paper 37/44 — `P-714F84A729`
- **paper_id:** `P-714F84A729`
- **Title:** Alexithymia, absorption, and cognitive failures in depersonalization disorder: a comparison to posttraumatic stress disorder and healthy volunteers
- **Authors:** Simeon D, Giesbrecht T, Knutelska M, Smith RJ et al. (2009) · **Venue:** The Journal of nervous and mental disease
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with posttraumatic stress disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Alexithymia, absorption, and cognitive failures are traits that have been implicated in dissociative psychopathology. Forty-six participants with depersonalization disorder (DPD), 21 with posttraumatic stress disorder, and 35 healthy controls completed measures of dissociation, alexithymia, absorption, cognitive failures, and childhood trauma. The DPD and posttraumatic stress disorder groups had significantly and comparably elevated absorption and cognitive failures scores. Only the DPD group had significantly elevated alexithymia scores, specifically in "difficulty identifying feelings." Regression analyses revealed that "alexithymia-difficulty identifying feelings" was predictive of both DPD diagnosis and depersonalization scores. In contrast, amnesia scores were predicted by childhood trauma and absorption. In conclusion, the link between depersonalization and alexithymia appeared to be specific rather than broadly related to early trauma or to trauma-spectrum psychopathology.
```

### Paper 38/44 — `P-D0B58FED36`
- **paper_id:** `P-D0B58FED36`
- **Title:** Prevalence and correlates of depersonalization in students aged 12-18 years in Germany
- **Authors:** Michal M, Duven E, Giralt S, Dreier M et al. (2015) · **Venue:** Social psychiatry and psychiatric epidemiology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Depersonalization (DP) involves unpleasant experiences of detachment from one's sense of self or unreality in the environment. DP may occur in a broad range of conditions, among healthy persons due to sleep loss, drug induced, secondary to anxiety disorders or primary in depersonalization disorder. Although DP has an early age of onset, little is known about the prevalence and correlates of DP among adolescents. Methods Between January and June 2011, we conducted a questionnaire-based representative survey of pupils aged 12-18 years in the federal state Rhineland-Palatinate of Germany. The final sample comprised 3,809 pupils. We analyzed the prevalence of depersonalization and its correlates regarding sociodemographic characteristics, substance abuse, global mental distress and resilience factors. Results One-third of the sample showed severe global mental distress, and 11.9 % were in the range of clinically significant depersonalization. Depersonalized students were less often living with both parents (67.3 vs. 75.7 %), came more often from an disadvantaged socioeconomic background, had a very severe level of global mental distress (comparable to psychiatric inpatients), were more often smoking and abusing cannabis and they suffered from specific impairments regarding social insecurity, global self-efficacy and active coping abilities. Conclusions Experiences of depersonalization were very common among adolescents and may indicate an increased risk for poor academic achievement and mental health in the long term. Prospective studies are needed to investigate the course and clinical relevance of depersonalization for the development of the adolescents.
```

### Paper 39/44 — `P-42CA23D6FC`
- **paper_id:** `P-42CA23D6FC`
- **Title:** Psychedelic-Associated Depersonalization-Derealization Disorder
- **Authors:** Michal M (2026) · **Venue:** Current topics in behavioral neurosciences
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Depersonalization (DP) and Derealization (DR) refer to perceptual changes of "as-if-character" where the self (→DP) or the surroundings (→DR) are experienced as unreal. These symptoms are highly prevalent in individuals with mental disorders. If these symptoms persist most of the day for months, the diagnosis of depersonalization-derealization-disorder (DDD) is likely. DDD is a common disorder with a high comorbidity with depression, anxiety disorders, and personality disorders.The intake of classic psychedelic drugs often elicits DP/DR symptoms, which cease in most cases when the drug is eliminated. DDD is frequently precipitated by drug intoxication (cannabis and classic psychedelics). Patients and some researchers assume, therefore, that drug intoxication is the cause of DDD and frame it as a "never-ending trip." Researchers base their assumption on the potential of psychedelics to elicit DP/DR symptoms and on case series of individuals reporting long-lasting uncomfortable symptoms after drug intake. Arguments are presented that demonstrate this is a reductionist conclusion and that this assertion may lead to false illness perceptions, hinder awareness of emotional conflicts, and erode patients' self-efficacy. The main arguments are that, first, DDD is a mental disorder resulting from the avoidance of aversive emotional states. DDD is related to functional alterations of brain networks rather than organic brain damage. Second, psychedelics act as a catalyst that accelerates the onset of DDD in vulnerable individuals by mobilizing complex anxiety-laden unconscious emotions from early attachment traumas.The treatment of DDD encompasses psychoeducation about the nature of the disorder, challenging false causal attributions to external causes (such as drug intake) and helping the patient experience and process their emotions adaptively. To achieve remission, patients usually need long-term psychotherapy of 50-100 sessions.
```

### Paper 40/44 — `P-4AEC631FC0`
- **paper_id:** `P-4AEC631FC0`
- **Title:** Online structured dance/movement therapy reduces bodily detachment in depersonalization-derealization disorder
- **Authors:** Millman LSM, Hunter ECM, Terhune DB, Orgs G (2023) · **Venue:** Complementary therapies in clinical practice
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Depersonalization-derealization disorder (DDD) is a dissociative disorder encompassing pronounced disconnections from the self and from external reality. As DDD is inherently tied to a detachment from the body, dance/movement therapy could provide an innovative treatment approach. Materials and methods We developed two online dance tasks to reduce detachment either by training body awareness (BA task) or enhancing the salience of bodily signals through dance exercise (DE task). Individuals with DDD (n = 31) and healthy controls (n = 29) performed both tasks individually in a cross-over design. We assessed symptom severity (Cambridge Depersonalization Scale), interoceptive awareness (Multidimensional Assessment of Interoceptive Awareness - II), mindfulness (Five Facet Mindfulness Questionnaire), and body vigilance (Body Vigilance Scale) before, during and after the tasks. Results At baseline, individuals with DDD exhibited elevated depersonalization-derealization symptoms alongside lower levels of interoceptive awareness and mindfulness compared to controls. Both tasks reduced symptoms in the DDD group, though dance exercise was perceived as easier. The DE task increased mindfulness in those with DDD more than the BA task, whereas controls showed the opposite pattern. In the DDD group, within-subject correlations showed that lower levels of symptoms were associated with task-specific elevations in interoceptive awareness and mindfulness. Conclusion Individual and structured dance/movement practice, performed at home without an instructor present, offers an effective tool to reduce symptoms in DDD and can be tailored to address specific cognitive components of a mindful engagement with the body.
```

### Paper 41/44 — `P-BF20435B67`
- **paper_id:** `P-BF20435B67`
- **Title:** Depersonalization and meditation
- **Authors:** Castillo RJ (1990) · **Venue:** Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 28 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
From a review of the literature on meditation and depersonalization and interviews conducted with six meditators, this study concludes that: 1) meditation can cause depersonalization and derealization; 2) the meanings in the mind of the meditator regarding the experience of depersonalization will determine to a great extent whether anxiety is present as part of the experience; 3) there need not be any significant anxiety or impairment in social or occupational functioning as a result of depersonalization; 4) a depersonalized state can become an apparently permanent mode of functioning; 5) patients with Depersonalization Disorder may be treated through a process of symbolic healing--that is, changing the meanings associated with depersonalization in the mind of the patient, thereby reducing anxiety and functional impairment; 6) panic/anxiety may be caused by depersonalization if catastrophic interpretations of depersonalization are present.
```

### Paper 42/44 — `P-99C0E788FA`
- **paper_id:** `P-99C0E788FA`
- **Title:** Anomalous Self-Experiences: Markers of Schizophrenia Vulnerability or Symptoms of Depersonalization Disorder? A Phenomenological Investigation of Two Cases
- **Authors:** Værnes TG, Røssberg JI, Møller P (2018) · **Venue:** Psychopathology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `phenomenology` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Basic self-disturbance (BSD) is proposed to constitute the clinical core of schizophrenia spectrum disorders, including prodromal states and schizotypy. Anomalous self-experiences (ASEs) are suggested as phenotypic variants of BSD, representing markers of schizophrenia vulnerability. However, ASEs are not restricted to the schizophrenia spectrum, but may also occur in non-psychotic states like depersonalization disorder (DPD). It is unclear to what extent the prevalence and nature of ASEs are differing between the two conditions. The main aim of this paper is to assess and compare ASEs in both conditions, based on literature and two illustrating cases. This might expand the understanding of these phenomena, and strengthen the basis for clinical differentiation. Methods One patient with schizotypal personality disorder (SPD) and one with DPD were selected from an ongoing clinical high-risk (CHR) for psychosis study. ASEs were assessed with the Examination of Anomalous Self-Experience (EASE) and analyzed according to the two central dimensions of BSD: diminished self-affection and hyperreflexivity, as well as according to prototypical aspects of depersonalization. The cases were also analyzed and compared with respect to chronology, other symptomatology, and psychopathological pathways. Results Both cases revealed ASEs reflecting the central dimensions of BSD as well as prototypical aspects of depersonalization. Only the SPD case however, linked ASEs to psychotic-like ideas of external influence and control. The symptoms had an insidious early childhood onset with no obvious triggers in the SPD case, and an abrupt adolescence onset triggered by second-time cannabis use and panic anxiety in the DPD case. Conclusions The similarities and differences in ASEs, symptomatology and developmental pathways of the two cases might be accounted for by an updated model of self-disorders. The model proposes that schizophrenia manifests as a result of a combination of early "primary"-onset ASEs, reflecting dis-turbances in early neurodevelopment, and later occurring, "secondary" ASEs of a more defensive-protective character. In line with this, the DPD case may be characterized only by secondary ASEs and thus better protected against psychotic decompensation than the SPD case, tentatively affected by a combination of primary and secondary ASEs.
```

### Paper 43/44 — `P-B750F1D4C4`
- **paper_id:** `P-B750F1D4C4`
- **Title:** Whatever Next and Close to My Self-The Transparent Senses and the "Second Skin": Implications for the Case of Depersonalization
- **Authors:** Ciaunica A, Roepstorff A, Fotopoulou AK, Petreca B (2021) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Depersonalization (DPDR))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In his paper "Whatever next? Predictive brains, situated agents, and the future of cognitive science," Andy Clark seminally proposed that the brain's job is to predict whatever information is coming "next" on the basis of prior inputs and experiences. Perception fundamentally subserves survival and self-preservation in biological agents, such as humans. Survival however crucially depends on rapid and accurate information processing of what is happening in the here and now. Hence, the term "next" in Clark's seminal formulation must include not only the temporal dimension (i.e., what is perceived now ) but also the spatial dimension (i.e., what is perceived here or next-to-my-body). In this paper, we propose to focus on perceptual experiences that happen "next," i.e., close-to-my-body. This is because perceptual processing of proximal sensory inputs has a key impact on the organism's survival. Specifically, we focus on tactile experiences mediated by the skin and what we will call the "extended skin" or "second skin," that is, immediate objects/materials that envelop closely to our skin, namely, clothes. We propose that the skin and tactile experiences are not a mere border separating the self and world. Rather, they simultaneously and inherently distinguish and connect the bodily self to its environment. Hence, these proximal and pervasive tactile experiences can be viewed as a "transparent bridge" intrinsically relating and facilitating exchanges between the self and the physical and social world. We conclude with potential implications of this observation for the case of Depersonalization Disorder, a condition that makes people feel estranged and detached from their self, body, and the world.
```

### Paper 44/44 — `P-A1F7A8194B`
- **paper_id:** `P-A1F7A8194B`
- **Title:** Ventrolateral prefrontal cortex repetitive transcranial magnetic stimulation in the treatment of depersonalization disorder: A consecutive case series
- **Authors:** Jay EL, Nestler S, Sierra M, McClelland J et al. (2016) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Depersonalization (DPDR) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Case reports and an open trial have reported promising responses to repetitive transcranial magnetic stimulation (rTMS) to prefrontal and temporo-parietal sites in patients with depersonalization disorder (DPD). We recently showed that a single session of rTMS to the ventrolateral prefrontal cortex (VLPFC) was associated with a reduction in symptoms and increase in physiological arousal. Seven patients with medication-resistant DSM-IV DPD received up to 20 sessions of right-sided rTMS to the VLPFC for 10 weeks. Stimulation was guided using neuronavigation software based on participants' individual structural MRIs, and delivered at 110% of resting motor threshold. A session consisted of 1Hz repetitive TMS for 15min. The primary outcome measure was reduction in depersonalization symptoms on the Cambridge Depersonalization Scale (CDS). Secondary outcomes included scores on the Beck Depression Inventory (BDI) and Beck Anxiety Inventory (BAI). 20 sessions of rTMS treatment to right VLPFC significantly reduced scores on the CDS by on average 44% (range 2-83.5%). Two patients could be classified as "full responders", four as "partial" and one a non-responder. Response usually occurred within the first 6 sessions. There were no significant adverse events. A randomized controlled clinical trial of VLPFC rTMS for DPD is warranted.
```
