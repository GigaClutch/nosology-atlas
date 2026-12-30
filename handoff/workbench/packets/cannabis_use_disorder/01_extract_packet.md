# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`cannabis_use_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/cannabis_use_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 10 scouted landmarks) across 16 disciplines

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

# TARGET DIAGNOSIS: Cannabis Use Disorder (`cannabis_use_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `substance_addictive` | **Prevalence:** ~2.9% (12-mo high-income) / ~0.5% global GBD
- **DSM-5-TR:** F12.10 / F12.20 | **ICD-11:** 6C41 | **HiTOP:** Disinhibited Externalizing
- **Summary:** Impaired control and functional harm associated with cannabis consumption; actively researched for causal vs. shared-vulnerability links to psychosis.
- **Total Corpus Surveyed:** 273 works | **Core Packet:** 44 works across 16 disciplines
- **Relevance Mix:** background_conceptual: 1, core_primary: 43
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Bioethics & Mental Health Law: 2, Clinical Psychology: 5, Cognitive Psychology & Science: 1, Critical Psychiatry: 1, Developmental Psychology: 1, Epidemiology: 6, Genetics & Genomics: 4, History of Psychiatry: 1, Lived Experience & Mad Studies: 1, Neuroscience: 4, Philosophy of Psychiatry: 2, Psychiatry & Clinical Medicine: 4, Psychopharmacology: 5, Public Health & Policy: 4, Sociology: 1

Write ONLY the valid JSON array to: `outputs/cannabis_use_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-1337A55656`
- **paper_id:** `P-1337A55656`
- **Title:** Insights from individuals successfully recovered from cannabis use disorder: natural versus treatment-assisted recoveries and abstinent versus moderation outcomes
- **Authors:** David Carson Hodgins, Jonathan N. Stea (2018) · **Venue:** Addiction Science & Clinical Practice
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Studies 119 volunteers who had lifetime but not past-year disorder. Natural and treatment-assisted recoveries were largely similar in process, and moderation outcomes are considered alongside abstinence.
```

### Paper 2/44 — `P-1133FEF097`
- **paper_id:** `P-1133FEF097`
- **Title:** Trends in cannabis use disorder and treatment by race and ethnicity, 2002–2019
- **Authors:** Mireia Triguero Roura, Aabha Vora, Evan L. Eschliman, Pia M. Mauro (2025) · **Venue:** Frontiers in Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Addresses racial and ethnic differences in treatment uptake and perceived need among people with the disorder. Identifies the criminal legal system as a driver of treatment disparities.
```

### Paper 3/44 — `P-9F04F3E7CD`
- **paper_id:** `P-9F04F3E7CD`
- **Title:** The marijuana withdrawal syndrome: Diagnosis and treatment
- **Authors:** Margaret Haney (2005) · **Venue:** Current Psychiatry Reports
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 119 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Describes withdrawal features to support diagnosis and treatment, at a time when DSM-IV-TR did not recognise them.
```

### Paper 4/44 — `P-FF6C04CFF2`
- **paper_id:** `P-FF6C04CFF2`
- **Title:** Time-course of the DSM-5 cannabis withdrawal symptoms in poly-substance abusers
- **Authors:** Morten Hesse, Birgitte Thylstrup (2013) · **Venue:** BMC Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 49 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Time since last use was related to every listed symptom except appetite loss. Supports the syndrome and its unpleasant dreams criterion.
```

### Paper 5/44 — `P-1CEE18D66D`
- **paper_id:** `P-1CEE18D66D`
- **Title:** Exploring the Impact of Adult-use Cannabis Legalization on Legal System Referrals to Treatment for Cannabis Use: Do Age and Race Have a Moderating Effect?
- **Authors:** Unknown (2023) · **Venue:** Clinical Therapeutics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Tracks justice-system referrals from 2007 to 2019. Absolute racial and ethnic gaps in referral fell, but relative gaps grew in states that legalised.
```

### Paper 6/44 — `P-3BED0F860C`
- **paper_id:** `P-3BED0F860C`
- **Title:** Mandated Drug Treatment in the Aftermath of Recreational Cannabis Legalization
- **Authors:** Katharine Neill Harris, Christopher F. Kulesza (2023) · **Venue:** Rice Research Repository (Rice University)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that the legal system often mandates treatment for people who do not meet criteria for a disorder while connecting those who do with care poorly.
```

### Paper 7/44 — `P-652492FA3F`
- **paper_id:** `P-652492FA3F`
- **Title:** Ian Hamilton: The gaps in our understanding of cannabis dependence
- **Authors:** Hamilton, Ian (2019) · **Venue:** The BMJ Opinion
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Points out that tobacco co-use can confound diagnosis, since withdrawal from one may be counted as dependence on the other. Highlights uncertainty in estimates.
```

### Paper 8/44 — `P-1B962D4DE4`
- **paper_id:** `P-1B962D4DE4`
- **Title:** Cannabis withdrawal symptoms in non-treatment-seeking adult cannabis smokers
- **Authors:** Levin, Kenneth H. (2010) · **Venue:** Drug and Alcohol Dependence
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Lifetime withdrawal was reported by 42.4%, of whom 70.4% used cannabis in response. Concludes that withdrawal can drive relapse and so matters clinically.
```

### Paper 9/44 — `P-680104344E`
- **paper_id:** `P-680104344E`
- **Title:** Marijuana Withdrawal Syndrome: Should Cannabis Withdrawal Disorder Be Included in DSM-5?
- **Authors:** Unknown (2011) · **Venue:** Psychiatric Times
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Makes the case for including withdrawal, which DSM-IV had omitted. Useful as a record of how the diagnosis changed.
```

### Paper 10/44 — `P-D992C1F8B2`
- **paper_id:** `P-D992C1F8B2`
- **Title:** Diagnostic criteria for cannabis withdrawal syndrome
- **Authors:** Gorelick, David A. (2012) · **Venue:** Drug and Alcohol Dependence
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Supports the concurrent and predictive validity of the DSM-5 proposal. Suggests that the symptom list and threshold need further evaluation.
```

### Paper 11/44 — `P-9ACA0F51E7`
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

### Paper 12/44 — `P-1B949F2E53`
- **paper_id:** `P-1B949F2E53`
- **Title:** Analysis of State Cannabis Laws and Dispensary Staff Recommendations to Adults Purchasing Medical Cannabis
- **Authors:** Merlin JS, Althouse A, Feldman R, Arnsten JH et al. (2021) · **Venue:** JAMA network open
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `sociology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 34 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance Over the last decade, cannabis has become more accessible through the proliferation of dispensaries in states that have legalized its use. Most patients using cannabis for medical purposes report getting advice from dispensaries, yet there has been little exploration of frontline dispensary staff practices. Objective To describe the practices of frontline dispensary workers who interact with customers purchasing cannabis for medical purposes and assess whether dispensary practices are associated with medicalization of state cannabis laws (degree to which they resemble regulation of prescription or over-the-counter drugs) and statewide adult use. Design, setting, and participants This nationwide cross-sectional survey study was conducted from February 13, 2020, to October 2, 2020, using an online survey tool. Potential respondents were eligible if they reported working in a dispensary that sells tetrahydrocannabinol-containing products and interacting with customers about cannabis purchases. Main outcomes and measures Participant responses to questions about formulating customer recommendations and talking to customers about risks. Results The 434 survey responses from 351 unique dispensaries were most often completed by individuals who identified as budtenders (40%), managers (32%), and pharmacists (13%). Most respondents reported basing customer recommendations on the customer's medical condition (74%), the experiences of other customers (70%), the customer's prior experience with cannabis (67%), and the respondent's personal experience (63%); fewer respondents relied on clinician input (40%), cost (45%), or inventory (12%). Most respondents routinely advised customers about safe storage and common adverse effects, but few counseled customers about cannabis use disorder, withdrawal, motor vehicle collision risk, or psychotic reactions. A higher state medicalization score was significantly associated with using employer training (odds ratio, 1.41; 95% CI, 1.18-1.67) and physician or clinician input (odds ratio, 1.23; 95% CI, 1.05-1.43) as a basis for recommendation. Medicalization score was not associated with counseling about cannabis risks. Conclusions and relevance This survey study provides insight into how frontline dispensary staff base cannabis recommendations and counsel about risks. The findings may have utility for clinicians to counsel patients who purchase cannabis, customers who want to be prepared for a dispensary visit, and policy makers whose decisions affect cannabis laws.
```

