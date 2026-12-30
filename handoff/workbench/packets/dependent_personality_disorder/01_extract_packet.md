# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`dependent_personality_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/dependent_personality_disorder/01_extractions.json`
- **Papers in Packet:** 31 (including 16 scouted landmarks) across 11 disciplines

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

# TARGET DIAGNOSIS: Dependent Personality Disorder (`dependent_personality_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `personality` | **Prevalence:** ~0.6–0.8% community
- **DSM-5-TR:** F60.7 | **ICD-11:** 6D10 (Negative Affectivity) | **HiTOP:** Internalizing
- **Summary:** Pervasive submissiveness and fear of separation; subject to cross-cultural critique in collectivist societies where interdependence is normative.
- **Total Corpus Surveyed:** 63 works | **Core Packet:** 31 works across 11 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 5, core_primary: 24, manifestation_subtopic: 1
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Clinical Psychology: 9, Cognitive Psychology & Science: 1, Developmental Psychology: 3, Epidemiology: 2, Genetics & Genomics: 1, History of Psychiatry: 1, Neuroscience: 2, Philosophy of Psychiatry: 2, Psychiatry & Clinical Medicine: 7, Public Health & Policy: 1

Write ONLY the valid JSON array to: `outputs/dependent_personality_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/31 — `P-2F7D5B375A`
- **paper_id:** `P-2F7D5B375A`
- **Title:** Insular dysfunction within the salience network is associated with severity of symptoms and aberrant inter-network connectivity in major depressive disorder
- **Authors:** Andrei Manoliu, Chun Meng, Felix Brandl, Anselm Doll et al. (2014) · **Venue:** Frontiers in Human Neuroscience
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (major depressive disorder) with secondary mention)
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 434 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Major depressive disorder (MDD) is characterized by altered intrinsic functional connectivity within (intra-iFC) intrinsic connectivity networks (ICNs), such as the Default Mode- (DMN), Salience- (SN) and Central Executive Network (CEN). It has been proposed that aberrant switching between DMN-mediated self-referential and CEN-mediated goal-directed cognitive processes might contribute to MDD, possibly explaining patients' difficulties to disengage the processing of self-focused, often negatively biased thoughts. Recently, it has been shown that the right anterior insula (rAI) within the SN is modulating DMN/CEN interactions. Since structural and functional alterations within the AI have been frequently reported in MDD, we hypothesized that aberrant intra-iFC in the SN's rAI is associated with both aberrant iFC between DMN and CEN (inter-iFC) and severity of symptoms in MDD. Twenty-five patients with MDD and 25 healthy controls were assessed using resting-state fMRI (rs-fMRI) and psychometric examination. High-model-order independent component analysis (ICA) of rs-fMRI data was performed to identify ICNs including DMN, SN, and CEN. Intra-iFC within and inter-iFC between distinct subsystems of the DMN, SN, and CEN were calculated, compared between groups and correlated with the severity of symptoms. Patients with MDD showed (1) decreased intra-iFC within the SN's rAI, (2) decreased inter-iFC between the DMN and CEN, and (3) increased inter-iFC between the SN and DMN. Moreover, decreased intra-iFC in the SN's rAI was associated with severity of symptoms and aberrant DMN/CEN interactions, with the latter losing significance after correction for multiple comparisons. Our results provide evidence for a relationship between aberrant intra-iFC in the salience network's rAI, aberrant DMN/CEN interactions and severity of symptoms, suggesting a link between aberrant salience mapping, abnormal coordination of DMN/CEN based cognitive processes and psychopathology in MDD.

INTRODUCTION:
Major depressive disorder (MDD) is a severe mental disorder defined by the presence of at least one major depressive episode (MDE), which is primarily characterized by depressed mood, diminished interest, loss of energy, impaired cognition, and suicidal tendency (American Psychiatric Association, 2000). MDEs have been demonstrated to be associated with both structural (Savitz and Drevets, 2009) and functional brain anomalies including aberrant functional connectivity (FC) of remote brain areas' activity (Greicius et al., 2007; Sheline et al., 2010; Northoff et al., 2011). Altered intrinsic FC (iFC, i.e., synchronous ongoing brain activity) has been found in intrinsic connectivity networks (ICNs) particularly in the Default Mode Network (DMN), Salience Network (SN), and Central Executive Network (CEN), suggesting a critical role of these neurocognitive “core” networks (Uddin et al., 2011) in mediating pathophysiological mechanisms in MDD (Menon, 2011; Hamilton et al., 2013).The DMN comprises mainly the ventromedial prefrontal cortex, the posterior cingulate cortex, bilateral inferior parietal cortex and the middle temporal lobe and is involved in self-referential/internally oriented processes (Buckner et al., 2008). Within the DMN, aberrant deactivation during goal-directed tasks (Sheline et al., 2009) as well as increased FC during rest [(Greicius et al., 2007), see also Broyd et al. (2009) for review] have been demonstrated in patients with MDD, suggesting that DMN-mediated processes bias patients for increased self-referential thoughts even during external tasks in MDD (Hamilton et al., 2013). The CEN comprises primarily the dorsolateral prefrontal cortex (DLPFC) and posterior parietal cortex and is involved in control processes during goal-directed/externally oriented tasks (Fox and Raichle, 2007) and regulation of emotional responses, particularly mediated via the DLPFC (Phillips et al., 2008). Heterogeneous alterations in iFC during both task (Fitzgerald et al., 2008b) and rest (Fitzgerald et al., 2008a; Diener et al., 2012) have frequently been reported in MDD, supporting the assumption of aberrant cognitive regulation of emotional proce
```

