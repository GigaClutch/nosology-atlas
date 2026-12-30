# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`antisocial_personality_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/antisocial_personality_disorder/01_extractions.json`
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

# TARGET DIAGNOSIS: Antisocial Personality Disorder (`antisocial_personality_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `personality` | **Prevalence:** ~1.5–3.0% community / ~40–50% correctional
- **DSM-5-TR:** F60.2 | **ICD-11:** 6D10 (Dissociality + Disinhibition) | **HiTOP:** Antagonistic & Disinhibited Externalizing
- **Summary:** Pervasive disregard for the rights of others beginning in youth; bridges psychiatry, criminology, neuroethics, and debates over psychopathy vs. social deprivation.
- **Total Corpus Surveyed:** 292 works | **Core Packet:** 44 works across 14 disciplines
- **Relevance Mix:** comorbidity_interface: 4, core_primary: 39, manifestation_subtopic: 1
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Bioethics & Mental Health Law: 2, Clinical Psychology: 5, Cognitive Psychology & Science: 2, Developmental Psychology: 4, Epidemiology: 4, Genetics & Genomics: 5, History of Psychiatry: 1, Neuroscience: 4, Philosophy of Psychiatry: 4, Psychiatry & Clinical Medicine: 5, Psychopharmacology: 4, Public Health & Policy: 2, Sociology: 1

Write ONLY the valid JSON array to: `outputs/antisocial_personality_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-5AE6BFA153`
- **paper_id:** `P-5AE6BFA153`
- **Title:** Exploring Clinician Wellbeing within a Mentalization-Based Treatment Service for Adult Offending Males with Antisocial Personality Disorder in the Community
- **Authors:** Aaron Warner, Joseph Keenan (2022) · **Venue:** International Journal of Forensic Mental Health
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Interpretative Phenomenological Analysis of interviews with six clinicians. Describes challenges and barriers in running a community service for this group. Gives clinicians' views, not patients'. Online 2021, issue 2022.
```

### Paper 2/44 — `P-461A407B27`
- **paper_id:** `P-461A407B27`
- **Title:** Uncovering the genetic architecture of broad antisocial behavior through a genome-wide association study meta-analysis
- **Authors:** Jorim J. Tielbeek, Emil Uffelmann, Benjamin S. Williams, Lucía Colodro‐Conde et al. (2022) · **Venue:** Molecular Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 92 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reports the first significant genetic associations with broad antisocial behaviour, in the FOXP2 gene (p = 6.32e-10), with negative genetic correlations with education and age at first birth. Phenotype is broader than ASPD. Author list truncated.
```

### Paper 3/44 — `P-1962DEE2C2`
- **paper_id:** `P-1962DEE2C2`
- **Title:** Psychopathy and Sociopathy: The History of a Concept
- **Authors:** Stephen H. Dinwiddie (2015) · **Venue:** Psychiatric Annals
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Traces the main currents of thought behind sociopathy, antisocial personality disorder and psychopathy. Notes that clinicians have struggled with both treatment and the condition's nosological status.
```

### Paper 4/44 — `P-14559428F8`
- **paper_id:** `P-14559428F8`
- **Title:** Deconstructing Antisocial Personality Disorder
- **Authors:** Jones, Gayle (2023) · **Venue:** New Zealand Sociology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examines how a diagnosis with vague criteria and, in the author's view, little solid empirical support came to be widely accepted and used. Focuses on its use in forensic settings and the effect of the label on offenders.
```

### Paper 5/44 — `P-6FD500177C`
- **paper_id:** `P-6FD500177C`
- **Title:** Mentalization-based treatment for antisocial personality disorder: Evaluating the implementation of a randomized controlled trial in the UK Criminal Justice System
- **Authors:** Yakeley, Jessica Wood (2023) · **Venue:** University College London (PhD thesis)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Identifies barriers to running a multi-site trial of treatment for violent offenders with ASPD under the UK National Probation Service, using interviews among other methods. Unpublished thesis.
```

### Paper 6/44 — `P-48AE11A7CB`
- **paper_id:** `P-48AE11A7CB`
- **Title:** Antisocial Personality Disorder: Treatment, Management and Prevention
- **Authors:** National Collaborating Centre for Mental Health (UK) (2010) · **Venue:** British Psychological Society (NICE Clinical Guidelines, No. 77)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `clinical_guideline` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Covers treatment, management and prevention across primary, secondary and forensic care, including interventions for children with conduct problems. Notes that people with ASPD have tended to be excluded from services.
```

### Paper 7/44 — `P-DA741A667B`
- **paper_id:** `P-DA741A667B`
- **Title:** Genome-wide association studies of a broad spectrum of antisocial behavior
- **Authors:** Tielbeek JJ, Johansson A, Polderman TJC, Rautiainen MR et al. (2017) · **Venue:** JAMA Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Meta-analysed five population cohorts and three target samples. Three loci approached genome-wide significance with sex-discordant effects, and polygenic scores predicted antisocial phenotypes in the Finnish Crime Study. The phenotype is antisocial behaviour, broader than ASPD. Author list truncated.
```

### Paper 8/44 — `P-DEF8B19E1F`
- **paper_id:** `P-DEF8B19E1F`
- **Title:** Insanity Partially Caused by Antisocial Personality Disorder
- **Authors:** Haroon, Haseeb, Motley, Matthew W. (2023) · **Venue:** Journal of the American Academy of Psychiatry and the Law
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Citation seen only (51(1):132-133), so the case and its holding are not summarised.
```

### Paper 9/44 — `P-776900B7FD`
- **paper_id:** `P-776900B7FD`
- **Title:** Sturdy childhood predictors of adult antisocial behaviour: replications from longitudinal studies
- **Authors:** Robins (1978) · **Venue:** Psychological Medicine
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Found across longitudinal samples that adult antisocial behaviour virtually requires childhood antisocial behaviour, yet most antisocial children do not become antisocial adults. The variety of childhood behaviours is a better predictor than any single one.
```

### Paper 10/44 — `P-6091F101D2`
- **paper_id:** `P-6091F101D2`
- **Title:** Should Behavior Harmful to Others Be a Sufficient Criterion of Mental Disorders? Conceptual Problems of the Diagnoses of Antisocial Personality Disorder and Pedophilic Disorder
- **Authors:** Münch R, Walter H, Müller S (2020) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Generally, diseases are primarily harmful to the individual herself; harm to others may or may not be a secondary effect of diseases ( e.g. , in case of infectious diseases). This is also true for mental disorders. However, both ICD-10 and DSM-5 contain two diagnoses which are primarily defined by behavior harmful to others, namely Pedophilic Disorder and Antisocial (or Dissocial) Personality Disorder (ASPD or DPD). Both diagnoses have severe conceptual problems in the light of general definitions of mental disorder, like the definition in DSM-5 or Wakefield's "harmful dysfunction" model. We argue that in the diagnoses of Pedophilic Disorder and ASPD the criterion of harm to the individual is substituted by the criterion of harm to others. Furthermore, the application of the criterion of dysfunction to these two diagnoses is problematic because both heavily depend on cultural and social norms. Therefore, these two diagnoses fall outside the general disease concept and even outside the general concept of mental disorders. We discuss whether diagnoses which primarily or exclusively ground on morally wrong, socially inacceptable, or criminal behavior should be eliminated from ICD and DSM. On the one side, if harming others is a sufficient criterion of a mental disorder, the "evil" is pathologized. On the other side, there are practical reasons for keeping these diagnoses: first for having an official research frame, second for organizing and financing treatment and prevention. We argue that the criteria set of Pedophilic Disorder should be reformulated in order to make it consistent with the general definition of mental disorder in DSM-5. This diagnosis should only be applicable to individuals that are distressed or impaired by it, but not solely based on behavior harmful to others. For ASPD, we conclude that the arguments for eliminating it from the diagnostic manuals overweigh the arguments for keeping it.
```