### Paper 13/44 — `P-FE68C82F57`
- **paper_id:** `P-FE68C82F57`
- **Title:** Cannabis use and cannabis use disorder
- **Authors:** Connor JP, Stjepanović D, Le Foll B, Hoch E et al. (2021) · **Venue:** Nature reviews. Disease primers
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 397 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cannabis use disorder (CUD) is an underappreciated risk of using cannabis that affects ~10% of the 193 million cannabis users worldwide. The individual and public health burdens are less than those of other forms of drug use, but CUD accounts for a substantial proportion of persons seeking treatment for drug use disorders owing to the high global prevalence of cannabis use. Cognitive behavioural therapy, motivational enhancement therapy and contingency management can substantially reduce cannabis use and cannabis-related problems, but enduring abstinence is not a common outcome. No pharmacotherapies have been approved for cannabis use or CUD, although a number of drug classes (such as cannabinoid agonists) have shown promise and require more rigorous evaluation. Treatment of cannabis use and CUD is often complicated by comorbid mental health and other substance use disorders. The legalization of non-medical cannabis use in some high-income countries may increase the prevalence of CUD by making more potent cannabis products more readily available at a lower price. States that legalize medical and non-medical cannabis use should inform users about the risks of CUD and provide information on how to obtain assistance if they develop cannabis-related mental and/or physical health problems.
```

### Paper 14/44 — `P-EAAB897024`
- **paper_id:** `P-EAAB897024`
- **Title:** Association of cannabis potency with mental ill health and addiction: a systematic review
- **Authors:** Petrilli K, Ofori S, Hines L, Taylor G et al. (2022) · **Venue:** The lancet. Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `epidemiology_public_health` | **Design Hint:** `systematic_review` | **Citations:** 186 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cannabis potency, defined as the concentration of Δ 9 -tetrahydrocannabinol (THC), has increased internationally, which could increase the risk of adverse health outcomes for cannabis users. We present, to our knowledge, the first systematic review of the association of cannabis potency with mental health and addiction (PROSPERO, CRD42021226447). We searched Embase, PsycINFO, and MEDLINE (from database inception to Jan 14, 2021). Included studies were observational studies of human participants comparing the association of high-potency cannabis (products with a higher concentration of THC) and low-potency cannabis (products with a lower concentration of THC), as defined by the studies included, with depression, anxiety, psychosis, or cannabis use disorder (CUD). Of 4171 articles screened, 20 met the eligibility criteria: eight studies focused on psychosis, eight on anxiety, seven on depression, and six on CUD. Overall, use of higher potency cannabis, relative to lower potency cannabis, was associated with an increased risk of psychosis and CUD. Evidence varied for depression and anxiety. The association of cannabis potency with CUD and psychosis highlights its relevance in health-care settings, and for public health guidelines and policies on cannabis sales. Standardisation of exposure measures and longitudinal designs are needed to strengthen the evidence of this association.
```

### Paper 15/44 — `P-F3D7D9C768`
- **paper_id:** `P-F3D7D9C768`
- **Title:** Smoking tobacco along with marijuana increases symptoms of cannabis dependence
- **Authors:** Ream GL, Benoit E, Johnson BD, Dunlap E (2008) · **Venue:** Drug and alcohol dependence
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 145 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aim User practices/rituals that involve concurrent use of tobacco and marijuana - smoking blunts and "chasing" marijuana with tobacco - are hypothesized to increase cannabis dependence symptoms. Design Ethnographers administered group surveys to a diverse, purposive sample of marijuana users who appeared to be 17-35 years old. Setting New York City, including non-impoverished areas of Manhattan, the transitional area of East Village/Lower East Side, low-income areas of northern Manhattan and South Bronx, and diverse areas of Brooklyn and Queens. Participants 481 marijuana users ages 14-35, 57% male, 43% female; 27% White, 30% Black, 19% Latino, 5% Asian, 20% of other/multiple race. Measurements Among many other topics, group surveys measured cannabis dependence symptoms; frequencies of chasing, blunt smoking, joint/pipe smoking, using marijuana while alone, and general tobacco use; and demographic factors. Findings Blunt smoking and chasing marijuana with tobacco were each uniquely associated with five of the seven cannabis dependence symptoms. Across symptoms, predicted odds were 2.4-4.1 times greater for participants who smoked blunts on all 30 of the past 30 days than for participants who did not smoke blunts in the past 30 days. Significant increases in odds over the whole range of the five-point chasing frequency measure (from never to always) ranged from 3.4 times to 5.1 times. Conclusions Using tobacco with marijuana - smoking blunts and "chasing" marijuana with tobacco - contributes to cannabis dependence symptoms. Treatment for cannabis dependence may be more effective it addresses the issue of concurrent tobacco use.
```

### Paper 16/44 — `P-F839E61FF9`
- **paper_id:** `P-F839E61FF9`
- **Title:** Validity of the Single-Item Screen-Cannabis (SIS-C) for Cannabis Use Disorder Screening in Routine Care
- **Authors:** Matson TE, Lapham GT, Bobb JF, Oliver M et al. (2022) · **Venue:** JAMA network open
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 42 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Key PointsQuestionIs a single question about cannabis use, used in routine primary care with results documented in electronic health records, an accurate screening test for past-year cannabis use disorder?FindingsIn this diagnostic study of 1688 adult patients, the Single-Item Screen–Cannabis (SIS-C) had excellent performance characteristics as a screening test for cannabis use disorder. Report of any past-year cannabis use balanced sensitivity and specificity.MeaningThese findings suggest that the brief SIS-C is a valid screen for cannabis use disorder and could be easily integrated with screening for other behavioral health conditions in primary care.

INTRODUCTION:
Nearly 50 million people in the United States use cannabis,1 reflecting a trend toward increasing use and decreasing perception of risk.2 Among primary care patients in Washington state, where adult cannabis use is legal, more than 20% report past-year cannabis use.3,4Frequent cannabis use increases the risk of a cannabis use disorder (CUD),5 a pattern of continued cannabis use despite clinically significant impairment and distress.6,7 The prevalence of CUD ranges from 2% to 5% in the general population,8,9,10,11 5% to 14% in young adults,9,11 and 8% to 23% among those with mental health or other substance use disorders.10,12 CUD is the largest contributor to cannabis-attributable disease burden,13 including injuries related to cannabis intoxication (eg, motor vehicle accidents),14 worsened mental health symptoms (eg, psychosis),15 other substance use disorders,10 other medical conditions (eg, bronchial system problems),16 and adverse pregnancy outcomes.7,13,17 Despite evidence-based treatment (ie, behaviorally based therapies),18,19,20,21 CUD remains underrecognized and largely untreated.1,10,22A brief, valid cannabis screen could increase identification of CUD, but it must be feasible for general medical settings with limited visit time. To our knowledge, no study has tested the validity of cannabis screens administered in routine care and documented in the electronic health record (EHR). Optimal screening tools for general medical settings typically include fewer than 4 items,23,24 with single items recommended.25,26 Single-item screens can be integrated with other behavioral health screens to increase the feasibility of routine CUD screening.27 Although validated single-item screens can identify substance use disorders generally, none are specific to CUD.28,29,30,31 Increasing cannabis use and legalization underscore the need to screen for cannabis separately from other substances.32 One health system integrated a question about the frequency of past-year cannabis use into routine care at the request of frontline clinicians.32 This study evaluated the performance of that Single-Item Screen–Cannabis (SIS-C) when documented in the EHR as part of routine care.

METHODS:
SettingThis prospective diagnostic study follows Standards for Reporting of Diagnostic Accuracy (STARD) reporting guideline and took place at Kaiser Permanente Washington (KPWA), an integrated health care system providing health insurance and medical care in Washington state, where adult cannabis use is legal. KPWA conducts annual population-based screening for behavioral health conditions (depression,33 alcohol,34 cannabis, and other drug use) in primary care using a 7-item questionnaire, with results documented in the EHR.27 A single item, the SIS-C (described in the Measures subsection), asks patients about the frequency of past-year cannabis use. Responses to the SIS-C trigger additional assessment for CUD, guiding clinical decision-making.SampleAdult patients (aged ≥18 years) at KPWA who completed the SIS-C in primary care between January 28 and September 12, 2019 (N = 108 950) were eligible to be sampled for a confidential cannabis survey (eFigure 1 in the Supplement). Patients were ineligible if they were current or recent KPWA employees (approximately 4%), needed an interpreter (2.6%), lived outside Washington state (<1%), were deceased (<1%), or opted out of research (<1%). Using EHR data, 5000 patients were randomly sampled for the survey. As detailed elsewhere,35 we overs
```

