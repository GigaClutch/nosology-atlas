# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`stimulant_use_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/stimulant_use_disorder/01_extractions.json`
- **Papers in Packet:** 37 (including 19 scouted landmarks) across 15 disciplines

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

# TARGET DIAGNOSIS: Stimulant Use Disorder (`stimulant_use_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `substance_addictive` | **Prevalence:** ~0.6–0.8% global (12-mo)
- **DSM-5-TR:** F14 / F15 | **ICD-11:** 6C45 / 6C46 | **HiTOP:** Disinhibited Externalizing
- **Summary:** Problematic amphetamine-type or cocaine use; high comorbidity with ADHD, mood disorders, and substance-induced psychosis.
- **Total Corpus Surveyed:** 61 works | **Core Packet:** 37 works across 15 disciplines
- **Relevance Mix:** comorbidity_interface: 3, core_primary: 34
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Bioethics & Mental Health Law: 1, Clinical Psychology: 1, Cognitive Psychology & Science: 3, Critical Psychiatry: 1, Epidemiology: 3, Genetics & Genomics: 1, History of Psychiatry: 2, Lived Experience & Mad Studies: 2, Neuroscience: 3, Phenomenology: 1, Philosophy of Psychiatry: 1, Psychiatry & Clinical Medicine: 6, Psychopharmacology: 7, Sociology: 3

Write ONLY the valid JSON array to: `outputs/stimulant_use_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/37 — `P-710A44F95B`
- **paper_id:** `P-710A44F95B`
- **Title:** Prescription Stimulant Use, Misuse, and Use Disorder Among US Adults Aged 18 to 64 Years
- **Authors:** Beth Han, Christopher M Jones, Nora D Volkow, S Michaela Rikard et al. (2025) · **Venue:** JAMA psychiatry
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
IMPORTANCE: Stimulants are increasingly prescribed for US adults. Whether such prescribing is associated with misuse and prescription stimulant use disorder (PSUD) is less understood. OBJECTIVES: To examine (1) sex- and age-specific trends in the number of persons dispensed stimulants and trends in dispensed prescription stimulants by prescriber specialty in 2019 through 2022; (2) prevalence of misuse and PSUD by use of prescription amphetamine-type stimulants (hereafter referred to as amphetamines) and methylphenidate; and (3) PSUD prevalence and sociodemographic and behavioral health correlates among persons using prescription stimulants with and without prescription stimulant misuse. DESIGN, SETTING, AND PARTICIPANTS: This cross-sectional survey study used the 2019-2022 IQVIA Total Patient Tracker and National Prescription Audit New to Brand databases and the 2021-2022 National Surveys on Drug Use and Health (NSDUH) (community-dwelling 18- to 64-year-old individuals). Data analysis was performed from March to April 2024. EXPOSURE: Past-year use of prescription stimulants. MAIN OUTCOMES AND MEASURES: PSUD using DSM-5 criteria. RESULTS: Of the sampled 83 762 adults aged 18 to 64 years, 33.8% (unweighted) were aged 18 to 25 years, 53.0% (unweighted) were aged 26 to 49 years, and 56.0% (unweighted) were women. Among those using prescription stimulants, 25.3% (95% CI, 23.8%-26.8%) reported misuse, and 9.0% (95% CI, 8.0%-10.0%) had PSUD. Among those with PSUD, 72.9% (95% CI, 68.3%-77.6%) solely used their own prescribed stimulants, 87.1% (95% CI, 82.3%-90.8%) used amphetamines, 42.5% (95% CI, 36.6%-48.5%) reported no misuse, and 63.6% (95% CI, 56.8%-69.8%) had mild PSUD. Individuals using amphetamines, compared with those using methylphenidate, had higher prevalence ratios of misuse (3.1 [95% CI, 2.2-4.3]) and PSUD (2.2 [95% CI, 1.3-3.8]). The largest increase in the number of individuals dispensed prescription stimulants was among women aged 35 to 64 years, from 1.2 million in quarter 1 of 2019 to 1.7 million in quarter 4 of 2022 (average quarterly percentage change, 2.6% [95% CI, 2.1%-3.1%]). The prevalence of prescription stimulant misuse was lower among women aged 35 to 64 years using these medications (13.7% [95% CI, 11.1%-16.8%]) than other sex- and age-specific subgroups (ranging from 22.0% [95% CI, 17.9%-26.7%] for men aged 35-64 years to 36.8% [95% CI, 32.6%-41.2%] for women aged 18-25 years). CONCLUSIONS AND RELEVANCE: High prevalence of prescription stimulant misuse and PSUD (regardless of misuse status) suggests the importance of ensuring clinically appropriate use and of screening for and treating PSUD among all adults prescribed stimulants, especially those using amphetamines. Findings may suggest potential progress in addressing the mental health care gap for middle-aged women and the need for evidence-based clinical guidance and training on benefits and risks of prescription stimulants for adults.
```

### Paper 2/37 — `P-16DE3FAE5E`
- **paper_id:** `P-16DE3FAE5E`
- **Title:** Healthcare provider stigma toward patients with substance use disorders
- **Authors:** Carrigan L Parish, Daniel J Feaster, Harold A Pollack, Viviana E Horigian et al. (2025) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (4 mentions))
- **Discipline Hint:** `sociology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND AND AIMS: The overdose epidemic accounts for more than 89 000 deaths across the United States annually. Despite the availability of medications and therapies to treat substance use disorders (SUD), most people remain untreated. Stigma towards treating patients with SUD has been identified as a potential barrier to SUD treatment. This study aimed to quantify the prevalence and intensity of provider stigma towards patients with SUD, by substance use type and compared with other conditions, and its relationship to providers' clinical practices. DESIGN: National probability sample survey (October 2020-October 2022). SETTING: USA; online/paper questionnaire. PARTICIPANTS: Primary care (PCPs) and emergency medicine physicians (EMPs) and dentists randomly selected from the American Medical and Dental Associations. Data were collected from 1240 participants (Council of American Survey Research Organizations response rate 53.6%). MEASUREMENTS: The main outcome was self-reported provider stigma towards people with SUD, assessed by the Medical Condition Regard Scale. Providers indicated their agreement with 11 statements concerning three SUD categories [opioids (OUD), stimulants, alcohol (AUD)], Type II diabetes, depressive disorder and HIV. Mixed models compared stigma levels across conditions and by clinician group. Clinicians were assessed about their screening, referral and treatment practices. FINDINGS: The lowest stigma rating was for diabetes (mean = 23.2; standard deviation = 6.5) and the highest for stimulant use disorders (mean = 36.3; standard deviation = 10.7). Stigma towards OUD was statistically significantly higher than AUD [effect size (ES) = 0.49, 95% confidence interval (CI) = (0.42-0.57), P < 0.001], while stigma towards stimulant use disorders was statistically significantly higher than OUD [ES = 0.11, 95% CI = (-0.04 to 0.19), P < 0.004]. EMPs had statistically significantly higher stigma scores than PCPs (P < 0.001), while PCPs reported significantly higher stigma scores than did dentists (P < 0.014). Lower stigma scores were associated with provision of SUD referrals [ES = -0.37, 95% CI = (-0.66 to -0.07)], providing medications for OUD [stigma scores: AUD (ES = -0.44, 95% CI = [-0.73 to -0.15]), OUD (ES = -1.26, 95% CI = [-1.55 to -0.97]) and stimulant use disorder (ES = -0.73, 95% CI = [-1.02 to -0.44])] and having available SUD consultation [stigma scores: AUD (ES = -0.48, 95% CI = [-0.67 to -0.28]), OUD (ES = -0.51, 95% CI = [-0.86 to -0.37]) and stimulant use disorder (ES = -0.59, 95% CI = [-0.78 to -0.39])]. CONCLUSIONS: Among US primary care and emergency medicine physician workforces, provider stigma towards substance use disorders appears to be higher than for opioid, stimulant and alcohol use disorders and negatively associated with providers' clinical practices.
```

