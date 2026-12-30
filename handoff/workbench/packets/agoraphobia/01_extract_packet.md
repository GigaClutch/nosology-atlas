# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`agoraphobia`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/agoraphobia/01_extractions.json`
- **Papers in Packet:** 44 (including 11 scouted landmarks) across 13 disciplines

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

# TARGET DIAGNOSIS: Agoraphobia (`agoraphobia`)
- **Status:** `core_dsm_icd` | **Cluster:** `anxiety` | **Prevalence:** ~1.5% (12-mo) / ~2.5% lifetime
- **DSM-5-TR:** F40.00 | **ICD-11:** 6B02 | **HiTOP:** Internalizing (Fear)
- **Summary:** Marked fear or avoidance of situations where escape might be difficult or help unavailable; separated from Panic Disorder as an independent diagnosis in DSM-5.
- **Total Corpus Surveyed:** 296 works | **Core Packet:** 44 works across 13 disciplines
- **Relevance Mix:** background_conceptual: 2, comorbidity_interface: 20, core_primary: 22
- **Discipline Mix:** Clinical Psychology: 12, Cognitive Psychology & Science: 3, Critical Psychiatry: 1, Developmental Psychology: 1, Epidemiology: 6, Genetics & Genomics: 1, History of Psychiatry: 1, Lived Experience & Mad Studies: 2, Neuroscience: 3, Philosophy of Psychiatry: 1, Psychiatry & Clinical Medicine: 9, Psychopharmacology: 3, Sociology: 1

Write ONLY the valid JSON array to: `outputs/agoraphobia/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-108E719ED1`
- **paper_id:** `P-108E719ED1`
- **Title:** Constructing Panic: The Discourse of Agoraphobia
- **Authors:** Capps, Lisa, Ochs, Elinor (1995) · **Venue:** Harvard University Press
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A psychologist and a linguist analyse the storytelling of a woman who had not gone far from home in six years. They propose that the grammar and structure of panic narratives both describe agoraphobia and help lock the sufferer into it.
```

### Paper 2/44 — `P-DC5E636763`
- **paper_id:** `P-DC5E636763`
- **Title:** "...the world was getting smaller" : women, agoraphobia and bodily boundaries
- **Authors:** Davidson, Joyce (2000) · **Venue:** Area
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Uses individual and group interviews to explore how agoraphobic anxiety disturbs the lived boundaries of body and self. Contrasts the relative security of home with the disturbing space of the shopping mall.
```

### Paper 3/44 — `P-2BD4C1116B`
- **paper_id:** `P-2BD4C1116B`
- **Title:** Agoraphobia and Panic. Prospective-longitudinal relations suggest a rethinking of diagnostic concepts
- **Authors:** Hans‐Ulrich Wïttchen, Agnes Nocon, Katja Beesdo‐Baum, Daniel S. Pine et al. (2008) · **Venue:** Psychotherapy and Psychosomatics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 116 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Followed 3,021 community participants aged 14-24 at baseline. Most people with agoraphobia never had panic attacks, which challenges the idea that agoraphobia is merely a consequence of panic.
```

### Paper 4/44 — `P-80B9425FBA`
- **paper_id:** `P-80B9425FBA`
- **Title:** “The Sensation of Infinite Vastness”; Or, the Emergence of Agoraphobia in the Late 19th Century
- **Authors:** Felicity J. Callard (2006) · **Venue:** Environment and Planning D: Society and Space
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Starts from agoraphobia's emergence as a named disorder in 1871 and the difficulty physicians had in explaining its cause. Only the opening of the abstract was seen.
```

### Paper 5/44 — `P-5AEF638F79`
- **paper_id:** `P-5AEF638F79`
- **Title:** Narrating Social Order: Agoraphobia and the Politics of Classification
- **Authors:** Reuter, Shelley Z. (2007) · **Venue:** University of Toronto Press
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that psychiatric discussion of agoraphobia carries a normative account of society and social order. Analyses gender, race and class and the shift to DSM classification, and criticises medical neo-positivism for obscuring the social side of disease concepts. ISBN 9780802090881.
```

### Paper 6/44 — `P-A23C157FB4`
- **paper_id:** `P-A23C157FB4`
- **Title:** The politics of agoraphobia: On changes in emotional and relational management
- **Authors:** De Swaan A (1981) · **Venue:** Theory and Society
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Citation seen only (10:359-385, in Callard's reference list; the URL is the citing article), so findings are not summarised.
```

### Paper 7/44 — `P-5608169E9F`
- **paper_id:** `P-5608169E9F`
- **Title:** A reanalysis of agoraphobia
- **Authors:** Goldstein, Alan J., Chambless, Dianne L. (1978) · **Venue:** Behavior Therapy
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviews existing models and proposes a more complex behavioural one combining necessary and sufficient factors for its formation. Presents it as a framework for classifying agoraphobic-like symptoms.
```

### Paper 8/44 — `P-66ABF7D007`
- **paper_id:** `P-66ABF7D007`
- **Title:** Agoraphobia: A review of the diagnostic classificatory position and criteria
- **Authors:** Wittchen, Hans-Ulrich, Gloster, Andrew T., Beesdo-Baum, Katja, Fava, Giovanni A. et al. (2010) · **Venue:** Depression and Anxiety
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Concludes that agoraphobia should be an independent disorder with more specific criteria, not a residual form of panic disorder. Acknowledges that evidence from basic and clinical validation studies is incomplete and partly contradictory.
```

### Paper 9/44 — `P-EBE0ACE1B5`
- **paper_id:** `P-EBE0ACE1B5`
- **Title:** Anticipating agoraphobic situations: the neural correlates of panic disorder with agoraphobia
- **Authors:** Wittmann, A., Schlagenhauf, F., Guhn, A. (2014) · **Venue:** Psychological Medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `neuroimaging` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Compared 72 patients with panic disorder and agoraphobia with 72 controls. Patients showed stronger region-specific activation while anticipating agoraphobia-specific pictures. Author list truncated.
```

### Paper 10/44 — `P-5E4885DB3C`
- **paper_id:** `P-5E4885DB3C`
- **Title:** Effects of Cognitive Behavioral Therapy on Neural Processing of Agoraphobia-Specific Stimuli in Panic Disorder and Agoraphobia
- **Authors:** Wittmann, André, Schlagenhauf, Florian, Guhn, Anne, Lueken, Ulrike et al. (2018) · **Venue:** Psychotherapy and Psychosomatics
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside panic disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `neuroimaging` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Compared changes in brain activation in 51 patients and 51 controls scanned before and after treatment, during anticipation and viewing of agoraphobia-specific pictures. Detailed results were not seen.
```

### Paper 11/44 — `P-F99D757867`
- **paper_id:** `P-F99D757867`
- **Title:** An experimental investigation of the role of safety-seeking behaviours in the maintenance of panic disorder with agoraphobia
- **Authors:** Salkovskis (1999) · **Venue:** Behaviour Research and Therapy
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside panic disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Patients either stopped or maintained safety-seeking behaviours during exposure. Tests the hypothesis that such behaviours maintain anxiety by preventing disconfirmation of feared outcomes. Whether allocation was random was not seen.
```

### Paper 12/44 — `P-9ACA0F51E7`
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

### Paper 13/44 — `P-E29217960D`
- **paper_id:** `P-E29217960D`
- **Title:** Internet-delivered cognitive behavioral therapy for panic disorder with or without agoraphobia: a systematic review and meta-analysis
- **Authors:** Stech EP, Lim J, Upton EL, Newby JM (2020) · **Venue:** Cognitive behaviour therapy
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Agoraphobia (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 29 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The current systematic review and meta-analysis examined the efficacy and effectiveness of internet-delivered cognitive behavioral therapy (iCBT) on panic disorder and agoraphobia symptom severity. Twenty-seven studies were identified. Results from nine randomised controlled trials (RCTs) showed that iCBT outperformed waiting list and information controls for panic ( g = 1.22) and agoraphobia ( g = .91) symptoms, but the quality of RCTs varied and heterogeneity was high. Results from three RCTs suggested iCBT may have similar outcomes to face-to-face CBT in reducing panic and agoraphobia symptoms. Within-group effect sizes between baseline and post-treatment were large for panic ( n = 29, g = 1.16) and medium for agoraphobia symptom severity ( n = 18, g = .73). Subgroup analyses of within-group pre/post treatment effect sizes showed larger within-group effect sizes for efficacy studies ( n = 15) compared to effectiveness studies ( n = 14) for panic severity ( g = 1.38 vs. g = .98) but not agoraphobia severity. There was no impact of program length, inclusion or arousal reduction techniques, or degree of clinician support. Within-group effects of iCBT suggest the reduction in panic and agoraphobia symptom severity is maintained at 3-6 month follow-up ( n = 12).
```