### Paper 17/44 — `P-5218193927`
- **paper_id:** `P-5218193927`
- **Title:** A preliminary randomized controlled trial of repetitive transcranial magnetic stimulation applied to the left dorsolateral prefrontal cortex in treatment seeking participants with cannabis use disorder
- **Authors:** Sahlem GL, Kim B, Baker NL, Wong BL et al. (2024) · **Venue:** Drug and alcohol dependence
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `rct` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Cannabis use disorder (CUD) is a common and consequential disorder. When applied to the dorsolateral prefrontal cortex (DLPFC), repetitive transcranial magnetic stimulation (rTMS) reduces craving across substance use disorders and may have therapeutic clinical effects when applied in serial-sessions. The present study sought to preliminarily determine whether serial-sessions of rTMS applied to the DLPFC had a therapeutic effect in CUD. Methods This study was a two-site, phase-2, double-blind, randomized-controlled-trial. Seventy-two treatment-seeking participants (37.5% Women, mean age 30.2±9.9SD) with ≥moderate-CUD were randomized to active or sham rTMS (Beam-F3, 10Hz, 20-total-sessions, two-sessions-per-visit, two-visits-per-week, with cannabis cues) while undergoing a three-session motivational enhancement therapy intervention. The primary outcome was the change in craving between pre- and post- treatment (Marijuana Craving Questionnaire Short-Form-MCQ-SF). Secondary outcomes included the number of weeks of abstinence and the number of days-per-week of cannabis use during 4-weeks of follow-up. Results There were no significant differences in craving between conditions. Participants who received active-rTMS reported numerically, but not significantly, more weeks of abstinence in the follow-up period than those who received sham-rTMS (15.5%-Active; 9.3%-Sham; rate ratio = 1.66 [95% CI: 0.84, 3.28]; p=0.14). Participants who received active-rTMS reported fewer days-per-week of cannabis use over the final two-weeks of the follow-up period than those receiving sham-rTMS (Active vs. Sham: -0.72; Z=-2.33, p=0.02). Conclusions This trial suggests rTMS is safe and feasible in individuals with CUD and may have a therapeutic effect on frequency of cannabis use, though further study is needed with additional rTMS-sessions and a longer follow-up period.
```

### Paper 18/44 — `P-E47036A908`
- **paper_id:** `P-E47036A908`
- **Title:** Therapeutic Use of Cannabis and Cannabinoids: A Review
- **Authors:** Hsu M, Shah A, Jordan A, Gold MS et al. (2026) · **Venue:** JAMA
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 53 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance Approximately 27% of adults in the US and Canada report having ever used cannabis for medical purposes. An estimated 10.5% of the US population reports using cannabidiol (CBD), a chemical compound extracted from cannabis that does not have psychoactive effects, for therapeutic purposes. Observations Conditions for which cannabinoids have approval from the US Food and Drug Administration include HIV/AIDS-related anorexia, chemotherapy-induced nausea and vomiting, and certain pediatric seizure disorders. A meta-analysis of randomized clinical trials reported a small but significant reduction in nausea and vomiting from various causes (eg, chemotherapy, cancer) when comparing prescribed cannabinoids (eg, dronabinol, nabilone) with placebo or active comparators (eg, alizapride, chlorpromazine; standardized mean difference [SMD], -0.29 [95% CI, -0.39 to -0.18]). A meta-analysis of randomized clinical trials among patients with HIV/AIDS reported that cannabinoids had a moderate effect on increasing body weight compared with placebo (SMD, 0.57 [95% CI, 0.22 to 0.92]). Evidence-based guidelines do not recommend the use of inhaled or high-potency cannabis (≥10% or 10 mg Δ9-tetrahydrocannabinol [Δ9-THC]) for medical purposes. High-potency cannabis compared with low-potency cannabis use is associated with increased risk of psychotic symptoms (12.4% vs 7.1%) and generalized anxiety disorder (19.1% vs 11.6%). A meta-analysis of observational studies reported that 29% of individuals who used cannabis for medical purposes met criteria for cannabis use disorder. Daily inhaled cannabis use compared with nondaily use was associated with an increased risk of coronary heart disease (2.0% vs 0.9%), myocardial infarction (1.7% vs 1.3%), and stroke (2.6% vs 1.0%). Evidence from randomized clinical trials does not support the use of cannabis or cannabinoids for most conditions for which it is promoted, such as acute pain and insomnia. Before considering cannabis or cannabinoids for medical use, clinicians should consult applicable institutional, state, and national regulations; evaluate for drug-drug interactions; and assess for contraindications (eg, pregnancy) or conditions in which risks likely outweigh benefits (eg, schizophrenia or ischemic heart disease). For patients using cannabis or cannabinoids for treatment of medical conditions, clinicians should discuss harm reduction strategies, including avoiding concurrent use with alcohol or other central nervous system depressants such as benzodiazepines, using the lowest effective dose, and avoiding use when driving or operating machinery. Conclusions and relevance Evidence is insufficient for the use of cannabis or cannabinoids for most medical indications. Clear guidance from clinicians is essential to support safe, evidence-based decision-making. Clinicians should weigh benefits against risks when engaging patients in informed discussions about cannabis or cannabinoid use.
```

### Paper 19/44 — `P-88DD1D1E2C`
- **paper_id:** `P-88DD1D1E2C`
- **Title:** A large-scale genome-wide association study meta-analysis of cannabis use disorder
- **Authors:** Johnson EC, Demontis D, Thorgeirsson TE, Walters RK et al. (2020) · **Venue:** The lancet. Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 326 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Variation in liability to cannabis use disorder has a strong genetic component (estimated twin and family heritability about 50-70%) and is associated with negative outcomes, including increased risk of psychopathology. The aim of the study was to conduct a large genome-wide association study (GWAS) to identify novel genetic variants associated with cannabis use disorder. Methods To conduct this GWAS meta-analysis of cannabis use disorder and identify associations with genetic loci, we used samples from the Psychiatric Genomics Consortium Substance Use Disorders working group, iPSYCH, and deCODE (20 916 case samples, 363 116 control samples in total), contrasting cannabis use disorder cases with controls. To examine the genetic overlap between cannabis use disorder and 22 traits of interest (chosen because of previously published phenotypic correlations [eg, psychiatric disorders] or hypothesised associations [eg, chronotype] with cannabis use disorder), we used linkage disequilibrium score regression to calculate genetic correlations. Findings We identified two genome-wide significant loci: a novel chromosome 7 locus (FOXP2, lead single-nucleotide polymorphism [SNP] rs7783012; odds ratio [OR] 1·11, 95% CI 1·07-1·15, p=1·84 × 10 -9 ) and the previously identified chromosome 8 locus (near CHRNA2 and EPHX2, lead SNP rs4732724; OR 0·89, 95% CI 0·86-0·93, p=6·46 × 10 -9 ). Cannabis use disorder and cannabis use were genetically correlated (r g 0·50, p=1·50 × 10 -21 ), but they showed significantly different genetic correlations with 12 of the 22 traits we tested, suggesting at least partially different genetic underpinnings of cannabis use and cannabis use disorder. Cannabis use disorder was positively genetically correlated with other psychopathology, including ADHD, major depression, and schizophrenia. Interpretation These findings support the theory that cannabis use disorder has shared genetic liability with other psychopathology, and there is a distinction between genetic liability to cannabis use and cannabis use disorder. Funding National Institute of Mental Health; National Institute on Alcohol Abuse and Alcoholism; National Institute on Drug Abuse; Center for Genomics and Personalized Medicine and the Centre for Integrative Sequencing; The European Commission, Horizon 2020; National Institute of Child Health and Human Development; Health Research Council of New Zealand; National Institute on Aging; Wellcome Trust Case Control Consortium; UK Research and Innovation Medical Research Council (UKRI MRC); The Brain & Behavior Research Foundation; National Institute on Deafness and Other Communication Disorders; Substance Abuse and Mental Health Services Administration (SAMHSA); National Institute of Biomedical Imaging and Bioengineering; National Health and Medical Research Council (NHMRC) Australia; Tobacco-Related Disease Research Program of the University of California; Families for Borderline Personality Disorder Research (Beth and Rob Elliott) 2018 NARSAD Young Investigator Grant; The National Child Health Research Foundation (Cure Kids); The Canterbury Medical Research Foundation; The New Zealand Lottery Grants Board; The University of Otago; The Carney Centre for Pharmacogenomics; The James Hume Bequest Fund; National Institutes of Health: Genes, Environment and Health Initiative; National Institutes of Health; National Cancer Institute; The William T Grant Foundation; Australian Research Council; The Virginia Tobacco Settlement Foundation; The VISN 1 and VISN 4 Mental Illness Research, Education, and Clinical Centers of the US Department of Veterans Affairs; The 5th Framework Programme (FP-5) GenomEUtwin Project; The Lundbeck Foundation; NIH-funded Shared Instrumentation Grant S10RR025141; Clinical Translational Sciences Award grants; National Institute of Neurological Disorders and Stroke; National Heart, Lung, and Blood Institute; National Institute of General Medical Sciences.
```

### Paper 20/44 — `P-4DE89C2B69`
- **paper_id:** `P-4DE89C2B69`
- **Title:** What is the prevalence and risk of cannabis use disorders among people who use cannabis? a systematic review and meta-analysis
- **Authors:** Leung J, Chan GCK, Hides L, Hall WD (2020) · **Venue:** Addictive behaviors
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `meta_analysis` | **Citations:** 259 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background and aims We aim to quantify the prevalence and risk of having a cannabis use disorder (CUD), cannabis abuse (CA) or cannabis dependence (CD) among people in the general population who have used cannabis. Method We conducted a systematic review of epidemiological cross-sectional and longitudinal studies on the prevalence and risks of CUDs among cannabis users. We identified studies published between 2009 and 2019 through PubMed, the Global Burden Disease (GBD) Database, and supplementary searches up to 2020. The outcomes of interest were CUDs based on DSM or ICD criteria. Estimates were synthesized using random-effects meta-analyses, followed by meta-regression of study characteristics on effect sizes. Results From 1383 records identified, 21 studies were included. Meta-analyses showed that among people who used cannabis, 22% (18-26%) have CUD, 13% (8-18%) have CA, and 13% (10-15%) have CD. Estimates from cohort studies, showed that the risk of developing CD increased to 33% (22-44%) among young people who engaged in regular (weekly or daily) use of cannabis. There was a lack of data from cohort studies to estimate the risk of CUD or CA among regular cannabis users. Conclusions Cannabis users need to be informed about the risks of developing CUDs and the higher risks among those who initiate early and use frequently during adolescence. Future studies are needed to examine how changes in cannabis policies may affect the risks of CUDs in the population.
```

