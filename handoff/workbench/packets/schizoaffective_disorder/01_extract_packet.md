# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`schizoaffective_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/schizoaffective_disorder/01_extractions.json`
- **Papers in Packet:** 28 (including 16 scouted landmarks) across 11 disciplines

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

# TARGET DIAGNOSIS: Schizoaffective Disorder (`schizoaffective_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `psychotic` | **Prevalence:** ~0.2–0.3% lifetime
- **DSM-5-TR:** F25.x | **ICD-11:** 6A21 | **HiTOP:** Thought Disorder / Internalizing
- **Summary:** Co-occurring mood episodes and schizophrenia-criterion psychosis with a period of psychosis alone; notorious for low inter-rater reliability and challenging the Kraepelinian dichotomy.
- **Total Corpus Surveyed:** 60 works | **Core Packet:** 28 works across 11 disciplines
- **Relevance Mix:** background_conceptual: 2, comorbidity_interface: 17, core_primary: 9
- **Discipline Mix:** Clinical Psychology: 3, Cognitive Psychology & Science: 1, Epidemiology: 2, Genetics & Genomics: 2, History of Psychiatry: 2, Lived Experience & Mad Studies: 2, Neuroscience: 2, Philosophy of Psychiatry: 2, Psychiatry & Clinical Medicine: 9, Psychopharmacology: 2, Sociology: 1

Write ONLY the valid JSON array to: `outputs/schizoaffective_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/28 — `P-D8063E9DFF`
- **paper_id:** `P-D8063E9DFF`
- **Title:** Cognitive behavioural therapy (group) for schizophrenia
- **Authors:** Giuseppe Guaiana, Massimiliano Abbatecola, Ghazaleh Aali, Federica Tarantino et al. (2022) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (schizophrenia) with secondary mention)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Schizophrenia is a disabling psychotic disorder characterised by positive symptoms of delusions, hallucinations, disorganised speech and behaviour; and negative symptoms such as affective flattening and lack of motivation. Cognitive behavioural therapy (CBT) is a psychological intervention that aims to change the way in which a person interprets and evaluates their experiences, helping them to identify and link feelings and patterns of thinking that underpin distress. CBT models targeting symptoms of psychosis (CBTp) have been developed for many mental health conditions including schizophrenia. CBTp has been suggested as a useful add-on therapy to medication for people with schizophrenia. While CBT for people with schizophrenia was mainly developed as an individual treatment, it is expensive and a group approach may be more cost-effective. Group CBTp can be defined as a group intervention targeting psychotic symptoms, based on the cognitive behavioural model. In group CBTp, people work collaboratively on coping with distressing hallucinations, analysing evidence for their delusions, and developing problem-solving and social skills. However, the evidence for effectiveness is far from conclusive. OBJECTIVES: To investigate efficacy and acceptability of group CBT applied to psychosis compared with standard care or other psychosocial interventions, for people with schizophrenia or schizoaffective disorder. SEARCH METHODS: On 10 February 2021, we searched the Cochrane Schizophrenia Group's Study-Based Register of Trials, which is based on CENTRAL, MEDLINE, Embase, four other databases and two trials registries. We handsearched the reference lists of relevant papers and previous systematic reviews and contacted experts in the field for supplemental data. SELECTION CRITERIA: We selected randomised controlled trials allocating adults with schizophrenia to receive either group CBT for schizophrenia, compared with standard care, or any other psychosocial intervention (group or individual). DATA COLLECTION AND ANALYSIS: We complied with Cochrane recommended standard of conduct for data screening and collection. Where possible, we calculated risk ratio (RR) and 95% confidence interval (CI) for binary data and mean difference (MD) and 95% CI for continuous data. We used a random-effects model for analyses. We assessed risk of bias for included studies and created a summary of findings table using GRADE. MAIN RESULTS: The review includes 24 studies (1900 participants). All studies compared group CBTp with treatments that a person with schizophrenia would normally receive in a standard mental health service (standard care) or any other psychosocial intervention (group or individual). None of the studies compared group CBTp with individual CBTp. Overall risk of bias within the trials was moderate to low. We found no studies reporting data for our primary outcome of clinically important change. With regard to numbers of participants leaving the study early, group CBTp has little or no effect compared to standard care or other psychosocial interventions (RR 1.22, 95% CI 0.94 to 1.59; studies = 13, participants = 1267; I2 = 9%; low-certainty evidence). Group CBTp may have some advantage over standard care or other psychosocial interventions for overall mental state at the end of treatment for endpoint scores on the Positive and Negative Syndrome Scale (PANSS) total (MD -3.73, 95% CI -4.63 to -2.83; studies = 12, participants = 1036; I2 = 5%; low-certainty evidence). Group CBTp seems to have little or no effect on PANSS positive symptoms (MD -0.45, 95% CI -1.30 to 0.40; studies =8, participants = 539; I2 = 0%) and on PANSS negative symptoms scores at the end of treatment (MD -0.73, 95% CI -1.68 to 0.21; studies = 9, participants = 768; I2 = 65%). Group CBTp seems to have an advantage over standard care or other psychosocial interventions on global functioning measured by Global Assessment of Functioning (GAF; MD -3.61, 95% CI -6.37 to -0.84; studies = 5, participants = 254; I2 = 0%; moderate-certainty evidence), Personal and Social Performance Scale (PSP; MD 3.30, 95% CI 2.00 to 4.60; studies = 1, participants = 100), and Social D
```

