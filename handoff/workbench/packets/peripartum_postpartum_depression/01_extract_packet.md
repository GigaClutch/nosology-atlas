# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`peripartum_postpartum_depression`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/peripartum_postpartum_depression/01_extractions.json`
- **Papers in Packet:** 44 (including 9 scouted landmarks) across 16 disciplines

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

# TARGET DIAGNOSIS: Peripartum / Postpartum Depression (`peripartum_postpartum_depression`)
- **Status:** `core_dsm_icd` | **Cluster:** `mood` | **Prevalence:** ~12–17% of postpartum mothers
- **DSM-5-TR:** F32.x / F53.0 | **ICD-11:** 6E20 | **HiTOP:** Internalizing (Distress)
- **Summary:** Depressive onset during pregnancy or postpartum; illustrates interplay of dramatic endocrine shifts, sleep deprivation, and social caregiving structures.
- **Total Corpus Surveyed:** 291 works | **Core Packet:** 44 works across 16 disciplines
- **Relevance Mix:** comorbidity_interface: 1, core_primary: 43
- **Discipline Mix:** Anthropology & Cross-Cultural: 3, Bioethics & Mental Health Law: 1, Clinical Psychology: 4, Cognitive Psychology & Science: 2, Critical Psychiatry: 1, Developmental Psychology: 3, Epidemiology: 3, Genetics & Genomics: 3, Lived Experience & Mad Studies: 4, Neuroscience: 4, Phenomenology: 1, Philosophy of Psychiatry: 1, Psychiatry & Clinical Medicine: 4, Psychopharmacology: 3, Public Health & Policy: 3, Sociology: 4

Write ONLY the valid JSON array to: `outputs/peripartum_postpartum_depression/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-E7063CDB71`
- **paper_id:** `P-E7063CDB71`
- **Title:** "Feeling low and feeling really bad about feeling low": Women's experiences of motherhood and postpartum depression
- **Authors:** Natasha S. Mauthner (1999) · **Venue:** Canadian Psychology/Psychologie canadienne
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 233 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Contrasts the view of postpartum depression as a pathological response to motherhood with social-science views of it as a normal response to losses of identity, autonomy and paid work. Proposes a relational reframing.
```

### Paper 2/44 — `P-BF17F189EC`
- **paper_id:** `P-BF17F189EC`
- **Title:** Suffering in Silence: A Qualitative Meta‐Data‐Analysis of Postpartum Depression
- **Authors:** Carmen Knudson‐Martin, Rachelle Silverstein (2009) · **Venue:** Journal of Marital and Family Therapy
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 143 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Grounded-theory reanalysis of studies from 1999-2005. Women felt they had failed the cultural standard of the 'good mother' and that these feelings could not be spoken; support that validated their experience helped them reconnect.
```

### Paper 3/44 — `P-F5DB32BC3D`
- **paper_id:** `P-F5DB32BC3D`
- **Title:** Postnatal depression across countries and cultures: a qualitative study
- **Authors:** Margaret R. Oates, John Cox, Stella Neema, Paul Asten et al. (2004) · **Venue:** The British Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 271 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Drew on new mothers, relatives and health professionals in 15 centres in 11 countries. All described morbid unhappiness after childbirth, but not all saw it as an illness that health services could remedy. Author list partial.
```

### Paper 4/44 — `P-8D39FEFD25`
- **paper_id:** `P-8D39FEFD25`
- **Title:** `It's a Woman's Cry for Help': A Relational Perspective on Postnatal Depression
- **Authors:** Natasha S. Mauthner (1998) · **Venue:** Feminism & Psychology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 119 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviews the contributions and limits of medical-model and feminist analyses. Argues for a relational approach that considers women's relationships with themselves, others and their cultural and structural circumstances.
```

### Paper 5/44 — `P-8D767C84CE`
- **paper_id:** `P-8D767C84CE`
- **Title:** Multi-disciplinary perspectives on post-partum depression: An anthropological critique
- **Authors:** Gwen Stern, Laurence Kruckman (1983) · **Venue:** Social Science & Medicine
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 343 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds little evidence for postpartum depression in the anthropological literature on childbirth and criticises purely biological explanations. Suggests that culturally structured postpartum periods with protective measures may guard against it. Later epidemiology in sub-Saharan Africa found rates similar to high-income countries.
```

### Paper 6/44 — `P-4289F893BD`
- **paper_id:** `P-4289F893BD`
- **Title:** The Essential Meaning Structure of Postpartum Depression. A Qualitative Study
- **Authors:** Røseth, Idun (2013) · **Venue:** University of Oslo (doctoral thesis)
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Uses Giorgi's descriptive phenomenology with four women with postpartum and three with non-postpartum depression. Identifies two ways of living through it, one of them a looming, threatening world. Very small sample.
```

### Paper 7/44 — `P-0CF8A079A2`
- **paper_id:** `P-0CF8A079A2`
- **Title:** Postpartum Depression Defense: Are Mothers Getting Away With Murder?
- **Authors:** Gardner, C A (1990) · **Venue:** New England Law Review
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that postpartum depression should be treated like any other mental illness raised as a defence to infanticide. Notes that it was then a descriptive term without its own DSM category and that its status was disputed.
```

### Paper 8/44 — `P-AC210E4820`
- **paper_id:** `P-AC210E4820`
- **Title:** Postpartum mood disorders : a feminist critique with specific reference to postnatal depression
- **Authors:** Smit, Joalida (2002) · **Venue:** Stellenbosch University (master's thesis)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Accepts that medicine has contributed to the field but argues that the medical model's underlying assumptions need critique. Examines the search for a discrete disorder of postnatal depression. Unpublished thesis.
```

### Paper 9/44 — `P-8670BE9B8A`
- **paper_id:** `P-8670BE9B8A`
- **Title:** Cognitive correlates of women’s postpartum depression risk and symptoms: the contribution of dysfunctional beliefs and negative thoughts
- **Authors:** Fonseca, Ana, Canavarro, Maria Cristina (2019) · **Venue:** Journal of Mental Health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Compared women at high and low risk of postpartum depression. More dysfunctional beliefs about maternal responsibility and more frequent negative thoughts, including appraisals of those thoughts, were linked to risk and symptoms.
```

### Paper 10/44 — `P-9ACA0F51E7`
- **paper_id:** `P-9ACA0F51E7`
- **Title:** Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)
- **Authors:** Radden, Jennifer (2019) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — SEP philosophy entry directly discussing Postpartum Depression)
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

### Paper 11/44 — `P-96877DCDE6`
- **paper_id:** `P-96877DCDE6`
- **Title:** Perinatal Depression: Challenges and Opportunities
- **Authors:** Dagher RK, Bruckheim HE, Colpe LJ, Edwards E et al. (2021) · **Venue:** Journal of women's health (2002)
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `sociology` | **Track:** `mainstream_clinical` | **Design Hint:** `historical` | **Citations:** 219 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Perinatal depression (PND) is a major depressive episode during pregnancy or within 4 weeks after childbirth up to a year. Risk factors for PND include stressful life events, history of depression, poor social support, unplanned and unwanted pregnancies, poor relationship quality, current or previous abuse, and low socioeconomic status. This mental disorder has been shown to have negative effects on mothers' quality of life and their intimate relationships, birth outcomes, and breastfeeding likelihood, as well as long-term effects on children's cognitive and emotional development. To date, no nationally representative study has examined whether there are socioeconomic and/or racial/ethnic differences in PND. This study discusses the prevalence and risk factors for PND, as well as its health consequences for mothers and children, the reasons for its underreporting and undertreatment, the evidence for different screening instruments and different treatment options, and the existing supportive policies to address this disorder in the United States. We conclude with outlining next steps in addressing the gaps in the literature on PND.
```

### Paper 12/44 — `P-80EC60AFF0`
- **paper_id:** `P-80EC60AFF0`
- **Title:** Biological and psychosocial predictors of postpartum depression: systematic review and call for integration
- **Authors:** Yim IS, Tanner Stapleton LR, Guardino CM, Hahn-Holbrook J et al. (2015) · **Venue:** Annual review of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 515 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Postpartum depression (PPD) adversely affects the health and well being of many new mothers, their infants, and their families. A comprehensive understanding of biopsychosocial precursors to PPD is needed to solidify the current evidence base for best practices in translation. We conducted a systematic review of research published from 2000 through 2013 on biological and psychosocial factors associated with PPD and postpartum depressive symptoms. Two hundred fourteen publications based on 199 investigations of 151,651 women in the first postpartum year met inclusion criteria. The biological and psychosocial literatures are largely distinct, and few studies provide integrative analyses. The strongest PPD risk predictors among biological processes are hypothalamic-pituitary-adrenal dysregulation, inflammatory processes, and genetic vulnerabilities. Among psychosocial factors, the strongest predictors are severe life events, some forms of chronic strain, relationship quality, and support from partner and mother. Fully integrated biopsychosocial investigations with large samples are needed to advance our knowledge of PPD etiology.
```

