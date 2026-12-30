# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`sedative_hypnotic_use_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/sedative_hypnotic_use_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 16 scouted landmarks) across 15 disciplines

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

# TARGET DIAGNOSIS: Sedative, Hypnotic, or Anxiolytic Use Disorder (`sedative_hypnotic_use_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `substance_addictive` | **Prevalence:** ~0.3–0.5% (12-mo)
- **DSM-5-TR:** F13.10 / F13.20 | **ICD-11:** 6C44 | **HiTOP:** Disinhibited Externalizing / Internalizing
- **Summary:** Dependence and harm from benzodiazepines or related sedatives; frequently iatrogenic following chronic anxiety or insomnia prescribing.
- **Total Corpus Surveyed:** 62 works | **Core Packet:** 44 works across 15 disciplines
- **Relevance Mix:** comorbidity_interface: 4, core_primary: 40
- **Discipline Mix:** Clinical Psychology: 1, Cognitive Psychology & Science: 1, Critical Psychiatry: 1, Developmental Psychology: 1, Epidemiology: 3, Genetics & Genomics: 2, History of Psychiatry: 1, Lived Experience & Mad Studies: 2, Neuroscience: 1, Phenomenology: 1, Philosophy of Psychiatry: 1, Psychiatry & Clinical Medicine: 8, Psychopharmacology: 18, Public Health & Policy: 2, Sociology: 1

Write ONLY the valid JSON array to: `outputs/sedative_hypnotic_use_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-FFABD13A48`
- **paper_id:** `P-FFABD13A48`
- **Title:** High-Dose Benzodiazepine Dependence: A Qualitative Study of Patients' Perceptions on Initiation, Reasons for Use, and Obtainment
- **Authors:** Michael Liebrenz, Marcel Schneider, Anna Buadze, Marie-Therese Gehring et al. (2015) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 32 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundHigh-dose benzodiazepine (BZD) dependence is associated with a wide variety of negative health consequences. Affected individuals are reported to suffer from severe mental disorders and are often unable to achieve long-term abstinence via recommended discontinuation strategies. Although it is increasingly understood that treatment interventions should take subjective experiences and beliefs into account, the perceptions of this group of individuals remain under-investigated.MethodsWe conducted an exploratory qualitative study with 41 adult subjects meeting criteria for (high-dose) BZD-dependence, as defined by ICD-10. One-on-one in-depth interviews allowed for an exploration of this group’s views on the reasons behind their initial and then continued use of BZDs, as well as their procurement strategies. Mayring’s qualitative content analysis was used to evaluate our data.ResultsIn this sample, all participants had developed explanatory models for why they began using BZDs. We identified a multitude of reasons that we grouped into four broad categories, as explaining continued BZD use: (1) to cope with symptoms of psychological distress or mental disorder other than substance use, (2) to manage symptoms of physical or psychological discomfort associated with somatic disorder, (3) to alleviate symptoms of substance-related disorders, and (4) for recreational purposes, that is, sensation-seeking and other social reasons. Subjects often considered BZDs less dangerous than other substances and associated their use more often with harm reduction than as recreational. Specific obtainment strategies varied widely: the majority of participants oscillated between legal and illegal methods, often relying on the black market when faced with treatment termination.ConclusionsIrrespective of comorbidity, participants expressed a clear preference for medically related explanatory models for their BZD use. We therefore suggest that clinicians consider patients’ motives for long-term, high-dose BZD use when formulating treatment plans for this patient group, especially since it is known that individuals are more compliant with approaches they perceive to be manageable, tolerable, and effective.