### Paper 2/28 — `P-F9EA977B7C`
- **paper_id:** `P-F9EA977B7C`
- **Title:** Cognitive Behavioural Therapy for Psychosis: A Health Technology Assessment
- **Authors:** Health Quality Ontario (2018) · **Venue:** Ontario health technology assessment series
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (psychosis) with secondary mention)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Cognitive behavioural therapy (CBT) for psychosis is a distinct type of psychotherapy that has been recommended together with antipsychotic drugs and comprehensive usual care in the management of schizophrenia, a complex mental health disorder associated with a high economic and societal burden. The objectives of this report were to assess the effectiveness, harms, cost-effectiveness, and lived experience of CBT for psychosis in improving outcomes for adults with a primary diagnosis of schizophrenia. METHODS: We performed literature searches on March 28 and April 5, 2017, and undertook a qualitative synthesis of systematic reviews of the clinical and economic literature comparing CBT for psychosis with any comparator interventions (e.g., usual care, waitlist control, or pharmacotherapy) in adults with a diagnosis of schizophrenia as defined by any criteria (including related disorders such as schizoaffective disorder).We developed an individual-level state-transition probabilistic model for a hypothetical cohort of adults aged 18 years and older starting with first-episode psychosis. We compared three strategies: usual care, CBT for psychosis by physicians, and CBT for psychosis by regulated nonphysician therapists. The CBT was provided in person together with usual care including pharmacotherapy: 16 structured sessions (individual or group) for first-episode psychosis and 24 individual sessions for relapse or treatment-resistant disease. We calculated incremental cost-effectiveness ratios (ICERs) over 5 years using the Ontario Ministry of Health and Long-Term Care perspective and a discount rate of 1.5%. We also estimated the 5-year budget impact of publicly funding CBT for psychosis in Ontario.In addition, we interviewed 13 people with lived experience of schizophrenia and psychosis about their values and preferences surrounding CBT and other treatments. RESULTS: CBT for psychosis compared with usual care significantly improved overall psychotic symptoms (standard mean difference [SMD] -0.33, 95% confidence interval [CI] -0.45 to -0.21), positive symptoms (e.g., hallucinations) (SMD -0.34, 95% CI -0.58 to -0.10), auditory symptoms (SMD 0.39, 95% Cl not reported, P < .005), delusions (SMD 0.33, 95% CI not reported, P < .05) and negative symptoms (e.g., blunt affect) (SMD -0.32, 95% CI -0.59 to -0.04) at end of treatment. No significant differences were observed for social function, distress associated with psychosis, relapse, or quality of life.Compared with any control, CBT for psychosis significantly improved overall psychotic symptoms, positive symptoms, auditory hallucinations, delusions, and negative symptoms. Compared with other forms of therapy, CBT for psychosis showed inconsistent results at end of treatment for overall psychotic symptoms, positive symptoms, auditory hallucinations, and delusions. In people with first-episode psychosis, CBT for psychosis was not significantly more effective for the prevention of relapse when compared with other forms of therapy or usual care (odds ratio [OR] 1.11, 95% CI 0.63-1.95 and OR 1.15, 95% CI 0.65-2.04, respectively).Low-intensity CBT for psychosis (fewer than 16 face-to-face sessions) compared with any type of treatment significantly improved overall psychotic symptoms and social function at follow-up (SMD -0.40, 95% CI -0.74 to -0.06 and SMD -0.57, 95% CI -0.81 to -0.33, respectively).In the cost-utility analysis, CBT for psychosis provided by nonphysician therapists compared with usual care was associated with increases in both quality-adjusted life-years (mean 0.1159 QALYs, 95% credible interval [CrI] 0.09-0.14) and costs (mean $2,494, 95% Crl $1,472-$3,544), yielding an ICER of $21,520 per QALY gained. CBT for psychosis provided by physicians was dominated because it was equally effective but more expensive (mean $2,976, 95% CrI $2,822-$3,129; ICER of CBT for psychosis vs. usual care: $47,196/QALY gained).Assuming a 20% increase in access per year (from 0% at baseline to 100% in year 5), we estimated the total 5-year net budget impact of publicly funding CBT for psychosis would be about $15.2 million for nonphysician providers and about $35.4 million if p
```

### Paper 3/28 — `P-6B0FDDBFBD`
- **paper_id:** `P-6B0FDDBFBD`
- **Title:** Association of Schizophrenia Spectrum Disorders and Violence Perpetration in Adults and Adolescents From 15 Countries: A Systematic Review and Meta-analysis
- **Authors:** Daniel Whiting, Gautam Gulati, John Richard Geddes, Seena Fazel (2021) · **Venue:** JAMA Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (schizophrenia) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `meta_analysis` | **Citations:** 281 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance: Violence perpetration outcomes in individuals with schizophrenia spectrum disorders contribute to morbidity and mortality at a population level, disrupt care, and lead to stigma. Objective: To conduct a systematic review and meta-analysis of the risk of perpetrating interpersonal violence in individuals with schizophrenia spectrum disorders compared with general population control individuals. Data Sources: Multiple databases were searched for studies in any language from January 1970 to March 2021 using the terms violen* or homicid* and psychosis or psychoses or psychotic or schizophren* or schizoaffective or delusional and terms for mental disorders. Bibliographies of included articles were hand searched. Study Selection: The study included case-control and cohort studies that allowed risks of interpersonal violence perpetration and/or violent criminality in individuals with schizophrenia spectrum disorders to be compared with a general population group without these disorders. Data Extraction and Synthesis: The study followed the Preferred Reporting Items for Systematic Reviews and Meta-Analysis (PRISMA) guidelines and the Meta-analyses of Observational Studies in Epidemiology (MOOSE) proposal. Two reviewers extracted data. Quality was assessed using the Newcastle-Ottawa Quality Assessment Scale. Data were pooled using a random-effects model. Main Outcomes and Measures: The main outcome was violence to others obtained either through official records, self-report and/or collateral-report, or medical file review and included any physical assault, robbery, sexual offenses, illegal threats or intimidation, and arson. Results: The meta-analysis included 24 studies of violence perpetration outcomes in 15 countries over 4 decades (N = 51 309 individuals with schizophrenia spectrum disorders; reported mean age of 21 to 54 years at follow-up; of those studies that reported outcomes separately by sex, there were 19 976 male individuals and 14 275 female individuals). There was an increase in risk of violence perpetration in men with schizophrenia and other psychoses (pooled odds ratio [OR], 4.5; 95% CI, 3.6-5.6) with substantial heterogeneity (I2 = 85%; 95% CI, 77-91). The risk was also elevated in women (pooled OR, 10.2; 95% CI, 7.1-14.6), with substantial heterogeneity (I2 = 66%; 95% CI, 31-83). Odds of perpetrating sexual offenses (OR, 5.1; 95% CI, 3.8-6.8) and homicide (OR, 17.7; 95% CI, 13.9-22.6) were also investigated. Three studies found increased relative risks of arson but data were not pooled for this analysis owing to heterogeneity of outcomes. Absolute risks of violence perpetration in register-based studies were less than 1 in 20 in women with schizophrenia spectrum disorders and less than 1 in 4 in men over a 35-year period. Conclusions and Relevance: This systematic review and meta-analysis found that the risk of perpetrating violent outcomes was increased in individuals with schizophrenia spectrum disorders compared with community control individuals, which has been confirmed in new population-based longitudinal studies and sibling comparison designs.
```