### Paper 13/44 — `P-8F5774D118`
- **paper_id:** `P-8F5774D118`
- **Title:** Postpartum depression help-seeking barriers and maternal treatment preferences: a qualitative systematic review
- **Authors:** Dennis CL, Chung-Lee L (2006) · **Venue:** Birth (Berkeley, Calif.)
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `meta_analysis` | **Citations:** 553 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Despite the well-documented risk factors and health consequences of postpartum depression, it often remains undetected and untreated. No study has comprehensively examined postpartum depression help-seeking barriers, and very few studies have specifically examined the acceptability of postpartum depression treatment approaches. The objective of this study was to examine systematically the literature to identify postpartum depression help-seeking barriers and maternal treatment preferences. Methods Medline, CINAHL, and EMBASE databases were searched using specific key words, and published peer-reviewed articles from 1966 to 2005 were scanned for inclusion criteria. Results Of the 40 articles included in this qualitative systematic review, most studies focused on women's experiences of postpartum depression where help seeking emerged as a theme. A common help-seeking barrier was women's inability to disclose their feelings, which was often reinforced by family members and health professionals' reluctance to respond to the mothers' emotional and practical needs. The lack of knowledge about postpartum depression or the acceptance of myths was a significant help-seeking barrier and rendered mothers unable to recognize the symptoms of depression. Significant health service barriers were identified. Women preferred to have "talking therapies" with someone who was nonjudgmental rather than receive pharmacological interventions. Conclusions These results suggest that women did not proactively seek help, and the barriers involved both maternal and health professional factors. Common themes related to specific treatment preferences emerged from women of diverse cultural backgrounds. The clinical implications outlined in this review will assist health professionals in addressing these barriers and in developing preventive and treatment interventions that are in accord with maternal preferences.
```

### Paper 14/44 — `P-BCE838AA07`
- **paper_id:** `P-BCE838AA07`
- **Title:** Cross-cultural and social diversity of prevalence of postpartum depression and depressive symptoms
- **Authors:** Halbreich U, Karkun S (2006) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 454 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The prevalence of postpartum depression (PPD) is currently considered to be 10-15%. Most studies were performed with a brief unidimensional instruments (mostly the Edinburgh Postnatal Depression Scale-EPDS) with focus on depression and not on other symptoms and disorders. Most cited studies were conducted in Western economically developed countries. Methods We reviewed the literature on prevalence of postpartum depression and depressive symptoms in a wide range of countries. Results 143 studies were identified reporting prevalence in 40 countries. It is demonstrated that there is a wide range of reported prevalence of PPD ranging from almost 0% to almost 60%. In some countries like Singapore, Malta, Malaysia, Austria and Denmark there are very few reports of PPD or postpartum depressive symptoms, whereas in other countries (e.g. Brazil, Guyana, Costa Rica, Italy, Chile, South Africa, Taiwan and Korea) reported postpartum depressive symptoms are very prevalent. Conclusions We believe that the widely cited mean prevalence of PPD-10-15% is not representative of the actual global prevalence and magnitude of the problem, due to the wide range of reports. The variability in reported PPD might be due to cross-cultural variables, reporting style, differences in perception of mental health and its stigma, differences in socio-economic environments (e.g. poverty, levels of social support or its perception, nutrition, stress), and biological vulnerability factors. The elucidation of the underlying processes of this variability as well as the diversity of postpartum normal versus abnormal expressions of symptoms may contribute to better understanding of the diversified ante, peri- and postpartum phenomena.
```

### Paper 15/44 — `P-E886636285`
- **paper_id:** `P-E886636285`
- **Title:** Predictors of postpartum depression: an update
- **Authors:** Beck CT (2001) · **Venue:** Nursing research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 1146 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Approximately 13% of women experience postpartum depression. Early recognition is one of the most difficult challenges with this mood disorder because of how covertly it is suffered. Objectives The purpose of this meta-analysis was to update the findings of an earlier meta-analysis of postpartum depression predictors that had synthesized the results of studies conducted mostly in the 1980s. Method A meta-analysis of 84 studies published in the decade of the 1990s was conducted to determine the magnitude of the relationships between postpartum depression and various risk factors. Using the software system Advanced Basic Meta-Analysis, effect sizes were calculated three ways: unweighted, weighted by sample size, and weighted by quality index score. Results Thirteen significant predictors of postpartum depression were revealed. Ten of the 13 risk factors had moderate effect sizes while three predictors had small effect sizes. The mean effect size indicator ranges for each risk factor were as follows: prenatal depression (.44 to .46), self esteem (.45 to. 47), childcare stress (.45 to .46), prenatal anxiety (.41 to .45), life stress (.38 to .40), social support (.36 to .41), marital relationship (.38 to .39), history of previous depression (.38 to .39), infant temperament (.33 to .34), maternity blues (.25 to .31), marital status (.21 to .35), socioeconomic status (.19 to .22), and unplanned/unwanted pregnancy (.14 to .17). Conclusions Results confirmed findings of an earlier meta-analysis and in addition revealed four new predictors of postpartum depression: self-esteem, marital status, socioeconomic status, and unplanned/unwanted pregnancy.
```

### Paper 16/44 — `P-B043022552`
- **paper_id:** `P-B043022552`
- **Title:** Risk of Depression in the Adolescent and Adult Offspring of Mothers With Perinatal Depression: A Systematic Review and Meta-analysis
- **Authors:** Tirumalaraju V, Suchting R, Evans J, Goetzl L et al. (2020) · **Venue:** JAMA network open
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 85 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance Maternal depression during pregnancy is associated with emotional and behavioral difficulties of offspring during childhood that can increase the risk of depression in adolescence and adulthood. Objective To investigate the association between perinatal maternal depression and an increased long-term risk of depression in their adolescent and adult offspring. Data sources A systematic search of the electronic databases of PubMed and PsycINFO was conducted from May 2019 to June 2019. Study selection A total of 6309 articles were identified, of which 88 articles were extracted for full-text review by 2 reviewers. Only articles reporting data from prospective longitudinal studies that assessed maternal depression during antenatal and/or postnatal periods and resulting offspring 12 years or older with measures of established psychometric properties were included. Exclusion criteria consisted of all other study designs, mothers with other medical and psychiatric comorbidities, and offspring younger than 12 years. Data extraction and synthesis Data were extracted by 2 independent reviewers, and discrepancies were mediated by an expert third reviewer. Meta-analysis was performed using Bayesian statistical inference and reported using Meta-analysis of Observational Studies in Epidemiology (MOOSE) guideline. The association of depression timing with the sex of offspring was explored using metaregression. Main outcomes and measures Offspring depression was evaluated using standardized depression scales or clinical interviews. Results Six studies with a total of 15 584 mother-child dyads were included in the meta-analysis, which found the offspring of mothers who experienced perinatal depression to have increased odds of depression (odds ratio [OR], 1.70; 95% credible interval [CrI], 1.60-2.65; posterior probability [PP] [OR >1], 98.6%). Although metaregression found no evidence for an overall association between perinatal depression timing and offspring depression (antenatal vs postnatal, PP [OR >1] = 53.8%), subgroup analyses showed slightly higher pooled odds for the antenatal studies (OR, 1.78; 95% CrI, 0.93-3.33; PP [OR >1] = 96.2%) than for the postnatal studies (OR, 1.66; 95% CrI, 0.65-3.84; PP [OR >1] = 88.0%). Female adolescent offspring recorded higher rates of depression in metaregression analyses, such that a 1% increase in the percentage of female (relative to male) offspring was associated with a 6% increase in the odds of offspring depression (OR, 1.06; 95% CrI, 0.99-1.14; τ2 = 0.31). Conclusions and relevance In this study, maternal perinatal depression, especially antenatal depression, was associated with the risk of depression in adolescence and adulthood. More research into the mechanisms of depression risk transmission and assessments of postinterventional risk reduction could aid in the development of future strategies to tackle depressive disorders in pregnancy.
```