### Paper 21/44 — `P-42997E6E2B`
- **paper_id:** `P-42997E6E2B`
- **Title:** Systematic review of outcome domains and measures used in psychosocial and pharmacological treatment trials for cannabis use disorder
- **Authors:** Lee DC, Schlienz NJ, Peters EN, Dworkin RH et al. (2019) · **Venue:** Drug and alcohol dependence
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cannabis use disorder (CUD) is prevalent and demand for treatment is increasing, yet few individuals engage in formal treatment and the efficacy of established interventions for CUD is modest. Existing clinical trials evaluating psychosocial and pharmacological treatments for CUD have incorporated a wide variety of measures for assessing cannabis use outcomes, including abstinence, self-reported frequency and quantity used, withdrawal, use/dependence severity, and other psychosocial outcomes. The heterogeneity of measures and outcomes has limited quantitative analyses of the comparative effectiveness of existing interventions. The purpose of this systematic review is to: 1) identify and characterize approaches for measuring cannabis use in existing CUD intervention trials, including abstinence, frequency and quantity of use, and 2) summarize measures used to assess treatment efficacy in other outcome domains (e.g., cannabis use severity, psychosocial functioning, cannabis withdrawal), and provide a platform for future research to evaluate which outcome measures are most likely to reflect treatment efficacy and clinically significant improvement in other outcome domains.
```

### Paper 22/44 — `P-536F987DFA`
- **paper_id:** `P-536F987DFA`
- **Title:** Cannabis use and mood disorders: a systematic review
- **Authors:** Sorkhou M, Dent EL, George TP (2024) · **Venue:** Frontiers in public health
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 46 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Problematic cannabis use is highly prevalent among people with mood disorders. This underscores the need to understand the effects of cannabis and cannabinoids in this population, especially considering legalization of recreational cannabis use. Objectives We aimed to (1) systematically evaluate cross-sectional and longitudinal studies investigating the interplay between cannabis use, cannabis use disorder (CUD), and the occurrence of mood disorders and symptoms, with a focus on major depressive disorder (MDD) and bipolar disorder (BD) and; (2) examine the effects of cannabis on the prognosis and treatment outcomes of MDD and BD. Methods Following PRISMA guidelines, we conducted an extensive search for English-language studies investigating the potential impact of cannabis on the development and prognosis of mood disorders published from inception through November 2023, using EMBASE, PsycINFO, PubMed, and MEDLINE databases. Results Our literature search identified 3,262 studies, with 78 meeting inclusion criteria. We found that cannabis use is associated with increased depressive and manic symptoms in the general population in addition to an elevated likelihood of developing MDD and BD. Furthermore, we observed that cannabis use is linked to an unfavorable prognosis in both MDD or BD. Discussion Our findings suggest that cannabis use may negatively influence the development, course, and prognosis of MDD and BD. Future well-designed studies, considering type, amount, and frequency of cannabis use while addressing confounding factors, are imperative for a comprehensive understanding of this relationship. Systematic review registration https://www.crd.york.ac.uk/prospero/display_record.php?ID=CRD42023481634.
```

### Paper 23/44 — `P-337ED422E8`
- **paper_id:** `P-337ED422E8`
- **Title:** Brief interventions for cannabis use in emerging adults: A systematic review, meta-analysis, and evidence map
- **Authors:** Halladay J, Scherer J, MacKillop J, Woock R et al. (2019) · **Venue:** Drug and alcohol dependence
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 74 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose This systematic review summarizes and critically appraises the existing literature on brief interventions (BIs) for cannabis use among emerging adults. Methods Eligible BIs were operationalized as 1-2 sessions focused exclusively on cannabis use for samples with mean ages between 15 and 30. Outcomes related to cannabis use, other substance use, mental health, help-seeking, or functional status were included. Two independent reviewers screened a total of 3638 records, identifying 244 studies for full-text screening. In total, 32 BIs in 26 primary studies with 6318 participants were included. Results Participants were typically not seeking treatment and using cannabis at least once a month. Most interventions were motivational, single sessions, and delivered in person. Few discussed concurrent psychiatric conditions. Pooling results at 1-3 months post-intervention, BIs compared to passive control slightly reduced symptoms of cannabis use disorder (SMD -0.14 [95% CI -0.26 to -0.01]) and increased the odds of abstinence (OR 1.73 [95% CI 1.13-2.66]). Other outcome results often favored BIs but were not significant. Results of studies comparing types of BIs (k = 8) or BIs to longer interventions (k = 1) are discussed narratively. Quality assessment suggested low to very low-quality evidence. Conclusions This review indicates that BIs targeting non-treatment seeking emerging adults result in significant reductions in symptoms of cannabis use disorder and an increased likelihood of cannabis abstinence, however evidence is of low quality.
```

### Paper 24/44 — `P-4AC52FFBBF`
- **paper_id:** `P-4AC52FFBBF`
- **Title:** Is legalization of recreational cannabis associated with levels of use and cannabis use disorder among youth in the United States? A rapid systematic review
- **Authors:** O'Grady MA, Iverson MG, Suleiman AO, Rhee TG (2024) · **Venue:** European child & adolescent psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 56 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cannabis legalization policies are rapidly changing in the United States. While there are concerns that recreational legalization will negatively affect young people, previous reviews have not provided clear indication of such effects. The purpose of this rapid systematic review was to examine whether recreational legalization was associated with increases in prevalence of cannabis use and use disorder among adolescents and young adults. PubMed/MEDLINE, Embase, Scopus, PsycInfo, Web of Science, Dissertations & Theses Global, the Trip Database, and OpenGrey were searched from date of inception through Marcy 17, 2022 to retrieve all relevant records. English language and human subject filters were applied. Two reviewers screened abstracts and titles, assessed full text articles, and coded the final included articles. Studies including primarily 10- to 19-year-olds were classified as adolescent, and those between 18 and 26 years as young adult. Our search identified 33 research reports (22 with adolescent samples; 14 young adult). For adolescents, ten studies reported no change in use prevalence associated with legalization, six reported a decrease, and seven reported an increase. Among young adults, most studies (8) showed an increase in at least one prevalence measure, four showed no change, and one showed a decrease. Only two adolescent and one young adult study examined cannabis use disorder, both adolescent studies showed an increase, and the young adult showed no change. The majority of studies had risk of bias. Recreational legalization may be associated with increases in prevalence of cannabis use in young adults while results for adolescents are mixed. Policymakers and practitioners should consider appropriate prevention and treatment options for young people.Trial Registration: PROSPERO #CRD42021276984.
```