### Paper 4/28 — `P-02633C8A21`
- **paper_id:** `P-02633C8A21`
- **Title:** Exploring negative symptoms heterogeneity in patients diagnosed with schizophrenia and schizoaffective disorder using cluster analysis
- **Authors:** Feten Fekih‐Romdhane, Romy Hajje, Chadia Haddad, Souheil R. Hallit et al. (2023) · **Venue:** BMC Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside schizophrenia)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Dissecting the heterogeneity of schizophrenia may help foster progress in understanding its etiology and lay the groundwork for the development of new treatment options for primary or enduring negative symptoms (NS). In this regard, the present study aimed to: (1) to use cluster analysis to identify subgroups of Lebanese patients diagnosed with either schizophrenia or schizoaffective disorder based on NS clusters, and (2) to relate the statistically-derived subgroups to clinically relevant external validators (including measures if state and trait depression, stigma, insight, loneliness, social support). METHOD: A total of 202 adult long-stay, chronic, and clinically remitted patients (166 diagnosed with schizophrenia and 36 with schizoaffective disorder) were enrolled. A cluster analysis approach was adopted to classify patients based on the five NS domains social withdrawal, emotional withdrawal, alogia, avolition and anhedonia. RESULTS: A three-cluster solution was obtained based on unique NS profiles, and divided patients into (1) low NS (LNS; 42.6%) which characterized by the lowest mean scores in all NS domains, (2) moderate NS (MNS; 25.7%), and (3) high NS (HNS; 31.7%). Post-hoc comparisons showed that depression (state and trait), loneliness and social support could accurately distinguish the schizophrenia subgroups. Additionally, individuals in the HNS cluster had longer duration of illness, longer duration of hospitalization, and were given higher dosages of antipsychotic medication compared to those in the other clusters, but these differences did not achieve the statistical significance. CONCLUSION: Findings provide additional support to the categorical model of schizophrenia by confirming the existence of three alternate subtypes based on NS. The determination of distinct NS subgroups within the broad heterogeneous population of people diagnosed with schizophrenia may imply that each subgroup possibly has unique underlying mechanisms and necessitates different treatment approaches.
```

### Paper 5/28 — `P-BBB81461CE`
- **paper_id:** `P-BBB81461CE`
- **Title:** Polygenic risk for type 2 diabetes mellitus among individuals with psychosis and their relatives
- **Authors:** Jaya L Padmanabhan, Pranav Nanda, Neeraj Tandon, Suraj S Mothi et al. (2016) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (psychosis) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `social_cultural_historical` | **Design Hint:** `genetics_gwas` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: An elevated prevalence of Type 2 diabetes (T2D) has been observed in people with psychotic disorders and their relatives compared to the general population. It is not known whether this population also has increased genetic risk for T2D. METHODS: Subjects included probands with schizophrenia, schizoaffective disorder, or psychotic bipolar I disorder, their first-degree relatives without psychotic disorders, and healthy controls, who participated in the Bipolar Schizophrenia Network for Intermediate Phenotypes study. We constructed sets of polygenic risk scores for T2D (PGRST2D) and schizophrenia (PGRSSCHIZ) using publicly available data from genome-wide association studies. We then explored the correlation of PGRST2D with psychiatric proband or relative status, and with self-reported diabetes. Caucasians and African-Americans were analyzed separately. We also evaluated correlations between PGRSSCHIZ and diabetes mellitus among Caucasian probands and their relatives. RESULTS: In Caucasians, PGRST2D was correlated with self-reported diabetes mellitus within probands, but was not correlated with proband or relative status in the whole sample. In African-Americans, a PGRST2D based on selected risk alleles for T2D in this population did not correlate with proband or relative status. PGRSSCHIZ was not correlated with self-reported diabetes within Caucasian probands. CONCLUSION: Differences in polygenic risk for T2D do not explain the increased prevalence of diabetes mellitus observed in psychosis probands and their relatives.
```

### Paper 6/28 — `P-D2F3665B4B`
- **paper_id:** `P-D2F3665B4B`
- **Title:** Natural Kinds (Stanford Encyclopedia of Philosophy)
- **Authors:** Bird, Alexander (2008) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `background_conceptual` (62.0/100 — Foundational SEP philosophy of psychiatric nosology reference)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
1. The Metaphysics of Natural Kinds

The principal metaphysical questions concerning natural kinds are
fourfold. First, are the kinds that we think of as
‘natural’ kinds genuinely natural ? Or are our
classification processes more anthropocentric than that? Secondly, are
our natural kind classifications really classifications into
 kinds ? Thirdly, what are natural kinds? Are natural kinds any
sort of entity at all? Are they basic ontological entities or are they
derived from or reducible to other entities (e.g., universals)?
Fourthly, do natural kinds have essences?

As regards the first question, the general problem is to determine
which of the kinds to which science makes appeal, if any, correspond
to real natural kinds—those existing in nature, so to
speak—and which of these kinds are merely
conventional—those whose boundaries are fixed by us rather than
nature. The second question builds on the first by noting that in
addition to classifying things in a natural way, classification by
natural kinds, is also classification of things into kinds. What then
is it to classify by kind? The third question leads one to ask: if
natural kinds are genuinely natural and genuinely kinds, what are
they? Are there entities that are the natural kinds, and if so what
can we say about the nature of such entities? Are they irreducible,
basic, sui generis entities (alongside, for example,
particulars and universals) (Ellis 2001; Lowe 1998)? Or can they be
reduced, say to universals (Armstrong 1978, 1997; Hawley and Bird
2011) or to clusters of properties (Boyd 1991, Millikan 1999)? The
fourth question asks whether there are properties that might be
essential for kind membership. Natural kind essentialists hold that
natural kinds have essences (Ellis 2001, 2002; Devitt 2008), where the
essence of a natural kind is a property or set of properties whose
possession is a necessary and sufficient condition for a
particular’s being a member of the kind. That fact is a
so-called essential fact concerning the kind; it is a fact that, in
Fine’s terms, stems from the identity or nature of the kind
(Fine 1994).