### Paper 17/44 — `P-4660827DDD`
- **paper_id:** `P-4660827DDD`
- **Title:** Consequences of maternal postpartum depression: A systematic review of maternal and infant outcomes
- **Authors:** Slomian J, Honvo G, Emonts P, Reginster JY et al. (2019) · **Venue:** Women's health (London, England)
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 1003 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction The postpartum period represents the time of risk for the emergence of maternal postpartum depression. There are no systematic reviews of the overall maternal outcomes of maternal postpartum depression. The aim of this study was to evaluate both the infant and the maternal consequences of untreated maternal postpartum depression. Methods We searched for studies published between 1 January 2005 and 17 August 2016, using the following databases: MEDLINE via Ovid, PsycINFO, and the Cochrane Pregnancy and Childbirth Group trials registry. Results A total of 122 studies (out of 3712 references retrieved from bibliographic databases) were included in this systematic review. The results of the studies were synthetized into three categories: (a) the maternal consequences of postpartum depression, including physical health, psychological health, relationship, and risky behaviors; (b) the infant consequences of postpartum depression, including anthropometry, physical health, sleep, and motor, cognitive, language, emotional, social, and behavioral development; and (c) mother-child interactions, including bonding, breastfeeding, and the maternal role. Discussion The results suggest that postpartum depression creates an environment that is not conducive to the personal development of mothers or the optimal development of a child. It therefore seems important to detect and treat depression during the postnatal period as early as possible to avoid harmful consequences.
```

### Paper 18/44 — `P-2D1D3C232B`
- **paper_id:** `P-2D1D3C232B`
- **Title:** Pathophysiological mechanisms implicated in postpartum depression
- **Authors:** Payne JL, Maguire J (2019) · **Venue:** Frontiers in neuroendocrinology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 292 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This review aims to summarize the diverse proposed pathophysiological mechanisms contributing to postpartum depression, highlighting both clinical and basic science research findings. The risk factors for developing postpartum depression are discussed, which may provide insight into potential neurobiological underpinnings. The evidence supporting a role for neuroendocrine changes, neuroinflammation, neurotransmitter alterations, circuit dysfunction, and the involvement of genetics and epigenetics in the pathophysiology of postpartum depression are discussed. This review integrates clinical and preclinical findings and highlights the diversity in the patient population, in which numerous pathophysiological changes may contribute to this disorder. Finally, we attempt to integrate these findings to understand how diverse neurobiological changes may contribute to a common pathological phenotype. This review is meant to serve as a comprehensive resource reviewing the proposed pathophysiological mechanisms underlying postpartum depression.
```

### Paper 19/44 — `P-D26F9497D3`
- **paper_id:** `P-D26F9497D3`
- **Title:** Mothers' and fathers' lived experiences of postpartum depression and parental stress after childbirth: a qualitative study
- **Authors:** Johansson M, Benderix Y, Svensson I (2020) · **Venue:** International journal of qualitative studies on health and well-being
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `philosophy_epistemology` | **Design Hint:** `qualitative` | **Citations:** 88 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose : The study aims are to explore the lived experiences of mothers and fathers of postpartum depression and parental stress after childbirth. Methods : Qualitative interviews conducted, and analysed from an interpretative phenomenological analysis (IPA) perspective. Results : Both mothers and fathers described experiences of inadequacy, although fathers described external requirements, and mothers described internal requirements as the most stressful. Experiences of problems during pregnancy or a traumatic delivery contributed to postpartum depression and anxiety in mothers and affected fathers' well-being. Thus, identifying postpartum depression with the Edinburgh Postnatal Depression Scale, mothers described varying experiences of child health care support. Postpartum depression seemed to affect the spouses' relationships, and both mothers and fathers experienced loneliness and spouse relationship problems. Experiences of emotional problems and troubled upbringing in the parents' family of origin may contribute to vulnerability from previous trauma and to long-term depressive symptoms for mothers. Conclusions : The findings of this study demonstrate the significant impact of postpartum depression and parental stress has in parents' everyday lives and on the spouse relationship. These results support a change from an individual parental focus to couples' transition to parenthood in child health care.
```

### Paper 20/44 — `P-51C5A00BAD`
- **paper_id:** `P-51C5A00BAD`
- **Title:** A systematic review and meta-regression of the prevalence and incidence of perinatal depression
- **Authors:** Woody CA, Ferrari AJ, Siskind DJ, Whiteford HA et al. (2017) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 1105 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Major Depressive Disorder (MDD) is a leading cause of the disease burden for women of childbearing age, but the burden of MDD attributable to perinatal depression is not yet known. There has been little effort to date to systematically review available literature and produce global estimates of prevalence and incidence of perinatal depression. Enhanced understanding will help to guide resource allocation for screening and treatment. Methods A systematic literature review using the databases PsycINFO and PubMed returned 140 usable prevalence estimates from 96 studies. A random-effects meta-regression was performed to determine sources of heterogeneity in prevalence estimates between studies and to guide a subsequent random-effects meta-analysis. Results The meta-regression explained 31.1% of the variance in prevalence reported between studies. Adjusting for the effects of all other variables in the model, prevalence derived using symptom scales was significantly higher than prevalence derived using diagnostic instruments (odds ratio [OR] 1.6, 95% confidence interval [CI] 1.3-2.0). Additionally, prevalence was significantly higher in women from low and middle income countries compared to women from high income countries (OR 1.8, 95% CI 1.4-2.2). The overall pooled prevalence was 11.9% of women during the perinatal period (95% CI 11.4-12.5). There were insufficient data to calculate pooled incidence. Limitations Studies in low income countries were especially scarce in this review, demonstrating a need for more epidemiological research in those regions. Conclusions Perinatal depression appears to impose a higher burden on women in low- and middle-income countries. This review contributes significantly to the epidemiological literature on the disorder.
```

### Paper 21/44 — `P-1A747E1441`
- **paper_id:** `P-1A747E1441`
- **Title:** Perinatal depression--the fourth inflammatory morbidity of pregnancy?: Theory and literature review
- **Authors:** Osborne LM, Monk C (2013) · **Venue:** Psychoneuroendocrinology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 206 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Perinatal depression is one of the leading causes of maternal morbidity and mortality. The biological etiology of this disorder remains in question, despite considerable research into the contributions of hormonal imbalance, the role of monoamines, and dysregulation of the HPA axis. Because inflammation is known to be associated with major depression in men and non-perinatal women as well as with other important morbidities of pregnancy (such as preeclampsia, preterm birth, and gestational diabetes), and because these morbidities may correlate with perinatal depression, inflammation may be a common physiological pathway that can also help explain perinatal depression. In this paper, we review the theoretical background of inflammation in perinatal depression and then review the literature concerning immune and inflammatory factors in the etiology and course of perinatal depression. We close with recommendations for future studies in this still relatively unexplored area. Identification and understanding of a common pathophysiology between other pregnancy morbidities and perinatal depression would link physical and mental well-being, likely leading to better treatment and prevention.
```

### Paper 22/44 — `P-60F752B4E5`
- **paper_id:** `P-60F752B4E5`
- **Title:** Interventions to Prevent Perinatal Depression: Evidence Report and Systematic Review for the US Preventive Services Task Force
- **Authors:** O'Connor E, Senger CA, Henninger ML, Coppola E et al. (2019) · **Venue:** JAMA
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 257 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance Depression during pregnancy and the postpartum period is relatively common and can have adverse effects on both mother and child. Objective To systematically review benefits and harms of primary care-relevant interventions to prevent perinatal depression, a major or minor depressive episode during pregnancy or up to 1 year after childbirth, to inform the US Preventive Services Task Force. Data sources MEDLINE, PubMED (for publisher-supplied records only), PsycINFO, and the Cochrane Central Register of Controlled Trials; surveillance through December 5, 2018. Study selection Randomized clinical trials (RCTs) and nonrandomized controlled intervention studies of interventions (eg, behavior-based, antidepressants, dietary supplements) to prevent perinatal depression in general populations of pregnant and postpartum individuals or in those at increased risk of perinatal depression. Large cohort studies were considered for harms of antidepressant use only. Data extraction and synthesis Two investigators independently reviewed abstracts and full-text articles and quality rated included studies. Random-effects meta-analysis was used to estimate the benefits of the interventions. Main outcomes and measures Depression status; depression symptoms; maternal, infant, and child health outcomes. Results Fifty studies (N = 22 385) that met inclusion criteria were identified. Counseling interventions were the most widely studied interventions. Compared with controls, counseling interventions were associated with a lower likelihood of onset of perinatal depression (pooled risk ratio [RR], 0.61 [95% CI, 0.47-0.78]; 17 RCTs [n = 3094]; I2 = 39.0%). The absolute difference in the risk of perinatal depression ranged from 1.3% greater reduction in the control group to 31.8% greater reduction in the intervention group. Health system interventions showed a benefit in 3 studies (n = 5321) and had a pooled effect size similar to that of the counseling interventions, but the pooled effect was not statistically significant using a method appropriate for pooling a small number of studies (restricted maximum likelihood RR, 0.58 [95% CI, 0.22-1.53]; n = 4738; I2 = 66.3%; absolute risk reduction range, -3.1% to -13.1%). None of the behavior-based interventions reported on harms directly. A smaller percentage of participants prescribed sertraline had a depression recurrence compared with those prescribed placebo (7% vs 50%, P = .04) at 20 weeks postpartum in 1 very small RCT (n = 22 analyzed) but with an increased risk of adverse effects to the mother. Conclusions and relevance Counseling interventions can be effective in preventing perinatal depression, although most evidence was limited to women at increased risk for perinatal depression. A variety of other intervention approaches provided some evidence of effectiveness but lacked a robust evidence base and need further research.
```

