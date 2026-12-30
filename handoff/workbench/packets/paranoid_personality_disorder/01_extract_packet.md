# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`paranoid_personality_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/paranoid_personality_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 9 scouted landmarks) across 12 disciplines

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

# TARGET DIAGNOSIS: Paranoid Personality Disorder (`paranoid_personality_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `personality` | **Prevalence:** ~1.8–2.3% community
- **DSM-5-TR:** F60.0 | **ICD-11:** 6D10 (Trait-based) | **HiTOP:** Thought Disorder / Antagonism
- **Summary:** Pervasive distrust and suspiciousness of others' motives; illustrates difficulties separating maladaptive traits from adaptive hypervigilance in hostile environments.
- **Total Corpus Surveyed:** 143 works | **Core Packet:** 44 works across 12 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 6, core_primary: 35, manifestation_subtopic: 2
- **Discipline Mix:** Bioethics & Mental Health Law: 1, Clinical Psychology: 8, Cognitive Psychology & Science: 2, Epidemiology: 2, Genetics & Genomics: 2, History of Psychiatry: 1, Lived Experience & Mad Studies: 1, Neuroscience: 2, Phenomenology: 1, Philosophy of Psychiatry: 2, Psychiatry & Clinical Medicine: 18, Psychopharmacology: 4

Write ONLY the valid JSON array to: `outputs/paranoid_personality_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-27C28D379A`
- **paper_id:** `P-27C28D379A`
- **Title:** Living in the Shadow of Fear and Threat: A Descriptive Phenomenological Exploration of Life Experiences of Male Adolescents with Fathers Diagnosed with Paranoid Personality Disorder
- **Authors:** Mahdi Shamloo Kazemi, Anahita Khodabakhshi‐Koolaee, Mohammad Pourebrahimi (2025) · **Venue:** Iranian Journal of Psychiatry and Behavioral Sciences
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: Having a parent with paranoid personality disorder (PPD) can interfere with the formation of constructive parent-child interactions and the child's future development. Objectives: This study aimed to explore the lived experiences of male adolescents with fathers diagnosed with PPD. Methods: Using a descriptive phenomenological approach, this qualitative study was conducted in Tehran’s schools in 2024. Participants were selected through purposive sampling. Data were collected through semi-structured interviews with 16 adolescents, which continued until data saturation was achieved. Data analysis was performed using Colaizzi's seven-step content analysis method. Results: Data analysis revealed 21 primary categories, 6 subthemes, and two main themes: (1) Mentally distressing experiences and (2) emotionally distressing experiences. Conclusions: Research has shown that sons of fathers with PPD experience mentally and emotionally distressing situations, which can lead to a decrease in the quality of the parent-child relationship, feelings of emotional deprivation, fear, and anger in the sons. Additionally, the findings can contribute to a better understanding of the supportive and psychological needs of adolescents with a parent diagnosed with PPD and provide insights into psychological and social strategies for supporting these adolescents.
```

### Paper 2/44 — `P-08368486F2`
- **paper_id:** `P-08368486F2`
- **Title:** Delusional Psychosis in Individuals Diagnosed with Paranoid Personality Disorder: A Qualitative Study
- **Authors:** Søren Birkeland (2014) · **Venue:** Current Psychology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Retrospectively analysed the charts of 15 consecutive patients, including the occurrence of delusions. All had positive depression ratings, and implications for the concept of the disorder are discussed.
```

### Paper 3/44 — `P-545D8BCF8A`
- **paper_id:** `P-545D8BCF8A`
- **Title:** Self-Narrative Analysis Methods in Clinical Diagnosis: The Example of Paranoid Personality Disorder
- **Authors:** Soroko, Emilia (2013) · **Venue:** Roczniki Psychologiczne / Annals of Psychology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Paranoid PD (landmark/synthesis design))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that a patient's self-narrative shows how they construe their disorder. Paranoid narratives are described as coherent but maladaptive, casting others as persecutors and the self as victim.
```

### Paper 4/44 — `P-C56F0BC178`
- **paper_id:** `P-C56F0BC178`
- **Title:** Are you looking at me? Understanding and managing paranoid personality disorder
- **Authors:** Andrew Carroll (2009) · **Venue:** Advances in Psychiatric Treatment
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 48 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Covers diagnosis, violence risk and safe treatment, and notes medico-legal issues such as involuntary treatment and criminal responsibility. Treats clinical paranoia as an overgeneralised form of a common adaptive process.
```

### Paper 5/44 — `P-9B6732C490`
- **paper_id:** `P-9B6732C490`
- **Title:** Paranoid personality disorder: new areas of research in diagnosis and treatment
- **Authors:** Agnello, T., Fante, C., Pruneti, C. (2013) · **Venue:** Journal of Psychopathology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Reviews six years of PubMed-indexed literature on cognition, self-esteem, metacognition and relationships. Reports lower self-esteem and more experiential avoidance, and suggests childhood trauma increases risk.
```

### Paper 6/44 — `P-F377030590`
- **paper_id:** `P-F377030590`
- **Title:** Interpretation bias towards vague faces in individuals with paranoid personality disorder traits
- **Authors:** Doustkam, Mohsen, Pourheidari, Sepideh, Mansouri, Ahmad (2017) · **Venue:** Journal of Fundamentals of Mental Health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Compared 40 male Iranian university students with paranoid traits to 40 without. The trait group showed more interpretation bias when rating ambiguous faces from hostile to friendly; participants were not a diagnosed clinical sample.
```

### Paper 7/44 — `P-2B012B015D`
- **paper_id:** `P-2B012B015D`
- **Title:** Paranoigenic Extremes - a Reappraisal Concerning Paranoid Personality Disorder
- **Authors:** Søren Birkeland (2017) · **Venue:** Current Psychiatry Reviews
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Finds the disorder not rare in the community but seldom diagnosed in psychiatric hospitals, with a usually chronic course and possible difficulty staying in work. Concludes that the concept has substantial support but needs more research.
```

### Paper 8/44 — `P-7C14AC7B7F`
- **paper_id:** `P-7C14AC7B7F`
- **Title:** Hypersensitivity to Threat in Paranoid Personality
- **Authors:** West, Jeffrey Allen (1988) · **Venue:** Doctoral dissertation (directed by Ira D. Turkat)
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Compared paranoid, antisocial and no-personality-disorder inpatients detoxified from substances on Stroop colour-naming variants with threat words. Results supported the prediction of threat-related hypersensitivity in the paranoid group.
```

### Paper 9/44 — `P-717EFB8558`
- **paper_id:** `P-717EFB8558`
- **Title:** Paranoid Personality Disorder and Sociodemography: a 25-year Study of First Admissions to a Danish General Psychiatric Hospital
- **Authors:** Birkeland, Søren Fryd (2011) · **Venue:** Nordic Psychology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Reviewed charts of first admissions from 1975 to 2000. Among 10,400 patients only 15 met the criteria, and most were admitted in the first third of the period.
```

### Paper 10/44 — `P-E5818C7DA1`
- **paper_id:** `P-E5818C7DA1`
- **Title:** Thinking clearly about schizotypy: hewing to the schizophrenia liability core, considering interesting tangents, and avoiding conceptual quicksand
- **Authors:** Lenzenweger MF (2015) · **Venue:** Schizophrenia bulletin
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (schizophrenia) with secondary mention)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 66 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The concept of schizotypy represents a rich and complex psychopathology construct. Furthermore, the construct implies a theoretical model that has considerable utility as an organizing framework for the study of schizophrenia, schizophrenia-related psychopathology (eg, delusional disorder, psychosis-NOS (not otherwise specified), schizotypal, and paranoid personality disorder), and putative schizophrenia endophenotypes as suggested by Rado, Meehl, Gottesman, Lenzenweger, and others. The understanding (and misunderstanding) of the schizophrenia-related schizotypy model, particularly as regards clinical illness, as well as an alternative approach to the construct require vigilance in order to ensure the methodological approach continues to yield the fruit that it can in illuminating the pathogenesis of schizophrenia-related psychopathology. The articles in the Special Section in this issue of Schizophrenia Bulletin highlight methodological and theoretical issues that should be examined carefully.
```