INTRODUCTION:
To varying degrees, benzodiazepines (BZDs) exhibit amnestic, sedative, anticonvulsant, and muscle-relaxant effects. These effects are believed to result from BZDs’ properties as modulators of GABAA receptors, binding to the chloride-channel molecular complex and thereby enhancing the effects of GABA by increasing chloride (Cl−) flux and frequency of channel opening that ends in hyperpolarization and neuronal inhibition [1–3]. The specific properties of BZDs have led to their wide use in general clinical practice, as well as in psychiatry for the treatment of anxiety and mood disorders, insomnia, states of withdrawal, delirium, management of acute agitation or aggression, and catatonic syndrome [4–6]. Furthermore, BZDs are used in anesthesiology for anesthesia induction and maintenance, prior to diagnostic or therapeutic interventions; and in neurology for the treatment of acute prolonged epileptic seizures (duration ≥ 2min) [7–10]. BZDs have well-documented effectiveness over the last 50 years [11] and remain one of the most commonly prescribed medication classes by practitioners for various indications [12–14], despite their side effects [15, 16]. The development of dependence is characteristic of BZDs and typically follow long-term high, normal, or even low-dose use [17]. The definitions for “long term use” have varied widely over the years, ranging from 6 weeks [18] to greater than one year [19, 20]. Prevalence of BZD use in the general population is estimated to be between 2.0–7.4% with data suggesting that 14.1–76% of this BZD using population are long term (more than 4 to 6 months) users [21–24]. Although data on “high-dose” users is not readily available, a study from Switzerland estimated that 1.6% of the Swiss adult population uses doses, exceeding at least twice the maximum recommended daily dose [12]. According to some authors, however, current diagnostic manuals have not reliably defined BZD dependence [
```

### Paper 2/44 — `P-B5422B0B25`
- **paper_id:** `P-B5422B0B25`
- **Title:** Prevalence, frequency, and duration of hypnotic drug use among the elderly living at home
- **Authors:** K Morgan, H Dallosso, S Ebrahim, T Arie et al. (1988) · **Venue:** British medical journal (Clinical research ed.)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 97 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Details of consumption of hypnotic drugs derived from a nationally representative sample of elderly people were analysed in terms of the prevalence, duration, and likely frequency of use. Of 1020 randomly selected subjects aged 65 and over 16% (166) reported using (mainly benzodiazepine) hypnotic drugs, and of these 89% reported having taken such a drug the night before the interview. Most of these users (73%) had been taking hypnotic drugs for more than one year, with 25% reporting drug use for more than 10 years. These results suggest that for most elderly users of hypnotic drugs, patterns of consumption encourage the development of cumulative effects and benzodiazepine dependence.
```

### Paper 3/44 — `P-673365AEA9`
- **paper_id:** `P-673365AEA9`
- **Title:** Severity factors associated with borderline personality disorder among misusers in an outpatient sample in Spain
- **Authors:** Carmen Barral, Constanza Daigre, Diana Bachiller, Natalia Calvo et al. (2017) · **Venue:** Journal of addictive diseases
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (borderline personality disorder) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The comorbidity between substance-use disorders and borderline personality disorder (SUD-BPD) with other psychiatric disorders has been little studied. A total of 937 drug-dependent patients were evaluated using semistructured interviews and 13.7% were SUD-BPD patients. After multivariate analysis, gender, Affective Disorder (OR 2.59), Anxiety Disorder (OR 1.90), Eating Disorders (OR 4.29), Cocaine (OR 2.16), benzodiazepine dependence (OR 1.90), early age of onset of drug consumption (OR 0.94), and dependent (OR 4.04), paranoid (OR 3.70) and antisocial personality disorders (OR 3.46) were associated with SUD-BPD. Several psychiatric comorbidities are the norm in SUD-BPD patients; therefore these patients are a challenge for clinicians.
```

### Paper 4/44 — `P-7A58E50AA2`
- **paper_id:** `P-7A58E50AA2`
- **Title:** Benzodiazepine dependence
- **Authors:** R P Swinson, J C Pecknold, M E Kirby (1987) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Benzodiazepines (BDPs) are widely used drugs that are effective in controlling the symptoms of anxiety. Tolerance develops rapidly to some of the effects but not to anxiolytic effect in most patients. Dependence occurs at usual therapeutic doses and in a small proportion of patients is accompanied by an enormous increase in the dose taken. The majority of subjects using very high doses are dependent on other substances concurrently. On discontinuing BDPs patients may suffer from relapse of the original condition, rebound in the severity of the symptoms of the original condition or the onset of new symptoms in an abstinence syndrome. If BDPs are discontinued abruptly there may be severe consequences such as seizures. With tapering of the dose, even if this is rapid and from high dose, high potency BDP, the subject will probably experience considerable discomfort but rarely life-threatening effects. Whilst there is concern that BDPs are used too freely, the conditions treated are accompanied by significant morbidity and mortality. The prevalence of pure BDP dependence is low and it is still a matter of debate as to how often BDPs should be prescribed, for which conditions and for what length of time.
```

### Paper 5/44 — `P-CD17997EE7`
- **paper_id:** `P-CD17997EE7`
- **Title:** [Abuse of alcohol and benzodiazepine during substitution therapy in heroin addicts: a review of the literature]
- **Authors:** X Laqueille, C Launay, A Dervaux, M Kanit (2009) · **Venue:** L'Encephale
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
INTRODUCTION: In spite of its seriousness, dependence on alcohol and benzodiazepines during substitution treatment are poorly documented. Its frequency is nonetheless significant. According to studies, between one and two thirds of patients are affected. This consumption is under verbalized by patients and underestimated by carers. In one study, where the average diazepam doses were from 40 to 45 mg per day, 30% of the patients were taking 70 to 300 mg per day, two thirds having experimented with a fixed dose of 100mg. Benzodiazepines, especially diazepam and flunitrazepam, were studied versus placebo. Thus, 10 to 20mg of diazepam gave rise to euphoria, a sensation of being drugged, sedation and lessening of cognitive performance. The aim of this consumption is to potentiate the euphoria induced by opioids, a "boost" effect during the hour after taking it, or the calming of the outward signs of withdrawal. The most sought after molecules are the most sedative, those with pronounced plasmatic peaks, and the most accessible. LITERATURE FINDINGS: In multidependant subjects, opioid dependence had been earlier in adolescence, with a number of therapeutic failures. They had been faced with repetitive rejection and separation during childhood, medicolegal and social problems. Somatization, depression, anxiety and psychotic disorders are frequent in this subgroup. Heavy drinkers under methadone treatment are highly vulnerable to cocaine. Their behaviour is at risk, with exchange of syringes; their survival rate is 10 years less than that of moderate consumers of alcohol. Most are single, with a previous prison, psychiatric or addictive cursus and they present significant psychological vulnerability. For some authors, benzodiazepines indicate a psychiatric comorbidity. Methadone significantly reduces the consumption of alcohol by nonalcoholic heroin addicts. Although alcohol is an enzymatic inductor of methadone catabolism, with bell-shaped methadone plasma curves over 24 hours, a substitution treatment is recommended. It has a minimum impact on care, in spite of efficiency and retention in therapeutical programs, allowing the subject's inclusion in the framework of a more regular and sustained medical follow-up. Treatment of benzodiazepine dependence by a progressive regression of doses has little efficacy in subjects which cannot control how much medication they are taking. Certain authors have suggested maintenance treatments of clonezepam. The most appropriate therapeutic propositions are: (1) maintenance of therapeutic links though a framework of deliverance from flexible substitution treatment; (2) prevention by cautious prescribing and control of dispensing medication; (3) parallel treatment of psychiatric comorbidities and related personality disorders; (4) individual psychiatric treatment, either institutional or in consistent networks.
```

### Paper 6/44 — `P-B07BC47DC4`
- **paper_id:** `P-B07BC47DC4`
- **Title:** [Impact benzodiazepine dependence on the use of health services: senior' health study]
- **Authors:** Pamphile-Gervais Nkogho Mengue, Belkacem Abdous, Djamal Berbiche, Michel Préville et al. (2013) · **Venue:** Geriatrie et psychologie neuropsychiatrie du vieillissement
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
CONTEXT: Prolonged use of benzodiazepines increases the risk of addiction. The impact of this disease on the use of health services by older adults is not known. OBJECTIVE: Examine the association between benzodiazepine dependence and use of health services by older adults in Quebec. Methodology. The data comes from a survey conducted in Quebec in 2005-2006 with a representative sample of 707 elderly benzodiazepine consumption in the community. Benzodiazepine dependence was defined according to the criteria of the Diagnostic and Statistical Manual of Mental Disorders, Fourth Revised Edition. The use of health services as measured by the incidence of consultations with health professionals over a period of 12 months. RESULTS: Seniors have consumed an average daily dose of 6.1 (± 7.6) mg diazepam equivalent to an average of 205 (± 130) days. The prevalence of benzodiazepine dependence has been estimated at 9.5%. This dependence increases the likelihood of consulting a specialist (odds ratio (OR) = 3.42; confidence interval 95% (CI 95%) = 1.38 to 8.50). Visits to other health professionals frontline were not significant. CONCLUSION: The results of this study suggest that the proportion of seniors who become addicted to benzodiazepines and do not use health services for this condition is important. There is a need to develop programs to improve the quality of benzodiazepine use in this population.
```

### Paper 7/44 — `P-ACDC005390`
- **paper_id:** `P-ACDC005390`
- **Title:** [Benzodiazepine dependence and the risk of depression and anxiety disorders: seniors' health study]
- **Authors:** P-G Nkogho Mengue, B Abdous, D Berbiche, M Preville et al. (2014) · **Venue:** L'Encephale
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
AIM OF THE STUDY: The objective of this study is to examine the relationship between benzodiazepine dependence and anxiety disorders and depression in people aged 65 years and over. We referred to the data from the study on the health of seniors, a survey of a representative sample of 707 benzodiazepine users living in the community in Quebec, Canada. Benzodiazepine dependence, anxiety disorders and depression were measured using self-reported questionnaires based on the criteria of the Diagnostic and Statistical Manual of Mental Disorders, fourth revised edition. RESULTS: Seniors have consumed an average daily dose of 6.1±7.6mg diazepam equivalent to an average of 205±130 days. The prevalence of benzodiazepine dependence has been estimated at 9.5%. This dependence increases the risk of minor depression for females (relative risk [RR]=4.36, confidence interval 95% [95% CI]=1.19 to 15.99). CONCLUSION: The results of this study suggest that the use of benzodiazepines is far from being optimal among seniors in Quebec. The proportion of seniors who develop an addiction is important. The results illustrate the need to develop and implement programs to improve the quality of benzodiazepine use among this population.
```

### Paper 8/44 — `P-C896355E9A`
- **paper_id:** `P-C896355E9A`
- **Title:** Benzodiazepine Dependence: Clinical and Molecular Aspects, Preventive Strategies and Therapeutic Approaches
- **Authors:** Francisco Navarrete, Marta Marín-Mayor, Lorena Martínez-Hostyn, Gabriel Rubio et al. (2026) · **Venue:** International journal of molecular sciences
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Benzodiazepines (BZDs) are globally prevalent psychotropic substances valued for their anxiolytic, hypnotic, anticonvulsant, and myorelaxant properties. Pharmacologically, they act as positive allosteric modulators of the ionotropic GABAA receptor, enhancing inhibitory synaptic transmission. However, prolonged use poses a significant public health concern, risking adverse effects such as cognitive impairment, motor incoordination, tolerance, and physical dependence. The development of tolerance is mediated by complex neurobiological changes, notably the downregulation of GABAA receptor subunits and a compensatory sensitization of excitatory glutamatergic systems. Effective management of established dependence requires comprehensive psychological intervention coupled with pharmacological substitution (switching to a long-acting BZD) and gradual dose tapering. Preventive measures are complex, emphasizing short-term prescriptions, minimum effective dosing, and selecting non-pharmacological or alternative pharmacological agents, such as SSRIs/SNRIs, to mitigate the risk of developing tolerance and dependence. This expert review aims to compile the most relevant, representative, and recent literature summarizing the pharmacology, clinical indications, adverse effects, misuse, and abuse of BZDs that ultimately lead to BZD use disorder (BUD). It also details the involved neurobiological mechanisms and discusses critical preventive and therapeutic strategies, providing readers with the main aspects to consider for addressing this global public health problem.
```

### Paper 9/44 — `P-0FEFB278ED`
- **paper_id:** `P-0FEFB278ED`
- **Title:** Pharmacological interventions for benzodiazepine discontinuation in chronic benzodiazepine users
- **Authors:** Lone Baandrup, Bjørn H Ebdrup, Jesper Ø Rasmussen, Jane Lindschou et al. (2018) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 72 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Prolonged treatment with benzodiazepines is common practice despite clinical recommendations of short-term use. Benzodiazepines are used by approximately 4% of the general population, with increased prevalence in psychiatric populations and the elderly. After long-term use it is often difficult to discontinue benzodiazepines due to psychological and physiological dependence. This review investigated if pharmacological interventions can facilitate benzodiazepine tapering. OBJECTIVES: To assess the benefits and harms of pharmacological interventions to facilitate discontinuation of chronic benzodiazepine use. SEARCH METHODS: We searched the following electronic databases up to October 2017: Cochrane Drugs and Alcohol Group's Specialised Register of Trials, CENTRAL, PubMed, Embase, CINAHL, and ISI Web of Science. We also searched ClinicalTrials.gov, the WHO ICTRP, and ISRCTN registry, and checked the reference lists of included studies for further references to relevant randomised controlled trials. SELECTION CRITERIA: We included randomised controlled trials comparing pharmacological treatment versus placebo or no intervention or versus another pharmacological intervention in adults who had been treated with benzodiazepines for at least two months and/or fulfilled criteria for benzodiazepine dependence (any criteria). DATA COLLECTION AND ANALYSIS: We used standard methodological procedures expected by Cochrane. MAIN RESULTS: We included 38 trials (involving 2543 participants), but we could only extract data from 35 trials with 2295 participants. Many different interventions were studied, and no single intervention was assessed in more than four trials. We extracted data on 18 different comparisons. The risk of bias was high in all trials but one. Trial Sequential Analysis showed imprecision for all comparisons.For benzodiazepine discontinuation, we found a potential benefit of valproate at end of intervention (1 study, 27 participants; risk ratio (RR) 2.55, 95% confidence interval (CI) 1.08 to 6.03; very low-quality evidence) and of tricyclic antidepressants at longest follow-up (1 study, 47 participants; RR 2.20, 95% CI 1.27 to 3.82; low-quality evidence).We found potentially positive effects on benzodiazepine withdrawal symptoms of pregabalin (1 study, 106 participants; mean difference (MD) -3.10 points, 95% CI -3.51 to -2.69; very low-quality evidence), captodiame (1 study, 81 participants; MD -1.00 points, 95% CI -1.13 to -0.87; very low-quality evidence), paroxetine (2 studies, 99 participants; MD -3.57 points, 95% CI -5.34 to -1.80; very low-quality evidence), tricyclic antidepressants (1 study, 38 participants; MD -19.78 points, 95% CI -20.25 to -19.31; very low-quality evidence), and flumazenil (3 studies, 58 participants; standardised mean difference -0.95, 95% CI -1.71 to -0.19; very low-quality evidence) at end of intervention. However, the positive effect of paroxetine on benzodiazepine withdrawal symptoms did not persist until longest follow-up (1 study, 54 participants; MD -0.13 points, 95% CI -4.03 to 3.77; very low-quality evidence).The following pharmacological interventions reduced symptoms of anxiety at end of intervention: carbamazepine (1 study, 36 participants; MD -6.00 points, 95% CI -9.58 to -2.42; very low-quality evidence), pregabalin (1 study, 106 participants; MD -4.80 points, 95% CI -5.28 to -4.32; very low-quality evidence), captodiame (1 study, 81 participants; MD -5.70 points, 95% CI -6.05 to -5.35; very low-quality evidence), paroxetine (2 studies, 99 participants; MD -6.75 points, 95% CI -9.64 to -3.86; very low-quality evidence), and flumazenil (1 study, 18 participants; MD -1.30 points, 95% CI -2.28 to -0.32; very low-quality evidence).Two pharmacological treatments seemed to reduce the proportion of participants that relapsed to benzodiazepine use: valproate (1 study, 27 participants; RR 0.31, 95% CI 0.11 to 0.90; very low-quality evidence) and cyamemazine (1 study, 124 participants; RR 0.33, 95% CI 0.14 to 0.78; very low-quality evidence). Alpidem decreased the proportion of participants with benzodiazepine discontinuation (1 study, 25 participants; RR 0.41, 95% CI 0.17 to 0.
```

### Paper 10/44 — `P-51E2DF2638`
- **paper_id:** `P-51E2DF2638`
- **Title:** Withdrawing benzodiazepines in primary care
- **Authors:** Malcolm Lader, Andre Tylee, John Donoghue (2009) · **Venue:** CNS drugs
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 141 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The use of benzodiazepine anxiolytics and hypnotics continues to excite controversy. Views differ from expert to expert and from country to country as to the extent of the problem, or even whether long-term benzodiazepine use actually constitutes a problem. The adverse effects of these drugs have been extensively documented and their effectiveness is being increasingly questioned. Discontinuation is usually beneficial as it is followed by improved psychomotor and cognitive functioning, particularly in the elderly. The potential for dependence and addiction have also become more apparent. The licensing of SSRIs for anxiety disorders has widened the prescribers' therapeutic choices (although this group of medications also have their own adverse effects). Melatonin agonists show promise in some forms of insomnia. Accordingly, it is now even more imperative that long-term benzodiazepine users be reviewed with respect to possible discontinuation. Strategies for discontinuation start with primary-care practitioners, who are still the main prescribers.This review sets out the stratagems that have been evaluated, concentrating on those of a pharmacological nature. Simple interventions include basic monitoring of repeat prescriptions and assessment by the doctor. Even a letter from the primary-care practitioner pointing out the continuing usage of benzodiazepines and questioning their need can result in reduction or cessation of use. Pharmacists also have a role to play in monitoring the use of benzodiazepines, although mobilizing their assistance is not yet routine. Such stratagems can avoid the use of specialist back-up services such as psychiatrists, home care, and addiction and alcohol misuse treatment facilities.Pharmacological interventions for benzodiazepine dependence have been reviewed in detail in a recent Cochrane review, but only eight studies proved adequate for analysis. Carbamazepine was the only drug that appeared to have any useful adjunctive properties for assisting in the discontinuation of benzodiazepines but the available data are insufficient for recommendations to be made regarding its use. Antidepressants can help if the patient is depressed before withdrawal or develops a depressive syndrome during withdrawal. The clearest strategy was to taper the medication; abrupt cessation can only be justified if a very serious adverse effect supervenes during treatment. No clear evidence suggests the optimum rate of tapering, and schedules vary from 4 weeks to several years. Our recommendation is to aim for withdrawal in <6 months, otherwise the withdrawal process can become the morbid focus of the patient's existence. Substitution of diazepam for another benzodiazepine can be helpful, at least logistically, as diazepam is available in a liquid formulation.Psychological interventions range from simple support through counselling to expert cognitive-behavioural therapy (CBT). Group therapy may be helpful as it at least provides support from other patients. The value of counselling is not established and it can be quite time consuming. CBT needs to be administered by fully trained and experienced personnel but seems effective, particularly in obviating relapse.The outcome of successful withdrawal is gratifying, both in terms of improved functioning and abstinence from the benzodiazepine usage. Economic benefits also ensue.Some of the principles of withdrawing benzodiazepines are listed. Antidepressants may be helpful, as may some symptomatic remedies. Care must be taken not to substitute one drug dependence problem for the original one.
```

### Paper 11/44 — `P-F87AAD9A6C`
- **paper_id:** `P-F87AAD9A6C`
- **Title:** Problems and pitfalls in the use of benzodiazepines in the elderly
- **Authors:** W H Kruse (1990) · **Venue:** Drug safety
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 49 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Benzodiazepines are frequently prescribed for elderly patients living in the community and for those in hospitals and institutions. Their use is more prevalent in women. Prolonged use of benzodiazepines is particularly likely in old age for the treatment not only of insomnia and anxiety, but also of a wide range of nonspecific symptoms. Long term users are likely to have multiple concomitant physical and psychological health problems. The distinction between benzodiazepine anxiolytics and hypnotics is difficult and somewhat arbitrary, since the differences between the compounds are less than their similarities, especially in respect of adverse reactions. Despite their wide therapeutic range, elderly patients are particularly prone to adverse reactions to benzodiazepines. The incidence of unwanted effects, predominantly manifestations of central nervous system depression, has been found to be significantly increased in hospitalised elderly patients, particularly in the frail elderly. Studies on unwanted effects during long term use are scarce, but there is some evidence of tolerance to side effects. However, benzodiazepines have been found to be frequently implicated in drug-associated hospital admissions. There is suggestive evidence that benzodiazepines, especially compounds with long half-lives, may contribute to the falls which are a major health problem in old age. The incidence of benzodiazepine dependence in elderly patients is unknown. The features of benzodiazepine withdrawal in the elderly may differ from those seen in young patients; withdrawal symptoms include confusion and disorientation which often does not precipitate milder reactions such as anxiety, insomnia and perceptual changes. Problems due to both adverse reactions and to benzodiazepine withdrawal may easily be overlooked in multimorbid elderly patients, particularly in those suffering from disorders of the central nervous system. There are numerous studies on benzodiazepine pharmacokinetics indicating that alterations, especially in distribution and elimination of certain compounds, occur in old age. Benzodiazepines with oxidative metabolic pathways and longer half-lives are likely to accumulate with regular administration. However, changes in pharmacodynamics may be more important to explain altered responses to benzodiazepines in the elderly. Although information on pharmacodynamics is still limited, there is convincing evidence of increased pharmacodynamic response in the elderly which may be further accentuated by disease factors. Since the variability of pharmacological response increases with age and is not always predictable, there is good reason at least to start therapy at lower doses and to titrate dosages individually. This may also be appropriate for the newer benzodiazepines, irrespective of advantageous pharmacokinetics.(ABSTRACT TRUNCATED AT 400 WORDS)
```

### Paper 12/44 — `P-25B2B40D52`
- **paper_id:** `P-25B2B40D52`
- **Title:** How to face a patient with benzodiazepine dependence in primary health care? Strategies for withdrawal
- **Authors:** Josefina Aguiluz, Matías Álvarez, Eduardo Pimentel, Carolina Abarca et al. (2018) · **Venue:** Medwave
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Benzodiazepines are widely used in primary health care, and their prolonged use is an important problem given the medical consequences particularly in older adults, such as dependence, cognitive impairment, and risk of falls, among others. Primary care doctors generally have few tools to help with managing withdrawal from benzodiazepines. We conducted a review of the best available evidence on practical strategies to avoid dependence at the time of the initial prescription, and to help the patient with prolonged and probably dependent use. We found ten relevant systematic reviews showing evidence in favor of the use of multifaceted prescription strategies, gradual dose reduction, standardized letters, standardized counseling, pharmacotherapy and cognitive behavioral psychotherapy. For benzodiazepine withdrawal, a simple strategy that can be effective and long-lasting is to inform patients of the need to reduce consumption, giving them in writing the withdrawal guideline, indicating the possible effects of withdrawal and its solution. Given the available evidence, an integrated and step-by-step model is proposed for the management of the benzodiazepine user, from prescription to withdrawal.
```

### Paper 13/44 — `P-8D8A5832BC`
- **paper_id:** `P-8D8A5832BC`
- **Title:** The treatment of benzodiazepine dependence
- **Authors:** H Ashton (1994) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Withdrawal of benzodiazepines is currently advised for long-term benzodiazepine users because of doubts about continued efficacy, risks of adverse effects, including dependence and neuropsychological impairment and socio-economic costs. About half a million people in the UK may need advice on withdrawal. Successful withdrawal strategies should combine gradual dosage reduction and psychological support. The benzodiazepine dosage should be tapered at an individually titrated rate which should usually be under the patient's control. The whole process may take weeks or months. Withdrawal from diazepam is convenient because of available dosage strengths, but can be carried out directly from other benzodiazepine. Adjuvant medication may occasionally be required (antidepressants, propranolol) but no drugs have been proved to be of general utility in alleviating withdrawal-related symptoms. Psychological support should be available both during dosage reduction and for some months after cessation of drug use. Such support should include the provision of information about benzodiazepines, general encouragement, and measures to reduce anxiety and promote the learning of non-pharmacological ways of coping with stress. For many patients the degree of support required is minimal; a minority may need counselling or formal psychological therapy. Unwilling patients should not be forced to withdraw. With these methods, success rates of withdrawal are high and are unaffected by duration of usage, dosage or type of benzodiazepine, rate of withdrawal, symptom severity, psychiatric history or personality disorder. Longer-term outcome is less clear; a considerable proportion of patients may temporarily take benzodiazepines again and some need other psychotropic medication. However, the outcome may be improved by careful pharmacological and psychological handling of withdrawal and post-withdrawal phases.
```

### Paper 14/44 — `P-AB62AC7C4F`
- **paper_id:** `P-AB62AC7C4F`
- **Title:** Benzodiazepine dependence: focus on withdrawal syndrome
- **Authors:** N Authier, D Balayssac, M Sautereau, A Zangarelli et al. (2009) · **Venue:** Annales pharmaceutiques francaises
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 42 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Benzodiazepines are potentially addictive drugs: psychological and physical dependence can develop within a few weeks or years of regular or repeated use. The socioeconomic costs of the present high level of long-term benzodiazepine use are considerable. These consequences could be minimised if prescriptions for long-term benzodiazepines were decreased. However, many physicians continue to prescribe benzodiazepines and patients wishing to withdraw receive little advice or support. Particular care should be taken in prescribing benzodiazepines for vulnerable patients such as elderly persons, pregnant women, children, alcohol- or drug-dependent patients and patients with comorbid psychiatric disorders. The following update gives recent research results on the withdrawal pathophysiology and practical information in order to treat or prevent benzodiazepine withdrawal syndrome.
```

### Paper 15/44 — `P-208C81DBC0`
- **paper_id:** `P-208C81DBC0`
- **Title:** Association between concurrent use of prescription opioids and benzodiazepines and overdose: retrospective analysis
- **Authors:** Eric C. Sun, Anjali A. Dixit, Keith N. Humphreys, Beth D. Darnall et al. (2017) · **Venue:** BMJ
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 613 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Objectives To identify trends in concurrent use of a benzodiazepine and an opioid and to identify the impact of these trends on admissions to hospital and emergency room visits for opioid overdose. Design Retrospective analysis of claims data, 2001-13. Setting Administrative health claims database. Participants 315 428 privately insured people aged 18-64 who were continuously enrolled in a health plan with medical and pharmacy benefits during the study period and who also filled at least one prescription for an opioid. Interventions Concurrent benzodiazepine/opioid use, defined as an overlap of at least one day in the time periods covered by prescriptions for each drug. Main outcome measures Annual percentage of opioid users with concurrent benzodiazepine use; annual incidence of visits to emergency room and inpatient admissions for opioid overdose. Results 9% of opioid users also used a benzodiazepine in 2001, increasing to 17% in 2013 (80% relative increase). This increase was driven mainly by increases among intermittent, as opposed to chronic, opioid users. Compared with opioid users who did not use benzodiazepines, concurrent use of both drugs was associated with an increased risk of an emergency room visit or inpatient admission for opioid overdose (adjusted odds ratio 2.14, 95% confidence interval 2.05 to 2.24; P<0.001) among all opioid users. The adjusted odds ratio for an emergency room visit or inpatient admission for opioid overdose was 1.42 (1.33 to 1.51; P<0.001) for intermittent opioid users and 1.81 (1.67 to 1.96; P<0.001) chronic opioid users. If this association is causal, elimination of concurrent benzodiazepine/opioid use could reduce the risk of emergency room visits related to opioid use and inpatient admissions for opioid overdose by an estimated 15% (95% confidence interval 14 to 16). Conclusions From 2001 to 2013, concurrent benzodiazepine/opioid use sharply increased in a large sample of privately insured patients in the US and significantly contributed to the overall population risk of opioid overdose.

INTRODUCTION:
In the US, the increased use of prescription opioids and the resulting potential for addiction and overdose impose substantial public burden of morbidity, mortality, and economic costs.1 2 Opioid prescriptions have increased sharply—nearly threefold—over the past fifteen years,3 with a concurrent increase in opioid related overdoses and deaths.3 4 5 As a result, policymakers and researchers have expended considerable effort towards finding ways to reduce the misuse of, and overdose from, opioids.6 7 8 9 10 11 12 13 14 15 Nearly 30% of fatal “opioid” overdoses also involve benzodiazepines, which are often used concurrently with opioids,16 17 18 raising the possibility that some of the increase in opioid related deaths could be caused by increases in concurrent benzodiazepine/opioid use over time. Although benzodiazepines have received less public safety attention than opioids, the combination of the two drugs is dangerous because benzodiazepines potentiate the respiratory depressant effects of opioids.19 Indeed, the US Food and Drug Administration (FDA) recently released a “black box” caution, warning patients and providers about the potential risks of combined use. Understanding the degree to which concurrent benzodiazepine/opioid use has increased over time, as well as the magnitude of its potential adverse effects, could have important implications for policy and clinical practice. These concerns are particularly salient in the US, but there is also some evidence of high rates of concurrent use internationally. For example, one study found that 47% of patients in methadone treatment programs in Spain also used benzodiazepines,20 while a another study reported that nearly 52% of Swiss patients in methadone treatment programs were “regular” benzodiazepine users.21 Studies have also found high rates of benzodiazepine use among heroin users in Australia.22 23 A recent study examined the incidence of opioid and benzodiazepine use among the subset of the veteran population who receives care from the Veterans Health Administration (VHA). Nearly 30% of VHA patients who were prescr
```

### Paper 16/44 — `P-BC7D38ECCD`
- **paper_id:** `P-BC7D38ECCD`
- **Title:** Benzodiazepine prescribing patterns and deaths from drug overdose among US veterans receiving opioid analgesics: case-cohort study
- **Authors:** Tae Woo Park, Richard Saitz, Dara A. Ganoczy, Mark Andrew Ilgen et al. (2015) · **Venue:** BMJ
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 610 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Objective To study the association between benzodiazepine prescribing patterns including dose, type, and dosing schedule and the risk of death from drug overdose among US veterans receiving opioid analgesics.Design Case-cohort study.Setting Veterans Health Administration (VHA), 2004-09.Participants US veterans, primarily male, who received opioid analgesics in 2004-09. All veterans who died from a drug overdose (n=2400) while receiving opioid analgesics and a random sample of veterans (n=420 386) who received VHA medical services and opioid analgesics.Main outcome measure Death from drug overdose, defined as any intentional, unintentional, or indeterminate death from poisoning caused by any drug, determined by information on cause of death from the National Death Index.Results During the study period 27% (n=112 069) of veterans who received opioid analgesics also received benzodiazepines. About half of the deaths from drug overdose (n=1185) occurred when veterans were concurrently prescribed benzodiazepines and opioids. Risk of death from drug overdose increased with history of benzodiazepine prescription: adjusted hazard ratios were 2.33 (95% confidence interval 2.05 to 2.64) for former prescriptions versus no prescription and 3.86 (3.49 to 4.26) for current prescriptions versus no prescription. Risk of death from drug overdose increased as daily benzodiazepine dose increased. Compared with clonazepam, temazepam was associated with a decreased risk of death from drug overdose (0.63, 0.48 to 0.82). Benzodiazepine dosing schedule was not associated with risk of death from drug overdose.Conclusions Among veterans receiving opioid analgesics, receipt of benzodiazepines was associated with an increased risk of death from drug overdose in a dose-response fashion.

INTRODUCTION:
Deaths from drug overdose, particularly involving opioid analgesics, have increased steadily over the past two decades and are now one of the leading causes of mortality from injury in the United States.1 Of the deaths from overdose related to pharmaceuticals, which constituted 58% of total deaths from drug overdose in 2010, 75% involved opioid analgesics.2 Thirty percent of overdose deaths related to opioid analgesics involved benzodiazepines, drugs commonly prescribed concurrently for patients who receive opioid analgesics.3 4 5 Although the toxicity of benzodiazepines used in isolation is generally considered mild in young and middle aged adults, the risks from oversedation are believed to be magnified when they are combined with other substances with sedating properties, such as opioids.6 7 Also, receipt of benzodiazepines could be a marker of the presence of a severe anxiety disorder, which carries its own risk for death from intentional and unintentional overdose.8 9Trends in deaths from overdose have been connected to patterns of opioid prescribing, an increasingly common treatment for pain.10 On a population level, increasing rates of opioid prescribing have been linked to an increased rate of death from overdose11; on an individual level, the risk of death from overdose is higher among those receiving higher doses of opioids.12 13 One study generated the hypothesis that receipt of benzodiazepines might be associated with increased risk of death from overdose in patients receiving opioid analgesics.13 To our knowledge, no large nationwide study has focused on death from drug overdose and receipt of benzodiazepines and their prescribing patterns, such as the daily benzodiazepine dose, the type of benzodiazepine prescribed, or the dosing schedule of the prescription, among those receiving opioids for pain.We investigated the relation between the receipt of concurrent benzodiazepines and opioid analgesics and death from drug overdose in patients receiving prescription opioids for the treatment of acute or chronic pain and pain associated with cancer. Quantification of the magnitude of risk associated with these patterns might help to identify individuals at particularly high risk for death from drug overdose and could potentially inform risk reduction approaches in this population. We hypothesized that receipt of concurrent benzodiazepines
```

### Paper 17/44 — `P-881E8D4AE0`
- **paper_id:** `P-881E8D4AE0`
- **Title:** GABAA receptor subtypes and benzodiazepine use, misuse, and abuse
- **Authors:** Elif Engin (2023) · **Venue:** Frontiers in Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 103 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Benzodiazepines have been in use for over half a century. While they remain highly prescribed, their unfavorable side-effect profile and abuse liability motivated a search for alternatives. Most of these efforts focused on the development of benzodiazepine-like drugs that are selective for specific GABAA receptor subtypes. While there is ample evidence that subtype-selective GABAA receptor ligands have great potential for providing symptom relief without typical benzodiazepine side-effects, it is less clear whether subtype-selective targeting strategies can also reduce misuse and abuse potential. This review focuses on the three benzodiazepine properties that are relevant to the DSM-5-TR criteria for Sedative, Hypnotic, or Anxiolytic Use Disorder, namely, reinforcing properties of benzodiazepines, maladaptive behaviors related to benzodiazepine use, and benzodiazepine tolerance and dependence. We review existing evidence regarding the involvement of different GABAA receptor subtypes in each of these areas. The reviewed studies suggest that α1-containing GABAA receptors play an integral role in benzodiazepine-induced plasticity in reward-related brain areas and might be involved in the development of tolerance and dependence to benzodiazepines. However, a systematic comparison of the contributions of all benzodiazepine-sensitive GABAA receptors to these processes, a mechanistic understanding of how the positive modulation of each receptor subtype might contribute to the brain mechanisms underlying each of these processes, and a definitive answer to the question of whether specific chronic modulation of any given subtype would result in some or all of the benzodiazepine effects are currently lacking from the literature. Moreover, how non-selective benzodiazepines might lead to the maladaptive behaviors listed in DSM and how different GABAA receptor subtypes might be involved in the development of these behaviors remains unexplored. Considering the increasing burden of benzodiazepine abuse, the common practice of benzodiazepine misuse that leads to severe dependence, and the current efforts to generate side-effect free benzodiazepine alternatives, there is an urgent need for systematic, mechanistic research that provides a better understanding of the brain mechanisms of benzodiazepine misuse and abuse, including the involvement of specific GABAA receptor subtypes in these processes, to establish an informed foundation for preclinical and clinical efforts.

1. INTRODUCTION:
Benzodiazepines (BDZs) have been in use since 1960s and are still prescribed at high rates with over 90 million prescriptions dispensed in the US alone each year (1). In 2015, one in eight US adults reported BDZ use within the past year, further illuminating the widespread use of BDZs. Studies from other countries indicate comparable rates of prescribed or non-medical BDZ use despite some variation in rates and in the specific subpopulations (e.g., the elderly) where BDZ use is most common (2–8).BDZs achieve their therapeutic effects through the allosteric modulation of gamma amino butyric acid type A receptors (GABAARs). GABAARs are postsynaptic pentameric complexes, with the subunits comprising the pentamere drawn from a subunit repertoire of at least 19 subunits (α1-6, β1-3, γ1-3, δ, ε, θ, π, ρ1-3). Most GABAARs in the brain are composed of 2 α, 2 β and one γ or δ subunit, with the specific subunit composition influencing receptor kinetics, subcellular localization, and anatomical distribution of the receptor in the brain, as well as its pharmacological properties with regards to its modulation by different drug classes (9–12). GABA binding to binding sites at the interface of α and β subunits leads to the opening of the chloride channel at the center of the pentamere, allowing chloride movement between the intracellular and extracellular spaces. In the adult brain, this usually results in chloride influx to the cell and hyperpolarization, while in the immature brain [and possibly in the mature brain under certain pathological conditions; (13)], the opening of the channel leads to chloride efflux and depolarization. BDZ binding sites are distin
```

### Paper 18/44 — `P-09D002665D`
- **paper_id:** `P-09D002665D`
- **Title:** Treatment of Depression in Patients With Alcohol or Other Drug Dependence: A Meta-analysis
- **Authors:** Edward V. Nunes, Frances Rudnick Levin (2004) · **Venue:** JAMA
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `meta_analysis` | **Citations:** 613 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
CONTEXT: Depression and substance abuse are common and costly disorders that frequently co-occur, but controversy about effective treatment for patients with both disorders persists. OBJECTIVE: To conduct a systematic review and meta-analysis to quantify the efficacy of antidepressant medications for treatment of combined depression and substance use disorders. DATA SOURCES: PubMed, MEDLINE, and Cochrane database search (1970-2003), using the keywords antidepressant treatment or treatment depressed in conjunction with each of the following alcohol dependence, benzodiazepine dependence, opiate dependence, cocaine dependence, marijuana dependence, and methadone; a search of bibliographies; and consultation with experts in the field. STUDY SELECTION: Among inclusion criteria used for study selection were prospective, parallel group, double-blind, controlled clinical trials with random assignment to an antidepressant medication or placebo for which trial patients met standard diagnostic criteria for current alcohol or other drug use and a current unipolar depressive disorder. Of the more than 300 citations extracted, 44 were placebo-controlled clinical trials, 14 of which were selected for this analysis and included 848 patients: 5 studies of tricyclic antidepressants, 7 of selective serotonin re-uptake inhibitors, and 2 from other classes DATA EXTRACTION: We independently screened the titles and abstracts of each citation, identified placebo-controlled trials of patients with both substance dependence and depression, applied the inclusion criteria, and reached consensus. Data on study methods, sample characteristics, and depression and substance use outcomes were extracted. The principal measure of effect size was the standardized difference between means on the Hamilton Depression Scale (HDS). DATA SYNTHESIS: For the HDS score, the pooled effect size from the random-effects model was 0.38 (95% confidence interval, 0.18-0.58). Heterogeneity of effect on HDS across studies was significant (P <.02), and studies with low placebo response showed larger effects. Moderator analysis suggested that diagnostic methods and concurrent psychosocial interventions influenced outcome. Studies with larger depression effect sizes (>0.5) demonstrated favorable effects of medication on measures of quantity of substance use, but rates of sustained abstinence were low. CONCLUSIONS: Antidepressant medication exerts a modest beneficial effect for patients with combined depressive- and substance-use disorders. It is not a stand-alone treatment, and concurrent therapy directly targeting the addiction is also indicated. More research is needed to understand variations in the strength of the effect, but the data suggest that care be exercised in the diagnosis of depression-either by observing depression to persist during at least a brief period of abstinence or through efforts by clinical history to screen out substance-related depressive symptoms.
```

### Paper 19/44 — `P-921CAF7AAD`
- **paper_id:** `P-921CAF7AAD`
- **Title:** Scalability, reliability, and validity of the benzodiazepine dependence self-report questionnaire in outpatient benzodiazepine users
- **Authors:** C C Kan, M H Breteler, E A Timmermans, A H van der Ven et al. (1999) · **Venue:** Comprehensive psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 28 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
As there is no multidimensional instrument available that reflects the severity of benzodiazepine (BZD) dependence comprehensively, the Benzodiazepine Dependence Self-Report Questionnaire (Bendep-SRQ) was developed and investigated. The Bendep-SRQ, Symptom Checklist-90 (SCL-90), Schedules for Clinical Assessments in Neuropsychiatry (SCAN), and Addiction Severity Index-Revised (ASI-R) were administered to 115 general practice (GP) patients, 124 psychiatric outpatients, and 33 self-help patients who were using BZDs. Factor and Rasch analyses were applied to construct scales. Reliability assessments were made in terms of subject discriminability, item discriminability, and test-retest stability. To support the construct validity of the scales, theoretical rationales were required to explain the specific item order provided by the Rasch scale values. To assess the concurrent and discriminant validity, a matrix consisting of the above-mentioned measures was factor-analyzed. Four Rasch-homogeneous scales were delineated: problematic use, preoccupation, lack of compliance, and withdrawal. Nearly all subject discriminability, item discriminability, and test-retest results indicated good reliability. A BZD dependence factor was extracted with high loadings for the Bendep-SRQ scales and the concurrent measures. The discriminant measures had high loadings on other factors. The scalability, reliability, and validity of the Bendep-SRQ scales appeared to be good. The Bendep-SRQ shows great promise as a useful and easily manageable instrument for assessment of the severity of BZD dependence in clinical practice and scientific research.
```

### Paper 20/44 — `P-689C8DF872`
- **paper_id:** `P-689C8DF872`
- **Title:** An evaluation of DSM-III-R and ICD-10 benzodiazepine dependence criteria using Rasch modelling
- **Authors:** C C Kan, M H Breteler, A H van der Ven, F G Zitman (1998) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
AIMS: To evaluate the homogeneity of the elements of the Substance Dependence Syndrome (SDS) as applied to benzodiazepines (BZDs) by Rasch modelling. MEASUREMENTS: The Rasch scaling model was applied to data obtained by administering the SCAN (Schedules for Clinical Assessments in Neuropsychiatry) substance dependence sections. Subsequently, Rasch-homogeneous sets of DSM-III-R and ICD-10 BZD dependence criteria were assessed for subject and item discriminability. To support their construct validity a theoretical rationale was formulated based on the Rasch scale values. PARTICIPANTS: A heterogeneous sample of 599 outpatient BZD users. FINDINGS: Only particular subsets of the DSM-III-R and ICD-10 BZD dependence criteria met the requirements for Rasch-homogeneity, which appears to be due to medical aspects of BZD use. The subject and item discriminability results were sufficiently good. CONCLUSIONS: The DSM-III-R and ICD-10 BZD dependence constructs may need to be redefined. The use of a BZD dependence severity model based on a Rasch-homogeneous scale appears to have greater clinical value than a dichotomous diagnostic model based on an arbitrary cut-off point. We recommend Rasch modelling to investigate the homogeneity of the elements of the SDS across other psychoactive substances.
```

### Paper 21/44 — `P-AB5EE7E5A6`
- **paper_id:** `P-AB5EE7E5A6`
- **Title:** The benzodiazepine dependence questionnaire: development, reliability and validity
- **Authors:** A J Baillie, R P Mattick (1996) · **Venue:** The British journal of psychiatry : the journal of mental science
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: A short self-report questionnaire was developed to assess dependence on benzodiazepines (BZDs), the Benzodiazepine Dependence Questionnaire (BDEPQ). The BDEPQ is the first scale to assess dependence on BZDs comprehensively, as all existing scales focus exclusively on withdrawal symptoms. METHOD: To evaluate its internal consistency and construct validity, 302 regular BZD users were recruited from media advertisements and assessed on a number of measures. The BDEPQ was compared with measures of depression, anxiety, sleep quality, BZD withdrawal symptoms and neuroticism to assess its construct validity. A 3-4 month follow-up was conducted to assess the ability of the BDEPQ to predict changes in BZD consumption and future BZD withdrawal. RESULTS: The BDEPQ was found to have high internal consistency and to be relatively stable over the follow-up period. Three subscales were identified, each with good internal consistency and temporal stability. The BDEPQ was able to predict the severity of withdrawal symptoms. CONCLUSION: The BDEPQ was found to be a reliable and valid self-report instrument for the assessment of BZD dependence in samples approximating the general population of people using BZDs.
```

### Paper 22/44 — `P-8EED556827`
- **paper_id:** `P-8EED556827`
- **Title:** Cross-validation of the benzodiazepine dependence self-report questionnaire in outpatient benzodiazepine users
- **Authors:** C C Kan, M H Breteler, A H van der Ven, F G Zitman (2001) · **Venue:** Comprehensive psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of this study was to cross-validate the Benzodiazepine Dependence Self-Report Questionnaire (Bendep-SRQ), which reflects the severity of benzodiazepine (BZD) dependence. The Bendep-SRQ, Symptom Checklist-90 (SCL-90) Schedules for Clinical Assessments in Neuropsychiatry (SCAN), and Addiction Severity Index-Revised (ASI-R) were administered to 102 general practice (GP) patients and 126 psychiatric outpatients who were using BZDs. The scalability and reliability of the Bendep-SRQ scales were reassessed in terms of Rasch homogeneity, subject discriminability, item discriminability, and test-retest stability. Present and original Rasch item orders were compared to evaluate construct validity. A matrix of all measures was factor-analyzed to assess concurrent and discriminant validity. The scalability of the Bendep-SRQ scales was confirmed. The reliability results were fairly good. Present and original Rasch item orders corresponded. The Bendep-SRQ scales and concurrent measures had high loadings on one factor, the discriminant measures on two other factors. In spite of some differences with respect to sociodemographic characteristics and pattern of BZD use, the cross-validation results agreed well with the results of the original study on the Bendep-SRQ. The Bendep-SRQ has presently acquired enough support of favorable and consistent results for clinical and scientific use.
```

### Paper 23/44 — `P-46BE3C4CF7`
- **paper_id:** `P-46BE3C4CF7`
- **Title:** Benzodiazepines in epilepsy: pharmacology and pharmacokinetics
- **Authors:** Jennifer Riss, James C. Cloyd, John R. Gates, S. Collins (2008) · **Venue:** Acta Neurologica Scandinavica
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside epilepsy)
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 602 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Benzodiazepines (BZDs) remain important agents in the management of epilepsy. They are drugs of first choice for status epilepticus and seizures associated with post-anoxic insult and are also frequently used in the treatment of febrile, acute repetitive and alcohol withdrawal seizures. Clinical advantages of these drugs include rapid onset of action, high efficacy rates and minimal toxicity. Benzodiazepines are used in a variety of clinical situations because they have a broad spectrum of clinical activity and can be administered via several routes. Potential shortcomings of BZDs include tolerance, withdrawal symptoms, adverse events, such as cognitive impairment and sedation, and drug interactions. Benzodiazepines differ in their pharmacologic effects and pharmacokinetic profiles, which dictate how the drugs are used. Among the approximately 35 BZDs available, a select few are used for the management of seizures and epilepsy: clobazam, clonazepam, clorazepate, diazepam, lorazepam and midazolam. Among these BZDs, clorazepate has a unique profile that includes a long half-life of its active metabolite and slow onset of tolerance. Additionally, the pharmacokinetic characteristics of clorazepate (particularly the sustained-release formulation) could theoretically help minimize adverse events. However, larger, controlled studies of clorazepate are needed to further examine its role in the treatment of patients with epilepsy.
```

### Paper 24/44 — `P-5B1353948F`
- **paper_id:** `P-5B1353948F`
- **Title:** Methadone and buprenorphine for the management of opioid dependence: a systematic review and economic evaluation
- **Authors:** Martin J Connock, Ariadna Juarez-Garcia, Sue M Jowett, Emma J. Frew et al. (2007) · **Venue:** Health Technology Assessment
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with opioid dependence)
- **Discipline Hint:** `public_health` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 588 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVES: To assess the clinical effectiveness and cost-effectiveness of buprenorphine maintenance therapy (BMT) and methadone maintenance therapy (MMT) for the management of opioid-dependent individuals. DATA SOURCES: Major electronic databases were searched from inception to August 2005. Industry submissions to the National Institute for Health and Clinical Excellence were accessed. REVIEW METHODS: The assessment of clinical effectiveness was based on a review of existing reviews plus an updated search for randomised controlled trials (RCTs). A decision tree with Monte Carlo simulation model was developed to assess the cost-effectiveness of BMT and MMT. Retention in treatment and opiate abuse parameters were sourced from the meta-analysis of RCTs directly comparing flexible MMT with flexible dose BMT. Utilities were derived from a panel representing a societal perspective. RESULTS: Most of the included systematic reviews and RCTs were of moderate to good quality, and focused on short-term (up to 1-year follow-up) outcomes of retention in treatment and the level of opiate use (self-report or urinalysis). Most studies employed a trial design that compared a fixed-dose strategy (i.e. all individuals received a standard dose) of MMT or BMT and were conducted in predominantly young men who fulfilled criteria as opiate-dependent or heroin-dependent users, without significant co-morbidities. RCT meta-analyses have shown that a fixed dose of MMT or BMT has superior levels of retention in treatment and opiate use than placebo or no treatment, with higher fixed doses being more effective than lower fixed doses. There was evidence, primarily from non-randomised observational studies, that fixed-dose MMT reduces mortality, HIV risk behaviour and levels of crime compared with no therapy and one small RCT has shown the level of mortality with fixed-dose BMT to be significantly less than with placebo. Flexible dosing (i.e. individualised doses) of MMT and BMT is more reflective of real-world practice. Retention in treatment was superior for flexible MMT than flexible BMT dosing but there was no significant difference in opiate use. Indirect comparison of data from population cross-sectional studies suggests that mortality with BMT may be lower than that with MMT. A pooled RCT analysis showed no significant difference in serious adverse events with MMT compared with BMT. Although treatment modifier evidence was limited, adjunct psychosocial and contingency interventions (e.g. financial incentives for opiate-free urine samples) appeared to enhance the effects of both MMT and BMT. Also, MMT and BMT appear to be similarly effective whether delivered in a primary care or outpatient clinic setting. Although most of the included economic evaluations were considered to be of high quality, none used all of the appropriate parameters, effectiveness data, perspective and comparators required to make their results generalisable to the NHS context. One company (Schering-Plough) submitted cost-effectiveness evidence based on an economic model that had a 1-year time horizon and sourced data from a single RCT of flexible-dose MMT compared with flexible-dose BMT and utility values obtained from the literature; the results showed that for MMT vs no drug therapy, the incremental cost-effectiveness ratio (ICER) was pound 12,584/quality-adjusted life-year (QALY), for BMT versus no drug therapy, the ICER was pound 30,048/QALY and in a direct comparison, MMT was found to be slightly more effective and less costly than BMT. The assessment group model found for MMT versus no drug therapy that the ICER was pound 13,697/QALY, for BMT versus no drug therapy that the ICER was pound 26,429/QALY and, as with the industry model, in direct comparison, MMT was slightly more effective and less costly than BMT. When considering social costs, both MMT and BMT gave more health gain and were less costly than no drug treatment. These findings were robust to deterministic and probabilistic sensitivity analyses. CONCLUSIONS: Both flexible-dose MMT and BMT are more clinically effective and more cost-effective than no drug therapy in dependent opiate users. In direct compariso
```

### Paper 25/44 — `P-98694B1DFA`
- **paper_id:** `P-98694B1DFA`
- **Title:** [Factors associated with benzodiazepines dependence in insomnia patients]
- **Authors:** Angélica Maravillas-Estrada, Ivonne Analí Roy-García, Rodolfo Rivas-Ruíz, Eduardo Vilchis-Chaparro (2023) · **Venue:** Revista Médica del Instituto Mexicano del Seguro Social
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside insomnia)
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ResumenIntroducción:el uso de benzodiacepinas como tratamiento para el insomnio puede tener efectos secundarios, como el deterioro de la coordinación que puede provocar caídas en adultos e, incluso, dependencia.Objetivo:evaluar los factores asociados a la dependencia a benzodiacepinas en pacientes con insomnio.Material y métodos:estudio observacional, transversal, prospectivo y analítico, llevado a cabo en el primer nivel de atención. Se seleccionaron pacientes mayores de 18 años con diagnóstico de insomnio y prescripción de benzodiacepina. La dependencia se midió con la Entrevista Neuropsiquiátrica Internacional.Resultados:se incluyeron 107 pacientes, la mediana de edad fue de 67 años, con predominio del sexo femenino (72%), el 74% cursó educación secundaria o más, el 71% tenía más de tres años con diagnóstico de insomnio, el 84% usaba clonazepan. El 54% presentó dependencia. En el análisis bivariado, la escolaridad primaria mostró una razón de momios (RM) de 0.392 (IC95%: 0.15-0.96), p = 0.038; el insomnio clínico moderado y grave RM de 3.618 (IC95%: 1.44-9.08) p = 0.005, y más de tres años de diagnóstico con una RM de 2.428 (IC95%: 1.03-5.71) p = 0.040. En el modelo multivariado, la escolaridad (p = 0.084), los años de diagnóstico (p = 0.062) y la frecuencia de consumo (p = 0.065) obtuvieron una R2 de 0.13. Conclusiones:los pacientes con escolaridad primaria mostraron un menor riesgo de presentar dependencia a benzodiacepinas. El riesgo se incrementó en los pacientes con más de tres años de diagnóstico y en aquellos con insomnio moderado y grave.