### Paper 23/44 — `P-C1D94B6A87`
- **paper_id:** `P-C1D94B6A87`
- **Title:** How much does low socioeconomic status increase the risk of prenatal and postpartum depressive symptoms in first-time mothers?
- **Authors:** Goyal D, Gay C, Lee KA (2010) · **Venue:** Women's health issues : official publication of the Jacobs Institute of Women's Health
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `sociology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 285 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectiveTo examine socioeconomic status (SES) as a risk factor for depressive symptoms in late pregnancy and the early postpartum period. A secondary objective was to determine whether SES was a specific risk factor for elevated postpartum depressive symptoms beyond its contribution to prenatal depressive symptoms.DesignQuantitative, secondary analysis, repeated measures, descriptive design.SettingParticipants were recruited from paid childbirth classes serving upper middle class women and Medicaid-funded hospitals serving low-income clients in Northern California.ParticipantsA sample of 198 first time mothers was assessed for depressive symptoms in their third trimester of pregnancy and at one, two, and three months postpartum.Main Outcome MeasureDepressive symptoms were measured with the Center for Epidemiological Studies-Depression (CES-D) Scale.ResultsLow SES was associated with increased depressive symptoms in late pregnancy and at 2 and 3 months, but not at 1 month postpartum. Women with four SES risk factors (low monthly income, less than a college education, unmarried, unemployed) were 11 times more likely than women with no SES risk factors to have clinically elevated depression scores at 3 months postpartum, even after controlling for the level of prenatal depressive symptoms.ConclusionAlthough new mothers from all SES strata are at risk for postpartum depression, SES factors including low education, low income, being unmarried, and being unemployed increased the risk of developing postpartum depressive symptoms in this sample.

LITERATURE REVIEW:
The research evidence for a relationship between SES and depressive symptoms during the childbearing period is conflicting. Some studies suggest that low SES contributes to the development of PPD and that a higher SES is protective against PPD, while others report that low SES has very little influence on the development of PPD. A recent report compiled by the Center for Health Statistics (2008) estimated that 1 in 5 women would suffer from PPD in her lifetime, with the risk magnified in younger, less educated, low-income women, who were recipients of Medicaid. Income and occupational prestige were significant predictors of PPD in a logistic regression analysis to determine the specific role of social status in the development of PPD (Segre, O'Hara, Arndt & Stuart, 2007). Severity of depressive symptoms was assessed in a cross-sectional sample of 4,332 postpartum women at an average of 4.6 months postpartum. Twelve percent of the women screened positive for PPD, with a higher prevalence in unmarried, younger, multiparous women with low income and in those without a college education (Segre, et al., 2007).Mayberry and colleagues (2007) studied over 1300 primiparous and multiparous American women who had all delivered a healthy infant. Depressive symptoms were assessed at six-month intervals (0-6, months, 7-12 months, 13-18 months, and 19-24 months) and their results suggest that younger, unemployed, low-income, less educated, multiparous women were at an increased risk for developing PPD. Moreover, the severity and duration of depressive symptoms decreased as income levels rose. A second study conducted by Rich-Edward and colleagues (2006) assessed depressive symptoms mid pregnancy and again at 6 months postpartum in over 1600 women. Results suggested younger maternal age, lack of a partner, lower income, and financial hardship were factors associated with both prenatal and postpartum depressive symptoms. In a meta-analysis that included 84 studies and approximately 3000 participants Beck (2001) noted that SES and marital status were additional predictors of PPD that were not apparent in her earlier study (Beck, 1996).Several longitudinal studies have also reported associations between low SES and PPD. Beeghly and colleagues (2003) assessed depressive symptoms (CES-D) and socio-demographic risk profiles in 163 African American women at 2, 3, 6, 12, and 18 months postpartum. Among other results, single marital status and low-income status were significantly related to higher CES-D scores by women at all assessment periods. Seguin and colleagues (1999a) assessed
```

### Paper 24/44 — `P-3E160DB7B8`
- **paper_id:** `P-3E160DB7B8`
- **Title:** Risk Factors for Postpartum Depression: An Umbrella Review
- **Authors:** Hutchens BF, Kearney J (2020) · **Venue:** Journal of midwifery & women's health
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 255 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction A deeper understanding of risk factors for postpartum depression (PPD) is essential to better target prevention and screening. An umbrella review was conducted to summarize and synthesize previously published systematic reviews and meta-analyses. Methods Eight databases were searched in October of 2016, including PubMed, CINAHL, MEDLINE, PsycINFO, Embase, SCOPUS, PsycEXTRA, and Cochrane. Studies were included if they were reviews examining one or more risk factors for PPD and published between 1996 and 2016. The final sample included 21 articles, which varied in numerous ways, including the scope of risk factors explored and statistical methods. Results Because of methodological variations between reviews, standardized statistical aggregation was not possible. From this body of literature, 25 statistically significant risk factors emerged with 2 additional risk factors presenting inconclusive findings. The most common risk factors identified were high life stress, lack of social support, current or past abuse, prenatal depression, and marital or partner dissatisfaction. The 2 strongest risk factors for PPD were prenatal depression and current abuse. Discussion Because untreated PPD leaves women and their children vulnerable to numerous negative short-term and long-term outcomes, a better understanding of PPD risk factors serves to improve maternal and child outcomes by allowing health care providers to better anticipate the needs of affected women.
```

### Paper 25/44 — `P-EB7A9F6A12`
- **paper_id:** `P-EB7A9F6A12`
- **Title:** Antenatal risk factors for postpartum depression: a synthesis of recent literature
- **Authors:** Robertson E, Grace S, Wallington T, Stewart DE (2004) · **Venue:** General hospital psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 1177 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Postpartum nonpsychotic depression is the most common complication of childbearing, affecting approximately 10-15% of women and, as such, represents a considerable health problem affecting women and their families. This systematic review provides a synthesis of the recent literature pertaining to antenatal risk factors associated with developing this condition. Databases relating to the medical, psychological, and social science literature were searched using specific inclusion criteria and search terms, in order to identify studies examining antenatal risk factors for postpartum depression. Studies were identified and critically appraised in order to synthesize the current findings. The search resulted in the identification of two major meta-analyses conducted on over 14,000 subjects, as well as newer subsequent large-scale clinical studies. The results of these studies were then summarized in terms of effect sizes as defined by Cohen. The findings from the meta-analyses of over 14,000 subjects, and subsequent studies of nearly 10,000 additional subjects found that the following factors were the strongest predictors of postpartum depression: depression during pregnancy, anxiety during pregnancy, experiencing stressful life events during pregnancy or the early puerperium, low levels of social support, and a previous history of depression. Critical appraisal of the literature revealed a number of methodological and knowledge gaps that need to be addressed in future research. These include examining specific risk factors in women of lower socioeconomic status, risk factors pertaining to teenage mothers, and the use of appropriate instruments assessing postpartum depression for use within different cultural groups.
```

