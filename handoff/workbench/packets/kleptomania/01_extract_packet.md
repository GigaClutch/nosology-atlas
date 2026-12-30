# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`kleptomania`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/kleptomania/01_extractions.json`
- **Papers in Packet:** 35 (including 16 scouted landmarks) across 13 disciplines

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

# TARGET DIAGNOSIS: Kleptomania (`kleptomania`)
- **Status:** `core_dsm_icd` | **Cluster:** `impulse_disruptive` | **Prevalence:** ~0.3–0.6% general population
- **DSM-5-TR:** F63.2 | **ICD-11:** 6C72 | **HiTOP:** Disinhibited Externalizing
- **Summary:** Recurrent failure to resist impulses to steal objects not needed for personal use or monetary value; classic historical case at the law-psychiatry boundary.
- **Total Corpus Surveyed:** 64 works | **Core Packet:** 35 works across 13 disciplines
- **Relevance Mix:** comorbidity_interface: 4, core_primary: 30, manifestation_subtopic: 1
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Bioethics & Mental Health Law: 2, Clinical Psychology: 2, Cognitive Psychology & Science: 2, Critical Psychiatry: 3, Epidemiology: 1, Genetics & Genomics: 1, History of Psychiatry: 3, Neuroscience: 2, Philosophy of Psychiatry: 1, Psychiatry & Clinical Medicine: 15, Psychopharmacology: 1, Sociology: 1

Write ONLY the valid JSON array to: `outputs/kleptomania/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/35 — `P-9E3AF3FB49`
- **paper_id:** `P-9E3AF3FB49`
- **Title:** Comorbidity in hoarding disorder
- **Authors:** Randy O. Frost, Gail S. Steketee, David F. Tolin (2011) · **Venue:** Depression and Anxiety
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (hoarding disorder) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 477 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Hoarding Disorder (HD) is currently under consideration for inclusion as a distinct disorder in DSM-5 (1). Few studies have examined comorbidity patterns in people who hoard, and the ones that have suffer from serious methodological shortcomings including drawing from populations already diagnosed with obsessive compulsive disorder (OCD), using outdated definitions of hoarding, and relying on inadequate assessments of hoarding. The present study is the first large-scale study (n=217) of comorbidity in a sample of people meeting recently proposed criteria for hoarding disorder (1) and relying on validated assessment procedures. The HD sample was compared to 96 participants meeting criteria for OCD without HD. High comorbidity rates were observed for major depressive disorder (MDD) as well as acquisition-related impulse control disorders (compulsive buying, kleptomania, and acquiring free things). Fewer than 20% of HD participants met criteria for OCD, and the rate of OCD in HD was higher for men than women. Rates of MDD and acquisition-related impulse control disorders were higher among HD than OCD participants. No specific anxiety disorder was more frequent in HD, but social phobia was more frequent among men with HD than among men with OCD. Inattentive ADHD was diagnosed in 28% of HD participants and was significantly more frequent than among OCD participants (3%). These findings form important base rates for developing research and treatments for hoarding disorder.

METHODS:
ParticipantsHoarding participants with “a large amount of clutter, trouble using rooms in the home, difficulty throwing things away” were recruited from health and mental health clinic settings, newspaper and informational websites, and through investigator media appearances. Given the acknowledged limited insight among people with HD (35), these recruitment strategies were intended to secure a representative sample of HD participants who might not seek treatment. OCD participants were recruited from anxiety and mental health clinic settings, as well as media and advertisements. Mental health clinics were the major referral source (50%), followed by media and advertisements (41%) and referrals by family or friends who knew about the study (9%). Groups did not differ significantly on referral sources, ChiSq (2) =2.5, p = .29.All participants were 18 or older. Consistent with current proposed DSM-5 criteria for hoarding (1), inclusion in the HD group required interviewer ratings of moderate or greater clutter, difficulty discarding, and either distress or impairment from hoarding on the Hoarding Rating Scale Interview. In addition, the clutter and difficulty discarding could not be attributed to another OCD symptom (e.g., contamination, checking). The authors trained the interviewers to administer the HRS-Interview and served as consultants to resolve any diagnostic questions. To study hoarding in the context of other disorders, we did not require HD to be the primary diagnosis and non-hoarding symptoms of OCD were permitted. OCD participants had a DSM-IV diagnosis of OCD (non-hoarding) as their primary (most severe) problem; concurrent hoarding symptoms were required to be below moderate levels (not qualify for HD group) based on the HRS Interview.Study candidates were excluded if they (a) reported suicidal ideation or other risk factors requiring immediate attention, (b) had current psychotic symptoms, (c) reported substance abuse or dependence within the past 3 months, or (d) showed significant cognitive impairment such as mental retardation or dementia (assessed using the Orientation-Memory-Concentration Test (36)) that could compromise their ability to provide informed consent or complete the assessments. Excluded from the study were 44 people whose symptoms were judged to be subclinical (30 HD and 14 OCD), 26 for whom OCD was not their primary diagnosis, and 12 with comorbid exclusionary diagnoses (e.g., psychosis, substance abuse, etc.).The final sample of 313 HD and OCD participants (see Figure 1) was 67.7% women; 85.6% identified as white, 7.7% African American, 2.6% Asian American, 1.0% American Indian or Alaska Native, and 2.2% His
```

### Paper 2/35 — `P-1461B65E16`
- **paper_id:** `P-1461B65E16`
- **Title:** Behavioral economic profiles in theft recidivists with and without kleptomania
- **Authors:** Yukiori Goto, Satoshi Yoshino, Chikara Kita, Moojun Won et al. (2026) · **Venue:** Frontiers in Psychology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
IntroductionRecurrent theft, such as shoplifting, is a devastating social problem that poses a significant economic burden on society. However, the neurobehavioral mechanisms underlying such criminal offenses remain barely understood. Here we investigated the behavioral economic profiles of theft recidivists (TR) with and without kleptomania.MethodsTo identify the decision-making processes underlying stealing behaviors, the hypothetical purchase task and the balloon analogue risk task (BART) structured with gain and loss frames were administered, along with concurrent measurement of prefrontal cortex (PFC) activity during the BART using functional near-infrared spectroscopy.ResultsTR with kleptomania demonstrated heightened loss aversion and price sensitivity (elasticity) compared to TR without kleptomania and control subjects with no criminal records, with a significant correlation between these factors, suggesting that heightened loss aversion may contribute to higher elasticity. Moreover, the relative loss-to-risk aversion ratio was found to be positively and negatively associated with the right and left PFC, respectively, leading us to hypothesize that an imbalance between left and right PFC activity might be involved in the altered behavioral economic profiles.DiscussionThese findings challenge the conventional view of theft as reward-seeking behavior, hypothesizing that an abnormally inflated fear of monetary loss may play a role in recurrent urges for stealing of no value or personal use in kleptomania, especially when kleptomania is considered under the framework of addiction.