INTRODUCCIÓN:
El insomnio es la percepción subjetiva a la dificultad para iniciar o mantener el sueño a pesar de tener la oportunidad para dormir, dando como resultado discapacidad diurna y disminución en la calidad de vida.1,2De un 10 a un 15% de la población general padece insomnio crónico en Estados Unidos.3 La Encuesta Nacional de Salud y Nutrición de Medio Camino de 2016 encontró que el insomnio afecta al 18.8% de la población mexicana.4El procedimiento de diagnóstico debe incluir una entrevista clínica del historial de sueño, el uso de cuestionarios y diarios de sueño, preguntas sobre salud mental y somática, un examen físico y, en algunos casos, estudios de laboratorio y gabinete.5 El Índice de Severidad del Insomnio (ISI) es un cuestionario breve, sencillo y autoadministrado que evalúa la gravedad y satisfacción del sueño.6,7Los pacientes con insomnio presentan irritabilidad, somnolencia diurna, poca energía, poca motivación, malestar físico y deterioro del funcionamiento cognitivo.8 El tratamiento no farmacológico incluye: higiene de sueño, terapia cognitiva y entrenamiento de relajación entre otros. El tratamiento farmacológico incluye las benzodiacepinas, estas actúan como ansiolíticos, sedante-hipnótico, anticonvulsivo y son relajantes musculares.9 La tolerancia se desarrolla si se utilizan durante un período prolongado de tiempo, lo que resulta en un aumento de la dosis y potencial abuso. Se estima que del 2.3% al 18% de los estadounidenses ha abusado de los sedantes y casi el 10% de estas personas cumplen con los criterios de abuso o dependencia.7,10,11La dependencia de sustancias en el DSM-IV consiste en síntomas cognoscitivos, comportamentales y fisiológicos que indican que el individuo continúa consumiendo la sustancia, a pesar de la aparición de problemas significativos relacionados con ella.12 La entrevista Neuropsiquiátrica Internacional (MINI) fue elaborada por Lecrubier et al. en Paris y Sheehan et al. en Florida, desde 1992. En México se validó en el año 2000, con una especificidad y sensibilidad del 85% y un valor predictivo positivo de 75%.13 Se trata de una entrevista estructurada, de breve duración que explora los trastornos psiquiátricos basados en los criterios del DSM-IV y la CIE-10, el apartado K corresponde a Dependencia de sustancias (no alcohol) en los últimos 12 meses, y 3 o más respuestas afirmativas en K2 permite hacer el diagnóstico.14,15Las diferencias en el potencial de abuso de los diferentes tipos de benzodiacepinas recaen en la alta afinidad por los lípidos relacionada con el tiempo de efecto del fármaco. Drogas con mayor af
```

### Paper 26/44 — `P-CCE1D4F4F2`
- **paper_id:** `P-CCE1D4F4F2`
- **Title:** Development of an intervention to manage benzodiazepine dependence and high-risk use in the context of escalating drug related deaths in Scotland: an application of the MRC framework
- **Authors:** Karen Berry, Catriona Matheson, Joe Schofield, Joshua Dumbrell et al. (2023) · **Venue:** BMC health services research
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Scotland has the highest rate of drug related deaths (DRD) in Europe. These are deaths in people who use drugs such as heroin, cocaine, benzodiazepines and gabapentinoids. It is a feature of deaths in Scotland that people use combinations of drugs which increases the chance of a DRD. Many deaths involve 'street' benzodiazepines, especially a drug called etizolam. Many of the 'street' benzodiazepines are not licensed in the UK so come from illegal sources. People who use opiates can be prescribed a safer replacement medication (e.g., methadone). While guidance on management of benzodiazepines use highlights that there is little evidence to support replacement prescribing, practice and evidence are emerging. AIM: To develop an intervention to address 'street' benzodiazepines use in people who also use opiates. METHODS: The MRC Framework for Complex Interventions was used to inform research design. Co-production of the intervention was achieved through three online workshops with clinicians, academics working in the area of substance use, and people with lived experience (PWLE). Each workshop was followed by a PWLE group meeting. Outputs from workshops were discussed and refined by the PWLE group and then further explored at the next workshop. RESULTS: After these six sessions, a finalised logic model for the intervention was successfully achieved that was acceptable to clinicians and PWLE. Key components of the intervention were: prescribing of diazepam; anxiety management, sleep, and pain; and harm reduction resources (locked box and a range of tips), personal safety conversations, as well as a virtual learning environment. CONCLUSION: A co-produced intervention was developed for next stage clinical feasibility testing.
```