### Paper 11/44 — `P-8054AC3A90`
- **paper_id:** `P-8054AC3A90`
- **Title:** Treatment of paranoid personality disorder with cognitive analytic therapy: a mixed methods single case experimental design
- **Authors:** Kellett S, Hardy G (2014) · **Venue:** Clinical psychology & psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Paranoid PD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
UNLABELLED: Paranoid personality disorder (PPD) presents as chronic and widespread interpersonal distrust, whereby the actions of others are interpreted as malevolent and malicious. This research details the assessment, formulation and treatment of a case of PPD within a 24-session contract of cognitive analytic therapy (CAT). The outcome methodology was an A/B with extended follow-up single case experimental design (SCED). The SCED was supplemented with qualitative patient interviewing via the Change Interview regarding their experience of CAT, whether change had taken place and detailing of any identified change mechanisms. Quantitative results show that five out of the six daily rated paranoia target complaint measures were extinguished during the treatment phase. Qualitatively, the patient attributed change to the therapy conducted. The results suggest that CAT was an effective intervention in this case of PPD and are discussed in terms of identified methodological shortcomings, treatment implications and the potential for generating a convincing evidence base for the psychotherapy of PPD. KEY PRACTITIONER MESSAGE: Narrative reformulation using a CAT model offers a key opportunity for the patient to achieve a new understanding of their paranoia. Psychotherapy for PPD requires a cognitive component, within a boundaried and relational therapy, that is able to reflect on paranoid enactments and ruptures within the therapeutic relationship.There is a large role for clinician-researchers in developing a PPD outcome evidence base.
```

### Paper 12/44 — `P-0C6F7AB9C6`
- **paper_id:** `P-0C6F7AB9C6`
- **Title:** Effects of interaction of NOS1AP gene polymorphisms and childhood abuse on paranoid personality disorder features among male violent offenders in China
- **Authors:** Wang Q, Liu G, Li J, Zhang M et al. (2020) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `historical` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Paranoid Personality Disorder (PPD) results from a complex synergy between genetic and environmental factors. Childhood abuse is one of risk factors. Nitric Oxide Synthase 1 Adaptor Protein (NOS1AP) is a candidate gene of schizophrenia, which has similar pathophysiology to PPD. This study investigated the role of NOS1AP gene polymorphisms and a history of childhood abuse in predicting PPD features among male violent offenders in the Chinese Han population. Method Four NOS1AP Single Nucleotide Polymorphisms (SNPs), rs4145621, rs3751284, rs348624 and rs6680461 were genotyped in a sample of 423 male prisoners. Participant evaluations included demographic information, measures of childhood abuse (Child Trauma Questionnaire, CTQ), and PPD features (Personality Diagnostic Questionnaire-4, PDQ-4). Participants were divided into a PPD group and non-PPD group assessed by PDQ-4. Results Regression analysis revealed that emotional abuse, NOS1AP SNPs rs348624 and rs4145621 predicted PPD features (P Conclusions These results suggest that the interaction between childhood abuse and NOS1AP gene polymorphisms may have an influence on PPD features, at least in male violent offenders.
```