### Paper 11/44 — `P-631A467AC9`
- **paper_id:** `P-631A467AC9`
- **Title:** Is criminal behavior a central component of psychopathy? Conceptual directions for resolving the debate
- **Authors:** Skeem JL, Cooke DJ (2010) · **Venue:** Psychological assessment
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 169 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The development of the Psychopathy Checklist-Revised (PCL-R; R. D. Hare, 2003) has fueled intense clinical interest in the construct of psychopathy. Unfortunately, a side effect of this interest has been conceptual confusion and, in particular, the conflating of measures with constructs. Indeed, the field is in danger of equating the PCL-R with the theoretical construct of psychopathy. A key point in the debate is whether criminal behavior is a central component, or mere downstream correlate, of psychopathy. In this article, the authors present conceptual directions for resolving this debate. First, factor analysis of PCL-R items in a theoretical vacuum cannot reveal the essence of psychopathy. Second, a myth about the PCL-R and its relation to violence must be examined to avoid the view that psychopathy is merely a violent variant of antisocial personality disorder. Third, a formal, iterative process between theory development and empirical validation must be adopted. Fundamentally, constructs and measures must be recognized as separate entities, and neither reified. Applying such principles to the current state of the field, the authors believe the evidence favors viewing criminal behavior as a correlate, not a component, of psychopathy.
```

### Paper 12/44 — `P-4AF801F780`
- **paper_id:** `P-4AF801F780`
- **Title:** Antisocial Personality Disorder in Bipolar Disorder: A Systematic Review
- **Authors:** Carbone EA, de Filippis R, Caroleo M, Calabrò G et al. (2021) · **Venue:** Medicina (Kaunas, Lithuania)
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 7 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Background and Objectives: Bipolar Disorder (BD) is a severe psychiatric disorder that worsens quality of life and functional impairment. Personality disorders (PDs), in particular Cluster B personality, have a high incidence among BD patients and is considered a poor prognostic factor. The study of this co-morbidity represents an important clinical and diagnostic challenge in psychiatry. Particularly, clinical overlap has been shown between antisocial personality disorder (ASPD) and BD that could worsen the course of both disorders. We aimed to detect the frequency of ASPD in bipolar patients with greater accuracy and the impact of ASPD on the clinical course of BD. Materials and Methods: A systematic literature search was conducted in PubMed, Embase, MEDLINE and the Cochrane Library through December 2020 without language or time restriction, according to PRISMA statement guidelines. Results: Initially, 3203 items were identified. After duplicates or irrelevant paper deletion, 17 studies met the inclusion criteria and were included in this review. ASPD was more frequent among BD patients, especially in BD type I. BD patients with ASPD as a comorbidity seemed to have early onset, higher number and more severe affective episodes, higher levels of aggressive and impulsive behaviors, suicidality and poor clinical outcome. ASPD symptoms in BD seem to be associated with a frequent comorbidity with addictive disorders (cocaine and alcohol) and criminal behaviors, probably due to a shared impulsivity core feature. Conclusions: Considering the shared symptoms such as impulsive and dangerous behaviors, in patients with only one disease, misdiagnosis is a common phenomenon due to the overlapping symptoms of ASPD and BD. It may be useful to recognize the co-occurrence of the disorders and better characterize the patient with ASPD and BD evaluating all dysfunctional aspects and their influence on core symptoms.

1. INTRODUCTION:
Bipolar Disorder (BD) is a chronic affective disorder characterized by mood fluctuations with recurrent cycles of mania in BD I, or hypomania in BD II, and depression episodes [1,2], with a highly variable course among patients. The lifetime prevalence of BD is estimated to be around 2–3% in the general population [3] and sub-threshold forms affect at least a further 2% [4]. BD is characterized by a worsening in quality of life [5] and functional impairment [6,7] and is frequently associated with other psychiatric comorbidities that could lead to a worse outcome [8,9,10,11,12,13,14,15]. It has been estimated that patients with BD are exposed to a second psychiatric disorder with longitudinal rates that can be higher than 50% and may reach even 70% [16]. The most common mental disorders that co-occur with BD are drug abuse (33.5%), anxiety disorders (31.8%), alcohol abuse (18.3%), obsessive-compulsive disorder (OCD) (21%), eating disorders (33%), attention deficit hyperactivity disorder (ADHD) (25%), and post-traumatic stress disorder (PTSD) (from 4 to 40%) [17,18,19,20,21,22,23]. In addition, particularly high is the incidences of cluster B personality disorders in BD that are estimated at 41.2% even in the euthymic phase [24] and, represent a poor prognostic factor [25,26,27,28]. The study of this co-morbidity represents an important clinical and diagnostic challenge in psychiatry. Furthermore, Cluster B personality disorders have several common features with BD such as impulsivity, aggressive behavior, and mood instability, enough to induce some authors to consider them part of the bipolar spectrum [29]. Instead, features associated with Cluster B personality disorders may be a dimensional aspect of BD, and when combined could result in greater complexity and severity of the disease [30,31]. Conversely, the presence of BD could worsen the course of a personality disorder [32]. Several studies have shown that the presence of cluster B personality in BD is associated with a higher number of episodes, substance abuse, illegal behavior, a higher rate of suicide risk, and a poor treatment adherence [32,33,34]. In this scenario, researchers have focused on the impact of personality disorder on BD, invest
```

### Paper 13/44 — `P-F02A1B6BCD`
- **paper_id:** `P-F02A1B6BCD`
- **Title:** A validity study of the SSAGA--a comparison with the SCAN
- **Authors:** Hesselbrock M, Easton C, Bucholz KK, Schuckit M et al. (1999) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `anthropology` | **Track:** `mainstream_clinical` | **Design Hint:** `rct` | **Citations:** 587 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective This study examined the concurrent diagnostic validity of the Semi-Structured Assessment for the Genetics of Alcoholism (SSAGA) across alcohol and drug dependencies, major depression, anxiety disorders and ASPD. The Schedule for Clinical Assessment in Neuropsychiatry (SCAN) was selected as the comparison instrument because it arises from a different tradition and uses a different format for its administration. The SCAN has been shown to be valid and applicable cross-culturally. Method Subjects included 38 men and 42 women volunteers from another study and from an outpatient psychiatry clinic. Selected sections of both the SSAGA and the SCAN interviews were administered to all subjects, approximately 1 week apart, in a randomized order. Because the SCAN does not assess Antisocial Personality Disorder (ASPD), the ASPD section of the Structured Clinical Interview for DSM-III-R (SCID) was substituted for this comparison. Results The Kappa statistic was used to measure concordance between the two instruments. Kappa for alcohol dependence was in the acceptable range (0.63). Kappas were lower for sedative dependence (0.48) and for cannabis dependence (0.53), but higher for cocaine and stimulant dependence (0.85) and for opioid dependence (0.73). Kappa for major depression and the ASPD diagnoses were high (0.71 and 0.70), but slightly lower agreement was found for panic disorder (0.62). Kappa for social phobia was 0.47. Conclusion These data, combined with results from two previous studies which examined reliability, indicate that the SSAGA is a highly reliable and valid instrument for use in studies of a variety of psychiatric disorders, including alcohol and drug dependence.
```

### Paper 14/44 — `P-50C42DC406`
- **paper_id:** `P-50C42DC406`
- **Title:** Genetic and environmental relations of executive functions to antisocial personality disorder symptoms and psychopathy
- **Authors:** Friedman NP, Rhee SH, Ross JM, Corley RP et al. (2021) · **Venue:** International journal of psychophysiology : official journal of the International Organization of Psychophysiology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Meta-analytic findings suggest that antisocial behavior, broadly defined, may relate to a Common Executive Function (EF) factor that captures covariance across response inhibition, working memory updating, and mental set shifting tasks. However, it is unclear whether this common factor, which is isomorphic with individual differences in response inhibition, accounts for all of the EF variance in antisocial behavior and psychopathy, or if they also relate to updating- and shifting-specific abilities. Moreover, findings that antisocial behavior and lower cognitive ability are particularly associated with the psychopathy dimension reflecting impulsivity and irresponsibility, compared to the dimension reflecting affective-interpersonal functioning, raise the possibility that EF relates to the variance shared between the impulsive-irresponsible psychopathy dimension and antisocial personality disorder. We examined these questions in a young adult twin sample (N = 765) with measures of multiple EF latent variables, Levenson Self-Report Psychopathy (LSRP) Primary (affective-interpersonal) and Secondary (impulsive-irresponsible) scales, and antisocial personality disorder symptoms (ASPDsx). Phenotypically, higher ASPDsx and LSRP Secondary psychopathy, but not LSRP Primary psychopathy, were associated with lower Common EF. Moreover, both psychopathy dimensions were negatively correlated with Updating-Specific ability, which was unrelated to ASPDsx. Results from twin models indicated that the association between LSRP Secondary psychopathy and ASPDsx was due to both genetic and nonshared environmental influences; however, Common EF's association with ASPDsx was primarily genetic, whereas its association with LSRP Secondary psychopathy had a significant environmental component. Thus, the interrelations among these constructs may reflect heterogeneous etiological pathways.
```

### Paper 15/44 — `P-E57DDD5CCD`
- **paper_id:** `P-E57DDD5CCD`
- **Title:** Impaired attentional and socio-affective networks in subjects with antisocial behaviors: a meta-analysis of resting-state functional connectivity studies
- **Authors:** Dugré JR, Potvin S (2021) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 22 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In the past decade, there has been a growing interest in examining resting-state functional connectivity deficits in subjects with conduct and antisocial personality disorder. Through meta-analyses and literature reviews, extensive work has been done to characterize their abnormalities in brain activation during a wide range of functional magnetic resonance imaging (fMRI) tasks. However, there is currently no meta-analytical evidence regarding neural connectivity patterns during resting-state fMRI. Therefore, we conducted a coordinate-based meta-analysis of resting-state fMRI studies on individuals exhibiting antisocial behaviors. Of the retrieved studies, 18 used a seed-based connectivity approach (513 cases v. 488 controls), 20 employed a non-seed-based approach (453 cases v. 460 controls) and 20 included a correlational analysis between the severity of antisocial behaviors and connectivity patterns (3462 subjects). Meta-analysis on seed-based studies revealed significant connectivity deficits in the amygdala, middle cingulate cortex, ventral posterior cingulate cortex-precuneus, ventromedial and dorsomedial prefrontal cortex, premotor cortex, and superior parietal lobule. Additionally, non-seed-based meta-analysis showed increased connectivity in the ventral posterior cingulate cortex and decreased connectivity in the parietal operculum, calcarine cortex, and cuneus. Finally, we found meta-analytical evidence for negative relationship between the severity of antisocial behaviors and connectivity with the ventromedial prefrontal cortex. Functional characterization and meta-analytical connectivity modeling indicated that these findings overlapped with socio-affective and attentional processes. This further underscores the importance of these functions in the pathophysiology of conduct and antisocial personality disorders.
```

### Paper 16/44 — `P-0B21394710`
- **paper_id:** `P-0B21394710`
- **Title:** Why Do They Do It? The Psychology Behind Antisocial Behavior in Children and Adolescents
- **Authors:** Mazza M, Lisci FM, Marzo EM, De Masi V et al. (2025) · **Venue:** Pediatric reports
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Antisocial Personality Disorder (ASPD) is a complex and often debilitating condition that can emerge from early behavioral disturbances in childhood and adolescence. This narrative review provides a comprehensive overview of the current understanding of ASPD in pediatric and adolescent populations, examining key diagnostic challenges, developmental trajectories, and emerging treatment approaches. Recent research underscores the critical role of the early identification of conduct disorder (CD) and oppositional defiant disorder (ODD) as precursors to ASPD. Specific attention is given to biological, environmental, and psychosocial risk factors, including genetic predispositions, family dynamics, and socio-economic adversity. Additionally, neuro-psychological research highlights deficits in executive function, emotion regulation, and social cognition, which may underline the persistent antisocial patterns. Neuroimaging studies suggest atypical neural activity in regions associated with empathy, reward processing, and impulse control. Effective intervention remains a challenge, as treatment options are limited and often complicated by co-occurring conditions, such as attention deficit hyperactivity disorder (ADHD) and mood disorders. Promising evidence supports the efficacy of integrative, multimodal approaches combining behavioral therapy, family interventions, and pharmacotherapy to reduce symptom severity and improve long-term outcomes. The review concludes by advocating for a public health approach that emphasizes prevention and early intervention, aiming to mitigate the progression to full ASPD in adulthood.
```