### Paper 27/44 — `P-9009EE02F8`
- **paper_id:** `P-9009EE02F8`
- **Title:** High-dose benzodiazepine dependence: a qualitative study of patients' perception on cessation and withdrawal
- **Authors:** Michael Liebrenz, Marie-Therese Gehring, Anna Buadze, Carlo Caflisch (2015) · **Venue:** BMC psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Benzodiazepine withdrawal syndrome has been reported following attempts to withdraw even from low or therapeutic doses and has been compared to barbiturate and alcohol withdrawal. This experience is known to deter patients from future cessation attempts. Research on other psychotropic substances shows that the reasons and motivations for withdrawal attempts - as well as the experiences surrounding those attempts - at least partially predict future efforts at discontinuation as well as relapse. We therefore aimed to qualitatively explore what motivates patients to discontinue this medication as well as to examine their experiences surrounding previous and current withdrawal attempts and treatment interventions in order to positively influence future help-seeking behavior and compliance. METHODS: To understand these patients better, we conducted a series of 41 unstructured, narrative, in-depth interviews among adult Swiss patients with a long-term dependent use of benzodiazepines in doses equivalent to more than 40 mg diazepam per day and/or otherwise problematic use (mixing benzodiazepines, escalating dosage, recreational use or illegal purchase). Mayring's qualitative content analysis was used to evaluate findings. RESULTS: These high-dose benzodiazepine-dependent patients decision to change consumption patterns were affected by health concerns, the feeling of being addicted and social factors. Discontinuation attempts were frequent and not very successful with fast relapse. Withdrawal was perceived to be a difficult, complicated, and highly unpredictable process. The first attempt at withdrawal occurred at home and typically felt better than at the clinic. Inpatient treatment was believed to be more effective with long term treatment (approaches) than short term. Patients preferred gradual reduction of usage to abrupt cessation (and had experienced both). While no clear preferences for withdrawal were found for benzodiazepines with specific pharmacokinetic properties, participants frequently based their decision to participate in treatment on the availability of their preferred brand name and furthermore discarding equivalent dosage rationales. CONCLUSIONS: Our findings provide greater understanding of the factors that motivate high-dose benzodiazepine-dependent individuals to stop taking these medications, and how they experience withdrawal and treatment strategies. They underscore how patients' perceptions of treatment approaches contribute to compliant or non-compliant behavior.
```

### Paper 28/44 — `P-FD32CDC88F`
- **paper_id:** `P-FD32CDC88F`
- **Title:** DSM-III-R co-morbidity in benzodiazepine dependence
- **Authors:** H Martínez-Cano, M de Iceta Ibáñez de Gauna, A Vela-Bueno, H U Wittchen (1999) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
UNLABELLED: AIM, SAMPLE AND MEASURES: Co-morbidity has been shown to influence the clinical course of mental disorders. This paper describes DSM-III-R 1-month co-morbidity across axes I, II and III in a sample of 153 benzodiazepine dependents. All patients were evaluated through several in-depth clinical interviews across all five DSM-III-R axes. RESULTS: Extensive co-morbidity existed across three DSM-III-R axes. All patients had at least one diagnosis in axis I; 81 (52.9%) in axis II and 50 (32.7%) in axis III. The most prevalent diagnoses were: insomnia, anxiety disorders and affective disorders in axis I; obsessive-compulsive, histrionic and dependent personality disorders in axis II and rheumatological, neurological and cardiovascular disorders in axis III. CONCLUSIONS: There were no cases of benzodiazepine dependence appearing alone. There were associations within and between axes, suggesting potential predisposing factors and a sequential model for benzodiazepine dependence is proposed. The findings reinforce the need for exhaustive diagnostic evaluation of patients prior to prescribing benzodiazepine.
```

