# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`acute_stress_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/acute_stress_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 7 scouted landmarks) across 10 disciplines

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

# TARGET DIAGNOSIS: Acute Stress Disorder (`acute_stress_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `trauma_stress` | **Prevalence:** ~5–20% post-trauma exposure
- **DSM-5-TR:** F43.0 | **ICD-11:** QE84 (non-disorder reaction) | **HiTOP:** Internalizing (Distress)
- **Summary:** Trauma-induced intrusive, dissociative, and arousal symptoms lasting 3 days to 1 month; notably downgraded from a disorder to a normal stress reaction in ICD-11.
- **Total Corpus Surveyed:** 284 works | **Core Packet:** 44 works across 10 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 4, core_primary: 39
- **Discipline Mix:** Clinical Psychology: 10, Cognitive Psychology & Science: 4, Developmental Psychology: 4, Epidemiology: 5, Genetics & Genomics: 1, Neuroscience: 5, Philosophy of Psychiatry: 2, Psychiatry & Clinical Medicine: 10, Psychopharmacology: 1, Public Health & Policy: 2

Write ONLY the valid JSON array to: `outputs/acute_stress_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-B248C99210`
- **paper_id:** `P-B248C99210`
- **Title:** The Current Evidence for Acute Stress Disorder
- **Authors:** Richard Allan Bryant (2018) · **Venue:** Current Psychiatry Reports
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 140 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Citation seen only (20(12):111, in the MSD Manual's references; URL is that page), so findings are not summarised.
```

### Paper 2/44 — `P-34C58444C6`
- **paper_id:** `P-34C58444C6`
- **Title:** Cognitive bias in acute stress disorder
- **Authors:** Warda, Gladiss, Bryant, Richard A. (1998) · **Venue:** Behaviour Research and Therapy
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Primary case-control study (no exact study-type enum fits). Motor vehicle accident survivors with ASD (n=17) overestimated both the likelihood and the cost of negative events compared with survivors without it (n=17). Avoidance scores predicted these ratings.
```

### Paper 3/44 — `P-DF77509642`
- **paper_id:** `P-DF77509642`
- **Title:** Diagnostic, demographic, memory quality, and cognitive variables associated with Acute Stress Disorder in children and adolescents
- **Authors:** Meiser-Stedman, Richard, Dalgleish, Tim (2007) · **Venue:** Journal of Abnormal Psychology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examined demographic, trauma-related, memory and cognitive variables in 93 children and adolescents after assaults and motor vehicle accidents. Several cognitive variables were associated with ASD. Venue read from the repository file name (JAbP); author list partial.
```

### Paper 4/44 — `P-79F6B85CF5`
- **paper_id:** `P-79F6B85CF5`
- **Title:** Acute Stress Disorder: A Handbook of Theory, Assessment, and Treatment
- **Authors:** Bryant, R. A., Harvey, A. G. (2000) · **Venue:** American Psychological Association
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Citation seen only (in a handbook chapter's reference list; URL is that chapter), so content is not summarised.
```

### Paper 5/44 — `P-76540751C6`
- **paper_id:** `P-76540751C6`
- **Title:** Cognitive strategies and the resolution of acute stress disorder
- **Authors:** Bryant, RA, Moulds, M, Guthrie, RM (2001) · **Venue:** Journal of Traumatic Stress
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Citation seen only (14:213-219, in a reference list; URL is the citing article), so findings are not summarised.
```

### Paper 6/44 — `P-C85BF62A9C`
- **paper_id:** `P-C85BF62A9C`
- **Title:** A prospective study of acute psychophysiological arousal, acute stress disorder, and posttraumatic stress disorder
- **Authors:** Bryant, RA, Harvey, AG, Guthrie, R, Moulds, M (2000) · **Venue:** Journal of Abnormal Psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with posttraumatic stress disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Citation seen only (109:341-344, in a reference list; URL is the citing article), so findings are not summarised.
```

### Paper 7/44 — `P-633F28A4BD`
- **paper_id:** `P-633F28A4BD`
- **Title:** Response inhibition and cognitive appraisal in clients with acute stress disorder and posttraumatic stress disorder
- **Authors:** Abolghasemi, A., Bakhshian, F., Narimani, M. (2013) · **Venue:** Iranian Journal of Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside posttraumatic stress disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Citation seen only (8(3):124-130, in a handbook chapter's reference list; URL is that chapter), so findings are not summarised.
```

### Paper 8/44 — `P-803BBEB002`
- **paper_id:** `P-803BBEB002`
- **Title:** Acute stress disorder: a synthesis and critique
- **Authors:** Harvey AG, Bryant RA (2002) · **Venue:** Psychological bulletin
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 102 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The diagnosis of acute stress disorder (ASD) was introduced to describe initial trauma reactions that predict chronic posttraumatic stress disorder (PTSD). This review outlines and critiques the rationales underpinning the ASD diagnosis and highlights conceptual and empirical problems inherent in this diagnosis. The authors conclude that there is little justification for the ASD diagnosis in its present form. The evidence for and against the current emphasis on peritraumatic dissociation is discussed, and the range of biological and cognitive mechanisms that potentially mediate acute trauma response are reviewed. The available evidence indicates that alternative means of conceptualizing acute trauma reactions and identifying acutely traumatized people who are at risk of developing PTSD need to be considered.
```

### Paper 9/44 — `P-F1F1067A91`
- **paper_id:** `P-F1F1067A91`
- **Title:** Systematic Review and Meta-Analysis on Acute Stress Disorder: Rates Following Different Types of Traumatic Events
- **Authors:** Geoffrion S, Goncalves J, Robichaud I, Sader J et al. (2022) · **Venue:** Trauma, violence & abuse
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Studies investigating rates of acute stress disorder following exposure to a traumatic event report widely varying results, even when examining the same types of traumatic events. The first purpose of this systematic review and meta-analysis was to describe rates of acute stress disorder following five different types of traumatic events. The second goal was to assess the methodological and trauma-related factors influencing these rates. Between May 2017 and October 2019, studies were identified by searching through the PsychINFO, PubMed/Medline, OVID, CINAHL, Scopus, and PILOTS databases. Records were included if (1) participants were 16 years old and over, (2) the assessment was completed within 30 days of the event, (3) a standardized assessment instrument was utilized, (4) the type of traumatic event was specified, and (5) the acute stress disorder rate was reported. The list of traumatic events used for the search strategy was based on the Diagnostic and Statistical Manual of Mental Disorders and was complemented by those listed in the Life Events Checklist and the National Comorbidity Survey Replication. Seventy-three samples from 70 studies totaling 20,065 participants met inclusion criteria. Results revealed that rates of acute stress disorder ranged from 14.1% for war-related trauma to 36.0% for interpersonal trauma. Interpersonal trauma was significantly more likely to lead to acute stress disorder than other types of events, except for disaster-related trauma. Differing assessment instruments, types of exposure and geographical locations, and the intentional nature of certain events contributed to heterogeneity in rates within each type of traumatic event.
```

### Paper 10/44 — `P-23C6287569`
- **paper_id:** `P-23C6287569`
- **Title:** Acute stress disorder as a predictor of posttraumatic stress disorder: a systematic review
- **Authors:** Bryant RA (2011) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 156 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The utility of the acute stress disorder diagnosis to describe acute stress reactions and predict subsequent posttraumatic stress disorder (PTSD) was evaluated. Data sources A systematic search was conducted in the PsycINFO, MEDLINE, and PubMed databases for English-language articles published between 1994 and 2009 using keywords that combined acute stress disorder and posttraumatic stress disorder. Study selection Studies were selected that assessed for acute stress disorder within 1 month of trauma exposure and assessed at a later time for PTSD, using established measures of acute stress disorder and PTSD. Data extraction For each study, capacity of the acute stress disorder diagnosis to predict PTSD was calculated in terms of sensitivity, specificity, and positive and negative predictive power. For studies that reported subsyndromal acute stress disorder, the same analyses were calculated for cases that initially satisfied subsyndromal acute stress disorder criteria. Data synthesis Twenty-two studies were identified as suitable for analysis (19 with adults and 3 with children). Diagnosis of acute stress disorder resulted in half the rate of distressed people in the acute phase being identified relative to including cases with subsyndromal acute stress disorder. In terms of prediction, the acute stress disorder diagnosis had reasonable positive predictive power (proportion of people with acute stress disorder who later developed PTSD). In contrast, the sensitivity (proportion of people who developed PTSD who initially met criteria for acute stress disorder) was poor. Conclusions The acute stress disorder diagnosis does not adequately identify the majority of people who will eventually develop PTSD. There is a need to formally describe acute stress reactions, but this goal may be achieved more usefully by describing the broad range of initial reactions rather than by attempting to predict subsequent PTSD.
```

### Paper 11/44 — `P-726C5B6908`
- **paper_id:** `P-726C5B6908`
- **Title:** A clinician's guide to the 2023 VA/DoD Clinical Practice Guideline for Management of Posttraumatic Stress Disorder and Acute Stress Disorder
- **Authors:** Lang AJ, Hamblen JL, Holtzheimer P, Kelly U et al. (2024) · **Venue:** Journal of traumatic stress
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with posttraumatic stress disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 43 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A clinical practice guideline (CPG) is a rigorously established set of recommendations based on currently available evidence about the efficacy, safety, acceptability, and feasibility of interventions to assist with clinical decision-making. The 2023 Department of Veterans Affairs /Department of Defense Clinical Practice Guideline for Management of Posttraumatic Stress Disorder and Acute Stress Disorder is described herein. The CPG recommendations are accompanied by a clinical algorithm, which incorporates principles of evidence-based practice, shared decision-making, and functional and contextual assessments of goals and outcomes. An overview of the CPG recommendations is combined with a discussion of questions that clinicians and patients may face in implementing the CPG and suggestions for how to effectively work with the CPG.
```

### Paper 12/44 — `P-E28BA92971`
- **paper_id:** `P-E28BA92971`
- **Title:** Repetitive transcranial magnetic stimulation combined with imaginal exposure therapy for adolescents with acute stress disorder: case report
- **Authors:** Zhao M, Li Y, Zhao H, Jiang C et al. (2024) · **Venue:** Journal of Zhejiang University. Science. B
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Acute stress disorder (ASD) is a transient psychiatric disorder that may arise subsequent to abrupt, extreme trauma exposure, and serves as a reliable indicator for the subsequent development of posttraumatic stress disorder (PTSD) (Bryant, 2011; Battle, 2013). It exhibits rapid progression in the aftermath of trauma and persists for a duration of days or weeks (not exceeding one month), manifesting symptoms of dissociation, re-experiencing, avoidance, and hyperarousal (Bielas et al., 2018). In the absence of efficacious and prompt intervention, ASD is linked to substantial morbidity and functional impairment (McLean et al., 2022). However, there is a deficiency in terms of providing sensitive diagnosis and effective treatment for adolescents diagnosed with ASD, with the majority of current approaches being derived from PTSD treatment. The prevailing strategies for addressing PTSD in children and young individuals primarily involve psychological intervention and pharmaceuticals, including selective serotonin reuptake inhibitors (SSRIs) (Smith et al., 2013). Nevertheless, the efficacy of SSRIs in adolescents with ASD remains suboptimal (Robb et al., 2010; Locher et al., 2017; Boaden et al., 2020).
```

### Paper 13/44 — `P-DE7A37239C`
- **paper_id:** `P-DE7A37239C`
- **Title:** Imipramine treatment in pediatric burn patients with symptoms of acute stress disorder: a pilot study
- **Authors:** Robert R, Blakeney PE, Villarreal C, Rosenberg L et al. (1999) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `rct` | **Citations:** 83 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Pediatric burn patients often exhibit acute stress disorder (ASD) symptoms. Information on psychopharmacological treatment of ASD symptoms in children is scarce. This pilot study used a prospective, randomized, double-blind design to test whether thermally injured children suffering ASD symptoms benefit from imipramine. Method Twenty-five children, aged 2 to 19 years, received either imipramine or chloral hydrate for 7 days. A structured interview (clinically useful, but validity and reliability not yet established) was used to assess the presence and frequency of ASD symptoms both before treatment and 3 times during the treatment period. Results Eleven females and 14 males participated, with a mean total burn surface area of 45% (SD = 23%) and mean age of 8 years (SD = 6). Imipramine was more effective than chloral hydrate in treating ASD symptoms (chi 2 [1, N = 25] = 5.24, p Conclusions This pilot study suggests a place for cautious initial use of imipramine to reduce ASD symptoms in burned children. Care must be taken to minimize cardiovascular risks in an off-label application of imipramine in children, especially those receiving additional medications.
```

### Paper 14/44 — `P-EE7775B4BE`
- **paper_id:** `P-EE7775B4BE`
- **Title:** Exploring metabolomic dynamics in acute stress disorder: amino acids, lipids, and carbohydrates
- **Authors:** Gary NC, Misganaw B, Hammamieh R, Gautam A (2024) · **Venue:** Frontiers in genetics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Acute Stress Disorder (ASD) is a psychiatric condition that can develop shortly after trauma exposure. Although molecular studies of ASD are only beginning, groups of metabolites have been found to be significantly altered with acute stress phenotypes in various pre-clinical and clinical studies. ASD implicated metabolites include amino acids (β-hydroxybutyrate, glutamate, 5-aminovalerate, kynurenine and aspartate), ketone bodies (β-hydroxybutyrate), lipids (cortisol, palmitoylethanomide, and N-palmitoyl taurine) and carbohydrates (glucose and mannose). Network and pathway analysis with the most prominent metabolites shows that Extracellular signal-regulated kinases and c-AMP response element binding (CREB) protein can be crucial players. After highlighting main recent findings on the role of metabolites in ASD, we will discuss potential future directions and challenges that need to be tackled. Overall, we aim to showcase that metabolomics present a promising opportunity to advance our understanding of ASD pathophysiology as well as the development of novel biomarkers and therapeutic targets.
```

### Paper 15/44 — `P-4D350B498F`
- **paper_id:** `P-4D350B498F`
- **Title:** The prevalence of acute stress disorder after acute myocardial infarction and its psychosocial risk factors among young and middle-aged patients
- **Authors:** Wu M, Wang W, Zhang X, Li J (2022) · **Venue:** Scientific reports
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `broad_landscape` | **Design Hint:** `rct` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Young and middle-aged people are vulnerable to developing acute stress disorder (ASD) following acute myocardial infarction (AMI). This study aims to explore the factors that contribute to ASD in young and middle-aged AMI patients. 190 AMI patients aged 18 to 60 years were enrolled in this study. We assessed the association between ASD and demographic data, adult attachment, and social support. This study examined a total of 190 young and middle-aged people. Among them, 65 participants were diagnosed with ASD, representing a 34.21% positive rate. Multivariate stepwise regression showed that adult attachment, infarct-related artery, social support, in-hospital complications are the main factors affecting ASD. Path analysis showed that social support had mediated the relationship between adult attachment and ASD. The incidence of ASD in young and middle-aged patients with AMI is high. Social support plays an important role in adult attachment and ASD relationships. Adult attachment and social support should be incorporated into post-traumatic cardiac rehabilitation to help patients cope with traumatic occurrences.
```

### Paper 16/44 — `P-EFC8EF726E`
- **paper_id:** `P-EFC8EF726E`
- **Title:** Pharmacological prevention of post-traumatic stress disorder and acute stress disorder: a systematic review and meta-analysis
- **Authors:** Sijbrandij M, Kleiboer A, Bisson JI, Barbui C et al. (2015) · **Venue:** The lancet. Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with post-traumatic stress disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `epidemiology_public_health` | **Design Hint:** `meta_analysis` | **Citations:** 86 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background An increasing number of studies have investigated the pharmacological prevention of post-traumatic stress disorder (PTSD) and acute stress disorder (ASD). This is the first systematic review to examine the effects of pharmacotherapies (eg, β blockers, hydrocortisone, and selective serotonin re-uptake inhibitors) given within the first month after a traumatic or aversive event to prevent PTSD or ASD compared with no pharmacotherapy or placebo control. Methods A systematic literature search in PubMed, PsycINFO, Embase, and the Cochrane database of randomised trials was done. Studies included randomised controlled trials, controlled clinical trials, and cohort studies; their overall quality was low to moderate. We computed the pooled incidence risk ratio (IRR): the risk of incidence of PTSD or ASD in the pharmacotherapy groups relative to the incidence of PTSD or ASD in the control groups. Additionally, we computed Hedges'g effect sizes for PTSD or ASD continuous outcomes. Findings 15 studies met inclusion criteria (1765 individuals). Pharmacotherapy was more effective in preventing PTSD or ASD than placebo or no intervention (14 studies, 1705 individuals, IRR 0·65, 95% CI 0·55-0·78; number needed to treat 11·36), although no effect was found when only randomised controlled trials were included (ten studies, 300 individuals, IRR 0·69, 95% CI 0·40-1·21). Hydrocortisone showed a large effect in reducing the risk of PTSD (five studies, 164 individuals, IRR 0·38, 95% CI 0·16-0·92). Interpretation No firm evidence was found for the efficacy of all early pharmacotherapies in the prevention of PTSD or ASD, but hydrocortisone reduced the risk of developing PTSD. The small number of studies and their limited methodological quality cast uncertainty about the effects. Funding None.
```

### Paper 17/44 — `P-FF32EA1941`
- **paper_id:** `P-FF32EA1941`
- **Title:** Information uncertainty: a correlate for acute stress disorder during the COVID-19 outbreak in China
- **Authors:** Lin D, Friedman DB, Qiao S, Tam CC et al. (2020) · **Venue:** BMC public health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `public_health` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Individuals' stress in responding to the current COVID-19 pandemic may be exacerbated by information uncertainty driven by inconsistent, unverified, and conflicting news from various sources. The current study aims to test if information uncertainty during the COVID-19 outbreak was related to acute stress disorder (ASD) over and above other psychosocial stressors. Methods An anonymous online survey was conducted with 7800 college students throughout China from January 31 through February 11, 2020. Existing scales were modified to measure ASD and six potential stressors including information uncertainty during the COVID-19 outbreak. Hierarchical regression analysis was conducted to assess the unique association of information uncertainty with ASD. To minimize the effect of large sample size and also to get a sense of whether the effects of information uncertainty were similar to people at the center of the epidemic, we repeated the hierarchical regression among 10% of the students who were randomly selected from the entire sample ("10% random sample"; n = 780) and 226 students from Hubei Province where the outbreak started. Results Information uncertainty was highly prevalent among the respondents (64%). It was significantly associated with ASD beyond other key variables and potential stressors across three samples. In the hierarchical regression among the entire sample, demographic variables accounted for 9.4% of the variance in ASD. The other five stressors added 5.1% of the variance. The information uncertainty (β = .159; p Conclusion Information uncertainty is a unique correlate of psychological stress during the COVID-19 outbreak. Reducing information uncertainty is essential not only for halting virus transmission but also for mitigating negative impacts of the pandemic on people's psychosocial wellbeing. Transparent, timely, and accurate communication can reduce public confusion, fear, and stress. Capacity building in governments, communities, and media outlets to prevent, reduce and manage information uncertainty should be a critical part of the response to an emerging global health crisis such as the COVID-19 pandemic.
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

### Paper 19/44 — `P-C8C5D60390`
- **paper_id:** `P-C8C5D60390`
- **Title:** Acute Stress Disorder Scale: a self-report measure of acute stress disorder
- **Authors:** Bryant RA, Moulds ML, Guthrie RM (2000) · **Venue:** Psychological assessment
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 276 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The Acute Stress Disorder Scale (ASDS) is a self-report inventory that (a) indexes acute stress disorder (ASD) and (b) predicts posttraumatic stress disorder (PTSD). The ASDS is a 19-item inventory that is based on Diagnostic and Statistical Manual of Mental Disorders (4th ed.; DSM-IV, American Psychiatric Association, 1994) criteria. The ASDS possessed good sensitivity (95%) and specificity (83%) for identifying ASD against the ASD Interview on 99 civilian trauma survivors. Test-retest reliability of the ASDS scores between 2 and 7 days was strong (r = .94). The ASDS predicted 91% of bushfire survivors who developed PTSD and 93% of those who did not; one third of those identified by the ASDS as being at risk did not develop PTSD, however. The ASDS shows promise as a screening instrument to identify acutely traumatized individuals who warrant more thorough assessment for risk of PTSD.
```

### Paper 20/44 — `P-1E2A86D191`
- **paper_id:** `P-1E2A86D191`
- **Title:** Review and critique of the new DSM-IV diagnosis of acute stress disorder
- **Authors:** Marshall RD, Spitzer R, Liebowitz MR (1999) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 90 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective A new diagnosis can greatly influence scientific research, access to resources, and treatment selection in clinical practice. The authors review the historical evolution, rationale, empirical foundation, and clinical utility to date of the recently introduced diagnosis of acute stress disorder. Method The conceptual basis and relevant methods for identifying a psychiatric syndrome are reviewed with respect to acute stress disorder, including selection of criteria for core symptoms; considerations of sensitivity and specificity of a syndrome definition; longitudinal course; and distinctions between normative and pathological phenomena. Particular attention is devoted to two major issues: the implications of the core feature requirement of three of five dissociative symptoms, and the question of whether there should be two separate diagnoses (acute stress disorder and post-traumatic stress disorder [PTSD]) describing posttraumatic syndromes. The widely divergent approaches in DSM-IV and ICD-10 are also reviewed. Results The diagnosis of acute stress disorder does not appear to achieve the important objective of providing adequate clinical coverage for individuals with acute posttraumatic symptoms. The validity and utility of requiring peritraumatic dissociative symptoms as a core feature are questionable, as is the separation of essentially continuous clinical phenomena into two disorders with different criteria sets (acute stress disorder and PTSD) based on persistence of symptoms for 30 or more days. Conclusions Longitudinal studies using acute stress disorder criteria, as well as broader considerations of the clinical and scientific functions that posttraumatic diagnoses should serve, suggest a need to reevaluate the current DSM-IV approach to posttraumatic syndromes.
```

### Paper 21/44 — `P-8AADBE4BE4`
- **paper_id:** `P-8AADBE4BE4`
- **Title:** Impact of Emergency Warning Nursing on CRP, PCT, TNF-α and Clinical Indicators in Patients with Acute Stress Disorder under Hierarchical Analysis
- **Authors:** Shao Y, Zhou X, Liu H, Li T et al. (2025) · **Venue:** Actas espanolas de psiquiatria
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background In emergency warning nursing, the pre-alert system significantly influences the biochemical markers and clinical outcomes of patients with Acute Stress Disorder. Therefore, this study applies hierarchical analysis to explore the impact of early warning nursing on crucial indicators such as C-reactive protein (CRP), procalcitonin (PCT), tumor necrosis factor-alpha (TNF-α), interleukin-6 (IL-6), and assess their clinical efficacy. Methods The study selected patients with acute stress disorder who were hospitalized in Southwest Hospital of Chongqing from December 2021 to December 2022, and collected data from 250 patients. Through PSM score matching, 170 patients were finally scored and grouped, 85 patients in each group, which were divided into routine group and stratified analysis group. The changes in serum inflammatory markers, psychological resilience, and post-traumatic growth were compared between the two experimental groups on day 1 of admission and after 14 days of intervention. Result After one day of admission, there was no significant difference in the serum factor levels, psychological resilience, and post-traumatic growth among the participants (p > 0.05). However, after 14 days of intervention, patients in the hierarchical analysis group showed better outcomes in serum inflammatory markers such as C-reactive protein, procalcitonin, tumor necrosis factor-alpha, and interleukin-6 compared to the conventional group (p Conclusion Analytic Hierarchy Process (AHP)-based emergency warning nursing can help improve the serum inflammatory factor levels, strengthen psychological resilience, and enhance post-traumatic growth levels in patients with Acute Stress Disorder.
```

### Paper 22/44 — `P-D8197E2DDE`
- **paper_id:** `P-D8197E2DDE`
- **Title:** Acute stress disorder among parents of infants in the neonatal intensive care nursery
- **Authors:** Shaw RJ, Shaw RJ, Deblois T, Ikuta L et al. (2006) · **Venue:** Psychosomatics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 152 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The authors examined the prevalence of acute stress disorder (ASD) in parents of infants hospitalized in the neonatal intensive care unit (NICU). Forty parents were assessed after the birth of their infants. Parents completed self-report measures of ASD, parental stress, family environment, and coping style: 28% of parents developed symptoms of ASD. ASD was associated with female gender, alteration in parental role, family cohesiveness, and emotional restraint. Family environment and parental coping style are significantly associated with the development of trauma symptoms. Results from this study suggest potential interventions to help minimize psychological distress in parents.
```

### Paper 23/44 — `P-CF211AFB20`
- **paper_id:** `P-CF211AFB20`
- **Title:** Depression, Anxiety, and Acute Stress Disorder Among Patients Hospitalized With COVID-19: A Prospective Cohort Study
- **Authors:** Parker C, Shalev D, Hsu I, Shenoy A et al. (2021) · **Venue:** Journal of the Academy of Consultation-Liaison Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 51 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The epidemiology of psychiatric symptoms among patients with coronavirus disease 2019 is poorly characterized. Objective This article sought to identify the prevalence of anxiety, depression, and acute stress disorder among hospitalized patients with coronavirus disease 2019. Methods Adult patients recently admitted to nonintensive care unit medical ward settings with coronavirus disease 2019 were eligible for enrollment. Enrolled patients were screened for depression, anxiety, and delirium. Subsequently, patients were followed up by phone after 2 weeks and rescreened for depression, anxiety, and acute stress disorder symptoms. Subjects' medical records were abstracted for clinical data. Results A total of 58 subjects were enrolled; of whom, 44 completed the study. Initially, 36% of subjects had elevated anxiety symptoms and 29% had elevated depression symptoms. At 2-week follow-up, 9% had elevated anxiety symptoms, 20% had elevated depression symptoms, and 25% had mild-to-moderate acute stress disorder symptoms. Discharge to home was not associated with improvement in psychiatric symptoms. Conclusions A significant number of patients hospitalized with coronavirus disease 2019 experienced symptoms of depression and anxiety. While anxiety improved after index admission, depression remained fairly stable. Furthermore, a significant minority of patients experienced acute stress disorder symptoms, though these were largely mild to moderate.
```

### Paper 24/44 — `P-75558FE093`
- **paper_id:** `P-75558FE093`
- **Title:** Acute Stress Disorder among 2022 Ukrainian war refugees: a cross-sectional study
- **Authors:** Kordel P, Rządeczka M, Studenna-Skrukwa M, Kwiatkowska-Moskalewicz K et al. (2024) · **Venue:** Frontiers in public health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `public_health` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Fleeing from war can be terrifying and result in Acute Stress Disorder (ASD), a mental health condition that can occur in the first month after a traumatic event. The study aimed to identify the prevalence of ASD among Ukrainian refugees and identify its risk factors to create a profile of the most vulnerable refugees. Methods This cross-sectional study of 637 Ukrainian war-displaced persons and refugees in 2022 used the Acute Stress Disorder Scale. Results The prevalence of ASD among participants was high (93.5%). Several factors increasing the risk of developing ASD in the sample were identified, e.g., witnessing Russian attacks (OR 2.92, 95% CI 1.26-6.78), insufficient financial resources (OR 3.56, 95% CI 1.61-7.91), and feeling of loneliness in the host country (OR 3.07, 95% CI 1.58-8.69). Pre-existing depression and the death of a close person, among others, were found to significantly ( p Conclusion The study shows extreme levels of trauma among Ukrainian war refugees and displaced persons. Knowledge regarding ASD vulnerabilities in the present conflict may facilitate prompt and adequate psychological help. Since ASD can be an antecedent of PTSD and several autoimmune disorders, these results may also serve as a predictor of future challenges for Ukrainian society.
```

### Paper 25/44 — `P-AC45415F4E`
- **paper_id:** `P-AC45415F4E`
- **Title:** Resilience, Social Support, and Coping as Mediators between COVID-19-related Stressful Experiences and Acute Stress Disorder among College Students in China
- **Authors:** Ye Z, Yang X, Zeng C, Wang Y et al. (2020) · **Venue:** Applied psychology. Health and well-being
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 263 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The COVID-19 pandemic outbreak might induce acute stress disorder (ASD) to people living in the epidemic regions. The current study aims to investigate the association of COVID-19-related stressful experiences with ASD and possible psychological mechanisms of the association among college students. Methods Data were collected from 7,800 college students via an online survey during the initial stage of the COVID-19 outbreak in China (from 31 January to 11 February 2020). Existing scales were adapted to measure stressful experiences, resilience, coping, social support, and ASD symptoms. Path analysis was employed to examine the research hypotheses. Results Among the 7,800 college students, 61.53% were women and their mean age was 20.54 years. Both direct and indirect effects from COVID-19-related stressful experiences to ASD symptoms were significant. The relationship between COVID-19-related stressful experiences and ASD could be mediated by resilience (β = 0.01, p Conclusion The findings presented the ASD symptoms related to the COVID-19 outbreak and the mediating role of interpersonal and intrapersonal factors in the association. Identifying the risk and protective factors is important to reduce acute psychological responses.
```

### Paper 26/44 — `P-2F92C1C436`
- **paper_id:** `P-2F92C1C436`
- **Title:** Prevalence of post-traumatic stress disorder, acute stress disorder and depression following violence related injury treated at the emergency department: a systematic review
- **Authors:** Ophuis RH, Olij BF, Polinder S, Haagsma JA (2018) · **Venue:** BMC psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background In order to gain insight into the health impact of violence related injury, the psychological consequences should be taken into account. There has been uncertainty regarding the prevalence of posttraumatic stress disorder (PTSD), acute stress disorder (ASD), and depression among patients with violence related injury. An overview of prevalence rates may inform our understanding of both prognosis and recovery for these patients. Therefore, we aim to provide an overview of the published literature reporting the prevalence rates and trajectories of PTSD, ASD, and depression following violence related injury, and to assess the quality of the studies included. Methods A systematic review was conducted in order to provide an overview of the published literature reporting the prevalence of PTSD, ASD and depression following violence related injury treated at the emergency department or hospital. The EMBASE, MEDLINE, Cochrane Central, PubMed, and PsycINFO databases were searched systematically. The quality of the included studies was assessed. Results We included sixteen studies reporting the prevalence rates of PTSD, ASD, or depression. Clear prevalence trajectories could not be identified because the range of prevalence rates was diverse at each time point. Heterogeneity resulting from the use of different diagnostic instruments limited comparability. The included studies were susceptible to bias due to low response rates and loss to follow-up. Conclusions The differences in diagnostic instruments limited comparability of the prevalence rates. Therefore, clear prevalence trajectories could not be identified. Study participation and loss to follow-up require more attention in future studies. Uniformity in diagnostic procedures is needed in order to draw general conclusions on the prevalence of PTSD, ASD, and depression following violence related injury.
```

### Paper 27/44 — `P-666DBD73DC`
- **paper_id:** `P-666DBD73DC`
- **Title:** Posterior and prefrontal contributions to the development posttraumatic stress disorder symptom severity: an fMRI study of symptom provocation in acute stress disorder
- **Authors:** Cwik JC, Sartory G, Nuyken M, Schürholt B et al. (2017) · **Venue:** European archives of psychiatry and clinical neuroscience
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 22 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Acute stress disorder (ASD) is predictive of the development of posttraumatic stress disorder (PTSD). In response to symptom provocation, the exposure to trauma-related pictures, ASD patients showed increased activation of the medial posterior areas of precuneus and posterior cingulate cortex as well as of superior prefrontal cortex in a previous study. The current study aimed at investigating which activated areas are predictive of the development of PTSD. Nineteen ASD patients took part in an fMRI study in which they were shown personalized trauma-related and neutral pictures within 4 weeks of the traumatic event. They were assessed for severity of PTSD 4 weeks later. Activation contrasts between trauma-related and neutral pictures were correlated with subsequent PTSD symptom severity. Greater activation in, among others, right medial precuneus, left retrosplenial cortex, precentral and right superior temporal gyrus as well as less activation in lateral, superior prefrontal and left fusiform gyrus was related to subsequently increased PTSD severity. The results are broadly in line with neural areas related to etiological models of PTSD, namely multisensory associative learning recruiting posterior regions on the one hand and failure to reappraise maladaptive cognitions, thought to involve prefrontal areas, on the other.
```

### Paper 28/44 — `P-3A4B0C8968`
- **paper_id:** `P-3A4B0C8968`
- **Title:** Acute stress disorder symptoms in children and their parents after pediatric traffic injury
- **Authors:** Winston FK, Kassam-Adams N, Vivarelli-O'Neill C, Ford J et al. (2002) · **Venue:** Pediatrics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 112 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The American Academy of Pediatrics highlights the important role of pediatricians in recognizing adverse child responses to tragic events, such as traffic crashes. One challenge in effectively identifying children and their parents with troubling psychological responses to trauma is that little is known about the normal range of acute psychological responses in children and their parents in the immediate aftermath of traumatic events, making identification of adverse child responses difficult. Within the first month after a traumatic event, individuals may display reexperiencing, avoidance, and hyperarousal symptoms as well as dissociation (eg, feelings of unreality or emotional numbing). The presence of these responses, collectively known as acute stress disorder (ASD), alerts providers to those who may be at risk for ongoing difficulties. For beginning to develop an evidence base to guide pediatric care providers in addressing acute traumatic responses, the aim of the current investigation was to describe systematically the range and type of symptoms of ASD in children and their parents after pediatric traffic injury. Methods A prospective cohort study was conducted of traffic-injured children, who were 5 to 17 years of age and admitted to the hospital for treatment of injuries from traffic crashes, and their parents. All children who met eligibility criteria between July 1999 and May 2000 were invited to participate in the study. After consent/assent was obtained, children and their custodial parents (or guardians) were interviewed within 1 month after injury via a structured assessment to determine the circumstances of the crash and the presence of ASD symptoms. Relevant demographic and clinical information (eg, age, race, gender, date of injury) was abstracted from the medical records of subjects. A survey instrument to assess the presence of ASD symptoms was completed by both the child and his or her guardian. All children completed the Child Acute Stress Questionnaire, and all parents completed the Stanford Acute Stress Reaction Questionnaire. Responses were scored for the presence of dissociation, reexperiencing, avoidance, and/or hyperarousal symptoms as well as broad distress (symptoms present in every category). Results Symptoms of ASD were commonly observed in the children and parents. Eighty-eight percent of children and 83% of parents reported having at least 1 clinically significant symptom; this affected 90% of the families. Broad distress was observed for a large minority: 28% of children and 23% of parents. No statistically significant association was found between child broad distress and either child age (r = -0.12) or child injury severity score (r = -0.05). chi(2) analyses revealed no significant association between broad distress and child gender, child race, or mechanism of injury. No statistically significant association was found between parent broad distress and child age (r = -0.06) or child injury severity score (r = 0.09). chi(2) analyses revealed no significant association between parent broad distress and child gender or parent presence at the crash scene. Associations were found between parent broad distress and race in that fewer white parents reported broad distress. In addition, mechanism of injury was associated with parent broad distress: more parents reported broad distress when their children were involved in pedestrian-motor vehicle crashes, and fewer parents reported broad distress when their children were injured in a bicycle fall. Conclusions Pediatric care providers can expect to see some ASD symptoms in most children and parents in the immediate aftermath of traffic-related injury. Brief education is appropriate to explain that these symptoms are normal reactions that are likely to resolve. If symptoms persist for >1 month or are particularly distressing in their intensity, then referral for psychological care may be necessary for treatment of posttraumatic stress disorder. Given the high prevalence of pediatric traffic crashes and the underdiagnosis of posttraumatic stress disorder, probing for recent crash exposure might be appropriate during routine child health ma
```

### Paper 29/44 — `P-A6C47E0425`
- **paper_id:** `P-A6C47E0425`
- **Title:** Predictors and severity of probable acute stress disorder following the Beirut Port Blast
- **Authors:** Karam E, Saab D, Al Barathie J, Karam AN et al. (2022) · **Venue:** European journal of psychotraumatology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `philosophy_epistemology` | **Design Hint:** `epidemiological_cohort` | **Citations:** 11 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ABSTRACTBackgroundThe Beirut Port Blast on August 4, 2020 is the largest (non-nuclear) explosion on record. St George Hospital University Medical Center (SGHUMC), a leading academic medical centre in Lebanon, adjacent to the Port, sustained a massive loss in lives and infrastructure.ObjectiveThe current study uses the baseline data of an ongoing longitudinal study to explore the prevalence, severity, and predictors of probable Acute Stress Disorder (ASD) among health workers at SGHUMC following the blast.MethodsIn the context of COVID-19 tests administered 9–15 days after the blast, SGHUMC staff were asked to complete a questionnaire that included socio-demographic details, the Beirut Port Exposure Inventory, and the Acute Stress Disorder Scale (ASDS).ResultsA total of 570 health workers participated in the study. The prevalence of probable DSM-5 ASD [95%CI] was 38.34% [31.41; 45.32]. Many specific exposures were related, on a bivariate level, to ASD be it as a probable DSM-5 diagnosis or its severity as measured by the ASDS. A classification and regression tree (CART) analysis identified the highest risk predictors of probable DSM-5 ASD diagnosis to be: being a female, seeing dead or mutilated bodies, death of a close one, and being scared at the time of the explosion. Nurses carried the highest risks of all health workers with a probable DSM-5 ASD prevalence of 51.28%, (OR = 3.72 [95% CI: 2.22; 6.25]). Being scared at the time of the blast was the most single predictor of probable ASD.ConclusionBoth the prevalence and severity of probable DSM-5 ASD in this sample are higher than most reported in the literature, which may be explained by the severity of the trauma and the ongoing stress in the context of the pandemic. Fear at the time of the explosion was independently the most predictive parameter of probable ASD.

INTRODUCTION:
1.IntroductionDisasters occur frequently across the globe and some of them stand out by their scale of destruction and losses. On 4 August 2020, a distinctive disaster occurred in Lebanon when there was an explosion of approximately 2,700 tons of ammonium nitrate. It occurred in the port of Beirut, and the blast registered as a magnitude 3.3 on the Richter scale (Gibbens, 2020). It was calculated to be the third-largest explosion in the world following Nagasaki and Hiroshima, thus the strongest non-nuclear explosion on record. The blast resulted in approximately 200 fatalities, 6,500 injured, 300,000 displaced, and widespread destruction of property and infrastructure in Beirut, which was already adversely affected by severe economic and political turmoil in the context of the COVID-19 pandemic.Relevant to the acute stress response to disasters such as the explosion is the Acute Stress Disorder (ASD) diagnosis, which was first introduced in the Diagnostic and Statistical Manual of Mental Disorders 4th edition (DSM-IV) to describe acute stress responses before Postraumatic Stress Disorder (PTSD) potentially being diagnosed at one month after trauma exposure (Cardena & Carlson, 2011). Whereas the initial conceptualization of ASD in DSM-IV emphasized the role of acute dissociative symptoms and the capacity of ASD to predict later PTSD, subsequent evidence indicated that whereas ASD is predictive of PTSD, most people who eventually develop PTSD do not initially meet the ASD criteria (Bryant, 2011). As a result, the criteria for ASD was refined in the Diagnostic and Statistical Manual of Mental Disorders 5th edition (DSM-5) to require that other than being exposed to a traumatic event, a person needed to experience nine out of 14 symptoms (of intrusion, negative mood, arousal, dissociation, and avoidance) to qualify for a diagnosis of ASD (American Psychiatric Association, 2013). A major driver for this diagnosis in DSM-5 was to facilitate the identification of people severely distressed in the acute phase who might benefit from mental health assistance (Bryant, Friedman, Spiegel, Ursano, & Strain, 2011). It is worth noting that the Acute Stress Disorder in the International Classification of Diseases-11 (ICD-11) is no longer considered as a disorder, but is a ‘legitimate focus of clinical i
```

### Paper 30/44 — `P-77014A2E2D`
- **paper_id:** `P-77014A2E2D`
- **Title:** Peritraumatic and persistent panic attacks in acute stress disorder
- **Authors:** Nixon RD, Bryant RA (2003) · **Venue:** Behaviour research and therapy
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 50 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study examined the prevalence of peritraumatic and persistent panic symptoms following trauma. Survivors of civilian trauma (n=30) with either acute stress disorder (ASD) or no acute stress disorder (non-ASD) were administered the Panic Module of the Structured Clinical Interview for DSM-IV (SCID). Participants also completed the Impact of Event Scale, Acute Stress Disorder Scale, Beck Depression Inventory, Beck Anxiety Inventory, and the Anxiety Sensitivity Index. Panic attacks were experienced by 77% of participants during their trauma, and 47% reported recurrent panic attacks post-trauma. ASD participants demonstrated more panic symptoms during and after their trauma than non-ASD participants. Posttraumatic panic was most strongly associated with anxiety sensitivity. These findings are discussed in terms of cognitive factors that may mediate posttrauma panic and treatment implications for managing posttraumatic anxiety. There is increasing evidence that panic attacks play a role in psychopathological response to trauma. A significant proportion of people with panic disorder report a history of trauma (). Moreover, two-thirds of trauma survivors report panic attacks within the previous 2 weeks (). There is also evidence that people with posttraumatic stress disorder (PTSD) display elevated levels of anxiety sensitivity (). Recent attention has focused on acute panic reactions because of proposals that panic during trauma may condition trauma-related cues to subsequent panic (). There is evidence that panic attacks occur in 53-90% of trauma survivors during the traumatic experience (). Further, people with acute stress disorder (ASD) are more likely to report peritraumatic panic attacks than non-ASD individuals. ASD is a useful framework in which to investigate the role of panic in posttraumatic stress because ASD describes acute responses to trauma that are strongly predictive of chronic PTSD (). This study investigated the relationship between peritraumatic panic and ongoing panic attacks following trauma. Specifically, we indexed panic attacks during trauma and subsequent to trauma in trauma survivors with and without ASD. We also indexed the extent to which distorted interpretations about somatic sensations may be associated with panic attacks following trauma. We considered that the strong evidence that maladaptive appraisals of somatic sensations mediate panic () is directly relevant to posttraumatic panic. We hypothesized that ASD participants would report more peritraumatic and persistent panic than non-ASD participants, and that this panic would be associated with dysfunctional interpretations about somatic stimuli.
```

### Paper 31/44 — `P-7BBDD29758`
- **paper_id:** `P-7BBDD29758`
- **Title:** Early stage assessment and course of acute stress disorder after mild traumatic brain injury
- **Authors:** Broomhall LG, Clark CR, McFarlane AC, O'Donnell M et al. (2009) · **Venue:** The Journal of nervous and mental disease
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although it has been established that acute stress disorder (ASD) and posttraumatic stress disorder occur after mild traumatic brain injury (MTBI) the qualitative differences in symptom presentation between injury survivors with and without a MTBI have not been explored in depth. This study aimed to compare the ASD and posttraumatic stress disorder symptom presentation of injury survivors with and without MTBI. One thousand one hundred sixteen participants between the ages of 17 to 65 years (mean age: 38.97 years, SD: 14.23) were assessed in the acute hospital after a traumatic injury. Four hundred seventy-five individuals met the criteria for MTBI. Results showed a trend toward higher levels of ASD in the MTBI group compared with the non-MTBI group. Those with a MTBI and ASD had longer hospital admissions and higher levels of distress associated with their symptoms. Although many of the ASD symptoms that the MTBI group scored significantly higher were also part of a postconcussive syndrome, higher levels of avoidance symptoms may suggest that this group is at risk for longer term poor psychological adjustment. Mild TBI patients may represent a injury group at risk for poor psychological adjustment after traumatic injury.
```

### Paper 32/44 — `P-8F5A17A03A`
- **paper_id:** `P-8F5A17A03A`
- **Title:** Acute stress disorder modifies cerebral activity of amygdala and prefrontal cortex
- **Authors:** Reynaud E, Guedj E, Trousselard M, El Khoury-Malhame M et al. (2015) · **Venue:** Cognitive neuroscience
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The diagnosis constraint of acute stress disorder (ASD), consisting of testing individuals in the month following trauma exposure, limits research on the very early and initial stage of the disease. In this regard, this work aims to explore the cerebral mechanism of ASD in a population of fire-fighters before and after trauma exposure. Thirty-six healthy non-traumatized male fire-fighters were explored by an fMRI emotional face-matching task to evaluate the cerebral substrate of emotional recognition. During the two years of the follow-up, two subjects were traumatized, and thus retested, as were 10 non-traumatized subjects among the initial non-exposed ones. In comparison to non-exposed subjects, fire-fighters with ASD had enhanced amygdala, orbitofrontal, and dorsolateral prefrontal BOLD responses to fearful and angry faces (p < .05, FDR-corrected). These results shed new light on the cerebral mechanism associated with ASD. We observed for the first time the existence of an altered fear processing pathway in ASD that is mediated by amygdala and prefrontal cortex hyperactivity, which might be at the core of the disorder.
```

### Paper 33/44 — `P-2BAE8423E8`
- **paper_id:** `P-2BAE8423E8`
- **Title:** Acute stress disorder and the transition to posttraumatic stress disorder in children and adolescents: Prevalence, course, prognosis, diagnostic suitability, and risk markers
- **Authors:** Meiser-Stedman R, McKinnon A, Dixon C, Boyle A et al. (2017) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `philosophy_epistemology` | **Design Hint:** `epidemiological_cohort` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Early recovery from trauma exposure in youth is poorly understood. This prospective longitudinal study examined the early course of traumatic stress responses in recently trauma-exposed youth, evaluated the revised DSM-5 acute stress disorder (ASD) and PTSD diagnoses and alternative diagnoses, and identified risk factors for persistent traumatic stress. Method Participants were 8- to 17-year-old emergency departments attendees exposed to single incident traumas. Structured clinical interviews were undertaken at 2 (n = 226) and 9 weeks (n = 208) posttrauma. Results Using the revised criteria in DSM-5, 14.2% met criteria for ASD at week 2 and 9.6% met criteria for PTSD at week 9. These prevalences were similar to the corresponding DSM-IV diagnoses (18.6% ASD at week 2; 8.7% PTSD at week 9). Using the same diagnostic criteria (DSM-IV or DSM-5) across assessments (i.e., "2-week PTSD") suggested that caseness declined in prevalence by approximately half. Overlap between DSM-IV and DSM-5 ASD and DSM-5 preschool child PTSD diagnoses was considerable. Two diagnoses were strongly predictive of corresponding week 9 diagnoses. Youth with ASD who subsequently had PTSD reported more negative alterations in cognition and mood at 2 weeks than those youth who did not develop PTSD. Conclusions Youth exposed to single-event traumas experience considerable natural recovery in the first months posttrauma. Using DSM-5 criteria, ASD may not capture all clinically significant traumatic stress in the acute phase and is only moderately sensitive for later PTSD. Future research needs to address the role and etiology of negative alterations in cognition and mood symptoms.
```

### Paper 34/44 — `P-F55AEFC25E`
- **paper_id:** `P-F55AEFC25E`
- **Title:** Acute stress disorder, coping self-efficacy and subsequent psychological distress among nurses amid COVID-19
- **Authors:** Shahrour G, Dardas LA (2020) · **Venue:** Journal of nursing management
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 168 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose Health care professionals, particularly nurses, are considered a vulnerable group to experience acute stress disorder (ASD) and subsequent psychological distress amid COVID-19 pandemic. This study aims to establish the prevalence of acute stress disorder and predictors of psychological distress among Jordanian nurses. Methods A quantitative, cross-sectional, descriptive and comparative design was used. Data were collected using a Web-based survey. A total of 448 Jordanian nurses (73% females) completed and returned the study questionnaire. Results The majority of nurses (64%) are experiencing ASD due to the COVID-19 pandemic and thus are at risk for PTSD predisposition. More than one-third of nurses (41%) are also suffering significant psychological distress. Among our sample, age, ASD and coping self-efficacy significantly predicted psychological distress. More specifically, younger nurses are more prone to experience psychological distress than older ones. While higher scores on ASD showed more resultant psychological distress, coping self-efficacy was a protective factor. Conclusion Given that individuals who suffer from ASD are predisposed to PTSD, follow-up with nurses to screen for PTSD and referral to appropriate psychological services is pivotal. Coping self-efficacy is found to ameliorate the effect of psychological distress on nurses' traumatic experience. Such findings warrant intensive efforts from health care institutions to provide psychosocial support services for nurses and ongoing efforts to screen them for traumatic and psychological distress symptoms. Implications for nursing management Nursing leaders and managers are in the forefront of responding to the unique needs of their workforces during the COVID-19 crisis. They need to implement stress-reduction strategies for nurses through providing consecutive rest days, rotating allocations of complex patients, arranging support services and being accessible to staff. They also need to ensure nurses' personal safety through securing and providing personal safety measures and undertake briefings to ensure their staff's physical and mental well-being, as well as providing referrals to appropriate psychological services.
```

### Paper 35/44 — `P-EF150AEBDE`
- **paper_id:** `P-EF150AEBDE`
- **Title:** Internet-Delivered Cognitive Behavioural Therapy for Post-traumatic Stress Disorder or Acute Stress Disorder: A Health Technology Assessment
- **Authors:** Ontario Health (Quality) (2021) · **Venue:** Ontario health technology assessment series
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Post-traumatic stress disorder (PTSD) and acute stress disorder (ASD) are mental health conditions that may emerge following a frightening or traumatic event in a person's life. We conducted a health technology assessment of internet-delivered cognitive behavioural therapy (iCBT) for adults with PTSD or ASD, which included an evaluation of effectiveness, safety, cost-effectiveness, the budget impact of publicly funding iCBT for PTSD or ADS, and patient preferences and values. Methods We performed a systematic literature search of the clinical evidence. We assessed the risk of bias of systematic reviews using ROBIS and of randomized controlled trials (RCTs) using the Cochrane Risk of Bias Tool, and the quality of the body of evidence according to the Grading of Recommendations Assessment, Development, and Evaluation (GRADE) Working Group criteria.We performed a systematic economic literature search to summarize the economic evidence on the cost-effectiveness of iCBT for adults with PTSD or ASD. We did not conduct a primary economic evaluation on iCBT for adults with PTSD, as an existing cost-utility analysis is directly applicable to this research question. We did not conduct a primary economic evaluation on iCBT for adults with ASD, as there is limited clinical evidence on this topic and because evidence on iCBT for PTSD may be generalizable to iCBT for ASD at risk of progressing to PTSD. We analyzed the budget impact of publicly funding iCBT for adults with PTSD or ASD in Ontario over the next 5 years.To contextualize the potential value of iCBT for PTSD, we reviewed relevant literature on patients' preferences and values and spoke with people who have lived experience with PTSD to explore their values, needs, and priorities. Results We identified no studies on the use of iCBT for prevention of PTSD or studies on the use of iCBT to treat ASD, nor studies that directly compared iCBT with face-to-face CBT for the treatment of PTSD. We included one systematic review of the use of iCBT to treat PTSD (10 RCTs, N = 720). Overall, iCBT is more effective than wait-list (waiting for iCBT) or usual care alone for reducing the severity of PTSD symptoms (standardized mean difference [SMD] = -0.60 [95% CI -0.97 to -0.24]; N = 560, 8 RCTs) (GRADE: Very low). Internet-delivered CBT is not more effective than non-CBT internet-delivered interventions for reducing the severity of PTSD symptoms (SMD = -0.08 [-0.52 to 0.35]; N = 82, 2 RCTs) (GRADE: Very low).We identified one economic evaluation on the cost-effectiveness of iCBT for adults with PTSD. For adults with PTSD, iCBT was found to be dominant (i.e., less costly and more effective) compared with usual care. The model used a Canadian public health care payer perspective, and there were no major limitations to the model structure, time horizon, or source of model inputs. The annual budget impact of publicly funding iCBT in Ontario over the next 5 years ranges from an additional $2.43 million in year 1 to $2.37 million in year 5, for a total additional cost of $16.53 million over the next 5 years. If treatment costs alone are considered, the annual budget impact ranges from an additional $3.37 million in year 1 to $17.84 million in year 5, for a total additional cost of $52.61 million over the next 5 years.Our review of the quantitative literature on patient preferences found that adults with PTSD may experience iCBT as a generally acceptable form of treatment, but there is uncertainty in the evidence due to incomplete follow-up in studies and variability in the nature and extent of the therapist-patient relationship. The 10 people we spoke with had all been diagnosed with PTSD. They reported on its negative impact on their quality of life, including difficulty in managing everyday activities, relationships, and employment. Participants viewed iCBT as beneficial to managing their PTSD symptoms but stressed the importance of combining it with face-to-face CBT. However, wait times for PTSD services are long, and out-of-pocket expenses could be a barrier for people without private insurance. Conclusions Internet-delivered CBT may reduce the severity of PTSD symptoms compared wit
```

### Paper 36/44 — `P-4652798D1E`
- **paper_id:** `P-4652798D1E`
- **Title:** Acute stress disorder, posttraumatic stress disorder, and depression in disaster or rescue workers
- **Authors:** Fullerton CS, Ursano RJ, Wang L (2004) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 273 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The events of Sept. 11, 2001, highlighted the importance of understanding the effects of trauma on disaster workers. To better plan for the health care of disaster workers, this study examined acute stress disorder, posttraumatic stress disorder (PTSD), early dissociative symptoms, depression, and health care utilization in disaster workers. Method Exposed disaster workers (N=207) and unexposed comparison subjects (N=421) were examined at 2, 7, and 13 months after an airplane crash. Results Exposed disaster workers had significantly higher rates of acute stress disorder, PTSD at 13 months, depression at 7 months, and depression at 13 months than comparison subjects. Those who were younger and single were more likely to develop acute stress disorder. Exposed disaster workers with acute stress disorder were 3.93 times more likely to be depressed at 7 months. Those with high exposure and previous disaster experience or who had acute stress disorder were more likely to develop PTSD. Similarly, those who were depressed at 7 months were 9.5 times more likely to have PTSD. Those who were depressed at 13 months were 7.96 times more likely to also meet PTSD criteria. More exposed disaster workers than comparison subjects obtained medical care for emotional problems at 2, 7, and 13 months. Overall, 40.5% of exposed disaster workers versus 20.4% of comparison subjects had acute stress disorder, depression at 13 months, or PTSD. Conclusions Exposed disaster workers are at increased risk of acute stress disorder, depression, or PTSD and seek care for emotional problems at an increased rate.
```

### Paper 37/44 — `P-CD8F2E65B6`
- **paper_id:** `P-CD8F2E65B6`
- **Title:** Latent classes of DSM-5 acute stress disorder symptoms in children after single-incident trauma: findings from an international data archive
- **Authors:** Lenferink LIM, Egberts MR, Kullberg ML, Meentken MG et al. (2020) · **Venue:** European journal of psychotraumatology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background : After a potentially traumatic event (PTE), children often show symptoms of acute stress disorder (ASD), which may evolve into posttraumatic stress (PTS) disorder. A growing body of literature has employed latent class analysis (LCA) to disentangle the complex structure underlying PTS symptomatology, distinguishing between homogeneous subgroups based on PTS presentations. So far, little is known about subgroups or classes of ASD reactions in trauma-exposed children. Objective : Our study aimed to identify latent classes of ASD symptoms in children exposed to a single-incident PTE and to identify predictors of class membership (gender, age, cultural background, parental education, trauma type, and trauma history). Method : A sample of 2287 children and adolescents (5-18 years) was derived from the Prospective studies of Acute Child Trauma and Recovery (PACT/R) Data Archive, an international archive including studies from the USA, UK, Australia, and Switzerland. LCA was used to determine distinct subgroups based on ASD symptoms. Predictors of class membership were examined using a three-step approach. Results : Our LCA yielded a three-class solution: low (42%), intermediate (43%) and high (15%) ASD symptom severity that differed in terms of impairment and number of endorsed ASD symptoms. Compared to the low symptoms class, children in the intermediate or high severity class were more likely to be of female gender, be younger of age, have parents who had not completed secondary education, and be exposed to a road traffic accident or interpersonal violence (vs. an unintentional injury). Conclusions : These findings provide new information on children at risk for ASD after single-incident trauma, based on a unique set of international data. Classifying children based on latent symptom profiles helps to identify target groups for prevention and intervention after exposure to a PTE.
```

### Paper 38/44 — `P-86AC5BE3A8`
- **paper_id:** `P-86AC5BE3A8`
- **Title:** Resilience as a correlate of acute stress disorder symptoms in patients with acute myocardial infarction
- **Authors:** Meister RE, Weber T, Princip M, Schnyder U et al. (2015) · **Venue:** Open heart
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `rct` | **Citations:** 17 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectivesMyocardial infarction (MI) may be experienced as a traumatic event causing acute stress disorder (ASD). This mental disorder has an impact on the daily life of patients and is associated with the development of post-traumatic stress disorder. Trait resilience has been shown to be a protective factor for post-traumatic stress disorder, but its association with ASD in patients with MI is elusive and was examined in this study.MethodsWe investigated 71 consecutive patients with acute MI within 48 h of having stable haemodynamic conditions established and for 3 months thereafter. All patients completed the Acute Stress Disorder Scale and the Resilience Scale to self-rate the severity of ASD symptoms and trait resilience, respectively.ResultsHierarchical regression analysis showed that greater resilience was associated with lower symptoms of ASD independent of covariates (b=−0.22, p<0.05). Post hoc analysis revealed resilience level to be inversely associated with the ASD symptom clusters of re-experiencing (b=−0.05, p<0.05) and arousal (b=−0.09, p<0.05), but not with dissociation and avoidance.ConclusionsThe findings suggest that patients with acute MI with higher trait resilience experience relatively fewer symptoms of ASD during MI. Resilience was particularly associated with re-experiencing and arousal symptoms. Our findings contribute to a better understanding of resilience as a potentially important correlate of ASD in the context of traumatic situations such as acute MI. These results emphasise the importance of identifying patients with low resilience in medical settings and to offer them adequate support.

INTRODUCTION:
Myocardial infarction (MI) is a life-threatening incident that may be experienced by patients as traumatic. Studies have shown that in the aftermath of an acute coronary syndrome (ACS), 18% and 16% of patients develop clinically relevant symptoms of acute stress disorder (ASD) and post-traumatic stress disorder (PTSD), respectively.1 2 ASD may occur after a life-threatening event in patients who reacted with intense fear or helplessness to it.3 ASD is characterised by symptoms assigned to the following clusters: dissociation, re-experiencing, avoidance, and increased arousal. These symptoms occur within 4 weeks and cause problems in important areas of daily life. ASD is a risk factor for the development of PTSD, which is associated with impairment in quality of life, social functioning, as well as cardiovascular and overall health.4–6Factors which may contribute to ASD include subjective distress during the traumatic situation, depression, and female sex.7–9 Severity of ACS does not seem to be a reliable predictor for the development of ASD.10 Less is known about the so-called protective factors which may mitigate the development of ASD symptoms after a potentially traumatic event.11Resilience is one factor that is suggested to play a role in maintaining mental health in the face of adverse events, including trauma.12 Resilience is a complex construct that has been explored from different point of views.12 13 While some researchers are more interested in a resilient outcome, that is, the absence of mental disturbance after a traumatic event, others focus more on a resilient process which describes a fast adaption to a stressful event.12–15 A third perspective on resilience concerns the personality characteristics of a person who reacts well to adversities.13 16 In this paper, we are interested in the latter, namely, whether patients with a resilient personality pattern are more likely to stay psychologically well after an MI. However, the definition of this trait of resilience varies in the literature. Some authors approached resilience by related terms like optimism or self-efficacy, whereas others defined their own concept.13 16 In the present study, we rely on the comprehensive definition of Wagnild and Young.16 These authors integrated qualitative data with previous considerations on resilience from the literature; specifically, they developed a description of resilience as a stable construct over time based on the two aspects of personal competence (eg, self-reliance, independen
```

### Paper 39/44 — `P-23D3E6480F`
- **paper_id:** `P-23D3E6480F`
- **Title:** From supportive care to trauma: training integrative practitioners in the treatment of acute stress disorder
- **Authors:** Ben-Arye E, Rubinstein D, Keshet Y, Samuels N et al. (2024) · **Venue:** Supportive care in cancer : official journal of the Multinational Association of Supportive Care in Cancer
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The present conflict in Israel has led to a surge in cases of acute stress disorder (ASD). The study examined a training program for integrative medicine (IM) providers working in supportive and palliative care settings, teaching clinical skills for treating ASD. Methods A 10-h online training program, designed by supportive care trained IM and mental health professionals was attended by a group of 32 IM providers. The impact of the course was assessed using pre- and post-training questionnaires, which underwent qualitative evaluation. Three open-ended questions addressed expectations from the program, anticipated barriers to combining IM with mental health interventions, and explored willingness for multi-disciplinary collaboration. A conventional content analysis was used, where coding categories are derived directly from the text data. Narratives were analyzed using ATLAS.ti software for systematic coding. Results Narrative themes identified within the group of 32 trainees included expectations regarding facilitating a multi-disciplinary integrative model of care, enriching the ASD-related clinical "toolbox," increasing the effectiveness of IM treatments, and reducing IM treatment-associated risks. Insights were provided for bridging communication gaps between IM practitioners and mental health providers, supporting the multi-disciplinary collaboration. Conclusions ASD-focused training for IM practitioners may increase their level of clinical skills and advance collaboration with mental health providers. Future research examining the feasibility of the integrative model and its implementation in supportive care setting is warranted.
```

### Paper 40/44 — `P-3B2FC9A0D2`
- **paper_id:** `P-3B2FC9A0D2`
- **Title:** A review of acute stress disorder in DSM-5
- **Authors:** Bryant RA, Friedman MJ, Spiegel D, Ursano R et al. (2011) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 101 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Acute stress disorder (ASD) was introduced into DSM-IV to describe acute stress reactions (ASRs) that occur in the initial month after exposure to a traumatic event and before the possibility of diagnosing posttraumatic stress disorder (PTSD), and to identify trauma survivors in the acute phase who are high risk for PTSD. This review considers ASD in relation to other diagnostic approaches to acute stress responses, critiques the evidence of the predictive power of ASD, and discusses ASD in relation to Adjustment Disorder. The evidence suggests that ASD does not adequately identify most people who develop PTSD. This review presents a number of options and preliminary considerations to be considered for DSM-5. It is proposed that ASD be limited to describing severe ASRs (that are not necessarily precursors of PTSD). The evidence suggests that the current emphasis on dissociation may be overly restrictive and does not recognize the heterogeneity of early posttraumatic stress responses. It is proposed that ASD may be better conceptualized as the severity of acute stress responses that does not require specific clusters to be present.
```

### Paper 41/44 — `P-6251B6E8BC`
- **paper_id:** `P-6251B6E8BC`
- **Title:** Treatment of acute stress disorder: a comparison of cognitive-behavioral therapy and supportive counseling
- **Authors:** Bryant RA, Harvey AG, Dang ST, Sackville T et al. (1998) · **Venue:** Journal of consulting and clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `rct` | **Citations:** 99 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Acute stress disorder (ASD) is a precursor of chronic posttraumatic stress disorder (PTSD). Twenty-four participants with ASD following civilian trauma were given 5 sessions of either cognitive-behavioral therapy (CBT) or supportive counseling (SC) within 2 weeks of their trauma. Fewer participants in CBT (8%) than in SC (83%) met criteria for PTSD at posttreatment. There were also fewer cases of PTSD in the CBT condition (17%) than in the SC condition (67%) 6 months posttrauma. There were greater statistically and clinically significant reductions in intrusive, avoidance, and depressive symptomatology among the CBT participants than among the SC participants. This study represents the 1st demonstration of successful treatment of ASD with CBT and its efficacy in preventing chronic PTSD.
```

### Paper 42/44 — `P-CC41674EA8`
- **paper_id:** `P-CC41674EA8`
- **Title:** The additive benefit of hypnosis and cognitive-behavioral therapy in treating acute stress disorder
- **Authors:** Bryant RA, Moulds ML, Guthrie RM, Nixon RDV (2005) · **Venue:** Journal of consulting and clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Acute Stress Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `rct` | **Citations:** 94 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This research represents the first controlled treatment study of hypnosis and cognitive- behavioral therapy (CBT) of acute stress disorder (ASD). Civilian trauma survivors (N=87) who met criteria for ASD were randomly allocated to 6 sessions of CBT, CBT combined with hypnosis (CBT-hypnosis), or supportive counseling (SC). CBT comprised exposure, cognitive restructuring, and anxiety management. CBT-hypnosis comprised the CBT components with each imaginal exposure preceded by a hypnotic induction and suggestions to engage fully in the exposure. In terms of treatment completers (n=69), fewer participants in the CBT and CBT-hypnosis groups met criteria for posttraumatic stress disorder at posttreatment and 6-month follow-up than those in the SC group. CBT-hypnosis resulted in greater reduction in reexperiencing symptoms at posttreatment than CBT. These findings suggest that hypnosis may have use in facilitating the treatment effects of CBT for posttraumatic stress.
```

### Paper 43/44 — `P-F5448E482C`
- **paper_id:** `P-F5448E482C`
- **Title:** Effects of the COVID-19 pandemic on acute stress disorder and career planning among healthcare students
- **Authors:** Zhang L, Qi H, Wang L, Wang F et al. (2021) · **Venue:** International journal of mental health nursing
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study aimed to investigate the effects of COVID-19 on the prevalence of acute stress disorder and subsequent effects on career planning among healthcare students. A cross-sectional survey was conducted among 1158 healthcare students across five medical universities in February 2020. Acute stress disorder was assessed using the Stanford Acute Stress Response Questionnaire. Further data regarding COVID-19 knowledge, individual behaviours, occupational choices, and career planning were collected. Based on the results of the Stanford Acute Stress Response Questionnaire, the students were divided into high-risk and low-risk groups for acute stress disorder. The correlation between acute stress disorder and the impact on career planning was analysed. The high-risk group comprised 143 (12.3%) participants, while 1015 (87.7%) participants were in the low-risk group. Two factors increased the risk of acute stress disorder in the students, including 'I think the pandemic is far away from me' (B: 1.27, 95%CI: 1.60-7.87) and 'Physical contact with confirmed or suspected cases' (B: 2.49, 95%CI: 3.42-42.44). Those who obtained pandemic information from official media sources indicated a lower risk of acute stress disorder (B: -0.24, 95%CI: 0.49-1.26). The high-risk group was more likely to quit the medical profession after graduation. The COVID-19 pandemic may cause acute stress disorder among healthcare students and affect their career planning. Universities and relevant departments should provide more information and moral support for these students.
```

### Paper 44/44 — `P-2ED5D8A9E7`
- **paper_id:** `P-2ED5D8A9E7`
- **Title:** Acute stress disorder revisited
- **Authors:** Cardeña E, Carlson E (2011) · **Venue:** Annual review of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Acute Stress Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 98 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Acute stress disorder (ASD) was introduced into the Diagnostic and Statistical Manual (DSM) taxonomy in 1994 to address the lack of a specific diagnosis for acute pathological reactions to trauma and the role that dissociative phenomena play both in the short- and long-term reactions to trauma. In this review, we discuss the history and goals of the diagnosis and compare it with the diagnoses of acute stress reaction, combat stress reaction, and posttraumatic stress disorder (PTSD). We also evaluate the research on the validity and limitations of ASD as a diagnosis, the relationship between peritraumatic dissociation and other symptomatology, the extent to which PTSD is predicted by previous ASD or peritraumatic dissociation, and other important issues such as impairment and risk factors related to ASD. We conclude with our recommendations for changes in DSM-5 criteria and the development of more sophisticated research that considers ASD as but one of two or possibly three common acute posttraumatic syndromes.
```