### Paper 14/44 — `P-F260F41CF1`
- **paper_id:** `P-F260F41CF1`
- **Title:** Comparative efficacy and acceptability of psychotherapies for panic disorder with or without agoraphobia: systematic review and network meta-analysis of randomised controlled trials
- **Authors:** Papola D, Ostuzzi G, Tedeschi F, Gastaldon C et al. (2022) · **Venue:** The British journal of psychiatry : the journal of mental science
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Agoraphobia (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `epidemiology_public_health` | **Design Hint:** `meta_analysis` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Psychotherapies are the treatment of choice for panic disorder, but which should be considered as first-line treatment is yet to be substantiated by evidence. Aims To examine the most effective and accepted psychotherapy for the acute phase of panic disorder with or without agoraphobia via a network meta-analysis. Method We conducted a systematic review and network meta-analysis of randomised controlled trials (RCTs) to examine the most effective and accepted psychotherapy for the acute phase of panic disorder. We searched MEDLINE, Embase, PsycInfo and CENTRAL, from inception to 1 Jan 2021 for RCTs. Cochrane and PRISMA guidelines were used. Pairwise and network meta-analyses were conducted using a random-effects model. Confidence in the evidence was assessed using Confidence in Network Meta-Analysis (CINeMA). The protocol was published in a peer-reviewed journal and in PROSPERO (CRD42020206258). Results We included 136 RCTs in the systematic review. Taking into consideration efficacy (7352 participants), acceptability (6862 participants) and the CINeMA confidence in evidence appraisal, the best interventions in comparison with treatment as usual (TAU) were cognitive-behavioural therapy (CBT) (for efficacy: standardised mean differences s.m.d. = -0.67, 95% CI -0.95 to -0.39; CINeMA: moderate; for acceptability: relative risk RR = 1.21, 95% CI -0.94 to 1.56; CINeMA: moderate) and short-term psychodynamic therapy (for efficacy: s.m.d. = -0.61, 95% CI -1.15 to -0.07; CINeMA: low; for acceptability: RR = 0.92, 95% CI 0.54-1.54; CINeMA: moderate). After removing RCTs at high risk of bias only CBT remained more efficacious than TAU. Conclusions CBT and short-term psychodynamic therapy are reasonable first-line choices. Studies with high risk of bias tend to inflate the overall efficacy of treatments. Results from this systematic review and network meta-analysis should inform clinicians and guidelines.
```

### Paper 15/44 — `P-08CCEB242D`
- **paper_id:** `P-08CCEB242D`
- **Title:** Panic disorder in emergency department chest pain patients: prevalence, comorbidity, suicidal ideation, and physician recognition
- **Authors:** Fleet RP, Dupuis G, Marchand A, Burelle D et al. (1996) · **Venue:** The American journal of medicine
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (panic disorder) with secondary mention)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 148 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose To establish the prevalence of panic disorder in emergency department (ED) chest pain patients; compare psychological distress and recent suicidal ideation in panic and non-panic disorder patients; assess psychiatric and cardiac comorbidity; and examine physician recognition of this disorder. Design Cross-sectional survey (for psychiatric data). Prospective evaluation of patient discharge diagnoses and physician recognition of panic disorder. Setting The ambulatory ED of a major teaching hospital specializing in cardiac care located in Montreal, Canada. Subjects Four hundred and forty-one consenting, consecutive patients consulting the ED with a chief complaint of chest pain. Primary outcome measure Psychiatric diagnoses (AXIS I). Psychological and pain test scores, discharge diagnoses, and cardiac history. Results Approximately 25% (108/441) of chest pain patients met DSM-III-R criteria for panic disorder. Panic disorder patients displayed significantly higher panic-agoraphobia, anxiety, depression, and pain scores than non-panic disorder patients (P Conclusions Panic disorder is a significantly distressful condition highly prevalent in ED chest pain patients that is rarely recognized by physicians. Nonrecognition may lead to mismanagement of a significant group of distressed patients with or without coronary artery disease.
```

### Paper 16/44 — `P-22F265B98B`
- **paper_id:** `P-22F265B98B`
- **Title:** Lower Functional Connectivity in Vestibular-Limbic Networks in Individuals With Subclinical Agoraphobia
- **Authors:** Indovina I, Conti A, Lacquaniti F, Staab JP et al. (2019) · **Venue:** Frontiers in neurology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: Agoraphobia was described in 1871 as a condition of fear-related alterations in spatial orientation and locomotor control triggered by places or situations that might cause a patient to panic and feel trapped. In contemporary nosology, however, this original concept of agoraphobia was split into two diagnostic entities, i.e., the modern anxiety disorder of agoraphobia, consisting solely of phobic/avoidant symptoms in public spaces, and the recently defined vestibular disorder of persistent postural perceptual dizziness (PPPD), characterized by dizziness, and unsteadiness exacerbated by visual motion stimuli. Previous neuroimaging studies found altered brain activity and connectivity in visual-vestibular networks of patients with PPPD vs. healthy controls. Neuroticism and introversion, which pre-dispose to both agoraphobia and PPPD, influenced brain responses to vestibular and visual motion stimuli in patients with PPPD. Similar neuroimaging studies have not been undertaken in patients with agoraphobia in its current definition. Given their shared history and pre-disposing factors, we sought to test the hypotheses that individuals with agoraphobic symptoms have alterations in visual-vestibular networks similar to those of patients with PPPD, and that these alterations are influenced by neuroticism and introversion. Methods: Drawing from the Human Connectome Project (HCP) database, we matched 52 participants with sub-clinical agoraphobia and 52 control subjects without agoraphobic symptoms on 19 demographic and psychological/psychiatric variables. We then employed a graph-theoretical framework to compare resting-state functional magnetic resonance images between groups and evaluated the interactive effects of neuroticism and introversion on the brain signatures of agoraphobia. Results: Individuals with subclinical agoraphobia had lower global clustering, efficiency and transitivity relative to controls. They also had lower connectivity metrics in two brain networks, one positioned to process incoming visual space-motion information, assess threat, and initiate/inhibit behavioral responses (visuospatial-emotional network) and one positioned to control and monitor locomotion (vestibular-navigational network). Introversion interacted with agoraphobic symptoms to lower the connectivity of the visuospatial-emotional network. This contrasted with previous findings describing neuroticism-associated higher connectivity in a narrower visual-spatial-frontal network in patients with PPPD. Conclusion: Functional connectivity was lower in two brain networks in subclinical agoraphobia as compared to healthy controls. These networks integrate visual vestibular and emotional response to guide movement in space.
```

### Paper 17/44 — `P-1293FC1AA3`
- **paper_id:** `P-1293FC1AA3`
- **Title:** Explaining the association between anxiety disorders and alcohol use disorder: A twin study
- **Authors:** Torvik FA, Rosenström TH, Gustavson K, Ystrom E et al. (2019) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (alcohol use disorder) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 34 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background It is unknown whether social anxiety disorder (SAD) has a unique association with alcohol use disorder (AUD) over and beyond that of other anxiety disorders, how the associations develop over time, and whether the associations are likely to be causal. Methods Diagnoses of AUD, SAD, generalized anxiety disorder, panic disorder, agoraphobia, and specific phobias were assessed twice using the Composite International Diagnostic Interview among 2,801 adult Norwegian twins. The data were analyzed using logistic regression analyses and multivariate biometric structural equation modeling. Results SAD had the strongest association with AUD, and SAD predicted AUD over and above the effect of other anxiety disorders. In addition, SAD was prospectively associated with AUD, whereas other anxiety disorders were not. AUD was associated with a slightly elevated risk of later anxiety disorders other than SAD. Biometric modeling favored a model where SAD influenced AUD compared to models where the relationship was reversed or due to correlated risk factors. Positive associations between AUD and other anxiety disorders were fully explained by shared genetic risk factors. Conclusions Unlike other anxiety disorders, SAD plausibly has a direct effect on AUD. Interventions aimed at prevention or treatment of SAD may have an additional beneficial effect of preventing AUD, whereas interventions aimed at other anxiety disorders are unlikely to have a similar sequential effect on AUD.
```

### Paper 18/44 — `P-958C18DFC8`
- **paper_id:** `P-958C18DFC8`
- **Title:** The epidemiology of panic attacks, panic disorder, and agoraphobia in the National Comorbidity Survey Replication
- **Authors:** Kessler RC, Chiu WT, Jin R, Ruscio AM et al. (2006) · **Venue:** Archives of general psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 461 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Context Only limited information exists about the epidemiology of DSM-IV panic attacks (PAs) and panic disorder (PD). Objective To present nationally representative data about the epidemiology of PAs and PD with or without agoraphobia (AG) on the basis of the US National Comorbidity Survey Replication findings. Design and setting Nationally representative face-to-face household survey conducted using the fully structured World Health Organization Composite International Diagnostic Interview. Participants English-speaking respondents (N=9282) 18 years or older. Main outcome measures Respondents who met DSM-IV lifetime criteria for PAs and PD with and without AG. Results Lifetime prevalence estimates are 22.7% for isolated panic without AG (PA only), 0.8% for PA with AG without PD (PA-AG), 3.7% for PD without AG (PD only), and 1.1% for PD with AG (PD-AG). Persistence, lifetime number of attacks, and number of years with attacks increase monotonically across these 4 subgroups. All 4 subgroups are significantly comorbid with other lifetime DSM-IV disorders, with the highest odds for PD-AG and the lowest for PA only. Scores on the Panic Disorder Severity Scale are also highest for PD-AG (86.3% moderate or severe) and lowest for PA only (6.7% moderate or severe). Agoraphobia is associated with substantial severity, impairment, and comorbidity. Lifetime treatment is high (from 96.1% for PD-AG to 61.1% for PA only), but 12-month treatment meeting published treatment guidelines is low (from 54.9% for PD-AG to 18.2% for PA only). Conclusion Although the major societal burden of panic is caused by PD and PA-AG, isolated PAs also have high prevalence and meaningful role impairment.
```

### Paper 19/44 — `P-A40D21A3CA`
- **paper_id:** `P-A40D21A3CA`
- **Title:** Drug treatment for panic disorder with or without agoraphobia: systematic review and network meta-analysis of randomised controlled trials
- **Authors:** Chawla N, Anothaisintawee T, Charoenrungrueangchai K, Thaipisuttikul P et al. (2022) · **Venue:** BMJ (Clinical research ed.)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Agoraphobia (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `philosophy_epistemology` | **Design Hint:** `meta_analysis` | **Citations:** 45 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractObjectiveTo identify drug classes and individual selective serotonin reuptake inhibitors (SSRIs) with high rates of remission and low risk of adverse events in the treatment of panic disorder with or without agoraphobia.DesignSystematic review and network meta-analysis.Data sourcesEmbase, Medline, and ClinicalTrials.gov from inception to 17 June 2021.Eligibility criteria for study selectionRandomised controlled trials that included adults aged ≥18 years with a diagnosis of panic disorder, compared drugs used to treat the panic disorder, and measured the outcomes of interest, including remissions, dropouts, and adverse events.MethodsRisk of bias in the included studies was assessed using the revised Cochrane risk of bias tool for randomised trials. Direct meta-analyses were performed using random effects models. A two stage network meta-analysis with surface under the cumulative ranking curve (SUCRA) was used to estimate the comparative efficacy of drug classes and individual SSRIs.Results87 studies including a total of 12 800 participants and 12 drug classes were eligible for inclusion. Almost all the studies (86/87) had some concern or were at high risk of bias. Network meta-analysis of remission with consistent results indicated that tricyclic antidepressants, benzodiazepines, monoamine oxidase inhibitors, SSRIs, and serotonin-noradrenaline reuptake inhibitors (SNRIs) were associated with significantly higher remission rates than placebo, with risk ratios of 1.39 (95% confidence interval 1.26 to 1.54), 1.47 (1.36 to 1.60), 1.30 (1.00 to 1.69), 1.38 (1.26 to 1.50), and 1.27 (1.12 to 1.45), respectively. SUCRAs identified benzodiazepines (84.5%, mean rank=2.4), tricyclic antidepressants (68.7%, 3.8), and SSRIs (66.4%, 4.0) as the top three best treatments for remission. However, tricyclic antidepressants, benzodiazepines, and SSRIs were also significantly associated with increased risk of adverse events compared with placebo, with risk ratios of 1.79 (1.47 to 2.19), 1.76 (1.50 to 2.06), and 1.19 (1.01 to 1.41), respectively. Consistency assumption of adverse events was upheld but could still be present on removal of studies with high percentages of women participants and those with agoraphobia. A SUCRA cluster ranking plot considering both remission and adverse events among all drug classes indicated that SSRIs were associated with high remission and low risk of adverse events. Among individual SSRIs, sertraline and escitalopram provided high remission with an acceptable risk of adverse events.ConclusionThe findings suggest that SSRIs provide high rates of remission with low risk of adverse events for the treatment of panic disorder. Among SSRIs, sertraline and escitalopram were associated with high remission and low risk of adverse events. The findings were, however, based on studies of moderate to very low certainty levels of evidence, mostly as a result of within study bias, inconsistency, and imprecision of the findings reported.Systematic review registrationPROSPERO CRD42020180638.

INTRODUCTION:
The lifetime prevalence of the common psychological problem known as panic disorder is between 1% and 5%.1 2 Panic disorder is characterised by recurrent and unexpected panic attacks associated with several comorbid psychiatric and non-psychiatric conditions2 such as anxiety, depression, and cardiovascular diseases3 4 and impairment of social, work, and family functioning.5 Agoraphobia is a strong fear or anxiety provoked by real or anticipated exposure to a wide range of situations and is often associated with panic disorder. Successive revisions of the Diagnostic and Statistical Manual of Mental Disorders (DSM-III, DSM-III-R, and DSM-IV) provide similar definitions of panic disorder, refined with each new edition; but in the fifth revision (DSM-5) panic disorder and agoraphobia have been defined individually.Several drug treatments are available for panic disorder, including tricyclic antidepressants, benzodiazepines, selective serotonin reuptake inhibitors (SSRIs), monoamine oxidase inhibitors, and serotonin-noradrenaline reuptake inhibitors (SNRIs).6 Findings from previous systematic reviews and direct m
```

### Paper 20/44 — `P-3C2641B06B`
- **paper_id:** `P-3C2641B06B`
- **Title:** Psychological therapies for panic disorder with or without agoraphobia in adults: a network meta-analysis
- **Authors:** Pompoli A, Furukawa TA, Imai H, Tajika A et al. (2016) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Agoraphobia (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `meta_analysis` | **Citations:** 64 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Panic disorder is characterised by the presence of recurrent unexpected panic attacks, discrete periods of fear or anxiety that have a rapid onset and include symptoms such as racing heart, chest pain, sweating and shaking. Panic disorder is common in the general population, with a lifetime prevalence of 1% to 4%. A previous Cochrane meta-analysis suggested that psychological therapy (either alone or combined with pharmacotherapy) can be chosen as a first-line treatment for panic disorder with or without agoraphobia. However, it is not yet clear whether certain psychological therapies can be considered superior to others. In order to answer this question, in this review we performed a network meta-analysis (NMA), in which we compared eight different forms of psychological therapy and three forms of a control condition. Objectives To assess the comparative efficacy and acceptability of different psychological therapies and different control conditions for panic disorder, with or without agoraphobia, in adults. Search methods We conducted the main searches in the CCDANCTR electronic databases (studies and references registers), all years to 16 March 2015. We conducted complementary searches in PubMed and trials registries. Supplementary searches included reference lists of included studies, citation indexes, personal communication to the authors of all included studies and grey literature searches in OpenSIGLE. We applied no restrictions on date, language or publication status. Selection criteria We included all relevant randomised controlled trials (RCTs) focusing on adults with a formal diagnosis of panic disorder with or without agoraphobia. We considered the following psychological therapies: psychoeducation (PE), supportive psychotherapy (SP), physiological therapies (PT), behaviour therapy (BT), cognitive therapy (CT), cognitive behaviour therapy (CBT), third-wave CBT (3W) and psychodynamic therapies (PD). We included both individual and group formats. Therapies had to be administered face-to-face. The comparator interventions considered for this review were: no treatment (NT), wait list (WL) and attention/psychological placebo (APP). For this review we considered four short-term (ST) outcomes (ST-remission, ST-response, ST-dropouts, ST-improvement on a continuous scale) and one long-term (LT) outcome (LT-remission/response). Data collection and analysis As a first step, we conducted a systematic search of all relevant papers according to the inclusion criteria. For each outcome, we then constructed a treatment network in order to clarify the extent to which each type of therapy and each comparison had been investigated in the available literature. Then, for each available comparison, we conducted a random-effects meta-analysis. Subsequently, we performed a network meta-analysis in order to synthesise the available direct evidence with indirect evidence, and to obtain an overall effect size estimate for each possible pair of therapies in the network. Finally, we calculated a probabilistic ranking of the different psychological therapies and control conditions for each outcome. Main results We identified 1432 references; after screening, we included 60 studies in the final qualitative analyses. Among these, 54 (including 3021 patients) were also included in the quantitative analyses. With respect to the analyses for the first of our primary outcomes, (short-term remission), the most studied of the included psychological therapies was CBT (32 studies), followed by BT (12 studies), PT (10 studies), CT (three studies), SP (three studies) and PD (two studies).The quality of the evidence for the entire network was found to be low for all outcomes. The quality of the evidence for CBT vs NT, CBT vs SP and CBT vs PD was low to very low, depending on the outcome. The majority of the included studies were at unclear risk of bias with regard to the randomisation process. We found almost half of the included studies to be at high risk of attrition bias and detection bias. We also found selective outcome reporting bias to be present and we strongly suspected publication bias. Finally, we found almost half of the included
```

### Paper 21/44 — `P-FCFE0CBDEE`
- **paper_id:** `P-FCFE0CBDEE`
- **Title:** Agoraphobia with panic attacks. Development, diagnostic stability, and course of illness
- **Authors:** Breier A, Charney DS, Heninger GR (1986) · **Venue:** Archives of general psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Agoraphobia (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 165 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A structured psychiatric interview was used to examine the symptom history of 55 patients meeting DSM-III criteria for agoraphobia with panic attacks and five patients meeting DSM-III criteria for panic disorder. Anticipatory anxiety and generalized anxiety occurred in over 80% of the patients, and these anxiety states together with panic attacks and phobic avoidances had courses that were chronic and unremitting. Major depression occurred in 70% of the patients and had an episodic course that differentiated it from the anxiety states. Other frequently reported disorders were childhood separation disorder (18%), alcoholism (17%), and obsessive compulsive disorder (17%). An initial nonspontaneous first panic attack and separation anxiety was associated with earlier onset and longer duration of agoraphobia and panic disorder. An inaccurate cognitive appraisal of the initial panic attack frequently led to the rapid development of subsequent agoraphobia. Caffeine consumption exacerbated anxiety in 54% of the patients and triggered panic attacks in 17%. Fifty-one percent of female agoraphobics experienced premenstrual exacerbation of anxiety symptoms.
```

### Paper 22/44 — `P-E0F52A9D61`
- **paper_id:** `P-E0F52A9D61`
- **Title:** Agoraphobia, simple phobia, and social phobia in the National Comorbidity Survey
- **Authors:** Magee WJ, Eaton WW, Wittchen HU, McGonagle KA et al. (1996) · **Venue:** Archives of general psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `epidemiological_cohort` | **Citations:** 459 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Data are presented on the general population prevalences, correlates, comorbidities, and impairments associated with DSM-III-R phobias. Methods Analysis is based on the National Comorbidity Survey. Phobias were assessed with a revised version of the Composite International Diagnostic Interview. Results Lifetime (and 30-day) prevalence estimates are 6.7% (and 2.3%) for agoraphobia, 11.3% (and 5.5%) for simple phobia, and 13.3% (and 4.5%) for social phobia. Increasing lifetime prevalences are found in recent cohorts. Earlier median ages at illness onset are found for simple (15 years of age) and social (16 years of age) phobias than for agoraphobia (29 years of age). Phobias are highly comorbid. Most comorbid simple and social phobias are temporally primary, while most comorbid agoraphobia is temporally secondary. Comorbid phobias are generally more severe than pure phobias. Despite evidence of role impairment in phobia, only a minority of individuals with phobia ever seek professional treatment. Conclusions Phobias are common, increasingly prevalent, often associated with serious role impairment, and usually go untreated. Focused research is needed to investigate barriers to help seeking.
```

### Paper 23/44 — `P-1D9CF3E596`
- **paper_id:** `P-1D9CF3E596`
- **Title:** Separating From the Mothership: A Coordinated Individual and Parent-Based Approach to Severe Agoraphobia in a Young Adult
- **Authors:** Raila HE, Julian M, Lebowitz ER, Silverman WK (2021) · **Venue:** Cognitive and behavioral practice
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Families are invested in an older adolescent gradually separating from the family to live independently as an adult, but for many families, adolescent psychopathology makes this transition difficult. Addressing such psychopathology is critical in preventing “failure to launch,” a breakdown in gaining age-appropriate independence from parents. This case study illustrates a promising approach directed at helping an 18-year-old female with agoraphobia and panic disorder who, upon intake, was at risk for long-lasting, prohibitive dependence on her parents. The clinical approach entails the convergence of two psychological treatments conducted in the same treatment center. One provider, working directly with the patient, delivered traditional cognitive-behavioral therapy (CBT) for anxiety. A second provider, working with the parents, delivered Supportive Parenting for Anxious Childhood Emotions (SPACE) a parent-based treatment focused on reducing family accommodation of the patient’s anxiety. Behavioral indices and self-report scores indicated clinically significant improvement following the combined intervention. Attention is drawn to the convergence of those treatments and the utility and special considerations in taking this kind of approach. Overall, the combined treatment may have been more successful than the sum of its parts at preventing failure to launch. This case study, the first to describe the integration of CBT and SPACE, can provide useful guidance for clinicians helping families of adult children to transition to independence.

CASE DESCRIPTION:
Treatment Setting and ContextAll treatment was conducted at an academic hospital outpatient clinic, specializing in the treatment of children and adolescents. The parents initiated contact, seeking treatment for their daughter due to concerns about the lack of independence of their daughter, who at that point had moved home following a couple of weeks trying to live in a college dormitory a few towns away. The CBT therapist was a female graduate student while the SPACE therapist was a female predoctoral intern; treatment fees were partially covered by insurance.Family DemographicsThe family was a White, middle-class family living in a house in a New England suburb. Both parents were middle-aged working professionals. In addition to the patient and her parents, the family included a second adult sibling who lived outside the home and would visit occasionally.Young Adult PatientThe patient was an 18-year-old female, presenting with agoraphobia and panic disorder. She reported symptom onset around age 15 and described fear of future panic attacks that greatly limited her ability to feel safe outside the home. She showed marked functional impairment; at intake, she had not driven alone for 4 months and had moved back home after a 1-month attempt to stay in her college dormitory. Even at home she was unable to stay alone without her parents. She intermittently refused to attend her college classes because she feared she “would not be able to escape” if she felt panicked, and she was more likely to attend class if her parents stayed near the classroom—something they often did. She was often self-critical (e.g., reporting feeling “stupid” or “silly”) for not being able to do the activities she used to do, and she identified regaining daily functioning as her top treatment target. She expressed passive suicidal ideation, which she indicated was heightened at those times when she thought about her recent functional decline.Her previous treatment history was limited. She had attended outpatient psychotherapy for 1 year at age 12 for obsessive-compulsive disorder (OCD) with partial success, and was treated briefly by another psychotherapist a few years later, though she had stopped treatment due to difficulty connecting with the therapist. She had been referred to a day treatment program but had never attended. She had never been prescribed medication for emotional difficulties.She also reported a history of nonsuicidal self-injury, specifically wrist cutting and burning since age 14, as well as OCD and bulimia since middle school. These were not the focus of individual s
```

### Paper 24/44 — `P-35F9283781`
- **paper_id:** `P-35F9283781`
- **Title:** Orexin in the anxiety spectrum: association of a HCRTR1 polymorphism with panic disorder/agoraphobia, CBT treatment response and fear-related intermediate phenotypes
- **Authors:** Gottschalk MG, Richter J, Ziegler C, Schiele MA et al. (2019) · **Venue:** Translational psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Agoraphobia (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Preclinical studies point to a pivotal role of the orexin 1 (OX 1 ) receptor in arousal and fear learning and therefore suggest the HCRTR1 gene as a prime candidate in panic disorder (PD) with/without agoraphobia (AG), PD/AG treatment response, and PD/AG-related intermediate phenotypes. Here, a multilevel approach was applied to test the non-synonymous HCRTR1 C/T Ile408Val gene variant (rs2271933) for association with PD/AG in two independent case-control samples (total n = 613 cases, 1839 healthy subjects), as an outcome predictor of a six-weeks exposure-based cognitive behavioral therapy (CBT) in PD/AG patients (n = 189), as well as with respect to agoraphobic cognitions (ACQ) (n = 483 patients, n = 2382 healthy subjects), fMRI alerting network activation in healthy subjects (n = 94), and a behavioral avoidance task in PD/AG pre- and post-CBT (n = 271). The HCRTR1 rs2271933 T allele was associated with PD/AG in both samples independently, and in their meta-analysis (p = 4.2 × 10 -7 ), particularly in the female subsample (p = 9.8 × 10 -9 ). T allele carriers displayed a significantly poorer CBT outcome (e.g., Hamilton anxiety rating scale: p = 7.5 × 10 -4 ). The T allele count was linked to higher ACQ sores in PD/AG and healthy subjects, decreased inferior frontal gyrus and increased locus coeruleus activation in the alerting network. Finally, the T allele count was associated with increased pre-CBT exposure avoidance and autonomic arousal as well as decreased post-CBT improvement. In sum, the present results provide converging evidence for an involvement of HCRTR1 gene variation in the etiology of PD/AG and PD/AG-related traits as well as treatment response to CBT, supporting future therapeutic approaches targeting the orexin-related arousal system.
```

### Paper 25/44 — `P-D5D4818681`
- **paper_id:** `P-D5D4818681`
- **Title:** A comparison of DSM-5 and DSM-IV agoraphobia in the World Mental Health Surveys
- **Authors:** Roest AM, de Vries YA, Lim CCW, Wittchen HU et al. (2019) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Agoraphobia (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The Diagnostic and Statistical Manual of Mental Disorders, version 5 (DSM-5) definition of agoraphobia (AG) as an independent diagnostic entity makes it timely to re-examine the epidemiology of AG. Study objective was to present representative data on the characteristics of individuals who meet DSM-IV criteria for AG (AG without a history of panic disorder [PD] and PD with AG) but not DSM-5 criteria, DSM-5 but not DSM-IV criteria, or both sets of criteria. Methods Population-based surveys from the World Mental Health Survey Initiative including adult respondents (n = 136,357) from 27 countries across the world. The Composite International Diagnostic Interview was used to assess AG and other disorders. Results Lifetime and 12-month prevalence estimates of DSM-5 AG (1.5% and 1.0%) were comparable to DSM-IV (1.4% and 0.9%). Of respondents meeting criteria in either system, 57.1% met criteria in both, while 24.2% met criteria for DSM-5 only and 18.8% for DSM-IV only. Severe role impairment due to AG was reported by a lower proportion of respondents who met criteria only for DSM-IV AG (30.4%) than those with both DSM-5 and DSM-IV AG (44.0%; χ 2 1 = 4.7; P = 0.031). The proportion of cases with any comorbidity was lower among respondents who met criteria only for DSM-IV AG (78.7%) than those who met both sets (92.9%; χ 2 1 = 14.5; P Conclusions This first large survey shows that, compared to the DSM-IV, the DSM-5 identifies a substantial group of new cases with AG, while the prevalence rate remains stable at 1.5%. Severity and comorbidity are higher in individuals meeting DSM-5 AG criteria compared with individuals meeting DSM-IV AG criteria only.
```

### Paper 26/44 — `P-3590811E80`
- **paper_id:** `P-3590811E80`
- **Title:** Major depression in patients with agoraphobia and panic disorder
- **Authors:** Breier A, Charney DS, Heninger GR (1984) · **Venue:** Archives of general psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 187 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A review of the life-time occurrence of major depression, the temporal relationship of major depression to episodes of panic and agoraphobic disorders, and the severity of anxiety and depressive symptoms were determined in 60 patients with agoraphobia or panic disorder. Forty-one (68%) of the patients had a past or current episode of major depression, and 35 (85%) of these patients had endogenous-type major depression. Twenty patients (33%) had an episode of primary major depression, and an average of three years separated the end of primary major depression and the first panic attack. Secondary major depression occurred in 28 patients. Patients with a history of major depression had a more severe anxiety disorder. These data support the view that in a subgroup of patients, episodes of depression and panic anxiety disorder may be manifestations of a common underlying pathogenic process.
```

### Paper 27/44 — `P-29815C20AB`
- **paper_id:** `P-29815C20AB`
- **Title:** Panic, agoraphobia, and vestibular dysfunction
- **Authors:** Jacob RG, Furman JM, Durrant JD, Turner SM (1996) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Agoraphobia)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 115 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Otoneurological abnormalities have been reported in panic disorder. The purpose of this investigation was to determine the prevalence of such findings in panic disorder with and without agoraphobia and to discern whether vestibular dysfunction was associated with specific symptoms. Method Clinical audiological and vestibular tests were administered to 30 patients with uncomplicated panic disorder (without agoraphobia or with only mild agoraphobia), 29 patients with panic disorder with moderate to severe agoraphobia, 27 patients with anxiety but no history of panic attacks, 13 patients with depressive disorders but no history of anxiety or panic attacks, and 45 normal comparison subjects. Evaluators were blind to subjects' diagnostic group. Quantitative measures of subjects' discomfort with space and motion and of the frequency of certain symptoms between and during panic attacks were obtained. Anxiety state levels were measured during the vestibular tests. Results Vestibular abnormalities were common in all the groups but most prevalent in the patients with panic disorder with moderate to severe agoraphobia. Vestibular dysfunction was associated with space and motion discomfort and with frequency of vestibular symptoms between, but not during, panic attacks. There were no major differences between the two panic groups in anxiety levels during vestibular testing. There were no significant differences between groups on the audiological component of the test battery. Exploratory data analysis indicated that the constellation of vestibular tests most specific for agoraphobia was one indicating compensated peripheral vestibular dysfunction. Conclusions Subclinical vestibular dysfunction, as identified by clinical tests, may contribute to the phenomenology of panic disorder, particularly to the development of agoraphobia in panic disorder patients.
```

### Paper 28/44 — `P-A8AC65FED2`
- **paper_id:** `P-A8AC65FED2`
- **Title:** Development and validation of measures of social phobia scrutiny fear and social interaction anxiety
- **Authors:** Mattick RP, Clarke JC (1998) · **Venue:** Behaviour research and therapy
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (social phobia) with secondary mention)
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 1824 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The development and validation of the Social Phobia Scale (SPS) and the Social Interaction Anxiety Scale (SIAS) two companion measures for assessing social phobia fears is described. The SPS assesses fear of being scrutinised during routine activities (eating, drinking, writing, etc.), while the SIAS assesses fear of more general social interaction, the scales corresponding to the DSM-III-R descriptions of Social Phobia--Circumscribed and Generalised types, respectively. Both scales were shown to possess high levels of internal consistency and test-retest reliability. They discriminated between social phobia, agoraphobia and simple phobia samples, and between social phobia and normal samples. The scales correlated well with established measures of social anxiety, but were found to have low or non-significant (partial) correlations with established measures of depression, state and trait anxiety, locus of control, and social desirability. The scales were found to change with treatment and to remain stable in the face of no-treatment. It appears that these scales are valid, useful, and easily scored measures for clinical and research applications, and that they represent an improvement over existing measures of social phobia.
```

### Paper 29/44 — `P-DCA8B0406D`
- **paper_id:** `P-DCA8B0406D`
- **Title:** The Unified Protocol for Transdiagnostic Treatment of Emotional Disorders Compared With Diagnosis-Specific Protocols for Anxiety Disorders: A Randomized Clinical Trial
- **Authors:** Barlow DH, Farchione TJ, Bullis JR, Gallagher MW et al. (2017) · **Venue:** JAMA psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Transdiagnostic / cross-disorder study covering multiple conditions)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `rct` | **Citations:** 501 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance Transdiagnostic interventions have been developed to address barriers to the dissemination of evidence-based psychological treatments, but only a few preliminary studies have compared these approaches with existing evidence-based psychological treatments. Objective To determine whether the Unified Protocol for Transdiagnostic Treatment of Emotional Disorders (UP) is at least as efficacious as single-disorder protocols (SDPs) in the treatment of anxiety disorders. Design, setting, and participants From June 23, 2011, to March 5, 2015, a total of 223 patients at an outpatient treatment center with a principal diagnosis of panic disorder with or without agoraphobia, generalized anxiety disorder, obsessive-compulsive disorder, or social anxiety disorder were randomly assigned by principal diagnosis to the UP, an SDP, or a waitlist control condition. Patients received up to 16 sessions of the UP or an SDP for 16 to 21 weeks. Outcomes were assessed at baseline, after treatment, and at 6-month follow-up. Analysis in this equivalence trial was based on intention to treat. Interventions The UP or SDPs. Main outcomes and measures Blinded evaluations of principal diagnosis clinical severity rating were used to evaluate an a priori hypothesis of equivalence between the UP and SDPs. Results Among the 223 patients (124 women and 99 men; mean [SD] age, 31.1 [11.0] years), 88 were randomized to receive the UP, 91 to receive an SDP, and 44 to the waitlist control condition. Patients were more likely to complete treatment with the UP than with SDPs (odds ratio, 3.11; 95% CI, 1.44-6.74). Both the UP (Cohen d, -0.93; 95% CI, -1.29 to -0.57) and SDPs (Cohen d, -1.08; 95% CI, -1.43 to -0.73) were superior to the waitlist control condition at acute outcome. Reductions in clinical severity rating from baseline to the end of treatment (β, 0.25; 95% CI, -0.26 to 0.75) and from baseline to the 6-month follow-up (β, 0.16; 95% CI, -0.39 to 0.70) indicated statistical equivalence between the UP and SDPs. Conclusions and relevance The UP produces symptom reduction equivalent to criterion standard evidence-based psychological treatments for anxiety disorders with less attrition. Thus, it may be possible to use 1 protocol instead of multiple SDPs to more efficiently treat the most commonly occurring anxiety and depressive disorders. Trial registration clinicaltrials.gov Identifier: NCT01243606.
```

### Paper 30/44 — `P-B3B1F2FC80`
- **paper_id:** `P-B3B1F2FC80`
- **Title:** Disorder-specific internet-based cognitive-behavioral therapy in treating panic disorder, comorbid symptoms and improving quality of life: A meta-analytic evaluation of randomized controlled trials
- **Authors:** Polak M, Tanzer NK, Bauernhofer K, Andersson G (2021) · **Venue:** Internet interventions
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (panic disorder) with secondary mention)
- **Discipline Hint:** `clinical_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `meta_analysis` | **Citations:** 13 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractCompared to conventional face-to-face psychological treatments, internet-based cognitive-behavioral therapy (iCBT) presents an innovative alternative that has been found to be effective in the treatment of anxiety disorders. The current study provides a meta-analysis investigating the efficacy of disorder-specific guided self-help (Gsh) iCBT compared to various active and inactive control conditions, with focus on adult panic disorder sufferers with or without agoraphobia (PD/A). Systematic literature search yielded 13 randomized controlled trials (RCTs) (N = 1214) that met the eligibility criteria for this study. We found no statistically significant differences between Gsh iCBT and various active CBT interventions in reducing PD/A symptoms at both post-test (g = 0.015, k = 10) and follow-up (g = 0.113, k = 6) levels. Also, comorbid anxiety and depression were reduced equivalently at post-test (g = 0.004, k = 6) and follow-up (g = 0.004, k = 6). Quality of life was equally improved at post-test (g = −0.100, k = 5) and follow-up (g = 0.074, k = 2). When compared to inactive controls, we found large effect sizes in PD/A (g = −0.892, k = 9) and comorbid anxiety and depression (g = −0.723, k = 9) symptoms, and moderate change in quality of life (g = −0.484, k = 3) at post-test. There was no difference between Guided self-help iCBT and Self-help iCBT in PD/A (g = −0.025, k = 3) and comorbid anxiety and depression (g = −0.025, k = 3) at post-test. Baseline severity, country of original research and adherence to the treatment in form of initial uptake were identified as statistically significant moderators of the iCBT treatment.Abbreviations: CBT, Cognitive-behavioral therapy; fCBT, Face-to-face cognitive-behavioral therapy; Gsh, Guided self-help; iCBT, Internet-based cognitive-behavioral therapy; PD, Panic disorder; PD/A, Panic disorder with or without agoraphobia; RCT, Randomized controlled trial; Sh, Self-helpKeywords: Comorbid symptoms, Guided self-help, Internet-based cognitive-behavioral therapy, Meta-analysis, Panic disorder with or without agoraphobia, Randomized controlled trials, Self-help

INTRODUCTION:
1.Introduction1.1.Panic disorderWith a lifetime prevalence of 2–5% (Bienvenu, 2006; Kessler et al., 2006; McEvoy et al., 2011; Slade et al., 2009; Taylor, 2000), panic disorder (PD) is one of the most prevalent anxiety disorders worldwide. It is characterized by recurrent and unexpected panic attacks, resistance to spontaneous remission and high comorbidity with other mental health disorders (APA, 2013, Baillie and Rapee, 2005, Goodwin and Gotlib, 2004, Goodwin and Hamilton, 2001, Goodwin et al., 2004, Mattis and Ollendick, 2001). PD is associated with great discomfort in professional and social life (Mitte, 2005; Tsao et al., 2005), which leads, as a result, to significant deterioration in general quality of life (Rangé et al., 2011).Kessler et al. (2006) report 45.0% comorbidity with other anxiety disorders, with highest comorbidity rates for specific phobia (21.0%) and social phobia (18.8%). Between 35 and 65% of individuals with panic disorder also meet criteria for agoraphobia, which is defined by intense fear and avoidance of situations where escaping or getting help may be difficult (APA, 2013; Wittchen et al., 2010).1.2.Cognitive-behavioral therapy for panic disorderCognitive-behavioral therapy (CBT) is considered as “gold standard” among psychological treatments for anxiety disorders, particularly for its comprehensive scientific evidence base and superiority over alternative therapies such as psychodynamic therapy (Tolin, 2010). In treating panic disorder, traditional delivery of CBT in a face-to-face setting proves CBT to be effective not only in reducing panic symptoms, but also in co-occurring conditions such as residual anxiety or depression and improvements in quality of life (Sánchez-Meca et al., 2010; Soares et al., 2013). In addition, various randomized controlled trials (RCTs) and meta-analyses have documented its positive long-term effects (DiMauro et al., 2013; Durham et al., 2005; Soares et al., 2013). Although there are various CBT treatment programs for PD, the common denominat
```

### Paper 31/44 — `P-89A26BBFCD`
- **paper_id:** `P-89A26BBFCD`
- **Title:** A systematic review and meta-analysis of the Unified Protocol as a transdiagnostic emotion regulation based intervention
- **Authors:** Sakiris N, Berle D (2019) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Transdiagnostic / cross-disorder study covering multiple conditions)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 207 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Recent advances in clinical practice emphasise transdiagnostic interventions as an effective alternative to single disorder approaches. This current systematic review and meta-analysis evaluated the treatment efficacy of the Unified Protocol for Transdiagnostic Treatment of Emotional Disorders (UP) across internalising disorders, as an emotion regulation (ER) based intervention program. Across 15 studies and 1244 participants, large effect size reductions were found across symptoms of anxiety, depression, generalised anxiety disorder, obsessive-compulsive disorder, panic disorder with/without agoraphobia, social anxiety disorder, and borderline personality disorder. In addition, there were moderate effect sizes indicating increased use of adaptive and decreased use of maladaptive ER strategies, highlighting the UP as an effective ER based intervention. Secondary treatment benefits in functional impairment and quality of life were also evident. Implications on future transdiagnostic ER based research are discussed.
```

### Paper 32/44 — `P-1535264B05`
- **paper_id:** `P-1535264B05`
- **Title:** Inflammation in Fear- and Anxiety-Based Disorders: PTSD, GAD, and Beyond
- **Authors:** Michopoulos V, Powers A, Gillespie CF, Ressler KJ et al. (2017) · **Venue:** Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (ptsd) with secondary mention)
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 600 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The study of inflammation in fear- and anxiety-based disorders has gained interest as growing literature indicates that pro-inflammatory markers can directly modulate affective behavior. Indeed, heightened concentrations of inflammatory signals, including cytokines and C-reactive protein, have been described in posttraumatic stress disorder (PTSD), generalized anxiety disorder (GAD), panic disorder (PD), and phobias (agoraphobia, social phobia, etc.). However, not all reports indicate a positive association between inflammation and fear- and anxiety-based symptoms, suggesting that other factors are important in future assessments of inflammation's role in the maintenance of these disorders (ie, sex, co-morbid conditions, types of trauma exposure, and behavioral sources of inflammation). The most parsimonious explanation of increased inflammation in PTSD, GAD, PD, and phobias is via the activation of the stress response and central and peripheral immune cells to release cytokines. Dysregulation of the stress axis in the face of increased sympathetic tone and decreased parasympathetic activity characteristic of anxiety disorders could further augment inflammation and contribute to increased symptoms by having direct effects on brain regions critical for the regulation of fear and anxiety (such as the prefrontal cortex, insula, amygdala, and hippocampus). Taken together, the available data suggest that targeting inflammation may serve as a potential therapeutic target for treating these fear- and anxiety-based disorders in the future. However, the field must continue to characterize the specific role pro-inflammatory signaling in the maintenance of these unique psychiatric conditions.
```