### Paper 13/44 — `P-BADF9200DE`
- **paper_id:** `P-BADF9200DE`
- **Title:** Mistrustful and Misunderstood: A Review of Paranoid Personality Disorder
- **Authors:** Lee R (2017) · **Venue:** Current behavioral neuroscience reports
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Paranoid PD (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `historical` | **Citations:** 26 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Purpose of reviewParanoid Personality Disorder (PPD) has historically been neglected by science out of proportion to its prevalence or its association with negative clinical outcomes. This review provides an update on what is known about PPD regarding its prevalence, demographics, comorbidity, biological mechanism, risk factors, and relationship to psychotic disorders.Recent FindingsPPD has long been the subject of a rich and prescient theoretical literature which has provided a surprisingly coherent account of the psychological mechanism of non-delusional paranoia. Available data indicate that PPD has a close relationship with childhood trauma and social stress. Descriptive data on a sample of 115 individuals with Paranoid Personality Disorder is examined in comparison with a group of individuals with Borderline Personality Disorder. The descriptive data largely confirm previously identified relationships between Paranoid Personality Disorder and childhood trauma, violence, and race. We identify important similarities to and differences from Borderline Personality Disorder.SummaryPPD continues to be an important construct in the clinic and the laboratory. Available data lead to a reconsideration of the disorder as more closely related to trauma than to schizophrenia.

INTRODUCTION:
Paranoid Personality Disorder (PPD) seems destined to be misunderstood. It was once theorized to be associated with schizophrenia due to the phenomenological similarity of suspiciousness to paranoid delusion, but the evidence for this association is not strong. Clinically, it is overlooked, or its symptoms are accounted for by comorbid personality disorders. Science has neglected PPD; individuals with PPD are slow to volunteer for research studies and it has not been a priority for research funding. And yet, the clinical reality is that PPD is a severe, relatively common clinical problem that is difficult to treat. Fortunately, our understanding of PPD has improved as research has accrued.The reader can be directed to several excellent reviews of PPD. In a discussion of PPD in light of the transition from DSM-IV to 5, an argument was made to rethink PPD as the dimensional representation of trait-like suspicious hostility, rather than a categorical syndrome [1]. A recent review by Carroll [2] stressed its place in a pathway leading to violence in clinical and forensic settings. Bernstein and Useda [3] [3] provide a scholarly review of the rich psychological literature on PPD, and recalibrate the relationship between DSM-IV/5 descriptions and what is found in the population.This review of PPD proposes that examining PPD in the context of childhood trauma provides a useful framework with which to integrate psychological theories regarding PPD, empirical data, and clinical practice. We will summarize the current and past literature on PPD. Then we will provide descriptive data on one of the largest samples of PPD samples to date. We will conclude by identifying important unanswered questions regarding these mistrustful and misunderstood humans.

NOSOLOGY:
In the psychiatric nosology, DSM-IV and 5 describe PPD as a disorder of suspicious, unforgiving, ruminative, and jealous traits [4] [5]. In addition to suspiciousness, ICD-10 PPD includes traits of excessive self-importance and hostility, and further proposes subtypes of the expansive, fanatic, querulant and sensitive paranoid personality [6]. In all nosologies, PPD excludes psychotic symptoms, including paranoid delusions and hallucinations, commonly encountered in classic psychiatric syndromes like schizophrenia, schizoaffective, and psychotic states of bipolar disorder. Paranoid thoughts may also develop in Alzheimer’s Dementia [7] and after acquired brain injury [8]. However, these conditions occur with distinct presentations and longitudinal course. An intriguing correlate of PPD is recognized in the forensic literature regarding persistent litigants, who can clog court systems with unending and unwinnable litigation (Lester et al., 2004).Dimensional systems of diagnosis are under development that provide a glimpse of the future of the PPD diagnosis in the clinic. The DSM5 research
```

### Paper 14/44 — `P-BCA55DED1C`
- **paper_id:** `P-BCA55DED1C`
- **Title:** Avoidant Personality Disorder
- **Authors:** Torrico TJ, Sapra A (2024) · **Venue:** Scholarly source
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (avoidant personality disorder) with secondary mention)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Avoidant personality disorder (AVPD) is characterized by a persistent pattern of social anxiety, heightened sensitivity to rejection, and pervasive feelings of inadequacy, coupled with a deep-rooted longing for meaningful connections with others. Swiss psychiatrist Eugen Bleuler first described an avoidant personality type in his 1911 work Dementia Praecox: Or the Group of Schizophrenias. German psychiatrist Ernst Kretschmer clarified the distinction between schizoid personality types and avoidant personality types in 1921. In 1980, the Diagnostic and Statistical Manual of Mental Disorders (DSM), 3rd edition, formally included avoidant personality disorder. Historically, there has been some controversy regarding AVPD and social anxiety disorder similarities. The DSM-5-TR divides personality disorders into Cluster A, Cluster B, and Cluster C. Each cluster encompasses a distinct set of personality disorders with commonalities regarding symptoms, behaviors, and underlying psychological patterns. Cluster A refers to personality disorders with odd or eccentric characteristics. These include paranoid personality disorder, schizoid personality disorder, and schizotypal personality disorder. Individuals within this cluster often exhibit social withdrawal, peculiar or paranoid beliefs, and difficulties forming close relationships. Cluster B comprises personality disorders with dramatic, emotional, or erratic behaviors. This cluster includes antisocial personality disorder, borderline personality disorder, histrionic personality disorder, and narcissistic personality disorder. Individuals within this cluster often display impulsive actions, emotional instability, and challenges in maintaining stable relationships. Cluster C involves personality disorders with anxious and fearful characteristics. These include avoidant personality disorder, dependent personality disorder, and obsessive-compulsive personality disorder. Individuals within this cluster tend to experience significant anxiety, fear of abandonment, and an excessive need for control or perfectionism. Despite the historical context of using the "cluster" system, there are limitations when approaching personality disorders in this manner, and it is not consistently validated in the literature.
```

### Paper 15/44 — `P-4DBC308F9E`
- **paper_id:** `P-4DBC308F9E`
- **Title:** Major depression and dimensional representations of DSM-IV personality disorders: a population-based twin study
- **Authors:** Reichborn-Kjennerud T, Czajkowski N, Røysamb E, Ørstavik RE et al. (2010) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (major depression) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 26 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundMajor depressive disorder (MDD) co-occurs frequently with personality disorders (PDs). The extent to which this results from shared genetic or environmental risk factors remains uncertain.MethodYoung adult twins (n=2801) from the population-based Norwegian Institute of Public Health Twin Panel were assessed at personal interview for DSM-IV lifetime MDD and the 10 Axis II PDs. The relationship between MDD and dimensional representations of all PDs was explored by stepwise logistic regression. Multivariate Cholesky twin models were fitted using the Mx program, and genetic and environmental correlations were estimated.ResultsDimensional representations of borderline (BPD), avoidant (AVPD) and paranoid personality disorder (PPD) were independently and significantly associated with increased risk for MDD. Multivariate twin modeling indicated that one latent factor accounted for the genetic covariance between MDD and the three PDs. The genetic correlations between MDD and dimensional representations of BPD, AVPD and PPD were +0.56, +0.22 and +0.40 respectively. No sex differences or shared environmental effects were found. The structure of the individual-specific environmental factors influencing MDD and the three PDs were similar to the genetic factors but the environmental correlations were lower: +0.39, +0.23 and +0.27 respectively.ConclusionsThere is substantial overlap between liability factors for MDD and BPD from cluster B, PPD from cluster A and AVPD from cluster C. The vulnerability to general PD pathology and MDD seem to be closely related. The patterns of co-morbidity observed between diverse psychiatric disorders might result from just a few liability factors.

INTRODUCTION:
Major depressive disorder (MDD) co-occurs frequently with personality disorders (PDs) in clinical (Skodol et al. 1999; Melartin et al. 2002) and community samples (Hasin et al. 2005; Lenzenweger et al. 2007). Several mechanisms have been proposed to explain the relationship, including direct causation (unidirectional or reciprocal), associated liability or overlapping etiological factors, heterogeneity in the expression of liability, and spurious association (Klein et al. 1993; Krueger & Markon, 2006). Although the evidence does not support any single model uniformly, it seems most consistent with the hypothesis of overlapping etiological factors (Siever & Davis, 1991; Koenigsberg et al. 1999; Gunderson et al. 2004; Shea et al. 2004), which is in accordance with a general model of co-morbidity proposed by Krueger & Markon (2006).Multivariate twin studies can determine the extent to which disorders share genetic and environmental etiological factors. In a recent longitudinal population-based twin study, the association between major depression and the personality trait neuroticism could be explained largely by shared genetic risk factors (Kendler et al. 2006b). We have previously reported on the etiological relationship between MDD and depressive PD (Ørstavik et al. 2007), but are unaware of any prior twin study investigating the sources of co-occurrence between MDD and the full set of DSM Axis II disorders.The Norwegian Institute of Public Health has recently assessed both DSM-IV Axis I and Axis II psychiatric disorders in a population-based sample of twins. The current study used data from this project to address two issues. First, given that PDs are highly inter-correlated (Lenzenweger et al. 2007) and a range of PDs have been associated with MDD in both clinical and epidemiological samples (Skodol et al. 1999; Melartin et al. 2002; Hasin et al. 2005; Lenzenweger et al. 2007), we aimed to evaluate which of the 10 DSM-IV PDs are independently and significantly associated with lifetime MDD. Second, using the PDs selected, we applied multivariate twin modeling to estimate the degree to which the co-occurrence of these PDs and MDD results from shared genetic versus environmental risk factors.

METHOD:
SampleData for the present report came from the Norwegian Institute of Public Health Twin Panel (Harris et al. 2002). Between 1999 and 2004, Axis I and Axis II psychiatric disorders were assessed at interview in 2801 twins (44 % of
```

### Paper 16/44 — `P-34782778CB`
- **paper_id:** `P-34782778CB`
- **Title:** Examining the developmental history of child maltreatment, peer relations, and externalizing problems among adolescents with symptoms of paranoid personality disorder
- **Authors:** Natsuaki MN, Cicchetti D, Rogosch FA (2009) · **Venue:** Development and psychopathology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Paranoid PD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 13 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
This study examined the childhood history of maltreatment, peer relations, and externalizing problems among individuals who manifested low, moderate, or high symptom levels of paranoid personality disorder (PPD) in adolescence. Participants included 174 children who attended a longitudinal summer camp research program between the ages of 9 to 12. Multiple sources of information (self-, peer-, and counselor-reports) were utilized. Subsequently, they participated in a personality disorder assessment during adolescence (Mean age =15.30). The results indicated that children who manifested higher levels of PPD symptoms in adolescence had higher odds of having a history of child maltreatment. Children who manifested high levels of PPD symptoms in adolescence showed a faster growth rate for peer bullying and externalizing problems in childhood. In addition, their peers rated them as less cooperative, less likely to be leaders, and more likely to initiate fights. These finding suggested that children who manifested elevated PPD symptoms in adolescence had shown early signs of behavioral disturbances in childhood, some of which gradually worsened as they approach adolescence.

CHILD MALTREATMENT, PEER RELATIONS, EARLY MALADAPTATIONS, AND LATER PARANOID SYMPTOMS:
A core characteristic of PPD is distrust. Because of difficulty in trusting others’ loyalty and commitment, individuals with PPD tend to have problems in forming relationships (American Psychiatric Association, 1994). This fractured trust in others is likely to be a product of betrayal and problems in important social relationships. Events involving victimization by significant others could potentially render children prone to become suspicious about others’ loyalty and trustworthiness. Such traumatic events in childhood include child maltreatment and peer victimization. Indeed, child maltreatment has been linked to later personality disorders (e.g., Battle et al., 2004; Johnson, Cohen, Brown, Smailes, & Bernstein, 1999), including PPD (Grover et al., 2007; Johnson et al., 1999; Johnson et al., 2001). For example, the findings from the Children in the Community (CIC) Study, a community-based longitudinal study, demonstrated that childhood neglect was significantly associated with elevated levels of paranoid symptoms in young adulthood (Johnson et al., 1999).In fact, research has shown that victims of child maltreatment tend to exhibit paranoid-like reactions, such as hyperarousal, excessive vigilance, and anxiety in social settings. The literature on social cognition and child maltreatment has documented maltreated children’s hypervigilance toward negativity in social interactions. For instance, research has demonstrated that abused children tend to be excessively reactive to expressions of anger in faces (Pollak, Cicchetti, Hornung, & Reed, 2000; Pollak & Kistler, 2002; Pollak & Sinha, 2002) and voices (Pollak, Vardi, Putzer Bechner, & Curtin, 2005), are more attentive to threatening stimuli (Rieder & Cicchetti, 1989), and demonstrate inattention to positivity (Ayoub et al., 2006). Furthermore, maltreated children are likely to attribute hostility to others’ behavior (Weiss, Dodge, Bates, & Pettit, 1992) and to verbally or physically retaliate as a reaction toward other people who may or may not have malicious intent (Teisl & Cicchetti, 2008). Together, this empirical evidence suggests similarities between the developmental sequalae of child maltreatment and paranoid symptoms. Therefore, we expected that adolescents with a history of maltreatment would be more likely to exhibit elevated levels of PPD symptoms.Peer victimization is another form of traumatic social experience in childhood that may lead to a general propensity for distrust toward others. Little is known about the role of peer victimization in the development of PPD. However, the experience of peer victimization may be associated with paranoid symptoms because children who are frequent victims of peer harassment tend to be hypervigilant for threatening cues in social interactions (Rosen, Milich, & Harris, 2007; Schwartz et al., 1998). Indeed, chronic victims of peer aggression often come to view othe
```

### Paper 17/44 — `P-29E15867E3`
- **paper_id:** `P-29E15867E3`
- **Title:** Evolutionary systems therapy for paranoid personality disorder: A seven cases series
- **Authors:** Cheli S, Goldzweig G, Chiarello F, Cavalletti V (2024) · **Venue:** Bulletin of the Menninger Clinic
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Little is known about effective psychosocial treatments for paranoid personality disorder. This study explores the feasibility of a novel treatment, namely Evolutionary Systems Therapy, in supporting individuals diagnosed with paranoid personality disorder. Seven patients attended 10 months of individual therapy without receiving any psychopharmacological treatment. The primary outcome was the feasibility of the intervention, while the secondary outcomes were remission from the diagnosis and reliable changes in personality pathology and paranoid ideation. All recruited patients completed the intervention and did not report any adverse events. Six out of seven patients experienced remission from the diagnosis of paranoid personality disorder. All participants showed reliable changes in personality pathology and paranoid ideation, which were maintained at the 1-month follow-up. Further research is needed to confirm these encouraging results.
```

### Paper 18/44 — `P-9ACA0F51E7`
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

### Paper 19/44 — `P-864C54B874`
- **paper_id:** `P-864C54B874`
- **Title:** The relative impact of socioeconomic status and childhood trauma on Black-White differences in paranoid personality disorder symptoms
- **Authors:** Iacovino JM, Jackson JJ, Oltmanns TF (2014) · **Venue:** Journal of abnormal psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The current study examines mechanisms of racial differences in symptoms of paranoid personality disorder (PPD) in a sample of adults ages 55–64 from the St. Louis, MO area. Socioeconomic status (SES) and childhood trauma were tested as intervening variables in the association between race and PPD symptoms using structural equation modeling. PPD symptoms were modeled as a latent variable composed of items from the PPD scales of the Multi-Source Assessment of Personality Pathology self and informant reports and the Structured Interview for the Diagnostic and Statistical Manual of Mental Disorders, fourth edition (DSM–IV) Personality. Childhood trauma was measured using the Traumatic Life Events Questionnaire, and SES was a composite of parent education, participant education, and annual household income. Blacks exhibited higher levels of PPD symptoms across the 3 personality measures, reported significantly lower SES, and reported greater childhood trauma. The proposed model was a good fit to the data, and the effect of race on PPD symptoms operated mainly through SES. The indirect effect through SES was stronger for males. Findings suggest that racial differences in PPD symptoms are partly explained by problems more commonly experienced by Black individuals.

METHODS:
DesignData are from a community-based sample of adults ages 55–64 participating in a longitudinal study of personality, aging, and health (St. Louis Personality and Aging Network – SPAN; Oltmanns, Rodrigues, Weinstein, & Gleason, in press). Participants were recruited using listed phone numbers that were crossed with census data to identify households with at least one member in the target age range. Figure 1 shows the rate of participation from initial contact to follow-up 5 (FU5), 2.5 years after baseline.Initially, 31% of Black participants were males, compared with 46% of White participants. Thus, additional measures were taken to ensure that Black males were adequately represented in our sample. We sent slightly modified letters to homes in zip codes in which more than 90% of residents were Black and for which a phone number was listed under a male’s name. Further detail on this process can be found elsewhere (Spence & Oltmanns, 2011). At the end of baseline recruitment, males made up 43% of the Black sample.Each participant completed a 3-h baseline assessment, which included a semistructured diagnostic interview for personality disorders and several self-report questionnaires. All participants were also asked to complete an additional 3-h in-person assessment at FU5. Participants were compensated $20 per hour of participation, and informed consent was obtained before the baseline assessment. All data utilized in the current analyses were collected at baseline, except for data on childhood traumatic experiences, which were collected at FU5. Given that these events occurred before the onset of the study, the timing of their assessment would likely not bias analyses beyond what would be expected with cross-sectional retrospective reports.ParticipantsData are from White and Black participants who completed FU5 by July 2012, when funding was interrupted (N = 711, 25% Black, 75% White). The racial breakdown of our sample is similar to that of the St. Louis metropolitan area (76.9% White, 18.1% Black; St. Louis Regional Chamber, 2013). Total attrition at this time was 7% (n = 118; 37% Black, 58% White).Demographic information, broken down by race, is presented in Table 1. Most participants were female and had some postsecondary education. The median annual household income was $60,000–80,000, slightly higher than that reported for the greater St. Louis area (St. Louis Regional Chamber, 2013), likely due in part to exclusion criteria (e.g., lack of permanent residence and lower than sixth-grade reading level).All participants provided informants of their choosing (65.2% female). Approximately 25% of informants were Black and 73% were White, with the remainder being Latino, South Asian, Native American, biracial, or “other.” Ninety-six percent of White participants and 95% of Black participants matched their informant in race. Participants knew their in
```

### Paper 20/44 — `P-B8336D5F0D`
- **paper_id:** `P-B8336D5F0D`
- **Title:** Cluster A Personality Disorders: Schizotypal, Schizoid and Paranoid Personality Disorders in Childhood and Adolescence
- **Authors:** Esterberg ML, Goulding SM, Walker EF (2010) · **Venue:** Journal of psychopathology and behavioral assessment
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 29 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Cluster A personality disorders (PD), including schizotypal personality disorder (SPD), paranoid personality disorder (PPD), and schizoid PD, are marked by odd and eccentric behaviors, and are grouped together because of common patterns in symptomatology as well as shared genetic and environmental risk factors. The DSM-IV-TR describes personality disorders as representing stable and enduring patterns of maladaptive traits, and much of what is understood about Cluster A personality disorders in particular stems from research with adult populations. Less in known about these disorders in children and adolescents, and controversy remains regarding diagnosis of personality disorders in general in youth. The current paper reviews the available research on Cluster A personality disorders in childhood and adolescence; specifically, we discuss differentiating between the three disorders and distinguishing them from other syndromes, measuring Cluster A disorders in youth, and the nature and course of these disorders throughout childhood and adolescence. We also present recent longitudinal data from a sample of adolescents diagnosed with Cluster A personality disorders from our research laboratory, and suggest directions for future research in this important but understudied area.

CLUSTER A PERSONALITY DISORDERS: DESCRIPTION AND DIFFERENTIATION:
Prevalent in approximately 3–4% of the general population (APA 2000; Johnson et al. 2000b), schizotypal personality disorder (SPD) was first escribed in DSM-III, and criteria of the disorder were based on characteristics of first-degree relatives of patients with schizophrenia (Siever and Gunderson 1983; Spitzer et al. 1979). According to the most recent version of the DSM, SPD is characterized by nine signs and symptoms, including ideas of reference, odd beliefs (ideas that the individual can “know” what others are thinking, premonitions about when something bad is going to happen; Beck and Freeman 1990), unusual perceptual experiences, odd thinking and speech (vague, circumstantial, or tangential), paranoid ideation, inappropriate or constricted affect, odd or eccentric appearance or behavior, lack of close friends, and paranoia-associated social anxiety.Raine (2006) hypothesizes that there are two forms of SPD: one form that represents a constellation of neuro-developmental impairments that makes an individual vulnerable to developing schizophrenia, and a second form that is characterized by more psychosocial difficulties and greater symptom variability. Others have focused more on the dimensionality of SPD. Specifically, Raine et al. (1994) proposed three factors that underlie the DSM-IV-TR construct of SPD: cognitive-perceptual, interpersonal, and disorganization. Recent research has shown support for this three-factor model irrespective of age (Fossati et al. 2003; Mata et al. 2005) and sex (Reynolds et al. 2000). However, while the factor structure of the disorder seems to remain constant across populations, severity of SPD symptoms has been shown to vary depending on age and sex (Claridge et al. 1996; Fonseca-Pedrero et al. 2008; Paíno-Piñeiro et al. 2008).Paranoid personality disorder(PPD) has a prevalence rate of approximately 2–4% in the general population (Grant et al. 2004; Torgersen et al. 2001), and the DSM-IV-TR characterizes individuals with PPD as displaying pervasive and enduring suspiciousness and guardedness. This suspiciousness is hypothesized to be due to a perceived vulnerability to anticipated mistreatment and exploitation by others, who are seen as devious, deceptive, and manipulative (APA 2000). As a result, individuals who meet criteria for PPD generally experience feelings of anger over presumed abuse, anxiety over perceived threats, and a heightened sense of fear that is often perceived by others as argumentative, stubborn, defensive, and uncompromising (Beck and Freeman 1990; Ward 2004). Individuals diagnosed with PPD are hesitant to confide in others, hostile when feeling schemed against, excessively concerned about confidentiality, overly jealous about the faithfulness of partners, and have a tendency to blame others or have difficulty in consideri
```

### Paper 21/44 — `P-14A532740F`
- **paper_id:** `P-14A532740F`
- **Title:** Connectome-based predictive modeling predicts paranoid ideation in young men with paranoid personality disorder: a resting-state functional magnetic resonance imaging study
- **Authors:** Zhang D, Yu L, Chen Y, Shen J et al. (2023) · **Venue:** Cerebral cortex (New York, N.Y. : 1991)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Paranoid personality disorder (PPD), a mental disorder that affects interpersonal relationships and work, is frequently neglected during diagnosis and evaluation at the individual-level. This preliminary study aimed to investigate whether connectome-based predictive modeling (CPM) can predict paranoia scores of young men with PPD using whole-brain resting-state functional connectivity (rs-FC). College students with paranoid tendencies were screened using paranoia scores ≥60 derived from the Minnesota Multiphasic Personality Inventory; 18 participants were ultimately diagnosed with PPD according to the Diagnostic and Statistical Manual of Mental Disorders and subsequently underwent resting-state functional magnetic resonance imaging. Whole-brain rs-FC was constructed, and the ability of this rs-FC to predict paranoia scores was evaluated using CPM. The significance of the models was assessed using permutation tests. The model constructed based on the negative prediction network involving the limbic system-temporal lobe was observed to have significant predictive ability for paranoia scores, whereas the model constructed using the positive and combined prediction network had no significant predictive ability. In conclusion, using CPM, whole-brain rs-FC predicted the paranoia score of patients with PPD. The limbic system-temporal lobe FC pattern is expected to become an important neurological marker for evaluating paranoid ideation.
```

### Paper 22/44 — `P-303E41C150`
- **paper_id:** `P-303E41C150`
- **Title:** Relationship of DRD5 and MAO-B VNTR polymorphisms with paranoid and antisocial personality disorders in polydrug users
- **Authors:** O'Higgins M, Benito A, Real-López M, Gil-Miravet I et al. (2023) · **Venue:** Personality and mental health
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with antisocial personality disorder)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although multiple studies have shown the role genetics plays in personality disorders and in addictions, few have studied the genetic aspects of their comorbidity. Here, we carried out a cross-sectional study in a sample comprising 303 Caucasian polydrug-consuming patients. The presence of personality disorders was evaluated using the International Personality Disorder Examination, and genes related to dopamine, serotonin and monoamine oxidase (MAO) were genotyped. A significant relationship was observed between the bp 279 DRD5 variable number of tandem repeat (VNTR) polymorphism and paranoid personality disorder OR 95 % CI = 2.186 1.074 ; 4.449 ; p = 0.006 . The bp 182 OR 95 % CI = 0.407 0.178 ; 0.931 ; p = 0.033 and bp 184 OR 95 % CI = 0.391 0.188 ; 0.813 ; p = 0.012 alleles of the MAOB VNTR were also associated with antisocial personality disorder. Among patients with addictions, paranoid personality disorder should also be considered in addition to the importance of antisocial and borderline personality disorders. The higher frequency of the bp 279 DRD5 VNTR allele found in patients with paranoid personality disorder, as well as the associations between alleles of the MAOB VNTR and antisocial personality disorder, support the monoaminergic bases of these personality disorders, especially when dealing with patients with addictions.
```

### Paper 23/44 — `P-56514E6540`
- **paper_id:** `P-56514E6540`
- **Title:** Psychopharmacological treatment and course in paranoid personality disorder: a case series
- **Authors:** Birkeland SF (2013) · **Venue:** International clinical psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Paranoid PD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Little is known about the role of psychopharmacological treatment and course of illness in patients diagnosed with a paranoid personality disorder. This short communication provides a naturalistic study of a psychiatric hospital case series. Fifteen consecutive patients were retrospectively studied. The Clinical Global Impression was rated at first admission, at last psychiatric contact, and after a 6-week observation period with or without antipsychotic treatment. During psychiatric admissions, three patients improved markedly, eight showed only minor changes, and four worsened. In total, seven patients had been administered any antipsychotic medication. The median duration of treatment was 15 weeks (range 4 days-328 weeks). No major adverse effects were noted. Among patients with sixth-week observations available, four had received antipsychotics; they appeared to improve considerably compared with six patients who had not received antipsychotics. Although the findings should be interpreted with caution, they support the notion of the disorder being a relatively chronic condition, although antipsychotics appeared to be safe and possibly had an effect in the short term.
```

### Paper 24/44 — `P-361C60775E`
- **paper_id:** `P-361C60775E`
- **Title:** A case study on a severe paranoid personality disorder client treated with metacognitive interpersonal therapy
- **Authors:** Cheli S, Cavalletti V, Popolo R, Dimaggio G (2021) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Paranoid personality disorder (PPD) is a severe condition, lacking specialized and empirically supported treatment. To provide the clinician with insights into how to treat this condition, we present a case study of a 61-year-old man with severe PPD who presented with ideas of persecution, emotionally charged hostility, and comorbid antisocial personality disorder. The client was treated with 6 months of Metacognitive Interpersonal Therapy, which included: creating a shared formulation of his paranoid attitudes; trying to change his inner self-image of self-as-inadequate and his interpersonal schemas where he saw the others as threatening. Guided imagery and rescripting techniques, coupled with behavioral experiments, were used to promote a change. At the end of the therapy the client reported a reliable change in general symptomatology and, specifically, in interpersonal sensitivity, hostility, and paranoid ideation; he could no longer be diagnosed as PPD and only some paranoid and antisocial characteristics remained.
```

### Paper 25/44 — `P-8A1CE40102`
- **paper_id:** `P-8A1CE40102`
- **Title:** Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition, paranoid personality disorder diagnosis: a unitary or a two-dimensional construct?
- **Authors:** Falkum E, Pedersen G, Karterud S (2009) · **Venue:** Comprehensive psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Paranoid PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective This article examines reliability and validity aspects of the Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition (DSM-IV) paranoid personality disorder (PPD) diagnosis. Method Patients with personality disorders (n = 930) from the Norwegian network of psychotherapeutic day hospitals, of which 114 had PPD, were included in the study. Frequency distribution, chi(2), correlations, reliability statistics, exploratory, and confirmatory factor analyses were performed. Results The distribution of PPD criteria revealed no distinct boundary between patients with and without PPD. Diagnostic category membership was obtained in 37 of 64 theoretically possible ways. The PPD criteria formed a separate factor in a principal component analysis, whereas a confirmatory factor analysis indicated that the DSM-IV PPD construct consists of 2 separate dimensions as follows: suspiciousness and hostility. The reliability of the unitary PPD scale was only 0.70, probably partly due to the apparent 2-dimensionality of the construct. Persistent unwarranted doubts about the loyalty of friends had the highest diagnostic efficiency, whereas unwarranted accusations of infidelity of partner had particularly poor indicator properties. Conclusions The reliability and validity of the unitary PPD construct may be questioned. The 2-dimensional PPD model should be further explored.
```

### Paper 26/44 — `P-54E3F6C56A`
- **paper_id:** `P-54E3F6C56A`
- **Title:** Pharmacological interventions for paranoid personality disorder
- **Authors:** Völlm BA, Farooq S, Jones H, Ferriter M et al. (2011) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This is the protocol for a review and there is no abstract. The objectives are as follows: To evaluate the effects of pharmacological interventions for people with paranoid personality disorder (PPD).
```

### Paper 27/44 — `P-EFC8088DB5`
- **paper_id:** `P-EFC8088DB5`
- **Title:** Paranoid personality has a dimensional latent structure: taxometric analyses of community and clinical samples
- **Authors:** Edens JF, Marcus DK, Morey LC (2009) · **Venue:** Journal of abnormal psychology
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 20 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Although paranoid personality is one of the most commonly diagnosed personality disorders and is associated with numerous negative life consequences, relatively little is known about the structural properties of this condition. This study examines whether paranoid personality traits represent a latent dimension or a discrete class (i.e., taxon). In study 1, we conducted taxometric analyses of paranoid personality disorder criteria in a sample of 731 patients participating in the Collaborative Longitudinal Study of Personality Disorders (CLPS) project who had been administered a semi-structured diagnostic interview for DSM-IV Personality Disorders. In study 2, we conducted parallel analyses of the Paranoia (PAR) scale of the Personality Assessment Inventory (PAI), using data from the PAI community and clinical normative data bases. Analyses across both self-report and interview-based indicators offered compelling support for a dimensional structure. Additionally, analyses of external correlates in these data sets suggested that dimensional models demonstrated stronger validity coefficients with criterion measures than dichotomous models.

STUDY 1:
MethodParticipantsParticipants were 731 patients with personality disorders (n = 629) or major depressive disorder recruited from multiple clinical sites for the CLPS project (see McGlashan et al., 2000, for sample details). The original CLPS cohort initially consisted of 668 participants who were to be tracked over the course of the study, but this was supplemented with a second wave of recruitment to increase the number of minority participants. Most (75%) of the 731 patients did not evidence PPD, 12% demonstrated subclinical paranoid features, and 13% of the sample met the criteria for PPD according to the DIPD interview described below. The mean age of participants was 32.50 (sd = 8.11). Women represented 64% of the sample; 69% were white, 15% were black, and 13% were Hispanic (3% “other”).MeasuresDiagnostic Interview for DSM-IV Personality Disorders (DIPD-IV)The DIPD-IV (Zanarini et al 1996) is a semi-structured interview that assesses personality disorder criteria, which must be present over at least the previous two years to count toward the diagnosis. Adequate inter-rater reliability was found for all disorders diagnosed five times or more in a baseline sub-sample (Zanarini et al., 2000). The DIPD-IV is widely used in research and considerable evidence has accumulated in support of its construct validity (e.g., Ansell et al., 2007; Morey et al., 2007).The DIPD includes seven items corresponding to the DSM-IV PPD diagnosis. Each item was scored on a 3-point scale (0 = absent, 1 = subclinical, 2 = clinical). To provide sufficient range for the subsequent taxometric analyses, these items were combined to create composite indicators. Because the item concerning suspicious of the fidelity of spouse or partner had the lowest corrected item-total correlation (.38) and correlated the least strongly with any of the other items, it was not included in the composites. Items with the highest correlations were combined to form the three indicators: (a) “reluctant to confide” and “suspects being exploited,” (r = .55) (b) “doubts loyalty” and “reads hidden meanings,” (r = .44) and (c) “bears grudges” and “perceives character attacks.” (r = .38).DSM-IV Global Assessment of Functioning (GAF)In the CLPS study, the original 668 participants (Gunderson et al., 2000) were interviewed annually with diagnostic, personality, and functional measures. As part of the study, examiners rated DSM-IV Global Assessment of Functioning (GAF) scale at each time point. Follow-up GAF data were available for 430 of these original 668 participants at the 10 year follow-up (64%). Importantly, those with versus without follow-up data did not differ in terms of their mean PPD summed score (4.4 versus 4.5) or in terms of whether they met diagnostic criteria for PPD (12% versus 14%).Taxometric AnalysesTwo nonredundant taxometric procedures were used for the analyses: MAMBAC (Mean Above Minus Below A Cut; Meehl & Yonce, 1994) and MAXCOV (MAXimum COVariance; Meehl & Yonce, 1996).1 MAMBAC requires two indicat
```

### Paper 28/44 — `P-82C6587DD3`
- **paper_id:** `P-82C6587DD3`
- **Title:** Vocational functioning in schizotypal and paranoid personality disorders
- **Authors:** McGurk SR, Mueser KT, Mischel R, Adams R et al. (2013) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Impaired vocational functioning is a hallmark of schizophrenia, but limited research has evaluated the relationships between work and schizophrenia-spectrum personality disorders, including schizotypal (SPD) and paranoid personality disorder (PPD). This study compared employment history and job characteristics of 174 individuals drawn from the community or clinic, based on four personality disorder groups: SPD Only, PPD Only, SPD+PPD, and No SPD or PPD. Symptoms and cognitive functioning were also assessed. Both PPD and/or SPD were associated with lower rates of current employment, and a history of having worked at less cognitively complex jobs than people without these disorders. Participants with PPD were less likely to have a history of competitive work for one year, whereas those with SPD tended to have worked at jobs involving lower levels of social contact, compared with those without these disorders. When the effects of symptoms and cognitive functioning were statistically controlled, PPD remained a significant predictor of work history, and SPD remained a significant predictor of social contact on the job. The findings suggest that impaired vocational functioning is an important characteristic of SPD and PPD.
```

### Paper 29/44 — `P-A73410F167`
- **paper_id:** `P-A73410F167`
- **Title:** Paranoid personality disorder and the schizophrenia spectrum-Where to draw the line?
- **Authors:** Birkeland SF (2013) · **Venue:** Personality and mental health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
By means of a case vignette, this study explores the clinical intersection between paranoid personality disorder and other schizophrenia-spectrum illness. Even though the patient described had paramount signs of a paranoid personality disorder and was diagnosed as such, psychopathological symptoms extended considerably beyond the common concept and diagnostic criteria of the disorder. Management strategies included psychopharmacological and non-pharmacological interventions, yet psychosocial functioning permanently appeared defective. While there is a persistent need for an opportunity to distinguish the characteristic syndromal pattern of paranoid personality attributes, the case exemplifies the challenges associated with classifying some largely suspicious and distrustful eccentrics within the schizophrenia spectrum.
```

### Paper 30/44 — `P-17D823FBBA`
- **paper_id:** `P-17D823FBBA`
- **Title:** Paranoid Personality Disorder
- **Authors:** Jain L, Torrico TJ (2024) · **Venue:** Scholarly source
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Paranoid personality disorder (PPD) is a psychiatric disorder distinguished by a pervasive pattern of distrust and suspiciousness of others, leading to impairments in psychosocial functioning. This pattern of behavior typically begins in early adulthood and may increase the risk for depressive and anxiety disorders. Some individuals with PPD may later develop schizophrenia. Individuals with PPD often suspect without sufficient basis that others are exploiting or deceiving them and are preoccupied with unjustified doubts about the loyalty or trustworthiness of friends and associates. Patients with PPD are reluctant to confide in others due to an unwarranted fear that the information could be used maliciously against them. In relationships, individuals with PPD often have recurrent, unjustified suspicions about the fidelity of their spouse or sexual partner. The severity of paranoia often leads to impulsivity and outwardly directed aggression, including bearing grudges and being overly defensive in everyday conversation. PPD is one of the strongest predictors of aggressive behavior in clinical populations and is associated with violence, stalking, and excessive litigation in forensic populations. PPD has a consistent overlap with symptom presentation with other cluster A personality disorders, such as deficits in social and interpersonal skills observed in schizoid personality disorder and the odd perceptual experiences in schizotypal personality disorder. These symptoms also overlap with other psychiatric diagnoses, including autism spectrum disorder and schizophrenia spectrum disorders. In 1905, German psychiatrist Emil Kraepelin described querulous personalities who always found grievance but were not delusional. In 1921, Kraepelin described what he called "paranoid personalities." Kraeplin was the first to try to distinguish between individuals with paranoid personalities and those who developed frank psychosis. PPD has been listed in each edition of the Diagnostic and Statistical Manual of Mental Disorders (DSM) since 1952, starting with the publication of DSM-I. In the 1980s, during the era of DSM-III, most research on PPD was focused on its potential relationship to paranoid schizophrenia, which is no longer a separate diagnosis in the DSM-5-TR. Repeated concerns about the validity of PPD as an independent diagnosis existed, and some have called for its removal from the DSM altogether. Difficulties with the validity of PPD are believed to have contributed to the low research volume about PPD, making it one of the least studied and least understood personality disorders.
```

### Paper 31/44 — `P-BAA5B073B6`
- **paper_id:** `P-BAA5B073B6`
- **Title:** Paranoid personality disorder in the United States: the role of race, illicit drug use, and income
- **Authors:** Raza GT, DeMarce JM, Lash SJ, Parker JD (2014) · **Venue:** Journal of ethnicity in substance abuse
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `rct` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Differential rates of schizophrenia and paranoia symptoms have been found for Black and White individuals. Paranoid personality disorder shares symptoms with schizophrenia, yet has received minimal attention with regard to potential racial differences. In a sample consisting of 180 substance use disorder treatment-seeking individuals, the association between the diagnosis of paranoid personality disorder and the variables of race, cannabis use disorder, and income were examined. Results extended previous findings to paranoid personality disorder, supporting the hypothesis that Black individuals would be diagnosed with higher rates of paranoid personality disorder. Cannabis use disorder status and income did not predict paranoid personality disorder diagnoses.
```

### Paper 32/44 — `P-582397256D`
- **paper_id:** `P-582397256D`
- **Title:** [Paranoid personality disorder and criminal offense]
- **Authors:** Bouthier M, Mahé V (2019) · **Venue:** L'Encephale
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Currently, all of the studies that focus on the relationship between paranoia and criminal offenses exclusively concern subjects suffering from a delusional paranoid disorder. However, subjects with single paranoid personality disorder, without any associated delusional disorder, are not uncommon in forensic practice. Objectives This study aims to describe the offenses committed by subjects suffering from a single paranoid personality disorder and to compare them with the offenses committed by the subjects affected by a paranoid delusional disorder associated with paranoid personality disorder. Our initial hypothesis is that both populations have a comparable criminological profile. Methods Based on a 17 year-long experience carried out in the framework of a forensic assessment, we have selected all subjects presenting a paranoid personality disorder, whether single or associated with paranoid delusional disorder. The selected individuals were divided into two groups according to whether they presented paranoid delusional disorder or not. The offenses were grouped into criminal categories. The alpha risk was fixed at 1%. Data analysis is done by SAS software version 9.4. Results In a sample of 106 subjects presenting a paranoid personality disorder, including 4 women and 102 men, we found 79 subjects with a single paranoid personality and 27 with an associated paranoid delusional disorder. The average age at the time of the offense was 41 for those with single personality disorders and 49 for those with paranoid delusional disorders. Both groups had forensic antecedents (41%, 11/27 of paranoid delusional disorder and 51%, 40/79 of single paranoid personality disorder). Psychiatric history was more frequent in the paranoid delusional disorder group (59%, 16/27) than in the single paranoid personality disorder group (13%, 10/79). History of addiction was comparable in terms of alcohol abuse (26% in both groups) and other substances (7.5%, 2/27 of paranoid delusional disorder and 9%, 7/79 of single paranoid personality disorder). Comparison of the two groups highlighted significant differences in the type of criminal offenses committed (Fisher's exact test: P=0.0003, alpha risk Conclusion We conducted a retrospective study on 106 subjects with paranoid personality disorder, including 27 subjects with associated paranoid delusional disorder. The comparison of the two groups demonstrated significant differences in offenses. Verbal and physical but non-sexual violence, committed in a delusional logic, was found among delusional subjects, while the forms of violence were more multiform in the single paranoid personality disorder group, frequently including sexual violence. This is, as far as we know, the first study describing the medico-legal acting-out of paranoid personalities. These results, which will need to be confirmed by future studies, point out the importance of the criminological risk that may be associated with paranoid personality disorder, without any associated delusional disorder.
```

### Paper 33/44 — `P-5BB442730F`
- **paper_id:** `P-5BB442730F`
- **Title:** A firearm double homicide committed by a paranoid neigh- bor: a psychopathological study
- **Authors:** Barbieri C, Di Vella G, Bosco C, Grattagliano I et al. (2022) · **Venue:** La Clinica terapeutica
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Abstract Serious mental illness is associated with a higher risk of violent interpersonal behavior. Characteristic traits denoting a psychopatho-logical picture such as schizophrenia, depression, a borderline, or narcissistic, antisocial, or paranoid personality disorder, are frequently observed in the personality of those who have committed one or more murders. For example, mass murderers are affected by a delusional syndrome with a persecution fixation, that develops in a subject with a paranoid, anacastic personality disorder. An abnormal mental frame-work develops as a consequence of continual experiences interpreted as traumatic. We present a complex case regarding a double murder whose vic-tims were shot by a 50-year-old neighbor, who underwent a psychiatric evaluation for the assessment of criminal responsibility. In the light of the historical reconstruction of his relation sensitive delusional mindset that triggered the final reaction, his life history, the "key event" and the "triggering environment" (constant conflictual and dysfunctional rela-tions with others) led to the violence. The correct understanding of the reported case demands investigation not only of the clinical, diagnostic and psychodiagnostic aspects, but also of the perpetrator-victim/s, their relational context and the situation where the crime evolves, in order to be able to reconstruct the event in a meaningful manner.
```

### Paper 34/44 — `P-805AD0CC00`
- **paper_id:** `P-805AD0CC00`
- **Title:** When the Others Are Dangerous: Paranoid Presentations in Subclinical Forms of Personality Disorders
- **Authors:** Fanti E, Di Sarno M, Di Pierro R (2024) · **Venue:** Journal of personality disorders
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The discriminant validity of paranoid personality disorder has been recently questioned, and paranoid presentations are now conceived of as transdiagnostic features of personality disorders (PDs). However, empirical results are inconsistent. This study investigated the link between subclinical personality disorders (except paranoid PD) and paranoid presentations, exploring how the severity of personality functioning affects this relationship. Nonclinical participants ( N = 270, females: n = 194; 71.9%) completed self-report measures of the constructs of interest. In multiple regression analyses, subclinical borderline PD was primarily related to a wide range of paranoid presentations. Moreover, the severity of personality functioning increased the strength of the association between subclinical BPD and severe paranoid presentations. Results suggest that, when exploring unique contributions, paranoid presentations are especially associated with subclinical forms of BPD and highlight the importance of considering personality dysfunction severity. Additionally, the findings demonstrate that paranoid presentations are a relatively transdiagnostic dimension.
```

### Paper 35/44 — `P-77606775D9`
- **paper_id:** `P-77606775D9`
- **Title:** Paranoid personality disorder: a synthesis of developmental, dynamic, and descriptive features
- **Authors:** Akhtar S (1990) · **Venue:** American journal of psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Suspiciousness, feeling persecuted, and grandiosity constitute the classical triad associated with paranoid personality. However, a more important feature appears to be the discrepancy between the outer persona and the inner world of such individuals. The split is pervasive and involves self-concept, object-relations, affects, morality, sexuality, and cognitive style. Outwardly, paranoid individuals are demanding, arrogant, mistrustful, driven, unromantic, moralistic, and acutely vigilant towards the external environment. Internally, however, they are frightened, timid, self-doubting, gullible, inconsiderate, vulnerable to erotomania, and cognitively unable to grasp the totality of actual events. This way of conceptualizing the paranoid symptomatology is superior to ordinary check-list methods since it (1) links the phenomenological and psychostructural aspects of the condition, (2) helps in a more meaningful differential diagnosis of paranoid from other personality disorders, and most importantly, (3) hints at areas that require exploration in the psychotherapeutic management or psychoanalysis of such individuals.
```

### Paper 36/44 — `P-AE507FFBE5`
- **paper_id:** `P-AE507FFBE5`
- **Title:** Impoverished dialogical relationship patterns in paranoid personality disorder
- **Authors:** Salvatore G, Nicolò G, Dimaggio G (2005) · **Venue:** American journal of psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In the opinion of many experts, the self is made up of numerous different, independent facets interacting with each other in an ongoing inner dialogue. The meaning of events depends on the form this dialogue takes. The hypothesis we discuss in this article is that patients suffering from paranoid personality disorder (PPD) present impoverished dialogical relationship patterns. By this we mean that: a) The characters operating on their mental stage are few and repetitive. The character identified as self is insufficient-inadequate or diffident-mistrusting-hostile. The characters embodied by other persons are hostile, humiliating, and threatening. b) The inner dialogue the characters set up is stereotyped and always has the same outcome--the inadequate part of self feels under attack by a hostile other. This pattern has an influence on patients' behaviour and the course of psychotherapy. Our discussion of this hypothesis will be based on an analysis of extracts from diaries written by a patient with PPD during therapy. We shall give a number of strategies as to how a therapist may avoid patient drop-outs and provide effective treatment.
```

### Paper 37/44 — `P-58E30B7729`
- **paper_id:** `P-58E30B7729`
- **Title:** Therapeutic aphorisms for paranoid personality disorder and paranoid ideation treatment: psychological opposites and complementaries in brief therapy
- **Authors:** Paoli B (2023) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `metadata_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Therapeutic aphorisms for paranoid personality disorder and paranoid ideation treatment: psychological opposites and complementaries in brief therapy
```

### Paper 38/44 — `P-FEDECED648`
- **paper_id:** `P-FEDECED648`
- **Title:** Assessment of potential violence in the paranoid worker
- **Authors:** Boxer PA (1993) · **Venue:** Journal of occupational medicine. : official publication of the Industrial Medical Association
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Violence in the workplace is sometimes a manifestation of an untreated psychiatric disorder. Paranoid personality disorder, paranoid schizophrenia, and delusional (paranoid) disorder are three psychiatric syndromes in which paranoid ideation is a prominent feature. While the vast majority of people with these conditions are not violent, paranoid workers can exhibit violent behavior as a reaction to beliefs that co-workers or supervisors are threatening or persecuting them. Three cases are described to illustrate the clinical presentation of these disorders and their management in an occupational setting.
```