### Paper 2/31 — `P-40D2F2BCF7`
- **paper_id:** `P-40D2F2BCF7`
- **Title:** Hoarding disorder: a new diagnosis for DSM-V?
- **Authors:** David Mataix‐Cols, Randy O. Frost, Alberto Pertusa, Lee Anna Clark et al. (2010) · **Venue:** Depression and Anxiety
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (hoarding disorder) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 593 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This article provides a focused review of the literature on compulsive hoarding and presents a number of options and preliminary recommendations to be considered for DSM-V. In DSM-IV-TR, hoarding is listed as one of the diagnostic criteria for obsessive-compulsive personality disorder (OCPD). According to DSM-IV-TR, when hoarding is extreme, clinicians should consider a diagnosis of obsessive-compulsive disorder (OCD) and may diagnose both OCPD and OCD if the criteria for both are met. However, compulsive hoarding seems to frequently be independent from other neurological and psychiatric disorders, including OCD and OCPD. In this review, we first address whether hoarding should be considered a symptom of OCD and/or a criterion of OCPD. Second, we address whether compulsive hoarding should be classified as a separate disorder in DSM-V, weighing the advantages and disadvantages of doing so. Finally, we discuss where compulsive hoarding should be classified in DSM-V if included as a separate disorder. We conclude that there is sufficient evidence to recommend the creation of a new disorder, provisionally called hoarding disorder. Given the historical link between hoarding and OCD/OCPD, and the conservative approach adopted by DSM-V, it may make sense to provisionally list it as an obsessive-compulsive spectrum disorder. An alternative to our recommendation would be to include it in an Appendix of Criteria Sets Provided for Further Study. The creation of a new diagnosis in DSM-V would likely increase public awareness, improve identification of cases, and stimulate both research and the development of specific treatments for hoarding disorder.
```

### Paper 3/31 — `P-22BC6DC6F3`
- **paper_id:** `P-22BC6DC6F3`
- **Title:** The Epidemiology of Social Anxiety Disorder in the United States: Results From the National Epidemiologic Survey on Alcohol and Related Conditions
- **Authors:** Bridget F. Grant, Deborah S. Hasin, Carlos Blanco, Frederick S. Stinson et al. (2005) · **Venue:** The Journal of Clinical Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (social anxiety disorder) with secondary mention)
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `epidemiological_cohort` | **Citations:** 749 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVE: To present nationally representative data on 12-month and lifetime prevalence, correlates and comorbidity of social anxiety disorder (SAD) among adults in the United States as determined by the 2001-2002 National Epidemiologic Survey on Alcohol and Related Conditions. DESIGN: Face-to-face survey. SETTING: The United States. PARTICIPANTS: Adults (aged 18 and over) residing in households and group quarters (N = 43,093). MAIN OUTCOME MEASURES: Prevalence and associations of SAD with sociodemographic and psychiatric correlates and Axis I and II disorders. RESULTS: The prevalence of 12-month and lifetime DSM-IV SAD was 2.8% (95% CI = 2.5 to 3.1) and 5.0% (95% CI = 4.6 to 5.4), respectively. Being Native American, being young, or having low income increased risk, while being male, being of Asian, Hispanic, or black race/ethnicity, or living in urban or more populated regions reduced risk. Mean age at onset of SAD was 15.1 years, with a mean duration of 16.3 years. Over 80% of individuals with SAD received no treatment, and the mean age at first treatment was 27.2 years. Current and lifetime SAD were significantly related to other specific psychiatric disorders, most notably generalized anxiety, bipolar I, and avoidant and dependent personality disorders. The mean number of feared social situations among individuals with SAD was 7.0, with the majority reporting anxiety in performance situations. CONCLUSIONS: Social anxiety disorder was associated with substantial unremitting course and extremely early age at onset. Social anxiety disorder often goes untreated, underscoring the need for health care initiatives geared toward increasing recognition and treatment. Comprehensive evaluation of patients with SAD should include a systematic assessment of comorbid disorders, and novel approaches to the treatment of comorbid SAD are needed.
```