We can use answers to these questions to articulate the metaphysical
commitment of a theory of natural kinds (Bird 2018). At one extreme
the out-and-out conventionalist may claim that there is no natural
sameness and difference in nature (or at least that our human
classifications do not capture any such natural sameness and
difference). A fortiori , there are no classifications into natural
 kinds , no entities that are natural kinds, and no natural
kinds essences. At the other extreme, one might hold that there are
natural distinctions between things, some of these distinctions are
distinctions of kinds, that the natural kinds are a certain species of
entity, that these entities are irreducible, and that they have
essences. Intermediate views tend to be more popular. For example, a
common view is that there are natural classifications by kinds, but
there are no entities that are the natural kinds. Some hold that view
and accept essentialism about natural kinds, while others hold that
view and reject essentialism.

1.1 Natural Classifications

 1.1.1 Naturalism (weak realism) 

A common view concerning our so-called natural kind classifications is
that there are genuinely natural ways of classifying things.
Intuitively, to group all instances of the metal zinc together is to
engage in a natural classification, whereas to group together
Trajan’s column, the number two, and Julius Caesar is to
classify things in an arbitrary manner. The classifications
‘cars manufactured in Germany’, ‘culinary
vegetables’, ‘altars’ are not arbitrary, but neither
are they natural, since they reflect human interests. This view we
call naturalism . It is often called realism because
of the close affinity to scientific realism; indeed naturalism may be
regarded as a consequence or component of standard scientific realism.
Scientific realists hold that successful scientific theories represent
theory-independent phenomena. Thus the theoretical posits of science
reflect natural divisions in nature; for example, the periodic system
for classifying the chemical element
```

### Paper 7/28 — `P-FDCF2D0EA9`
- **paper_id:** `P-FDCF2D0EA9`
- **Title:** Identification of transdiagnostic psychiatric disorder subtypes using unsupervised learning
- **Authors:** Helena Pelin, Marcus Ising, Frederike Stein, Susanne Meinert et al. (2021) · **Venue:** Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Transdiagnostic / cross-disorder study covering multiple conditions)
- **Discipline Hint:** `psychopharmacology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 51 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Psychiatric disorders show heterogeneous symptoms and trajectories, with current nosology not accurately reflecting their molecular etiology and the variability and symptomatic overlap within and between diagnostic classes. This heterogeneity impedes timely and targeted treatment. Our study aimed to identify psychiatric patient clusters that share clinical and genetic features and may profit from similar therapies. We used high-dimensional data clustering on deep clinical data to identify transdiagnostic groups in a discovery sample (N = 1250) of healthy controls and patients diagnosed with depression, bipolar disorder, schizophrenia, schizoaffective disorder, and other psychiatric disorders. We observed five diagnostically mixed clusters and ordered them based on severity. The least impaired cluster 0, containing most healthy controls, showed general well-being. Clusters 1-3 differed predominantly regarding levels of maltreatment, depression, daily functioning, and parental bonding. Cluster 4 contained most patients diagnosed with psychotic disorders and exhibited the highest severity in many dimensions, including medication load. Depressed patients were present in all clusters, indicating that we captured different disease stages or subtypes. We replicated all but the smallest cluster 1 in an independent sample (N = 622). Next, we analyzed genetic differences between clusters using polygenic scores (PGS) and the psychiatric family history. These genetic variables differed mainly between clusters 0 and 4 (prediction area under the receiver operating characteristic curve (AUC) = 81%; significant PGS: cross-disorder psychiatric risk, schizophrenia, and educational attainment). Our results confirm that psychiatric disorders consist of heterogeneous subtypes sharing molecular factors and symptoms. The identification of transdiagnostic clusters advances our understanding of the heterogeneity of psychiatric disorders and may support the development of personalized treatments.
```

### Paper 8/28 — `P-695F8B8208`
- **paper_id:** `P-695F8B8208`
- **Title:** A symptom-based continuum of psychosis explains cognitive and real-world functional deficits better than traditional diagnoses
- **Authors:** Faith M Hanlon, Ronald A Yeo, Nicholas A Shaff, Christopher J Wertz et al. (2019) · **Venue:** Schizophrenia research
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (psychosis) with secondary mention)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 19 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Patients with psychotic spectrum disorders share overlapping clinical/biological features, making it often difficult to separate them into a discrete nosology (i.e., Diagnostic and Statistical Manual of Mental Disorders [DSM]). METHODS: The current study investigated whether a continuum classification scheme based on symptom burden would improve conceptualizations for cognitive and real-world dysfunction relative to traditional DSM nosology. Two independent samples (New Mexico [NM] and Bipolar and Schizophrenia Network on Intermediate Phenotypes [B-SNIP]) of patients with schizophrenia (NM: N = 93; B-SNIP: N = 236), bipolar disorder Type I (NM: N = 42; B-SNIP: N = 195) or schizoaffective disorder (NM: N = 15; B-SNIP: N = 148) and matched healthy controls (NM: N = 64; B-SNIP: N = 717) were examined. Linear regressions examined how variance differed as a function of classification scheme (DSM diagnosis, negative and positive symptom burden, or a three-cluster solution based on symptom burden). RESULTS: Symptom-based classification schemes (continuous and clustered) accounted for a significantly larger portion of captured variance of real-world functioning relative to DSM diagnoses across both samples. The symptom-based classification schemes accounted for large percentages of variance for general cognitive ability and cognitive domains in the NM sample. However, in the B-SNIP sample, symptom-based classification schemes accounted for roughly equivalent variance as DSM diagnoses. A potential mediating variable across samples was the strength of the relationship between negative symptoms and impaired cognition. CONCLUSIONS: Current results support suggestions that a continuum perspective of psychopathology may be more powerful for explaining real-world functioning than the DSM diagnostic nosology, whereas results for cognitive dysfunction were sample dependent.
```