### Paper 39/44 — `P-9F9A21EF28`
- **paper_id:** `P-9F9A21EF28`
- **Title:** Genetic relationship between paranoid personality disorder and the "schizophrenic spectrum" disorders
- **Authors:** Kendler KS, Gruenberg AM (1982) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 43 | **Text Depth:** `metadata_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Genetic relationship between paranoid personality disorder and the "schizophrenic spectrum" disorders
```

### Paper 40/44 — `P-09BF634830`
- **paper_id:** `P-09BF634830`
- **Title:** Changes of intuition in paranoid personality disorder
- **Authors:** Jacobs K (2023) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Paranoid PD)
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `metadata_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Changes of intuition in paranoid personality disorder
```

### Paper 41/44 — `P-8E79D9F8F8`
- **paper_id:** `P-8E79D9F8F8`
- **Title:** A Case Report of Leukocytosis During Modified Electroconvulsive Therapy of Paranoid Personality Disorder
- **Authors:** Mu X, Xu J, Lin P, Luo Y et al. (2022) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `manifestation_subtopic` (48.0/100 — Single-patient case report)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Modified electroconvulsive therapy (MECT) is a viable therapeutic option for patients with mood disorders and schizophrenia. We found that there is a relationship between MECT and leukocytosis. To the best of our knowledge, this is the first case of this problem. There are no relevant guidelines recommending the risk of leukocytosis caused by MECT, nor the method to reduce the risk. We hope to share this case to provide a reference for the prevention and treatment of similar patients with leukocytosis during or after MECT and remind psychiatrists to pay attention to this risk of leukocytosis before making the decision of MECT while knowing how to deal with it. Case presentation We describe a case of a 24-year-old woman diagnosed with Paranoid personality disorder (PPD) whose symptoms began at 19 years old. Her main clinical manifestations are feeling targeted, cheated, tracked, misunderstood, and repeating action. Since antipsychotic treatment was ineffective, we considered MECT. After MECT, the patient's body temperature increased, and leukocytosis was found. After excluding infection and other possibilities, we added 1,000 ml physiological saline to the patient through the vein. The white blood cell (WBC) count returned to normal in a short time. Conclusion Before MECT, it is necessary to screen blood cytology. During and after MECT, we should be alert to leukocytosis that may be related to MECT and deal with it correctly in time.
```

### Paper 42/44 — `P-D5C2DF559D`
- **paper_id:** `P-D5C2DF559D`
- **Title:** Varenicline precipitating psychosis in a patient with no previous psychiatric history: a case report of a Spanish patient who was later diagnosed with paranoid personality disorder
- **Authors:** Forcen FE, Martinez FL, Moya AM (2012) · **Venue:** Clinical schizophrenia & related psychoses
- **Relevance (Agent 2.5):** `manifestation_subtopic` (48.0/100 — Single-patient case report)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Varenicline is gaining popularity for the treatment of nicotine dependence. General treatment guidelines recommend monitoring for behavioral changes in patients with a mental illness. There are very few cases reported on patients developing psychiatric symptoms with no previous history. We are reporting the case of a Spanish patient who had developed a first-psychotic episode after he was started on varenicline. He was ultimately diagnosed with a paranoid personality disorder. Therefore, prior to starting a patient on varenicline, the clinician must identify possible paranoid and other cluster A personality traits. It is essential to monitor for new onset of psychotic symptoms during the treatment with this drug.
```