### Paper 26/44 — `P-690EF19CBA`
- **paper_id:** `P-690EF19CBA`
- **Title:** Perinatal mental health literacy: knowledge, attitudes, and help-seeking among perinatal women and the public - a systematic review
- **Authors:** Daehn D, Rudolf S, Pawils S, Renneberg B (2022) · **Venue:** BMC pregnancy and childbirth
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 76 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The perinatal period is a time of increased vulnerability to mental health problems, however, only a small proportion of women seek help. Poor mental health literacy (MHL) is a major barrier to seeking help for mental health problems. This study aimed to collect the existing evidence of MHL associated with perinatal mental health problems (PMHP) among perinatal women and the public. This review analysed which tools were used to assess perinatal MHL as well as the findings concerning individual components of perinatal MHL. Methods Four electronic databases (PubMed, PsycINFO, Web of Science, and CINAHL) were analysed from their inception until September 1, 2020. Not only quantitative studies reporting on components of MHL (knowledge, attitudes, and help-seeking), but also studies reporting overall levels of MHL relating to PMHP were taken into account. Two independent reviewers were involved in the screening and extraction process and data were analysed descriptively. Results Thirty-eight of the 13,676 retrieved articles satisfied the inclusion criteria. The majority of selected studies examined MHL related to PMHP in perinatal women (N = 28). The most frequently examined component of MHL in the selected data set was help-seeking. A lack of uniformity in assessing MHL components was found. The most common focus of these studies was postpartum depression. It was found that the ability to recognize PMHP and to identify relevant symptoms was lacking among both perinatal women and the public. Perinatal women had low intentions of seeking help for PMHP and preferred seeking help from informal sources while reporting a variety of structural and personal barriers to seeking help. Stigmatizing attitudes associated with PMHP were found among the public. Conclusions There is a need for educational campaigns and interventions to improve perinatal MHL in perinatal women and the public as a whole.
```

### Paper 27/44 — `P-16695F9E35`
- **paper_id:** `P-16695F9E35`
- **Title:** Association Between Maternal Perinatal Depression and Anxiety and Child and Adolescent Development: A Meta-analysis
- **Authors:** Rogers A, Obst S, Teague SJ, Rossen L et al. (2020) · **Venue:** JAMA pediatrics
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 523 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance There is widespread interest in associations between maternal perinatal depression and anxiety and offspring development; however, to date, there has been no systematic, meta-analytic review on the long-term developmental outcomes spanning infancy through adolescence. Objective To provide a comprehensive systematic review and meta-analysis of the extant literature on associations between maternal perinatal depression and anxiety and social-emotional, cognitive, language, motor, and adaptability outcomes in offspring during the first 18 years of life. Data sources Six databases were searched (CINAHL Complete, Cochrane Library, Embase, Informit, MEDLINE Complete, and PsycInfo) for all extant studies reporting associations between perinatal maternal mental health problems and offspring development to March 1, 2020. Study selection Studies were included if they were published in English; had a human sample, quantitative data, a longitudinal design, and measures of perinatal depression and/or anxiety and social-emotional, cognitive, language, motor, and/or adaptability development in offspring; and investigated an association between perinatal depression or anxiety and childhood development. Data extraction and synthesis Of 27 212 articles identified, 191 were eligible for meta-analysis. Data were extracted by multiple independent observers and pooled using a fixed- or a random-effects model. A series of meta-regressions were also conducted. Data were analyzed from January 1, 2019, to March 15, 2020. Main outcomes and measures Primary outcomes included social-emotional, cognitive, language, motor, and adaptability development in offspring during the first 18 years of life. Results After screening, 191 unique studies were eligible for meta-analysis, with a combined sample of 195 751 unique mother-child dyads. Maternal perinatal depression and anxiety were associated with poorer offspring social-emotional (antenatal period, r = 0.21 [95% CI, 0.16-0.27]; postnatal period, r = 0.24 [95% CI, 0.19-0.28]), cognitive (antenatal period, r = -0.12 [95% CI, -0.19 to -0.05]; postnatal period, r = -0.25 [95% CI, -0.39 to -0.09]), language (antenatal period, r = -0.11 [95% CI, -0.20 to 0.02]; postnatal period, r = -0.22 [95% CI, -0.40 to 0.03]), motor (antenatal period, r = -0.07 [95% CI, -0.18 to 0.03]; postnatal period, r = -0.07 [95% CI, -0.16 to 0.03]), and adaptive behavior (antenatal period, r = -0.26 [95% CI, -0.39 to -0.12]) development. Findings extended beyond infancy, into childhood and adolescence. Meta-regressions confirmed the robustness of the results. Conclusions and relevance Evidence suggests that perinatal depression and anxiety in mothers are adversely associated with offspring development and therefore are important targets for prevention and early intervention to support mothers transitioning into parenthood and the health and well-being of next-generation offspring.
```

### Paper 28/44 — `P-99CABADE88`
- **paper_id:** `P-99CABADE88`
- **Title:** Meta-Analyses of Genome-Wide Association Studies for Postpartum Depression
- **Authors:** Guintivano J, Byrne EM, Kiewa J, Yao S et al. (2023) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `genetics_gwas` | **Citations:** 74 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Postpartum depression (PPD) is a common subtype of major depressive disorder (MDD) that is more heritable, yet is understudied in psychiatric genetics. The authors conducted meta-analyses of genome-wide association studies (GWASs) to investigate the genetic architecture of PPD. Method Meta-analyses were conducted on 18 cohorts of European ancestry (17,339 PPD cases and 53,426 controls), one cohort of East Asian ancestry (975 cases and 3,780 controls), and one cohort of African ancestry (456 cases and 1,255 controls), totaling 18,770 PPD cases and 58,461 controls. Post-GWAS analyses included 1) single-nucleotide polymorphism (SNP)-based heritability ([Formula: see text]), 2) genetic correlations between PPD and other phenotypes, and 3) enrichment of the PPD GWAS findings in 27 human tissues and 265 cell types from the mouse central and peripheral nervous system. Results No SNP achieved genome-wide significance in the European or the trans-ancestry meta-analyses. The [Formula: see text] of PPD was 0.14 (SE=0.02). Significant genetic correlations were estimated for PPD with MDD, bipolar disorder, anxiety disorders, posttraumatic stress disorder, insomnia, age at menarche, and polycystic ovary syndrome. Cell-type enrichment analyses implicate inhibitory neurons in the thalamus and cholinergic neurons within septal nuclei of the hypothalamus, a pattern that differs from MDD. Conclusions While more samples are needed to reach genome-wide levels of significance, the results presented confirm PPD as a polygenic and heritable phenotype. There is also evidence that despite a high correlation with MDD, PPD may have unique genetic components. Cell enrichment results suggest GABAergic neurons, which converge on a common mechanism with the only medication approved by the U.S. Food and Drug Administration for PPD (brexanolone).
```

### Paper 29/44 — `P-53E3569925`
- **paper_id:** `P-53E3569925`
- **Title:** The lived experience of postpartum depression: a phenomenological study
- **Authors:** Beck CT (1992) · **Venue:** Nursing research
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 144 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The purpose of this phenomenological study was to describe the essential structure of the lived experience of postpartum depression. Seven mothers who had suffered from postpartum depression were interviewed regarding their subjective experiences. Data were analyzed using Colaizzi's (1978) method of phenomenology. Forty-five significant statements were extracted and clustered into 11 themes. These results were integrated into the essential structure of postpartum depression. Postpartum depression was a living nightmare filled with uncontrollable anxiety attacks, consuming guilt, and obsessive thinking. Mothers contemplated not only harming themselves but also their infants. The mothers were enveloped in loneliness and the quality of their lives was further compromised by a lack of emotions and all previous interests. Fear that their lives would never return to normal was all-encompassing.
```