### Paper 9/28 — `P-3F6ABD37A1`
- **paper_id:** `P-3F6ABD37A1`
- **Title:** Schizoaffective disorder: the past and the future of hybrid construction
- **Authors:** E V Snedkov, A. E. Veraksa, P. Y. Muchnik (2022) · **Venue:** V M BEKHTEREV REVIEW OF PSYCHIATRY AND MEDICAL PSYCHOLOGY
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Schizoaffective)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `historical` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The article argues for the discrepancy between the artificial construction of «schizoaffective disorder» (SAD) and the principles of nosological diagnostics. The term of «acute schizoaffective psychoses», was introduced by Y. Kazanin in 1933, is still remain a controversial nosological unit. This diagnosis often made at the cut of a psychotic episode on a «dichotomous scale» by «weighing» schizophrenic and affective symptoms. In the history of the creation of the concept of SAD, there is a tendency towards reductionism and the search for universal manifestations. Each individual clinical case must be considered holistically. It is unacceptable to extract the individual signs (which does not fit syndromal structures) from general picture of the disease. However, this requirement is in contradiction with the current trends towards simplification, discreteness and loss of clinical thinking in currents classifications of diseases. The inadequacy of the available diagnostic approaches and criteria for distinguishing between SAD, bipolar disorder and schizophrenia leads to the fact that the patient’s diagnosis is based on the subjective preferences of a clinician, and during patient’s life can many times be changed. The results of the the phenotype and genotype of the corresponding disorders searching partially shed light on the features of the diagnosis; but at the same time, some researchers are artificially combine the discrete properties and coming to incorrect conclusions; often such an identity simply does not make sense. The authors join opinion of experts who suggesting the existence of a «third psychosis» or even several discrete forms of diseases, which, along with unrecognized attacks of bipolar psychosis and schizophrenia are still mistakenly dissolved in the dichotomous / dimensional hybrid SAD. Diagnostics, taking into account the follow-up, regularities of the course, pathophysiological changes and psychopathological structure, has not only clinical value, but is also responsible for the selection of effective treatment, correct preventive measures, affects the social status and, ultimately, the quality of life of the patient.
```

### Paper 10/28 — `P-8FE0ED6BD8`
- **paper_id:** `P-8FE0ED6BD8`
- **Title:** Personality changes in patients with schizoaffective disorder (a review)
- **Authors:** V. V. Chuhunov, M. Ye. Khomitskyi, V. L. Pidlubnyi (2023) · **Venue:** Zaporozhye Medical Journal
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Schizoaffective)
- **Discipline Hint:** `epidemiology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of the work is to study the world experience and views on the clinic and systematics of non-psychotic manifestations in schizoaffective disorder (SAD) by analyzing modern scientific literary sources. The relevance of study on SAD is determined by the significant prevalence in the population (0.2–0.6 %) and negative socio-economic consequences of the disease. Significant problems in SAD are family and work maladjustment, suicidality and states of psychoactive substance use comorbidity. The nosological independence of the disease was put into question and it was reflected in diagnostic approaches and classifications. In the clinical practice, SAD is considered independently and as a variant of schizophrenia or affective disorders. Diagnostics and prognostic criteria regarding personality changes in SAD are still at the stage of determining. Conclusions. Understanding of definitions “prognosis”, “outcome”, and “maladjustment” in SAD is not unified. Signs of SAD in remission and intermission is the most recent aspect of the SAD clinic, which dictates the need to assess personality changes and the level of social adaptation and functioning.
```

### Paper 11/28 — `P-6EC4A0F13D`
- **paper_id:** `P-6EC4A0F13D`
- **Title:** Co-occurring eating disorder and psychosis: a lived experience case exploration with examples and suggestions for personalized integrated treatment approach
- **Authors:** Rosiel Elwyn (2025) · **Venue:** Journal of Eating Disorders
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (psychosis) with secondary mention)
- **Discipline Hint:** `lived_experience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 19 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Disordered eating or eating disorders (ED) and psychosis commonly co-occur and have a degree of overlap, however there are no current clinical guidelines or comprehensive clinical guidance for integrated treatment. This lived experience case offers insight into symptom cross-over, perception and beliefs that may occur in coexisting ED and psychosis (i.e., eating disorder voice, psychotic voice-hearing, delusional beliefs about food, eating disorder-driven overvalued beliefs about eating/the body, body image disturbance, depersonalization, derealization). The detailed examples within this case highlight helpful treatment approaches to support trust and safety in care and prevent patient deterioration in co-occurring diagnosis of longstanding anorexia nervosa, schizoaffective disorder and trauma/PTSD. Lived experience involvement in research and clinical guidance development is needed in order to further understanding of co-occurring conditions such as ED, psychosis and trauma, to improve shared decision-making, and treatment personalization.
```

### Paper 12/28 — `P-0A3B008D65`
- **paper_id:** `P-0A3B008D65`
- **Title:** Why Do People With Schizophrenia Exercise? A Mixed Methods Analysis Among Community Dwelling Regular Exercisers
- **Authors:** Patrick A Ho, Danielle N Dahle, Douglas L Noordsy (2018) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (schizophrenia) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Individuals with schizophrenia have reduced rates of physical activity, yet substantial proportions do engage in independent and regular exercise. Previous studies have shown improvement in symptoms and cognitive function in response to supervised exercise programs in people with schizophrenia. There is little data on motivations of individuals who exercise independently, or their chosen type, duration, or setting of exercise. This study explores motivational parameters and subjective experiences associated with sustained, independent exercise in outpatients with a diagnosis of schizophrenia or schizoaffective disorder. Participants completed a semi-structured interview and then were given a prospective survey containing visual analog scales of symptom severity and the Subjective Exercise Experiences Scales to complete immediately before and after three sessions of exercise. Results from the semi-structured interview were analyzed by modified content analysis. The most important reason for exercise was self-image, followed closely by psychological and physical health. Among psychological effects, participants reported exercise was most helpful for mood and cognitive symptoms. The prospective ratings demonstrated 10-15% average improvements in global well-being, energy, and negative, cognitive and mood symptoms, with almost no change in psychosis, after individual exercise sessions. This suggests that non-psychotic parameters are more susceptible to inter-session decay of exercise effects, which may reinforce continued exercise participation.
```