### Paper 3/37 — `P-1F6F171D77`
- **paper_id:** `P-1F6F171D77`
- **Title:** Pharmacotherapy for Cocaine Use Disorder-a Systematic Review and Meta-analysis
- **Authors:** Brian Chan, Karli Kondo, Michele Freeman, Chelsea Ayers et al. (2019) · **Venue:** Journal of general internal medicine
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Stimulant Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 111 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Currently, there are no accepted FDA-approved pharmacotherapies for cocaine use disorder, though numerous medications have been tested in clinical trials. We conducted a systematic review and meta-analysis to better understand the effectiveness of pharmacotherapy for cocaine use disorder. METHODS: We searched multiple data sources (MEDLINE, PsycINFO, and Cochrane Library) through November 2017 for systematic reviews and randomized controlled trials (RCTs) of pharmacological interventions in adults with cocaine use disorder. When possible, we combined the findings of trials with comparable interventions and outcome measures in random-effects meta-analyses. We assessed the risk of bias of individual trials and the strength of evidence for each outcome using standardized criteria. Outcomes included continuous abstinence (3+ consecutive weeks); cocaine use; harms; and study retention. For relapse prevention studies (participants abstinent at baseline), we examined lapse (first cocaine positive or missing UDS) and relapse (two consecutive cocaine positive or missed UDS'). RESULTS: Sixty-six different drugs or drug combinations were studied in seven systematic reviews and 48 RCTs that met inclusion criteria. Antidepressants were the most widely studied drug class (38 RCTs) but appear to have no effect on cocaine use or treatment retention. Increased abstinence was found with bupropion (2 RCTs: RR 1.63, 95% CI 1.02 to 2.59), topiramate (2 RCTs: RR 2.56, 95% CI 1.39 to 4.73), and psychostimulants (14 RCTs: RR 1.36, 95% CI 1.05 to 1.77), though the strength of evidence for these findings was low. We found moderate strength of evidence that antipsychotics improved treatment retention (8 RCTs: RR 1.33, 95% CI 1.03 to 1.75). DISCUSSION: Most of the pharmacotherapies studied were not effective for treating cocaine use disorder. Bupropion, psychostimulants, and topiramate may improve abstinence, and antipsychotics may improve retention. Contingency management and behavioral interventions along with pharmacotherapy should continue to be explored. SR REGISTRATION: Prospero CRD42018085667.
```

### Paper 4/37 — `P-8491FEA00F`
- **paper_id:** `P-8491FEA00F`
- **Title:** Prescription psychostimulants for the treatment of stimulant use disorder: a systematic review and meta-analysis
- **Authors:** Vitor S Tardelli, Adam Bisaga, Felipe B Arcadepani, Gilberto Gerra et al. (2020) · **Venue:** Psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Stimulant Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 120 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
RATIONALE: Agonist-based pharmacologic intervention is an accepted approach in treatment of opioid and tobacco use disorders. OBJECTIVES: We conducted a systematic review and meta-analysis to evaluate usefulness of an agonist approach as treatment of (psycho)stimulant use disorder (PSUD). METHODS: We reviewed PubMed/Medline, LILACS, and ClinicalTrials.gov databases searching for randomized, double-blind, placebo-controlled, parallel-design studies evaluating outcomes of individuals treated for cocaine- or amphetamine-type substance use disorder. We combined results of all trials that included the following prescription psychostimulants (PPs): modafinil, methylphenidate, or amphetamines (mixed amphetamine salts, lisdexamphetamine, and dextroamphetamine). The combined sample consisted of 2889 patients. Outcomes of interest included the following: drug abstinence (defined as 2-3 weeks of sustained abstinence and the average maximum days of consecutive abstinence), percentage of drug-negative urine tests across trial, and retention in treatment. We conducted random-effects meta-analyses and assessed quality of evidence using the GRADE system. RESULTS: Thirty-eight trials were included. Treatment with PPs increases rates of sustained abstinence [risk ratio (RR) = 1.45, 95% confidence interval (CI) = (1.10, 1.92)] and duration of abstinence [mean difference (MD) = 3.34, 95% CI = (1.06, 5.62)] in patients with PSUD, particularly those with cocaine use disorder (very low-quality evidence). Prescription amphetamines were particularly efficacious in promoting sustained abstinence in patients with cocaine use disorder [RR = 2.44, 95% CI = (1.66, 3.58)], and higher doses of PPs were particularly efficacious for treatment of cocaine use disorder [RR = 1.95, 95% CI = (1.38, 2.77)] (moderate-quality evidence). Treatment with prescription amphetamines also yielded more cocaine-negative urines [MD = 8.37%, 95% CI = (3.75, 12.98)]. There was no effect of PPs on the retention in treatment. CONCLUSION: Prescription psychostimulants, particularly prescription amphetamines given in robust doses, have a clinically significant beneficial effect to promote abstinence in the treatment of individuals with PSUD, specifically the population with cocaine use disorder.
```

### Paper 5/37 — `P-14523334DF`
- **paper_id:** `P-14523334DF`
- **Title:** Cocaine Cues and Dopamine in Dorsal Striatum: Mechanism of Craving in Cocaine Addiction
- **Authors:** Nora D. Volkow, Gene‐Jack Wang, Frank Telang, Joanna S. Fowler et al. (2006) · **Venue:** Journal of Neuroscience
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 1321 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The ability of drugs of abuse to increase dopamine in nucleus accumbens underlies their reinforcing effects. However, preclinical studies have shown that with repeated drug exposure neutral stimuli paired with the drug (conditioned stimuli) start to increase dopamine by themselves, which is an effect that could underlie drug-seeking behavior. Here we test whether dopamine increases occur to conditioned stimuli in human subjects addicted to cocaine and whether this is associated with drug craving. We tested eighteen cocaine-addicted subjects using positron emission tomography and [11C]raclopride (dopamine D2 receptor radioligand sensitive to competition with endogenous dopamine). We measured changes in dopamine by comparing the specific binding of [11C]raclopride when subjects watched a neutral video (nature scenes) versus when they watched a cocaine-cue video (scenes of subjects smoking cocaine). The specific binding of [11C]raclopride in dorsal (caudate and putamen) but not in ventral striatum (in which nucleus accumbens is located) was significantly reduced in the cocaine-cue condition and the magnitude of this reduction correlated with self-reports of craving. Moreover, subjects with the highest scores on measures of withdrawal symptoms and of addiction severity that have been shown to predict treatment outcomes, had the largest dopamine changes in dorsal striatum. This provides evidence that dopamine in the dorsal striatum (region implicated in habit learning and in action initiation) is involved with craving and is a fundamental component of addiction. Because craving is a key contributor to relapse, strategies aimed at inhibiting dopamine increases from conditioned responses are likely to be therapeutically beneficial in cocaine addiction.
```

### Paper 6/37 — `P-7F99EE3ACC`
- **paper_id:** `P-7F99EE3ACC`
- **Title:** Psychosocial Interventions for Amphetamine Type Stimulant Use Disorder: An Overview of Systematic Reviews
- **Authors:** Mai Thi Ngoc Tran, Quang Hung Luong, Giang Le Minh, Michael P Dunne et al. (2021) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 29 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction: Amphetamine-type stimulants (ATS) use is a global concern due to increased usage and the harm to physical, mental, and social well-being. The objective of this overview of systematic reviews is to summarise trial results of psychosocial interventions and describe their efficacy and safety. Methods: We searched seven bibliographic databases to November 2020 for systematic reviews examining ATS misuse treatment by psychosocial interventions. Given the apparent incompleteness of the included reviews, we undertook a supplemental meta-analysis of all eligible primary studies. Results: We included 11 systematic reviews of moderate to high quality and 39 primary studies which assessed the outcomes of psychosocial interventions on people who use ATS. The key findings include: (1) There were conflicting results about the effectiveness of psychosocial interventions among reviews, which may confuse decision-makers in selecting treatment. (2) In the supplemental meta-analysis, relative to usual care (only counselling or self-help materials), membership of a psychological intervention group was associated with an important reduction in drug usage [risk ratio (RR) 0.80, 95% CI: 0.75 to 0.85]. Patients in psychological interventions used injectables substantially less [odds ratio (OR) 0.35, 95% CI: 0.24 to 0.49]. The risk of unsafe sex in the psychosocial intervention group was lower than in the control group (RR 0.49, 95% CI: 0.34 to 0.71). The combination of therapies reduced 1.51 day using drugs in the preceding 30 days (95% CI: -2.36 to -0.67) compared to cognitive behavioural therapy intervention alone. (3) Compared to usual care, cognitive behavioural therapy was less likely to be retained at follow-up (RR 0.89, 95% CI: 0.82 to 0.97; high-quality evidence). However, the additional of contingency management strategy can make an important improvement upon retention (RR 1.42, 95%CI: 1.25 to 1.62). Authors' Conclusions: Integrated models are more effective than a single-treatment strategy. Comprehensive and sustained psychosocial interventions can help to reduce use of ATS and other drugs, risk behaviours and mental disorders, and significantly improve treatment adherence.
```

### Paper 7/37 — `P-173FA95535`
- **paper_id:** `P-173FA95535`
- **Title:** Cocaine Use Disorder (CUD): Current Clinical Perspectives
- **Authors:** Elizabeth K C Schwartz, Noah R Wolkowicz, Joao P De Aquino, R Ross MacLean et al. (2022) · **Venue:** Substance abuse and rehabilitation
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 68 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cocaine use disorder (CUD) is a devastating disorder, impacting both individuals and society. Individuals with CUD face many barriers in accessing treatment for CUD, and most individuals with CUD never receive treatment. In this review, we provide an overview of CUD, including risk factors for CUD, common co-occurring disorders, acute and chronic effects of cocaine use, and currently available pharmacological and behavioral treatments. There are no FDA-approved pharmacological treatments for CUD. Future studies with larger sample sizes and testing treatment combinations are warranted. However, individuals with CUD and co-occurring disorders (eg, a mood or anxiety disorder) may benefit from medication treatments. There are behavioral interventions that have demonstrated efficacy in treating CUD - contingency management (CM) and cognitive-behavioral therapy for substance use disorders (CBT-SUD) in particular - however many barriers remain in delivering these treatments to patients. Following the discussion of current treatments, we highlight some promising emerging treatments, as well as offer a framework that can be used in building a treatment plan for individuals with CUD.
```

### Paper 8/37 — `P-101D6E9434`
- **paper_id:** `P-101D6E9434`
- **Title:** The treatment of cocaine use disorder
- **Authors:** Kyle M Kampman (2019) · **Venue:** Science advances
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Stimulant Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 198 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cocaine use continues to be a serious worldwide public health problem. Cocaine abuse is associated with substantial morbidity and mortality. Cocaine overdose deaths are increasing in the United States and, in certain populations, outnumber heroin and opiate overdose deaths. Psychosocial treatments remain the treatments of choice for cocaine use disorder (CUD), with standard approaches including contingency management and cognitive behavioral therapy. However, the effect sizes of these treatments are not large, and they are not effective for most patients. Consequently, investigators have sought to develop pharmacological agents to augment the efficacy of psychosocial treatments. Despite these efforts, no medications have yet been proven to be safe and effective for the treatment of CUD. The most promising pharmacological strategies for CUD treatment thus far include the use of dopamine agonists, such as long-acting amphetamine and modafinil or glutamatergic and GABAergic agents such as topiramate. Combination drugs may be especially promising.
```

### Paper 9/37 — `P-5B467D69E2`
- **paper_id:** `P-5B467D69E2`
- **Title:** Transcranial magnetic stimulation for the treatment of cocaine addiction: evidence to date
- **Authors:** Corinna Bolloni, Paola Badas, Giorgio Corona, Marco Diana (2018) · **Venue:** Substance abuse and rehabilitation
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There is a common consensus in considering substance-use disorders (SUDs) a devastating chronic illness with social and psychological impact. Despite significant progress in understanding the neurobiology of SUDs, therapeutic advances have proceeded at a slower pace, in particular for cocaine-use disorder (CUD). Transcranial magnetic stimulation (TMS) is gaining support as a safe and cost-effective tool in the treatment of SUDs. In this review, we consider human studies that have investigated the efficacy of TMS in achieving therapeutic benefits in treating CUD. All studies conducted to date that have evaluated the therapeutic effect of TMS in CUD are included. We focus on the protocol of stimulation applied, emphasizing the neurophysiological effects of coils employed related to outcomes. Moreover, we examine the subjective and objective measurements used to assess the therapeutic effects along the timeline considered. The revision of scientific literatures underscores the therapeutic potential of TMS in treating CUD. However, the variability in stimulation protocols applied and the lack of methodological control do not allow us to draw firm conclusions, and further studies are warranted to examine the interaction between TMS patterns of stimulation relative to clinical outcomes in depth.
```

### Paper 10/37 — `P-3AD771CF03`
- **paper_id:** `P-3AD771CF03`
- **Title:** Burden of disease due to amphetamines, cannabis, cocaine, and opioid use disorders in South America, 1990–2019: a systematic analysis of the Global Burden of Disease Study 2019
- **Authors:** João Maurício Castaldelli-Maia, Yuan‐Pang Wang, André R. Brunoni, André Faro et al. (2023) · **Venue:** The Lancet Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with opioid use disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 74 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: South America's substance use profile, poverty, income inequality, and cocaine-supplier role make it a unique place for substance use research. This study investigated the burden of disease attributable to amphetamine use disorder, cannabis use disorder (CAD), cocaine use disorder, and opioid use disorder (OUD) in South America from 1990 to 2019, on the basis of the Global Burden of Diseases, Injuries, and Risk Factors Study (GBD) 2019. METHODS: GBD 2019 estimated the incidence, prevalence, mortality, years of life lost (YLL), years of life lived with disability (YLD), and disability-adjusted life-years (DALYs) due to substance use disorders in each of the 12 South American countries (Argentina, Bolivia, Brazil, Chile, Colombia, Ecuador, Guyana, Paraguay, Peru, Suriname, Uruguay, and Venezuela). Data were modelled using standardised tools (ie, the Cause of Death Ensemble model, spatio-temporal Gaussian process regression, and disease modelling meta-regression) to generate estimates of each quantity of interest by sex, location, and year. The analysis included comparisons by sex and country, and against regional and global estimates. FINDINGS: In 2019, the highest amphetamine use disorder burden per 100 000 population in South America was in Peru (66 DALYs). CAD DALY rates per 100 000 in South America were stable between 1990 and 2019, except in Chile and Colombia, which had the highest rates in 2019 (19 DALYs for Chile and 18 DALYs for Colombia). OUD DALYs per 100 000 increased during the period in Brazil and Peru, which in 2019 had the highest rates in South America (82 DALYs for Brazil and 70 DALYs for Peru). In 2019, Brazil had the highest cocaine use disorder DALYs per 100 000 (45 DALYs), nearly double its rate in 1990. DALY rates were higher in males than females for each substance use disorder, except in Paraguay. The overall burden of substance use disorders was higher in males than in females, mainly because of cocaine use disorder and CAD, whereas for amphetamine use disorder, the difference between sexes was minimal, and for OUD there was no difference. For males and females, the highest rate of substance use disorders DALYs per 100 000 was for OUD except in Argentina (in males, 58 DALYs for cocaine use disorder vs 52 DALYs for OUD) and in Paraguay (in females, 77 for amphetamine use disorder vs 50 for OUD). CAD DALY rates were generally the lowest among the substance use disorders for males and females. Amphetamine use disorder YLD rates were reasonably stable throughout the period and were highest in Peru, Paraguay, and Uruguay (>40 YLD per 100 000). For CAD, YLD rates were stable in all countries except Chile and Colombia. Cocaine use disorder YLD rates per 100 000 for the top four countries (Argentina, Uruguay, Chile, and Brazil) increased from 1990 to 2010 (eg, from 19 to 33 in Brazil), but decreased between 2010 and 2019 (eg, from 36 to 31 in Chile). For OUD, YLD rates showed a slight increase in most countries apart from Brazil, which increased from 52 in 1990 to 80 in 2019 and was top among the countries. Amphetamine use disorder YLL rates per 100 000 were highest in Suriname and Peru during the period, although in Suriname it increased from 2·7 in 2010 to 3·2 in 2019, whereas in Peru it decreased from 2·1 to 1·7. The highest YLL rate for cocaine use disorder was in Brazil, which increased from 3·7 in 1990 to 18·1 in 2019. Between 2000 and 2019, Chile and Uruguay showed the highest OUD YLL rates (11·6 for Chile and 10·9 for Uruguay). A high incidence of CAD was found in Chile, Colombia, Guyana, and Suriname. There were high incidences of amphetamine use disorder in Paraguay, cocaine use disorder in Argentina, and OUD in Ecuador. A decrease in annual prevalence for substance use disorders during the period was observed in Venezuela (amphetamine use disorder, CAD, and OUD), Brazil (CAD and amphetamine use disorder), Colombia (amphetamine use disorder and cocaine use disorder), Peru (amphetamine use disorder and cocaine use disorder), Chile and Suriname (amphetamine use disorder), Uruguay (CAD), and Bolivia (OUD). Overall, the cocaine use disorder burden stabilised then decreased. OUD was less pr
```

### Paper 11/37 — `P-4BEF04EA6D`
- **paper_id:** `P-4BEF04EA6D`
- **Title:** Substance-related intrusive memories in cocaine use disorder are different from but associated with craving
- **Authors:** Amelie Zacher, Lina Dietiker, Victoria Häffner, Francesco Bavato et al. (2026) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND AND AIMS: Cocaine use disorder (CUD) is a significant global health concern, characterized by persistent craving despite severe consequences. Recent theories highlight maladaptive memory processes - such as intrusive, vivid recollections of past substance use that arise spontaneously in daily life - as key contributors to craving and relapse; however, empirical studies examining such substance-related intrusions in naturalistic contexts remain scarce. This study therefore used ecological momentary assessment (EMA) to investigate the frequency, phenomenology and emotional and behavioural correlates of substance-related memory intrusions in individuals with CUD, and how these relate to craving, cocaine use severity (CUS) and psychotherapy experience. DESIGN: A 14-day EMA study captured event-based reports of intrusions, craving and related experiences in participants diagnosed with CUD. SETTING: The study was conducted in Switzerland in a naturalistic setting, with data collected via individuals' smartphones. PARTICIPANTS: N = 43 participants (recruited in Switzerland, 16% female; 18-59 years old, median compliance rate 82.8%) with a current DSM-5 diagnosis of CUD made a total of n = 360 event-based reports that were analysed. MEASUREMENTS: EMA reports included intrusion episode types (pure intrusions, intrusions with subsequent or simultaneous craving or pure craving), intrusion characteristics (vividness, intrusiveness, modalities), craving intensity, episode triggers and cognitive-behavioural, emotional and physiological responses. CUS was assessed based on use quantity, duration and obsessive-compulsive use symptoms. FINDINGS: Participants recorded an average of 8.4 episodes (standard deviation = 5.8) across 14 days. Intrusions frequently occurred independently of craving (42.4%) but were statistically significantly associated with greater craving intensity when more vivid (unstandardized regression coefficient b = 0.53, P = 0.002) and intrusive (b = 0.48, P < 0.001). Episodes involving craving were characterized by greater distress (b = 1.52-2.17, all P < 0.001) and greater loss of control (b = 2.41-3.22, all P < 0.001) and were associated with higher odds of reporting obtaining cocaine (odds ratio = 19.90, P < 0.001). Higher CUS predicted more frequent intrusion episodes (unstandardized regression coefficient β = 0.52, P < 0.001), while psychotherapy experience was associated with lower vividness (b = -1.45, P = 0.008), intrusiveness (b = -1.33, P = 0.004) and craving intensity (b = -1.56, P = 0.010). CONCLUSIONS: Substance-related memory intrusions in people with cocaine use disorder are distinct cognitive-affective events that often occur independently of craving but are closely linked to its intensity, particularly when experienced as vivid and emotionally charged. Targeting these features through behavioural or pharmacological interventions may help mitigate craving-driven distress and impulsive use-related behaviour.
```

### Paper 12/37 — `P-730743B446`
- **paper_id:** `P-730743B446`
- **Title:** Psychometric properties of the Treatment Effectiveness Assessment in methamphetamine use disorder
- **Authors:** Hoa T Vo, Alexandra Kulikova, Taryn L Mayes, Thomas Carmody et al. (2023) · **Venue:** Journal of substance use and addiction treatment
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Stimulant Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
INTRODUCTION: The ability for people living with stimulant use disorder to live meaningful lives requires not only abstinence from addictive substances, but also healthy engagement with their community, lifestyle practices, and overall health. The Treatment Effectiveness Assessment (TEA) assesses components of recovery consisting of four functional domains: substance use, health, lifestyle, and community. This secondary data analysis of 403 participants with severe methamphetamine use disorder tested the reliability and validity of the TEA. METHODS: Participants were enrolled in the Accelerated Development of Additive Pharmacotherapy Treatment (ADAPT-2) for methamphetamine use disorder. The study used total TEA and domain scores at baseline to assess factor structure and internal consistency, as well as construct validity related to substance cravings (visual analog scale [VAS]), quality of life (quality-of-life assessment [QoL]), mental health (Patient Health Questionnaire-9 [PHQ-9], Concise Health Risk Tracking Scale Self-Report [CHRT-SR16]), and social support (CHRT-SR16). RESULTS: Individual TEA items showed moderate to large correlations with each other (r = 0.27-0.51; p < .001), and strong correlations to the total score (r = 0.69-0.78; p < .001). Internal consistency was strong (coefficient α = 0.73 [0.68-0.77]; coefficient ω = 0.73 [0.69-0.78]). Construct validity was acceptable, with the strongest correlation between the TEA Health item and the general health status item on the QoL (r = 0.53, p < .001). CONCLUSIONS: TEA has acceptable levels of reliability and validity supporting prior similar findings in a sample of participants with moderate to severe methamphetamine use disorder. Results from this study provide support for its use in assessing clinically meaningful changes beyond simply reduced substance use.
```

### Paper 13/37 — `P-1ECD5629DD`
- **paper_id:** `P-1ECD5629DD`
- **Title:** A psychometric evaluation of the Concise Health Risk Tracking Self-Report (CHRT-SR)- a measure of suicidality-in patients with stimulant use disorder
- **Authors:** Katherine Sanchez, Michael O Killian, Taryn L Mayes, Tracy L Greer et al. (2018) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Stimulant use disorders are both common and associated with suicidal ideation and attempts. The psychometric properties of the 12-item Concise Health Risk Tracking Scale Self-Report (CHRT-SR), a measure that was created to assess suicidal thinking and several factors associated with a propensity to act, has been established in persons with mood disorders. This is a secondary analysis to assess the CHRT-SR in 302 stimulant abusing patients that had participated in a clinical trial. A confirmatory factor analysis (CFA) was conducted to assess the factor validity of the 12-item CHRT-SR model with a second-order Propensity factor. The CHRT-SR total score and 2 factor scores (Propensity and Suicidal Thoughts) demonstrated acceptable internal consistency and test-retest reliabilities. These two subscales and the total score were modestly but significantly associated with measures of depression and life satisfaction, demonstrating construct validity. Two additional items assessing Impulsivity were also analyzed, and demonstrated acceptable internal consistency, test-retest reliability, and construct validity. The CHRT-SR appears to be a reliable and valid tool to assess suicidality in persons with stimulant use disorder.
```

### Paper 14/37 — `P-740139DDF1`
- **paper_id:** `P-740139DDF1`
- **Title:** Cocaine use disorder criteria in a clinical sample: an analysis using Item Response Theory, factor analysis, and network analysis
- **Authors:** M Sanchez-Garcia, A de la Rosa-Cáceres, C Díaz-Batanero, F Fernández-Calderón et al. (2022) · **Venue:** The American journal of drug and alcohol abuse
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: The conceptualization of substance use disorders (SUDs) was modified in successive editions of the DSM. Dimensionality and inclusion/exclusion of several criteria was studied using various analytic approaches.Objective: The study aimed to deepen our knowledge of the interrelationships between the diagnostic criteria for cocaine use disorder (CUD), applying three different analytical techniques: factor analysis, Item Response Theory (IRT) models, and network analysis.Methods: 425 (85.4% male) outpatients were evaluated for CUD using the Substance Dependence Severity Scale. Confirmatory Factor Analysis, 2-parameter logistic model (IRT) and network analysis were applied to analyze the relationships between the diagnostic criteria.Results: The results show that "legal problems" criterion is not congruent with the CUD measure on three analyses. Also, network analysis suggests the usefulness of the "craving" criterion. The criterion "quit/control" is the one that presents the best centrality indices and expected influence, showing strong relationships with the criteria of "craving," "tolerance," "neglect roles" and "activities given up."Conclusions: Network analysis appears to be a useful and complementary technique to factor analysis and IRT for understanding CUD. The "quit/control" criterion emerges as a central criterion to understand CUD.
```

### Paper 15/37 — `P-8188B7D2C8`
- **paper_id:** `P-8188B7D2C8`
- **Title:** Treatment of stimulant use disorder: A systematic review of reviews
- **Authors:** Claire Ronsley, Seonaid Nolan, Rod Knight, Kanna Hayashi et al. (2020) · **Venue:** PLoS ONE
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Stimulant Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 250 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
AIMS: Stimulant use disorder contributes to a substantial worldwide burden of disease, although evidence-based treatment options are limited. This systematic review of reviews aims to: (i) synthesize the available evidence on both psychosocial and pharmacological interventions for the treatment of stimulant use disorder; (ii) identify the most effective therapies to guide clinical practice, and (iii) highlight gaps for future study. METHODS: A systematic database search was conducted to identify systematic reviews and meta-analyses. Eligible studies were those that followed standard systematic review methodology and assessed randomized controlled trials focused on the efficacy of interventions for stimulant use disorder. Articles were critically appraised using an assessment tool adapted from Palmeteer et al. and categorized for quality as 'core' or 'supplementary' reviews. Evidence from the included reviews were further synthesized according to pharmacological or non-pharmacological management themes. RESULTS: Of 476 identified records, 29 systematic reviews examining eleven intervention modalities were included. The interventions identified include: contingency management, cognitive behavioural therapy, acupuncture, antidepressants, dopamine agonists, antipsychotics, anticonvulsants, disulfiram, opioid agonists, N-Acetylcysteine, and psychostimulants. There was sufficient evidence to support the efficacy of contingency management programs for treatment of stimulant use disorder. Psychostimulants, n-acetylcysteine, opioid agonist therapy, disulfiram and antidepressant pharmacological interventions were found to have insufficient evidence to support or discount their use. Results of this review do not support the use of all other treatment options. CONCLUSIONS: The results of this review supports the use of contingency management interventions for the treatment of stimulant use disorder. Although evidence to date is insufficient to support the clinical use of psychostimulants, our results demonstrate potential for future research in this area. Given the urgent need for effective pharmacological treatments for stimulant use disorder, high-quality primary research focused on the role of psychostimulant medications for the treatment of stimulant use disorder is needed.
```

### Paper 16/37 — `P-383A63BF20`
- **paper_id:** `P-383A63BF20`
- **Title:** Pharmacotherapy treatment of stimulant use disorder
- **Authors:** Mei T. Liu (2021) · **Venue:** Mental Health Clinician
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Stimulant Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Stimulant use disorder (SUD) is a public health problem in the United States that is associated with increased morbidity and mortality. Psychosocial interventions, such as cognitive behavioral therapy and contingency management, are the main treatment modality for SUDs and no pharmacotherapy is currently FDA approved for this indication. Although some medications show promising data for the treatment of SUD, the evidence remains inconsistent, and the clinical application is limited due to the heterogenicity of the population and the lack of studies in patients with various comorbidities. Selection of pharmacotherapy treatment for methamphetamine intoxication, persistent methamphetamine-associated psychosis with methamphetamine use disorder, and cocaine use disorder in patients with co-occurring OUD are discussed in 3 patient cases.
```

### Paper 17/37 — `P-6C3D5DEDE6`
- **paper_id:** `P-6C3D5DEDE6`
- **Title:** Pharmacotherapies for stimulant use disorder and co-occurring attention deficit hyperactivity disorder: protocol for a systematic review and a meta-analysis
- **Authors:** Henrique Nunes Pereira Oliva, Alejandra Pulido-Saavedra, Alisson M. Paredes Naveda, Emerson Forselius et al. (2025) · **Venue:** Frontiers in Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Stimulant Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `meta_analysis` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: Stimulant use disorder (StUD) and attention-deficit/hyperactivity disorder (ADHD) frequently co-occur. This comorbidity complicates treatment and worsens clinical outcomes. Despite the high prevalence, shared vulnerability and clinical relevance of this comorbidity, evidence on effective pharmacotherapies among individuals with this dual diagnosis remains limited. Materials and methods: This systematic review protocol is reported in accordance with the Preferred Reporting Items for Systematic Reviews and Meta-Analyses Protocols (PRISMA-P) statement and will include randomized controlled trials involving adults with comorbid StUD (cocaine, amphetamines, or methamphetamines) and ADHD. The following databases will be searched: PubMed, Embase, Scopus, and Web of Science. Covidence will be used to support independent screening and data extraction. Two reviewers will independently screen studies (title/abstract and full text). One author will extract data, which will be independently verified by a second reviewer. Quality assessment of included articles will be assessed using the Cochrane Risk of Bias instrument, and certainty of the evidence for each outcome will be assessed using Grading of Recommendations, Assessment, Development and Evaluations (GRADE) methodology. Primary outcomes include duration of continuous abstinence, odds of stimulant-negative urine samples, ADHD symptom changes, and medication adverse events. Where feasible, meta-analyses will be conducted using random-effects models. Significance and dissemination: This review will synthesize existing evidence on the efficacy of pharmacotherapies (stimulants and non-stimulants) for individuals with co-occurring StUD and ADHD. The results of this study will likely inform clinical practice by evaluating outcomes such as reduction in stimulant use and abstinence, and improvement in ADHD symptoms. Findings will be disseminated through peer-reviewed publication and presentations to reach both clinical and academic audiences. Systematic review registration: PROSPERO, CRD420250655356.
```

### Paper 18/37 — `P-EA53161A62`
- **paper_id:** `P-EA53161A62`
- **Title:** Extended-release buprenorphine treatment for opioid use disorder: A mixed-methods study of response and experience
- **Authors:** Natalie Lowry, Andrew McKechnie, Edward Day, Eilish Gilvarry et al. (2025) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (opioid use disorder) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `rct` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND AND AIMS: An investigation of 24 weeks of extended-release buprenorphine (BUP-XR; Sublocade®) treatment for adults with opioid use disorder (OUD). Study aims were to characterise variations in clinical response, investigate personal factors influencing BUP-XR experience and identify opportunities to tailor treatment interventions. DESIGN: A convergent parallel mixed-methods evaluation embedded in a five-centre, phase 3, randomised controlled trial of BUP-XR versus daily oral methadone or sublingual buprenorphine. SETTING: Four of five National Health Service addictions treatment clinics in England and Scotland from the trial. PARTICIPANTS: Participants were recruited after they completed the 24-week endpoint. Forty-nine participants (31%) from the trial completed the qualitative interview. MEASUREMENTS: Three outcome measures from the trial's dataset were used descriptively: (1) fortnightly clinic visit administered TimeLine Follow-Back interview and urine drug screen data on use of non-medical opioids, cocaine and benzodiazepines; (2) the frequency version of the 11-item Craving Experience Questionnaire administered at baseline and endpoint; and (3) the Structured Clinical Interview for DSM-5 disorders for diagnosis of early OUD and cocaine use disorder (CUD) remission. Data visualisation (by heatmap) identified drug use response sub-groups. A topic-guided, semi-structured qualitative interview was analysed by Interactive Categorisation. FINDINGS: Three response sub-groups were identified: Group 1 [14 (28.5%) of 49 participants] had the highest level of response, characterised by continuous abstinence from opioids, cocaine and benzodiazepines, improvements in craving control and mental and physical health in the majority, and a high level of remission and satisfaction with care; Group 2 [14 (28.5%) of 49 participants] had the next level of response, characterised by continuous abstinence from opioids, but some with opioid craving and some with compensatory use of cocaine and benzodiazepine to cope with anxiety and stress; Group 3 [21 (43.0%) of 49 participants] were not continuously abstinent from opioids during follow-up, the majority had dual OUD and CUD at trial enrolment, some reported breakthrough opioid withdrawal symptoms during follow-up, the majority reported improvements in mental health, but many reported opioid and cocaine cravings and compensatory use of cocaine and benzodiazepines. CONCLUSIONS: There appears to be variation in response and experience of extended-release buprenorphine during the first six months of treatment, depending on substance use and physical health. This highlights the need for tailored treatment plans based on differing individual needs.
```

### Paper 19/37 — `P-FB8AC9CE09`
- **paper_id:** `P-FB8AC9CE09`
- **Title:** The experience of methamphetamine use disorder and the negative consequences of relapse – a qualitative study
- **Authors:** Talia Naomi Klein, Daniel R Terry, Blake Peck (2023) · **Venue:** Journal of Addictive Diseases
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Notes that relapse within the first 12 months of recovery may be as high as 85%, while research on how relapse is lived is limited. The study investigates that experience qualitatively. Only the opening of the abstract was seen, so its themes are not summarised.
```

### Paper 20/37 — `P-34DA7B8C19`
- **paper_id:** `P-34DA7B8C19`
- **Title:** Conceptualizing Social Recovery: Recovery Routes of Methamphetamine Users
- **Authors:** Boeri, Miriam, Gibson, David, Boshears, Paul (2014) · **Venue:** Journal of Qualitative Criminal Justice & Criminology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Seeks a phenomenological understanding of routes to recovery. The common strategies were social in nature and did not necessarily include stopping all substances.
```

### Paper 21/37 — `P-C2D795CF0D`
- **paper_id:** `P-C2D795CF0D`
- **Title:** A Qualitative Study of Methamphetamine Users’ Perspectives on Barriers and Facilitators of Drug Abstinence
- **Authors:** Diane M. Herbeck, Mary‐Lynn Brecht, Dayna Christou, Katherine Lovinger (2014) · **Venue:** Journal of Psychoactive Drugs
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 46 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Based on 20 interviews. First abstinence was often prompted by outside forces such as drug testing, custody issues or prison, whereas sustained abstinence was attributed to shifts in thinking.
```

### Paper 22/37 — `P-F1DF319617`
- **paper_id:** `P-F1DF319617`
- **Title:** ‘Making Ground’: An Ethnography of ‘Living With’ Harmful Methamphetamine Use and the Plurality of Recovery
- **Authors:** Samuel Brookfield, Linda Anne Selvey, Lisa Maher, Lisa Fitzgerald (2022) · **Venue:** Journal of Drug Issues
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that a binary of health and disease misses growth and progress made without continuous abstinence. Proposes 'living with drug use', comparable to living with other chronic conditions.
```

### Paper 23/37 — `P-351A7297DD`
- **paper_id:** `P-351A7297DD`
- **Title:** “We’re supposed to be a family here”: An ethnography of preserving, achieving, and performing normality within methamphetamine recovery
- **Authors:** Samuel Brookfield, Lisa Fitzgerald, Linda Anne Selvey, Lisa Maher (2021) · **Venue:** SSM - Population Health
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds that normality can be both aspirational and burdensome. Demonstrating it can serve as social capital, but it can also be a form of paternalism enacted by social services.
```

### Paper 24/37 — `P-A8CE015259`
- **paper_id:** `P-A8CE015259`
- **Title:** Policing Methamphetamine: Narcopolitics in Rural America
- **Authors:** William Garriott (2020) · **Venue:** New York University Press eBooks
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Draws on interviews with users, police, judges and relatives of addicts. Argues that the effort to confront methamphetamine changed the community itself. ISBN 9780814732397.
```

### Paper 25/37 — `P-C0A3852E20`
- **paper_id:** `P-C0A3852E20`
- **Title:** America’s First Amphetamine Epidemic 1929–1971: A Quantitative and Qualitative Retrospective With Implications for the Present
- **Authors:** Nicolas Rasmussen (2008) · **Venue:** American Journal of Public Health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 207 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Traces the original epidemic to the pharmaceutical industry and the medical profession. Estimates that stimulant dependence or abuse has returned to nearly the level of the peak around 1969, and argues for stricter limits on pharmaceutical stimulants.
```

### Paper 26/37 — `P-08892C6E3A`
- **paper_id:** `P-08892C6E3A`
- **Title:** On Speed: The Many Lives of Amphetamine
- **Authors:** Rasmussen, Nicolas (2008) · **Venue:** New York University Press
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Known here through a review, not the book itself. The review describes it as a case study of how licit and illicit pharmaceutical use are intertwined, which makes the line between legitimate and recreational drugs hard to fix. ISBN 978-0-8147-7601-8.
```

### Paper 27/37 — `P-44D21ED2A9`
- **paper_id:** `P-44D21ED2A9`
- **Title:** Genome-wide association study of stimulant dependence
- **Authors:** Jiayi Wu Cox, Richard M. Sherva, Leah Flury Wetherill, Tatiana M. Foroud et al. (2021) · **Venue:** Translational Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
One variant in SLC25A16 reached genome-wide significance in African-ancestry participants. Top signals were enriched for nicotinic receptor genes, and there was genetic overlap with alcohol dependence, anxiety disorder and ADHD. Author list may be incomplete.
```

### Paper 28/37 — `P-D5979A1FC7`
- **paper_id:** `P-D5979A1FC7`
- **Title:** Is Cognitive Functioning Impaired in Methamphetamine Users? A Critical Review
- **Authors:** Carl L. Hart, Caroline B Marvin, Rae Silver, Edward E. Smith (2011) · **Venue:** Neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 288 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds that users differ from controls on only a minority of measures and that their functioning mostly falls within the normal range against normative data. Argues that the clinical significance of reported deficits may be limited. A published commentary contests its definition of impairment.
```

### Paper 29/37 — `P-19FC697395`
- **paper_id:** `P-19FC697395`
- **Title:** Cognitive deficits in individuals with methamphetamine use disorder: A meta-analysis
- **Authors:** Potvin, Stéphane, Pelletier, Julie, Grot, Stéphanie, Hébert, Catherine et al. (2018) · **Venue:** Addictive Behaviors
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Stimulant Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Covers 44 studies with 1592 people with the disorder and 1820 controls, and reports broad cognitive deficits. Impulsivity/reward processing and social cognition were most affected, though from few studies, and publication bias was observed.
```

### Paper 30/37 — `P-B7D0036AF3`
- **paper_id:** `P-B7D0036AF3`
- **Title:** Cocaine and cognition: a systematic quantitative review
- **Authors:** Potvin, Stéphane, Stavro, Katherine, Rizkallah, Elie, Pelletier, Julie (2014) · **Venue:** Journal of Addiction Medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A later paper describes it as covering 46 studies, with 1,452 chronic cocaine users and 1,411 controls. That paper reports deficits of at least moderate size in attention, episodic memory and working memory.
```

### Paper 31/37 — `P-E466988C7C`
- **paper_id:** `P-E466988C7C`
- **Title:** Association of Stimulant Use With Dopaminergic Alterations in Users of Cocaine, Amphetamine, or Methamphetamine: A Systematic Review and Meta-analysis
- **Authors:** Abhishekh Hulegar Ashok, Yuya Mizuno, Nora D. Volkow, Oliver David Howes (2017) · **Venue:** JAMA Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 369 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Across 31 studies (519 users, 512 controls), users had lower striatal dopamine release (effect size -0.84), transporter availability and D2/D3 receptor availability. In most studies abstinence ranged from 5 days to 3 weeks.
```

### Paper 32/37 — `P-B4C5D3784F`
- **paper_id:** `P-B4C5D3784F`
- **Title:** Comparison of Treatments for Cocaine Use Disorder Among Adults: A Systematic Review and Meta-analysis
- **Authors:** Brandon S. Bentzley, Summer S. Han, Sophie Neuner, Keith N. Humphreys et al. (2021) · **Venue:** JAMA Network Open
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Stimulant Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 185 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Included 157 studies with 15 842 participants. Only contingency management was significantly associated with a higher likelihood of a cocaine-negative test, and this held in all sensitivity analyses.
```

### Paper 33/37 — `P-B1233EF2FE`
- **paper_id:** `P-B1233EF2FE`
- **Title:** Responding to global stimulant use: challenges and opportunities
- **Authors:** Michael Farrell, Natasha K. Martin, Emily Stockings, Annick Bórquez et al. (2019) · **Venue:** The Lancet
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 343 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Estimates global use at 0.4% for cocaine and 0.7% for amphetamines, with dependence affecting 16% and 11% of users respectively. No effective drug treatment is available, and psychosocial interventions other than contingency management had a weak overall effect.
```

### Paper 34/37 — `P-3927B12F0C`
- **paper_id:** `P-3927B12F0C`
- **Title:** Mental health outcomes associated with the use of amphetamines: A systematic review and meta-analysis
- **Authors:** Rebecca McKetin, Janni Leung, Emily Stockings, Yan Huo et al. (2019) · **Venue:** EClinicalMedicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Stimulant Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 241 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Amphetamine use disorder was associated with psychosis (OR 3.0), violence (OR 6.2) and suicidality (OR 2.3). Evidence came mostly from cross-sectional studies and was heterogeneous. Author list may be incomplete.
```

### Paper 35/37 — `P-B20B736D5E`
- **paper_id:** `P-B20B736D5E`
- **Title:** A Comparison of Methamphetamine-Induced Psychosis and Schizophrenia: A Review of Positive, Negative, and Cognitive Symptomatology
- **Authors:** Travis A. Wearne, Jennifer L. Cornish (2018) · **Venue:** Frontiers in Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with schizophrenia)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 180 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds considerable overlap in behavioural and cognitive symptoms but some points of divergence. Suggests that acute methamphetamine psychosis may be a distinct disorder that could be told apart clinically.
```

### Paper 36/37 — `P-9E7C2769CE`
- **paper_id:** `P-9E7C2769CE`
- **Title:** Mandatory treatment for methamphetamine use in Australia
- **Authors:** Mathew Coleman, Kelly Ridley, Michael A. Christmass (2021) · **Venue:** Substance Abuse Treatment, Prevention, and Policy
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Separates civil commitment from coercive criminal justice programmes. Reports limited, if any, benefit from civil commitment and raises problems of decision-making capacity, self-determination and unintended harm.
```

### Paper 37/37 — `P-736CDC759D`
- **paper_id:** `P-736CDC759D`
- **Title:** “Devil’s Lure Took All I Had”: Moral Panic and the Discursive Construction of Crystal Methamphetamine in Australian News Media
- **Authors:** Anne Fredrickson, Alexandra Farren Gibson, Kari Lancaster, Sally Nathan (2019) · **Venue:** Contemporary Drug Problems
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Stimulant Use Disorder)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Uses the concepts of moral panic and risk society to examine three media discourses. These cast the young person both as a victim of ice and as a catastrophic threat.
```