### Paper 29/44 — `P-B446413765`
- **paper_id:** `P-B446413765`
- **Title:** Tranquillizers and Hypnotics-Sedatives as a Social Problem in Finland and Sweden
- **Authors:** Schönberg, Antti (1997) · **Venue:** Nordic Studies on Alcohol and Drugs
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Reviews medical journals, press and administrative documents from 1981 to 1994. Swedish patients took part in an open debate as self-conscious actors, while patients were missing from the Finnish discussion.
```

### Paper 30/44 — `P-0D600E3E50`
- **paper_id:** `P-0D600E3E50`
- **Title:** History of benzodiazepine dependence
- **Authors:** Lader M (1991) · **Venue:** Journal of substance abuse treatment
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 54 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The benzodiazepines were developed in the 1950s, some introduced in the 1960s, and many more since then. Pharmacologically, they are sedative/hypnotics akin to alcohol, chloral, the barbiturates, and meprobamate. All have been widely used both within and outside the licit medical context. Usage of benzodiazepines increased dramatically during the 1960s and early 1970s; tranquilizer but not hypnotic usage has since declined. Both abuse and misuse were documented early, but the incidence was deemed low in view of the widespread prescription. Normal-dose physical dependence was first suspected in the early 1970s but it was not until the early 1980s that scientific evidence was adduced to establish its reality and frequency. Further studies have revealed the complex nature of the withdrawal syndrome. A reaction has set in against these drugs, with attempts to limit them to short-term use.
```