### Paper 13/28 — `P-3BC8065708`
- **paper_id:** `P-3BC8065708`
- **Title:** THE ACUTE SCHIZOAFFECTIVE PSYCHOSES
- **Authors:** Jacob Kasanin (1933) · **Venue:** American Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Schizoaffective)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 536 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Describes a psychosis lasting a few weeks to a few months and followed by recovery, in physically healthy people in their twenties or thirties who usually had a previous attack in late adolescence. Later reviews say it covered nine patients with mixed schizophrenia-like and mood-like symptoms. Part of the abstract was seen.
```

### Paper 14/28 — `P-E1D5F69F68`
- **paper_id:** `P-E1D5F69F68`
- **Title:** Childhood trauma in patients with Schizophrenia and schizoaffective disorder
- **Authors:** Maaloul E, Chakchouk R, Ellouze S, Sahnoun F et al. (2012) · **Venue:** European psychiatry : the journal of the Association of European Psychiatrists
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside schizophrenia)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that the term has meant different things to different people over the 80 years since Kasanin. Notes the lack of a phenomenological 'point of rarity' separating it from its neighbours, and asks whether the category has any use for treatment. Suggests a parsimonious approach.
```

### Paper 15/28 — `P-B056247BA5`
- **paper_id:** `P-B056247BA5`
- **Title:** Schizoaffective Disorder in the DSM-5
- **Authors:** Malaspina D, Owen MJ, Heckers S, Tandon R et al. (2013) · **Venue:** Schizophrenia research
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Schizoaffective (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 212 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Characterization of patients with both psychotic and mood symptoms, either concurrently or at different points during their illness, has always posed a nosological challenge and this is reflected in the poor reliability, low diagnostic stability, and questionable validity of DSM-IV Schizoaffective Disorder. The clinical reality of the frequent co-occurrence of psychosis and Mood Episodes has also resulted in over-utilization of a diagnostic category that was originally intended to only rarely be needed. In the Diagnostic and Statistical Manual of Mental Disorders, fifth edition, an effort is made to improve reliability of this condition by providing more specific criteria and the concept of Schizoaffective Disorder shifts from an episode diagnosis in DSM-IV to a life-course of the illness in DSM-5. When psychotic symptoms occur exclusively during a Mood Episode, DSM-5 indicates that the diagnosis is the appropriate Mood Disorder with Psychotic Features, but when such a psychotic condition includes at least a two-week period of psychosis without prominent mood symptoms, the diagnosis may be either Schizoaffective Disorder or Schizophrenia. In the DSM-5, the diagnosis of Schizoaffective Disorder can be made only if full Mood Disorder episodes have been present for the majority of the total active and residual course of illness, from the onset of psychotic symptoms up until the cu
```

### Paper 16/28 — `P-186DDAF1E1`
- **paper_id:** `P-186DDAF1E1`
- **Title:** How Well Does the DSM-5 Capture Schizoaffective Disorder?
- **Authors:** Parker G (2019) · **Venue:** Canadian journal of psychiatry. Revue canadienne de psychiatrie
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Schizoaffective (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Schizoaffective disorder has long been recognized and quite variably defined. It has been variably positioned as a discrete entity, a variant of either schizophrenia or of a mood disorder, as simply reflecting the co-occurrence of schizophrenia and a mood disorder, and effectively reflecting a diagnosis along a continuum linking schizophrenia and bipolar disorder. This article considers historical views, some empirical data that advance consideration of its status, and focuses on its classification in the  Diagnostic and Statistical Manual of Mental Disorders , fifth edition (DSM-5). DSM-5 criteria seemingly weight it in the direction of a schizophrenic illness, as do some empirical studies, whereas the empirical literature examining the response to lithium links it more closely to bipolar disorder. It is suggested that DSM-5's B and C criteria are operationally unfeasible. Some suggestions are provided for a simpler definition.
```

### Paper 17/28 — `P-A7A5FD34D1`
- **paper_id:** `P-A7A5FD34D1`
- **Title:** Schizoaffective disorder merges schizophrenia and bipolar disorders as one disease - There is no schizoaffective disorder: an invited review
- **Authors:** Lake, C. R., Hurwitz, N. (2007) · **Venue:** Current Opinion in Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with schizophrenia)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Citation-level only: published in volume 20, 365-379, and seen in the reference list of a later book chapter, which is the URL given. The title states the claim that there is no schizoaffective disorder and that schizophrenia and bipolar disorder are one disease. The argument itself was not seen.
```

### Paper 18/28 — `P-69CBFC4CAD`
- **paper_id:** `P-69CBFC4CAD`
- **Title:** Informing DSM-5: biological boundaries between bipolar I disorder, schizoaffective disorder, and schizophrenia
- **Authors:** Cosgrove VE, Suppes T (2013) · **Venue:** BMC medicine
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Schizoaffective (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 80 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The fifth version of the Diagnostic and Statistical Manual of Mental Disorders (DSM-5) opted to retain existing diagnostic boundaries between bipolar I disorder, schizoaffective disorder, and schizophrenia. The debate preceding this decision focused on understanding the biologic basis of these major mental illnesses. Evidence from genetics, neuroscience, and pharmacotherapeutics informed the DSM-5 development process. The following discussion will emphasize some of the key factors at the forefront of the debate. Discussion Family studies suggest a clear genetic link between bipolar I disorder, schizoaffective disorder, and schizophrenia. However, large-scale genome-wide association studies have not been successful in identifying susceptibility genes that make substantial etiological contributions. Boundaries between psychotic disorders are not further clarified by looking at brain morphology. The fact that symptoms of bipolar I disorder, but not schizophrenia, are often responsive to medications such as lithium and other anticonvulsants must be interpreted within a larger framework of biological research. Summary For DSM-5, existing nosological boundaries between bipolar I disorder and schizophrenia were retained and schizoaffective disorder preserved as an independent diagnosis since the biological data are not yet compelling enough to justify a move to a more neur
```