### Paper 17/44 — `P-A4567C5BCB`
- **paper_id:** `P-A4567C5BCB`
- **Title:** SNP rs10420324 in the AMPA receptor auxiliary subunit TARP γ-8 regulates the susceptibility to antisocial personality disorder
- **Authors:** Peng SX, Wang YY, Zhang M, Zang YY et al. (2021) · **Venue:** Scientific reports
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In the brain, AMPA receptors mediate fast excitatory neurotransmission, the dysfunction of which leads to neuropsychiatric disorders. Synaptic function of AMPA receptors is tightly controlled by a protein group called transmembrane AMPAR regulatory proteins (TARPs). TARP γ-8 (also known as CACNG8) preferentially expresses in the hippocampus, cortex and subcortical regions that are critical for emotion generation indicating its association with psychiatric disorders. Here, we identified rs10420324 (T/G), a SNP located in the human CACNG8 gene, regulated reporter gene expression in vitro and TARP γ-8 expression in the human brain. A guanine at the locus (rs10420324G) suppressed transcription likely through modulation of a local G-quadruplex DNA structure. Consistent with these observations, the frequency of rs10420324G was higher in patients with anti-social personality disorder (ASPD) than in controls, indicating that rs10420324G in CACNG8 is more voluntary for ASPD. We then characterized the behavior of TARP γ-8 knockout and heterozygous mice and found that consistent with ASPD patients who often exhibit impulsivity, aggression, risk taking, irresponsibility and callousness, a decreased γ-8 expression in mice displayed similar behaviors. Furthermore, we found that a decrease in TARP γ-8 expression impaired synaptic AMPAR functions in layer 2-3 pyramidal neurons of the prefrontal cortex, a brain region that inhibition leads to aggression, thus explaining, at least partially, the neuronal basis for the behavioral abnormality. Taken together, our study indicates that TARP γ-8 expression level is associated with ASPD, and that the TARP γ-8 knockout mouse is a valuable animal model for studying this psychiatric disease.
```

### Paper 18/44 — `P-EE3E9D853D`
- **paper_id:** `P-EE3E9D853D`
- **Title:** Latent triple trajectories of substance use as predictors for the onset of antisocial personality disorder among urban African American and Puerto Rican adults: A 22-year longitudinal study
- **Authors:** Lee JY, Pahl K, Kim W (2022) · **Venue:** Substance abuse
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `epidemiology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `epidemiological_cohort` | **Citations:** 2 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Background:Antisocial personality disorder (ASPD) incurs a high cost to society due to the high risk of violent and nonviolent offenses associated with this personality disorder, thus making the examination of the etiology and the onset of ASPD an important public health concern.Method:The present study consisted of five waves of data collection of the Harlem Longitudinal Development Study (N=674). In the Cox proportional hazard model, latent multiple substance use trajectories from mid-adolescence to emerging adulthood (mean age 14 to mean age 24) were used as a predictor for the onset of ASPD during emerging adulthood to the mid-thirties (mean age 24 to mean age 36). The control variables were gender, ethnicity, problem behaviors, and victimization.Results:In the multiple Cox proportional hazard model, the high (HR = 2.74, p<0.001) and the increasing frequency of (HR = 2.55, p<0.001) use on alcohol, cigarette, and cannabis latent trajectory groups were associated with an increased hazard of ASPD onset as compared with the no or low frequency of use on alcohol, cigarette, and cannabis latent trajectory group after controlling for demographic factors and earlier problem behaviors as well as victimization.Conclusions:The implications of this study for the prediction of adult ASPD onset time may focus on the early use of alcohol, cigarette, and cannabis from mid adolescence to emerging adulthood.

INTRODUCTION:
Antisocial personality disorder (ASPD) is a disorder characterized by an enduring pattern of behaviors showing a lack of regard for the rights of others. Its onset is typically in childhood in the form of conduct disorder and it continues through adolescence and adulthood. ASPD typically peaks during young adulthood and into the early forties (ages 24–44).1 It is estimated that 0.2–3.3% of the population are affected by ASPD1; however, estimates vary markedly by gender as well as population. For example, ASPD is diagnosed more frequently in men than in women.2 Population estimate for men was 5.5%; for women, it was 1.9%.3 In terms of race/ethnicity, the prevalence of personality disorders including ASPD among African Americans (14.7%) was somewhat lower than among Latinos (17.2%).4 ASPD incurs a high cost to society due to the high risk of violent and nonviolent offending behaviors associated with this personality disorder,5 thus making the examination of the etiology and the onset of ASPD an important public health concern.ASPD is associated with two personality trait variables: impulsiveness and aggressiveness,6 both have also been associated with adolescent problem behavior and are characteristic of childhood conduct disorder.7 In fact, impaired self-control, a hallmark of ASPD, is one of the major contributing factors to violent and criminal behaviors that are often associated with ASPD.8 For example, ASPD has been found to be related to risk-taking behaviors, such as betting and impulsivity.9 These same personality traits are also related to the problematic use of substances.10,11 Indeed, a longitudinal study based on a large community sample found that, compared with members of the group consisting of only occasional alcohol use, those in the group which included participants reporting high levels of alcohol, cigarette, and cannabis use had significantly greater odds of having ASPD.12In addition to impulsivity and substance use, notably physical and/or sexual victimization are related to ASPD. For example, a study of heterosexual couples found that ASPD was linked to significantly higher levels of perpetration of intimate partner violence and victimization.13 In another study of incarcerated women and men, those who had a history of physical trauma were five times more likely to be diagnosed with ASPD than those without such a history.14 In a related vein, those with ASPD reported a high frequency of severe physical and sexual abuse in childhood.15Research showing associations of ASPD with its correlates uses the ASPD measures of which assessed at one point in time. It is, therefore, not known when the onset of ASPD occurred. The current study sought to fill this gap by assessing ASPD at four points in
```

### Paper 19/44 — `P-BA04E4BDF6`
- **paper_id:** `P-BA04E4BDF6`
- **Title:** A Systematic Review and Meta-analysis of Parental Depression, Antidepressant Usage, Antisocial Personality Disorder, and Stress and Anxiety as Risk Factors for Attention-Deficit/Hyperactivity Disorder (ADHD) in Children
- **Authors:** Robinson LR, Bitsko RH, O'Masta B, Holbrook JR et al. (2024) · **Venue:** Prevention science : the official journal of the Society for Prevention Research
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 48 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Poor parental mental health and stress have been associated with children's mental disorders, including attention-deficit/hyperactivity disorder (ADHD), through social, genetic, and neurobiological pathways. To determine the strength of the associations between parental mental health and child ADHD, we conducted a set of meta-analyses to examine the association of parent mental health indicators (e.g., parental depression, antidepressant usage, antisocial personality disorder, and stress and anxiety) with subsequent ADHD outcomes in children. Eligible ADHD outcomes included diagnosis or symptoms. Fifty-eight articles published from 1980 to 2019 were included. We calculated pooled effect sizes, accounting for each study's conditional variance, separately for test statistics based on ADHD as a dichotomous (e.g., diagnosis or clinical cutoffs) or continuous measurement (e.g., symptoms of ADHD subtypes of inattentiveness and hyperactivity/impulsivity). Parental stress and parental depression were significantly associated with increased risk for ADHD overall and both symptoms and diagnosis. Specifically, maternal stress and anxiety, maternal prenatal stress, maternal depression, maternal post-partum depression, and paternal depression were positively associated with ADHD. In addition, parental depression was associated with symptoms of ADHD inattentive and hyperactive/impulsive subtypes. Parental antisocial personality disorder was also positively associated with ADHD overall and specifically ADHD diagnosis. Prenatal antidepressant usage was associated with ADHD when measured dichotomously only. These findings raise the possibility that prevention strategies promoting parental mental health and addressing parental stress could have the potential for positive long-term impacts on child health, well-being, and behavioral outcomes.
```

### Paper 20/44 — `P-73C2BE25A1`
- **paper_id:** `P-73C2BE25A1`
- **Title:** Cultivating conscience: Moral neurohabilitation of adolescents and young adults with conduct and/or antisocial personality disorders
- **Authors:** Tuck N, Glenn LM (2021) · **Venue:** Bioethics
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `bioethics_law` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractIndividuals diagnosed with conduct disorder (CD) in childhood and adolescence are at risk for increasingly maladaptive and dangerous behaviors, which unchecked, can lead to antisocial personality disorder (ASPD) in adulthood. Children with CD, especially those with the callous unemotional subgroup qualifier (“limited prosocial emotions”/DSM‐5), present with a more severe pattern of delinquency, aggression, and antisocial behavior, all markings of prodrome ASPD. Given this recognized diagnostic trajectory, with a pathological course playing out tragically at the individual, familial, and societal level, and lack of effective remediation via current standards of care, we posit an alternate treatment approach; case‐specific compulsory moral habilitation aimed at rectifying the undeveloped affective domain of adolescents and young adults suffering from these disorders. We begin with a brief historical overview of response to mental illness, review CD and ASPD diagnostic criteria and treatment limitations, and posit a unique neurohabilitative approach that focuses on the absent affective moral development of these populations. Next, we invoke a public health safety argument to justify case‐specific compulsory moral habilitation, discuss neurotechnologies to be considered in treatment, and conclude with ethical considerations and suggestions for further research.