### Paper 31/44 — `P-F7D5606C98`
- **paper_id:** `P-F7D5606C98`
- **Title:** And they slept happily ever after: Online interpretive repertoires on the use of benzodiazepines and z-drugs
- **Authors:** Ceuterick M, Christiaens T, Creupelandt H, Bracke P (2023) · **Venue:** Health (London, England : 1997)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Drawing on a critical social-psychological framework for discourse analysis, data from a popular forum for people over 50 were analysed to study how the habitual use of benzodiazepines and Z-drugs (BZD/Z) is discursively negotiated by Flemish older adults. We present five different repertoires (risk and addiction; alternative pathways; suffering; rationalisation; cessation) that illustrate how a pharmaceutical imaginary of these medications is constructed online and how posters act as reflexive users taking on a health role. Most repertoires emerge from a tacit norm on the undesirability of medication use for sleeping problems. In the alternative pathways and cessation repertoires this norm is implicitly accepted by focussing on how to either prevent or overcome chronic use with various alternative solutions or through tapering off, while the risk and addiction repertoire is used to more openly defend and discursively magnify the idea that medication has to be avoided at all cost. We discuss how this reflects a prevailing imperative of health and ethos of healthicisation of sleep. The rationalisation and suffering repertoires on the other hand challenge this norm by defending medication use. We further explore how these repertoires are used to self-position as either 'noble non-user', 'deserving and/or compliant patient' or 'rational user', reflecting previously found moral pos
```

### Paper 32/44 — `P-3199ECC1A2`
- **paper_id:** `P-3199ECC1A2`
- **Title:** 'I haven't discussed anything with anyone': lived experience of long-term users of benzodiazepine receptor agonists regarding their treatment for substance use disorder
- **Authors:** Van Ngoc P, Ceuterick M, Belche JL, Scholtes B (2024) · **Venue:** International journal of qualitative studies on health and well-being
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Treatment for substance use disorder (SUD) to benzodiazepine receptor agonists (BZRA) can be challenging and lengthy. BZRA are prescribed for anxiety and insomnia, and though guidelines recommend an initial prescription duration of one to four weeks, this is frequently longer. Understanding the multiple challenges associated with withdrawing from BZRA and exploring the nuance and complexities from the patient's perspective is crucial. Methods In this study, we explore the experiences of SUD to BZRA with nineteen users, who have subsequently either stabilized, reduced, or discontinued their usage. The data were analysed using Interpretative Phenomenological Analysis. Findings Our study identified five key themes regarding the long-term use of BZRA which address inadequate patient information, strict adherence to prescribed medication, minimal involvement in cessation plans, respecting patient readiness for tapering and personalized tapering approaches. Conclusion These findings indicate that patients' blind trust in their providers can prevent them from voicing concerns, highlighting the importance of an authentic and collaborative relationship between the patient and healthcare provider, while respecting patient autonomy. The goal-oriented care approach could improve BZRA management by aligning treatment with individual goals, enhancing satisfaction, and addressin
```