### Paper 43/44 — `P-C85685543F`
- **paper_id:** `P-C85685543F`
- **Title:** The relationship of borderline personality disorder to posttraumatic stress disorder and traumatic events
- **Authors:** Golier JA, Yehuda R, Bierer LM, Mitropoulou V et al. (2003) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (posttraumatic stress disorder) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 108 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The authors examined the relationship of borderline personality disorder to posttraumatic stress disorder (PTSD) with respect to the role of trauma and its timing. Method The Trauma History Questionnaire and the PTSD module of the Structured Clinical Interview for DSM-III-R were administered to 180 male and female outpatients with a diagnosis of one or more DSM-III-R personality disorders. Path analysis was used to evaluate the relationship between borderline personality disorder and PTSD. Results High rates of early and lifetime trauma were found for the subject group as a whole. Compared to subjects without borderline personality disorder, subjects with borderline personality disorder had significantly higher rates of childhood/adolescent physical abuse (52.8% versus 34.3%) and were twice as likely to develop PTSD. In the path analysis of the relationship between borderline personality disorder and PTSD, none of the different types of paths (direct path, indirect paths through adulthood traumas, paths sharing the antecedent of childhood abuse) was significant. The associations with both trauma and PTSD were not unique to borderline personality disorder; paranoid personality disorder subjects had an even higher rate of comorbid PTSD than subjects without paranoid personality disorder, as well as elevated rates of physical abuse and assault in childhood/adolescence and adulthood. Conclusions The associations of personality disorder with early trauma and PTSD were evident, but modest, in borderline personality disorder and were not unique to this type of personality disorder. The results do not appear substantial or distinct enough to support singling out borderline personality disorder from the other personality disorders as a trauma-spectrum disorder or variant of PTSD.
```

### Paper 44/44 — `P-4649B33777`
- **paper_id:** `P-4649B33777`
- **Title:** Conduct disorder and adult psychiatric diagnoses: associations and gender differences in the U.S. adult population
- **Authors:** Morcillo C, Duarte CS, Sala R, Wang S et al. (2012) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (conduct disorder) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 32 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The authors’ objective was to examine the presence of Axis I and II psychiatric disorders among adult males and females with a history in childhood and/or adolescence of conduct disorder (CD).Data were derived from a large national sample of the U.S. population. Face-to-face interviews of more than 34,000 adults ages 18 years and older were conducted during 2004–2005 using the Alcohol Use Disorder and Associated Disabilities Interview Schedule –DSM-IV Version.After adjusting for sociodemographic characteristics and psychiatric comorbidity, CD was associated with all Axis I and II disorders, particularly substance use disorders (SUD), bipolar disorder, and histrionic personality disorders. After adjusting for gender differences in the general population, men had significantly greater odds of social anxiety disorder and paranoid personality disorder, whereas women were more likely to have SUD. Furthermore, there was dose-response relationship between number of CD symptoms and risk for most psychiatric disorders.From a clinical standpoint, knowledge of the gender differences in associations of CD with other psychiatric disorders in adulthood may be informative of developmental pathways of the disorder, and of possible gender-specific risk factors. Early recognition and treatment of CD may help prevent the development of adult-onset disorders.

INTRODUCTION:
Conduct disorder (CD) is highly prevalent in childhood and early adolescence, constituting one of the most common chief complaints in child mental health consultations. It is accompanied by significant impairment in most spheres of life (Kim-Cohen et al., 2005; Lambert, et al.,,2001; Maughan et al. 2004; Nock et al, 2006), high public health costs (Foster & Jones, 2005), and family burden (Sourander et al., 2007). The prevalence of CD has been estimated to range from 4–16% in males and from 2–9% in females (Cohen et al 1993; Loeber et al., 2000; Nock et al., 2006). There are some indications that its prevalence may be increasing in Western societies (Angold & Costello, 2001).In previous studies, a history of CD has been associated with the later development of mood, anxiety, and substance use disorders (SUD), and some studies have also documented that 45–70% of individuals with CD develop antisocial personality disorder (ASPD) in early adulthood (Gelhorn et al., 2007; Kim-Cohen et al., 2003; Lahey et al., 2002; Nock et al., 2006; Zoccolillo et al.,1992). However, the relationship between CD with Axis I psychopathology and the broader spectrum of personality disorders has not been previously examined. Understanding these associations is crucial to help clinicians develop a greater awareness of the risk of future psychopathology and to design appropriate treatment and preventive interventions.Prior research has also suggested that the association of CD with other disorders varies by gender, leading to different psychopathology in men and women in adulthood. For instance, internalizing disorders are more commonly associated with CD in adolescent girls than boys, whereas boys are more likely to develop externalizing disorders (Loeber & Keenan, 1994). However, whether gender differences in the association of CD with adult psychopathology are moderated by the presence of CD or merely reflect gender differences in the distribution of psychiatric disorders in the general population is unclear.Finally, an important question from a developmental psychopathology perspective is whether the severity of CD influences the risk of associated psychopathology, i.e., whether there is a dose-response relationship between severity of CD and risk of psychiatric and personality disorders in adulthood. Prior studies have found dose-response relationships among different subtypes of CD and Axis I psychopathology (Nock et al., 2006). However, whether these relationships may apply to Axis II psychopathology and vary by gender is unclear.The goal of this study was to address these gaps in the literature. To our knowledge, this is the first large epidemiological study to examine the association between CD and the broad range of Axis I and II disorders, looking at differences in men and women
```