### Paper 4/31 — `P-790D8C90EF`
- **paper_id:** `P-790D8C90EF`
- **Title:** Avoidant personality disorder: current insights
- **Authors:** Lisa Lampe, Gin S Malhi (2018) · **Venue:** Psychology research and behavior management
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (avoidant personality disorder) with secondary mention)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 44 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Avoidant personality disorder (AVPD) is a relatively common disorder that is associated with significant distress, impairment, and disability. It is a chronic disorder with an early age at onset and a lifelong impact. Yet it is underrecognized and poorly studied. Little is known regarding the most effective treatment. The impetus for research into this condition has waxed and waned, possibly due to concerns regarding its distinctiveness from other disorders, especially social anxiety disorder (SAD), schizoid personality disorder, and dependent personality disorder. The prevailing paradigm subscribes to the “severity continuum hypothesis”, in which AVPD is viewed essentially as a severe variant of SAD. However, areas of discontinuity have been described, and there is support for retaining AVPD as a distinct diagnostic category. Recent research has focused on the phenomenology of AVPD, factors of possible etiological significance such as early parenting experiences, attachment style, temperament, and cognitive processing. Self-concept, avoidant behavior, early attachments, and attachment style may represent points of difference from SAD that also have relevance to treatment. Additional areas of research not focused specifically on AVPD, including the literature on social cognition as it relates to attachment and personality style, report findings that are promising for future research aimed at better delineating AVPD and informing treatment.

INTRODUCTION:
Avoidant personality disorder (AVPD), as conceptualized in the Diagnostic and Statistical Manual of Mental Disorders, fifth edition (DSM-5), is characterized by extensive avoidance of social interaction driven by fears of rejection and feelings of personal inadequacy.1 It has received relatively little research attention, particularly in comparison with its nearest diagnostic relative, social anxiety disorder (SAD). The reasons for this are multifactorial, but likely relate to ongoing questions in the literature regarding the legitimacy of AVPD as a distinct category of disorder, and at least in part to a more general paucity of research into personality disorders outside of Cluster B.It was originally thought that AVPD occurred only in association with SAD; however, large community studies have since found that in these settings about two-thirds of those with AVPD consistently do not meet additional criteria for SAD.2–4 In terms of prevalence in clinical populations, there are numerous reports regarding AVPD in anxiety samples with SAD, but few in clinical samples with other diagnoses, such as depression or other personality disorders. In a study of major depression with and without personality disorder (PD), 29% of those diagnosed with AVPD met the criteria for SAD.5 In a clinical sample of patients attending day hospitals for the treatment of PD, 48% of those diagnosed with AVPD met the criteria for SAD.6 These studies strongly suggest that AVPD as defined by DSM-IV57 (and DSM-5,1 since no changes to the definition were made) occurs commonly in the absence of SAD. This raises the possibility that current criteria are defining a diagnostic group that is separate and potentially different from SAD, and that further research into AVPD is warranted. Treatment is a particularly neglected field, with the vast majority of controlled treatment trials focused on SAD with or without AVPD. Weinbrecht et al7 noted the inability of a proposed Cochrane Library review to find enough suitable studies for inclusion and argued for an urgent need for more research into treatment for AVPD.

AIM:
This review interpreted current insights from two perspectives: summarizing key information and opinion about AVPD and presenting novel insights from a broad literature. More specifically, the authors aimed to 1) summarize information about the nature, prevalence, and burden of AVPD; 2) briefly review its status as a diagnostic entity; 3) focus on original research with the potential to give new insights into AVPD, and especially that with potential relevance to treatment; and 4) provide a synthesis of the relevant literature rather than a detailed review of individual studies.

