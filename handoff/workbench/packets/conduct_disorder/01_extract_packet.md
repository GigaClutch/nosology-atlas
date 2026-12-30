# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`conduct_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/conduct_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 11 scouted landmarks) across 14 disciplines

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

# TARGET DIAGNOSIS: Conduct Disorder (`conduct_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `impulse_disruptive` | **Prevalence:** ~2.1% youth (point) / ~4% lifetime
- **DSM-5-TR:** F91.x | **ICD-11:** 6C91 | **HiTOP:** Antagonistic & Disinhibited Externalizing
- **Summary:** Repetitive violation of the rights of others or age-appropriate societal norms in youth; highlights tension between psychiatric medicalization and juvenile justice/poverty.
- **Total Corpus Surveyed:** 293 works | **Core Packet:** 44 works across 14 disciplines
- **Relevance Mix:** comorbidity_interface: 4, core_primary: 40
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Clinical Psychology: 3, Cognitive Psychology & Science: 1, Developmental Psychology: 4, Epidemiology: 5, Genetics & Genomics: 1, History of Psychiatry: 1, Neuroscience: 4, Phenomenology: 1, Philosophy of Psychiatry: 1, Psychiatry & Clinical Medicine: 17, Psychopharmacology: 2, Public Health & Policy: 1, Sociology: 2

Write ONLY the valid JSON array to: `outputs/conduct_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-F6B1FD43C3`
- **paper_id:** `P-F6B1FD43C3`
- **Title:** The Reporting of Race and Ethnicity in the Conduct Disorder Literature: A Time‐Sensitive Review
- **Authors:** Tashalee R. Brown, Madeline Owens Jansen, Yezhe Lin, Cynthia E. Rogers et al. (2024) · **Venue:** Psychiatric Research and Clinical Practice
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: Among presenting conditions in pediatric acute care settings, conduct disorder (CD) is a potentially stigmatizing yet common diagnosis in the setting of behavioral dysregulation requiring psychiatric admission. Concerns exist about over-diagnosis of CD in non-Hispanic Black children relative to White peers and the potential for the CD diagnosis to obfuscate manifestations of co-occurring psychiatric conditions. Methods: We evaluated the number of manuscripts on CD diagnoses that report race and ethnicity and co-occurring mental health characteristics (i.e., history of trauma, attention-deficit hyperactivity disorder [ADHD], or substance use disorders [SUDs]) that are often undertreated in racially minoritized children. Using the keywords "conduct disorder" or "externalizing disorder," we screened peer-reviewed articles in PubMed published from January 2013 to November 2023. Results: We screened 2791 manuscripts for potential inclusion, of which 136 were original research articles with data on children with CD diagnoses. Thirteen articles contained racial and ethnic data for people with CD diagnoses, with the majority illustrating that Black children were overrepresented among those with CD diagnoses. No studies provided details on how race and ethnicity were ascertained and few mentioned racism as a potential explanation for racial disparities in CD diagnoses. No studies contained data collected after 2016, with three studies using data collected as early as 2001-2002. Across all articles, data on co-occurring trauma, ADHD, and SUDs were scarce. Conclusions: The overwhelming majority of studies on CD diagnoses did not provide comprehensive data on race and ethnicity and co-occurring psychiatric disorders in children receiving diagnoses of CD.
```

### Paper 2/44 — `P-179D5670BE`
- **paper_id:** `P-179D5670BE`
- **Title:** Assessing the conduct of juveniles: diagnosis and delinquency, 1900–2013
- **Authors:** Laura Davidow Hirshbein (2021) · **Venue:** Medical History
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Shows how the concept was shaped by particular actors and by assumptions about race, class and gender. Uses it to expose tension between child psychiatry's expansive goals and limited professional authority.
```