### Paper 30/44 — `P-8405967270`
- **paper_id:** `P-8405967270`
- **Title:** Prevalence and incidence of postpartum depression among healthy mothers: A systematic review and meta-analysis
- **Authors:** Shorey S, Chee CYI, Ng ED, Chan YH et al. (2018) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 718 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This review aims to examine the prevalence and incidence of postpartum depression among healthy mothers without prior history of depression including postpartum depression and who gave birth to healthy full-term infants. A systematic search of ClinicalTrials.gov, CINAHL, EMBASE, PsycINFO, and PubMed was performed for English articles from the inception of the database to November 2017, as well as a manual search of the reference lists of the included articles, and an expert panel was consulted. Across 15,895 articles, 58 articles (N = 37,294 women) were included in the review. The incidence of postpartum depression was 12% [95% CI 0.04-0.20] while the overall prevalence of depression was 17% [95% CI 0.15-0.20] among healthy mothers without a prior history of depression. Prevalence was similar regardless of the type of diagnostic tool used; however, there were statistical differences in the prevalence between different geographical regions, with the Middle-East having the highest prevalence (26%, 95% CI 0.13-0.39) and Europe having the lowest (8%, 95% CI 0.05-0.11). There was no statistical difference in prevalence between different screening time points, but an increasing prevalence was observed beyond six months postpartum. Intervention studies often neglect healthy mothers. This review reports a similar prevalence rate of postpartum depression among mothers without history of depression when compared to mothers with history of depression. Thus, future studies should place equal emphasis on this neglected group of mothers so that targeted interventions and follow-ups can be introduced at appropriate time points.
```

### Paper 31/44 — `P-577F6C90AF`
- **paper_id:** `P-577F6C90AF`
- **Title:** S-ketamine as an adjuvant in patient-controlled intravenous analgesia for preventing postpartum depression: a randomized controlled trial
- **Authors:** Han Y, Li P, Miao M, Tao Y et al. (2022) · **Venue:** BMC anesthesiology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `rct` | **Citations:** 93 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Postpartum depression (PPD) is a common complication of cesarean section. S-ketamine given intravenously during surgery can help prevent PPD. However, whether S-ketamine in patient-controlled intravenous analgesia (PCIA) can reduce the incidence of PPD is unknown. This study assessed the effect of S-ketamine as an adjuvant in PCIA for preventing PPD in women undergoing cesarean delivery. Methods A total of 375 parturients scheduled to undergo cesarean section and then receive PCIA were recruited from a single center and were randomly assigned to control (C) group (sufentanil 2 μg/kg + tropisetron 10 mg) or S-ketamine (S) group (S-ketamine 0.5 mg/kg + sufentanil 2 μg/kg + tropisetron 10 mg). The primary outcome was the incidence of PPD measured by the Edinburgh postnatal depression scale (EPDS) after surgery. The secondary outcomes were EPDS scores, visual analog scale (VAS) scores, Ramsay sedation scale (RSS) scores, and the rate of adverse events, including headache, nausea, dizziness, drowsiness, and vomit. Results A total of 275 puerperal women were included in the study. The rate of depression in parturient on postoperative days 3, 14, 28 in the C group and S group were 17.6 and 8.2% (p Conclusions S-ketamine (0.01 mg/kg/h) as an adjuvant in PCIA significantly reduces the incidence of PPD within 14 days and relieves pain within 48 h after cesarean delivery, without increasing the rate of adverse reactions. Trial registration Registered in the Chinese Clinical Trial Registry ( ChiCTR2100050263 ) on August 24, 2021.
```

### Paper 32/44 — `P-6E54CBD9E0`
- **paper_id:** `P-6E54CBD9E0`
- **Title:** Prenatal Attachment and Perinatal Depression: A Systematic Review
- **Authors:** Rollè L, Giordano M, Santoniccolo F, Trombetta T (2020) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `critical_lived_heterodox` | **Design Hint:** `meta_analysis` | **Citations:** 94 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Pregnancy is a period of complex bio-psychological changes, during which the development of an attachment bond to the fetus takes on a central role. Depressive symptoms are common during this period. Both symptoms of depression and low levels of prenatal attachment are related to negative outcomes in caregivers and infants. Following the Preferred Reporting Items for Systematic Review and Meta-Analysis (PRISMA) statement, this systematic review analyzes and systematizes 41 studies concerning the association between prenatal attachment and perinatal depression. The majority of the studies reported a significant association between the two. Specifically, prenatal depressive symptoms were found to be negatively associated with prenatal attachment. Furthermore, lower levels of prenatal attachment were related to higher postnatal depressive symptoms, although fewer studies assessed this association. While these results were found across different populations, conflicting findings emerged, suggesting they should be interpreted with caution, particularly in male samples and in non-normative pregnancies (e.g., high-risk pregnancies, medically assisted pregnancies, and pregnancies with previous perinatal losses). These results are clinically important for the perinatal screening process and for implementing preventive and treatment programs. However, future studies are needed to further confirm and generalize these results.
```

### Paper 33/44 — `P-19D7D343AC`
- **paper_id:** `P-19D7D343AC`
- **Title:** Intimate partner violence against adult women and its association with major depressive disorder, depressive symptoms and postpartum depression: a systematic review and meta-analysis
- **Authors:** Beydoun HA, Beydoun MA, Kaufman JS, Lo B et al. (2012) · **Venue:** Social science & medicine (1982)
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with major depressive disorder)
- **Discipline Hint:** `sociology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 395 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
To date, few systematic reviews of observational studies have been conducted to comprehensively evaluate the co-morbidity of intimate partner violence (IPV) and specific depression outcomes in women. In this systematic review and meta-analysis, we summarize the extant literature and estimate the magnitude of the association between IPV and key depressive outcomes (elevated depressive symptoms, diagnosed major depressive disorder and postpartum depression). PubMed (January 1, 1980-December 31, 2010) searches of English-language observational studies were conducted. Most of the selected 37 studies had cross-sectional population-based designs, focused on elevated depressive symptoms and were conducted in the United States. Most studies suggested moderate or strong positive associations between IPV and depression. Our meta-analysis suggested two to three-fold increased risk of major depressive disorder and 1.5-2-fold increased risk of elevated depressive symptoms and postpartum depression among women exposed to intimate partner violence relative to non-exposed women. A sizable proportion (9%-28%) of major depressive disorder, elevated depressive symptoms, and postpartum depression can be attributed to lifetime exposure to IPV. In an effort to reduce the burden of depression, continued research is recommended for evaluating IPV preventive strategies.
```

### Paper 34/44 — `P-E39D51C2C6`
- **paper_id:** `P-E39D51C2C6`
- **Title:** Breastfeeding and depression: a systematic review of the literature
- **Authors:** Dias CC, Figueiredo B (2015) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 350 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Research has separately indicated associations between pregnancy depression and breastfeeding, breastfeeding and postpartum depression, and pregnancy and postpartum depression. This paper aimed to provide a systematic literature review on breastfeeding and depression, considering both pregnancy and postpartum depression. Methods An electronic search in three databases was performed using the keywords: "breast feeding", "bottle feeding", "depression", "pregnancy", and "postpartum". Two investigators independently evaluated the titles and abstracts in a first stage and the full-text in a second stage review. Papers not addressing the association among breastfeeding and pregnancy or postpartum depression, non-original research and research focused on the effect of anti-depressants were excluded. 48 studies were selected and included. Data were independently extracted. Results Pregnancy depression predicts a shorter breastfeeding duration, but not breastfeeding intention or initiation. Breastfeeding duration is associated with postpartum depression in almost all studies. Postpartum depression predicts and is predicted by breastfeeding cessation in several studies. Pregnancy and postpartum depression are associated with shorter breastfeeding duration. Breastfeeding may mediate the association between pregnancy and postpartum depression. Pregnancy depression predicts shorter breastfeeding duration and that may increase depressive symptoms during postpartum. Limitations The selected keywords may have led to the exclusion of relevant references. Conclusions Although strong empirical evidence regarding the associations among breastfeeding and pregnancy or postpartum depression was separately provided, further research, such as prospective studies, is needed to clarify the association among these three variables. Help for depressed pregnant women should be delivered to enhance both breastfeeding and postpartum psychological adjustment.
```

### Paper 35/44 — `P-05B5CBEC40`
- **paper_id:** `P-05B5CBEC40`
- **Title:** Risk factors for postpartum depression: An evidence-based systematic review of systematic reviews and meta-analyses
- **Authors:** Zhao XH, Zhang ZH (2020) · **Venue:** Asian journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `systematic_review` | **Citations:** 272 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose Postpartum depression (PPD) is the most common psychiatric condition after childbirth which not only effects the mother's health, but also might have impact on child's development and parenting behaviors. Because the etiology of PPD has not been fully cleared, the efforts towards identification of risk factors are crucial for both the children and mother's health. Method PubMed, EMBASE and PsycINFO databases were searched since inception until July 2019 to collect data about the risk factors of PPD and only systematic review and meta-analysis can be included. Result To identify the real risk factors, protective factors and controversial factors, nineteen parts of the interpretation were adopted. The risk factors are mainly concentrated in the following aspects: violence and abuse, immigration status, gestational diabetes, cesarean section, depressive history, vitamin D deficiency, obese and overweight, postpartum sleep disruption and poor postpartum sleep, lack of social support, traditional dietary pattern (Japanese, Indian, United Kingdom, and Brazilian dietary pattern), multiple births, preterm and low-birth-weight infants, postpartum anemia, negative birth experience. The controversial factors are serum level of cortisol, thyroid peroxidase autoantibodies status, acculturation, traditional confinement practices. Skin-to-skin care, higher concentrations of DHA in mothers' milk, greater seafood consumption, healthy dietary patterns, multivitamin supplementation, fish and PUFA intake, calcium, Vitamin D, zinc and possibly selenium are protective factors. Conclusion Thirteen risk factors were identified, but five factors still controversial due to the insufficient of the evidence. What's more, skin-to-skin care and some nutrition related factors are protective factors against PPD.
```

### Paper 36/44 — `P-AE71CB5993`
- **paper_id:** `P-AE71CB5993`
- **Title:** Postpartum Depression: Pathophysiology, Treatment, and Emerging Therapeutics
- **Authors:** Stewart DE, Vigod SN (2019) · **Venue:** Annual review of medicine
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `psychology_therapy` | **Design Hint:** `historical` | **Citations:** 319 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Postpartum depression (PPD) is common, disabling, and treatable. The strongest risk factor is a history of mood or anxiety disorder, especially having active symptoms during pregnancy. As PPD is one of the most common complications of childbirth, it is vital to identify best treatments for optimal maternal, infant, and family outcomes. New understanding of PPD pathophysiology and emerging therapeutics offer the potential for new ways to add to current medications, somatic treatments, and evidence-based psychotherapy. The benefits and potential harms of treatment, including during breastfeeding, are presented.
```