### Paper 19/28 — `P-901B59FDAC`
- **paper_id:** `P-901B59FDAC`
- **Title:** Test-retest reliability of schizoaffective disorder compared with schizophrenia, bipolar disorder, and unipolar depression-a systematic review and meta-analysis
- **Authors:** Santelmann, Hanno, Franklin, Jeremy, Busshoff, Jana, Baethge, Christopher (2015) · **Venue:** Bipolar Disorders
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with unipolar depression)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Systematically compares the test-retest reliability of schizoaffective disorder with that of its main differential diagnoses. Reliability was consistently lower than for schizophrenia (in 39 of 42 studies) and also lower than for bipolar disorder. Seen as part of the abstract.
```

### Paper 20/28 — `P-B4BDA0EF23`
- **paper_id:** `P-B4BDA0EF23`
- **Title:** Interrater reliability of schizoaffective disorder compared with schizophrenia, bipolar disorder, and unipolar depression - A systematic review and meta-analysis
- **Authors:** Santelmann, Hanno (2016) · **Venue:** Schizophrenia Research
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with unipolar depression)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The pooled Cohen's kappa for schizoaffective disorder was 0.57 (95% CI 0.41-0.73), a moderate level. This was substantially lower than for schizophrenia, bipolar disorder and unipolar disorder (differences of 0.19 to 0.22). There was considerable heterogeneity between studies.
```

### Paper 21/28 — `P-A240502829`
- **paper_id:** `P-A240502829`
- **Title:** Learning to Live With Schizoaffective Disorder: A Transformative Journey Toward Recovery
- **Authors:** Unknown (2018) · **Venue:** Schizophrenia bulletin
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Schizoaffective)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Describes hallucinations, paranoid thoughts and depressive symptoms since the age of 6, with a formal diagnosis in young adulthood. Ending a career deeply affected the author's identity and self-worth and led to a search for meaning and ways to help others. One person's testimony, seen in excerpts.
```

### Paper 22/28 — `P-982ADE01E6`
- **paper_id:** `P-982ADE01E6`
- **Title:** Genetic relationships between schizophrenia, bipolar disorder, and schizoaffective disorder
- **Authors:** Cardno AG, Owen MJ (2014) · **Venue:** Schizophrenia bulletin
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Schizoaffective)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 347 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There is substantial evidence for partial overlap of genetic influences on schizophrenia and bipolar disorder, with family, twin, and adoption studies showing a genetic correlation between the disorders of around 0.6. Results of genome-wide association studies are consistent with commonly occurring genetic risk variants, contributing to both the shared and nonshared aspects, while studies of large, rare chromosomal structural variants, particularly copy number variants, show a stronger influence on schizophrenia than bipolar disorder to date. Schizoaffective disorder has been less investigated but shows substantial familial overlap with both schizophrenia and bipolar disorder. A twin analysis is consistent with genetic influences on schizoaffective episodes being entirely shared with genetic influences on schizophrenic and manic episodes, while association studies suggest the possibility of some relatively specific genetic influences on broadly defined schizoaffective disorder, bipolar subtype. Further insights into genetic relationships between these disorders are expected as studies continue to increase in sample size and in technical and analytical sophistication, information on phenotypes beyond clinical diagnoses are increasingly incorporated, and approaches such as next-generation sequencing identify additional types of genetic risk variant.
```

### Paper 23/28 — `P-766BCEDBC3`
- **paper_id:** `P-766BCEDBC3`
- **Title:** Increased mortality among patients admitted with major psychiatric disorders: a register-based study comparing mortality in unipolar depressive disorder, bipolar affective disorder, schizoaffective disorder, and schizophrenia
- **Authors:** Laursen TM, Munk-Olsen T, Nordentoft M, Mortensen PB (2007) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside schizophrenia)
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 265 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Context Persons suffering from severe mental disorder have an excess mortality compared to persons with no mental disorder. However, the magnitude of the excess mortality differs from one mental disorder to another, and the impact on mortality if a first-degree family member suffers from a mental disorder has never been examined in a population-based study. Objective Our objective was to examine and compare mortality rates after admission with schizophrenia, schizoaffective disorder, unipolar depressive disorder, or bipolar affective disorder and to examine the impact of family history of psychiatric admission on mortality. Method We established a register-based cohort study of 5.5 million persons born in Denmark who were alive on or born after January 1, 1973 and alive on their 15th birthday. Mortality rate ratios were estimated by survival analysis, using Poisson regression. Results Unipolar depressive disorder, bipolar affective disorder, and schizoaffective disorder were associated with the same pattern of excess mortality. Schizophrenia had a lower mortality from unnatural causes of death and a higher mortality from natural causes compared to the 3 other disorders. Family history of psychiatric admission was associated with excess mortality. Conclusion Patients suffering from the 4 disorders all had an excess mortality, but the pattern of excess mortality was not the same
```

### Paper 24/28 — `P-D4C71BE37C`
- **paper_id:** `P-D4C71BE37C`
- **Title:** A randomized, double-blind, placebo-controlled study of 2 dose ranges of paliperidone extended-release in the treatment of subjects with schizoaffective disorder
- **Authors:** Canuso CM, Lindenmayer JP, Kosik-Gonzalez C, Turkoz I et al. (2010) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Schizoaffective (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 69 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective This study was designed to assess efficacy and safety of paliperidone extended-release (ER) in patients with schizoaffective disorder. Method A randomized, 6-week, double-blind, placebo-controlled study was conducted. Subjects with a Structured Clinical Interview for DSM-IV diagnosis of schizoaffective disorder, Positive and Negative Syndrome Scale (PANSS) total score >or= 60, score >or= 4 on >or= 2 PANSS items (hostility, excitement, tension, uncooperativeness, poor impulse control), and Young Mania Rating Scale and/or Hamilton Depression Rating Scale, 21-item version scores >or= 16 were eligible. Subjects received higher-dose (12 mg/d) or lower-dose (6 mg/d) paliperidone ER. Dose adjustments by 3-mg increments were allowed until day 15. The study was conducted from October 2006 through February 2008. Results A total of 316 subjects were randomly assigned to paliperidone ER lower dose (n = 109), higher dose (n = 100), or placebo (n = 107). Mean +/- SD modal dose in lower- and higher-dose groups: 5.7 +/- 0.9 and 11.6 +/- 1.0 mg/d, respectively. Mean +/- SE PANSS total score (primary outcome) improved significantly with higher-dose paliperidone ER versus placebo (-32.4 +/- 2.1 versus -24.1 +/- 2.1; P = .003). Change with lower-dose paliperidone ER (-27.7 +/- 2.1) was not significantly different from placebo (P = .187). No new safety issues were identified; common adve
```