INTRODUCTION:
IINTRODUCTIONThe interest in this topic is motivated by the authors’ respective professional experiences working with emotionally challenged adolescents and young adults. The first author’s extensive clinical experience counseling adolescents in hospitals and school settings has highlighted the distinctions in behavioral profiles and treatment implications between those demonstrating remorse following episodes of impulsive, explosive behaviors, and those devoid of any culpability, boasting satisfaction at having perpetrated calculated acts of harm. The second author’s experiences as a trial attorney and guardian ad litem for juveniles in the justice system prompted her to do her own research and connect with the first author.The mental health and legal systems end up dealing with these individuals in a punitive manner, after harms have already been committed. But the authors assert that, in light of recognizable behavioral trajectories, a preventative treatment approach should, and finally can, be the first recourse.

HISTORICAL PERSPECTIVE:
IIHISTORICAL PERSPECTIVEThe history of treatment for mental illness has been plagued by centuries of superstition, ignorance, and inhumanity. People exhibiting bizarre or deviant behaviors were often viewed as spiritually “sick”, “guilty”, or “possessed by the devil”, requiring religious or punitive interventions. In the 18th century, medical generalists with peripheral interests in mental disorders, colloquially referred to as “mad‐doctors”,1 would make home visits to consult on family members exhibiting strange behaviors; family members who were kept out of public sight. But, with the dawn of the industrial revolution and people flocking to urban centers for work, mental illness became a more visible, and hence “societal” problem, as individuals exhibiting strange or frightening behaviors ended up in prisons or on the streets.The next societal response to the chronically and acutely mentally ill would take the form of institutionalization in state‐run mental facilities that became “dumping grounds” for populations of all ages and manner of physical, mental, and/or developmental disability. Response to mental illness would shift from “management” to “treatment” in the late 18th, early 19th centuries, with the introduction of psychoanalysis and talk‐therapies, and again in the 1950s, through pharmacologic administration of chlorpromazine (Thorazine) for the treatment of psychoses (e.g., in schizophrenia). But news reports of electroconvulsive shock therapies and psychosurgeries (lobotomies) performed with questionable consent practices in hospitals like Willowbrook2 and Pilgrim State, sparked public outrage and cries for reform, leading to a protracted period of deinstitutionalization, and an overhau
```

### Paper 21/44 — `P-3B5DDADA58`
- **paper_id:** `P-3B5DDADA58`
- **Title:** Impulsive and premeditated aggression in male offenders with antisocial personality disorder
- **Authors:** Azevedo J, Vieira-Coelho M, Castelo-Branco M, Coelho R et al. (2020) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Aggression is a clinical symptom of various psychiatric disorders that can be conceptualised as a physical act towards another person with the intent to cause harm. In antisocial personality disorder (ASPD), aggression is a frequent manifestation that differently compromise therapeutic and prognostic goals according to its impulsive or premeditated categorisation. ASPD is characterised by high levels of impulsivity, psychopathic traits, and a high prevalence of co-morbid substance use disorders (SUDs). Aggression in ASPD patients may determine long and recurrent imprisonment thus representing a challenge clinicians and legal experts face. Objectives Our aims were to characterise impulsive and premeditated aggression in male ASPD offenders as well as to determine the potential role of SUDs, impulsivity, and psychopathic traits as predictors. Materials and methods In this cross-sectional study we evaluated a sample of ASPD offenders with a battery of clinical and psychometric, standardised instruments: the Psychopathy Checklist-Revised (PCL-R), the European Version of the Addiction Severity Index (EuropASI), the Barratt Impulsivity Scale Version 11 (BIS-11), and the Impulsive/Premeditated Aggression Scale (IPAS). Results We used a total sample of 134 offenders, all of whom were male. ASPD patients (n = 96) had a 71.9% prevalence of impulsive aggression and a 28.1% prevalence of premeditated aggression. ASPD patients with impulsive aggression had significantly lower scores of total PCL-R (p Conclusions The aggression type that is associated with ASPD is mainly impulsive in nature. ASPD patients who have higher scores of psychopathic traits have a lower probability of exhibiting impulsive aggression and a higher probability of exhibiting premeditated aggression. Although ASPD patients have high levels of impulsivity and a high frequency of SUDs, these two variables were not predictors of the aggression type.
```