### Paper 33/44 — `P-B8FFDC903F`
- **paper_id:** `P-B8FFDC903F`
- **Title:** Surviving Benzodiazepines: A Patient's and Clinician's Perspectives
- **Authors:** Silvernail CM, Wright SL (2022) · **Venue:** Advances in therapy
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although benzodiazepines have been used for 6 decades, many questions remain unanswered by research. The lived experiences of those adversely affected long term can provide insights into how these agents might be more thoughtfully prescribed. Here, perspectives of one such experience encompassing benzodiazepine initiation, ongoing use with adverse consequences and difficult discontinuation are presented through the eyes of an affected individual and a clinician. This experience highlights the importance of limited initiation and duration of use (2-4 weeks) as well as a supported, slow tapering process led by patients. Because researched evidence about deprescribing benzodiazepines is insufficient and because individual experiences vary so widely, it is the patient's expertise-that of her or his lived experience-that should assume a primary role in determining the course and pace of discontinuing these medications.
```

### Paper 34/44 — `P-33C74770D8`
- **paper_id:** `P-33C74770D8`
- **Title:** Examining Adult Patients' Success with Discontinuing Long-term Benzodiazepine Use: a Qualitative Study
- **Authors:** Takamine L, Krein SL, Ratliff E, Strominger J et al. (2024) · **Venue:** Journal of general internal medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Little is known about patients' experiences with benzodiazepine (BZD) discontinuation, which is thought to be challenging given the physiological and psychological dependence and accompanying potential for significant withdrawal symptoms. The marked decline in BZD prescribing over the past decade in the US Department of Veterans Affairs healthcare system presents an important opportunity to examine the experience of BZD discontinuation among long-term users. Objective Examine the experience of BZD discontinuation among individuals prescribed long-term BZD treatment to identify factors that contributed to successful discontinuation. Design Descriptive qualitative analysis of semi-structured interviews conducted between April and December of 2020. Participants A total of 21 Veterans who had been prescribed long-term BZD pharmacotherapy (i.e., > 120 days of exposure in a 12-month period) and had their BZD discontinued. Approach We conducted semi-structured interviews with Veteran participants to learn about their BZD use and the process of discontinuation, with interviews recorded and transcribed verbatim. Data were deductively and inductively coded and coded text entered into a matrix to identify factors that contributed to successful BZD discontinuation. Key results The mean age of interview participants was 63.0 years (standard deviation 3.9); 94.2% were male and 76
```

### Paper 35/44 — `P-CB968F58AE`
- **paper_id:** `P-CB968F58AE`
- **Title:** Long-term consequences of benzodiazepine-induced neurological dysfunction: A survey
- **Authors:** Ritvo AD, Foster DE, Huff C, Finlayson AJR et al. (2023) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 51 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Acute benzodiazepine withdrawal has been described, but literature regarding the benzodiazepine-induced neurological injury that may result in enduring symptoms and life consequences is scant. Objective We conducted an internet survey of current and former benzodiazepine users and asked about their symptoms and adverse life events attributed to benzodiazepine use. Methods This is a secondary analysis of the largest survey ever conducted with 1,207 benzodiazepine users from benzodiazepine support groups and health/wellness sites who completed the survey. Respondents included those still taking benzodiazepines (n = 136), tapering (n = 294), or fully discontinued (n = 763). Results The survey asked about 23 specific symptoms and more than half of the respondents who experienced low energy, distractedness, memory loss, nervousness, anxiety, and other symptoms stated that these symptoms lasted a year or longer. These symptoms were often reported as de novo and distinct from the symptoms for which the benzodiazepines were originally prescribed. A subset of respondents stated that symptoms persisted even after benzodiazepines had been discontinued for a year or more. Adverse life consequences were reported by many respondents as well. Limitations This was a self-selected internet survey with no control group. No independent psychiatric diagnoses could be made in participan
```

### Paper 36/44 — `P-C2EF80ABDC`
- **paper_id:** `P-C2EF80ABDC`
- **Title:** Benzodiazepines: it's time to return to the evidence
- **Authors:** Silberman E, Balon R, Starcevic V, Shader R et al. (2021) · **Venue:** The British journal of psychiatry : the journal of mental science
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 59 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Summary We propose that discussions of benzodiazepines in the current psychiatric literature have become negatively biased and have strayed from the scientific evidence base. We advocate returning to the evidence in discussing benzodiazepines and adhering to clear definitions and conceptual rigour in commentary about them.
```