### Paper 25/28 — `P-2F16E3862C`
- **paper_id:** `P-2F16E3862C`
- **Title:** Brain structural changes in schizoaffective disorder compared to schizophrenia and bipolar disorder
- **Authors:** Amann BL, Canales-Rodríguez EJ, Madre M, Radua J et al. (2016) · **Venue:** Acta psychiatrica Scandinavica
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside schizophrenia)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `neuroimaging` | **Citations:** 93 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Brain structural changes in schizoaffective disorder, and how far they resemble those seen in schizophrenia and bipolar disorder, have only been studied to a limited extent. Method Forty-five patients meeting DSM-IV and RDC criteria for schizoaffective disorder, groups of patients with 45 matched schizophrenia and bipolar disorder, and 45 matched healthy controls were examined using voxel-based morphometry (VBM). Results Analyses comparing each patient group with the healthy control subjects found that the patients with schizoaffective disorder and the patients with schizophrenia showed widespread and overlapping areas of significant volume reduction, but the patients with bipolar disorder did not. A subsequent analysis compared the combined group of patients with the controls followed by extraction of clusters. In regions where the patients differed significantly from the controls, no significant differences in mean volume between patients with schizoaffective disorder and patients with schizophrenia in any of five regions of volume reduction were found, but mean volumes in the patients with bipolar disorder were significantly smaller in three of five. Conclusion The findings provide evidence that, in terms of structural gray matter brain abnormality, schizoaffective disorder resembles schizophrenia more than bipolar disorder.
```

### Paper 26/28 — `P-35FD3159BF`
- **paper_id:** `P-35FD3159BF`
- **Title:** A meta-analysis comparing cognitive function across the mood/psychosis diagnostic spectrum
- **Authors:** Lynham AJ, Cleaver SL, Jones IR, Walters JTR (2022) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (psychosis) with secondary mention)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The nature and degree of cognitive impairments in schizoaffective disorder is not well established. The aim of this meta-analysis was to characterise cognitive functioning in schizoaffective disorder and compare it with cognition in schizophrenia and bipolar disorder. Schizoaffective disorder was considered both as a single category and as its two diagnostic subtypes, bipolar and depressive disorder. Methods Following a thorough literature search (468 records identified), we included 31 studies with a total of 1685 participants with schizoaffective disorder, 3357 with schizophrenia and 1095 with bipolar disorder. Meta-analyses were conducted for seven cognitive variables comparing performance between participants with schizoaffective disorder and schizophrenia, and between schizoaffective disorder and bipolar disorder. Results Participants with schizoaffective disorder performed worse than those with bipolar disorder (g = -0.30) and better than those with schizophrenia (g = 0.17). Meta-analyses of the subtypes of schizoaffective disorder showed cognitive impairments in participants with the depressive subtype are closer in severity to those seen in participants with schizophrenia (g = 0.08), whereas those with the bipolar subtype were more impaired than those with bipolar disorder (g = -0.23) and less impaired than those with schizophrenia (g = 0.29). Participants w
```

### Paper 27/28 — `P-3D8D8C646C`
- **paper_id:** `P-3D8D8C646C`
- **Title:** Comparative Effectiveness of Cognitive Behavioral Therapies in Schizophrenia and Schizoaffective Disorder: A Systematic Review and Meta-Regression Analysis
- **Authors:** Karageorgiou V, Michopoulos I, Tsigkaropoulou E (2025) · **Venue:** Journal of clinical medicine
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside schizophrenia)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background:  Cognitive behavioral therapy (CBT) has shown consistent efficacy in individuals with psychosis, as supported by many trials. One classical distinction is that between affective and non-affective psychosis. Few studies have specifically examined the possible moderating role of substantial affective elements. In this systematic review and meta-regression analysis, we assess how CBT response differs across the affective spectrum in psychosis.  Methods:  We included studies assessing various CBT modalities, including third-wave therapies, administered in people with psychosis. The study protocol is published in the Open Science Framework. Meta-regression was conducted to assess whether the proportion of participants with affective psychosis (AP), as proxied by a documented diagnosis of schizoaffective (SZA) disorder, moderated CBT efficacy across positive, negative, and depressive symptom domains.  Results:  The literature search identified 4457 records, of which 39 studies were included. The median proportion of SZA disorder participants was 17%, with a total of 422 AP participants represented. Meta-regression showed a trend toward lower CBT efficacy for positive symptoms with a higher SZA disorder proportion (β = +0.10 SMD per 10% increase in AP;  p  = 0.12), though it was not statistically significant. No significant associations were found for negative (β = +0.05;
```

### Paper 28/28 — `P-CC0B1C171F`
- **paper_id:** `P-CC0B1C171F`
- **Title:** Examining racial disparity in psychotic disorders related ambulatory care visits: an observational study using national ambulatory medical care survey 2010-2015
- **Authors:** Bazargan-Hejazi S, Shirazi A, Hampton D, Pan D et al. (2023) · **Venue:** BMC psychiatry
- **Relevance (Agent 2.5):** `background_conceptual` (64.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background One of the most consistent research findings related to race and mental health diseases is the disproportionately high rate of psychotic disorder diagnoses among people of color, specifically people of African descent. It is important to examine if a similar pattern exists among specific psychotic disorders. We aimed to examine the racial/ethnic differences in ambulatory care visits diagnosed with schizophrenia-spectrum disorders (SSDs). Methods We analyzed data from the National Ambulatory Medical Care Survey (NAMCS) 2010-2015. The study sample included physician office-based visits by individuals diagnosed with SSDs, including schizophrenia, schizoaffective, and unspecified psychotic disorder (n = 1155). We used descriptive and bivariate analysis by race/ethnicity and three multinomial logistic regression models to test the association between the SSDs and race/ethnicity, adjusting for age, gender, insurance, disposition, medication Rx, and co-morbidity, considering the design and weight. Result Of the 1155 visits for SSDs, 44.8% had schizophrenia, 37.4% had schizoaffective disorder diagnosis, and 19.0% had unspecified psychosis disorder. We found significant racial disparities in the diagnosis of SSDs. Black patients were overrepresented in all three categories: schizophrenia (24%), schizoaffective disorder (17%), and unspecified psychosis disorder (26%). Also, a
```