DEMOGRAPH
```

### Paper 5/31 — `P-FEB6A9D4B8`
- **paper_id:** `P-FEB6A9D4B8`
- **Title:** THE RELATIONSHIP OF THE ENNEAGRAM PERSONALITY TYPES AND THE EARLY MALADAPTIVE SCHEMAS TO DEPENDENT PERSONALITY DISORDER
- **Authors:** Tara Firoozan, Farshid Khosropour, Ali Mehdizade Zare Anari (2022) · **Venue:** Journal of Positive School Psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Schemas that arise in early childhood are regarded as the core of various personality disorders and they have major roles in the development and growth of personality disorders. Personality and the ways of forming a person’s psychological and behavioral characteristics have attracted the attention of many scientists since the sistant past. Despite its focus on personality pathology and normal personality in this regard, enneagram personality typology has been disregarded by many scholars because it is a new approach. This research aims to investigate the relationship of types of personality enneagram and early maladaptive schemas with dependent personality disorder persons. This is a descriptive-correlational study and it is basic in terms of objectives. Research statistical population includes male and female clients aging 25 to 40 years old at psychology centers in Tehran. According to the reports published by relevant centers, the number of clients is 5000. Research sample size has been determined 120 through application of Cochran formula. Available sampling method has been used in this research. For analysis, Pearson correlation and multiple correlation tests have been used. Research tools are Short formnbsp;of Early Maladaptive Schemanbsp;Questionnaire by Yang (1994), Millonnbsp;Clinicalnbsp;Multiaxial Inventory (MCMI-III) (1994), and Riso–Hudson Enneagram Type Indicator (2003). Research findings show that there is a relationship between enneagram personality types and personality disorders of dependent persons. Moreover, there is a significant relationship between early maladaptive schema and dependent personality disorder.
```

### Paper 6/31 — `P-684D52366A`
- **paper_id:** `P-684D52366A`
- **Title:** Dependent personality disorder and homoeopathy
- **Authors:** Sakshi Chaudhary, Rimi Srivastava (2023) · **Venue:** International Journal of Homoeopathic Sciences
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
According to ICD-10, the diagnostic guidelines for dependent personality disorder includes features like allowing others to make decisions for them, subordination of one’s own needs to those of others, unwillingness to make even reasonable demands, feeling helpless when alone, preoccupation with fears of being abandoned and limited capacity to make everyday decisions without an excessive amount of reassurance from others. We know that Homoeopathic fundamentals believe that any disease is a consequence of a ceaseless lack of emotional harmony. The holistic approach of homoeopathy depends entirely on the concept of individuality which helps us to treat patients of DPD. In this article, we will discuss about the psycho-somatic understanding of the cause-effect relationship of various homoeopathic medicines.
```

### Paper 7/31 — `P-9AE3942075`
- **paper_id:** `P-9AE3942075`
- **Title:** Analysis of Dependent Personality Disorder and Family Therapy
- **Authors:** Yale Chen (2024) · **Venue:** Lecture Notes in Education Psychology and Public Media
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dependent Personality Disorder (DPD) is a mental health condition characterized by an excessive need for others' approval and a strong reliance on others for emotional and psychological support. People with DPD often struggle with making everyday decisions, experience fears of abandonment, and have difficulty initiating tasks independently. Family therapy, a branch of psychotherapy, has gained increasing recognition as an effective approach for individuals with Dependent Personality Disorder. Family therapy focuses on not only the individual but the family system as a whole. This study employs a literature research method to investigate the intricate relationship between DPD and Family Therapy, including some case studies about DPD and family therapy, meanwhile analyzing the interaction between them. Ultimately, the findings strongly affirm that considering aspects such as childhood experiences, preventative measures, and the patient body of DPD, the synergy between DPD and family therapy significantly influences human beings daily lives.
```

### Paper 8/31 — `P-0095353E77`
- **paper_id:** `P-0095353E77`
- **Title:** DEPENDENT PERSONALITY DISORDER SCALE: DEVELOPMENT AND RELIABILITY STUDY
- **Authors:** Zaqia Bano, Aqsa Shahzadi (2020) · **Venue:** Khyber Medical University Journal
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVES: To develop and examine reliability of dependent personality disorder scale for adults. METHODS: This cross-sectional analytical study design was used to develop a scale, which will measures dependent personality disorder. The data was collected by using purposive sampling technique from different government and private colleges, universities and community of Sialkot. A total of 140 participants, between 19-75 years were enrolled in this study. The item pool of 134 items was generated from literature reviews and people’s opinions. Among the 125 items retained by experts, and after a pilot study only 36 statements were retained. The data was analyzed by using exploratory factor analysis, confirmatory factor analysis and reliability. RESULTS: The final administration of 36 items was handed over to 180 participants. The model fit showed a P-value of <0.001, that established the structure validity and significance of the items to its subscales. At the final stage among the 36 items 21 were considered as reliable. CONCLUSION: Indigenous dependent personality disorder scale with 21 questions and seven sub-scales was developed in native language Urdu. To evaluate the dependent personality this is a reliable and efficient measure which can be used by the psychologist, psychiatrist, social worker and other mental health professionals.
```

### Paper 9/31 — `P-9ACA0F51E7`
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

### Paper 10/31 — `P-3AA196D86F`
- **paper_id:** `P-3AA196D86F`
- **Title:** Exploring the processes of connection and disconnection in imagery work in a patient with depression and dependent personality disorder
- **Authors:** Isabelle Leboeuf, Pascal Antoine (2022) · **Venue:** Journal of Clinical Psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Imagery work is a useful therapeutic tool in the treatment of depression. It is central in different therapeutic approaches, such as cognitive behavioral therapy and compassion-focused therapy. The clinical case of Cynthia is presented. Cynthia started therapy for severe depression associated with social anxiety and dependent personality disorder. At different key moments in the therapy, the proposed change strategies led to ruptures in the therapeutic alliance. For example, difficulties in accepting depression, fears of being judged by the therapist, guided imagery of compassion and work on the termination of therapy were both triggers of ruptures and spaces for working on the issues linked to the therapeutic relationship. The interactions between different factors of the therapeutic relationship from the perspectives of both the patient and therapist and the implementation of imagery practices in session are presented.
```