### Paper 3/44 — `P-1AC4FF266F`
- **paper_id:** `P-1AC4FF266F`
- **Title:** Mark Twain meets DSM-III-R: Conduct disorder, development, and the concept of harmful dysfunction
- **Authors:** Richters, John E., Cicchetti, Dante (1993) · **Venue:** Development and Psychopathology
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Conduct Disorder (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Applies Wakefield's harmful dysfunction criteria to the assumption that children meeting DSM-III-R criteria are disordered. Finds the claim's basis pragmatic rather than scientific, while maintaining that the behaviour merits serious attention either way.
```

### Paper 4/44 — `P-475F43D6E0`
- **paper_id:** `P-475F43D6E0`
- **Title:** An Interpretative Phenomenological Analysis exploring how psychiatrists conceptualise conduct disorder and experience making the diagnosis
- **Authors:** Unknown (n.d.) · **Venue:** Oxford Health NHS repository record (journal not shown)
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Conduct Disorder (landmark/synthesis design))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Psychiatrists described being overwhelmed, uncertainty about cause, a controversial construct and conflict over blame and responsibility. Discusses the resulting problem-saturated narrative and its implications for children's identity.
```

### Paper 5/44 — `P-D9A11D466F`
- **paper_id:** `P-D9A11D466F`
- **Title:** Cortical structure and subcortical volumes in conduct disorder: a coordinated analysis of 15 international cohorts from the ENIGMA-Antisocial Behavior Working Group
- **Authors:** Gao, Yidian, Staginnus, Marlene, ENIGMA-Antisocial Behavior Working Group (2024) · **Venue:** The Lancet Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `neuroimaging` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Compared 1,185 young people with conduct disorder and 1,253 typically developing peers, finding lower surface area in 26 cortical regions and smaller subcortical volumes. Effects were subtle, and people with lived experience were not involved in the study.
```

### Paper 6/44 — `P-CD38AA2B03`
- **paper_id:** `P-CD38AA2B03`
- **Title:** Diagnostic Bias and Conduct Disorder: Improving Culturally Sensitive Diagnosis
- **Authors:** Mizock, Lauren, Harkins, Debra (2011) · **Venue:** Child & Youth Services
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Attributes part of the high diagnosis rate among African American and Latino adolescents to diagnostic bias. Describes worse mental health and juvenile justice outcomes after diagnosis and recommends culturally sensitive assessment.
```

### Paper 7/44 — `P-8230FA88FD`
- **paper_id:** `P-8230FA88FD`
- **Title:** Developmental considerations in the investigation of conduct disorder
- **Authors:** Cicchetti, D., Richters, J. E. (1993) · **Venue:** Development and Psychopathology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Sets out developmental considerations for research on conduct disorder. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 8/44 — `P-AD11AF4AB1`
- **paper_id:** `P-AD11AF4AB1`
- **Title:** Behaving badly: psychiatric and sociological perspectives on young people with 'conduct disorder'
- **Authors:** Harvey, Dominique (2006) · **Venue:** PhD thesis, University of Glasgow
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Participants often portrayed bad behaviour as adaptive and purposive. Concludes that the criteria are over-inclusive and that epidemiology may overlook positive functions of the behaviour.
```

### Paper 9/44 — `P-E0861C907D`
- **paper_id:** `P-E0861C907D`
- **Title:** Taxonomy and comorbidity of conduct problems: Evidence from empirically based approaches
- **Authors:** Achenbach, T. M. (1993) · **Venue:** Development and Psychopathology
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Brings empirically based taxonomy to bear on conduct problems and their comorbidity, an alternative to categorical diagnosis. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 10/44 — `P-8E8B288E2B`
- **paper_id:** `P-8E8B288E2B`
- **Title:** The neurobiology of oppositional defiant disorder and conduct disorder: Altered functioning in three mental domains
- **Authors:** Matthys, Walter (2012) · **Venue:** Development and Psychopathology
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with oppositional defiant disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Organises findings around punishment processing, reward processing and cognitive control. Argues that the two disorders should be studied separately and that symptom heterogeneity within each needs attention.
```

### Paper 11/44 — `P-138C5A9515`
- **paper_id:** `P-138C5A9515`
- **Title:** The pharmacological management of oppositional behaviour, conduct problems, and aggression in children and adolescents with attention-deficit hyperactivity disorder, oppositional defiant disorder, and conduct disorder: a systematic review and meta-analysis. Part 2: antipsychotics and traditional mood stabilizers
- **Authors:** Pringsheim, Tamara (2015) · **Venue:** Canadian Journal of Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside oppositional defiant disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds moderate-quality evidence for a moderate-to-large risperidone effect in youth with subaverage IQ and a disruptive behaviour diagnosis. Extends the review to lithium and anticonvulsants.
```

### Paper 12/44 — `P-AE8127646D`
- **paper_id:** `P-AE8127646D`
- **Title:** Exposure to maternal pre- and postnatal depression and anxiety symptoms: risk for major depression, anxiety disorders, and conduct disorder in adolescent offspring
- **Authors:** Glasheen C, Richardson GA, Kim KH, Larkby CA et al. (2013) · **Venue:** Development and psychopathology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `sociology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 64 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
This study evaluated whether exposure to maternal pre- or postnatal depression or anxiety symptoms predicted psychopathology in adolescent offspring. Growth mixture modeling was used to identify trajectories of pre- and postnatal depression and anxiety symptoms in 577 women of low socioeconomic status selected from a prenatal clinic. Logistic regression models indicated that maternal pre- and postnatal depression trajectory exposure was not associated with offspring major depression, anxiety, or conduct disorder but exposure to the high depression trajectory was associated with lower anxiety symptoms in males. Exposure to medium and high pre- and postnatal anxiety was associated with the risk of conduct disorder among offspring. Male offspring exposed to medium and high pre- and postnatal anxiety had higher odds of conduct disorder than males with low exposure levels. Females exposed to medium or high pre- and postnatal anxiety were less likely to meet conduct disorder criteria than females with lower exposure. To the best of our knowledge, this is the first study to examine the effect of pre- and postnatal anxiety trajectories on the risk of conduct disorder in offspring. These results suggest new directions for investigating the etiology of conduct disorder with a novel target for intervention.

METHODS:
Participants and ProceduresData for this analysis came from the Maternal Health Practices and Child Development Project (MHPCD, PI: Nancy L. Day, NIDA R01 DA03874, NIAAA R01 AA06666) and the Childhood Abuse as a Predictor of Adolescent Alcohol Project (PI: Cynthia A. Larkby, NIAAA K01 AA00312). From 1982 to 1985, 1,360 adult, English-speaking women were contacted through a hospital-based prenatal clinic during their fourth or fifth month of pregnancy. Women were interviewed as part of two longitudinal studies on the effects of prenatal alcohol and prenatal marijuana exposure on offspring development. A stratified sampling design with replacement was used to ensure a distribution of substance use from abstinence to heavy use. The alcohol cohort included all women who drank on average at least three alcoholic drinks per week and a random selection of those who drank less or abstained. The marijuana cohort included all women who smoked two or more joints per month and a random sample of those who used less. Both cohorts were evaluated simultaneously, with the same protocol and instruments, and are combined in these analyses to create a sample of 829 women. By delivery, this number was reduced to 763; 21 had moved, 16 were missed, 8 refused the delivery assessment, 2 had multiple births, 18 infants died, and 1 infant was placed for adoption.The MHPCD project included 11 assessments: 1st trimester baseline (assessed retrospectively at the 4th or 5th month of pregnancy); 2nd trimester (assessed at the 7th prenatal month); delivery; and when the offspring were 8 and 18 months, 3, 6, 10, 14, and 16 years of age. Assessments for a 22-year follow-up have been completed but those data were not available at the time of these analyses. Follow-up rates for each phase subsequent to birth ranged between 76% and 88% with a mean of 82%. Written consent was obtained from all participants and the study was conducted in accordance with the University of Pittsburgh’s Institutional Review Board and Magee-Womens Hospital’s Research Review and Human Experimentation Committee.The outcomes of interest for these analyses were psychiatric diagnoses and associated symptom levels in the offspring. Therefore, only mother-child pairs who had completed the child psychiatric assessment at the 16-year follow-up were included in this analysis. Moreover, women missing more than two of the first five assessments (those used in the exposure assessment) were also excluded (along with their offspring) from analyses. This left 577 mother-child pairs (76% of the birth cohort at delivery) who had completed the child psychiatric assessments at the age 16 assessment and had three or more exposure assessments completed. Compared to women included in the analyses, women excluded due to missing data were more likely (p<.05) to be white, 58% of excluded women w
```

### Paper 13/44 — `P-03E46B3642`
- **paper_id:** `P-03E46B3642`
- **Title:** Enhancing mentalization by specific interventions within mentalization-based treatment of adolescents with conduct disorder
- **Authors:** Kasper LA, Hauschild S, Schrauf LM, Taubner S (2023) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Conduct Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectiveMentalization is discussed as a mechanism of change in psychotherapy due to its positive effects on psychological functioning. In order to specifically apply mentalization-based interventions, a better understanding of the relationship between interventions and in-session mentalization is needed. The study aimed to explore the association between interventions and effective mentalizing.MethodFifteen therapy sessions of three therapies with male adolescents with conduct disorder were transcribed and rated with the Reflective Functioning (RF) Scale and a newly developed Mentalization-based Treatment (MBT) intervention coding manual. The coded interventions were categorized into intervention levels according to the MBT manual. Fisher’s exact tests were performed to test differences in frequencies of interventions in high-RF sequences (RF score ≥ 4) compared with remaining therapy sequences (RF score ≤ 3).ResultsSpecific MBT interventions such as demand questions, affectelaboration, empathic validation, change of subject, challenge, patienttherapist relation and mentalizing for the patient were related to effective mentalizing. Moreover, intervention levels such as supportive & empathic, basic- mentalizing & affect mode and relational mentalizing were positively associated with effective mentalizing.ConclusionMBT interventions seem to promote effective mentalizing at various intervention levels. Interventions that enhance effective mentalizing seem to be patient specific. In line with MBT theory, their effect on effective mentalizing might depend on various variables, such as the patients’ arousal and pre-mentalizing mode.

INTRODUCTION:
Conduct disorderConduct Disorder (CD) is described as repetitive and chronic patterns of aggressive behavior toward people, animals, or other people’s property, norm-violating behavior, and cheating or stealing according to the Diagnostic and Statistical Manual of Mental Disorders-5 (DSM-5; American Psychiatric Association, 2013). The global prevalence of CD in youth is estimated to be 2 to 10% with an increased prevalence in boys compared to girls (Costello et al., 2003; Ravens-Sieberer et al., 2008; Petermann and Petermann, 2013; Polanczyk et al., 2015). In addition, the likelihood of people with CD developing antisocial personality disorder (ASPD) is increased (Ridenour et al., 2002; Lahey et al., 2005; Pardini and Frick, 2013). ASPD is characterized by antisocial behavior, delinquency and recklessness as well as a lack of empathy, a lack of guilt and an inability to maintain relationships (Vloet et al., 2006).Empirical studies have found evidence for reduced mentalizing abilities in adolescents with disorders of conduct and emotions (Cropp et al., 2019b) as well as in young and adult violent offenders (Taubner, 2008b; Möller et al., 2014; Newbury-Helps et al., 2017). Mentalizing describes the ability to imagine mental states in one’s self and in other people to explain behavior (Fonagy et al., 2002). In detail, this refers to imagining mental processes, such as thoughts, feelings, desires, beliefs, or needs, which enables individuals to explain and predict behavior to some extent (Fonagy et al., 2002; Allen et al., 2008). Mentalizing was identified as a protective factor against externalizing behaviors such as aggression and delinquency (Taubner et al., 2016; Morosan et al., 2020). Therefore, it is hypothesized that the promotion of mentalizing addresses a fundamental psychopathological mechanism of CD. As a result, Mentalization-based Treatment (MBT) was proposed to be a suitable treatment for individuals with CD (Taubner et al., 2021). Within MBT for adolescents with CD (MBT-CD), a particular focus is put on the development of an understanding of interpersonal situations and emotions, as well as understanding specific triggers and mentalization breakdowns associated with antisocial and aggressive behavior (Taubner et al., 2021). MBT-CD aims to achieve a promotion of adolescents’ emotion regulation and increase their scope of action through enhancing effective mentalizing (Hauschild et al., 2023). However, how effective mentalizing can be promoted during therapy session
```

### Paper 14/44 — `P-E11EF16867`
- **paper_id:** `P-E11EF16867`
- **Title:** The Global Prevalence of Conduct Disorder: A Systematic Review and Meta-Analysis
- **Authors:** Mohammadi MR, Salmanian M, Keshavarzi Z (2021) · **Venue:** Iranian journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Conduct Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `meta_analysis` | **Citations:** 19 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective: There has been little effort to conduct systematic reviews or meta-analyses of the available literature to find global prevalence rates of conduct disorder and analyze the sources of heterogeneity. Method : We searched multiple databases, including Web of Science, PubMed, Scopus, and Google Scholar to identify cross-sectional studies with random or nonrandom sampling to assess the global prevalence of conduct disorder in children and adolescents aged under 18 in the general or school-based populations. Quality assessment and data extraction were independently carried out by two authors. Subgroup analysis was used to find the potential sources of heterogeneity. Results: We reached 50 studies, incorporating 186,056 children and adolescents from 35 countries. The total prevalence of conduct disorder was 8% (CI: 7-9%; I2: 99.77%), including 7% in females (CI: 4-9%; I2: 99.56%) and 11% in males (CI: 7-15%; I2: 99.74%). The results of subgroup analysis showed that total heterogeneity could be explained by measurement tools. When diagnostic interviews such as the Kiddie Schedule for Affective Disorders and Schizophrenia for School-Age Children-Present and Lifetime Version (K-SADS-PL) and Development and Well-Being Assessment (DAWBA) were employed, the pooled prevalence rates for conduct disorder were 0.4% and 0.7%, respectively, and heterogeneity decreased. However, the use of the screening tools such as the Strengths and Difficulties Questionnaire (SDQ)-parent or teacher report and SDQ-self report increased the pooled prevalence of conduct disorder to 10% and 16% respectively. Conclusion: The prevalence of conduct disorder in the epidemiological studies should be estimated by employing the diagnostic interviews to reach accurately assessments.
```

### Paper 15/44 — `P-4A9D63864E`
- **paper_id:** `P-4A9D63864E`
- **Title:** How specific is a deficit of executive functioning for attention-deficit/hyperactivity disorder?
- **Authors:** Sergeant JA, Geurts H, Oosterlaan J (2002) · **Venue:** Behavioural brain research
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (attention-deficit/hyperactivity disorder) with secondary mention)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 422 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A selective review of research in the executive functioning (EF) is given for attention deficit hyperactivity disorder (ADHD), oppositional defiant disorder (ODD), conduct disorder (CD), higher functioning autism (HFA) and Tourette syndrome. The review is restricted due to changes in the classification of the disorder in recent years and secondly the heterogeneity of EF is restricted to five key areas of concern, inhibition, set shifting, working memory, planning, and fluency. The review makes clear that there are strong differences between child psychopathological groups and controls on these EFs. However, future research will be needed to identify an EF deficit or profile, which is specific for these disorders.
```

### Paper 16/44 — `P-75C7E418E8`
- **paper_id:** `P-75C7E418E8`
- **Title:** Prevalence of school bullying and its relationship with attention deficit-hyperactivity disorder and conduct disorder: a cross-sectional study
- **Authors:** Ahmed GK, Metwaly NA, Elbeh K, Galal MS et al. (2022) · **Venue:** The Egyptian journal of neurology, psychiatry and neurosurgery
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Conduct Disorder (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background School bullying is the most widespread form of violence among adolescents. It has been identified as a critical problem for students and has evolved into a public health issue and global crisis. The study aims to assess the prevalence of school bullying among primary school students and its relationship with attention deficit hyperactive disorder (ADHD) and conduct disorders. Among the 280 primary school students those aged 10-12 years were recruited. All participants were assessed by parent interview, the Arabic version of the bullying behavior scale for children and adolescents and the Arabic version of the Conners' Teacher Rating Scale-28. Results We found that the prevalence rate of bullying behavior was 12.5% among students. In bullying students' group, males were higher percentage (15.8%) than females (9%). Also, they had the highest mean scores regarding verbal bullying and social bullying, followed by psychological and physical bullying. Regarding Conners', the higher mean scores of conduct problem, passive-inattentive, and hyperactivity index were associated with bullying students in compared to students without bullying. Conclusions The prevalence of school bullying among primary school students was 12.5%. Also, there was significant association between bullying students and having attention deficit hyperactive disorder (ADHD) and/or conduct disorder.
```

### Paper 17/44 — `P-222761F7B9`
- **paper_id:** `P-222761F7B9`
- **Title:** Annual research review: A developmental psychopathology approach to understanding callous-unemotional traits in children and adolescents with serious conduct problems
- **Authors:** Frick PJ, Ray JV, Thornton LC, Kahn RE (2014) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 328 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Recent research has suggested that the presence of significant levels of callous-unemotional (CU) traits designates a clinically important and etiologically distinct subgroup of children and adolescents with serious conduct problems. Based on this research, CU traits have been included in the most recent revision of the Diagnostic and Statistical Manual of Mental Disorders-5th Edition (DSM-5; American Psychiatric Association, 2013)--as a specifier for the diagnosis of conduct disorder. In this review, we attempt to understand CU traits within a developmental psychopathological framework. Specifically, we summarize research on the normal development of the prosocial emotions of empathy and guilt (i.e., conscience) and we illustrate how the development of CU traits can be viewed as the normal development of conscience gone awry. Furthermore, we review research on the stability of CU traits across different developmental periods and highlight factors that can influence this stability. Finally, we highlight the implications of this developmental psychopathological framework for future etiological research, for assessment and diagnostic classification, and for treatment of children with serious conduct problems.
```

### Paper 18/44 — `P-534FC516A2`
- **paper_id:** `P-534FC516A2`
- **Title:** Genetic influences on conduct disorder
- **Authors:** Salvatore JE, Dick DM (2018) · **Venue:** Neuroscience and biobehavioral reviews
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `genetics` | **Track:** `critical_lived_heterodox` | **Design Hint:** `genetics_gwas` | **Citations:** 50 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Conduct disorder (CD) is a moderately heritable psychiatric disorder of childhood and adolescence characterized by aggression toward people and animals, destruction of property, deceitfulness or theft, and serious violation of rules. Genome-wide scans using linkage and association methods have identified a number of suggestive genomic regions that are pending replication. A small number of candidate genes (e.g., GABRA2, MAOA, SLC6A4, AVPR1A) are associated with CD related phenotypes across independent studies; however, failures to replicate also exist. Studies of gene-environment interplay show that CD genetic predispositions also contribute to selection into higher-risk environments, and that environmental factors can alter the importance of CD genetic factors and differentially methylate CD candidate genes. The field's understanding of CD etiology will benefit from larger, adequately powered studies in gene identification efforts; the incorporation of polygenic approaches in gene-environment interplay studies; attention to the mechanisms of risk from genes to brain to behavior; and the use of genetically informative data to test quasi-causal hypotheses about purported risk factors.
```

### Paper 19/44 — `P-8F1F934B73`
- **paper_id:** `P-8F1F934B73`
- **Title:** Prevalence, subtypes, and correlates of DSM-IV conduct disorder in the National Comorbidity Survey Replication
- **Authors:** Nock MK, Kazdin AE, Hiripi E, Kessler RC (2006) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Conduct Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 244 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Prior research indicates that conduct disorder (CD) is associated with a range of co-morbid mental disorders. However, the actual prevalence, subtypes and patterns of co-morbidity of DSM-IV-defined CD in the general US population remains unknown. Method Retrospective assessment of CD and other DSM-IV disorders was conducted using fully structured diagnostic interviews among a nationally representative sample of respondents (n=3199) in the National Comorbidity Survey Replication (NCS-R). Results The estimated lifetime prevalence of CD in the US is 9.5% (12.0% among males and 7.1% among females), with a median age-of-onset of 11.6 (0.2) years. Latent class analysis (LCA) identified five CD subtypes characterized by rule violations, deceit/theft, aggression, severe covert behaviors, and pervasive CD symptoms. A dose-response relationship was revealed between CD subtype severity and risk of subsequent disorders. Results also indicated that CD typically precedes mood and substance use disorders, but most often occurs after impulse control and anxiety disorders. Although both active and remitted CD is associated with increased risk of the subsequent first onset of other mental disorders, remitted CD is associated with significantly lower risk of subsequent disorders. Conclusions CD is prevalent and heterogeneous in the US population, and more severe subtypes and the presence of active CD are associated with higher risk of co-morbid disorders. Future prospective studies using general population samples will further inform the nature and course of this disorder.
```

### Paper 20/44 — `P-89B6E43034`
- **paper_id:** `P-89B6E43034`
- **Title:** Selective serotonin reuptake inhibitors (SSRIs) and routine specialist care with and without cognitive behaviour therapy in adolescents with major depression: randomised controlled trial
- **Authors:** Goodyer I, Dubicka B, Wilkinson P, Kelvin R et al. (2007) · **Venue:** BMJ (Clinical research ed.)
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (major depression) with secondary mention)
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `rct` | **Citations:** 204 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To determine whether a combination of a selective serotonin reuptake inhibitor (SSRIs) and cognitive behaviour therapy (CBT) together with clinical care is more effective in the short term than an SSRI and clinical care alone in adolescents with moderate to severe major depression. Design Pragmatic randomised controlled superiority trial. Setting 6 outpatient clinics in Manchester and Cambridge. Participants 208 adolescents, aged 11-17, with moderate to severe major or probable major depression who had not responded to a brief initial intervention. Adolescents with suicidality, depressive psychosis, or conduct disorder were included. Interventions 103 adolescents received an SSRI and routine care; 105 received an SSRI, routine care, and CBT. The trial lasted 12 weeks, followed by a 16 week maintenance phase. Main outcome measures Change in score on the Health of the Nation outcome scales for children and adolescents (primary outcome) from baseline with 12 weeks as the primary and 28 weeks as the follow-up end point. Secondary measures were change in scores on the mood and feelings questionnaire, the revised children's depression rating scale, the children's global assessment scale, and the clinical global impression improvement scale. Results At 12 weeks the treatment effect for the primary outcome was -0.64 (95% confidence interval -2.54 to 1.26, P=0.50). In a longitudinal analysis, there was no difference in effectiveness of treatment for the primary (average treatment effect 0.001, -1.52 to 1.52, P=0.99) or secondary outcome measures. On average there was a decrease in suicidal thoughts and self harm. There was no evidence of a protective effect of cognitive behaviour therapy on suicidal thinking or action. By 28 weeks, 57% were much or very much improved with 20% remaining unimproved. Conclusions For adolescents with moderate to severe major depression there is no evidence that the combination of CBT plus an SSRI in the presence of routine clinical care contributes to an improved outcome by 28 weeks compared with the provision of routine clinical care plus an SSRI alone. Trial registration Current Controlled Trials ISRCNT 83809224.
```

### Paper 21/44 — `P-5D3BA1AEF2`
- **paper_id:** `P-5D3BA1AEF2`
- **Title:** Group parent-child interaction therapy: A randomized control trial for the treatment of conduct problems in young children
- **Authors:** Niec LN, Barnett ML, Prewett MS, Shanley Chatham JR (2016) · **Venue:** Journal of consulting and clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `rct` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Although efficacious interventions exist for childhood conduct problems, a majority of families in need of services do not receive them. To address problems of treatment access and adherence, innovative adaptations of current interventions are needed. This randomized control trial investigated the relative efficacy of a novel format of parent-child interaction therapy (PCIT), a treatment for young children with conduct problems. Method Eighty-one families with 3- to 6-year-old children (71.6% boys, 85.2% White) with diagnoses of oppositional defiant or conduct disorder were randomized to individual PCIT (n = 42) or the novel format, Group PCIT. Parents completed standardized measures of children's conduct problems, parenting stress, and social support at intake, posttreatment, and 6-month follow-up. Therapist ratings, parent attendance, and homework completion provided measures of treatment adherence. Throughout treatment, parenting skills were assessed using the Dyadic Parent-Child Interaction Coding System. Results Parents in both group and individual PCIT reported significant improvements from intake to posttreatment and follow-up in their children's conduct problems and adaptive functioning, as well as significant decreases in parenting stress. Parents in both treatment conditions also showed significant improvements in their parenting skills. There were no interactions between time and treatment format. Contrary to expectation, parents in Group PCIT did not experience greater social support or treatment adherence. Conclusions Group PCIT was not inferior to individual PCIT and may be a valuable format to reach more families in need of services. Future work should explore the efficiency and sustainability of Group PCIT in community settings. (PsycINFO Database Record
```

### Paper 22/44 — `P-D397853111`
- **paper_id:** `P-D397853111`
- **Title:** Conduct disorder and callous-unemotional traits in youth
- **Authors:** Blair RJ, Leibenluft E, Pine DS (2014) · **Venue:** The New England journal of medicine
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 238 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The term “conduct problems” refers to a pattern of repetitive rule-breaking behavior, aggression, and disregard for others. Such problems have received increased attention recently, owing to violent events perpetrated by youth and modifications in the Diagnostic and Statistical Manual of Mental Disorders (DSM) criteria for conduct disorder, a syndrome involving recurrent conduct problems in children and adolescents. Youth conduct problems are predictive of an increased risk of substance abuse, criminal behavior, and educational disruption1; they also incur a considerable societal burden from interpersonal suffering and financial costs.2 This review summarizes current data on youth conduct problems and highlights promising avenues for research. Prior reviews have summarized either the clinical literature on outcome, treatment, and familial aggregation or the neurocognitive literature on mechanisms and pathophysiology.3–5 The current review differs by more tightly integrating clinical and neurocognitive perspectives.

PSYCHOPATHIC TRAITS:
Current research on conduct problems focuses heavily on psychopathic traits, labeled as “callous–unemotional” when referring to such traits in youth, which include reduced guilt, callousness, uncaring behavior, and reduced empathy. On the basis of this research, callous–unemotional traits have been added to the fifth edition of the DSM (DSM-5) as a specifier for the diagnosis of conduct disorder. (Given concerns about the potentially stigmatizing nature of the term “callous–unemotional,” this entity is instead indicated by the phrase “with limited prosocial emotions” in DSM-5.)The addition of this specifier reflects efforts to identify syndromes characterized by combinations of clinical and neurocognitive features. Callous–unemotional traits, which occur in fewer than half of young persons with conduct disorder, identify a subgroup with distinctive clinical features and neurocognitive perturbations. As compared with youth with conduct disorder who show remorse, empathy, and concern about school performance, those with callous–unemotional traits have a poorer prognosis and treatment response.3,6,7 The current review contrasts research on these two subgroups to illustrate how combining clinical and neurocognitive perspectives might facilitate outcome prediction and the development of new therapeutics.

DEVELOPMENT AND OUTCOME:
Most longitudinal research on conduct problems charts clinical profiles without concomitant data on neurocognitive functions. This work shows considerable heterogeneity in course: children with similar clinical profiles often have distinct longitudinal outcomes. Although some studies have begun to combine clinical and neurocognitive data in an attempt to predict outcome,8–10 future prospective studies might do so more extensively, testing whether specific combinations of clinical and neurocognitive profiles identify subgroups with homogeneous outcomes.For children with long-term behavioral problems, signs of conduct disorder often arise by early school age, but few children meet the full criteria for the disorder before 10 years of age. These early signs involve aggressive tendencies, impulsivity, and failure to comply with requests, which are features of attention deficit–hyperactivity disorder (ADHD) and oppositional-defiant disorder (see the Glossary). Prospective data show a trajectory of behavioral problems, with progression from ADHD in early school years to oppositional–defiant disorder in subsequent years, followed by conduct disorder as children approach adolescence.11 Although this developmental pattern is common, it is not typical in children who have early behavioral problems — that is, conduct disorder does not develop in most children with ADHD or oppositional–defiant disorder,12,13 and successful treatment of these two conditions may reduce the risk of progression. Like ADHD and oppositional–defiant disorder, callous–unemotional traits are expressed early. Such traits have been identified in children as young as 2 years of age,14 and among young children with conduct problems, they predict a particularly early onset of a severe,15 persistent var
```

### Paper 23/44 — `P-393010D40D`
- **paper_id:** `P-393010D40D`
- **Title:** Automated detection of conduct disorder and attention deficit hyperactivity disorder using decomposition and nonlinear techniques with EEG signals
- **Authors:** Tor HT, Ooi CP, Lim-Ashworth NS, Wei JKE et al. (2021) · **Venue:** Computer methods and programs in biomedicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 41 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background and objectives Attention deficit hyperactivity disorder (ADHD) is often presented with conduct disorder (CD). There is currently no objective laboratory test or diagnostic method to discern between ADHD and CD, and diagnosis is further made difficult as ADHD is a common neuro-developmental disorder often presenting with other co-morbid difficulties; and in particular with conduct disorder which has a high degree of associated behavioural challenges. A novel automated system (AS) is proposed as a convenient supplementary tool to support clinicians in their diagnostic decisions. To the best of our knowledge, we are the first group to develop an automated classification system to classify ADHD, CD and ADHD+CD classes using brain signals. Methods The empirical mode decomposition (EMD) and discrete wavelet transform (DWT) methods were employed to decompose the electroencephalogram (EEG) signals. Autoregressive modelling coefficients and relative wavelet energy were then computed on the signals. Various nonlinear features were extracted from the decomposed coefficients. Adaptive synthetic sampling (ADASYN) was then employed to balance the dataset. The significant features were selected using sequential forward selection method. The highly discriminatory features were subsequently fed to an array of classifiers. Results The highest accuracy of 97.88% was achieved with the K-Nearest Neighbour (KNN) classifier. The proposed system was developed using ten-fold validation strategy on EEG data from 123 children. To the best of our knowledge this is the first study to develop an AS for the classification of ADHD, CD and ADHD+CD classes using EEG signals. Potential application Our AS can potentially be used as a web-based application with cloud system to aid the clinical diagnosis of ADHD and/or CD, thus supporting faster and accurate treatment for the children. It is important to note that testing with larger data is required before the AS can be employed for clinical applications.
```

### Paper 24/44 — `P-C9F8B123A8`
- **paper_id:** `P-C9F8B123A8`
- **Title:** Indirect Effects of Early Parenting on Adult Antisocial Outcomes via Adolescent Conduct Disorder Symptoms and Callous-Unemotional Traits
- **Authors:** Goulter N, McMahon RJ, Pasalich DS, Dodge KA (2020) · **Venue:** Journal of clinical child and adolescent psychology : the official journal for the Society of Clinical Child and Adolescent Psychology, American Psychological Association, Division 53
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Parental harsh punishment and warmth have been associated with child and adolescent conduct disorder (CD) symptoms and callous-unemotional (CU) traits (i.e., lack of guilt, empathy, and deficient affect); however, it is unclear whether the effect of these parenting behaviors on antisocial outcomes persists into adulthood. Thus, the present study aimed to test whether adolescent CD symptoms and CU traits mediate the effect of parental harsh punishment and warmth on adult antisocial outcomes (i.e., antisocial personality disorder (ASPD), externalizing psychopathology, partner violence, and violent and substance crime). Participants included the high-risk control and normative samples from the Fast Track project ( N = 753, male = 58%, African American = 46%). Harsh punishment during kindergarten through grades 1-2 predicted higher adolescent CD symptoms, and directly observed warmth during kindergarten through grades 1-2 predicted lower adolescent CU traits. Adolescent CD symptoms predicted greater adult substance crime, and adolescent CU traits predicted greater adult ASPD symptoms and externalizing psychopathology. Further, adolescent CD symptoms indirectly accounted for the effect of parental harsh punishment on adult substance crime, and adolescent CU traits indirectly accounted for the effect of parental warmth on ASPD symptoms and externalizing psychopathology. Findings support the importance of early interventions targeting parenting behaviors to reduce risk for the development of antisocial behavior, and inform developmental models of antisocial behavior in adolescence through adulthood.
```

### Paper 25/44 — `P-847D72D786`
- **paper_id:** `P-847D72D786`
- **Title:** Prevalence of mental disorders in school children and adolescents in China: diagnostic data from detailed clinical assessments of 17,524 individuals
- **Authors:** Li F, Cui Y, Li Y, Guo L et al. (2022) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 411 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background To date, no national-scale psychiatric epidemiological survey for children and adolescents has been conducted in China. In order to inform government officials and policymakers and to develop a comprehensive plan for service providers, there was a clear need to conduct an up-to-date systematic nationwide psychiatric epidemiological survey. Methods We conducted a two-stage large-scale psychiatric point prevalence survey. Multistage cluster stratified random sampling was used as the sampling strategy. Five provinces were selected by comprehensively considering geographical partition, economic development, and rural/urban factors. In Stage 1, the Child Behavior Checklist was used as the screening tool. In Stage 2, Mini-International Neuropsychiatric Interview for Children and Adolescents and a diagnostic process based on the Diagnostic and Statistical Manual were used to make the diagnoses. Sampling weights and poststratification weights were employed to match the population distributions. Exploratory analyses were also performed using socio-demographic factors. Prevalence in socio-demographic factor subgroups and overall were estimated. Rao-Scott adjusted chi-square tests were utilized to determine if between-group differences were present. Factor interactions were checked by logistic regression analyses. Results A total of 73,992 participants aged 6-16 years of age were selected in Stage 1. In Stage 2, 17,524 individuals were screened and diagnosed. The weighted prevalence of any disorder was 17.5% (95% CI: 17.2-18.0). Statistically significant differences in prevalence of any psychiatric disorder were observed between sexes [χ 2 (1, N = 71,929) = 223.0, p 2 (1, N = 71,929) = 18.6, p 2 (1, N = 71,929) = 2,129.6, p 2 (1, N = 71,929) = 1.4, p = .239]. Male, younger individuals, children, and adolescents from developed areas had higher prevalence of any psychiatric disorder. The prevalence of any psychiatric disorder was found to decrease with the age in the male group, while the female group increased with the age. Individuals diagnosed with attention-deficit hyperactivity disorder, oppositional defiant disorder, a tic disorder, conduct disorder, and major depression disorder had the highest rates of comorbidity. Conclusions The prevalence of any psychiatric disorder we found is the highest ever reported in China. These results urgently need to be addressed by public mental health service providers and policymakers in order to provide access to the necessary treatments and to reduce the long-term negative impact of these conditions on families and the society as a whole.
```

### Paper 26/44 — `P-77A44602B0`
- **paper_id:** `P-77A44602B0`
- **Title:** Mentalization-based treatment for adolescents with conduct disorder (MBT-CD): protocol of a feasibility and pilot study
- **Authors:** Taubner S, Hauschild S, Kasper L, Kaess M et al. (2021) · **Venue:** Pilot and feasibility studies
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Conduct Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 13 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundConduct disorder (CD) is a complex mental disorder characterized by severe rule-breaking and aggressive behavior. While studies have shown that several therapeutic interventions are effective in treating CD symptoms, researchers call for treatments based on etiological knowledge and potential patho-mechanisms. Mentalization-based treatment (MBT) may represent such a treatment approach: Studies have shown that individuals with CD show mentalizing deficits and that mentalizing might represent a protective factor against the development of the disorder. As MBT focuses on the understanding of social behavior in terms of mental states, fostering mentalizing might help CD individuals to (re)gain an adaptive way of coping with negative emotions especially in social interactions and thus reduce aggressive behavior. For this purpose, MBT was adapted for adolescents with CD (MBT-CD). This is a protocol of a feasibility and pilot study to inform the planning of a prospective RCT. The primary aim is to estimate the feasibility of an RCT based on the acceptability of the intervention and the scientific assessments by CD individuals and their families indicated by quantitative and qualitative data, as well as based on necessary organizational resources to conduct an RCT. The secondary aim is to investigate the course of symptom severity and mentalizing skills.MethodsThe bi-center study is carried out in two outpatient settings associated with university hospitals (Heidelberg and Mainz) in Germany. Adolescents aged between 11 and 18 years with a CD or oppositional defiant disorder (ODD) diagnosis are included. Participants receive MBT-CD for 6 to 12 months. The primary outcome of the feasibility study (e.g., recruitment and adherence rates) will be descriptively analyzed. Multilevel modeling will be used to investigate secondary outcome data.DiscussionFostering the capacity to mentalize social interactions triggering non-mentalized, aggressive behavior might help CD individuals to behave more adaptively. The feasibility trial is essential for gathering information on how to properly conduct MBT-CD including appropriate scientific assessments in this patient group, in order to subsequently investigate the effectiveness of MBT-CD in an RCT.Trial registrationClinicalTrials.gov, NCT02988453. November 30, 2016Sources of monetary supportDietmar Hopp Stiftung, Heidehof StiftungRecruitment statusRecruitment complete and intervention complete, follow-up assessments ongoing (Heidelberg). Recruitment and assessments ongoing (Mainz).Primary sponsor, principal investigator, and lead investigator in HeidelbergSvenja Taubner is responsible for the design and conduct of MBT-CD intervention and feasibility and pilot study, preparation of protocol and revisions, and publication of study results.Secondary sponsor and lead investigator in MainzEsther Sobanski is responsible for the recruitment and data collection in the collaborating center MainzRecruitment countryGermanyHealth condition studiedConduct disorder, oppositional defiant disorderInterventionMentalization-based treatment for conduct disorder (MBT-CD): MBT-CD is an adaptation of MBT for Borderline Personality Disorder. This manualized psychodynamic psychotherapy focuses on increasing mentalizing, i.e., the ability to understand behavior in terms of mental states, in patients. MBT-CD includes weekly individual sessions with the patient and monthly family sessions.Key inclusion and exclusion criteriaIncluded are adolescent individuals with a diagnosis of conduct disorder or oppositional defiant disorder aged between 11 and 18 years.Study typeFeasibility and pilot study (single-group)Date of first enrollment19.01.2017Study statusThe trial is currently in the follow-up assessment phase in Heidelberg and in the recruitment and treatment phase in Mainz.Primary outcomesAcceptability of MBT-CD intervention (as indicated by recruitment rates, completion rates, drop-out rates, treatment duration, oral evaluation), acceptability of scientific assessments (as indicated by adherence, missing data, oral evaluation), and necessary organizational resources (scientific personnel, recruitment ne
```

### Paper 27/44 — `P-A1CA73B10C`
- **paper_id:** `P-A1CA73B10C`
- **Title:** Effective psychosocial treatments of conduct-disordered children and adolescents: 29 years, 82 studies, and 5,272 kids
- **Authors:** Brestan EV, Eyberg SM (1998) · **Venue:** Journal of clinical child psychology
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 350 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviews psychosocial interventions for child and adolescent conduct problems, including oppositional defiant disorder and conduct disorder, to identify empirically supported treatments. Eighty-two controlled research studies were evaluated using the criteria developed by the Division 12 (Clinical Psychology) Task Force on Promotion and Dissemination of Psychological Procedures. The 82 studies were also examined for specific participant, treatment, and methodological characteristics to describe the treatment literature for child and adolescent conduct problems. Two interventions were identified that met the stringent criteria for well-established treatments: videotape modeling parent training program (Spaccarelli, Cotler, & Penman, 1992; Webster-Stratton, 1984, 1994) and parent-training programs based on Patterson and Gullion's (1968) manual Living With Children (Alexander & Parsons, 1973; Bernal, Klinnert, & Schultz, 1980; Wiltz & Patterson, 1974). Twenty of the 82 studies were identified as supporting the efficacy of probably efficacious treatments.
```

### Paper 28/44 — `P-5610FE8BD8`
- **paper_id:** `P-5610FE8BD8`
- **Title:** Long-term methylphenidate use for children and adolescents with attention deficit hyperactivity disorder and risk for depression, conduct disorder, and psychotic disorder: a nationwide longitudinal cohort study in South Korea
- **Authors:** Park J, Lee DY, Kim C, Lee YH et al. (2022) · **Venue:** Child and adolescent psychiatry and mental health
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `epidemiological_cohort` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Methylphenidate (MPH) is the most frequently prescribed medication for the treatment of attention deficit hyperactivity disorder (ADHD). However, the safety of its long-term use remain unclear. In particular, real-world evidence of long-term MPH treatment regarding the risk of depression, conduct disorders, and psychotic disorders in children and adolescents is needed. This study aimed to compare the risks of depression, conduct disorder, and psychotic disorder between long- and short-term MPH treatments in children and adolescents. Methods This population-based cohort study used a nationwide claims database of all patients with ADHD in South Korea. Patients aged less than 18 years who were prescribed MPH were included in the study. Long- and short-term MPH were defined as > 1 year, and Results We identified 1309 long-term and 2199 short-term MPH users. Long-term MPH use was associated with a significantly lower risk of depressive (hazard ratio [HR], 0.70 [95% confidence interval [CI] 0.55-0.88]) and conduct disorders and ODD (HR, 0.52 [95% CI 0.38-0.73]) than short-term MPH use. Psychotic disorder was not significantly associated with long-term MPH use (hazard ratio [HR], 0.83 [95% confidence interval [CI] 0.52-1.32]). Conclusions Our findings suggest that long-term MPH use may be associated with a decreased risk of depression, conduct disorders and ODD. Moreover, the long-term use of MPH does not increase the risk of psychotic disorders. Long-term MPH administration may be considered as a favourable treatment strategy for children and adolescents with ADHD regarding depressive, conduct, and psychotic disorders.
```

### Paper 29/44 — `P-26B3E82395`
- **paper_id:** `P-26B3E82395`
- **Title:** Comorbidity of attention deficit hyperactivity disorder with conduct, depressive, anxiety, and other disorders
- **Authors:** Biederman J, Newcorn J, Sprich S (1991) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 881 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Attention deficit hyperactivity disorder is a heterogeneous disorder of unknown etiology. Little is known about the comorbidity of this disorder with disorders other than conduct. Therefore, the authors made a systematic search of the psychiatric and psychological literature for empirical studies dealing with the comorbidity of attention deficit hyperactivity disorder with other disorders. Data collection The search terms included hyperactivity, hyperkinesis, attention deficit disorder, and attention deficit hyperactivity disorder, cross-referenced with antisocial disorder (aggression, conduct disorder, antisocial disorder), depression (depression, mania, depressive disorder, bipolar), anxiety (anxiety disorder, anxiety), learning problems (learning, learning disability, academic achievement), substance abuse (alcoholism, drug abuse), mental retardation, and Tourette's disorder. Findings The literature supports considerable comorbidity of attention deficit hyperactivity disorder with conduct disorder, oppositional defiant disorder, mood disorders, anxiety disorders, learning disabilities, and other disorders, such as mental retardation, Tourette's syndrome, and borderline personality disorder. Conclusions Subgroups of children with attention deficit hyperactivity disorder might be delineated on the basis of the disorder's comorbidity with other disorders. These subgroups may have differing risk factors, clinical courses, and pharmacological responses. Thus, their proper identification may lead to refinements in preventive and treatment strategies. Investigation of these issues should help to clarify the etiology, course, and outcome of attention deficit hyperactivity disorder.
```

### Paper 30/44 — `P-66549501EA`
- **paper_id:** `P-66549501EA`
- **Title:** Nature X nurture: genetic vulnerabilities interact with physical maltreatment to promote conduct problems
- **Authors:** Jaffee SR, Caspi A, Moffitt TE, Dodge KA et al. (2005) · **Venue:** Development and psychopathology
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `philosophy_epistemology` | **Design Hint:** `epidemiological_cohort` | **Citations:** 157 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Maltreatment places children at risk for psychiatric morbidity, especially conduct problems. However, not all maltreated children develop conduct problems. We tested whether the effect of physical maltreatment on risk for conduct problems was strongest among those who were at high genetic risk for these problems using data from the E-risk Study, a representative cohort of 1,116 5-year-old British twin pairs and their families. Children's conduct problems were ascertained via parent and teacher interviews. Physical maltreatment was ascertained via parent report. Children's genetic risk for conduct problems was estimated as a function of their co-twin's conduct disorder status and the pair's zygosity. The effect of maltreatment on risk for conduct problems was strongest among those at high genetic risk. The experience of maltreatment was associated with an increase of 2% in the probability of a conduct disorder diagnosis among children at low genetic risk for conduct disorder but an increase of 24% among children at high genetic risk. Prediction of behavioral pathology can attain greater accuracy if both pathogenic environments and genetic risk are ascertained. Certain genotypes may promote resistance to trauma. Physically maltreated children whose first-degree relatives engage in antisocial behavior warrant priority for therapeutic intervention.
```

### Paper 31/44 — `P-4F75EF0283`
- **paper_id:** `P-4F75EF0283`
- **Title:** Informing the personalisation of interventions for parents of children with conduct problems: a qualitative study
- **Authors:** McKay K, Kennedy E, Senior R, Scott S et al. (2020) · **Venue:** BMC psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Parenting programmes aim to alleviate behavioural problems in children, including conduct disorder. This study was part of a multi-phase mixed-methods project seeking to extend the reach of parenting programmes for the treatment of conduct problems through developing an evidence base to inform a personalised approach. It explored the narratives of parents of children with behavioural and conduct problems about parenting programmes to identify how such programmes could be personalised in order to extend their reach to parents and children who do not currently benefit. Methods Face-to-face semi-structured interviews with a purposive sample of 42 parents, who had different experiences of parenting programmes. Interviews were conversational and informed by a topic guide. Analysis of transcripts of audio-recorded interviews drew on inductive thematic approaches and was framed largely within a phenomenological perspective. Results Parents' accounts demonstrated three themes: 1) a personalised approach needs to include the child; 2) a supportive school matters; and, 3) the programme needs to feel personal. Parents were more likely to have a positive experience at a parenting programme, and for their child to demonstrate positive behavioural changes, when they felt their concerns were validated within the group and they also felt supported by the child's teachers. Parents whose children had been assessed prior to undertaking the programme were also more likely to perceive the programme to be beneficial, compared to parents who felt their child's individual issues were never considered. Conclusions Our findings point to the potential for personalised approaches to extend the reach of parenting programmes to parents and children who do not currently benefit from such programmes. Important in personalising parenting programmes is assessing children before parents are referred, to directly work with children as well as parents, and to work collaboratively with parents and children to identify which families are most suited to group support or one-to-one support and how this may change depending on circumstances.
```

### Paper 32/44 — `P-2E14128756`
- **paper_id:** `P-2E14128756`
- **Title:** Research review: DSM-V conduct disorder: research needs for an evidence base
- **Authors:** Moffitt TE, Arseneault L, Jaffee SR, Kim-Cohen J et al. (2008) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Conduct Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `historical` | **Citations:** 226 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This article charts a strategic research course toward an empirical foundation for the diagnosis of conduct disorder in the forthcoming DSM-V. Since the DSM-IV appeared in 1994, an impressive amount of new information about conduct disorder has emerged. As a result of this new knowledge, reasonable rationales have been put forward for adding to the conduct disorder diagnostic protocol: a childhood-limited subtype, family psychiatric history, callous-unemotional traits, female-specific criteria, preschool-specific criteria, early substance use, and biomarkers from genetics, neuroimaging, and physiology research. This article reviews the evidence for these and other potential changes to the conduct disorder diagnosis. We report that although there is a great deal of exciting research into each of the topics, very little of it provides the precise sort of evidence base required to justify any alteration to the DSM-V. We outline specific research questions and study designs needed to build the lacking evidence base for or against proposed changes to DSM-V conduct disorder.
```

### Paper 33/44 — `P-F49DDC1F57`
- **paper_id:** `P-F49DDC1F57`
- **Title:** Conduct disorder
- **Authors:** Fairchild G, Hawes DJ, Frick PJ, Copeland WE et al. (2019) · **Venue:** Nature reviews. Disease primers
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 281 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Conduct disorder (CD) is a common and highly impairing psychiatric disorder that usually emerges in childhood or adolescence and is characterized by severe antisocial and aggressive behaviour. It frequently co-occurs with attention-deficit/hyperactivity disorder (ADHD) and often leads to antisocial personality disorder in adulthood. CD affects ~3% of school-aged children and is twice as prevalent in males than in females. This disorder can be subtyped according to age at onset (childhood-onset versus adolescent-onset) and the presence or absence of callous-unemotional traits (deficits in empathy and guilt). The aetiology of CD is complex, with contributions of both genetic and environmental risk factors and different forms of interplay among the two (gene-environment interaction and correlation). In addition, CD is associated with neurocognitive impairments; smaller grey matter volume in limbic regions such as the amygdala, insula and orbitofrontal cortex, and functional abnormalities in overlapping brain circuits responsible for emotion processing, emotion regulation and reinforcement-based decision-making have been reported. Lower hypothalamic-pituitary-adrenal axis and autonomic reactivity to stress has also been reported. Management of CD primarily involves parent-based or family-based psychosocial interventions, although stimulants and atypical antipsychotics are sometimes used, especially in individuals with comorbid ADHD.
```

### Paper 34/44 — `P-80EE07E4BD`
- **paper_id:** `P-80EE07E4BD`
- **Title:** Oppositional defiant and conduct disorder: a review of the past 10 years, part I
- **Authors:** Loeber R, Burke JD, Lahey BB, Winters A et al. (2000) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 496 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To review empirical findings on oppositional defiant disorder (ODD) and conduct disorder (CD). Method Selected summaries of the literature over the past decade are presented. Results Evidence supports a distinction between the symptoms of ODD and many symptoms of CD, but there is controversy about whether aggressive symptoms should be considered to be part of ODD or CD. CD is clearly heterogenous, but further research is needed regarding the most useful subtypes. Some progress has been made in documenting sex differences. Symptoms that are more serious, more atypical for the child's sex, or more age-atypical appear to be prognostic of serious dysfunction. Progress has been made in the methods for assessment of ODD and CD, but some critical issues, such as combined information from different informants, remains to be addressed. A proportion of children with ODD later develop CD, and a proportion of those with CD later meet criteria for antisocial personality disorder. ODD and CD frequently co-occur with other psychiatric conditions. Conclusions Although major advances in the study of the prevalence and course of ODD and CD have occurred in the past decade, some key issues remain unanswered.
```

### Paper 35/44 — `P-6A06573589`
- **paper_id:** `P-6A06573589`
- **Title:** Prospective effects of attention-deficit/hyperactivity disorder, conduct disorder, and sex on adolescent substance use and abuse
- **Authors:** Elkins IJ, McGue M, Iacono WG (2007) · **Venue:** Archives of general psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 325 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Context Attention-deficit/hyperactivity disorder (ADHD), an early manifestation of externalizing behavior, may identify children at high risk for later substance abuse. However, the ADHD-substance abuse relationship often disappears when co-occurring conduct disorder (CD) is considered. Objective To determine whether there is a prospective relationship between ADHD and the initiation of substance use and disorders, and whether this relationship depends on the ADHD subtype (hyperactive/impulsive or inattentive), CD, or sex. Design, setting, and participants Dimensional and categorical measures of ADHD and CD were examined via logistic regression analyses in relation to subsequent initiation of tobacco, alcohol, and illicit drug use by 14 years of age and onset of substance use disorders by 18 years of age in a population-based sample of 11-year-old twins (760 female and 752 male twins) from the Minnesota Twin Family Study. Main outcome measures Structured interviews were administered to adolescents and their mothers regarding substance use and to generate diagnoses. Results For boys and girls, hyperactivity/impulsivity predicted initiation of all types of substance use, nicotine dependence, and cannabis abuse/dependence (for all, P 4.27). Conclusions Hyperactivity/impulsivity predicts later substance problems, even after growth in later-emerging CD is considered, whereas inattention alone poses less risk. Even a single symptom of ADHD or CD is associated with increased risk. Failure in previous research to consistently observe relationships between ADHD and substance use and abuse outcomes could be due to reliance on less-sensitive categorical diagnoses.
```

### Paper 36/44 — `P-36814B33EC`
- **paper_id:** `P-36814B33EC`
- **Title:** Investigating Sex Differences in Emotion Recognition, Learning, and Regulation Among Youths With Conduct Disorder
- **Authors:** Kohls G, Baumann S, Gundlach M, Scharke W et al. (2020) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 47 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Conduct disorder (CD) is a serious neurodevelopmental disorder marked by notably higher prevalence rates for boys than girls. Converging evidence suggests that CD is associated with impairments in emotion recognition, learning, and regulation. However, it is not known whether there are sex differences in the relationship between CD and emotion dysfunction. Prior studies on emotion functioning in CD have so far been underpowered for investigating sex differences. Therefore, our primary aim was to characterize emotion processing skills in a large sample of girls and boys with CD compared to typically developing controls (TDCs) using a comprehensive neuropsychological test battery. Method We included 542 youths with CD (317 girls) and 710 TDCs (479 girls), 9 to 18 years of age, from a European multisite study (FemNAT-CD). Participants completed three experimental tasks assessing emotion recognition, learning, and regulation, respectively. Data were analyzed to test for effects of group and sex, and group-by-sex interactions, while controlling for potentially confounding factors. Results Relative to TDCs, youths with CD showed impaired emotion recognition (that was related to more physical and proactive aggression, and higher CU traits), emotional learning (specifically from punishment), and emotion regulation. Boys and girls with CD, however, displayed similar impairments in emotion processing. Conclusion This study provides compelling evidence for a relationship between CD and deficient neurocognitive functioning across three emotional domains that have previously been linked to CD etiology. However, there was no support for sex-specific profiles of emotion dysfunction, suggesting that current neurocognitive models of CD apply equally to both sexes.
```

### Paper 37/44 — `P-8F01B0AA91`
- **paper_id:** `P-8F01B0AA91`
- **Title:** The effects of including a callous-unemotional specifier for the diagnosis of conduct disorder
- **Authors:** Kahn RE, Frick PJ, Youngstrom E, Findling RL et al. (2012) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Conduct Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 90 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background 'With Significant Callous-Unemotional Traits' has been proposed as a specifier for conduct disorder (CD) in the upcoming revision of the Diagnostic and Statistical Manual of Mental Disorders (DSM-V). The impact of this specifier on children diagnosed with CD should be considered. Methods A multi-site cross-sectional design with volunteers (n = 1136) in the third-seventh grades and 566 consecutive referrals (ages 5-18) to a community mental health center were used to estimate the prevalence rates of CD with and without the proposed specifier. In addition, the degree of emotional and behavioral (especially physical aggression) disturbance and level of impairment in youth with and without CD and with and without the specifier was evaluated. Results In the community sample, 10%-32% of those with CD and 2%-7% of those without CD met the callous-unemotional (CU) specifier threshold depending on informant. In the clinic-referred sample, 21%-50% of those with CD and 14%-32% without CD met the CU specifier threshold depending on informant. Those with CD and the specifier showed higher rates of aggression in both samples and higher rates of cruelty in the clinic-referred sample. Conclusions Results indicate between 10% and 50% of youth with CD would be designated with the proposed CU specifier. Those with CD and the specifier appear to be more severe on a number of indices, including aggression and cruelty.
```

### Paper 38/44 — `P-1CEB2A7EAF`
- **paper_id:** `P-1CEB2A7EAF`
- **Title:** The Maudsley long-term follow-up of child and adolescent depression. 1. Psychiatric outcomes in adulthood
- **Authors:** Fombonne E, Wostear G, Cooper V, Harrington R et al. (2001) · **Venue:** The British journal of psychiatry : the journal of mental science
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (5 mentions))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 210 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Strong links exist between juvenile and adult depression but comorbid conduct disorder in childhood may mitigate this continuity. Aims To test the impact of comorbid conduct disorder on psychiatric adult outcomes. Method A group of 149 subjects assessed at the Maudsley Hospital in the period 1970-1983 and meeting DSM-IV criteria for major depressive disorder with (n=53) or without (n=96) conduct disorder were interviewed 20 years later. Data were collected on the lifetime history of psychiatric disorders. Results Adult depressive recurrence was high for major depression (62.4%) and any depression (75.2%), and survival analyses showed no difference between the two groups. The group with conduct disorders had higher rates of drug misuse and dependence, alcoholism and antisocial personality disorders. Conclusions Adolescent depression carries an elevated risk of adult depression irrespective of comorbidity. Comorbid conduct disorder in childhood is associated with raised rates of other psychiatric outcomes.
```

### Paper 39/44 — `P-5541A9082A`
- **paper_id:** `P-5541A9082A`
- **Title:** Co-occurrence of conduct disorder and its adult outcomes with depressive and anxiety disorders: a review
- **Authors:** Zoccolillo M (1992) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 150 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Child and adult general population studies of psychiatric disorder were systematically reviewed for data on the co-occurrence of conduct disorder and its adult outcomes with depressive and anxiety disorders. For both sexes, both depressive and anxiety disorders co-occurred with conduct disorder (and its adult outcomes) far more than expected by chance in childhood, adolescence, and adulthood. Most women with conduct disorder and an antisocial adult outcome also developed a depressive or anxiety disorder by early adulthood. For both sexes, increasing severity of antisocial behavior was associated with an increasing risk of an emotional disorder. Age and sex affected the rates of co-occurrence. Possible reasons for this co-occurrence and implications for classification and the nature of conduct disorder are discussed.
```

### Paper 40/44 — `P-263A72C0AE`
- **paper_id:** `P-263A72C0AE`
- **Title:** Dimensions of oppositional defiant disorder as predictors of depression and conduct disorder in preadolescent girls
- **Authors:** Burke JD, Hipwell AE, Loeber R (2010) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 147 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To examine whether oppositional defiant disorder (ODD) rather than conduct disorder (CD) may explain the comorbidity between behavioral disorders and depression; to test whether distinct affective and behavioral dimensions can be discerned within the symptoms of ODD; and to determine whether an affective dimension of ODD symptoms is specifically predictive of later depression. Method The dimensions of ODD and their prediction to later CD and depression were examined in a community sample of 2,451 girls between the ages of 5 and 8 years, followed up annually over a 5-year period, using parent, child, and teacher questionnaire ratings of the severity of symptoms of psychopathology. Results Dimensions of negative affect, oppositional behavior, and antagonistic behavior were found within ODD symptoms. Negative affect predicted later depression. Oppositional and antagonistic behavior predicted CD overall, and for Caucasian girls, negative affect also predicted later CD. CD was not predictive of later depression, controlling for comorbid conditions. Conclusions ODD plays a key role in the early development of psychopathology. It is central in the comorbidity between internalizing and externalizing psychopathology, which may be caused by a dimension of negative affective symptoms within ODD. How this dimension relates to later CD appears to vary by race.
```

### Paper 41/44 — `P-035C1F141D`
- **paper_id:** `P-035C1F141D`
- **Title:** Amygdala response to preattentive masked fear in children with conduct problems: the role of callous-unemotional traits
- **Authors:** Viding E, Sebastian CL, Dadds MR, Lockwood PL et al. (2012) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 254 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective In children with conduct problems, high levels of callous-unemotional traits are associated with amygdala hypoactivity to consciously perceived fear, while low levels of callous-unemotional traits may be associated with amygdala hyperactivity. Behavioral data suggest that fear processing deficits in children with high callous-unemotional traits may extend to stimuli presented below conscious awareness (preattentively). The authors investigated the neural basis of this effect. Amygdala involvement was predicted on the basis of its role in preattentive affective processing in healthy adults and its dysfunction in previous studies of conduct problems. Method Functional MRI was used to measure neural responses to fearful and calm faces presented preattentively (for 17 ms followed by backward masking) in boys with conduct problems and high callous-unemotional traits (N=15), conduct problems and low callous-unemotional traits (N=15), and typically developing comparison boys (N=16). Amygdala response to fearful and calm faces was predicted to differentiate groups, with the greatest response in boys with conduct problems and low callous-unemotional traits and the lowest in boys with conduct problems and high callous-unemotional traits. Results In the right amygdala, a greater amygdala response was seen in boys with conduct problems and low callous-unemotional traits than in those with high callous-unemotional traits. The findings were not explained by symptom levels of conduct disorder, attention-deficit hyperactivity disorder, anxiety, or depression. Conclusions These data demonstrate differential amygdala activity to preattentively presented fear in children with conduct problems grouped by callous-unemotional traits, with high levels associated with lower amygdala reactivity. The study's findings complement increasing evidence suggesting that callous-unemotional traits are an important specifier in the classification of children with conduct problems.
```

### Paper 42/44 — `P-59C7AF1D67`
- **paper_id:** `P-59C7AF1D67`
- **Title:** Symptoms of conduct disorder, oppositional defiant disorder, attention-deficit/hyperactivity disorder, and callous-unemotional traits as unique predictors of psychosocial maladjustment in boys: advancing an evidence base for DSM-V
- **Authors:** Pardini DA, Fite PJ (2010) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 146 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The incremental utility of symptoms of conduct disorder (CD), oppositional defiant disorder (ODD), attention-deficit/hyperactivity disorder (ADHD), and callous-unemotional (CU) traits for predicting psychosocial outcomes across multiple domains was examined in a community sample of 1,517 boys. Method Several outcomes were assessed semiannually across a 2-year follow-up, including antisocial behavior, internalizing problems, peer conflict, and academic difficulties. Official criminal charges were also examined across adolescence. Results CD symptoms emerged as the most robust predictor of future antisocial outcomes. However, ODD symptoms predicted later criminal charges and conduct problems, and CU traits were robustly associated with serious and persistent criminal behavior in boys. Attention-deficit/hyperactivity disorder symptoms predicted increases in oppositional defiant behavior and conduct problems over time and were uniquely related to future academic difficulties. Both ADHD and ODD symptoms predicted social and internalizing problems in boys, whereas CU traits were associated with decreased internalizing problems over time. Conclusions The current findings have implications for revisions being considered as part of the DSM-V. Specifically, incorporating CU traits into the diagnostic criteria for Disruptive Behavior Disorders (DBD) may help to further delineate boys at risk for severe and persistent delinquency. Although currently prohibited, allowing a diagnosis of ODD when CD is present may provide unique prognostic information about boys who are at risk for future criminal behavior, social problems, and internalizing problems.
```

### Paper 43/44 — `P-E4249D22B1`
- **paper_id:** `P-E4249D22B1`
- **Title:** Deficits in facial expression recognition in male adolescents with early-onset or adolescence-onset conduct disorder
- **Authors:** Fairchild G, Van Goozen SH, Calder AJ, Stollery SJ et al. (2009) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Conduct Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 145 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background We examined whether conduct disorder (CD) is associated with deficits in facial expression recognition and, if so, whether these deficits are specific to the early-onset form of CD, which emerges in childhood. The findings could potentially inform the developmental taxonomic theory of antisocial behaviour, which suggests that early-onset and adolescence-limited forms of CD are subject to different aetiological processes. Method Male adolescents with either early-onset CD (n = 42) or adolescence-onset CD (n = 39), and controls with no history of serious antisocial behaviour and no current psychiatric disorder (n = 40) completed tests of facial expression and facial identity recognition. Dependent measures were: (a) correct recognition of facial expressions of anger, disgust, fear, happiness, sadness, and surprise, and (b) the number of correct matches of unfamiliar faces. Results Relative to controls, recognition of anger, disgust, and happiness in facial expressions was disproportionately impaired in participants with early-onset CD, whereas recognition of fear was impaired in participants with adolescence-onset CD. Participants with CD who were high in psychopathic traits showed impaired fear, sadness, and surprise recognition relative to those low in psychopathic traits. There were no group differences in facial identity recognition. Conclusions Both CD subtypes were associated with impairments in facial recognition, although these were more marked in the early-onset subgroup. Variation in psychopathic traits appeared to exert an additional influence on the recognition of fear, sadness and surprise. Implications of these data for the developmental taxonomic theory of antisocial behaviour are discussed.
```

### Paper 44/44 — `P-4F7EDF02CA`
- **paper_id:** `P-4F7EDF02CA`
- **Title:** Prevalence of Mental Health Disorders Among Immigrant, Refugee, and Nonimmigrant Children and Youth in British Columbia, Canada
- **Authors:** Gadermann AM, Gagné Petteni M, Janus M, Puyat JH et al. (2022) · **Venue:** JAMA network open
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `epidemiology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance There remains limited understanding of population-level patterns of mental disorder prevalence for first- and second-generation immigrant and refugee children and youth and how such patterns may vary across mental disorders. Objective To examine the diagnostic prevalence of conduct, attention-deficit/hyperactivity disorder (ADHD), and mood/anxiety disorders in immigrant, refugee, and nonimmigrant children and youth in British Columbia, Canada. Design, setting, and participants This retrospective, population-level cohort study examined linked health administrative records of children and youth in British Columbia (birth to age 19 years) spanning 2 decades (1996-2016). Physician billings, hospitalizations, and drug dispensations were linked to immigration records to estimate time-in-British Columbia-adjusted prevalence of mental disorder diagnosis among children and youth from immigrant or refugee backgrounds compared with those from nonimmigrant backgrounds. Analyses were conducted from August 2020 to November 2021. Main outcomes and measures The diagnostic prevalence of conduct, ADHD, and mood/anxiety disorders were the main outcomes. Results were stratified by migration category (immigrant, refugee, nonimmigrant), generation status (first- and second-generation), age, and sex. Results A total of 470 464 children and youth in British Columbia were included in the study (227 217 [48.3%] female). Nonimmigrant children and youth represented 65.5% of the total study population (307 902 individuals). Among those who migrated, 142 011 (87.8%) were first- or second-generation immigrants, and 19 686 (12.2%) were first- or second-generation refugees. Diagnostic prevalence of mental disorders varied by migration category, generation status, age, and sex. Children and youth from immigrant and refugee backgrounds (both first- and second-generation), compared with nonimmigrant youth, generally had a lower prevalence of conduct disorder (eg, age 6-12 years: first-generation immigrant, 2.72% [95% CI, 2.56%-2.90%] vs nonimmigrant, 7.03% [95% CI, 6.93%-7.13%]), ADHD (eg, age 6-12 years: first-generation immigrant, 4.30% [95% CI, 4.10%-4.51%] vs nonimmigrant, 9.20% [95% CI, 9.08%-9.31%]), and mood/anxiety disorders (eg, age 13-19 years: first-generation immigrant, 11.07% [95% CI, 10.80%-11.36%] vs nonimmigrant, 24.54% [95% CI, 24.34%-24.76%]). Among immigrant children and youth, second-generation children and youth generally showed higher prevalence of conduct, ADHD, and mood/anxiety disorders than first-generation children and youth (eg, ADHD among second-generation immigrants aged 6-12 years, 5.94% [95% CI, 5.75%-6.14%]; among first-generation immigrants aged 6-12 years, 4.30% [95% CI, 4.10%-4.51%]). Second-generation refugee children had the highest diagnostic prevalence estimates for mood/anxiety in the 3-to-5-year age range relative to first- and second-generation immigrant and nonimmigrant children (eg, second-generation refugee, 2.58% [95% CI, 2.27%-2.94%] vs second-generation immigrant, 1.78% [95% CI, 1.67%-1.89%]). Mental disorder diagnoses also varied by age and sex within immigrant, refugee, and nonimmigrant groups. Conclusions and relevance These findings show differences in diagnostic mental disorder prevalence among first- and second-generation immigrant and refugee children and youth relative to nonimmigrant children and youth. Further investigation is required into how cultural differences and barriers in accessing health services may be contributing to these differences.
```