### Paper 25/44 — `P-FAFC6954A1`
- **paper_id:** `P-FAFC6954A1`
- **Title:** Approach to treatment of mental illness and substance dependence in remote Indigenous communities: results of a mixed methods study
- **Authors:** Nagel T, Robinson G, Condon J, Trauer T (2009) · **Venue:** The Australian journal of rural health
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `rct` | **Citations:** 68 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To develop and evaluate a culturally adapted brief intervention for Indigenous people with chronic mental illness. Design A mixed methods design in which an exploratory phase of qualitative research was followed by a nested randomised controlled trial. Setting Psycho-education resources and a brief intervention, motivational care planning (MCP), were developed and tested in collaboration with aboriginal mental health workers in three remote communities in northern Australia. Participants A total of 49 patients with mental illness and 37 carers were recruited to a randomised controlled trial that compared MCP (n = 24) with a clinical control condition (treatment as usual, n = 25). Intervention The early treatment group received MCP at baseline and the late treatment group received delayed treatment at six months. Main outcome measures The primary outcome was mental health problem severity as measured by the health of the nation outcome scales. Secondary measures of well-being (Kessler 10), life skills, self-management and substance dependence were chosen. Outcome assessments were performed at baseline, six-month, 12-month and 18-month follow up. Results Random effects regression analyses showed significant advantage for the treatment condition in terms of well-being with changes in health of the nation outcome scales (P Conclusions These results suggest that MCP is an effective treatment for Indigenous people with mental illness and provide insight into the experience of mental illness in remote communities.
```

### Paper 26/44 — `P-50E2C16AEB`
- **paper_id:** `P-50E2C16AEB`
- **Title:** Deconstructing the neurobiology of cannabis use disorder
- **Authors:** Ferland JN, Hurd YL (2020) · **Venue:** Nature neuroscience
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 68 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There have been dramatic changes worldwide in the attitudes toward and consumption of recreational and medical cannabis. Cannabinoid receptors, which mediate the actions of cannabis, are abundantly expressed in brain regions known to mediate neural processes underlying reward, cognition, emotional regulation and stress responsivity relevant to addiction vulnerability. Despite debates regarding potential pathological consequences of cannabis use, cannabis use disorder is a clinical diagnosis with high prevalence in the general population and that often has its genesis in adolescence and in vulnerable individuals associated with psychiatric comorbidity, genetic and environmental factors. Integrated information from human and animal studies is beginning to expand insights regarding neurobiological systems associated with cannabis use disorder, which often share common neural characteristics with other substance use disorders, that could inform prevention and treatment strategies.
```

### Paper 27/44 — `P-00AFE4BA7C`
- **paper_id:** `P-00AFE4BA7C`
- **Title:** Multi-ancestry genome-wide association study of cannabis use disorder yields insight into disease biology and public health implications
- **Authors:** Levey DF, Galimberti M, Deak JD, Wendt FR et al. (2023) · **Venue:** Nature genetics
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 134 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
As recreational use of cannabis is being decriminalized in many places and medical use widely sanctioned, there are growing concerns about increases in cannabis use disorder (CanUD), which is associated with numerous medical comorbidities. Here we performed a genome-wide association study of CanUD in the Million Veteran Program (MVP), followed by meta-analysis in 1,054,365 individuals (n cases = 64,314) from four broad ancestries designated by the reference panel used for assignment (European n = 886,025, African n = 123,208, admixed American n = 38,289 and East Asian n = 6,843). Population-specific methods were applied to calculate single nucleotide polymorphism-based heritability within each ancestry. Statistically significant single nucleotide polymorphism-based heritability for CanUD was observed in all but the smallest population (East Asian). We discovered genome-wide significant loci unique to each ancestry: 22 in European, 2 each in African and East Asian, and 1 in admixed American ancestries. A genetically informed causal relationship analysis indicated a possible effect of genetic liability for CanUD on lung cancer risk, suggesting potential unanticipated future medical and psychiatric public health consequences that require further study to disentangle from other known risk factors such as cigarette smoking.
```

### Paper 28/44 — `P-12522E3FC0`
- **paper_id:** `P-12522E3FC0`
- **Title:** Identifying risk-thresholds for the association between frequency of cannabis use and development of cannabis use disorder: A systematic review and meta-analysis
- **Authors:** Robinson T, Ali MU, Easterbrook B, Coronado-Montoya S et al. (2022) · **Venue:** Drug and alcohol dependence
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 59 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Cannabis use disorder (CUD) affects one-in-five cannabis users, presenting a major contributor to cannabis-associated disease burden. Epidemiological data identify the frequency of cannabis use as a risk factor for CUD. This review aimed to determine quantifiable risk-thresholds of the frequency of cannabis use for developing CUD. Methods Systematic search of Medline, EMBASE, PsycInfo, CINAHL, and Web of Science for cohort/case-control studies that assessed the association between frequency of cannabis use and CUD from 2000 to 2022. Effect estimates were converted to risk ratios (RR). A random-effects multi-level multivariate meta-analytic approach was utilized, and sensitivity analyses conducted. Quality of included studies was assessed with the Newcastle Ottawa Scale. Results Six prospective cohort studies were included in this review, drawn from two main source studies. Random-effect modeling showed a significant log-linear dose-response association between the frequency of cannabis use and CUD risk (p Conclusion A limited risk of CUD as a potential outcome of cannabis use exists even at infrequent levels of use, but significantly increases as frequency of use increases. Corresponding information should be conveyed to cannabis users as part of targeted prevention messaging to promote safer cannabis use.
```

### Paper 29/44 — `P-4C56F6B397`
- **paper_id:** `P-4C56F6B397`
- **Title:** Cannabidiol for the treatment of cannabis use disorder: a phase 2a, double-blind, placebo-controlled, randomised, adaptive Bayesian trial
- **Authors:** Freeman TP, Hindocha C, Baio G, Shaban NDC et al. (2020) · **Venue:** The lancet. Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `rct` | **Citations:** 151 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background A substantial and unmet clinical need exists for pharmacological treatment of cannabis use disorders. Cannabidiol could offer a novel treatment, but it is unclear which doses might be efficacious or safe. Therefore, we aimed to identify efficacious doses and eliminate inefficacious doses in a phase 2a trial using an adaptive Bayesian design. Methods We did a phase 2a, double-blind, placebo-controlled, randomised, adaptive Bayesian trial at the Clinical Psychopharmacology Unit (University College London, London, UK). We used an adaptive Bayesian dose-finding design to identify efficacious or inefficacious doses at a-priori interim and final analysis stages. Participants meeting cannabis use disorder criteria from DSM-5 were randomly assigned (1:1:1:1) in the first stage of the trial to 4-week treatment with three different doses of oral cannabidiol (200 mg, 400 mg, or 800 mg) or with matched placebo during a cessation attempt by use of a double-blinded block randomisation sequence. All participants received a brief psychological intervention of motivational interviewing. For the second stage of the trial, new participants were randomly assigned to placebo or doses deemed efficacious in the interim analysis. The primary objective was to identify the most efficacious dose of cannabidiol for reducing cannabis use. The primary endpoints were lower urinary 11-nor-9-carboxy-δ-9-tetrahydrocannabinol (THC-COOH):creatinine ratio, increased days per week with abstinence from cannabis during treatment, or both, evidenced by posterior probabilities that cannabidiol is better than placebo exceeding 0·9. All analyses were done on an intention-to-treat basis. This trial is registered with ClinicalTrials.gov (NCT02044809) and the EU Clinical Trials Register (2013-000361-36). Findings Between May 28, 2014, and Aug 12, 2015 (first stage), 48 participants were randomly assigned to placebo (n=12) and to cannabidiol 200 mg (n=12), 400 mg (n=12), and 800 mg (n=12). At interim analysis, cannabidiol 200 mg was eliminated from the trial as an inefficacious dose. Between May 24, 2016, and Jan 12, 2017 (second stage), randomisation continued and an additional 34 participants were allocated (1:1:1) to cannabidiol 400 mg (n=12), cannabidiol 800 mg (n=11), and placebo (n=11). At final analysis, cannabidiol 400 mg and 800 mg exceeded primary endpoint criteria (0·9) for both primary outcomes. For urinary THC-COOH:creatinine ratio, the probability of being the most efficacious dose compared with placebo given the observed data was 0·9995 for cannabidiol 400 mg and 0·9965 for cannabidiol 800 mg. For days with abstinence from cannabis, the probability of being the most efficacious dose compared with placebo given the observed data was 0·9966 for cannabidiol 400 mg and 0·9247 for cannabidiol 800 mg. Compared with placebo, cannabidiol 400 mg decreased THC-COOH:creatinine ratio by -94·21 ng/mL (95% interval estimate -161·83 to -35·56) and increased abstinence from cannabis by 0·48 days per week (0·15 to 0·82). Compared with placebo, cannabidiol 800 mg decreased THC-COOH:creatinine ratio by -72·02 ng/mL (-135·47 to -19·52) and increased abstinence from cannabis by 0·27 days per week (-0·09 to 0·64). Cannabidiol was well tolerated, with no severe adverse events recorded, and 77 (94%) of 82 participants completed treatment. Interpretation In the first randomised clinical trial of cannabidiol for cannabis use disorder, cannabidiol 400 mg and 800 mg were safe and more efficacious than placebo at reducing cannabis use. Funding Medical Research Council.
```

### Paper 30/44 — `P-E523743B66`
- **paper_id:** `P-E523743B66`
- **Title:** Early evidence of the impact of cannabis legalization on cannabis use, cannabis use disorder, and the use of other substances: Findings from state policy evaluations
- **Authors:** Smart R, Pacula RL (2019) · **Venue:** The American journal of drug and alcohol abuse
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `public_health` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 223 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: The past decade has seen unprecedented shifts in the cannabis policy environment, and the public health impacts of these changes will hinge on how they affect patterns of cannabis use and the use and harms associated with other substances. Objectives: To review existing research on how state cannabis policy impacts substance use, emphasizing studies using methods for causal inference and highlighting gaps in our understanding of policy impacts on evolving cannabis markets. Methods: Narrative review of quasi-experimental studies for how medical cannabis laws (MCLs) and recreational cannabis laws (RCLs) affect cannabis use and use disorders, as well as the use of or harms from alcohol, opioids, and tobacco. Results: Research suggests MCLs increase adult but not adolescent cannabis use, and provisions of the laws associated with less regulated supply may increase adult cannabis use disorders. These laws may reduce some opioid-related harms, while their impacts on alcohol and tobacco use remain uncertain. Research on RCLs is just emerging, but findings suggest little impact on the prevalence of adolescent cannabis use, potential increases in college student use, and unknown effects on other substance use. Conclusions: Research on how MCLs influence cannabis use has advanced our understanding of the importance of heterogeneity in policies, populations, and market dynamics, but studies of how MCLs relate to other substance use often ignore these factors. Understanding effects of cannabis laws requires greater attention to differences in short- versus long-term effects of the laws, nuances of policies and patterns of consumption, and careful consideration of appropriate control groups.
```

### Paper 31/44 — `P-C60A55FACE`
- **paper_id:** `P-C60A55FACE`
- **Title:** An improved brief measure of cannabis misuse: the Cannabis Use Disorders Identification Test-Revised (CUDIT-R)
- **Authors:** Adamson SJ, Kay-Lambkin FJ, Baker AL, Lewin TJ et al. (2010) · **Venue:** Drug and alcohol dependence
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 724 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Cannabis is widely used and significant problems are associated with heavier consumption. When a cannabis misuse screening tool, the CUDIT, was originally published it was noted that although it performed well there was concern about individual items. Methods 144 patients enrolled in a clinical trial for concurrent depression and substance misuse were administered an expanded CUDIT, containing the original 10 items and 11 candidate replacement items. All patients were assessed for a current cannabis use disorder with the SCID. Results A revised CUDIT-R was developed containing 8 items, two each from the domains of consumption, cannabis problems (abuse), dependence, and psychological features. Although the psychometric adequacy of the original CUDIT was confirmed, the CUDIT-R was shorter and had equivalent or superior psychometric properties. High sensitivity (91%) and specificity (90%) were achieved. Conclusions The 8-item CUDIT-R has improved performance over the original scale and appears well suited to the task of screening for problematic cannabis use. It may also have potential as a brief routine outcome measure.
```

### Paper 32/44 — `P-A562C397C4`
- **paper_id:** `P-A562C397C4`
- **Title:** Motivational Interviewing for Cannabis Use Disorders: A Systematic Review and Meta-Analysis
- **Authors:** Calomarde-Gómez C, Jiménez-Fernández B, Balcells-Oliveró M, Gual A et al. (2021) · **Venue:** European addiction research
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 42 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Cannabis is one of the most used drugs worldwide. There is no gold standard treatment for cannabis use disorder (CUD). Motivational interviewing (MI) has shown efficacy in some substance use disorders. Therefore, a systematic review was conducted to assess the effectiveness of MI in CUD. Methods Randomized controlled trials or open-label studies published until September 2019 from 3 different databases (Pubmed, Scopus, and PsycINFO) were included, following the PRISMA guidelines and a predetermined set of criteria for article selection. Meta-analyses were conducted. The end point was determined as month 3, and 4 outcomes were analysed (abstinence rates, reduction in frequency of use, reduction in quantity of use, and reduction in cannabis use disorder symptoms) in 2 populations (adolescents and adults). Results Forty studies were identified, of which 24 were performed in adults and 16 in adolescents. MI showed efficacy in achieving abstinence in both adults (odds ratio [OR] = 3.84, 95% confidence interval [CI] 2.40-6.16, p Conclusions MI is an effective intervention to reduce cannabis use and achieve abstinence, especially among adults and patients with no prior history of psychotic disorder. Further investigation is needed to assess the effect on CUD symptoms. MI should be included in guidelines for treating cannabis use disorder as one of the essential psychological interventions.
```

### Paper 33/44 — `P-C49E0E87DF`
- **paper_id:** `P-C49E0E87DF`
- **Title:** Preliminary in vivo evidence of lower hippocampal synaptic density in cannabis use disorder
- **Authors:** D'Souza DC, Radhakrishnan R, Naganawa M, Ganesh S et al. (2021) · **Venue:** Molecular psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 49 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cannabis is one of the most commonly and widely used psychoactive drugs. The rates of cannabis misuse have been increasing. Therefore, understanding the effects of cannabis use on the brain is important. Adolescent and adult rodents exposed to repeated administration of cannabinoids show persistent microstructural changes in the hippocampus both pre- and post-synaptically. Whether similar alterations exist in human cannabis users, has not yet been demonstrated in vivo. Positron emission tomography (PET) and [ 11 C]UCB-J, a radioligand for the synaptic vesicle glycoprotein 2A (SV2A), were used to study hippocampal synaptic integrity in vivo in an equal number (n = 12) of subjects with DSM-5 cannabis use disorder (CUD) and matched healthy controls (HC). Arterial sampling was used to measure plasma input function. [11C]UCB-J binding potential (BP ND ) was estimated using a one-tissue (1T) compartment model with centrum semiovale as the reference region. Hippocampal function was assessed using a verbal memory task. Relative to HCs, CUDs showed significantly lower [ 11 C]UCB-J BP ND in the hippocampus (~10%, p = 0.008, effect size 1.2) and also performed worse on the verbal memory task. These group differences in hippocampal BP ND persisted after correction for volume differences (p = 0.013), and correction for both age and volume (p = 0.03). We demonstrate, for the first time, in vivo evidence of lower hippocampal synaptic density in cannabis use disorder. These results are consistent with the microstructural findings from experimental studies with cannabinoids in animals, and studies of hippocampal macrostructure in human with CUD. Whether the lower hippocampal synaptic density resolves with abstinence warrants further study.
```

### Paper 34/44 — `P-CA030FC465`
- **paper_id:** `P-CA030FC465`
- **Title:** An evaluation of the history of a marijuana withdrawal syndrome in a large population
- **Authors:** Wiesbeck GA, Schuckit MA, Kalmijn JA, Tipp JE et al. (1996) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 82 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Case reports and laboratory research indicate the existence of a cannabis withdrawal syndrome. However, the data tell us little about the prevalence and clinical characteristics of a marijuana withdrawal syndrome in people who have used the drug but who did not enter treatment for cannabis dependence. Face-to-face semi-structured interviews applying standard diagnostic criteria were used in the present study to gather data from 5611 men and women, recruited between 1991 and 1995 through the Collaborative Study of the Genetics of Alcoholism (COGA). Almost 41% of the sample had no history of marijuana use (Group 1), 28% had consumed this drug less than 21 times in any single year (Group 2), and 31% used it at least that frequently (Groups 3 and 4). Almost 16% of the more frequent marijuana users related a history of a marijuana withdrawal syndrome, and these Group 4 subjects had used the drug almost daily for an average of almost 70 months. The typical withdrawal symptoms included "nervous, tense, restlessness", "sleep disturbance" and "appetite change". While Group 4 subjects were more likely to have developed dependence on most types of drugs, even when alcohol and drug use patterns were statistically taken into account, marijuana use was still significantly related to a self-report of a history of marijuana withdrawal.
```

### Paper 35/44 — `P-DE853C4F52`
- **paper_id:** `P-DE853C4F52`
- **Title:** Prevalence of Cannabis Withdrawal Symptoms Among People With Regular or Dependent Use of Cannabinoids: A Systematic Review and Meta-analysis
- **Authors:** Bahji A, Stephenson C, Tyo R, Hawken ER et al. (2020) · **Venue:** JAMA network open
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 102 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance Cannabis withdrawal syndrome (CWS)-a diagnostic indicator of cannabis use disorder-commonly occurs on cessation of heavy and prolonged cannabis use. To date, the prevalence of CWS syndrome has not been well described, nor have the factors potentially associated with CWS. Objectives To estimate the prevalence of CWS among individuals with regular or dependent use of cannabinoids and identify factors associated with CWS. Data sources A search of literature from database inception to June 19, 2019, was performed using MEDLINE, Embase, PsycINFO, Web of Science, the Cumulative Index to Nursing and Allied Health Literature, ProQuest, Allied and Complementary Medicine, and Psychiatry online, supplemented by manual searches of reference lists of included articles. Study selection Articles were included if they (1) were published in English, (2) reported on individuals with regular use of cannabinoids or cannabis use disorder as a primary study group, (3) reported on the prevalence of CWS or CWS symptoms using a validated instrument, (4) reported the prevalence of CWS, and (5) used an observational study design (eg, cohort or cross-sectional). Data extraction and synthesis All abstracts, full-text articles, and other sources were reviewed, with data extracted in duplicate. Cannabis withdrawal syndrome prevalence was estimated using a random-effects meta-analysis model, alongside stratification and meta-regression to characterize heterogeneity. Main outcomes and measures Cannabis withdrawal syndrome prevalence was reported as a percentage with 95% CIs. Results Of 3848 unique abstracts, 86 were selected for full-text review, and 47 studies, representing 23 518 participants, met all inclusion criteria. Of 23 518 participants included in the analysis, 16 839 were white (72%) and 14 387 were men (69%); median (SD) age was 29.9 (9.0) years. The overall pooled prevalence of CWS was 47% (6469 of 23 518) (95% CI, 41%-52%), with significant heterogeneity between estimates (I2 = 99.2%). When stratified by source, the prevalence of CWS was 17% (95% CI, 13%-21%) in population-based samples, 54% in outpatient samples (95% CI, 48%-59%), and 87% in inpatient samples (95% CI, 79%-94%), which were significantly different (P Conclusions and relevance These findings suggest that cannabis withdrawal syndrome appears to be prevalent among regular users of cannabis. Clinicians should be aware of the prevalence of CWS in order to counsel patients and support individuals who are reducing their use of cannabis.
```

### Paper 36/44 — `P-1C807129D4`
- **paper_id:** `P-1C807129D4`
- **Title:** Pharmacotherapies for cannabis dependence
- **Authors:** Nielsen S, Gowing L, Sabioni P, Le Foll B (2019) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 53 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Globally, cannabis use is prevalent and widespread. There are currently no pharmacotherapies approved for treatment of cannabis use disorders.This is an update of a Cochrane Review first published in the Cochrane Library in Issue 12, 2014. Objectives To assess the effectiveness and safety of pharmacotherapies as compared with each other, placebo or no pharmacotherapy (supportive care) for reducing symptoms of cannabis withdrawal and promoting cessation or reduction of cannabis use. Search methods We updated our searches of the following databases to March 2018: the Cochrane Central Register of Controlled Trials (CENTRAL), MEDLINE, Embase, PsycINFO and Web of Science. Selection criteria Randomised controlled trials (RCTs) and quasi-RCTs involving the use of medications to treat cannabis withdrawal or to promote cessation or reduction of cannabis use, or both, in comparison with other medications, placebo or no medication (supportive care) in people diagnosed as cannabis dependent or who were likely to be dependent. Data collection and analysis We used standard methodological procedures expected by Cochrane. Main results We included 21 RCTs involving 1755 participants: 18 studies recruited adults (mean age 22 to 41 years); three studies targeted young people (mean age 20 years). Most (75%) participants were male. The studies were at low risk of performance, detection and selective outcome reporting bias. One study was at risk of selection bias, and three studies were at risk of attrition bias.All studies involved comparison of active medication and placebo. The medications were diverse, as were the outcomes reported, which limited the extent of analysis.Abstinence at end of treatment was no more likely with Δ 9 -tetrahydrocannabinol (THC) preparations than with placebo (risk ratio (RR) 0.98, 95% confidence interval (CI) 0.64 to 1.52; 305 participants; 3 studies; moderate-quality evidence). For selective serotonin reuptake inhibitor (SSRI) antidepressants, mixed action antidepressants, anticonvulsants and mood stabilisers, buspirone and N-acetylcysteine, there was no difference in the likelihood of abstinence at end of treatment compared to placebo (low- to very low-quality evidence).There was qualitative evidence of reduced intensity of withdrawal symptoms with THC preparations compared to placebo. For other pharmacotherapies, this outcome was either not examined, or no significant differences was reported.Adverse effects were no more likely with THC preparations (RR 1.02, 95% CI 0.89 to 1.17; 318 participants; 3 studies) or N-acetylcysteine (RR 0.94, 95% CI 0.71 to 1.23; 418 participants; 2 studies) compared to placebo (moderate-quality evidence). For SSRI antidepressants, mixed action antidepressants, buspirone and N-acetylcysteine, there was no difference in adverse effects compared to placebo (low- to very low-quality evidence).There was no difference in the likelihood of withdrawal from treatment due to adverse effects with THC preparations, SSRIs antidepressants, mixed action antidepressants, anticonvulsants and mood stabilisers, buspirone and N-acetylcysteine compared to placebo (low- to very low-quality evidence).There was no difference in the likelihood of treatment completion with THC preparations, SSRI antidepressants, mixed action antidepressants and buspirone compared to placebo (low- to very low-quality evidence) or with N-acetylcysteine compared to placebo (RR 1.06, 95% CI 0.93 to 1.21; 418 participants; 2 studies; moderate-quality evidence). Anticonvulsants and mood stabilisers appeared to reduce the likelihood of treatment completion (RR 0.66, 95% CI 0.47 to 0.92; 141 participants; 3 studies; low-quality evidence).Available evidence on gabapentin (anticonvulsant), oxytocin (neuropeptide) and atomoxetine was insufficient for estimates of effectiveness. Authors' conclusions There is incomplete evidence for all of the pharmacotherapies investigated, and for many outcomes the quality of the evidence was low or very low. Findings indicate that SSRI antidepressants, mixed action antidepressants, bupropion, buspirone and atomoxetine are probably of little value in the treatment of cannabis dependence. Gi
```

### Paper 37/44 — `P-5B60D10DD5`
- **paper_id:** `P-5B60D10DD5`
- **Title:** Quantity of delta-9-tetrahydrocannabinol consumption and cannabis use disorder among daily cannabis consumers
- **Authors:** Borodovsky JT, Hasin DS, Wall M, Struble CA et al. (2025) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `public_health` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 19 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background and aims Amid escalating cannabis legalization and daily consumption in the United States (US), determining the risk of cannabis use disorder (CUD) and relevant consequences among daily consumers has become a public health priority. Understanding these risks requires valid assessment of the daily quantity of delta-9-tetrahydrocannabinol (THC) consumed and its relation to consequences. This study characterized daily cannabis consumption using a new method for estimating milligrams of THC (mgTHC), and examined the relationship between daily mgTHC and CUD severity in a large national sample of daily consumers. Design, setting and participants US adult (aged 18+ years) daily cannabis consumers (n = 4134) completed a comprehensive online survey of cannabis consumption patterns (e.g. frequency, quantity, product types, potencies, administration methods) and Diagnostic and Statistical Manual of Mental Disorders, 5th edition (DSM-5) CUD criteria. Measurements The primary exposure was past-week daily mgTHC consumption, calculated from survey responses to queries about product type, amount and potency consumed and including adjustments for puff size and loss of THC from specific methods of administration. The primary outcomes were (1) number of CUD criteria (range = 0-11) and (2) CUD severity categories: none, mild, moderate, severe. Findings Median daily consumption was ~130 mgTHC, with substantial variability (25% ≤ 50 mg and 25% ≥ 290 mg). On average, participants endorsed 2.5 CUD criteria, and 65% met criteria for CUD (39% mild, 18% moderate, 8% severe). Greater daily mgTHC predicted higher CUD criteria count [beta log(mgTHC) = 0.50, 95% confidence interval (CI) = 0.267-0.734] and higher odds of mild [log odds ratio (logOR) = 0.238, 95% CI = 0.184-0.292], moderate (logOR = 0.303, 95% CI = 0.232-0.374) or severe (logOR = 0.335, 95% CI = 0.236-0.435) CUD. Conclusions Among daily consumers of cannabis, there appears to be a positive relationship between the daily quantity of cannabis consumed (measured in milligrams of delta-9-tetrahydrocannabinol) and both the risk and severity of cannabis use disorder.
```

### Paper 38/44 — `P-18359D60E4`
- **paper_id:** `P-18359D60E4`
- **Title:** Complex cannabis use patterns: Associations with cannabis consequences and cannabis use disorder symptomatology
- **Authors:** Gunn RL, Aston ER, Sokolovsky AW, White HR et al. (2020) · **Venue:** Addictive behaviors
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `historical` | **Citations:** 67 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Historically, cannabis researchers have assumed a single mode and product of cannabis (e.g., smoking plant). However, patterns of use, products (e.g., concentrates, edibles), and modes (e.g. blunts, vaporizers) are diversifying. This study sought to: 1) classify cannabis users into groups based on their use of the full range of cannabis products, and 2) examine user group differences on demographics, cannabis consequences and cannabis use disorder (CUD) symptomatology. Methods In a sample of college students (data collected in Fall 2017), who used cannabis in the past year (N = 1390), latent class analysis (LCA) was used to characterize cannabis users. We then added demographic characteristics, cannabis consequences, and CUD symptomatology scores separately to LCA models to examine class differences. Results Five unique classes emerged: high-frequency all-product users, high-frequency plant/moderate-frequency edible and concentrate users, low-frequency plant users, moderate-frequency plant and edible users, and low-frequency edible users. Demographic characteristics, cannabis consequences, and CUD symptomatology differed across classes characterized by frequency as well as product. Conclusions Results reflect the increasing variety of cannabis products, modes, and use patterns among college students. In this sample, frequency of use remains a strong predictor of cannabis-related consequences, in addition to type of product. As variation in cannabis use patterns continue to evolve, it is essential for researchers to conduct comprehensive assessments.
```

### Paper 39/44 — `P-B0AFCD5880`
- **paper_id:** `P-B0AFCD5880`
- **Title:** Psychosocial interventions for cannabis use disorder
- **Authors:** Gates PJ, Sabioni P, Copeland J, Le Foll B et al. (2016) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 174 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Cannabis use disorder is the most commonly reported illegal substance use disorder in the general population; although demand for assistance from health services is increasing internationally, only a minority of those with the disorder seek professional assistance. Treatment studies have been published, but pressure to establish public policy requires an updated systematic review of cannabis-specific treatments for adults. Objectives To evaluate the efficacy of psychosocial interventions for cannabis use disorder (compared with inactive control and/or alternative treatment) delivered to adults in an out-patient or community setting. Search methods We searched the Cochrane Central Register of Controlled Trials (CENTRAL; 2015, Issue 6), MEDLINE, EMBASE, PsycINFO, the Cumulaive Index to Nursing and Allied Health Literature (CINAHL) and reference lists of articles. Searched literature included all articles published before July 2015. Selection criteria All randomised controlled studies examining a psychosocial intervention for cannabis use disorder (without pharmacological intervention) in comparison with a minimal or inactive treatment control or alternative combinations of psychosocial interventions. Data collection and analysis We used standard methodological procedures as expected by The Cochrane Collaboration. Main results We included 23 randomised controlled trials involving 4045 participants. A total of 15 studies took place in the United States, two in Australia, two in Germany and one each in Switzerland, Canada, Brazil and Ireland. Investigators delivered treatments over approximately seven sessions (range, one to 14) for approximately 12 weeks (range, one to 56).Overall, risk of bias across studies was moderate, that is, no trial was at high risk of selection bias, attrition bias or reporting bias. Further, trials included a large total number of participants, and each trial ensured the fidelity of treatments provided. In contrast, because of the nature of the interventions provided, participant blinding was not possible, and reports of researcher blinding often were unclear or were not provided. Half of the reviewed studies included collateral verification or urinalysis to confirm self report data, leading to concern about performance and detection bias. Finally, concerns of other bias were based on relatively consistent lack of assessment of non-cannabis substance use or use of additional treatments before or during the trial period.A subset of studies provided sufficient detail for comparison of effects of any intervention versus inactive control on primary outcomes of interest at early follow-up (median, four months). Results showed moderate-quality evidence that approximately seven out of 10 intervention participants completed treatment as intended (effect size (ES) 0.71, 95% confidence interval (CI) 0.63 to 0.78, 11 studies, 1424 participants), and that those receiving psychosocial intervention used cannabis on fewer days compared with those given inactive control (mean difference (MD) 5.67, 95% CI 3.08 to 8.26, six studies, 1144 participants). In addition, low-quality evidence revealed that those receiving intervention were more likely to report point-prevalence abstinence (risk ratio (RR) 2.55, 95% CI 1.34 to 4.83, six studies, 1166 participants) and reported fewer symptoms of dependence (standardised mean difference (SMD) 4.15, 95% CI 1.67 to 6.63, four studies, 889 participants) and cannabis-related problems compared with those given inactive control (SMD 3.34, 95% CI 1.26 to 5.42, six studies, 2202 participants). Finally, very low-quality evidence indicated that those receiving intervention reported using fewer joints per day compared with those given inactive control (SMD 3.55, 95% CI 2.51 to 4.59, eight studies, 1600 participants). Notably, subgroup analyses found that interventions of more than four sessions delivered over longer than one month (high intensity) produced consistently improved outcomes (particularly in terms of cannabis use frequency and severity of dependence) in the short term as compared with low-intensity interventions.The most consistent evidence supports the use of cogni
```

### Paper 40/44 — `P-070D189844`
- **paper_id:** `P-070D189844`
- **Title:** Brain structural changes in cannabis dependence: association with MAGL
- **Authors:** Manza P, Yuan K, Shokri-Kojori E, Tomasi D et al. (2020) · **Venue:** Molecular psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 43 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cannabis use is rising, yet there is poor understanding of biological processes that might link chronic cannabis use to brain structural abnormalities. To lend insight into this topic, we examined white matter microstructural integrity and gray matter cortical thickness/density differences between 89 individuals with cannabis dependence (CD) and 89 matched controls (64 males, 25 females in each group) from the Human Connectome Project. We tested whether cortical patterns for expression of genes relevant for cannabinoid signaling (from Allen Human Brain Atlas postmortem tissue) were associated with spatial patterns of cortical thickness/density differences in CD. CD had lower fractional anisotropy than controls in white matter bundles innervating posterior cingulate and parietal cortex, basal ganglia, and temporal cortex. The CD group also had significantly less gray matter thickness and density in precuneus, relative to controls. Sibling-pair analysis found support for causal and graded liability effects of cannabis on precuneus structure. Spatial patterns of gray matter differences in CD were significantly associated with regional differences in monoacylglycerol lipase (MAGL) expression in postmortem brain tissue, such that regions with higher MAGL expression (but not fatty-acid amide hydrolase or FAAH) were more vulnerable to cortical thinning. In sum, chronic cannabis use is associated with structural differences in white and gray matter, which was most prominent in precuneus and associated white matter tracts. Regions with high MAGL expression, and therefore with potentially physiologically restricted endogenous cannabinoid signaling, may be more vulnerable to the effects of chronic cannabis use on cortical thickness.
```

### Paper 41/44 — `P-A28AF3BEC8`
- **paper_id:** `P-A28AF3BEC8`
- **Title:** Genome-wide Association Study of Cannabis Dependence Severity, Novel Risk Variants, and Shared Genetic Risks
- **Authors:** Sherva R, Wang Q, Kranzler H, Zhao H et al. (2016) · **Venue:** JAMA psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `genetics_gwas` | **Citations:** 135 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance Cannabis dependence (CAD) is a serious problem worldwide and is of growing importance in the United States because cannabis is increasingly available legally. Although genetic factors contribute substantially to CAD risk, at present no well-established specific genetic risk factors for CAD have been elucidated. Objective To report findings for DSM-IV CAD criteria from association analyses performed in large cohorts of African American and European American participants from 3 studies of substance use disorder genetics. Design, setting, and participants This genome-wide association study for DSM-IV CAD criterion count was performed in 3 independent substance dependence cohorts (the Yale-Penn Study, Study of Addiction: Genetics and Environment [SAGE], and International Consortium on the Genetics of Heroin Dependence [ICGHD]). A referral sample and volunteers recruited in the community and from substance abuse treatment centers included 6000 African American and 8754 European American participants, including some from small families. Participants from the Yale-Penn Study were recruited from 2000 to 2013. Data were collected for the SAGE trial from 1990 to 2007 and for the ICGHD from 2004 to 2009. Data were analyzed from January 2, 2013, to November 9, 2015. Main outcomes and measures Criterion count for DSM-IV CAD. Results Among the 14 754 participants, 7879 were male, 6875 were female, and the mean (SD) age was 39.2 (10.2) years. Three independent regions with genome-wide significant single-nucleotide polymorphism associations were identified, considering the largest possible sample. These included rs143244591 (β = 0.54, P = 4.32 × 10-10 for the meta-analysis) in novel antisense transcript RP11-206M11.7;rs146091982 (β = 0.54, P = 1.33 × 10-9 for the meta-analysis) in the solute carrier family 35 member G1 gene (SLC35G1); and rs77378271 (β = 0.29, P = 2.13 × 10-8 for the meta-analysis) in the CUB and Sushi multiple domains 1 gene (CSMD1). Also noted was evidence of genome-level pleiotropy between CAD and major depressive disorder and for an association with single-nucleotide polymorphisms in genes associated with schizophrenia risk. Several of the genes identified have functions related to neuronal calcium homeostasis or central nervous system development. Conclusions and relevance These results are the first, to our knowledge, to identify specific CAD risk alleles and potential genetic factors contributing to the comorbidity of CAD with major depression and schizophrenia.
```

### Paper 42/44 — `P-527384B8C2`
- **paper_id:** `P-527384B8C2`
- **Title:** The prevalence and clinical correlates of cannabis use and cannabis use disorder among patients with bipolar disorder: A systematic review with meta-analysis and meta-regression
- **Authors:** Pinto JV, Medeiros LS, Santana da Rosa G, Santana de Oliveira CE et al. (2019) · **Venue:** Neuroscience and biobehavioral reviews
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 60 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Bipolar disorder (BD) is commonly associated with comorbidities, especially substance use disorders. In light of this, the present review aimed to investigate the prevalence and clinical correlates of cannabis use in BD. Studies evaluating the prevalence of cannabis use among patients with BD and studies reporting a dichotomous sample of patients with cannabis use compared to those without the use were included. Meta-analyses using random-effects models were performed, and sources of heterogeneity were explored using meta-regression. The search resulted in 2918 publications, of which 53 were included. The prevalence of cannabis use was 24% (95%CI:18-29; k = 35; n = 51,756). Cannabis use was significantly associated with being younger, male, and single; having fewer years of education and an earlier onset of affective symptoms; and lifetime psychotic symptoms, suicide attempts, and use of tobacco, alcohol, and other substances. In conclusion, cannabis use present in almost one-quarter of patients with BD and is associated with factors that are highly relevant for both clinical practice and public health.
```

### Paper 43/44 — `P-218BA30FCD`
- **paper_id:** `P-218BA30FCD`
- **Title:** Dronabinol for the treatment of cannabis dependence: a randomized, double-blind, placebo-controlled trial
- **Authors:** Levin FR, Mariani JJ, Brooks DJ, Pavlicova M et al. (2011) · **Venue:** Drug and alcohol dependence
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Cannabis Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `rct` | **Citations:** 154 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cannabis dependence is a substantial public health problem. Behavioral treatments have shown promise, but there are no effective medications for cannabis dependence. The purpose of this study was to evaluate the safety and efficacy of dronabinol, a synthetic form of delta-9-tetrahydrocannabinol, a naturally occurring pharmacologically active component of marijuana, in treating cannabis dependence. 156 cannabis-dependent adults were enrolled in a randomized, double-blind, placebo-controlled, 12-week trial. After a 1-week placebo lead-in phase, participants were randomized to receive dronabinol 20mg twice a day or placebo. Doses were maintained until the end of week 8 and then tapered off over 2 weeks. All participants received weekly motivational enhancement and relapse prevention therapy. Marijuana use was assessed using the timeline follow back method. There was no significant difference between treatment groups in the proportion of participants who achieved 2 weeks of abstinence at the end of the maintenance phase (dronabinol: 17.7%; placebo: 15.6%). Although both groups showed a reduction in marijuana use over time, there were no differences between the groups. Treatment retention was significantly higher at the end of the maintenance phase on dronabinol (77%), compared to placebo (61%) (P=.02), and withdrawal symptoms were significantly lower on dronabinol than placebo (P=.02). This is the first trial using an agonist substitution strategy for treatment of cannabis dependence. Dronabinol showed promise, it was well-tolerated, and improved treatment retention and withdrawal symptoms. Future trials might test higher doses, combinations of dronabinol with other medications with complementary mechanisms, or with more potent behavioral interventions.
```

### Paper 44/44 — `P-8A33284439`
- **paper_id:** `P-8A33284439`
- **Title:** Predicting Self-Medication with Cannabis in Young Adults with Hazardous Cannabis Use
- **Authors:** Wallis D, Coatsworth JD, Mennis J, Riggs NR et al. (2022) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Cannabis Use Disorder)
- **Discipline Hint:** `public_health` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 61 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Using cannabis to reduce psychological and physical distress, referred to as self-medication, is a significant risk factor for cannabis use disorder. To better understand this high-risk behavior, a sample of 290 young adults (ages 18-25; 45.6% female) were recruited from two U.S. universities in January and February of 2020 to complete a survey about their cannabis use and self-medication. Results: seventy-six percent endorsed using cannabis to reduce problems such as anxiety, sleep, depression, pain, loneliness, social discomfort, and concentration. When predicting reasons for self-medication with cannabis, logistic regression models showed that lower CUDIT-R scores, experiencing withdrawal, living in a state where cannabis was illegal, and being female were all associated with higher rates of self-medication. Withdrawal symptoms were tested to predict self-medication with cannabis, and only insomnia and loss of appetite were significant predictors. To further explore why young adults self-medicate, each of the original predictors were regressed on seven specified reasons for self-medication. Young adults experiencing withdrawal were more likely to self-medicate for pain. Participants living where cannabis is legal were less likely to self-medicate for anxiety and depression. Living where cannabis is illegal also significantly predicted self-medicating for social discomfort-though the overall model predicting social discomfort was statistically non-significant. Finally, female participants were more likely to self-medicate for anxiety. These results suggest widespread self-medication among young adults with likely CUD and underscore the complexity of their cannabis use. The findings have implications for understanding why young adults use cannabis in relation to psychological and physical distress and for accurately treating young adults with cannabis use disorder.
```