### Paper 11/31 — `P-90AB805493`
- **paper_id:** `P-90AB805493`
- **Title:** Dependent Personality Disorder: A review Based on Mental Health Literacy Perspective
- **Authors:** Ishita Chakraborty (2022) · **Venue:** International Journal of Recent Advances in Multidisciplinary Topics
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The current study focuses on Dependent Personality Disorder in the context of Mental Health Literacy. Mental Health Literacy involves being able to identify particular disorders, knowing how to seek mental health information, understanding risk factors and causes, self-treatment, and professional support. A dependent personality disorder is defined as a pattern of submissive and clinging behavior related to an excessive need to be taken care of. The study explores the concept, and component of Mental Health Literacy. As well as explore the concept of classification & criteria, epidemiology, etiology including genetic, psychoanalytic, cognitive, and behavioral, and about various treatment techniques. The study concluded with the importance of gaining knowledge about Dependent Personality Disorder and Mental Health Literacy and the implication and limitation of this study.
```

### Paper 12/31 — `P-15B0D34265`
- **paper_id:** `P-15B0D34265`
- **Title:** Dependent Personality Disorder: An Approach Based on fMRI
- **Authors:** Waqas Tariq, Waqar Mahmood Dar, Abid Ali, Ali Haider et al. (2023) · **Venue:** Austin Journal of Clinical Neurology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `neuroscience` | **Track:** `philosophy_epistemology` | **Design Hint:** `neuroimaging` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: Dependent Personality Disorder (DPD) is one of the most frequent diagnosed personality disorders. People with DPD become over-dependent on other people and unable to make even everyday decisions. Objective: To detect the neuron network and activation in Brodmann areas (BA 10, BA 11, & BA 47) of the human brain by using Functional Magnetic Resonance Imaging (fMRI) and to identify voxels used in decision making process. Material and Methods: It is an experimental study conducted on a single subject under a controlled observed environment using Functional Magnetic Resonance Imaging (fMRI). The respondent selected was performing a task based on two visual conditions in which two different types of images (easy and hard birds) were displayed to the respondent. The subject was asked for identification of the particular bird image to visualize voxels used in decision making process. Three Brodmann areas (BA 10, BA 11, & BA 47) from prefrontal cortex were selected as a region of interest. The current study analyzed activated brain regions during making ordinary decisions related to two visual conditions. A multivariate technique Multilayer Perceptron (MLP) neural network was applied for the categorization of two ordinary decisions made by respondent while performing visual task. Results: The experimental results show the high classification accuracy 92.9% for ordinary decisions between two visual conditions. Sensitivity and specificity of MLP neural network is represented by ROC curve. The MLP neural network technique also detected some important voxels of Brodmann areas 10, 11 and 47 in prefrontal cortex of brain, which engaged in primary role of ordinary decision making process. The current study tracked down the area of that particular prevailing voxels in prefrontal cortex of brain in context of MNI coordinates. Conclusion: In conclusion, the MLP neural network proficiently classified the voxels which were activated in decision making and provided high classification rates. It also identified significant voxels helping a person in ordinary decision making. The locations of that particular voxels were found in context of MNI coordinates. This study can be helpful in the treatment of patients with DPD by combination of medication and psychotherapy. Advances in Knowledge: This paper explains precise location of dominant voxels discovered in decision making process which can be used in treatment methods among dependent personality disorder patients. At present, the treatment options are limited, and this paper will give psychiatrists and psychologists the knowledge they need to advance their combination therapies.
```