### Paper 37/44 — `P-16342C3228`
- **paper_id:** `P-16342C3228`
- **Title:** Psychosocial interventions for benzodiazepine harmful use, abuse or dependence
- **Authors:** Darker CD, Sweeney BP, Barry JM, Farrell MF et al. (2015) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 204 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Benzodiazepines (BZDs) have a sedative and hypnotic effect upon people. Short term use can be beneficial but long term BZD use is common, with several risks in addition to the potential for dependence in both opiate and non-opiate dependent patients. Objectives To evaluate the effectiveness of psychosocial interventions for treating BZD harmful use, abuse or dependence compared to pharmacological interventions, no intervention, placebo or a different psychosocial intervention on reducing the use of BZDs in opiate dependent and non-opiate dependent groups. Search methods We searched the Cochrane Central Register of Controlled Trials (CENTRAL- the Cochrane Library issue 12, 2014) which includes the Cochrane Drugs and Alcohol Group Specialized Register; PubMed (from 1966 to December 2014); EMBASE (from 1988 to December 2014); CINAHL Cumulative Index to Nursing and AlliedHealth Literature (1982 to September 2013); PsychINFO (1872 to December 2014); ERIC (Education Resources Information Centre, (January 1966 to September 2013); All EBM Reviews (1991 to September 2013, Ovid Interface); AMED (Allied & Alternative Medicine) 1985 to September 2013); ASSIA (Applied Social Sciences Index & Abstracts (1960 to September 2013); LILACS (January 1982 to September 2013);Web of Science (1900 to December 2014);Electronic Grey Literature Databases: Dissertation Abstract; Index to These
```

### Paper 38/44 — `P-BE1E840684`
- **paper_id:** `P-BE1E840684`
- **Title:** The Residual Medium and Long-term Cognitive Effects of Benzodiazepine Use: An Updated Meta-analysis
- **Authors:** Crowe SF, Stranks EK (2018) · **Venue:** Archives of clinical neuropsychology : the official journal of the National Academy of Neuropsychologists
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 139 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective This study presents an updated meta-analysis of the effects of benzodiazepines on cognitive functioning in long-term, current users of these agents, those who have recently withdrawn and on those who have successfully abstained following withdrawal. The study represents an update of the previous meta-analyses published by our group. Method A comprehensive search of the computerized databases Medline and PsycINFO was undertaken to identify studies that assessed the cognitive effects of benzodiazepines published up to 28 November 2016 (the date of the last update). Nineteen studies (eight studies published since the previous meta-analyses and 11 studies included in the previous studies) were included. Results The results of the analysis for current users revealed statistically significant, negative effects for the cognitive domains of working memory, processing speed, divided attention, visuoconstruction, recent memory, and expressive language. For those who had withdrawn and successfully abstained following withdrawal, deficits were observed for the domains of recent memory, processing speed, visuoconstruction, divided attention, working memory, and sustained attention. Conclusions The results of the study are important in that they corroborate the mounting evidence that a range of neuropsychological functions are impaired as a result of long-term benzodiazepine use,
```

### Paper 39/44 — `P-653BEC97FF`
- **paper_id:** `P-653BEC97FF`
- **Title:** Medical and nonmedical use of prescription sedatives and anxiolytics: Adolescents' use and substance use disorder symptoms in adulthood
- **Authors:** McCabe SE, Veliz P, Boyd CJ, Schulenberg JE (2017) · **Venue:** Addictive behaviors
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 51 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives This study assessed the longitudinal associations between medical and nonmedical use of prescription sedatives/anxiolytics (NMPSA) during adolescence (age 18) and substance use disorder (SUD) symptoms during adulthood (age 35). Methods Multiple cohorts of nationally representative samples of U.S. high school seniors (n=8373) were surveyed via self-administered questionnaires and followed longitudinally from adolescence (age 18, 1976-1996) to adulthood (age 35, 1993-2013). Results An estimated 20.1% of adolescents reported lifetime medical or nonmedical use of prescription sedatives/anxiolytics. Among adolescents who reported medical use of prescription sedatives/anxiolytics, 44.9% also reported NMPSA by age 18. Based on multivariate analyses that included age 18 sociodemographic and other substance use controls, medical use of prescription sedatives/anxiolytics without any history of NMPSA during adolescence was not associated with SUD symptoms in adulthood relative to adolescents with no prescription sedative/anxiolytic use. In contrast, adolescents with a history of both medical and nonmedical use of prescription sedatives/anxiolytics and adolescents who reported only NMPSA had between two to three times greater odds of SUD symptoms in adulthood relative to adolescents with no prescription sedative/anxiolytic use and those who reported only medical use of prescrip
```

### Paper 40/44 — `P-271DCD9E6E`
- **paper_id:** `P-271DCD9E6E`
- **Title:** Prevalence and Correlates of Benzodiazepine Use, Misuse, and Use Disorders Among Adults in the United States
- **Authors:** Blanco C, Han B, Jones CM, Johnson K et al. (2018) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 158 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Although benzodiazepine misuse and use disorders are associated with adverse health effects, it is unknown what proportion of benzodiazepine users misuse them or meet criteria for benzodiazepine use disorders. The goal of this study was to examine the prevalence and correlates of benzodiazepine use, misuse, and use disorders among US adults. Methods Data from 102,000 adults 18 years and older who participated in the 2015-2016 National Surveys on Drug Use and Health were used. IMS Health Total Patient Tracker data were also examined. Descriptive analyses and multinomial logistic regressions were applied. Results Among US adults in 2015-2016, 12.5% (annual average, 95% CI, 12.19%-12.81%) used benzodiazepines, 2.1% (95% CI, 2.03%-2.25%) misused benzodiazepines at least once, and 0.2% (95% CI, 0.15%-0.22%) had benzodiazepine use disorders. Among benzodiazepine users, 17.1% (95% CI, 16.30%-17.93%) misused benzodiazepines, and 1.5% (95% CI, 1.26%-1.72%) had benzodiazepine use disorders. Benzodiazepine use was associated with emergency room visits, suicidal ideation, use of most substances, and mental disorders. Benzodiazepine misuse without use disorders was associated with younger age, male sex, being black, poor educational attainment, being uninsured and unemployed, being single, having family income below $50,000, and having suicidal ideation and other specific substan
```

### Paper 41/44 — `P-BBC293B343`
- **paper_id:** `P-BBC293B343`
- **Title:** The epidemiology of benzodiazepine misuse: A systematic review
- **Authors:** Votaw VR, Geyer R, Rieselbach MM, McHugh RK (2019) · **Venue:** Drug and alcohol dependence
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Sedative / Benzodiazepine UD (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 308 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Benzodiazepine misuse is a growing public health problem, with increases in benzodiazepine-related overdose deaths and emergency room visits in recent years. However, relatively little attention has been paid to this emergent problem. We systematically reviewed epidemiological studies on benzodiazepine misuse to identify key findings, limitations, and future directions for research. Methods PubMed and PsychINFO databases were searched through February 2019 for peer-reviewed publications on benzodiazepine misuse (e.g., use without a prescription; at a higher frequency or dose than prescribed). Eligibility criteria included human studies that focused on the prevalence, trends, correlates, motives, patterns, sources, and consequences of benzodiazepine misuse. Results The search identified 1970 publications, and 351 articles were eligible for data extraction and inclusion. In 2017, benzodiazepines and other tranquilizers were the third most commonly misused illicit or prescription drug in the U.S. (approximately 2.2% of the population). Worldwide rates of misuse appear to be similar to those reported in the U.S. Factors associated with misuse include other substance use, receipt of a benzodiazepine prescription, and psychiatric symptoms and disorders. Benzodiazepine misuse encompasses heterogeneous presentations of motives, patterns, and sources. Moreover, misuse is ass
```

### Paper 42/44 — `P-BBED0F3F81`
- **paper_id:** `P-BBED0F3F81`
- **Title:** Neural bases for addictive properties of benzodiazepines
- **Authors:** Tan KR, Brown M, Labouèbe G, Yvon C et al. (2010) · **Venue:** Nature
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 462 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Benzodiazepines are widely used in clinics and for recreational purposes, but will lead to addiction in vulnerable individuals. Addictive drugs increase the levels of dopamine and also trigger long-lasting synaptic adaptations in the mesolimbic reward system that ultimately may induce the pathological behaviour. The neural basis for the addictive nature of benzodiazepines, however, remains elusive. Here we show that benzodiazepines increase firing of dopamine neurons of the ventral tegmental area through the positive modulation of GABA(A) (gamma-aminobutyric acid type A) receptors in nearby interneurons. Such disinhibition, which relies on alpha1-containing GABA(A) receptors expressed in these cells, triggers drug-evoked synaptic plasticity in excitatory afferents onto dopamine neurons and underlies drug reinforcement. Taken together, our data provide evidence that benzodiazepines share defining pharmacological features of addictive drugs through cell-type-specific expression of alpha1-containing GABA(A) receptors in the ventral tegmental area. The data also indicate that subunit-selective benzodiazepines sparing alpha1 may be devoid of addiction liability.
```

### Paper 43/44 — `P-A2B460C0FF`
- **paper_id:** `P-A2B460C0FF`
- **Title:** A population-based Swedish Twin and Sibling Study of cannabis, stimulant and sedative abuse in men
- **Authors:** Kendler KS, Ohlsson H, Maes HH, Sundquist K et al. (2015) · **Venue:** Drug and alcohol dependence
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Prior studies, utilizing interview-based assessments, suggest that most of the genetic risk factors for drug abuse (DA) are non-specific with a minority acting specifically on risk for abuse of particular psychoactive substance classes. We seek to replicate these findings using objective national registry data. Methods We examined abuse of cannabis, stimulants (including cocaine) and sedatives ascertained from national Swedish registers in male-male monozygotic (1720 pairs) and dizygotic twins (1219 pairs) combined with near-age full siblings (76,457 pairs) to provide sufficient power. Modeling was performed using Mx. Results A common pathway model fitted better than an independent pathway model. The latent liability to DA was highly heritable but also influenced by shared environment. Cannabis, stimulant and sedative abuse all loaded strongly on the common factor. Estimates for the total heritability for the three forms of substance abuse ranged from 64 to 70%. Between 75 and 90% of that genetic risk was non-specific, coming from the common factor with the remainder deriving from substance specific genetic risk factors. By contrast, all of the shared environmental effects, which accounted for 18-20% of the variance in liability, were non-specific. Conclusions In accord with prior studies based on personal interviews, the large preponderance of genetic risk factors
```

### Paper 44/44 — `P-F1F88B4276`
- **paper_id:** `P-F1F88B4276`
- **Title:** Genetic markers of a Munc13 protein family member, BAIAP3, are gender specifically associated with anxiety and benzodiazepine abuse in mice and humans
- **Authors:** Wojcik SM, Tantra M, Stepniak B, Man KN et al. (2013) · **Venue:** Molecular medicine (Cambridge, Mass.)
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Sedative / Benzodiazepine UD)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 43 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Anxiety disorders and substance abuse, including benzodiazepine use disorder, frequently occur together. Unfortunately, treatment of anxiety disorders still includes benzodiazepines, and patients with an existing comorbid benzodiazepine use disorder or a genetic susceptibility for benzodiazepine use disorder may be at risk of adverse treatment outcomes. The identification of genetic predictors for anxiety disorders, and especially for benzodiazepine use disorder, could aid the selection of the best treatment option and improve clinical outcomes. The brain-specific angiogenesis inhibitor I-associated protein 3 (Baiap3) is a member of the mammalian uncoordinated 13 (Munc13) protein family of synaptic regulators of neurotransmitter exocytosis, with a striking expression pattern in amygdalae, hypothalamus and periaqueductal gray. Deletion of Baiap3 in mice leads to enhanced seizure propensity and increased anxiety, with the latter being more pronounced in female than in male animals. We hypothesized that genetic variation in human BAIAP3 may also be associated with anxiety. By using a phenotype-based genetic association study, we identified two human BAIAP3 single-nucleotide polymorphism risk genotypes (AA for rs2235632, TT for rs1132358) that show a significant association with anxiety in women and, surprisingly, with benzodiazepine abuse in men. Returning to mice, we found that m
```