### Paper 33/44 — `P-B9D458586D`
- **paper_id:** `P-B9D458586D`
- **Title:** The impact of methodological and measurement factors on transdiagnostic associations with intolerance of uncertainty: A meta-analysis
- **Authors:** McEvoy PM, Hyett MP, Shihata S, Price JE et al. (2019) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Transdiagnostic / cross-disorder study covering multiple conditions)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 147 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Intolerance of uncertainty is a dispositional trait associated with a range of psychological disorders, but the influence of methodological factors on theses associations remains unknown. The first aim of this meta-analysis was to quantify the strengths of the association between IU and symptoms of generalised anxiety disorder, social anxiety disorder, panic disorder, agoraphobia, obsessive compulsive disorder, depression, and eating disorders. The second aim was to assess the influence of methodological factors on these relationships, including clinical (vs. non-clinical) status, age group, sex, IU measure, and symptom measure. We extracted 181 studies (N participants = 52,402) reporting 335 independent effect sizes (Pearson's r). Overall, there was a moderate association between IU and symptoms (r = 0.51, 95% CI = 0.50-0.52), although heterogeneity was high (I 2 = 83.50, p < .001). Some small but significant moderator effects emerged between and within disorders. Effect sizes were not impacted by sample size. The results indicate that IU has robust, moderate associations with a range of disorder symptoms, providing definitive evidence for the transdiagnostic nature of IU.
```

### Paper 34/44 — `P-0F7C0EB0AD`
- **paper_id:** `P-0F7C0EB0AD`
- **Title:** Inferiority or Even Superiority of Virtual Reality Exposure Therapy in Phobias?-A Systematic Review and Quantitative Meta-Analysis on Randomized Controlled Trials Specifically Comparing the Efficacy of Virtual Reality Exposure to Gold Standard <i>in vivo</i> Exposure in Agoraphobia, Specific Phobia, and Social Phobia
- **Authors:** Wechsler TF, Kümpers F, Mühlberger A (2019) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside specific phobia)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 140 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: Convincing evidence on Virtual Reality (VR) exposure for phobic anxiety disorders has been reported, however, the benchmark and golden standard for phobia treatment is in vivo exposure. For direct treatment comparisons, the control of confounding variables is essential. Therefore, the comparison of VR and in vivo exposure in studies applying an equivalent amount of exposure in both treatments is necessary. Methods: We conducted a systematic search of reports published until June 2019. Inclusion criteria covered the diagnosis of Specific Phobia, Social Phobia, or Agoraphobia, and a randomized-controlled design with an equivalent amount of exposure in VR and in vivo . We qualitatively reviewed participants' characteristics, materials, and the treatment procedures of all included studies. For quantitative synthesis, we calculated Hedges' g effect sizes for the treatment effects of VR exposure, in vivo exposure, and the comparison of VR to in vivo exposure in all studies and separately for studies on each diagnosis. Results: Nine studies ( n = 371) were included, four on Specific Phobia, three on Social Phobia, and two on Agoraphobia. VR and in vivo exposure both showed large, significant effect sizes. The comparison of VR to in vivo exposure revealed a small, but non-significant effect size favoring in vivo ( g = -0.20). Specifically, effect sizes for Specific Phobia ( g = -0.15) and Agoraphobia ( g = -0.01) were non-significant, only for Social Phobia we found a significant effect size favoring in vivo ( g = - 0.50 ). Except for Agoraphobia, effect sizes varied across studies from favoring VR to favoring in vivo exposure. Conclusions: We found no evidence that VR exposure is significantly less efficacious than in vivo exposure in Specific Phobia and Agoraphobia. The wide range of study specific effect sizes, especially in Social Phobia, indicates a high potential of VR, but also points to the need for a deeper investigation and empirical examination of relevant working mechanisms. In Social Phobia, a combination of VR exposure with cognitive interventions and the realization of virtual social interactions targeting central fears might be advantageous. Considering the advantages of VR exposure, its dissemination should be emphasized. Improvements in technology and procedures might even yield superior effects in the future.
```

### Paper 35/44 — `P-84B7394C6D`
- **paper_id:** `P-84B7394C6D`
- **Title:** A longitudinal study of personality traits, anxiety, and depressive disorders in young adults
- **Authors:** Prince EJ, Siegel DJ, Carroll CP, Sher KJ et al. (2021) · **Venue:** Anxiety, stress, and coping
- **Relevance (Agent 2.5):** `background_conceptual` (64.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 29 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Background.How personality traits and anxiety and depressive disorders relate longitudinally has implications for etiologic research and prevention. We sought to determine how neuroticism and extraversion relate to first-onset anxiety and depressive disorders in young adults.Design.An inception cohort of 489 university freshmen was followed for 6 years.Method.Participants self-reported personality traits using the Eysenck Personality Questionnaire, and anxiety and depressive disorders were assessed using the Diagnostic Interview Schedule.Results.Baseline neuroticism predicted first-onset panic disorder, agoraphobia, generalized anxiety disorder (GAD), and major depressive disorder (MDD), while introversion predicted first-onset agoraphobia. Participants who developed panic disorder, agoraphobia, GAD, or MDD had increases in neuroticism if the disorder was current at follow-up. These effects were moderate to large. Participants who developed MDD but were in remission by follow-up had a moderate increase in neuroticism.Conclusions.High neuroticism in young adulthood is either a true risk factor, or a marker of risk, for first-onset anxiety and depressive disorders, as is low extraversion for later agoraphobia. Results suggest large neuroticism “state” effects for panic disorder, agoraphobia, and MDD, and a moderate “scar” effect from MDD. Although many clinicians and researchers regard personality traits simply as “vulnerability” factors, longitudinal analyses suggest additional complexity.

INTRODUCTION:
Personality trait variation appears relevant to risk for anxiety and depressive disorders (Jeronimus et al., 2016). However, the onset of anxiety and depressive disorders also appears to alter personality traits temporarily (“state” effects) (Fanous et al., 2007; Karsten et al., 2012; Ormel et al., 2004), or perhaps more permanently (“scar” effects), though results regarding the latter are conflicting in the case of major depressive disorder (Fanous et al., 2007; Ormel et al., 2004). A better understanding of the longitudinal relations between personality traits and disorders could enhance etiologic research and facilitate prevention (Andersen & Bienvenu, 2011).Prior prospective studies suggest that high neuroticism is a risk factor for future development of depressive and anxiety symptoms and disorders. A large meta-analysis of 59 longitudinal and prospective studies (443,313 participants) showed large associations between neuroticism and anxiety and depressive symptoms and disorders, though this association was attenuated after adjustment for baseline symptoms and psychiatric history (Jeronimus et al., 2016). Prospective studies of adolescents and young adults may more accurately assess premorbid personality (i.e., before first onset of some anxiety and depressive disorders). In a sample of 900 14-year-olds in New Zealand, higher neuroticism at 14 predicted depression and anxiety by age 30 (Newton-Howes et al., 2015). In studies of high school students followed for shorter periods (18 months to 6 years), higher baseline neuroticism was associated with subsequent first-onset DSM-IV depressive and anxiety disorders (Goldstein et al., 2018; Kendall et al., 2015; Zinbarg et al., 2016).Anxiety and depressive disorders also have the potential to confound personality assessment. “State” effects could occur if having a current disorder changes a person’s sense of his or her personality traits, and such effects have been demonstrated clearly in persons with current major depressive episodes (Fanous et al., 2007; Kendler et al., 1993). Karsten et al. (2012) examined state effects of depressive and anxiety disorders on big-five personality traits in adults. They reported evidence of small state effects for both depressive and anxiety disorders on neuroticism (increase), as well as small state effects for depressive disorders on extraversion and conscientiousness (decreases). Similarly, Reich et al. (1986) reported that patients whose panic disorder and agoraphobia symptoms improved with treatment had concomitant changes in personality, including greater emotional strength (an inverse neuroticism analog). In contrast, Perna
```

### Paper 36/44 — `P-25F302BB1A`
- **paper_id:** `P-25F302BB1A`
- **Title:** Psychiatric comorbidity in epilepsy: a population-based analysis
- **Authors:** Tellez-Zenteno JF, Patten SB, Jetté N, Williams J et al. (2007) · **Venue:** Epilepsia
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (epilepsy) with secondary mention)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 788 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose The estimated prevalence of mental health disorders in those with epilepsy in the general population varies owing to differences in study methods and heterogeneity of epilepsy syndromes. We assessed the population-based prevalence of various psychiatric conditions associated with epilepsy using a large Canadian national population health survey. Methods The Canadian Community Health Survey (CCHS 1.2) was used to explore numerous aspects of mental health in persons with epilepsy in the community compared with those without epilepsy. The CCHS includes administration of the World Mental Health Composite International Diagnostic Interview to a sample of 36,984 subjects. Age-specific prevalence of mental health conditions in epilepsy was assessed using logistic regression. Results The prevalence of epilepsy was 0.6%. Individuals with epilepsy were more likely than individuals without epilepsy to report lifetime anxiety disorders or suicidal thoughts with odds ratio of 2.4 (95% CI = 1.5-3.8) and 2.2 (1.4-3.3), respectively. In the crude analysis, the odds of lifetime major depression or panic disorder/agoraphobia were not greater in those with epilepsy than those without epilepsy, but the association with lifetime major depression became significant after adjustment for covariates. Conclusions In the community, epilepsy is associated with an increased prevalence of mental health disorders compared with the general population. Epilepsy is also associated with a higher prevalence of suicidal ideation. Understanding the psychiatric correlates of epilepsy is important to adequately manage this patient population.
```

### Paper 37/44 — `P-B82F44CBCD`
- **paper_id:** `P-B82F44CBCD`
- **Title:** Are Internet- and mobile-based interventions effective in adults with diagnosed panic disorder and/or agoraphobia? A systematic review and meta-analysis
- **Authors:** Domhardt M, Letsch J, Kybelka J, Koenigbauer J et al. (2020) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside panic disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 33 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background There is no meta-analysis that specifically evaluates the effectiveness of Internet- and mobile-based interventions (IMIs) in adults with diagnosed panic disorder and/or agoraphobia (PD/A) so far. The current meta-analysis aims to fill this gap (PROSPERO CRD 42016034016). Methods Systematic literature searches in six databases for randomised and controlled clinical trials investigating IMIs in adults, who met diagnostic criteria for PD/A. Study selection and data extraction were conducted independently by two reviewers. Random-effects meta-analyses, pre-planned subgroup and sensitivity analyses were conducted when appropriate. Primary outcomes were PD and A symptom severity. In addition, adherence, response, remission, quality of life, anxiety and depression symptom severity were examined. Results A total of 16 trials (1015 patients), with 21 comparisons (9 IMI vs. waitlist; 7 IMI vs. IMI; 5 IMI vs. active treatment condition), were included. IMIs revealed beneficial effects on panic (Hedges' g range -2.61 to -0.25) and agoraphobia symptom severity when compared to waitlist (pooled g = -1.15, [95%-CI = -1.56; -0.74]). Studies comparing IMIs to active controls (i.e., face-to-face CBT and applied relaxation) did not find significant differences for reductions in panic (g = -0.02, [95%-CI = -0.25; 0.21]) and agoraphobia symptom severity (g = -0.10, [95%-CI = -0.39; 0.19]). Furthermore, IMIs were superior to waitlist controls regarding anxiety and depression symptom severity and quality of life. Limitations Tests for publication bias were not feasible due to the limited number of trials per comparison, and the risk of bias assessment indicated some methodological shortcomings. Conclusions Findings from this meta-analytic review provide support for the effectiveness of IMIs in patients with verified PD/A. However, before IMIs can be included in treatment guidelines for PD/A, future high quality research is needed that substantiates and extends the evidence base, especially in regard to intervention safety.
```

### Paper 38/44 — `P-F5D10F82FC`
- **paper_id:** `P-F5D10F82FC`
- **Title:** A mobile application for panic disorder and agoraphobia: Insights from a multi-methods feasibility study
- **Authors:** Ebenfeld L, Kleine Stegemann S, Lehr D, Ebert DD et al. (2020) · **Venue:** Internet interventions
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with panic disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 13 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundPanic disorder with and without agoraphobia (PD) is a common psychological disorder. Internet-based interventions have the potential to offer highly scalable low-threshold evidence-based care to people suffering from PD. GET.ON Panic is a newly developed internet-based intervention addressing symptoms of PD. In order to transfer the training into the daily life of the individuals, we integrated mobile components in the training and created a so-called hybrid online training. The development and beta-testing of such a training requires a novel interdisciplinary approach between IT specialists and psychologists. From this point of view, we would like to share our experiences in this exploratory paper.MethodsThis initial feasibility study (N = 10) offers, on the one hand, a brief overview of the interdisciplinary development phase of the mobile application and on the other hand, provides first insights into the usage, usability and acceptance of this mobile application using qualitative interview data as well quantitative measures of 8 completing participants. For these reasons, we used a pre-posttest design without a control group. Furthermore, we present initial clinical outcomes of the intervention on e.g. panic symptom severity, depressive symptoms as well additional anxiety measures. Finally, we end with implications for further research in the relatively new field of mobile mental health.ResultsOverall, usability, user satisfaction, motivational value and technology acceptance of the app were perceived as high. The usage of app components was diverse: The use of interoceptive exposure exercises and daily summaries on anxiety and mood was highest while using in-vivo exposure exercises and monitoring panic symptoms was perceived as difficult. Furthermore, participants showed after the training less clinical symptoms as at baseline-assessment.DiscussionThe current feasibility study contributes to an in-depth understanding of the potential of mobile technology in e-mental health. Overall, the GET.ON Panic app appears to be an acceptable and motivational part of a CBT-based hybrid online training for PD that has the potential to promote training success. After some suggested adjustments have been made, the efficacy should be investigated in a randomized controlled trial.

INTRODUCTION:
1IntroductionPanic disorder with and without agoraphobia (PD) is with a life-time prevalence of 1.1%−3.7% a common anxiety disorder (Jonge et al., 2016; Kessler et al., 2006) that causes serious impairments for the individual (Wittchen et al., 2011) as well high economic costs from a societal perspective (Batelaan et al., 2007; Ophuis et al., 2018). Cognitive-behavioral therapy (CBT) is a widely used effective treatment for PD (Pompoli et al., 2016; Sánchez-Meca et al., 2010), which – in the last decade – has found increasing use in internet-based interventions (iCBT) and has proven to be acceptable and effective for the treatment of PD (Andrews et al., 2018; Andrews et al., 2010; Olthuis et al., 2015) as well other mental disorders such as depression or anxiety disorders in general (Andersson et al., 2014; Carlbring et al., 2006; Lewis et al., 2018; Richards and Richardson, 2012).Considering an annual increase of 20% of new mobile-broadband subscriptions to a worldwide number of 4 billion people using mobile internet, compared to a 9% growth rate for fixed-broadband subscriptions per year ([ITU]International Technology Union, 2017), smartphones are promising to facilitate access to evidence-based health care for a large number of people. Recently, researchers have started to explore the potential of smartphones in the field of e-mental health (Boschen and Casey, 2008; Ehrenreich et al., 2011; Eonta et al., 2011; Heron and Smyth, 2010; Proudfoot et al., 2013). Compared to interventions that are exclusively delivered via a device that connects to stationary internet (such as PC or laptop computer), an assimilation into the everyday life can be fostered with the use of mobile technology such as smartphones (Enock and McNally, 2014; Harrison et al., 2011; Price et al., 2014). Particularly in the case of PD, the use of mobile t
```

### Paper 39/44 — `P-BFAF3EFD26`
- **paper_id:** `P-BFAF3EFD26`
- **Title:** Multicenter collaborative panic disorder severity scale
- **Authors:** Shear MK, Brown TA, Barlow DH, Money R et al. (1997) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (panic disorder) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `rct` | **Citations:** 612 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To address the lack of a simple and standardized instrument to assess overall panic disorder severity, the authors developed a scale for the measurement of panic disorder severity. Method Ten independent evaluators used the seven-item Panic Disorder Severity Scale to assess 186 patients with principal DSM-III-R diagnoses of panic disorder (with no or mild agoraphobia) who were participating in the Multicenter Collaborative Treatment Study of Panic Disorder. In addition, 89 of these patients were reevaluated with the same scale after short-term treatment. A subset of 24 patients underwent two independent assessments to establish interrater reliability. Internal consistency, convergent and discriminant validity, and sensitivity to change were also determined. Results The Panic Disorder Severity Scale was associated with excellent interrater reliability, moderate internal consistency, and favorable levels of validity and sensitivity to change. Individual items showed good convergent and discriminant validity. Analysis suggested a two-factor model fit the data best. Conclusions The Panic Disorder Severity Scale is a simple, efficient way for clinicians to rate severity in patients with established diagnoses of panic disorder. However, further research with more diverse groups of panic disorder patients and with a broader range of convergent and discriminant validity measures is needed.
```

### Paper 40/44 — `P-4AD52BB460`
- **paper_id:** `P-4AD52BB460`
- **Title:** The effectiveness of schema therapy for patients with anxiety disorders, OCD, or PTSD: A systematic review and research agenda
- **Authors:** Peeters N, van Passel B, Krans J (2022) · **Venue:** The British journal of clinical psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (ptsd) with secondary mention)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 54 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives We reviewed the evidence regarding the effectiveness of schema therapy for anxiety disorders, obsessive-compulsive disorder (OCD), and posttraumatic stress disorder (PTSD). Methods This systematic review followed the recommendation of the PRISMA guidelines. A database search (PsycINFO, MEDLINE, EMBASE, WEB OF SCIENCE, and Academic Search Ultimate) was conducted to identify eligible studies up until 2 April 2021. The search included the keywords ('schema therap*' or 'schema group therap*' or 'schema mode therap*' or 'schema focused' or 'young's model') and ('anxiety disorder*' or 'anxiety-related disorder*' or 'agoraphobia' or 'health anxiety' or 'phobi*' or 'panic disorder' or 'obsessive compulsive disorder' or 'OCD' or 'posttraumatic stress' or 'post traumatic stress' or 'PTSD' or 'hypochondria' or 'axis 1'). Included studies were appraised on methodological quality according to the Psychotherapy Outcome study Methodology Rating Form. Results We identified 41 studies that were eligible based on the topic. However, only six (comprising 316 anxiety, OCD, and PTSD patients) could be included despite lenient methodological inclusion/exclusion criteria. Results showed that schema therapy can lead to beneficial effects in disorder-specific symptoms and early maladaptive schemas. Yet, we also uncovered substantial methodological limitations in most studies. Conclusions Schema therapy is a promising treatment for anxiety, OCD, and PTSD. Yet, there is a systematic problem in the quality of research despite growing clinical interest and application. We therefore concluded with a research agenda presenting recommendations for future research that will be crucial for building a solid evidence-base for schema therapy in chronic anxiety, OCD, and PTSD. Practitioner points A systematic review on the effectiveness of schema therapy for anxiety disorders, OCD, and PTSD. Preliminary but limited evidence that schema therapy leads to beneficial effects in disorder-specific symptoms. Preliminary but limited evidence that schema therapy leads to beneficial effects in early maladaptive schemas in anxiety, OCD, and PTSD. More research of higher methodological quality is needed to provide more conclusive empirical support for the use of schema therapy for anxiety, OCD, and PTSD.
```

### Paper 41/44 — `P-E8CB87F472`
- **paper_id:** `P-E8CB87F472`
- **Title:** Canadian clinical practice guidelines for the management of anxiety, posttraumatic stress and obsessive-compulsive disorders
- **Authors:** Katzman MA, Bleau P, Blier P, Chokka P et al. (2014) · **Venue:** BMC psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (obsessive-compulsive disorder) with secondary mention)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 529 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Anxiety and related disorders are among the most common mental disorders, with lifetime prevalence reportedly as high as 31%. Unfortunately, anxiety disorders are under-diagnosed and under-treated. Methods These guidelines were developed by Canadian experts in anxiety and related disorders through a consensus process. Data on the epidemiology, diagnosis, and treatment (psychological and pharmacological) were obtained through MEDLINE, PsycINFO, and manual searches (1980-2012). Treatment strategies were rated on strength of evidence, and a clinical recommendation for each intervention was made, based on global impression of efficacy, effectiveness, and side effects, using a modified version of the periodic health examination guidelines. Results These guidelines are presented in 10 sections, including an introduction, principles of diagnosis and management, six sections (Sections 3 through 8) on the specific anxiety-related disorders (panic disorder, agoraphobia, specific phobia, social anxiety disorder, generalized anxiety disorder, obsessive-compulsive disorder, and posttraumatic stress disorder), and two additional sections on special populations (children/adolescents, pregnant/lactating women, and the elderly) and clinical issues in patients with comorbid conditions. Conclusions Anxiety and related disorders are very common in clinical practice, and frequently comorbid with other psychiatric and medical conditions. Optimal management requires a good understanding of the efficacy and side effect profiles of pharmacological and psychological treatments.
```

### Paper 42/44 — `P-D24B37D303`
- **paper_id:** `P-D24B37D303`
- **Title:** A modern learning theory perspective on the etiology of panic disorder
- **Authors:** Bouton ME, Mineka S, Barlow DH (2001) · **Venue:** Psychological review
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (panic disorder) with secondary mention)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 563 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Several theories of the development of panic disorder (PD) with or without agoraphobia have emerged in the last 2 decades. Early theories that proposed a role for classical conditioning were criticized on several grounds. However, each criticism can be met and rejected when one considers current perspectives on conditioning and associative learning. The authors propose that PD develops because exposure to panic attacks causes the conditioning of anxiety (and sometimes panic) to exteroceptive and interoceptive cues. This process is reflected in a variety of cognitive and behavioral phenomena but fundamentally involves emotional learning that is best accounted for by conditioning principles. Anxiety, an anticipatory emotional state that functions to prepare the individual for the next panic, is different from panic, an emotional state designed to deal with a traumatic event that is already in progress. However, the presence of conditioned anxiety potentiates the next panic, which begins the individual's spiral into PD. Several biological and psychological factors create vulnerabilities by influencing the individual's susceptibility to conditioning. The relationship between the present view and other views, particularly those that emphasize the role of catastrophic misinterpretation of somatic sensations, is discussed.
```

### Paper 43/44 — `P-BC50526946`
- **paper_id:** `P-BC50526946`
- **Title:** "Despite the Differences, We Were All the Same". Group Cohesion in Diagnosis-Specific and Transdiagnostic CBT Groups for Anxiety and Depression: A Qualitative Study
- **Authors:** Bryde Christensen A, Wahrén S, Reinholt N, Poulsen S et al. (2021) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Transdiagnostic / cross-disorder study covering multiple conditions)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Group cohesion refers to a sense of belonging, mutual support and identification with other group members. Group cohesion has been associated with better outcomes, lower drop-out rates, more interpersonal support and better participation in psychotherapy. Nevertheless, the role of group cohesion in CBT has not yet received much attention. The rationale for delivering CBT in groups is that patients can model themselves through each other due to their similarities in symptoms. However, there has recently been a shift towards transdiagnostic CBT protocols, in which patients with varied diagnoses participate in the same groups. This shift challenges the rationale of delivering CBT in groups, and it is therefore highly important to understand if and how group cohesion develops in mixed diagnoses CBT groups. The current study used a qualitative comparative framework to investigate the patients' experiences of group cohesion in diagnosis-specific versus transdiagnostic CBT groups. Twenty-three patients were interviewed with semi-structured interviews upon completion of the treatment. Participants had a primary diagnosis of MDD, panic disorder, agoraphobia or social anxiety disorder. A comparative thematic analysis was carried out. Three themes were found: the move from differences to similarities , the role of group cohesion in group CBT and factors helpful and hindering to group cohesion. Group cohesion developed across groups and was considered highly important in both diagnosis-specific and transdiagnostic CBT groups.
```

### Paper 44/44 — `P-9D8EA5931F`
- **paper_id:** `P-9D8EA5931F`
- **Title:** Pharmacological treatments in panic disorder in adults: a network meta-analysis
- **Authors:** Guaiana G, Meader N, Barbui C, Davies SJ et al. (2023) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (panic disorder) with secondary mention)
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background A panic attack is a discrete period of fear or anxiety that has a rapid onset and reaches a peak within 10 minutes. The main symptoms involve bodily systems, such as racing heart, chest pain, sweating, shaking, dizziness, flushing, churning stomach, faintness and breathlessness. Other recognised panic attack symptoms involve fearful cognitions, such as the fear of collapse, going mad or dying, and derealisation (the sensation that the world is unreal). Panic disorder is common in the general population with a prevalence of 1% to 4%. The treatment of panic disorder includes psychological and pharmacological interventions, including antidepressants and benzodiazepines. Objectives To compare, via network meta-analysis, individual drugs (antidepressants and benzodiazepines) or placebo in terms of efficacy and acceptability in the acute treatment of panic disorder, with or without agoraphobia. To rank individual active drugs for panic disorder (antidepressants, benzodiazepines and placebo) according to their effectiveness and acceptability. To rank drug classes for panic disorder (selective serotonin reuptake inhibitors (SSRIs), serotonin-norepinephrine reuptake inhibitors (SNRIs), tricyclic antidepressants (TCAs), mono-amine oxidase inhibitors (MAOIs) and benzodiazepines (BDZs) and placebo) according to their effectiveness and acceptability. To explore heterogeneity and inconsistency between direct and indirect evidence in a network meta-analysis. Search methods We searched the Cochrane Common Mental Disorders Specialised Register, CENTRAL, CDSR, MEDLINE, Ovid Embase and PsycINFO to 26 May 2022. Selection criteria We included randomised controlled trials (RCTs) of people aged 18 years or older of either sex and any ethnicity with clinically diagnosed panic disorder, with or without agoraphobia. We included trials that compared the effectiveness of antidepressants and benzodiazepines with each other or with a placebo. Data collection and analysis Two authors independently screened titles/abstracts and full texts, extracted data and assessed risk of bias. We analysed dichotomous data and continuous data as risk ratios (RRs), mean differences (MD) or standardised mean differences (SMD): response to treatment (i.e. substantial improvement from baseline as defined by the original investigators: dichotomous outcome), total number of dropouts due to any reason (as a proxy measure of treatment acceptability: dichotomous outcome), remission (i.e. satisfactory end state as defined by global judgement of the original investigators: dichotomous outcome), panic symptom scales and global judgement (continuous outcome), frequency of panic attacks (as recorded, for example, by a panic diary; continuous outcome), agoraphobia (dichotomous outcome). We assessed the certainty of evidence using threshold analyses. Main results Overall, we included 70 trials in this review. Sample sizes ranged between 5 and 445 participants in each arm, and the total sample size per study ranged from 10 to 1168. Thirty-five studies included sample sizes of over 100 participants. There is evidence from 48 RCTs (N = 10,118) that most medications are more effective in the response outcome than placebo. In particular, diazepam, alprazolam, clonazepam, paroxetine, venlafaxine, clomipramine, fluoxetine and adinazolam showed the strongest effect, with diazepam, alprazolam and clonazepam ranking as the most effective. We found heterogeneity in most of the comparisons, but our threshold analyses suggest that this is unlikely to impact the findings of the network meta-analysis. Results from 64 RCTs (N = 12,310) suggest that most medications are associated with either a reduced or similar risk of dropouts to placebo. Alprazolam and diazepam were associated with a lower dropout rate compared to placebo and were ranked as the most tolerated of all the medications examined. Thirty-two RCTs (N = 8569) were included in the remission outcome. Most medications were more effective than placebo, namely desipramine, fluoxetine, clonazepam, diazepam, fluvoxamine, imipramine, venlafaxine and paroxetine, and their effects were clinically meaningful. Amongst these medications, d
```