### Paper 13/31 — `P-8785C34CC7`
- **paper_id:** `P-8785C34CC7`
- **Title:** Psychiatric comorbidities and sexual health risks in HIV-serodiscordant heterosexual couples involving women with borderline personality disorder: a mixed-method study and theoretical modeling
- **Authors:** Carlo Lazzari, Jon Rees, Yitka Graham, Rebecca Owens (2026) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (borderline personality disorder) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: HIV-serodiscordant heterosexual couples consist of one partner who is HIV-positive and the other who is HIV-negative. Our previous studies found that the HIV-negative female partner in no-prevention couples (NPC) may be affected by borderline personality disorder (BPD) and might have a history of child abuse, trauma, and neglect. These couples provide valuable insights into public health, particularly regarding health behaviors and psychosocial factors that influence the relationship between psychopathology, illness behaviors related to borderline personality disorder, and the transmission of sexually transmitted diseases. POPULATION AND METHODS: This study was conducted in three sequential phases. Phase One involved a cross-sectional, multicenter, anonymous survey of 175 HIV-serodiscordant couples, aimed at assessing preventive sexual behaviors. Participants reported sexual protection use during at-risk sexual encounters on a scale ranging from 0% ('never') to 100% ('always'). Phase Two, which constitutes the core of the present investigation, employed qualitative, unstructured interviews and narrative analysis with HIV-negative female partners in serodiscordant relationships. The analytic focus was on identifying patterns of psychopathological comorbidity and health-related behaviors. Through iterative narrative synthesis and thematic coding, the presence of Borderline Personality Disorder (BPD) emerged consistently across cases. The confirmation of BPD as a clinical diagnosis was thus an outcome of this phase, derived from converging narrative indicators and psychopathological profiles rather than a pre-established inclusion criterion. Phase Three, drawing on the findings from both preceding phases, involved developing a theoretical model of the observed behavioral patterns. Integrating quantitative trends from Phase One with the qualitative insights from Phase Two, we developed a conceptual framework to explain the interaction between BPD-related psychopathology, relational dynamics, and HIV (or other sexually transmitted diseases) risk behaviors. This model aims to guide future healthcare strategies for HIV-negative women with BPD in serodiscordant relationships, a group identified as particularly vulnerable to sexually transmitted HIV due to compromised primary prevention. RESULTS: Specific health belief models and behaviors related to health emerged among HIV-negative female partners with BPD who decline prevention during behaviors that put them at risk for HIV sexual transmission in stable relationships with HIV-positive males. Results illustrate that women with BPD who have a history of child abuse and trauma often exhibit comorbid self-defeating personality disorder (SDPD), dependent personality disorder (DPD), and complex post-traumatic stress disorder (CPTSD). We could not replicate similar findings in HIV negative males. CONCLUSIONS: The current study confirms that health behaviors and women's health may be influenced by underlying personality, behavioral, and psychosocial factors, which public health policymakers must address to improve primary prevention of transmissible diseases. We suggest that child abuse, neglect, and trauma may be connected to overlooked health behaviors across a person's entire life span.
```

### Paper 14/31 — `P-FE20152FC2`
- **paper_id:** `P-FE20152FC2`
- **Title:** Psychodynamic Features of Depressed Patients with Dependent Personality Disorder and Hypokalemia: a Case Report
- **Authors:** Muhammad Alim Jaya, Andi Karlina Syahrir (2024) · **Venue:** Action Research Literate
- **Relevance (Agent 2.5):** `manifestation_subtopic` (48.0/100 — Single-patient case report)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Depression is one of the most common mental disorders in society. Depression is influenced by several factors, including the personality of the sufferer and the existence of a comorbid disease that aggravates the symptoms. Several previous studies have not clearly reported on the psychodynamic picture of depressed patients with dependent personality disorder accompanied by hypokalemia. The study aims to provide a psychodynamic picture of depressed patients with dependent personality disorder accompanied by hypokalemia. A man, 26 years old, an Indonesian citizen, came with the main complaint of feeling helpless to do anything that has been burdensome for the last 2 months. The complaint was felt to be aggravating after he started working as a private employee. The patient feels insecure in his ability to complete the work assigned to him and feels that he is looked down upon by his peers and superiors. Patients often miss the figure of their deceased father. In addition, the patient has suffered from hypokalemia since he was in high school and has taken potassium supplements until now. The symptoms of depression experienced by patients are aggravated by the presence of dependent personality disorders and hypokalemia suffered by patients. Dependent personality disorder lowers the patient's confidence, and hypokalemia aggravates the vegetative symptoms he experiences, such as body weakness, decreased appetite, and palpitations. Dependent personality disorder and hypokalemia are very influential in aggravating the clinical symptoms experienced by depressed patients
```