### Paper 37/44 — `P-9CD02134E7`
- **paper_id:** `P-9CD02134E7`
- **Title:** Prenatal depression and adverse birth outcomes: an updated systematic review
- **Authors:** Accortt EE, Cheadle AC, Dunkel Schetter C (2015) · **Venue:** Maternal and child health journal
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 250 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Complications related to preterm birth (PTB) and low birth weight (LBW) are leading causes of infant morbidity and mortality. Prenatal depression is a hypothesized psychosocial risk factor for both birth outcomes. The purpose of this systematic review was to examine evidence published between 1977 and 2013 on prenatal depression and risks of these primary adverse birth outcomes. A systematic search of the PUBMED and PsycINFO databases was conducted to identify studies testing the associations between prenatal depressive symptoms, or diagnoses of depression, and risk of PTB or LBW. We systematically selected 50 published reports on PTB and length of gestation, and 33 reports on LBW and BW. Results were reviewed by two independent reviewers and we evaluated the quality of the evidence with an established systematic review method, the Newcastle Ottawa Scale. We then undertook a narrative synthesis of the results following the Preferred Reporting Items for Systematic Reviews and Meta-Analyses guidelines. Less than a quarter of 50 published reports found that prenatal depression was significantly associated with PTB or gestational age. In contrast, slightly more than half of the 33 reports found that prenatal depression was associated with LBW or BW. When weighing methodological features, we determined that the effects of prenatal depression on LBW are more consistent than effects on length of gestation or PTB. Although the evidence may not be strong enough to support routine depression screening for risk of adverse outcomes, screening to enable detection and timely treatment to reduce risk of postpartum depression is warranted. Further rigorous research on prenatal depression and adverse birth outcomes is needed.

INTRODUCTION:
Preterm birth (PTB) is a global public health problem [1]. Approximately 15 million babies are born preterm each year world-wide, and the prevalence of PTB in the United States is approximately 13 %. Furthermore, approximately 8.2 % of infants in the U.S. in 2009 were born low birth weight (LBW), weighing less than 2,500 g [2]. The consequences include increased risk of mortality, health and developmental problems for infants and children, and emotional and economic costs for families [3]. Understanding the etiology and pathways to these two key adverse birth outcomes is of utmost importance [4]. Established risk factors for PTB include previous PTB, multiple gestation, chronic illnesses, smoking, infections, high or low pre-pregnancy weight, and early or advanced maternal age [5]. In the past three decades, research has also identified some psychosocial risk factors, particularly some forms of stress and prenatal anxiety [6]. However, the evidence is not yet definitive regarding whether prenatal depression is a clear risk factor for either PTB or LBW, which is the focus of this review.The prevalence of depression during the second and third trimesters has been documented to be twice that as in the general female population [7]. Andersson et al. [8] determined that major depression was present in approximately 3 % and minor depression in 7 % of 1,795 pregnant women, and the majority were found to be undiagnosed and untreated. The trajectory of prenatal depression in 357 pregnant women was characterized by a U-shaped curve decreasing from first trimester (22.1 %) to second trimester (18.9 %) and then increasing again in the third trimester (21.6 %) [9]. More recently, McDonald et al. [10] reported that prenatal depressive symptoms (using the EPDS ≥13 cutoff) were present in 12 % of 3,024 women in the All Our Babies cohort. Major depression is associated with considerable suffering, disability, and lost productivity, and has been ranked by the World Health Organization as the single most burdensome disease in the world in terms of total disability-adjusted life years [11]. Depression during pregnancy has been associated with poorer maternal health behavior [12] and an increased risk of postpartum depression [13].Authors of prior literature reviews have remarked on the “inconclusive and inconsistent” evidence regarding links between prenatal depression and adverse birth outcomes [14–20]. We suspe
```

### Paper 38/44 — `P-EFF2BAB717`
- **paper_id:** `P-EFF2BAB717`
- **Title:** New insights into perinatal depression: pathogenesis and treatment during pregnancy and postpartum
- **Authors:** Meltzer-Brody S (2011) · **Venue:** Dialogues in clinical neuroscience
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 158 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Maternal perinatal mental health has enormous consequences for the well-being of the mother, her baby, and the family. Although it is well documented that perinatal depression is both common and morbid, with a prevalence of 10% to 15% in the general population, there remain many critically important unanswered questions about the pathogenesis of perinatal depression and most effective treatment regimens. Current lines of evidence from both human and animal models implicate hormonal dysregulation, abnormalities in hypothalamic-pituitary-adrenal axis activity, and the contributions of genetics and epigenetics as playing key roles in the development of perinatal reproductive mood disorders. Investigations into both human and animal models of perinatal depression offer much promise for the future identification of the underlying pathophysiology and subsequent early identification and/or prevention and appropriate treatment for women at risk for postpartum depression. Lastly, although it is generally accepted that pregnancy is not protective with regard to new onset or relapse of depression, the way to best treat maternal depression during pregnancy and lactation remains hotly debated. Future research in this area will more clearly elucidate the underlying pathogenesis, the potential long-term impact of perinatal depression on the developing fetus, and how best to counsel pregnant women about the risks of untreated major depressive disorder versus the risks of psychopharmacologic treatment during pregnancy and lactation.
```