INTRODUCTION:
While many property offenses are driven by economic disparity, rational-actor profit seeking, or structural inequalities, a distinct and fundamentally different subset of recurrent theft could be driven by psychiatric conditions, most notably kleptomania, an impulse control disorder, yet recently suggested to share features with addictive disorders (Grant, 2006). Unlike profit-driven theft, kleptomania involves stealing items of little to no personal or financial value, rendering traditional penal deterrents highly ineffective. Kleptomania was initially identified over 200 years ago; since then, however, few comprehensive studies have explored its exact neurobehavioral mechanisms to date (Asaoka et al., 2025).Behavioral economics offers a framework for understanding decision-making processes, particularly how individuals evaluate potential gains and losses, based on the principles of risk and loss aversion and framing effects (Tversky and Kahneman, 1981). These economic decision-making processes have been evaluated using various behavioral tasks, including the hypothetical purchase task (HPT), which is widely used to measure operant demand and price sensitivity (Roma et al., 2017), and the balloon analogue risk task (BART), particularly when structured with framing effects for gain and loss frames, serves as a metric for quantifying risk and loss aversion (Xu et al., 2020; Schulman et al., 2022). Studies have shown that the neural mechanisms underlying risk and loss aversion are associated with the prefrontal cortex (PFC). Thus, accumulating evidence suggests that the left and right hemispheres of the PFC play asymmetric roles in mediating risk and loss aversion, with the left PFC tied to risk aversion for evaluating positive outcomes and promoting deliberate caution, whereas the right PFC is engaged in loss aversion for processing negative outcomes and threat assessment (Ye et al., 2015; Huang et al., 2017).In the context of psychiatric disorders, behavioral economic profiling has been extensively used to study addictive disorders. For instance, addiction studies utilizing the HPT have reported that the severity of addiction symptoms in affected individuals can be predicted from indices representing high and inelastic demand in the task (Gonzalez-Roz et al., 2020; Strickland and Lacy, 2020; Berry et al., 2023). The literature also indicates that individuals with substance abuse exhibit increased risk-taking, which predicts symptom severity (Canning et al., 2022), whereas other studies have demonstrated decreased loss
```

### Paper 3/35 — `P-47DFED5910`
- **paper_id:** `P-47DFED5910`
- **Title:** Bulimia: Its Incidence and Clinical Importance in Patients With Anorexia Nervosa
- **Authors:** Regina C. Casper, E D Eckert, K A Halmi, S C Goldberg et al. (1980) · **Venue:** Archives of General Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (anorexia nervosa) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 578 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Among the various eating patterns encountered in anorexia nervosa, the occurrence of bulimia (rapid consumption of large amounts of food in a short period of time) is a perplexing phenomenon, because its presence contradicts the common belief that patients with anorexia nervosa are always firm in their abstinence from food. We studied the eating habits of 105 hospitalized female patients within the context of a prospective treatment study on anorexia nervosa: 53% had achieved weight loss by consistently fasting, whereas 47% periodically resorted to bulimia. The two groups were contrasted with regard to their developmental and psychosocial history, clinical characteristics, and psychiatric symptomatology. Fasting patients were more introverted, more often denied hunger, and displayed little overt psychic distress. In contrast, bulimic patients were more extroverted, admitted more frequently to a strong appetite and tended to be older. Vomiting was frequent, and kleptomania almost exclusively present in bulimic patients, who manifested greater anxiety, depression, guilt, interpersonal sensitivity, and had more somatic complaints. This association of bulimia with certain personality features and a distinct psychiatric symptomatology suggests that patients with bulimia form a subgroup among patients with anorexia nervosa.
```

### Paper 4/35 — `P-23AF029D36`
- **paper_id:** `P-23AF029D36`
- **Title:** Kleptomania as a neglected disorder in psychiatry
- **Authors:** Julio César Torales, Israel González, João Maurício Castaldelli-Maia, Antonio Ventriglio (2020) · **Venue:** International Review of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Kleptomania is an impulse control disorder characterized by the irresistible urge to steal not for monetary gain. Since its conceptualization, this categorical diagnosis has been conflated with common beliefs regarding the social class and gender such as the idea that women are intrinsically fragile and that people in the middle class were unlikely to commit theft. Also, its use has been controversial in the medical and forensic fields. This review of the literature will provide a historical excursus through the definitions of the syndrome and summarize the available pharmacological and psychotherapeutic options for its treatment. Currently, there is a lack of systematic studies regarding the clinical characteristics of kleptomania and its treatment options for practical standardized approaches.
```

### Paper 5/35 — `P-70923DDC42`
- **paper_id:** `P-70923DDC42`
- **Title:** Pertanggungjawaban Tindak Pidana Pencurian yang Dilakukan oleh Seorang Kleptomania
- **Authors:** Komang Sutriani, Ida Ayu Putu Widiati, Ni Made Sukaryati Karma (2022) · **Venue:** Jurnal Preferensi Hukum
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Kleptomania is a condition in which an individual has control problems within himself to take. The mindset here is not only crazy people who are annoyed with reason and mind but also various psychological diseases. There are several cases of frequent thefts caused by kleptomaniac sufferers and in this case a research objectives are formulated, namely regulating the crime of theft committed by a kleptomaniac and criminal liability for the crime of theft committed by a kleptomaniac. This research is a normative legal research with a case and legislation approach. The technique of collecting legal materials that the author uses in this research is a literature study. Sources of legal materials used are primary and secondary legal sources. The legal material analysis technique used is descriptive technique. The findings of this study reveal that cases like this have been regulated in Article 44 paragraph (1) of the Criminal Code. The results from the assessment of the perpetrator at a specialist doctor can be used as legal evidence, to be considered by the judge in determining whether the perpetrator is then placed in a mental health polyclinic or not. in recovery.
```