### Paper 22/44 — `P-5B9B12AC4E`
- **paper_id:** `P-5B9B12AC4E`
- **Title:** Psychological interventions for antisocial personality disorder
- **Authors:** Gibbon S, Khalifa NR, Cheung NH, Völlm BA et al. (2020) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Antisocial personality disorder (AsPD) is associated with poor mental health, criminality, substance use and relationship difficulties. This review updates Gibbon 2010 (previous version of the review). Objectives To evaluate the potential benefits and adverse effects of psychological interventions for adults with AsPD. Search methods We searched CENTRAL, MEDLINE, Embase, 13 other databases and two trials registers up to 5 September 2019. We also searched reference lists and contacted study authors to identify studies. Selection criteria Randomised controlled trials of adults, where participants with an AsPD or dissocial personality disorder diagnosis comprised at least 75% of the sample randomly allocated to receive a psychological intervention, treatment-as-usual (TAU), waiting list or no treatment. The primary outcomes were aggression, reconviction, global state/functioning, social functioning and adverse events. Data collection and analysis We used standard methodological procedures expected by Cochrane. Main results This review includes 19 studies (eight new to this update), comparing a psychological intervention against TAU (also called 'standard Maintenance'(SM) in some studies). Eight of the 18 psychological interventions reported data on our primary outcomes. Four studies focussed exclusively on participants with AsPD, and 15 on subgroups of participants with AsPD. Data were available from only 10 studies involving 605 participants. Eight studies were conducted in the UK and North America, and one each in Iran, Denmark and the Netherlands. Study duration ranged from 4 to 156 weeks (median = 26 weeks). Most participants (75%) were male; the mean age was 35.5 years. Eleven studies (58%) were funded by research councils. Risk of bias was high for 13% of criteria, unclear for 54% and low for 33%. Cognitive behaviour therapy (CBT) + TAU versus TAU One study (52 participants) found no evidence of a difference between CBT + TAU and TAU for physical aggression (odds ratio (OR) 0.92, 95% CI 0.28 to 3.07; low-certainty evidence) for outpatients at 12 months post-intervention. One study (39 participants) found no evidence of a difference between CBT + TAU and TAU for social functioning (mean difference (MD) -1.60 points, 95% CI -5.21 to 2.01; very low-certainty evidence), measured by the Social Functioning Questionnaire (SFQ; range = 0-24), for outpatients at 12 months post-intervention. Impulsive lifestyle counselling (ILC) + TAU versus TAU One study (118 participants) found no evidence of a difference between ILC + TAU and TAU for trait aggression (assessed with Buss-Perry Aggression Questionnaire-Short Form) for outpatients at nine months (MD 0.07, CI -0.35 to 0.49; very low-certainty evidence). One study (142 participants) found no evidence of a difference between ILC + TAU and TAU alone for the adverse event of death (OR 0.40, 95% CI 0.04 to 4.54; very low-certainty evidence) or incarceration (OR 0.70, 95% CI 0.27 to 1.86; very low-certainty evidence) for outpatients between three and nine months follow-up. Contingency management (CM) + SM versus SM One study (83 participants) found evidence that, compared to SM alone, CM + SM may improve social functioning measured by family/social scores on the Addiction Severity Index (ASI; range = 0 (no problems) to 1 (severe problems); MD -0.08, 95% CI -0.14 to -0.02; low-certainty evidence) for outpatients at six months. 'Driving whilst intoxicated' programme (DWI) + incarceration versus incarceration One study (52 participants) found no evidence of a difference between DWI + incarceration and incarceration alone on reconviction rates (hazard ratio 0.56, CI -0.19 to 1.31; very low-certainty evidence) for prisoner participants at 24 months. Schema therapy (ST) versus TAU One study (30 participants in a secure psychiatric hospital, 87% had AsPD diagnosis) found no evidence of a difference between ST and TAU for the number of participants who were reconvicted (OR 2.81, 95% CI 0.11 to 74.56, P = 0.54) at three years. The same study found that ST may be more likely to improve social functioning (assessed by the mean number of days until patients gain unsupervised leave (MD -1
```

### Paper 23/44 — `P-6A41187022`
- **paper_id:** `P-6A41187022`
- **Title:** The Role of Oxytocin in Antisocial Personality Disorders: A Systematic Review of the Literature
- **Authors:** Gedeon T, Parry J, Völlm B (2019) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background and aims: Antisocial personality disorder is an enduring mental disorder associated with significant disease burden and treatment difficulties. This is apparent within forensic populations. There is growing evidence to suggest that treatment with oxytocin could have some benefit in treating a range of psychiatric disorders. There are no reviews studying the use of oxytocin for patients with ASPD. We aim to present the first literature review on the use of oxytocin in patients with ASPD. Method: We searched relevant databases for original research on effect of oxytocin upon persons with a diagnosis of ASPD or healthy participants with symptoms seen in ASPD. Studies were included if they included healthy participants that evaluated the effect of oxytocin on symptoms relevant to ASPD, including empathy, inhibitory control, compliance, conformity, aggression, violence, and moral responsibility. Results: Thirty-six studies were included. There were a range of study designs, including randomized controlled trials, double blinded, single blinded, and unblinded controlled trials. The sample sizes in studies ranged from 20 to 259 participants. Studies looked at participants with a diagnosis of ASPD and participants with symptoms relevant to ASPD, including empathy, inhibitory control, compliance, conformity, aggression, violence, and moral responsibility. Oxytocin was found to demonstrate diversified effects, in most cases being associated with socially positive or non-criminogenic behaviors. However, some studies found opposite, and non-desirable, effects, e.g., an increase in violent inclinations to partners. The two studies looking at participants with ASPD had a number of limitations and had conflicting results on the impact that OT has on aggression in ASPD. Conclusions: This is the first systematic literature review exploring the potential use of oxytocin in managing ASPD and the symptoms of ASPD. It is apparent that there is a body of evidence addressing related symptoms in healthy individuals. There were diversified effects with oxytocin showing some benefits in promoting positive effects on symptoms of ASPD, but there were also studies showing non-desirable effects. It is difficult to draw any direct inferences from healthy control studies. Further high quality large sample studies are required to explore the effects of oxytocin in those with ASPD.
```

### Paper 24/44 — `P-694487D6B7`
- **paper_id:** `P-694487D6B7`
- **Title:** Cool and hot executive function impairments in violent offenders with antisocial personality disorder with and without psychopathy
- **Authors:** De Brito SA, Viding E, Kumari V, Blackwood N et al. (2013) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 66 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Impairments in executive function characterize offenders with antisocial personality disorder (ASPD) and offenders with psychopathy. However, the extent to which those impairments are associated with ASPD, psychopathy, or both is unknown. Methods The present study examined 17 violent offenders with ASPD and psychopathy (ASPD+P), 28 violent offenders with ASPD without psychopathy (ASPD-P), and 21 healthy non-offenders on tasks assessing cool (verbal working memory and alteration of motor responses to spatial locations) and hot (reversal learning, decision-making under risk, and stimulus-reinforcement-based decision-making) executive function. Results In comparison to healthy non-offenders, violent offenders with ASPD+P and those with ASPD-P showed similar impairments in verbal working memory and adaptive decision-making. They failed to learn from punishment cues, to change their behaviour in the face of changing contingencies, and made poorer quality decisions despite longer periods of deliberation. Intriguingly, the two groups of offenders did not differ significantly from the non-offenders in terms of their alteration of motor responses to spatial locations and their levels of risk-taking, indicated by betting, and impulsivity, measured as delay aversion. The performance of the two groups of offenders on the measures of cool and hot executive function did not differ, indicating shared deficits. Conclusions These documented impairments may help to explain the persistence of antisocial behaviours despite the known risks of the negative consequences of such behaviours.
```

### Paper 25/44 — `P-CDA878B1D8`
- **paper_id:** `P-CDA878B1D8`
- **Title:** Reduced prefrontal gray matter volume and reduced autonomic activity in antisocial personality disorder
- **Authors:** Raine A, Lencz T, Bihrle S, LaCasse L et al. (2000) · **Venue:** Archives of general psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 477 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Major damage to gray and white matter in the prefrontal cortex and autonomic deficits have been found to result in pseudopsychopathic personality in patients with neurological disorders, but it is not known whether people with antisocial personality disorder (APD) in the community who do not have discernable brain trauma also have subtle prefrontal deficits. Methods Prefrontal gray and white matter volumes were assessed using structural magnetic resonance imaging in 21 community volunteers with APD (APD group) and in 2 control groups, comprising 34 healthy subjects (control group), 26 subjects with substance dependence (substance-dependent group), and 21 psychiatric controls. Autonomic activity (skin conductance and heart rate) was also assessed during a social stressor in which participants gave a videotaped speech on their faults. Results The APD group showed an 11.0% reduction in prefrontal gray matter volume in the absence of ostensible brain lesions and reduced autonomic activity during the stressor. These deficits predicted group membership independent of psychosocial risk factors. Conclusions To our knowledge, these findings provide the first evidence for a structural brain deficit in APD. This prefrontal structural deficit may underlie the low arousal, poor fear conditioning, lack of conscience, and decision-making deficits that have been found to characterize antisocial, psychopathic behavior.
```

### Paper 26/44 — `P-19CA84C130`
- **paper_id:** `P-19CA84C130`
- **Title:** Attention-Deficit/Hyperactivity Disorder (ADHD), antisociality and delinquent behavior over the lifespan
- **Authors:** Retz W, Ginsberg Y, Turner D, Barra S et al. (2021) · **Venue:** Neuroscience and biobehavioral reviews
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with attention-deficit/hyperactivity disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 78 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Attention-Deficit/Hyperactivity Disorder (ADHD) is closely linked to the development of conduct problems during socialization in early life and to an increased risk for antisocial activities and delinquency over the lifespan. The interaction between ADHD and common comorbid disorders like substance use disorders as well as changing environmental conditions could mediate the course of antisocial and delinquent behavior with increasing age. However, this complex interaction is only partially understood so far. This review presents current knowledge about the association of ADHD with antisociality and the development of delinquent behavior. Thereby, the relationships between ADHD, conduct disorder and antisocial personality disorder in offenders are discussed, as well as the impact of comorbid psychiatric disorders and psychosocial conditions on offending behavior. Also, treatment studies in offender populations with ADHD are presented. Although our understanding of the role of ADHD in the development of criminal behavior has substantially improved during the last two decades, more research is needed to further elucidate the mechanisms generating unfavorable outcomes and to engender adequate treatment strategies for this population at risk. Moreover, more attention is needed on children with conduct problems in order to avoid antisocial or delinquent behaviors over the lifespan.
```

### Paper 27/44 — `P-68BCC5C508`
- **paper_id:** `P-68BCC5C508`
- **Title:** Methylation at 5HTT mediates the impact of child sex abuse on women's antisocial behavior: an examination of the Iowa adoptee sample
- **Authors:** Beach SR, Brody GH, Todorov AA, Gunter TD et al. (2011) · **Venue:** Psychosomatic medicine
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 128 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To examine epigenetic processes linking childhood sex abuse to symptoms of antisocial personality disorder (ASPD) in adulthood and to investigate the possibility that the link between childhood sex abuse and deoxyribonucleic acid methylation at the 5HTT promoter might represent a pathway of long-term impact on symptoms of ASPD. Method Deoxyribonucleic acid was prepared from lymphoblast cell lines derived from 155 female participants in the latest wave of the Iowa Adoptee Study. Methylation at 71 CpG residues was determined by quantitative mass spectroscopy, and the resulting values were averaged to produce an average CpG ratio for each participant. Simple associations and path analyses within an Mplus framework were examined to characterize the relationships among childhood sex abuse, overall level of methylation among women, and subsequent antisocial behavior in adulthood. Direct effects of biological parent psychopathology and 5HTT genotype were controlled. Results Replicating prior work, we found that a significant effect of childhood sex abuse on methylation of the 5HTT promoter region emerged for women. In addition, a significant effect of methylation at 5HTT on symptoms of ASPD emerged. Conclusions Child sex abuse may create long-lasting changes in methylation of the promoter region of 5HTT in women. Furthermore, hypermethylation may be one mechanism linking childhood sex abuse to changes in risk for adult antisocial behavior in women. Better understanding of the methylome may prove critical in understanding the role of childhood environments on long-term psychiatric sequelae.
```

### Paper 28/44 — `P-A9299A2899`
- **paper_id:** `P-A9299A2899`
- **Title:** Prevalence, correlates, and comorbidity of DSM-IV antisocial personality syndromes and alcohol and specific drug use disorders in the United States: results from the national epidemiologic survey on alcohol and related conditions
- **Authors:** Compton WM, Conway KP, Stinson FS, Colliver JD et al. (2005) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 271 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The purpose of this study was to provide nationally representative data on the prevalence, sociodemographic correlates, and comorbidity of antisocial syndromes across alcohol and 8 specific drug use disorders, including sedative, tranquilizer, opiate, stimulant, hallucinogen, cannabis, cocaine, and inhalant/solvent abuse and dependence. Method This study is based on a nationally representative sample of adults. Lifetime prevalences of antisocial syndromes were estimated and logistic regression analyses were used to examine associations between antisocial syndromes and sociodemographic characteristics and substance use disorders. Diagnoses were made according to the criteria of the DSM-IV using the National Institute on Alcohol Abuse and Alcoholism Alcohol Use Disorder and Associated Disabilities Interview Schedule-DSM-IV Version. Results The lifetime prevalences of antisocial personality disorder (APD), conduct disorder, and adult antisocial behavior were 3.6%, 1.1%, and 12.3%, respectively. Prevalences of alcohol use disorders and drug use disorders were 30.3% and 10.3%, respectively. In general, men and individuals who were younger, widowed/separated/divorced, of lower socioeconomic status, and living in urban areas or in the West were more likely to have antisocial syndromes. Native Americans were more likely and Asians and Hispanics were less likely to have APD and adult antisocial behavior. Virtually all of the associations between APD and adult antisocial behavior and specific substance use disorders were positive and statistically significant (p Conclusion Comorbidity of specific substance disorders with antisocial syndromes is very common in the U.S. population. Further work in many directions is indicated by the results of this study, including the factors that give rise to the associations and the treatment and prevention implications of these conditions when comorbid.
```

### Paper 29/44 — `P-7C042CB171`
- **paper_id:** `P-7C042CB171`
- **Title:** Pharmacological interventions for antisocial personality disorder
- **Authors:** Khalifa NR, Gibbon S, Völlm BA, Cheung NH et al. (2020) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `philosophy_epistemology` | **Design Hint:** `meta_analysis` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Antisocial personality disorder (AsPD) is associated with rule-breaking, criminality, substance use, unemployment, relationship difficulties, and premature death. Certain types of medication (drugs) may help people with AsPD. This review updates a previous Cochrane review, published in 2010. Objectives To assess the benefits and adverse effects of pharmacological interventions for adults with AsPD. Search methods We searched CENTRAL, MEDLINE, Embase, 13 other databases and two trials registers up to 5 September 2019. We also checked reference lists and contacted study authors to identify studies. Selection criteria Randomised controlled trials in which adults (age 18 years and over) with a diagnosis of AsPD or dissocial personality disorder were allocated to a pharmacological intervention or placebo control condition. Data collection and analysis Four authors independently selected studies and extracted data. We assessed risk of bias and created 'Summary of findings tables' and assessed the certainty of the evidence using the GRADE framework. The primary outcomes were: aggression; reconviction; global state/global functioning; social functioning; and adverse events. Main results We included 11 studies (three new to this update), involving 416 participants with AsPD. Most studies (10/11) were conducted in North America. Seven studies were conducted exclusively in an outpatient setting, one in an inpatient setting, and one in prison; two studies used multiple settings. The average age of participants ranged from 28.6 years to 45.1 years (overall mean age 39.6 years). Participants were predominantly (90%) male. Study duration ranged from 6 to 24 weeks, with no follow-up period. Data were available from only four studies involving 274 participants with AsPD. All the available data came from unreplicated, single reports, and did not allow independent statistical analysis to be conducted. Many review findings were limited to descriptive summaries based on analyses carried out and reported by the trial investigators. No study set out to recruit participants on the basis of having AsPD; many participants presented primarily with substance abuse problems. The studies reported on four primary outcomes and six secondary outcomes. Primary outcomes were aggression (six studies) global/state functioning (three studies), social functioning (one study), and adverse events (seven studies). Secondary outcomes were leaving the study early (eight studies), substance misuse (five studies), employment status (one study), impulsivity (one study), anger (three studies), and mental state (three studies). No study reported data on the primary outcome of reconviction or the secondary outcomes of quality of life, engagement with services, satisfaction with treatment, housing/accommodation status, economic outcomes or prison/service outcomes. Eleven different drugs were compared with placebo, but data for AsPD participants were only available for five comparisons. Three classes of drug were represented: antiepileptic; antidepressant; and dopamine agonist (anti-Parkinsonian) drugs. We considered selection bias to be unclear in 8/11 studies, attrition bias to be high in 7/11 studies, and performance bias to be low in 7/11 studies. Using GRADE, we rated the certainty of evidence for each outcome in this review as very low, meaning that we have very little confidence in the effect estimates reported. Phenytoin (antiepileptic) versus placebo One study (60 participants) reported very low-certainty evidence that phenytoin (300 mg/day), compared to placebo, may reduce the mean frequency of aggressive acts per week (phenytoin mean = 0.33, no standard deviation (SD) reported; placebo mean = 0.51, no SD reported) in male prisoners with aggression (skewed data) at endpoint (six weeks). The same study (60 participants) reported no evidence of difference between phenytoin and placebo in the number of participants reporting the adverse event of nausea during week one (odds ratio (OR) 1.00, 95% confidence interval (CI) 0.06 to 16.76; very low-certainty evidence). The study authors also reported that no important side effects were detectable via blood cell
```

### Paper 30/44 — `P-1DB3B0BC3D`
- **paper_id:** `P-1DB3B0BC3D`
- **Title:** Antisocial personality disorder and psychopathy: The AMPD in review
- **Authors:** Anderson JL, Kelley SE (2022) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The current review examines the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition (DSM-5) alternative model for personality disorders' (AMPD) operationalization of antisocial personality disorder (ASPD), particularly as it relates to the construct of psychopathy. We review the available literature on the AMPD conceptualization of ASPD, its potential improvement over previous versions of the DSM, and its relationship to established measures of psychopathy. In addition, we review the literature on the AMPD's psychopathy specifier, including its utility in differentiating between ASPD and psychopathy. We provide a critical commentary for what these findings mean moving forward and discuss areas for future research direction. We argue that the DSM-5 conceptualization of ASPD is a vast improvement over previous iterations of the diagnosis; however, we discuss potential limitations and disagreements that could arise in its overlap with the construct of psychopathy. Finally, we argue that work moving forward should focus more broadly on dimensional traits and their prediction of outcomes, rather than continuing to seek diagnostic accuracy in conceptualizing ASPD and/or psychopathy and that the AMPD provides a good framework for this work. (PsycInfo Database Record (c) 2022 APA, all rights reserved).
```

### Paper 31/44 — `P-4111AA5217`
- **paper_id:** `P-4111AA5217`
- **Title:** Establishing an optimal working relationship with patients with an antisocial personality disorder. Aspects and processes in the therapeutic alliance
- **Authors:** Aerts JEM, Rijckmans MJN, Bogaerts S, van Dam A (2023) · **Venue:** Psychology and psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Developing good interpersonal relationships is one of the main impediments for people with an antisocial personality disorder (ASPD). However, in treatment of psychiatric disorders, establishing a strong therapeutic alliance (TA) is important for effective treatment. Nevertheless, there is little knowledge on how to establish this TA with this challenging patient group. This study investigates which factors are important in TA development. Method For this study, a qualitative research methodology is applied. In-depth interviews with therapists experienced in treating ASPD were conducted and analysed through thematic analysis. Results The analysis revealed six themes important in alliance formation: the patient's needs, regulating interpersonal dynamics, connective attitude, connective skills, treatment process and treatment goals. Each theme is defined including aspects of the recommended therapeutic attitude and required skills for therapists working with patients with ASPD. Conclusions This study determined that, for therapists working with patients with ASPD, several key factors are essential in establishing a strong TA. These factors include the ability to be firm, authentic, non-judgmental and genuinely involved. An attentive presence is crucial, in which the therapist takes initiative in establishing contact and makes the patient feel that he is truly seen as an autonomous and equal person. In doing so, the therapist needs to provide clarity and structure while remaining perceptive to boundary violations. The therapist must be able to set limits using a clear yet kind tone of voice. Furthermore, it was notable that an intensive appeal is made to the therapist's reflective capacity in these treatments.
```

### Paper 32/44 — `P-2510061FC9`
- **paper_id:** `P-2510061FC9`
- **Title:** Personality disorders, violence and antisocial behaviour: updated systematic review and meta-regression analysis
- **Authors:** Chow RTS, Yu R, Geddes JR, Fazel S (2025) · **Venue:** The British journal of psychiatry : the journal of mental science
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Links between personality disorders and antisocial outcomes has not examined individual personality disorders, and the contribution of comorbidities remain uncertain. Previous systematic reviews are dated. Aims To synthesise evidence from observational studies on the risk of antisocial outcomes and recidivism associated with personality disorders. Method We searched six bibliographic databases (up to March 2024) for observational studies examining the risk of antisocial behaviour, interpersonal violence and recidivism in individuals diagnosed with personality disorders, compared to controls. We explored sources of heterogeneity using subgroup analyses and meta-regression. Results We identified 21 studies involving 83 418 individuals with personality disorders from 10 countries examining antisocial and violent outcomes (Aim 1), and 39 studies of 14 131 individuals from 13 countries with recidivism (or repeat offending) as the outcome (Aim 2). We found increased risks of violence among individuals with any personality disorder (odds ratio 4.5, 95% CI 3.0-6.7), particularly antisocial personality disorder (odds ratio 7.6, 95% CI 5.1-11.5) and borderline personality disorder (odds ratio 2.6, 95% CI 1.8-3.9). Individuals with any personality disorder (odds ratio 2.3, 95% CI 2.0-2.6) and antisocial personality disorder (odds ratio 2.8, 95% CI 1.6-4.9) also demonstrated an elevated risk of recidivism. Personality disorder types and comorbid substance use disorder were associated with between-study heterogeneity. Conclusions The assessment and management of personality disorders should be considered as part of violence prevention strategies. Improving identification and treatment of comorbid substance misuse may reduce adverse outcomes in individuals with personality disorders.
```

### Paper 33/44 — `P-E60BB20D3B`
- **paper_id:** `P-E60BB20D3B`
- **Title:** Oxytocin normalizes the implicit processing of fearful faces in psychopathy: a randomized crossover study using fMRI
- **Authors:** Tully J, Sethi A, Griem J, Paloyelis Y et al. (2023) · **Venue:** Nature. Mental health
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Adults with antisocial personality disorder with (ASPD + P) and without (ASPD - P) psychopathy commit the majority of violent crimes. Empathic processing abnormalities are particularly prominent in psychopathy, but effective pharmacological interventions have yet to be identified. Oxytocin modulates neural responses to fearful expressions in healthy populations. The current study investigates its effects in violent antisocial men. In a placebo-controlled, randomized crossover design, 34 violent offenders (19 ASPD + P; 15 ASPD - P) and 24 healthy non-offenders received 40 IU intranasal oxytocin or placebo and then completed an fMRI morphed faces task examining the implicit processing of fearful facial expressions. Increasing intensity of fearful facial expressions failed to appropriately modulate activity in the bilateral mid-cingulate cortex in violent offenders with ASPD + P, compared with those with ASPD - P. Oxytocin abolished these group differences. This represents evidence of neurochemical modulation of the empathic processing of others' distress in psychopathy.
```

### Paper 34/44 — `P-C9F8B123A8`
- **paper_id:** `P-C9F8B123A8`
- **Title:** Indirect Effects of Early Parenting on Adult Antisocial Outcomes via Adolescent Conduct Disorder Symptoms and Callous-Unemotional Traits
- **Authors:** Goulter N, McMahon RJ, Pasalich DS, Dodge KA (2020) · **Venue:** Journal of clinical child and adolescent psychology : the official journal for the Society of Clinical Child and Adolescent Psychology, American Psychological Association, Division 53
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with conduct disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Parental harsh punishment and warmth have been associated with child and adolescent conduct disorder (CD) symptoms and callous-unemotional (CU) traits (i.e., lack of guilt, empathy, and deficient affect); however, it is unclear whether the effect of these parenting behaviors on antisocial outcomes persists into adulthood. Thus, the present study aimed to test whether adolescent CD symptoms and CU traits mediate the effect of parental harsh punishment and warmth on adult antisocial outcomes (i.e., antisocial personality disorder (ASPD), externalizing psychopathology, partner violence, and violent and substance crime). Participants included the high-risk control and normative samples from the Fast Track project ( N = 753, male = 58%, African American = 46%). Harsh punishment during kindergarten through grades 1-2 predicted higher adolescent CD symptoms, and directly observed warmth during kindergarten through grades 1-2 predicted lower adolescent CU traits. Adolescent CD symptoms predicted greater adult substance crime, and adolescent CU traits predicted greater adult ASPD symptoms and externalizing psychopathology. Further, adolescent CD symptoms indirectly accounted for the effect of parental harsh punishment on adult substance crime, and adolescent CU traits indirectly accounted for the effect of parental warmth on ASPD symptoms and externalizing psychopathology. Findings support the importance of early interventions targeting parenting behaviors to reduce risk for the development of antisocial behavior, and inform developmental models of antisocial behavior in adolescence through adulthood.
```

### Paper 35/44 — `P-FED60B94C9`
- **paper_id:** `P-FED60B94C9`
- **Title:** No association between an allele at the D2 dopamine receptor gene (DRD2) and alcoholism
- **Authors:** Gelernter J, O'Malley S, Risch N, Kranzler HR et al. (1991) · **Venue:** JAMA
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (alcoholism) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 171 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective --We attempted to replicate a positive allelic association between the A1 allele of DRD2 (the D2 dopamine receptor locus) and alcoholism that has been reported. Design --We compared allele frequencies at the previously described Taq I restriction fragment length polymorphism system of DRD2 in alcoholics and random population controls. Subjects --The alcoholic subjects were 44 unrelated white individuals, diagnosed by direct structured interview to have alcohol dependence (by the Diagnostic and Statistical Manual of Mental Disorders, Revised Third Edition, criteria). The subjects in our random population control group (N = 68) were also white. Results --For the control group, allele frequencies at DRD2 were 0.20 (A1) and 0.80 (A2). For the alcoholic group overall, allele frequencies were 0.23 (A1) and 0.77 (A2). There were no significant differences in allele frequencies at the DRD2 locus between alcoholics and controls. The allele frequencies in both groups agreed closely with those observed in most previously described control populations. Subtyping the alcoholic group according to presence or absence of family history of alcoholism, presence or absence of antisocial personality disorder, age of onset, presence or absence of physical withdrawal symptoms, or recent alcohol consumption (as a measure of severity) did not in any case reveal significant differences in allele frequencies. Conclusion --We were not able to replicate the results previously reported. We conclude that our data do not support an allelic association between the A1 allele at DRD2 and alcoholism.
```

### Paper 36/44 — `P-4C9BBF02C0`
- **paper_id:** `P-4C9BBF02C0`
- **Title:** Prenatal exposure to wartime famine and development of antisocial personality disorder in early adulthood
- **Authors:** Neugebauer R, Hoek HW, Susser E (1999) · **Venue:** JAMA
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `epidemiology` | **Track:** `philosophy_epistemology` | **Design Hint:** `epidemiological_cohort` | **Citations:** 174 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Context Several observational epidemiological studies report an association of pregnancy and obstetric complications with development of antisocial personality disorder (ASPD) in offspring. However, the precise nature and timing of the hypothesized biological insults are not known. Objective To test whether severe maternal nutritional deficiency early in gestation is associated with risk for ASPD in offspring. Design and setting Retrospective cohort study. From October 1944 to May 1945, the German army blockaded food supplies to the Netherlands, subjecting the western Netherlands first to moderate (official food rations, 4200-6300 kJ/d) then to severe ( Participants Dutch men born in large urban areas in 1944-1946 who were given psychiatric examinations for military induction at age 18 years (N = 100543) were classified by the degree and timing of their prenatal exposure to nutritional deficiency based on their birthdate and birthplace. Main outcome measure Diagnosis of ASPD by psychiatric interview at time of medical examination for military induction, using the International Classification of Diseases, Sixth Revision (ICD-6). Results Men exposed prenatally to severe maternal nutritional deficiency during the first and/or second trimesters of pregnancy exhibited increased risk for ASPD (adjusted odds ratio [OR], 2.5; 95% confidence interval [CI], 1.5-4.2). Third-trimester exposure to severe nutritional deficiency and prenatal exposure to moderate nutritional deficiency were not associated with risk for ASPD. Conclusions Our data suggest that severe nutritional insults to the developing brain in utero may be capable of increasing the risk for antisocial behaviors in offspring. The possible implications of these findings for both developed countries and developing countries, where severe nutritional deficiency is widespread and often exacerbated by war, natural disaster, and forced migration, warrant study.
```

### Paper 37/44 — `P-AB97166D7D`
- **paper_id:** `P-AB97166D7D`
- **Title:** Oxytocin effects on amygdala reactivity to angry faces in males and females with antisocial personality disorder
- **Authors:** Jeung-Maarse H, Schmitgen MM, Schmitt R, Bertsch K et al. (2023) · **Venue:** Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `rct` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The amygdala is a key region in current neurocircuitry models of reactive aggression as it is crucially involved in detecting social threat and provocation. An increased amygdala reactivity to angry faces has been reported in aggression-prone individuals and the neuropeptide oxytocin (OT) could dampen anger-related amygdala reactivity in a number of mental disorders. One example is the antisocial personality disorder (ASPD) which has so far only been studied in limited numbers. To address the question whether OT can normalize amygdala hyperreactivity to emotional faces, we conducted a functional magnetic resonance imaging experiment with 20 men and 18 women with ASPD and 20 male and 20 female healthy control (HC) participants in a double-blind, randomized, placebo (PLC)-controlled within-subject design. Participants were exposed to an emotion classification task (fearful, angry, and happy faces) after receiving an intranasal dose (24 IU) of synthetic OT or PLC. We found OT to attenuate right amygdala hyperactivity to angry faces in participants with ASPD to such an extent that the intensity of amygdala activity in the ASPD group in the OT condition decreased to the level of amygdala activity in the PLC condition in the HC group. There was also a trend that OT effects were generally larger in women than in men. These findings suggest that OT differentially modulates the amygdala following social threatening or provoking cues in dependence of psychopathology (ASPD vs. HC) and sex (male vs. female). Particularly female ASPD patients could benefit from OT in the treatment of reactive aggression.
```

### Paper 38/44 — `P-B3C57F9FC8`
- **paper_id:** `P-B3C57F9FC8`
- **Title:** Trauma, PTSD, and the course of severe mental illness: an interactive model
- **Authors:** Mueser KT, Rosenberg SD, Goodman LA, Trumbetta SL (2002) · **Venue:** Schizophrenia research
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (ptsd) with secondary mention)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 214 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Traumatic life events, as defined by DSM-IV, are common among persons with severe mental illnesses (SMI) such as schizophrenia. Limited evidence suggests concomitantly high rates of posttraumatic stress disorder (PTSD) in this population. However, conceptual models do not exist for understanding the interactions between trauma, PTSD, and SMI. We propose a model, which is an extension of the stress-vulnerability model, in which PTSD is hypothesized to mediate the negative effects of trauma on the course of SMI. Our model posits that PTSD influences psychiatric disorders both directly, through the effects of specific PTSD symptoms including avoidance, overarousal, and re-experiencing the trauma, and indirectly, through the effects of common correlates of PTSD such as retraumatization, substance abuse, and difficulties with interpersonal relationships. We discuss the evidence supporting this model, and consider several intervening variables that are hypothesized to moderate the proposed relationships between PTSD and SMI, including social support, coping and competence, and antisocial personality disorder. Theoretical and clinical implications of the model are considered, as well as several methodological and nosological issues. We conclude with a brief discussion of directions for future research aimed at evaluating components of the model.
```

### Paper 39/44 — `P-DD3094ADC7`
- **paper_id:** `P-DD3094ADC7`
- **Title:** Refining the construct of psychopathy: towards a hierarchical model
- **Authors:** Cooke DJ, Michie C (2001) · **Venue:** Psychological assessment
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 569 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Psychopathy is characterized by diverse indicators. Clinical accounts have emphasized 3 distinct facets: interpersonal, affective, and behavioral. Research using the Psychopathy Checklist--Revised (PCL-R), however, has emphasized a 2-factor model. A review of the literature on the PCL-R and related measures of psychopathy, together with confirmatory factor analysis of PCL-R data from North American participants, indicates that the 2-factor model cannot be sustained. A 3-factor hierarchical model was developed in which a coherent superordinate factor, Psychopathy, is underpinned by 3 factors: Arrogant and Deceitful Interpersonal Style, Deficient Affective Experience, and Impulsive and Irresponsible Behavioral Style. The model was cross-validated on North American and Scottish PCL-R data, Psychopathy Screening Version data, and data derived from the Diagnostic and Statistical Manual of Mental Disorders (4th ed.; American Psychiatric Association, 1994) antisocial personality disorder field trial.
```

### Paper 40/44 — `P-93D3287988`
- **paper_id:** `P-93D3287988`
- **Title:** Psychopathy and conduct problems in children: II. Implications for subtyping children with conduct problems
- **Authors:** Christian RE, Frick PJ, Hill NL, Tyler L et al. (1997) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 183 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To test whether the presence of callous and unemotional (CU) traits designates a unique subgroup of children with conduct problems that corresponds more closely to adult conceptualizations of psychopathy. Method A clinic-referred sample of 120 children between the ages of 6 and 13 years were assessed using parent and teacher ratings of CU traits, as well as parent and teacher report on a structured interview assessing oppositional defiant disorder (ODD) and conduct disorder (CD) symptoms. Results A cluster analysis of the ratings of CU traits and ODD/ CD symptoms revealed four clusters of children, two of which had high rates of ODD and CD symptoms. One of these conduct problem clusters also exhibited high levels of CU traits (n = 11). These children had a greater number and variety of conduct problems, a stronger history of police contacts, and a stronger parental history of antisocial personality disorder, despite being of higher intelligence than other children with significant conduct problems (n = 29). Conclusion The presence of CU traits with significant conduct problems seems to designate a unique subgroup of antisocial children who show a very severe pattern of antisocial behavior and who correspond more closely to adult conceptualizations of psychopathy.
```

### Paper 41/44 — `P-9DA78A2423`
- **paper_id:** `P-9DA78A2423`
- **Title:** Lower amygdala fatty acid amide hydrolase in violent offenders with antisocial personality disorder: an [&lt;sup&gt;11&lt;/sup&gt;C]CURB positron emission tomography study
- **Authors:** Kolla NJ, Boileau I, Karas K, Watts JJ et al. (2021) · **Venue:** Translational psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Antisocial personality disorder (ASPD) imposes a high societal burden given the repetitive reactive aggression that affected individuals perpetrate. Since the brain endocannabinoid system (ECS) has been implicated in ASPD and aggressive behavior, we utilized [ 11 C]CURB positron emission tomography to investigate fatty acid amide hydrolase (FAAH), an enzyme of the ECS that degrades anandamide, in 16 individuals with ASPD and 16 control participants. We hypothesized that FAAH density would be lower in the amygdala for several reasons. First, decreased FAAH expression is associated with increased cannabinoid receptor 1 stimulation, which may be responsible for amygdala hyper-reactivity in reactive aggression. Second, the amygdala is the seat of the neural circuit mediating reactive aggression. Third, other PET studies of externalizing populations show reduced brain FAAH density. Conversely, we hypothesized that FAAH expression would be greater in the orbitofrontal cortex. Consistent with our hypothesis, we found that amygdala FAAH density was lower in the amygdala of ASPD (p = 0.013). Cerebellar and striatal FAAH expression were inversely related with impulsivity (cerebellum: r = -0.60, p = 0.017; dorsal caudate: r = -0.58, p = 0.023; dorsal putamen: r = -0.55, p = 0.034), while cerebellar FAAH density was also negatively associated with assaultive aggression (r = -0.54, p = 0.035). ASPD presents high levels of disruptive behavior with few, if any, efficacious treatment options. Novel therapeutics that increase FAAH brain levels in a region-specific manner could hold promise for attenuating certain symptom clusters of ASPD, although our results require replication.
```

### Paper 42/44 — `P-79561AE24C`
- **paper_id:** `P-79561AE24C`
- **Title:** Predictive validity of callous-unemotional traits measured in early adolescence with respect to multiple antisocial outcomes
- **Authors:** McMahon RJ, Witkiewitz K, Kotler JS, Conduct Problems Prevention Research Group (2010) · **Venue:** Journal of abnormal psychology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Antisocial PD (ASPD))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `epidemiological_cohort` | **Citations:** 162 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study investigated the predictive validity of youth callous-unemotional (CU) traits, as measured in early adolescence (Grade 7) by the Antisocial Process Screening Device (APSD; Frick & Hare, 2001), in a longitudinal sample (N = 754). Antisocial outcomes, assessed in adolescence and early adulthood, included self-reported general delinquency from 7th grade through 2 years post-high school, self-reported serious crimes through 2 years post-high school, juvenile and adult arrest records through 1 year post-high school, and antisocial personality disorder symptoms and diagnosis at 2 years post-high school. CU traits measured in 7th grade were highly predictive of 5 of the 6 antisocial outcomes-general delinquency, juvenile and adult arrests, and early adult antisocial personality disorder criterion count and diagnosis-over and above prior and concurrent conduct problem behavior (i.e., criterion counts of oppositional defiant disorder and conduct disorder) and attention-deficit/hyperactivity disorder (criterion count). Incorporating a CU traits specifier for those with a diagnosis of conduct disorder improved the positive prediction of antisocial outcomes, with a very low false-positive rate. There was minimal evidence of moderation by sex, race, or urban/rural status. Urban/rural status moderated one finding, with being from an urban area associated with stronger relations between CU traits and adult arrests. Findings clearly support the inclusion of CU traits as a specifier for the diagnosis of conduct disorder, at least with respect to predictive validity.
```

### Paper 43/44 — `P-F347CA435C`
- **paper_id:** `P-F347CA435C`
- **Title:** Ketamine-Assisted Psychotherapy for Antisocial Personality Disorder: A Case Report
- **Authors:** Hicks MR, Zwickey H, Bradley R (2026) · **Venue:** Journal of psychoactive drugs
- **Relevance (Agent 2.5):** `manifestation_subtopic` (48.0/100 — Single-patient case report)
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There are currently no evidence-based treatment guidelines for antisocial personality disorder (ASPD). Instead, treatment typically focuses on comorbid conditions. There is currently no literature documenting cases or research, theoretical or otherwise of using ketamine-assisted therapy or any other psychedelic therapy in cases of ASPD. In this case report, a 43-year-old man seeking ketamine-assisted psychotherapy (KAP) for alcoholism and depression was diagnosed with comorbid antisocial personality disorder. A series of psycholytic (low dose) ketamine therapy sessions and other integrative approaches over the course of 3 years results in resolution of severe alcoholism, reduction in violent thoughts about people and the world, and a reduction in depression symptoms. With additional precautions, utilizing a ketamine-assisted psychotherapy approach led to clinical improvements in depression, alcohol abuse, and ASPD traits.
```

### Paper 44/44 — `P-16109C6CD0`
- **paper_id:** `P-16109C6CD0`
- **Title:** Mentalization for Offending Adult Males (MOAM): study protocol for a randomized controlled trial to evaluate mentalization-based treatment for antisocial personality disorder in male offenders on community probation
- **Authors:** Fonagy P, Yakeley J, Gardner T, Simes E et al. (2020) · **Venue:** Trials
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Antisocial PD (ASPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `rct` | **Citations:** 11 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundAntisocial personality disorder (ASPD), although associated with very significant health and social burden, is an under-researched mental disorder for which clinically effective and cost-effective treatment methods are urgently needed. No intervention has been established for prevention or as the treatment of choice for this disorder. Mentalization-based treatment (MBT) is a psychotherapeutic treatment that has shown some promising preliminary results for reducing personality disorder symptomatology by specifically targeting the ability to recognize and understand the mental states of oneself and others, an ability that is compromised in people with ASPD. This paper describes the protocol of a multi-site RCT designed to test the effectiveness and cost-effectiveness of MBT for reducing aggression and alleviating the wider symptoms of ASPD in male offenders subject to probation supervision who fulfil diagnostic criteria for ASPD.MethodsThree hundred and two participants recruited from a pool of offenders subject to statutory supervision by the National Probation Service at 13 sites across the UK will be randomized on a 1:1 basis to 12 months of probation plus MBT or standard probation as usual, with follow-up to 24 months post-randomization. The primary outcome is frequency of aggressive antisocial behaviour as assessed by the Overt Aggression Scale – Modified. Secondary outcomes include violence, offending rates, alcohol use, drug use, mental health status, quality of life, and total service use costs. Data will be gathered from police and criminal justice databases, NHS record linkage, and interviews and self-report measures administered to participants. Primary analysis will be on an intent-to-treat basis; per-protocol analysis will be undertaken as secondary analysis. The primary outcome will be analysed using hierarchical mixed-effects linear regression. Secondary outcomes will be analysed using mixed-effects linear regression, mixed-effects logistic regression, and mixed-effects Poisson models for secondary outcomes depending on whether the outcome is continuous, binary, or count data. A cost-effectiveness and cost-utility analysis will be undertaken.DiscussionThis definitive, national, multi-site trial is of sufficient size to evaluate MBT to inform policymakers, service commissioners, clinicians, and service users about its potential to treat offenders with ASPD and the likely impact on the population at risk.Trial registrationISRCTN 32309003. Registered on 8 April 2016.

BACKGROUND:
Personality disorder is substantially overrepresented in offending populations. Multiple studies consistently report a high prevalence of personality disorder in offenders in general [1] and in individuals with convictions for violent offences in particular [2]. Antisocial personality disorder (ASPD) is the most common personality disorder in criminal justice settings [3, 4]. This disorder is characterized by a failure to conform to social norms with respect to lawful behaviours; irritability and aggressiveness; impulsiveness; disregard for the feelings and safety of others; and disregard for one’s safety and for the consequences of one’s behaviour [5, 6]. The aim of this study is to establish if an intervention targeting the spectrum of symptoms and behaviours associated with ASPD is of value in improving individual mental health and reducing associated public health and social burden.ASPD is associated with high levels of comorbid conditions [7–10]. Over 90% of individuals with ASPD have at least one other psychiatric disorder [11], at least 50% have co-occurring anxiety disorders [12], and 25% have a depressive disorder [13]. Men with ASPD are 3–5 times as likely to misuse alcohol and illicit drugs as those without ASPD [14], and women with ASPD have an even higher likelihood of drug and alcohol misuse [14, 15]. ASPD is also associated with physical disability [16] and premature mortality [7]. Men with ASPD have a higher rate of premature death than men of the same age without the disorder, due not only to an increased risk of suicide but also to reckless behaviours such as drug misuse and aggression [8].The preval
```