### Paper 39/44 — `P-0E1B5E8564`
- **paper_id:** `P-0E1B5E8564`
- **Title:** Perinatal depression: a systematic review of prevalence and incidence
- **Authors:** Gavin NI, Gaynes BN, Lohr KN, Meltzer-Brody S et al. (2005) · **Venue:** Obstetrics and gynecology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 2312 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective We systematically review evidence on the prevalence and incidence of perinatal depression and compare these rates with those of depression in women at non-childbearing times. Data sources We searched MEDLINE, CINAHL, PsycINFO, and Sociofile for English-language articles published from 1980 through March 2004, conducted hand searches of bibliographies, and consulted with experts. Methods of study selection We included cross-sectional, cohort, and case-control studies from developed countries that assessed women for depression during pregnancy or the first year postpartum with a structured clinical interview. Tabulation, integration, and results Of the 109 articles reviewed, 28 met our inclusion criteria. For major and minor depression (major depression alone), the combined point prevalence estimates from meta-analyses ranged from 6.5% to 12.9% (1.0-5.6%) at different trimesters of pregnancy and months in the first postpartum year. The combined period prevalence shows that as many as 19.2% (7.1%) of women have a depressive episode (major depressive episode) during the first 3 months postpartum; most of these episodes have onset following delivery. All estimates have wide 95% confidence intervals, showing significant uncertainty in their true levels. No conclusions could be made regarding the relative incidence of depression among pregnant and postpartum women compared with women at non-childbearing times. Conclusion To better delineate periods of peak prevalence and incidence for perinatal depression and identify high risk subpopulations, we need studies with larger and more representative samples.
```

### Paper 40/44 — `P-B54A9A4F72`
- **paper_id:** `P-B54A9A4F72`
- **Title:** Plasma oxytocin concentration during pregnancy is associated with development of postpartum depression
- **Authors:** Skrundz M, Bolten M, Nast I, Hellhammer DH et al. (2011) · **Venue:** Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Postpartum Depression)
- **Discipline Hint:** `psychopharmacology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 227 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Postpartum depression (PPD) affects up to 19% of all women after parturition. The non-apeptide oxytocin (OXT) is involved in adjustment to pregnancy, maternal behavior, and bonding. Our aim was to examine the possible association between plasma OXT during pregnancy and the development of PPD symptoms. A total of 74 healthy, pregnant women were included in this prospective study. During the third trimester of pregnancy and within 2 weeks after parturition, PPD symptoms were assessed using the Edinburgh Postnatal Depression Scale (EPDS). Blood samples for plasma OXT assessment were collected in the third trimester. Following the literature, participants with postpartum EPDS scores of 10 or more were regarded as being at risk for PPD development (rPPD group). In a logistic regression analysis, plasma OXT was included as a potential predictor for being at risk for PPD. Results were controlled for prepartal EPDS score, sociodemographic and birth-outcome variables. Plasma OXT concentration in mid-pregnancy significantly predicted PPD symptoms at 2 weeks postpartum. Compared with the no-risk-for-PPD group, the rPPD group was characterized by lower plasma OXT concentrations. To our knowledge, this is the first study to show an association between prepartal plasma OXT concentration and postpartal symptoms of PPD in humans. Assuming a causal relationship, enhancing OXT release during pregnancy could serve as a potential target in prepartum PPD prevention, and help to minimize adverse effects of PPD on the mother-child relationship.
```

### Paper 41/44 — `P-6DA6C780D8`
- **paper_id:** `P-6DA6C780D8`
- **Title:** Engagement in perinatal depression treatment: a qualitative study of barriers across and within racial/ethnic groups
- **Authors:** Iturralde E, Hsiao CA, Nkemere L, Kubo A et al. (2021) · **Venue:** BMC pregnancy and childbirth
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 72 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background To better understand previously observed racial/ethnic disparities in perinatal depression treatment rates we examined care engagement factors across and within race/ethnicity. Methods Obstetric patients and women's health clinician experts from a large healthcare system participated in this qualitative study. We conducted focus groups with 30 pregnant or postpartum women of Asian, Black, Latina, and White race/ethnicity with positive depression screens. Nine clinician experts in perinatal depression (obstetric, mental health, and primary care providers) were interviewed. A semi-structured format elicited treatment barriers, cultural factors, and helpful strategies. Discussion transcripts were coded using a general inductive approach with themes mapped to the Capability-Opportunity-Motivation-Behavior (COM-B) theoretical framework. Results Treatment barriers included social stigma, difficulties recognizing one's own depression, low understanding of treatment options, and lack of time for treatment. Distinct factors emerged for non-White women including culturally specific messages discouraging treatment, low social support, trauma history, and difficulty taking time off from work for treatment. Clinician factors included knowledge and skill handling perinatal depression, cultural competencies, and language barriers. Participants recommended better integration of mental health treatment with obstetric care, greater treatment convenience (e.g., telemedicine), and programmatic attention to cultural factors and social determinants of health. Conclusions Women from diverse backgrounds with perinatal depression encounter individual-level, social, and clinician-related barriers to treatment engagement, necessitating care strategies that reduce stigma, offer convenience, and attend to cultural and economic factors. Our findings suggest the importance of intervention and policy approaches effecting change at multiple levels to increase perinatal depression treatment engagement.
```

### Paper 42/44 — `P-E5F55F0BFC`
- **paper_id:** `P-E5F55F0BFC`
- **Title:** Effectiveness of psychological interventions in the treatment of perinatal depression: A systematic review of systematic reviews and meta-analyses
- **Authors:** Branquinho M, Rodriguez-Muñoz MF, Maia BR, Marques M et al. (2021) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 74 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Perinatal depression is a high prevalent mental health problem with serious consequences. Evidence about effective psychological interventions in treating perinatal depression has been increasing, but it lacks a comprehensive synthesis of findings. Methods A systematic review of systematic reviews and meta-analyses concerning the effectiveness of psychological interventions in treating perinatal depression (depression during pregnancy and the first 12 months postpartum) in adult women was conducted. The electronic databases MEDLINE (PubMed), PsycINFO, The Cochrane Library, Web of Science and Prospero were searched, on May 2020, using a combination of keywords. Data were independently extracted by two authors and a synthesis of the results was presented. Methodological quality was independently assessed by two authors, using AMSTAR-2. Results Seven systematic reviews were included and reported, overall, the effectiveness of psychological interventions in decreasing depressive symptoms in women in the perinatal period, both short and long-term. CBT was found to be the most effective intervention, regardless of the treatment format. Limitations Grey literature was not searched, and some studies may overlap among the included systematic reviews. These (the included reviews) were rated with low methodological quality, which weakens the evidence of the reported results. Conclusions CBT is currently the most evidence-based psychological intervention, provided in different delivery formats (individual, group, face-to-face or Internet-based). Further studies, including systematic reviews, with other types of psychological interventions (e.g., third-wave CBT) and with higher quality are needed.
```

### Paper 43/44 — `P-50FF049330`
- **paper_id:** `P-50FF049330`
- **Title:** Prevalence of Perinatal Depression in Low- and Middle-Income Countries: A Systematic Review and Meta-analysis
- **Authors:** Roddy Mitchell A, Gordon H, Lindquist A, Walker SP et al. (2023) · **Venue:** JAMA psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 266 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance Women who experience depression during or within a year of pregnancy are at increased risk of morbidity and mortality. Although those living in low- and middle-income countries are thought to be at increased risk of perinatal depression, the true prevalence remains unclear. Objective To determine the prevalence of depression among individuals living in low- and middle-income countries during pregnancy and up 1 year post partum. Data sources MEDLINE, Embase, PsycINFO, CINAHL, Web of Science, and the Cochrane Library were searched from database inception until April 15, 2021. Study selection Studies were included that reported the prevalence of depression using a validated method during pregnancy or up to 12 months post partum in countries defined by the World Bank as low, lower-middle, and upper-middle income. Data extraction and synthesis This study followed Preferred Reporting Items for Systematic Reviews and Meta-analyses (PRISMA) reporting guideline. Two reviewers independently assessed study eligibility, extracted data, and assessed studies for bias. Prevalence estimates were calculated using a random-effects meta-analysis model. Subgroup analyses were performed among women who were considered at increased risk of developing perinatal depression. Main outcomes and measures Point prevalence of perinatal depression was the main outcome measured as percentage point estimates with corresponding 95% CIs. Results The search identified 8106 studies, of which data were extracted from 589 eligible studies reporting outcomes of 616 708 women from 51 countries. The pooled prevalence of perinatal depression across all studies was 24.7% (95% CI, 23.7%-25.6%). The prevalence of perinatal depression varied slightly by country income status. The highest prevalence was found in lower-middle-income countries, with a pooled prevalence of 25.5% (95% CI, 23.8%-27.1%; 197 studies from 23 countries including 212 103 individuals). In upper-middle-income countries, the pooled prevalence was 24.7% (95% CI, 23.6%-25.9%; 344 studies from 21 countries including 364 103 individuals) and in low-income countries, the pooled prevalence was 20.7% (95% CI, 18.4%-23.0%; 50 studies from 7 countries including 40 502 individuals). The East Asia and the Pacific region had the lowest prevalence of perinatal depression at 21.4% (95% CI, 19.8%-23.1%) and was significantly increased in the Middle East and North Africa at 31.5% (95% CI, 26.9%-36.2%; between-group comparison: P Conclusions and relevance This meta-analysis found that depression was common in low- and middle-income countries, affecting 1 in 4 perinatal women. Accurate estimates of the prevalence of perinatal depression in low- and middle-income countries are essential in informing policy, allocating scarce resources, and directing further research to improve outcomes for women, infants, and families.
```

### Paper 44/44 — `P-E5BCAB584B`
- **paper_id:** `P-E5BCAB584B`
- **Title:** Allopregnanolone in postpartum depression: Role in pathophysiology and treatment
- **Authors:** Meltzer-Brody S, Kanes SJ (2020) · **Venue:** Neurobiology of stress
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Postpartum Depression (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 111 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Postpartum depression (PPD) is a unique subtype of major depressive disorder and a substantial contributor to maternal morbidity and mortality. In addition to affecting the mother, PPD can have short- and long-term consequences for the infant and partner. The precise etiology of PPD is unknown, but proposed mechanisms include altered regulation of stress response pathways, such as the hypothalamic-pituitary-adrenal axis, and dysfunctional gamma-aminobutyric acid (GABA) signaling, and functional linkages exist between these pathways. Current PPD pharmacotherapies are not directly related to these proposed pathophysiologies. In this review, we focus on the potential role of GABAergic signaling and the GABA A receptor positive allosteric modulator allopregnanolone in PPD. Data implicating GABAergic signaling and allopregnanolone in PPD are discussed in the context of the development of brexanolone injection, an intravenous formulation of allopregnanolone recently approved by the United States Food and Drug Administration for the treatment of adult women with PPD.
```