### Paper 6/35 — `P-9158D42027`
- **paper_id:** `P-9158D42027`
- **Title:** Kleptomania: 4 Tips for better diagnosis and treatment
- **Authors:** Kevin M. Simon, Tasia York, Yohanis Anglero‐Diaz (2020) · **Venue:** Current Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Kleptomania (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Pearls K leptomania is characterized by a recurrent failure to resist impulses to steal objects that are not needed for personal use or their monetary value. 1 It is a rare disorder; an estimated 0.3% to 0.6% of the general population meet DSM-5 criteria for kleptomania (Table 1). 1 Kleptomania usually begins in early adolescence and is more common among females than males (3:1). 1 Although DSM-5 does not outline how long symptoms need to be present for patients to meet the diagnostic criteria, the disorder may persist for years, even when patients face legal consequences.1 Due to the clinical ambiguities surrounding kleptomania, it remains one of psychiatry's most poorly understood diagnoses 2 and regularly goes undiagnosed and untreated. Here we provide 4 tips for better diagnosis and treatment of this condition.
```

### Paper 7/35 — `P-0D1A006668`
- **paper_id:** `P-0D1A006668`
- **Title:** The Emergence of Kleptomania in Children and How to Cope with Therapy
- **Authors:** Birnabas Buzsik, Klainheisler Foila (2021) · **Venue:** Interdisciplinary Journal Papier Human Review
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
kleptomania in children, signs and triggers of kleptomania in children, and Overcoming Kleptomania in Children. Since committing fraud, the kid would, on the whole, feel satisfied. Kleptomania is often linked to depression or obsessive-compulsive behavior. Kleptomaniacs steal on the spur of the moment, with little prior planning. Kleptomania is caused by a chemical imbalance in the brain that occurs during a head injury. Several approaches to overcoming kleptomania in children can be used, including parental approaches, Islamic approaches, talking to a psychiatrist, giving the child love and encouragement, including the child in athletic activity, psychotherapy and Rational Emotive Counseling, and opioid rehab against the child to discourage the offender from being more serious.
```

### Paper 8/35 — `P-5F949FB680`
- **paper_id:** `P-5F949FB680`
- **Title:** Kleptomania Induced by Venlafaxine
- **Authors:** Kumi Sakurada, Masashi Nibuya, Kazuo Yamada, Seishu Nakagawa et al. (2021) · **Venue:** Case Reports in Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Introduction. Kleptomania is an impulse-control disorder that results in an irresistible urge to steal. It is often observed as a comorbidity in patients undergoing pharmacological treatment for Parkinson's disease. Recurrent shopliftings are also observed in the clinical course of frontotemporal dementia. Case Presentation. After successful treatment of severe depression with venlafaxine at a dose of 225 mg/day, a 54-year-old euthymic female patient exhibited recurrent stealing behavior. After the diagnostic exclusion of frontotemporal dementia, kleptomania induced by venlafaxine administration was suspected. The symptoms of kleptomania disappeared with the gradual decrease in the venlafaxine dosage to 37.5 mg/day. Discussion. Venlafaxine is a dual serotonin-norepinephrine reuptake inhibitor. We considered two possible mechanisms to explain the pathophysiology of kleptomania in the present case: (1) increased dopaminergic neural transmission due to the inhibited dopamine reuptake by the norepinephrine transporter with a high dose of venlafaxine or (2) enhanced serotonergic neural transmission by the inhibition of serotonin reuptake by venlafaxine. In past studies, five cases of impulse-control disorder induced by selective serotonin reuptake inhibitors have been reported. This is the fourth report of venlafaxine-induced kleptomania and highlights the importance of considering the possibility of a rare side effect of kleptomania induced by antidepressant.

1. INTRODUCTION:
Kleptomania has been categorized as an impulse-control disorder since the Diagnostic and Statistical Manual 3rd edition (DSM-III). An association has been indicated between kleptomania and affective spectrum disorders [1] and between kleptomania and obsessive-compulsive disorders [2]. Shoplifting and pathological gambling have often been indicated in patients with Parkinson's disease during prodopamine administration [3]. In addition, antisocial behaviors, including recurrent shoplifting, have also been observed in frontotemporal dementia (FTD) [4].The present report discusses the emergence of symptoms of kleptomania in a 54-year-old female patient with depression being treated with venlafaxine. We considered two possible mechanisms associated with enhanced dopaminergic and serotonergic neural transmission after excluding possible comorbidity of FTD and a mood shift into a hypomanic or manic state from a depressive state.

2. CASE PRESENTATION:
A 54-year-old female patient with increased anxiety and agitation was admitted to our psychiatric unit. She exhibited depressive mood, anhedonia, easy fatigability, headache, neck pain, appetite loss, and insomnia and insisted that she had no money to pay to the hospital. For the treatment, we gradually increased the dose of venlafaxine from 37.5 mg/day to 225 mg/day. After successful treatment of her major depression with venlafaxine at an oral dose of 225 mg/day for 10 weeks, the dose of venlafaxine had been maintained at 225 mg/day. She newly exhibited recurrent stealing behavior of food and electronic apparatus and destroyed drawings of other inpatients from the time point of 12 weeks after the administration of 225 mg/day venlafaxine. The stolen objects were not used and were discarded immediately. Maximum administration of 225 mg/day venlafaxine was terminated a month after the exacerbation of her stealing behavior. Repetitive shoplifting of items of little value to her was observed even after her discharge until the dosage of venlafaxine was decreased to 37.5 mg/day. The frequency of shopliftings was gradually decreased while the dose was titrated from 225 to 37.5 mg/day. The recurrence was not observed in the follow-up period of 6 months. She described the inability to resist the compulsion to steal useless objects and the stress release after the theft. Although increased appetite, especially for sweet food was observed concurrently after her recovery from depression, increased behavioral activity and sleep disturbance were not detected, and she was diagnosed with a euthymic mood. She had no history of physical diseases, had worked as a teacher in a public elementary school for 30 years, and had
```

### Paper 9/35 — `P-F400BBB777`
- **paper_id:** `P-F400BBB777`
- **Title:** Borderline personality disorder in Trichotillomania and skin picking disorder: a survey study
- **Authors:** Jon E Grant, Madison Collins, Samuel R Chamberlain (2024) · **Venue:** BMC psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (borderline personality disorder) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundComorbidity studies in trichotillomania and skin picking disorder (known as Body-Focused Repetitive Behaviors, BFRBs) have traditionally not examined rates of borderline personality disorder. When it co-occurs, borderline personality disorder may necessitate different treatment approaches and if untreated may interfere with the response to the treatment for trichotillomania or skin picking disorder. The objectives of this study were to (1) examine the rate of co-occurring borderline personality disorder in BFRBs; and (2) explore associations between co-occurring borderline personality disorder and relevant clinical characteristics (such as demographic features, BFRB symptom severity, lifetime history of suicide attempt[s], levels of dissociation, and other comorbidities including impulsive conditions that are often unmeasured in studies).MethodsAdults with skin picking disorder, trichotillomania, or both completed an online survey. The survey was comprised of demographic and clinical questions, plus instruments to measure for probable borderline personality disorder, as well as BFRB severity, dissociation, impulse control conditions (including BFRBs), and alcohol use disorder. Each participant also completed questions about previous formal mental health diagnoses.ResultsOf the 281 adults with BFRBs (n = 105 with skin picking disorder; 93 with trichotillomania, and 82 with both disorders), 105 (37.4%) screened positive for a probable diagnosis of borderline personality disorder. Participants screening positive for probable borderline personality disorder reported significantly worse pulling and picking symptoms (p < .001), higher rates of dissociation (p < .001), and were significantly more likely to report lifetime suicide attempts (p < .001) and to endorse co-occurring alcohol problems (p < .001), compulsive buying disorder (p < .001), gambling disorder (p < .001), compulsive sexual behavior (p < 001), and kleptomania (p = .005).ConclusionsThese data suggest relatively high rates of borderline personality disorder in people with BFRBs, in turn linked to more severe psychopathology and elevated lifetime suicide attempt risk. Perhaps the comorbidity with borderline personality disorder reflects a possible subtype of these behaviors that is more impulsive and may necessitate different treatment approaches.

INTRODUCTION:
Trichotillomania and skin picking disorder have been discussed in the medical literature for centuries and yet have seemingly defied easy understanding regarding how best to conceptualize them and, relatedly, to develop effective treatment approaches. One potentially important approach to better understand these disorders, and possibly develop more effective or tailored treatments, is by a more thorough examination of co-occurring conditions. Comorbidity studies in trichotillomania and skin picking disorder have generally found that these two disorders often co-occur with a range of other psychiatric disorders including obsessive-compulsive disorder (OCD) [1], attention deficit hyperactivity disorder (ADHD), mood disorders, anxiety disorders, post-traumatic stress disorder, and impulse control disorders [2–10]. What is less studied however is the rate of personality disorders among those with trichotillomania and skin picking disorder. This may have clinical importance as the co-occurrence of a personality disorder may impact clinical features, risk of suicide attempts, and potentially have a negative effect on the treatment outcome of the primary disorder [11, 12].Trichotillomania and skin picking disorder have long been associated with significant comorbid affective symptoms, and affective variables are often cited as a cue to pulling/picking, a reinforcer of the behaviors, and/or a variable that maintains the behaviors [13]. Reductions in anxiety and tension after pulling/picking often seem to function as negative and positive reinforcers for hair pulling and skin picking. Studies have found that affective regulation seems to underpin many episodes of pulling and picking [13]. Thus, particularly important to trichotillomania and skin picking disorder may be the comorbidity with borderl
```

### Paper 10/35 — `P-C4709540EC`
- **paper_id:** `P-C4709540EC`
- **Title:** Kleptomania: a case series
- **Authors:** Bharat Saluja, Lai Gwen Chan, Dani Dhaval (2014) · **Venue:** Singapore medical journal
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Kleptomania is an enigmatic condition and is among the very few psychiatric disorders in which crime is medicalised and used as a legal defence. The scientific literature on kleptomania is scarce. Early literature and recent studies have shown a female preponderance, with an early age of onset of stealing in people with comorbid personality disorder(s). In a retrospective review of the case notes of theft offenders who had forensic psychiatric evaluations performed in a one-year period in 2010 at the Institute of Mental Health, Singapore, we found three patients who were diagnosed with kleptomania. In this report, we describe the pertinent clinical and sociodemographic characteristics, as well as the diagnostic issues of kleptomania in relation to the three cases.
```

### Paper 11/35 — `P-2D564B66D9`
- **paper_id:** `P-2D564B66D9`
- **Title:** Is obsessive-compulsive disorder an anxiety disorder, and what, if any, are spectrum conditions? A family study perspective
- **Authors:** O J Bienvenu, J F Samuels, L A Wuyek, K-Y Liang et al. (2012) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (obsessive-compulsive disorder) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 115 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Background:Experts have proposed removing obsessive-compulsive disorder (OCD) from the anxiety disorders section and grouping it with putatively related conditions in DSM-5. The current study uses comorbidity and familiality data to inform these issues.Methods:Case family data from the OCD Collaborative Genetics Study (382 OCD-affected probands and 974 of their first-degree relatives) were compared with control family data from the Johns Hopkins OCD Family Study (73 non-OCD-affected probands and 233 of their first-degree relatives).Results:Anxiety disorders (especially agoraphobia and generalized anxiety disorder), cluster C personality disorders (especially obsessive-compulsive and avoidant), tic disorders, somatoform disorders (hypochondriasis and body dysmorphic disorder), grooming disorders (especially trichotillomania and pathological skin picking), and mood disorders (especially unipolar depressive disorders) were more common in case than control probands; while the prevalences of eating disorders (anorexia and bulimia nervosa), other impulse control disorders (pathological gambling, pyromania, kleptomania), and substance dependence (alcohol or drug) did not differ between the groups. The same general pattern was evident in relatives of case versus control probands. Results in relatives did not differ markedly when adjusted for demographic variables and proband diagnosis of the same disorder; though the strength of associations was lower when adjusted for OCD in relatives. Nevertheless, several anxiety, depressive, and putative OCD-related conditions remained significantly more common in case than control relatives when adjusting for all of these variables simultaneously.Conclusions:On the basis of comorbidity and familiality, OCD appears related both to anxiety disorders and to some conditions currently classified in other sections of DSM-IV.

INTRODUCTION:
Experts have proposed removing obsessive-compulsive disorder (OCD) from the anxiety disorders section and grouping it with putatively related conditions in DSM-5 (Hollander et al., 2008); this remains controversial (Storch et al., 2008). Proposed OCD-related conditions include obsessive-compulsive personality disorder (OCPD), tic disorders, hypochondriasis, body dysmorphic disorder (BDD), trichotillomania and other grooming disorders, eating disorders, pathological gambling (PG), and other impulse control disorders, including substance dependence (Hollander et al., 2008).OCD is familial [e.g., (do Rosario-Campos et al., 2005, Fyer et al., 2005, Grabe et al., 2006, Hanna et al., 2005, Nestadt et al., 2000, Pauls et al., 1995)], and this familiality appears mainly due to genetic influences (van Grootheest et al., 2005). Finding that certain conditions are highly comorbid with and familially related to OCD may suggest a genetic relationship between OCD and these other conditions that could inform nosology. The current study examines how commonly anxiety disorders, related personality disorders, and putative “spectrum” conditions occur in OCD-affected probands and their first-degree relatives, compared with control probands/relatives. A higher prevalence of anxiety disorders and related personality disorders in OCD-affected probands and their relatives would support retention of OCD within the anxiety disorders section in DSM-5. A higher prevalence of putative OCD-related conditions in OCD-affected probands and their relatives would support acknowledgement of “OCD spectrum conditions” in DSM-5, whether or not OCD is retained in the anxiety disorders section.Previous controlled OCD comorbidity and family studies (Bienvenu et al., 2000, Black et al., 1994, Black et al., 1992, Black et al., 1993, Carter et al., 2004, do Rosario-Campos et al., 2005, Fyer et al., 2005, Grados et al., 2001, Jaisoorya et al., 2003, Nestadt et al., 2001, Pauls et al., 1995, Samuels et al., 2000, Torres and Del Porto, 1995) are summarized in Table 1. Results of these studies suggest that some anxiety disorders (esp. generalized anxiety disorder or GAD) are relatively common in persons with OCD and their first-degree relatives. Cluster C (“anxious cluster”) personality disorders (Bie
```

### Paper 12/35 — `P-A52C2D9F75`
- **paper_id:** `P-A52C2D9F75`
- **Title:** Fetishistic Disorder and Kleptomania
- **Authors:** Hanny Soraya, Elmeida Effendy, Mustafa Mahmud Amin (2021) · **Venue:** Open Access Macedonian Journal of Medical Sciences
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Recently cases of fetishistic disorder have often occurred in Indonesia. And also usually these cases are often accompanied by other disorders, one of which is kleptomania. Nowadays, Fetishtic disorder becomes one of the psychiatrist’s concerns. The psychiatrist’s main role is to diagnose, provide care to patients, and reduce personal distress. AIM: The purpose of this case report is to determine the symptoms and diagnosis of Fetishistic Disorder and Kleptomania. CASE REPORT: A 26-year-old man, working as a freelance, unmarried, and currently living in a packed neighborhood, arrested by the police and brought for psychiatric examination. The man charged with stealing a lot of clothes from his neighbors. When his house investigated, the police found over 50 pieces of women’s clothing and old underwear. CONCLUSION: There has been a lot of controversy about fetishistic disorder and kleptomania and has recently become a concern for psychiatric cases. One of the triggers can occur fetishistic disorder due to sexual harassment. Really do a deeper examination using instruments and perform therapy as quickly as possible. Therapy options that can be carried out include cognitive behavioral therapy, antipsychotic medications, and sensitization therapy.
```

### Paper 13/35 — `P-5DAFC17BBA`
- **paper_id:** `P-5DAFC17BBA`
- **Title:** Pengalaman individu dengan riwayat kleptomania
- **Authors:** Reti Oktania, Winarini Wilman D. Mansoer (2020) · **Venue:** Jurnal Psikologi Ulayat
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Kleptomania (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Kleptomania is an impulse control disorder characterized by a recurrent failure in resisting the impulse to steal objects, which are unnecessary for personal use, regardless of their monetary value. This study aims to discover the experience of individuals with kleptomania symptoms. To better understand the phenomenon, this study was conducted in two stages: an autoethnography study of the researcher’s own experience and a phenomenological study to two participants. Both studies suggested that the onset of kleptomania behavior of all participants emerged since childhood period and that participants had disharmonious family background. Six themes that were perceived differently by each participant were disappointment to their parents, sense of desperation, uncontrolled drive to steal, perceived shame, sense of unsatisfaction, and willingness to improve self. Those themes were then concluded into three major themes: family background, participant’s internal dynamics, and the decision to improve self. Abstrak — Kleptomania merupakan sebuah gangguan yang dikarakteristikkan dengan adanya dorongan untuk melakukan tindakan mencuri benda-benda tidak dibutuhkan dan tidak menguntungkan. Dorongan tersebut muncul tak tertahankan dan terjadi berulang kali. Penelitian ini bertujuan untuk menggali bagaimana individu yang pernah menampilkan gejala kleptomania memaknai pengalaman terkait perilaku kleptomanianya. Untuk memahami fenomena tersebut dengan lebih mendalam, penelitian ini dilakukan dalam dua tahap, yaitu studi autoetnografi terhadap diri peneliti sendiri dan studi fenomenologi terhadap dua orang partisipan. Hasil kedua studi menunjukkan bahwa seluruh partisipan memunculkan perilaku kleptomania sejak usia anak-anak dan menunjukkan latar belakang keluarga yang tidak harmonis. Terdapat enam tema yang dimaknai secara berbeda antar partisipan, yaitu: kekecewaan kepada orang tua, perasaan putus asa, dorongan yang kuat, perasaan malu, perasaan tidak pernah puas, dan keinginan untuk memperbaiki diri. Enam tema tersebut kemudian disimpulkan menjadi tiga tema besar, yaitu: latar belakang keluarga, dinamika internal partisipan, dan keputusan untuk memperbaiki diri.
```

### Paper 14/35 — `P-CF612C2A5B`
- **paper_id:** `P-CF612C2A5B`
- **Title:** Kleptomania, a symptom of depression or frontotemporal dementia?
- **Authors:** Cvjetković Bošnjak Miroslav Mina, Vejnović Tihomir Ana-Marija, Živanović Vojislav Olga, Milana Okanovic et al. (2021) · **Venue:** World Journal of Biology Pharmacy and Health Sciences
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `neuroscience` | **Track:** `philosophy_epistemology` | **Design Hint:** `neuroimaging` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Three patients were presented in order to make differential diagnosis between affective disorder and dementia. All patients have diagnosis of affective disorder and they were in stable remission under antidepressive therapy. When pathological stealing occurred, there was a diagnostic dilemma: is it a new manifestation of affective disorder, rare side effect of serotonergic antidepressants or symptom of dementia. Neuroimaging methods, as well as neuropsychological testing identified that in these patients other symptoms of prefrontal dementia also existed. Frontotemporal dementia (FTD) is frequently misdiagnosed with depression, and so far, inadequately treated with higher doses of antidepressants. Such therapy could worsen clinical feature. These patients were successfully treated with combination of memantine and low doses of serotonergic antidepressants. In the future, multicentric investigation should be conducted to confirm effective therapeutic combination of psychopharmacs in cases of pathological stealing in FTD.
```

### Paper 15/35 — `P-D389C4F90B`
- **paper_id:** `P-D389C4F90B`
- **Title:** LEGAL RESEARCH PROGRESS ON THEFT FETISH
- **Authors:** Martin D. Naeimi (2024) · **Venue:** World Journal of Sociology and Law
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (4 mentions))
- **Discipline Hint:** `epidemiology` | **Track:** `philosophy_epistemology` | **Design Hint:** `epidemiological_cohort` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Kleptomania is an impulse control disorder characterized by repeated, uncontrollable impulses to steal and a lack of understandable motives for stealing. The disease not only causes suffering to patients, but also raises complex legal issues. However, there is currently insufficient understanding and research on kleptomania at home and abroad, and there is a lack of effective treatment and intervention measures. This article reviews the research progress on the diagnostic criteria, epidemiology, classification, assessment tools, treatment, and legal issues of kleptomania, and discusses its generation mechanism and treatment methods, in order to better understand kleptomania and understand its related legal issues for reference.
```

### Paper 16/35 — `P-BC8AE67491`
- **paper_id:** `P-BC8AE67491`
- **Title:** A Case of Kleptomania in Adults: How to Diagnose and Treat It
- **Authors:** David Erickson Simanjuntak, Mustafa Mahmud Amin (2023) · **Venue:** Advances in Health Sciences Research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
According to the ICD-10 criteria, kleptomania is a rare disorder that affects between 0.3 and 0.6% of the general population. This disorder usually manifests in early adolescence and is more common in women than men (3:1). It is one of the least known mental illnesses and is frequently underdiagnosed due to its clinical ambiguity. A 45-year-old married man with two children who worked as a security guard at factory X frequently wants to pick up things from work even when he does not need them. He has been experiencing this problem for three years, and after telling his superiors, he decided to consult a psychiatrist. Kleptomania is a disabling disorder of impulse control, and patients need prompt diagnosis and better standards of treatment. Additionally, it is currently an underrated disorder. The care of individuals with this clinical condition may be improved with a greater understanding of this diagnosis and studies for its treatment.
```

### Paper 17/35 — `P-D1E76E3A72`
- **paper_id:** `P-D1E76E3A72`
- **Title:** Cognitive and behavioral features on the process of kleptomania
- **Authors:** Yuka Asami, Kazutaka Nomura, Hironori Shimada, Hiroyo Ohishi et al. (2021) · **Venue:** The Japanese journal of psychology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Kleptomania (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The present study aimed to clarify the cognitive and behavioral features of the process from the onset of stealing to the development of kleptomania. We also analyzed the differences between kleptomania and shoplifting for personal gain. Semi-structured interviews were conducted with 25 participants (15 patients with kleptomania, 4 shoplifters, and 6 with other addictions). An analysis based on a modified grounded theory approach (M-GTA) revealed 24 concepts and 5 categories. We identified four stages of the process of kleptomania. The stages were “first theft,” “increasing frequency of stealing,” “pathological stealing” where the act of stealing was more beneficial than the stolen goods, followed by “automatic stealing” whenever they steal automatically in their favorite stores. We identified “breaking dependence on stealing” as the fifth category. In contrast, shoplifters for personal gain did not move into “pathological stealing.” Thus, it is assumed that the development of kleptomania involves a series of processes from starting to steal to addiction, then, it is assumed to enter a dependent stage from the stage of “pathological stealing.”
```

### Paper 18/35 — `P-D15C3B8F55`
- **paper_id:** `P-D15C3B8F55`
- **Title:** Kleptomania Disorder
- **Authors:** Kulandai Therese (2024) · **Venue:** International Journal For Multidisciplinary Research
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Kleptomania, characterized by an irresistible urge to steal without need or financial gain, is a rare but serious impulse control complaint affecting 0.3% to 0.6% of individualities. Alongside its bracket as an obsessive robbery complaint, kleptomania shares features with other impulse control diseases like pyromania, intermittent explosive complaint, pathological gambling, and trichotillomania. Its etiology involves a complex interplay of factors including brain structure, chemistry, and co-occurring internal health conditions. Opinion generally relies on DSM- 5 criteria and technical assessments like the Kleptomania Symptoms Assessment Scale. Treatment modalities encompass pharmacotherapy, cognitive behavioural remedy, and tone- help groups, although standard protocols remain fugitive. Managing strategies emphasize understanding triggers, clinging to treatment plans, and seeking support from loved bones. Left unaddressed, kleptomania can lead to severe particular, legal, and fiscal impacts. Beforehand recognition and intervention by healthcare professionals are pivotal in mollifying the significant societal costs associated with kleptomania. Further exploration is demanded to explore effective treatment approaches, particularly in comparison to being specifics and psychotherapies.
```

### Paper 19/35 — `P-1105DD514B`
- **paper_id:** `P-1105DD514B`
- **Title:** Challenges in Diagnosis and Treatment: A Case Presentation of Kleptomania
- **Authors:** Aslı Enzel Koç, Ezgi Selçuk Özmen, Çiçek Hocaoğlu (2025) · **Venue:** Turkiye Klinikleri Journal of Case Reports
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Kleptomania (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Kleptomania is characterized by recurrent stealing, more commonly observed in women. In kleptomania, the act of stealing is egodystonic and causes stress to the individual. Its etiology has been approached through various psychodynamic and neurobiological perspectives. Although it is classified as an impulse control disorder, it is emphasized that it is associated with mood disorders. Stealing behavior can serve as a representation of reclaiming the losses experienced throughout childhood. This article seeks to enrich the literature by discussing a female patient with a history of multiple losses who presented with depression at a psychiatric clinic and demonstrated kleptomaniac tendencies during the interviews. This case report emphasizes the multidimensional nature of kleptomania, as well as the difficulties in its differential diagnosis and treatment.
```

### Paper 20/35 — `P-38B2C5C116`
- **paper_id:** `P-38B2C5C116`
- **Title:** The Invention of Kleptomania
- **Authors:** Elaine S Abelson (1989) · **Venue:** Signs
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 45 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that 'kleptomania' was a quasi-medical term used to define gender- and class-based notions of theft as department stores grew. Stresses the role of nineteenth-century doctors in shaping those definitions. Only the opening pages were seen.
```

### Paper 21/35 — `P-FCA79E4B63`
- **paper_id:** `P-FCA79E4B63`
- **Title:** Gender, Medicine, and Consumer Culture in Victorian England: Creating the Kleptomaniac
- **Authors:** Tammy C. Whitlock (1999) · **Venue:** Albion A Quarterly Journal Concerned with British Studies
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that gender ideology and medical science were shaped to solve a commercial and legal problem. Women helped build the image of female shoplifters as ill rather than greedy, or denied their crimes.
```

### Paper 22/35 — `P-48D0C0DF10`
- **paper_id:** `P-48D0C0DF10`
- **Title:** The Kleptomania Diagnosis: Bourgeois Women and Theft in Late Nineteenth-Century France
- **Authors:** O'Brien, Patricia (1983) · **Venue:** Journal of Social History
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Kleptomania (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Published in volume 17 (Fall 1983), 65-77. A later paper cites it for the close link between class and the diagnosis; the article itself was not seen.
```

### Paper 23/35 — `P-5E2B65D45C`
- **paper_id:** `P-5E2B65D45C`
- **Title:** Stealing Femininity: Department Store Kleptomania as Sexual Disorder
- **Authors:** Camhi, Leslie (1993) · **Venue:** differences: A Journal of Feminist Cultural Studies
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examines how thefts by women in nineteenth-century Paris were attributed to female sexual disorder. Sets this beside the origins of psychoanalysis in male doctors' accounts of women patients. Only the abstract and opening were seen.
```

### Paper 24/35 — `P-DA041519C3`
- **paper_id:** `P-DA041519C3`
- **Title:** Menstrual Monster or Criminal Lady?: Ella Castle, Biopower, and the Plight of the Female Kleptomaniac in Late 19th Century America
- **Authors:** Teske, Grace S. (2026) · **Venue:** Madison Historical Review
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Uses Foucault's concept of biopower to argue that doctors used the diagnosis to reinforce gender and class norms. Written by a graduate student, so its scholarly weight is more limited.
```

### Paper 25/35 — `P-9563477187`
- **paper_id:** `P-9563477187`
- **Title:** A Case Report of Kleptomania Involved in the Forensic Process
- **Authors:** Ilgın S, Göktaş S (1862) · **Venue:** European psychiatry : the journal of the Association of European Psychiatrists
- **Relevance (Agent 2.5):** `manifestation_subtopic` (48.0/100 — Single-patient case report)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Published in volume 19, 146-163; another source cites a version in the Journal of Mental Science in July 1862. Only the citation was seen, so findings are not summarised.
```

### Paper 26/35 — `P-7B96B81A76`
- **paper_id:** `P-7B96B81A76`
- **Title:** Criminal Law - Larceny - Kleptomania as a Defense
- **Authors:** Sundberg, Burt E. (1947) · **Venue:** North Dakota Law Review
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Considers defences based on the theory that kleptomania is a form of insanity and notes that United States courts were divided on the proper test. Only an excerpt was seen.
```

### Paper 27/35 — `P-7D0436F61C`
- **paper_id:** `P-7D0436F61C`
- **Title:** Gender-based sociodemographic and criminal characteristics of individuals alleging kleptomania: insights from a forensic psychiatry center in Türkiye
- **Authors:** Şahin HÇ, Boylu ME, Şakiroğlu MA, Yaman MF et al. (2026) · **Venue:** Irish journal of medical science
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background This study investigates gender-based differences among individuals alleging kleptomania during forensic psychiatric evaluations in Türkiye, with attention to diagnostic inflation and potential legal misuse. Methods A total of 158 cases evaluated between 1 January 2019 and 31 December 2023 were retrospectively analyzed using standardized forensic psychiatric reports. Sociodemographic variables, offense characteristics, clinical features, and diagnostic outcomes were compared by sex. Results Age and education levels did not significantly differ between sexes. Women were more likely to be widowed, steal from commercial settings, target luxury or low/high-value items, and confess to the offense. Men displayed higher rates of alcohol/substance use, mood stabilizer prescription, nighttime offending, and thefts directed at individuals. Kleptomania diagnoses were disproportionately frequent in forensic settings compared with clinical prevalence, suggesting possible strategic invocation for legal advantage. Moreover, behavioral patterns frequently deviated from DSM-5 criteria, raising concerns about malingering. Conclusions The findings highlight the need for standardized, multidimensional forensic psychiatric evaluation protocols integrating psychometric assessment and contextual analysis to enhance diagnostic accuracy and ensure reliability in criminal responsibility judgm
```

### Paper 28/35 — `P-7F79A17FFB`
- **paper_id:** `P-7F79A17FFB`
- **Title:** A double-blind, placebo-controlled study of the opiate antagonist, naltrexone, in the treatment of kleptomania
- **Authors:** Grant JE, Kim SW, Odlaug BL (2009) · **Venue:** Biological psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Kleptomania (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 206 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Kleptomania is a rare psychiatric disorder characterized by recurrent stealing and for which there exists no empirically validated treatments. This study examined the efficacy and tolerability of the opioid antagonist naltrexone in adults with kleptomania who have urges to steal. Methods An 8-week, double-blind, placebo-controlled trial was conducted to evaluate the safety and efficacy of oral naltrexone for kleptomania. Twenty-five individuals with DSM-IV kleptomania were randomized to naltrexone (dosing ranging from 50 mg/day to 150 mg/day) or placebo. Twenty-three subjects (92%) completed the study. Subjects were assessed every 2 weeks with the Yale Brown Obsessive Compulsive Scale Modified for Kleptomania (K-YBOCS), the urge and behavior subscales of the K-YBOCS, the Kleptomania Symptom Assessment Scale (K-SAS), the Clinical Global Impressions Scale (CGI), and measures of depression, anxiety, and psychosocial functioning. Results Subjects assigned to naltrexone had significantly greater reductions in K-YBOCS total scores (p = .001), stealing urges (p = .032), and stealing behavior (p  Conclusions Naltrexone demonstrated statistically significant reductions in stealing urges and behavior in kleptomania. Naltrexone was well tolerated.
```

### Paper 29/35 — `P-ABA61C855A`
- **paper_id:** `P-ABA61C855A`
- **Title:** White matter integrity in kleptomania: a pilot study
- **Authors:** Grant JE, Correia S, Brennan-Krohn T (2006) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `neuroimaging` | **Citations:** 59 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study's goal was to examine microstructural organization of frontal white matter in kleptomania. Ten females with DSM-IV kleptomania and 10 female controls underwent diffusion tensor imaging. Inferior frontal white matter was the a priori region of interest. Trace and fractional anisotropy (FA) were also calculated for frontal and posterior cortical regions in both subject groups. Kleptomania subjects had significantly higher mean frontal Trace, and significantly lower mean frontal FA than control subjects. Group differences remained significant when right and left frontal Trace and FA were analyzed. Groups did not differ significantly in posterior Trace or FA. Kleptomania may be associated with decreased white matter microstructural integrity in inferior frontal brain regions.
```

### Paper 30/35 — `P-1F1C6AAE0B`
- **paper_id:** `P-1F1C6AAE0B`
- **Title:** Neuropsychological functioning in kleptomania
- **Authors:** Grant JE, Odlaug BL, Wozniak JR (2007) · **Venue:** Behaviour research and therapy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Kleptomania is characterized by the failure to resist impulses to steal objects not needed for personal use or their monetary value. The objective of this study was to examine cognitive and executive functioning in subjects with kleptomania. Fifteen women with a primary DSM-IV diagnosis of kleptomania underwent a detailed psychiatric examination, including measures of kleptomania severity, and a battery of neuropsychological tests that emphasized executive functions. Correlational analyses were computed between measures of kleptomania severity and tests of executive functioning. Kleptomania subjects reported a mean duration of illness of 17.9 years and shoplifting a mean of 1.7 times per week. All subjects reported an inability to resist urges to shoplift. Neuropsychological testing revealed group mean test scores within 0.5 standard deviations of normative standards for age. Five subjects (33.3%), however, had below-average performance on at least one measure of executive functioning, and 4 (26.7%) had below-average scores on two executive measures. Correlational analyses revealed a statistically significant correlation between kleptomania severity and Wisconsin Card Sorting Test performance (r=-0.693, p=0.004). As a group, subjects with kleptomania did not demonstrate deficits on neuropsychological testing. Greater kleptomania symptom severity, however, was correlated with im
```

### Paper 31/35 — `P-9D0C6C036C`
- **paper_id:** `P-9D0C6C036C`
- **Title:** Treatment of Kleptomania Using Cognitive and Behavioral Strategies
- **Authors:** Carolynn S. Kohn, David O. Antonuccio (2002) · **Venue:** Clinical Case Studies
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Kleptomania (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
One man was treated with covert sensitisation, behavioural chaining, problem solving and cognitive restructuring. Kleptomania and depressive symptoms decreased and remained in remission at 16 weeks; a single case cannot establish efficacy.
```

### Paper 32/35 — `P-8F8C39F9B8`
- **paper_id:** `P-8F8C39F9B8`
- **Title:** Kleptomania: a report of 20 cases
- **Authors:** McElroy SL, Pope HG Jr, Hudson JI, Keck PE Jr et al. (1991) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 250 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The authors' objective was to provide phenomenologic, family history, and treatment response data on a group of rigorously diagnosed patients with kleptomania. Method Twenty consecutive inpatients and outpatients met DSM-III-R criteria for current kleptomania or a past history of kleptomania. These patients were given structured diagnostic interviews, and their family histories of psychiatric disorders were assessed blindly. The patients' responses to psychosocial and biological treatments were also assessed. Results All of the kleptomanic patients had lifetime diagnoses of major mood disorders, 16 had lifetime diagnoses of anxiety disorders, and 12 had lifetime diagnoses of eating disorders. A high morbid risk of major mood disorders (0.31) was found in their first-degree relatives. Ten of 18 patients receiving thymoleptic medications reported reduction or remission of their stealing behavior. Conclusions Kleptomania may be related to major mood disorder and perhaps may represent another form of "affective spectrum disorder."
```

### Paper 33/35 — `P-24C859C9A6`
- **paper_id:** `P-24C859C9A6`
- **Title:** Kleptomania: making sense of the nonsensical
- **Authors:** Goldman MJ (1991) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 51 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Kleptomania, or the irresistible impulse to steal unneeded objects, is a poorly understood disorder. The objectives of this paper are to critically review and integrate existing data and to make suggestions for further research. Data collection Information was gathered by reviewing the English-language literature on kleptomania. Cases were chosen for review that approximated the diagnosis as defined in DSM-III-R. These cases were analyzed in terms of their relationship to previous theories about the disorder, and larger relevant studies were examined. Using the data organized into a table, the author explores areas of convergence and disagreement and discusses the methodological difficulties of the different studies. Findings Kleptomania is more common than previously thought. The "typical" individual with kleptomania is a 35-year-old woman who began to steal when she was 20 years old. Her thefts bring both relief and guilt. She probably has not sought treatment on her own but suffers from a necessary, pervasive, repetitive, and self-destructive act. She may have a history of sexual dysfunction or sexual preoccupation and may be unhappily married to an emotionally unsupportive husband. She has been labile and dysphoric for many years and may have a personality disorder. She has probably had a tumultuous, stressful childhood and may dissociate. Conclusions The author
```

### Paper 34/35 — `P-2014BE76C2`
- **paper_id:** `P-2014BE76C2`
- **Title:** Psychopathology and comorbidity of psychiatric disorders in patients with kleptomania
- **Authors:** Baylé FJ, Caci H, Millet B, Richa S et al. (2003) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 134 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective This study compared patients with kleptomania, patients with alcohol abuse or dependence, and psychiatric patients without impulse-control disorders or substance-related disorders on several key psychopathological dimensions. In addition, the comorbidity of kleptomania with other psychiatric disorders was examined. Method Eleven patients with kleptomania recruited over a cumulative 2-year period and 60 patients with alcohol abuse or dependence and 29 psychiatric comparison patients recruited over a consecutive 6-month period participated in structured clinical interviews to determine the presence of impulse-control and substance-related disorders and of other psychiatric disorders that were comorbid with kleptomania. Psychopathological dimensions were measured with the Barratt Impulsiveness Scale, the Sensation Seeking Scale, the Montgomery-Asberg Depression Rating Scale, and the anxiety and depression subscales of the Hospital Anxiety and Depression Scale. Results Significant group effects were found for the Barratt Impulsiveness Scale total and cognitive impulsivity scores, with the patients with kleptomania having higher impulsivity scores than the other groups. Significant group differences were found on the Sensation Seeking Scale total and disinhibition scores. No significant group effects were found for the mood and anxiety measures. Patients with kleptomania
```

### Paper 35/35 — `P-0916A010E6`
- **paper_id:** `P-0916A010E6`
- **Title:** Overview of Kleptomania and Phenomenological Description of 40 Patients
- **Authors:** Aboujaoude E, Gamel N, Koran LM (2004) · **Venue:** Primary care companion to the Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Kleptomania)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 47 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Despite its considerable personal toll and its impact on the economy and the legal system, kleptomania is an understudied psychiatric disorder. METHOD: We review what is known about the epidemiology, course, and treatment of kleptomania and describe 40 patients meeting DSM-IV criteria for the disorder. RESULTS: Our data suggest a female preponderance, with an early age at onset and most often a continuous course. No other gender-based differences were seen. The majority of our subjects had not received treatment for kleptomania despite often having sought help for comorbid psychiatric conditions, most commonly major depressive disorder. Our data confirm kleptomania's devastating effects on personal and professional lives and serious legal consequences, reflected in high arrest and incarceration rates. Because patients with kleptomania rarely seek psychiatric help for the disorder, we indicate how other health care providers can screen for it, possibly as part of taking patients' legal and social histories, and suggest treatments. CONCLUSION: Awareness of kleptomania, empathy toward those afflicted, and rigorous research into treatment options are needed to mitigate kleptomania's personal and societal costs.
```