### Paper 15/31 — `P-2A964631EC`
- **paper_id:** `P-2A964631EC`
- **Title:** The correlation between the physical and psychological violence experienced and Chinese people’s inclination of dependent personality disorder
- **Authors:** Shuhan Feng, Shu Li (2023) · **Venue:** Journal of Education, Humanities and Social Sciences
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of the study was to explore the influence of physical and psychological violence on Chinese people’s formation of dependent personality disorder (DPD) tendencies. By studying the relationship between violence and DPD, awareness about the potential consequences of violence and the importance of early intervention and prevention can be raised and emphasized. This knowledge can aid in developing targeted prevention strategies and promoting a society that actively works towards reducing violence and supporting mental well-being. The research employed the quantitative study method of self-report. Quantitative data were collected from August 17th to August 22nd, 2023, by using a self-reporting questionnaire selected from the Structured Clinical Interview for DSM-IV Axis II Personality Disorders (SCID-II) diagnostic questionnaire as well as questions related to the participant’s personal experience. The study result shows an overall positive correlation between physical and psychological violence experienced and the tendency of DPD. However, the positive correlation is insignificant which may imply the importance of other possible influences such as cognitive impairment and social reality.
```

### Paper 16/31 — `P-18F6F2F08A`
- **paper_id:** `P-18F6F2F08A`
- **Title:** Dependent personality disorder: A critical review
- **Authors:** Krystle L. Disney (2013) · **Venue:** Clinical Psychology Review
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 86 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Traces DPD from psychoanalytic ideas to a codified DSM category, noting that DSM-I had no separate category for it. Also covers culture, development and comorbidity, and ends with shortcomings of the research. Seen as an accepted manuscript extract.
```

### Paper 17/31 — `P-9CC4E1FA0C`
- **paper_id:** `P-9CC4E1FA0C`
- **Title:** The dependent personality: Developmental, social, and clinical perspectives
- **Authors:** Robert F. Bornstein (1992) · **Venue:** Psychological Bulletin
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 406 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviews the origins and correlates of dependent personality. Seen as a citation only, so its findings are not summarised.
```

### Paper 18/31 — `P-9DC12B0A67`
- **paper_id:** `P-9DC12B0A67`
- **Title:** Comorbidity of dependent personality disorder and other psychological disorders: An integrative review
- **Authors:** Bornstein, Robert F. (1995) · **Venue:** Journal of Personality Disorders
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds high comorbidity with eating, anxiety and somatization disorders and with most other personality disorders. Support for DSM-III-R's claims is mixed, and categorical assessment gave lower rates than dimensional assessment.
```

### Paper 19/31 — `P-16C4B64C9D`
- **paper_id:** `P-16C4B64C9D`
- **Title:** Dependent personality disorder in the DSM-IV and beyond
- **Authors:** Bornstein, Robert F. (1997) · **Venue:** Clinical Psychology: Science and Practice
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that two of the eight DSM-IV symptoms are contradicted by research and two others have never been tested. Also disputes the manual's statements on sex differences, comorbidity and outpatient prevalence.
```

### Paper 20/31 — `P-11F12A6D2C`
- **paper_id:** `P-11F12A6D2C`
- **Title:** Reconceptualizing Personality Pathology in DSM-5: Limitations in Evidence for Eliminating Dependent Personality Disorder and Other DSM-IV Syndromes
- **Authors:** Robert F. Bornstein (2011) · **Venue:** Journal of Personality Disorders
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 72 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The title states its position: the evidence for eliminating DPD and other DSM-IV syndromes is limited. Seen as a citation only, so its findings are not summarised.
```

### Paper 21/31 — `P-8E29FCC609`
- **paper_id:** `P-8E29FCC609`
- **Title:** Illuminating a Neglected Clinical Issue: Societal Costs of Interpersonal Dependency and Dependent Personality Disorder
- **Authors:** Robert F. Bornstein (2012) · **Venue:** Journal of Clinical Psychology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 99 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Addresses the societal costs of dependency and DPD. Seen as a citation only, so its findings are not summarised.
```

### Paper 22/31 — `P-BA5330A6E0`
- **paper_id:** `P-BA5330A6E0`
- **Title:** Rethinking Dependent Personality Disorder: Comparing Different Human Relatedness in Cultural Contexts
- **Authors:** Chen, YuJu, Nettles, Margaret E., Chen, Shun-Wen (2009) · **Venue:** Journal of Nervous and Mental Disease
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that DPD reflects American individualistic assumptions about self and relationships. Uses Confucianism and Chinese relationalism to show that a well-differentiated self is not a universal premise, and faults the DSM's neo-Kraepelinian approach.
```

### Paper 23/31 — `P-9DEB6CA3B9`
- **paper_id:** `P-9DEB6CA3B9`
- **Title:** A Study on differences between the Japanese and U.S. Assessment Process of Dependent Personality Disorder
- **Authors:** Torigoe, Junichi (2022) · **Venue:** The Bulletin of Kaichi International University
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examines differences in the assessment process between the two countries. Refers to 'amae', which has been used to explain dependency as a distinctive part of Japanese culture. Study design was not clear from the abstract seen.
```

### Paper 24/31 — `P-262681ED41`
- **paper_id:** `P-262681ED41`
- **Title:** The heritability of avoidant and dependent personality disorder assessed by personal interview and questionnaire
- **Authors:** Line Cecilie Gjerde, Nikolai Olavi Czajkowski, Espen Røysamb, Ragnhild Ørstavik et al. (2012) · **Venue:** Acta Psychiatrica Scandinavica
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dependent PD (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 41 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Combining questionnaire data (8,045 twins) with interviews (2,794 twins), heritability of dependent PD was estimated at 0.66 (95% CI 0.55–0.76). No evidence of common environment effects was found.
```

### Paper 25/31 — `P-C0870FB7BF`
- **paper_id:** `P-C0870FB7BF`
- **Title:** Clarification-Oriented Psychotherapy of Dependent Personality Disorder
- **Authors:** Rainer Sachse, Uëli Kramer (2018) · **Venue:** Journal of Contemporary Psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Sets out a model of psychological functioning in DPD and derives intervention strategies from it, illustrated with clinical material. It is a theoretical and clinical paper, not an efficacy trial.
```

### Paper 26/31 — `P-84B82342A3`
- **paper_id:** `P-84B82342A3`
- **Title:** Dependent personality disorder: Perspectives for DSM-IV
- **Authors:** Hirschfeld, R. M. A., Shea, M. T., Weise, R. (1991) · **Venue:** Journal of Personality Disorders
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Dependent PD (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Traces the concept to psychoanalytic, social learning and ethological theories. Follows it from a passive-aggressive subtype in DSM-I to three criteria in DSM-III and nine in DSM-III-R.
```

### Paper 27/31 — `P-830B94842D`
- **paper_id:** `P-830B94842D`
- **Title:** Dependent Personality Disorder and Attachment Problems
- **Authors:** W. John Livesley, Marsha L. Schroeder, Douglas Northrop Jackson (1990) · **Venue:** Journal of Personality Disorders
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 118 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A later paper says it studied relationships among dependent traits drawn from the literature and refined by samples of psychiatrists. No abstract was available, so its results are not summarised.
```

### Paper 28/31 — `P-CD99846B18`
- **paper_id:** `P-CD99846B18`
- **Title:** Interpersonal variability in dependent personality
- **Authors:** Pincus, A. L., Wilson, K. R. (2001) · **Venue:** Journal of Personality
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Divides dependency into love, exploitable and submissive dependence. Love dependence went with lower scores on maladaptive constructs and with more secure attachment, which suggests that dependency is not uniformly pathological.
```

### Paper 29/31 — `P-6E56F757E3`
- **paper_id:** `P-6E56F757E3`
- **Title:** Family environment characteristics of persons with histrionic and dependent personality disorders
- **Authors:** Baker, J. D., Capron, E. W., Azorlosa, J. (1996) · **Venue:** Journal of Personality Disorders
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Concerns family environment in the two disorders. The URL is a reference list that cites the work (volume 10, pages 82-87). Seen as a citation only, so its findings are not summarised.
```

### Paper 30/31 — `P-29E4DE383C`
- **paper_id:** `P-29E4DE383C`
- **Title:** Dependent personality disorder: Age, sex, and Axis I comorbidity
- **Authors:** Loranger, A. W. (1996) · **Venue:** Journal of Nervous and Mental Disease
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Concerns age, sex and Axis I comorbidity in DPD. The URL is a paper that cites the work. Seen as a citation only, so its findings are not summarised.
```

### Paper 31/31 — `P-671BEFCB63`
- **paper_id:** `P-671BEFCB63`
- **Title:** An Examination of Dependent Personality Disorder in the Alternative DSM-5 Model for Personality Disorders
- **Authors:** Andrew S. McClintock, Shannon M. McCarrick (2017) · **Venue:** Journal of Psychopathology and Behavioral Assessment
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dependent PD)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examines DPD within the alternative DSM-5 model. Only the title and publication record were seen, so its findings are not summarised.
```
