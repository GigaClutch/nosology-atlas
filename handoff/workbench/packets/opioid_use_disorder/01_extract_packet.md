# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`opioid_use_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/opioid_use_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 16 scouted landmarks) across 16 disciplines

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

# TARGET DIAGNOSIS: Opioid Use Disorder (`opioid_use_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `substance_addictive` | **Prevalence:** ~0.5–0.9% global / higher in North America
- **DSM-5-TR:** F11.10 / F11.20 | **ICD-11:** 6C43 | **HiTOP:** Disinhibited Externalizing
- **Summary:** Compulsive opioid use with severe physiological dependence and overdose mortality; stark intersection of pharmacology, pain medicine, socioeconomic despair, and policy.
- **Total Corpus Surveyed:** 276 works | **Core Packet:** 44 works across 16 disciplines
- **Relevance Mix:** core_primary: 44
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Bioethics & Mental Health Law: 1, Clinical Psychology: 3, Cognitive Psychology & Science: 2, Critical Psychiatry: 1, Developmental Psychology: 3, Epidemiology: 2, Genetics & Genomics: 3, History of Psychiatry: 3, Neuroscience: 3, Phenomenology: 2, Philosophy of Psychiatry: 3, Psychiatry & Clinical Medicine: 4, Psychopharmacology: 4, Public Health & Policy: 3, Sociology: 5

Write ONLY the valid JSON array to: `outputs/opioid_use_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-A2E3D45A8A`
- **paper_id:** `P-A2E3D45A8A`
- **Title:** Neuropsychological functioning in opioid use disorder: A research synthesis and meta-analysis
- **Authors:** Scott C. Wollman, Alexander O. Hauson, Matthew G. Hall, Eric J Connors et al. (2018) · **Venue:** The American Journal of Drug and Alcohol Abuse
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 86 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Across 61 studies (2,580 patients and 2,102 controls), the largest difference was in complex psychomotor ability, most other domains showed small-to-medium effects, and motor and processing speed showed none. Patients' average raw scores usually stayed within the normal range.
```

### Paper 2/44 — `P-37461466B3`
- **paper_id:** `P-37461466B3`
- **Title:** An Ethicolegal Analysis of Involuntary Treatment for Opioid Use Disorders
- **Authors:** Farhad R. Udwadia, Judy Illes (2020) · **Venue:** The Journal of Law Medicine & Ethics
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examines Massachusetts' Section 35 commitment law, its standards, use and outcomes. Argues that the infringement of autonomy and privacy is not currently justified, given the lack of evidenced benefit and the risk of significant harm, and proposes reforms.
```

### Paper 3/44 — `P-CBDB896F01`
- **paper_id:** `P-CBDB896F01`
- **Title:** White opioids: Pharmaceutical race and the war on drugs that wasn’t
- **Authors:** Julie C. Netherland, Helena Hansen (2017) · **Venue:** BioSocieties
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 366 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Traces four 'technologies of whiteness' (neuroscience, pharmaceutical technology, legislative innovation and marketing). Argues that these produced a separate, less punitive system for White opioid use while leaving punitive systems for people of colour intact.
```

### Paper 4/44 — `P-776DB9F8B6`
- **paper_id:** `P-776DB9F8B6`
- **Title:** Disciplining Addictions: The Bio-politics of Methadone and Heroin in the United States
- **Authors:** Philippe I. Bourgois (2000) · **Venue:** Culture Medicine and Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 594 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Contends that the view of methadone as a magic-bullet blocker of heroin is inconsistent with epidemiological and clinical data. Presents the methadone clinic as a form of biopower that disciplines people judged unproductive, and reports negative effects described by patients.
```

### Paper 5/44 — `P-AE0931B85B`
- **paper_id:** `P-AE0931B85B`
- **Title:** A Medical Treatment for Diacetylmorphine (Heroin) Addiction: A Clinical Trial With Methadone Hydrochloride
- **Authors:** Vincent P. Dole, Marie E. Nyswander (1965) · **Venue:** JAMA
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 1411 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reports marked improvement in 22 patients stabilised on oral methadone within a rehabilitation programme, through relief of narcotic hunger and blockade of heroin's euphoric effect. Associated with Dole's view of addiction as a metabolic disease comparable to diabetes.
```

### Paper 6/44 — `P-6E5900BAAD`
- **paper_id:** `P-6E5900BAAD`
- **Title:** Opioid Crisis: No Easy Fix to Its Social and Economic Determinants
- **Authors:** Nabarun Dasgupta, Leo A. Beletsky, Daniel Ciccarone (2017) · **Venue:** American Journal of Public Health
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 1075 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Disputes the view that prescribing alone caused the crisis. Argues that it is fuelled by economic and social upheaval, with opioids serving as a refuge from trauma, disadvantage, isolation and hopelessness.
```

### Paper 7/44 — `P-B6BDE86912`
- **paper_id:** `P-B6BDE86912`
- **Title:** 1-year retention and social function after buprenorphine-assisted relapse prevention treatment for heroin dependence in Sweden: a randomised, placebo-controlled trial
- **Authors:** Johan Kakko, Kerstin Dybrandt Svanborg, Mary Jeanne Kreek, Markus A Heilig (2003) · **Venue:** The Lancet
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 530 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Randomised 40 adults to daily buprenorphine or a 6-day taper followed by placebo, all with intensive psychosocial therapy. At one year about three-quarters of the buprenorphine group remained in treatment against none on placebo; the trial was small.
```

### Paper 8/44 — `P-8408878A24`
- **paper_id:** `P-8408878A24`
- **Title:** Variation in intervention stigma among medications for opioid use disorder
- **Authors:** Madden, Erin F., Barker, Kristin K., Guerra, Joshua, Villanueva, Corey et al. (2022) · **Venue:** SSM: Qualitative Research in Health
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Interviews 59 US treatment professionals in New Mexico and Texas to identify what drives 'intervention stigma', meaning stigma toward a treatment itself. Compares how this stigma varies among the medications for opioid use disorder. (Abstract seen only in part.)
```

### Paper 9/44 — `P-F98BBE4106`
- **paper_id:** `P-F98BBE4106`
- **Title:** Fractals for an ethnography of time and addiction: Recursive and self-similar temporalities in heroin and poly-substance use
- **Authors:** Laura Roe, Sonja Dobroski, Gabriela Manley, Holly Warner et al. (2023) · **Venue:** Frontiers in Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Based on ethnographic fieldwork in Scotland beginning in 2016. Argues that intensive poly-substance use among people who use heroin fragments time and memory, and proposes fractals as a way to describe this non-linear temporal experience.
```

### Paper 10/44 — `P-A7B87737E3`
- **paper_id:** `P-A7B87737E3`
- **Title:** Experience of Recovery for Female Heroin Addicts: An Interpretative Phenomenological Analysis
- **Authors:** Laura Watson, Adrian Parke (2009) · **Venue:** International Journal of Mental Health and Addiction
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 48 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Interviews with five women gave three superordinate themes: childhood experiences, physiological and psychological effects, and perceptions of recovery. The sample is very small, as is usual for the method.
```

### Paper 11/44 — `P-00711441FA`
- **paper_id:** `P-00711441FA`
- **Title:** Diagnosing Prescription Opioid Use Disorder in Patients Using Prescribed Opioids for Chronic Pain
- **Authors:** Deborah S. Hasin, Dvora Shmulewitz, Malka Stohl, Eliana Greenstein et al. (2022) · **Venue:** American Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In 606 patients, measures that set aside behaviour motivated only by pain relief related more strongly to validators than the DSM-5 measures did. Prevalence in the pain clinics ranged from 4.0% to 42.8% depending on the criteria set used.
```

### Paper 12/44 — `P-1FDCB8D11F`
- **paper_id:** `P-1FDCB8D11F`
- **Title:** HEROIN ADDICTION AND VOLUNTARY CHOICE: THE CASE OF INFORMED CONSENT
- **Authors:** Edmund Henden (2012) · **Venue:** Bioethics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 28 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Agrees that competence should not be presumed, but rejects the claim that the desire for heroin is irresistible. Locates the threat to voluntary consent in the social and psychological conditions of chronic addiction, such as hopelessness and low self-efficacy.
```

### Paper 13/44 — `P-BF878825E0`
- **paper_id:** `P-BF878825E0`
- **Title:** Cynthia's Dilemma: Consenting to Heroin Prescription
- **Authors:** Charland, Louis C. (2002) · **Venue:** The American Journal of Bioethics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that people with heroin addiction should not be presumed competent to consent to trials that supply heroin, because the addiction itself compromises the ability to refuse. Published with open peer commentaries, several of which contest the claim.
```

### Paper 14/44 — `P-F7D475775A`
- **paper_id:** `P-F7D475775A`
- **Title:** The Pastoral Clinic: Addiction and Dispossession along the Rio Grande
- **Authors:** Garcia, Angela (2010) · **Venue:** University of California Press
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Presents endemic heroin use as a contemporary expression of a long history of material and cultural dispossession, and of the wish to be released from it. Calls for a new ethics of care in addiction treatment.
```

### Paper 15/44 — `P-9EA517F581`
- **paper_id:** `P-9EA517F581`
- **Title:** Dark Paradise: A History of Opiate Addiction in America
- **Authors:** Courtwright, David T. (2001) · **Venue:** Harvard University Press (enlarged edition; first published 1982)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Explains how opiate addiction shifted from respectable upper-class women to lower-class urban men, and gives medical prescribing a large early role. The enlarged edition adds chapters on heroin and treatment since 1940.
```

### Paper 16/44 — `P-F3CA31C48F`
- **paper_id:** `P-F3CA31C48F`
- **Title:** Creating the American Junkie: Addiction Research in the Classic Era of Narcotic Control
- **Authors:** Acker, Caroline Jean (2002) · **Venue:** Johns Hopkins University Press
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examines how psychiatrists and psychologists portrayed opiate addicts as deviants with inherently flawed personalities who would rarely recover. Argues that this portrayal helped support federal prohibition and shaped the life of the American heroin user.
```

### Paper 17/44 — `P-748BB53BDF`
- **paper_id:** `P-748BB53BDF`
- **Title:** A conceptual model for understanding post-release opioid-related overdose risk
- **Authors:** Joudrey PJ, Khan MR, Wang EA, Scheidell JD et al. (2019) · **Venue:** Addiction science & clinical practice
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 156 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Post-release opioid-related overdose mortality is the leading cause of death among people released from jails or prisons (PRJP). Informed by the proximate determinants framework, this paper presents the Post-Release Opioid-Related Overdose Risk Model. It explores the underlying, intermediate, proximate and biological determinants which contribute to risk of post-release opioid-related overdose mortality. PRJP share the underlying exposure of incarceration and the increased prevalence of several moderators (chronic pain, HIV infection, trauma, race, and suicidality) of the risk of opioid-related overdose. Intermediate determinants following release from the criminal justice system include disruption of social networks, interruptions in medical care, poverty, and stigma which exacerbate underlying, and highly prevalent, substance use and mental health disorders. Subsequent proximate determinants include interruptions in substance use treatment, including access to medications for opioid use disorder, polypharmacy, polydrug use, insufficient naloxone access, and a return to solitary opioid use. This leads to the final biological determinant of reduced respiratory tolerance and finally opioid-related overdose mortality. Mitigating the risk of opioid-related overdose mortality among PRJP will require improved coordination across criminal justice, health, and community organizations to reduce barriers to social services, ensure access to health insurance, and reduce interruptions in care continuity and reduce stigma. Healthcare services and harm reduction strategies, such as safe injection sites, should be tailored to the needs of PRJP. Expanding access to opioid agonist therapy and naloxone around the post-release period could reduce overdose deaths. Programs are also needed to divert individuals with substance use disorder away from the criminal justice system and into treatment and social services, preventing incarceration exposure.
```

### Paper 18/44 — `P-9582FCB292`
- **paper_id:** `P-9582FCB292`
- **Title:** Intervention Stigma toward Medications for Opioid Use Disorder: A Systematic Review
- **Authors:** Madden EF, Prevedel S, Light T, Sulzer SH (2021) · **Venue:** Substance use & misuse
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 144 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Medications for opioid use disorder (MOUD) are evidence-based treatments, yet can be controversial among some populations. This study provides a systematic review of prejudice and discrimination toward MOUD, a form of "intervention stigma," or stigma associated with a particular medical treatment.A systematic search strategy was used in PsychInfo and PubMed to identify studies published between 1998 and 2018. Studies that empirically examined stigma toward MOUD were included if the manuscript was of moderate or high quality. Studies were analyzed using thematic synthesis.The search yielded 972 studies, of which 28 were included. Most studies utilized qualitative methods to examine intervention stigma toward methadone or buprenorphine, with one including naltrexone. Studies demonstrated that intervention stigma among healthcare providers was influenced by lack of training and abstinent treatment preferences. Providers equated MOUD with illicit substance use and at times refused to care for MOUD patients. Stigma among peer patients seeking treatment was also influenced by abstinent treatment preferences, and among the general public stigma was influenced by lack of MOUD knowledge. Intervention stigma was also driven at the policy level by high regulation of methadone, which fueled diversion and hindered social functioning among patients. Few studies indicated how to reduce intervention stigma toward MOUD.Intervention stigma affects both provision and perceptions of methadone and buprenorphine, decreasing access and utilization of MOUD. Future research should further develop and test MOUD stigma reduction interventions in a variety of social contexts to improve access to care and reduce patient barriers.
```

### Paper 19/44 — `P-47F7483BF2`
- **paper_id:** `P-47F7483BF2`
- **Title:** A review of opioid dependence treatment: pharmacological and psychosocial interventions to treat opioid addiction
- **Authors:** Veilleux JC, Colvin PJ, Anderson J, York C et al. (2010) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 208 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Opioid dependence is a problem of national concern, especially with dramatically increased rates of abuse and dependence of prescription opioids. The current article provides an up-to-date review of the literature on opioid dependence treatment, with a focus on conclusions drawn by experts in the field (e.g., Cochrane reviews and meta-analyses) and methodologically rigorous studies (e.g., randomized controlled trials). We describe the major classes of drug treatments available, including opioid agonist (e.g., methadone, buprenorphine, LAAM), antagonist (e.g., naltrexone) and non-opioid pharmacotherapies (e.g., alpha2 adrenergic agonists). These treatments are discussed in the context of detoxification and long term treatment options such as abstinence-based and maintenance strategies. We review the state of the literature as to prevention of opioid overdose and discuss the widespread problem of comorbidity among opioid-dependent populations. We also focus prominently on evidence for inclusion of psychosocial approaches in treatment regimens, either as stand-alone or in conjunction with psychopharmacological options.
```

### Paper 20/44 — `P-BCF85DB355`
- **paper_id:** `P-BCF85DB355`
- **Title:** Mortality risk during and after opioid substitution treatment: systematic review and meta-analysis of cohort studies
- **Authors:** Sordo L, Barrio G, Bravo MJ, Indave BI et al. (2017) · **Venue:** BMJ (Clinical research ed.)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 1410 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To compare the risk for all cause and overdose mortality in people with opioid dependence during and after substitution treatment with methadone or buprenorphine and to characterise trends in risk of mortality after initiation and cessation of treatment. Design Systematic review and meta-analysis. Data sources Medline, Embase, PsycINFO, and LILACS to September 2016. Study selection Prospective or retrospective cohort studies in people with opioid dependence that reported deaths from all causes or overdose during follow-up periods in and out of opioid substitution treatment with methadone or buprenorphine. Data extraction and synthesis Two independent reviewers performed data extraction and assessed study quality. Mortality rates in and out of treatment were jointly combined across methadone or buprenorphine cohorts by using multivariate random effects meta-analysis. Results There were 19 eligible cohorts, following 122 885 people treated with methadone over 1.3-13.9 years and 15 831 people treated with buprenorphine over 1.1-4.5 years. Pooled all cause mortality rates were 11.3 and 36.1 per 1000 person years in and out of methadone treatment (unadjusted out-to-in rate ratio 3.20, 95% confidence interval 2.65 to 3.86) and reduced to 4.3 and 9.5 in and out of buprenorphine treatment (2.20, 1.34 to 3.61). In pooled trend analysis, all cause mortality dropped sharply over the first four weeks of methadone treatment and decreased gradually two weeks after leaving treatment. All cause mortality remained stable during induction and remaining time on buprenorphine treatment. Overdose mortality evolved similarly, with pooled overdose mortality rates of 2.6 and 12.7 per 1000 person years in and out of methadone treatment (unadjusted out-to-in rate ratio 4.80, 2.90 to 7.96) and 1.4 and 4.6 in and out of buprenorphine treatment. Conclusions Retention in methadone and buprenorphine treatment is associated with substantial reductions in the risk for all cause and overdose mortality in people dependent on opioids. The induction phase onto methadone treatment and the time immediately after leaving treatment with both drugs are periods of particularly increased mortality risk, which should be dealt with by both public health and clinical strategies to mitigate such risk. These findings are potentially important, but further research must be conducted to properly account for potential confounding and selection bias in comparisons of mortality risk between opioid substitution treatments, as well as throughout periods in and out of each treatment.
```

### Paper 21/44 — `P-F02A1B6BCD`
- **paper_id:** `P-F02A1B6BCD`
- **Title:** A validity study of the SSAGA--a comparison with the SCAN
- **Authors:** Hesselbrock M, Easton C, Bucholz KK, Schuckit M et al. (1999) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `anthropology` | **Track:** `neurobiology_genetics` | **Design Hint:** `rct` | **Citations:** 587 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective This study examined the concurrent diagnostic validity of the Semi-Structured Assessment for the Genetics of Alcoholism (SSAGA) across alcohol and drug dependencies, major depression, anxiety disorders and ASPD. The Schedule for Clinical Assessment in Neuropsychiatry (SCAN) was selected as the comparison instrument because it arises from a different tradition and uses a different format for its administration. The SCAN has been shown to be valid and applicable cross-culturally. Method Subjects included 38 men and 42 women volunteers from another study and from an outpatient psychiatry clinic. Selected sections of both the SSAGA and the SCAN interviews were administered to all subjects, approximately 1 week apart, in a randomized order. Because the SCAN does not assess Antisocial Personality Disorder (ASPD), the ASPD section of the Structured Clinical Interview for DSM-III-R (SCID) was substituted for this comparison. Results The Kappa statistic was used to measure concordance between the two instruments. Kappa for alcohol dependence was in the acceptable range (0.63). Kappas were lower for sedative dependence (0.48) and for cannabis dependence (0.53), but higher for cocaine and stimulant dependence (0.85) and for opioid dependence (0.73). Kappa for major depression and the ASPD diagnoses were high (0.71 and 0.70), but slightly lower agreement was found for panic disorder (0.62). Kappa for social phobia was 0.47. Conclusion These data, combined with results from two previous studies which examined reliability, indicate that the SSAGA is a highly reliable and valid instrument for use in studies of a variety of psychiatric disorders, including alcohol and drug dependence.
```

### Paper 22/44 — `P-9D82299B71`
- **paper_id:** `P-9D82299B71`
- **Title:** Norman Cousins Lecture. Glia as the "bad guys": implications for improving clinical pain control and the clinical utility of opioids
- **Authors:** Watkins LR, Hutchinson MR, Ledeboer A, Wieseler-Frank J et al. (2007) · **Venue:** Brain, behavior, and immunity
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 260 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Within the past decade, there has been increasing recognition that glia are far more than simply "housekeepers" for neurons. This review explores two recently recognized roles of glia (microglia and astrocytes) in: (a) creating and maintaining enhanced pain states such as neuropathic pain, and (b) compromising the efficacy of morphine and other opioids for pain control. While glia have little-to-no role in pain under basal conditions, pain is amplified when glia become activated, inducing the release of proinflammatory products, especially proinflammatory cytokines. How glia are triggered to become activated is a key issue, and appears to involve a number of neuron-to-glia signals including neuronal chemokines, neurotransmitters, and substances released by damaged, dying and dead neurons. In addition, glia become increasingly activated in response to repeated administration of opioids. Products of activated glia increase neuronal excitability via numerous mechanisms, including direct receptor-mediated actions, upregulation of excitatory amino acid receptor function, downregulation of GABA receptor function, and so on. These downstream effects of glial activation amplify pain, suppress acute opioid analgesia, contribute to the apparent loss of opioid analgesia upon repeated opioid administration (tolerance), and contribute to the development of opioid dependence. The potential implications of such glial regulation of pain and opioid actions are vast, suggestive that targeting glia and their proinflammatory products may provide a novel and effective therapy for controlling clinical pain syndromes and increasing the clinical utility of analgesic drugs.
```

### Paper 23/44 — `P-E0EA7389FF`
- **paper_id:** `P-E0EA7389FF`
- **Title:** Opioid use disorder
- **Authors:** Strang J, Volkow ND, Degenhardt L, Hickman M et al. (2020) · **Venue:** Nature reviews. Disease primers
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 511 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Opioid use disorder (OUD) is a chronic relapsing disorder that, whilst initially driven by activation of brain reward neurocircuits, increasingly engages anti-reward neurocircuits that drive adverse emotional states and relapse. However, successful recovery is possible with appropriate treatment, although with a persisting propensity to relapse. The individual and public health burdens of OUD are immense; 26.8 million people were estimated to be living with OUD globally in 2016, with >100,000 opioid overdose deaths annually, including >47,000 in the USA in 2017. Well-conducted trials have demonstrated that long-term opioid agonist therapy with methadone and buprenorphine have great efficacy for OUD treatment and can save lives. New forms of the opioid receptor antagonist naltrexone are also being studied. Some frequently used approaches have less scientifically robust evidence but are nevertheless considered important, including community preventive strategies, harm reduction interventions to reduce adverse sequelae from ongoing use and mutual aid groups. Other commonly used approaches, such as detoxification alone, lack scientific evidence. Delivery of effective prevention and treatment responses is often complicated by coexisting comorbidities and inadequate support, as well as by conflicting public and political opinions. Science has a crucial role to play in informing public attitudes and developing fuller evidence to understand OUD and its associated harms, as well as in obtaining the evidence today that will improve the prevention and treatment interventions of tomorrow.
```

### Paper 24/44 — `P-F09D3F045E`
- **paper_id:** `P-F09D3F045E`
- **Title:** Historical Review: Opiate Addiction and Opioid Receptors
- **Authors:** Wang S (2019) · **Venue:** Cell transplantation
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `historical` | **Citations:** 125 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Substance use disorders (SUDs), defined as a collection of symptoms including tolerance and withdrawal, are chronic illnesses characterized by relapse and remission. In the United States, billions of dollars have been lost due to SUDs. In the past 30 years, effective medications and behavioral interventions have played a major role in preventing relapse and facilitating longer periods of abstinence. From the late 1990s to the present, the opioid epidemic or opioid crisis in the United States has raised public awareness of SUDs. Methadone, buprenorphine, and naloxone have proven their effectiveness in treating addicted individuals, and each of them has different effects on different opioid receptors. Methadone and buprenorphine target mu opioid receptors (MORs) in the brain to treat opioid dependence by reducing withdrawal and craving, whereas naloxone is an opioid antagonist used to treat opioid overdose. Mu, kappa, and delta are opioid receptor subtypes with common analgesic effects, and each also has unique effects and distribution in the brain. MORs in distinct brain regions, such as the nucleus accumbens and basolateral amygdala, trigger the euphoria and incentive properties of rewarding stimuli. Kappa opioid receptors can trigger anti-reward effects and produce dysphoric effects. Delta opioid receptors can induce anxiolytic effects. Though effective medications are available, relapse is still common due to neurobiological changes in brain pathways and tolerance of opioid receptors with repeated abuse of substances. In this article, I summarize the biological mechanisms of opioid dependence and opioid receptors and review previous articles about medications used to treat SUDs and their clinical effects.
```

### Paper 25/44 — `P-2227CD099A`
- **paper_id:** `P-2227CD099A`
- **Title:** Buprenorphine compared with methadone to treat pregnant women with opioid use disorder: a systematic review and meta-analysis of safety in the mother, fetus and child
- **Authors:** Zedler BK, Mann AL, Kim MM, Amick HR et al. (2016) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 175 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aims To assess the safety of buprenorphine compared with methadone to treat pregnant women with opioid use disorder. Methods We searched PubMed, Embase and the Cochrane Library from inception to February 2015 for randomized controlled trials (RCT) and observational cohort studies (OBS) that compared buprenorphine with methadone for treating opioid-dependent pregnant women. Two reviewers assessed independently the titles and abstracts of all search results and full texts of potentially eligible studies reporting original data for maternal/fetal/infant death, preterm birth, fetal growth outcomes, fetal/congenital anomalies, fetal/child neurodevelopment and/or maternal adverse events. We ascertained each study's risk of bias using validated instruments and assessed the strength of evidence for each outcome using established methods. We computed effect sizes using random-effects models for each outcome with two or more studies. Results Three RCTs (n = 223) and 15 cohort OBSs (n = 1923) met inclusion criteria. In meta-analyses using unadjusted data and methadone as comparator, buprenorphine was associated with lower risk of preterm birth [RCT risk ratio (RR) = 0.40, 95% confidence interval (CI) = 0.18, 0.91; OBS RR = 0.67, 95% CI = 0.50, 0.90], greater birth weight [RCT weighted mean difference (WMD) = 277 g, 95% CI = 104, 450; OBS WMD = 265 g, 95% CI = 196, 335] and larger head circumference [RCT WMD = 0.90 cm, 95% CI = 0.14, 1.66; OBS WMD = 0.68 cm, 95% CI = 0.41, 0.94]. No treatment differences were observed for spontaneous fetal death, fetal/congenital anomalies and other fetal growth measures, although the power to detect such differences may be inadequate due to small sample sizes. Conclusions Moderately strong evidence indicates lower risk of preterm birth, greater birth weight and larger head circumference with buprenorphine treatment of maternal opioid use disorder during pregnancy compared with methadone treatment, and no greater harms.
```

### Paper 26/44 — `P-14B1458A6A`
- **paper_id:** `P-14B1458A6A`
- **Title:** Genome-wide association study in individuals of European and African ancestry and multi-trait analysis of opioid use disorder identifies 19 independent genome-wide significant risk loci
- **Authors:** Deak JD, Zhou H, Galimberti M, Levey DF et al. (2022) · **Venue:** Molecular psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 163 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Despite the large toll of opioid use disorder (OUD), genome-wide association studies (GWAS) of OUD to date have yielded few susceptibility loci. We performed a large-scale GWAS of OUD in individuals of European (EUR) and African (AFR) ancestry, optimizing genetic informativeness by performing MTAG (Multi-trait analysis of GWAS) with genetically correlated substance use disorders (SUDs). Meta-analysis included seven cohorts: the Million Veteran Program, Psychiatric Genomics Consortium, iPSYCH, FinnGen, Partners Biobank, BioVU, and Yale-Penn 3, resulting in a total N = 639,063 (N cases = 20,686;N effective = 77,026) across ancestries. OUD cases were defined as having a lifetime OUD diagnosis, and controls as anyone not known to meet OUD criteria. We estimated SNP-heritability (h 2 SNP ) and genetic correlations (r g ). Based on genetic correlation, we performed MTAG on OUD, alcohol use disorder (AUD), and cannabis use disorder (CanUD). A leave-one-out polygenic risk score (PRS) analysis was performed to compare OUD and OUD-MTAG PRS as predictors of OUD case status in Yale-Penn 3. The EUR meta-analysis identified three genome-wide significant (GWS; p ≤ 5 × 10 - 8 ) lead SNPs-one at FURIN (rs11372849; p = 9.54 × 10 - 10 ) and two OPRM1 variants (rs1799971, p = 4.92 × 10 - 09 ; rs79704991, p = 1.11 × 10 - 08 ; r 2 = 0.02). Rs1799971 (p = 4.91 × 10 - 08 ) and another OPRM1 variant (rs9478500; p = 1.95 × 10 - 08 ; r 2 = 0.03) were identified in the cross-ancestry meta-analysis. Estimated h 2 SNP was 12.75%, with strong r g with CanUD (r g = 0.82; p = 1.14 × 10 - 47 ) and AUD (r g = 0.77; p = 6.36 × 10 - 78 ). The OUD-MTAG resulted in a GWAS N equivalent = 128,748 and 18 independent GWS loci, some mapping to genes or gene regions that have previously been associated with psychiatric or addiction phenotypes. The OUD-MTAG PRS accounted for 3.81% of OUD variance (beta = 0.61;s.e. = 0.066; p = 2.00 × 10 - 16 ) compared to 2.41% (beta = 0.45; s.e. = 0.058; p = 2.90 × 10 - 13 ) explained by the OUD PRS. The current study identified OUD variant associations at OPRM1, single variant associations with FURIN, and 18 GWS associations in the OUD-MTAG. The genetic architecture of OUD is likely influenced by both OUD-specific loci and loci shared across SUDs.
```

### Paper 27/44 — `P-76088CB7A8`
- **paper_id:** `P-76088CB7A8`
- **Title:** Prevalence of mental disorders among people with opioid use disorder: A systematic review and meta-analysis
- **Authors:** Santo T Jr, Campbell G, Gisev N, Martino-Burke D et al. (2022) · **Venue:** Drug and alcohol dependence
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 151 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Opioid use disorder (OUD) and mental disorders are major public health issues and comorbidity is common. Among people with OUD, comorbid mental disorders are associated with poorer health outcomes. To our knowledge, this is the first systematic review and meta-analysis to estimate prevalence of specific mental disorders among people with OUD. Methods We searched Embase, MEDLINE, and PsycInfo from 1990 to 2021 for observational studies of depression, anxiety, post-traumatic stress disorder (PTSD), bipolar, personality, and other pre-specified mental disorders among people with OUD. We pooled current and lifetime estimates of each disorder using random-effects meta-analyses with 95% Confidence Intervals (CIs). Meta-regressions and stratified analyses were used to assess heterogeneity of prevalence estimates by methodological factors and sample characteristics. Findings Of the 36,971 publications identified, we included data from 345 studies and 104,135 people with OUD in at least one pooled estimate. Among people with OUD, the prevalence of current depression was 36.1% (95%CI 32.4-39.7%), anxiety was 29.1% (95%CI 24.0-33.3%), attention-deficit/hyperactivity disorder was 20.9% (95%CI 15.7-26.2%), PTSD was 18.1% (95%CI 15.4-20.9%), and bipolar disorder was 8.7% (95%CI 6.7-10.7%). Lifetime prevalence of anti-social personality disorder was 33.6% (95%CI 29.1-38.0%) and borderline personality disorder was 18.2% (95% CI 13.4-23.1%). Sample characteristics and methodological factors, including sex, were associated with variance of multiple prevalence estimates. Interpretation Our findings emphasise the need for access to mental disorder treatment among people with OUD. Specific mental disorder estimates may inform clinical guidelines, treatment services, and future research for people with OUD, including subpopulations with distinct treatment needs.
```

### Paper 28/44 — `P-EAA191D101`
- **paper_id:** `P-EAA191D101`
- **Title:** Comparative Effectiveness of Different Treatment Pathways for Opioid Use Disorder
- **Authors:** Wakeman SE, Larochelle MR, Ameli O, Chaisson CE et al. (2020) · **Venue:** JAMA network open
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 851 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance Although clinical trials demonstrate the superior effectiveness of medication for opioid use disorder (MOUD) compared with nonpharmacologic treatment, national data on the comparative effectiveness of real-world treatment pathways are lacking. Objective To examine associations between opioid use disorder (OUD) treatment pathways and overdose and opioid-related acute care use as proxies for OUD recurrence. Design, setting, and participants This retrospective comparative effectiveness research study assessed deidentified claims from the OptumLabs Data Warehouse from individuals aged 16 years or older with OUD and commercial or Medicare Advantage coverage. Opioid use disorder was identified based on 1 or more inpatient or 2 or more outpatient claims for OUD diagnosis codes within 3 months of each other; 1 or more claims for OUD plus diagnosis codes for opioid-related overdose, injection-related infection, or inpatient detoxification or residential services; or MOUD claims between January 1, 2015, and September 30, 2017. Data analysis was performed from April 1, 2018, to June 30, 2019. Exposures One of 6 mutually exclusive treatment pathways, including (1) no treatment, (2) inpatient detoxification or residential services, (3) intensive behavioral health, (4) buprenorphine or methadone, (5) naltrexone, and (6) nonintensive behavioral health. Main outcomes and measures Opioid-related overdose or serious acute care use during 3 and 12 months after initial treatment. Results A total of 40 885 individuals with OUD (mean [SD] age, 47.73 [17.25] years; 22 172 [54.2%] male; 30 332 [74.2%] white) were identified. For OUD treatment, 24 258 (59.3%) received nonintensive behavioral health, 6455 (15.8%) received inpatient detoxification or residential services, 5123 (12.5%) received MOUD treatment with buprenorphine or methadone, 1970 (4.8%) received intensive behavioral health, and 963 (2.4%) received MOUD treatment with naltrexone. During 3-month follow-up, 707 participants (1.7%) experienced an overdose, and 773 (1.9%) had serious opioid-related acute care use. Only treatment with buprenorphine or methadone was associated with a reduced risk of overdose during 3-month (adjusted hazard ratio [AHR], 0.24; 95% CI, 0.14-0.41) and 12-month (AHR, 0.41; 95% CI, 0.31-0.55) follow-up. Treatment with buprenorphine or methadone was also associated with reduction in serious opioid-related acute care use during 3-month (AHR, 0.68; 95% CI, 0.47-0.99) and 12-month (AHR, 0.74; 95% CI, 0.58-0.95) follow-up. Conclusions and relevance Treatment with buprenorphine or methadone was associated with reductions in overdose and serious opioid-related acute care use compared with other treatments. Strategies to address the underuse of MOUD are needed.
```

### Paper 29/44 — `P-34A1A634C9`
- **paper_id:** `P-34A1A634C9`
- **Title:** CDC Guideline for Prescribing Opioids for Chronic Pain--United States, 2016
- **Authors:** Dowell D, Haegerich TM, Chou R (2016) · **Venue:** JAMA
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `public_health` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 2920 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance Primary care clinicians find managing chronic pain challenging. Evidence of long-term efficacy of opioids for chronic pain is limited. Opioid use is associated with serious risks, including opioid use disorder and overdose. Objective To provide recommendations about opioid prescribing for primary care clinicians treating adult patients with chronic pain outside of active cancer treatment, palliative care, and end-of-life care. Process The Centers for Disease Control and Prevention (CDC) updated a 2014 systematic review on effectiveness and risks of opioids and conducted a supplemental review on benefits and harms, values and preferences, and costs. CDC used the Grading of Recommendations Assessment, Development, and Evaluation (GRADE) framework to assess evidence type and determine the recommendation category. Evidence synthesis Evidence consisted of observational studies or randomized clinical trials with notable limitations, characterized as low quality using GRADE methodology. Meta-analysis was not attempted due to the limited number of studies, variability in study designs and clinical heterogeneity, and methodological shortcomings of studies. No study evaluated long-term (≥1 year) benefit of opioids for chronic pain. Opioids were associated with increased risks, including opioid use disorder, overdose, and death, with dose-dependent effects. Recommendations There are 12 recommendations. Of primary importance, nonopioid therapy is preferred for treatment of chronic pain. Opioids should be used only when benefits for pain and function are expected to outweigh risks. Before starting opioids, clinicians should establish treatment goals with patients and consider how opioids will be discontinued if benefits do not outweigh risks. When opioids are used, clinicians should prescribe the lowest effective dosage, carefully reassess benefits and risks when considering increasing dosage to 50 morphine milligram equivalents or more per day, and avoid concurrent opioids and benzodiazepines whenever possible. Clinicians should evaluate benefits and harms of continued opioid therapy with patients every 3 months or more frequently and review prescription drug monitoring program data, when available, for high-risk combinations or dosages. For patients with opioid use disorder, clinicians should offer or arrange evidence-based treatment, such as medication-assisted treatment with buprenorphine or methadone. Conclusions and relevance The guideline is intended to improve communication about benefits and risks of opioids for chronic pain, improve safety and effectiveness of pain treatment, and reduce risks associated with long-term opioid therapy.
```

### Paper 30/44 — `P-750517156D`
- **paper_id:** `P-750517156D`
- **Title:** The Impact of Stigma on People with Opioid Use Disorder, Opioid Treatment, and Policy
- **Authors:** Cheetham A, Picco L, Barnett A, Lubman DI et al. (2022) · **Venue:** Substance abuse and rehabilitation
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 165 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractIllicit drug use disorders are the most stigmatised health conditions worldwide, and stigma acts as a meaningful barrier to treatment entry and treatment provision. In the context of dramatically rising opioid-related harms, it is critical that we understand the drivers of stigma and how it affects opioid use disorder treatment and policy. The aim of this narrative review is to discuss how opioid-related stigma impacts treatment provision and harm reduction, and provide potential strategies to reduce stigma at a social and structural level. We used the Framework for Integrating Normative Influences on Stigma (FINIS) to identify sources of opioid-related stigma at the macro (structural stigma), meso (public stigma) and micro (internalised stigma) levels. Reducing stigma requires strategies that target multiple levels, however addressing inequity in the laws, regulations, and rules that segregate people with opioid and other substance use disorders from mainstream society is essential.

INTRODUCTION:
Opioid use disorder is a global health issue, with more than 40 million people estimated to be using opioids in 2017.1 Illicit drug use disorders are the most stigmatised health conditions worldwide, and compared to other mental or physical health problems are more likely to be viewed as a personal choice or a sign of weakness or “bad character”.2 People with opioid use disorders are often perceived as dangerous and unpredictable, subject to high levels of social exclusion, and may be considered unworthy of receiving government assistance with food or housing.3–5However, the ways in which opioid-related stigma is enacted are complex and vary depending on the type of opioid, how it is acquired, and the context of use. As noted by McCradden et al,6 an unstable dichotomy exists between “legitimate” use of opioids (ie, medically sanctioned treatment, usually for an objective pathology) and “illegitimate” use (ie, use for recreational purposes or in response to psychological stressors). People who inject illicit opioids tend to be the most stigmatised: although few studies have examined stigma, opioid use, and injecting drug use concurrently, both illicit drug use and intravenous routes of administration are associated with more negative public attitudes and greater barriers to accessing health services.5,7,8 Fentanyl use also attracts a high level of stigma, which may be compounded by increased media coverage of overdose deaths with narratives framing the individual as problematic and dangerous (while de-emphasising the responsibilities of health care systems and the pharmaceutical industry).9 There is also widespread misinformation among first responders regarding the risks of passive exposure to fentanyl, which may lead to unnecessary precautions that hinder effective overdose response, and entrench beliefs that people who use illicit opioids are dangerous and should be avoided.10,11Substantial increases in opioid prescribing for chronic non-cancer pain over the past 20 years have led to considerable harms, including morbidity and mortality due largely to accidental overdoses. Unlike illicit opioid use and opioid use disorder, media coverage of this issue is less likely to rely on long-standing negative stereotypes about drug users,12,13 and people who become addicted to prescription opioids may be conceptualized as having a physical disease rather than being personally responsible for their condition.14 Nonetheless, they face high levels of social exclusion, a key indicator of behavioural intentions towards stigmatised groups, and may be perceived as incapable of making decisions about finances and treatment.14Experiences in health-care systems that reinforce the moral binary between “good” and “bad” opioid consumption, and “good” and “bad” people who use opioids, can perpetuate stigma among subpopulations of opioid users. For example, chronic non-cancer pain patients report prejudice towards people who are dependent on opioids or use them illicitly.15,16 A key way in which patients with chronic pain distance themselves from an “addict” identity is through stigmatising discourse that distinguishes between the “r
```

### Paper 31/44 — `P-76B8CEF6A4`
- **paper_id:** `P-76B8CEF6A4`
- **Title:** Vital Signs: Changes in Opioid Prescribing in the United States, 2006-2015
- **Authors:** Guy GP Jr, Zhang K, Bohm MK, Losby J et al. (2017) · **Venue:** MMWR. Morbidity and mortality weekly report
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 883 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Prescription opioid-related overdose deaths increased sharply during 1999-2010 in the United States in parallel with increased opioid prescribing. CDC assessed changes in national-level and county-level opioid prescribing during 2006-2015. Methods CDC analyzed retail prescription data from QuintilesIMS to assess opioid prescribing in the United States from 2006 to 2015, including rates, amounts, dosages, and durations prescribed. CDC examined county-level prescribing patterns in 2010 and 2015. Results The amount of opioids prescribed in the United States peaked at 782 morphine milligram equivalents (MME) per capita in 2010 and then decreased to 640 MME per capita in 2015. Despite significant decreases, the amount of opioids prescribed in 2015 remained approximately three times as high as in 1999 and varied substantially across the country. County-level factors associated with higher amounts of prescribed opioids include a larger percentage of non-Hispanic whites; a higher prevalence of diabetes and arthritis; micropolitan status (i.e., town/city; nonmetro); and higher unemployment and Medicaid enrollment. Conclusions and implications for public health practice Despite reductions in opioid prescribing in some parts of the country, the amount of opioids prescribed remains high relative to 1999 levels and varies substantially at the county-level. Given associations between opioid prescribing, opioid use disorder, and overdose rates, health care providers should carefully weigh the benefits and risks when prescribing opioids outside of end-of-life care, follow evidence-based guidelines, such as CDC's Guideline for Prescribing Opioids for Chronic Pain, and consider nonopioid therapy for chronic pain treatment. State and local jurisdictions can use these findings combined with Prescription Drug Monitoring Program data to identify areas with prescribing patterns that place patients at risk for opioid use disorder and overdose and to target interventions with prescribers based on opioid prescribing guidelines.
```

### Paper 32/44 — `P-C0D3AD7B87`
- **paper_id:** `P-C0D3AD7B87`
- **Title:** Association of Opioid Agonist Treatment With All-Cause Mortality and Specific Causes of Death Among People With Opioid Dependence: A Systematic Review and Meta-analysis
- **Authors:** Santo T Jr, Clark B, Hickman M, Grebely J et al. (2021) · **Venue:** JAMA psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 522 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance Mortality among people with opioid dependence is higher than that of the general population. Opioid agonist treatment (OAT) is an effective treatment for opioid dependence; however, there has not yet been a systematic review on the relationship between OAT and specific causes of mortality. Objective To estimate the association of time receiving OAT with mortality. Data sources The Embase, MEDLINE, and PsycINFO databases were searched through February 18, 2020, including clinical trial registries and previous Cochrane reviews. Study selection All observational studies that collected data on all-cause or cause-specific mortality among people with opioid dependence while receiving and not receiving OAT were included. Randomized clinical trials (RCTs) were also included. Data extraction and synthesis This systematic review and meta-analysis followed the Preferred Reporting Items for Systematic Reviews and Meta-analyses (PRISMA) guidelines. Data on study, participant, and treatment characteristics were extracted; person-years, all-cause mortality, and cause-specific mortality were calculated. Crude mortality rates and rate ratios (RRs) were pooled using random-effects meta-analyses. Main outcomes and measures Overall all-cause and cause-specific mortality both by setting and by participant characteristics. Methadone and buprenorphine OAT were evaluated specifically. Results Fifteen RCTs including 3852 participants and 36 primary cohort studies including 749 634 participants were analyzed. Among the cohort studies, the rate of all-cause mortality during OAT was more than half of the rate seen during time out of OAT (RR, 0.47; 95% CI, 0.42-0.53). This association was consistent regardless of patient sex, age, geographic location, HIV status, and hepatitis C virus status and whether drugs were taken through injection. Associations were not different for methadone (RR, 0.47; 95% CI, 0.41-0.54) vs buprenorphine (RR, 0.34; 95% CI, 0.26-0.45). There was lower risk of suicide (RR, 0.48; 95% CI, 0.37-0.61), cancer (RR, 0.72; 95% CI, 0.52-0.98), drug-related (RR, 0.41; 95% CI, 0.33-0.52), alcohol-related (RR, 0.59; 95% CI, 0.49-0.72), and cardiovascular-related (RR, 0.69; 95% CI, 0.60-0.79) mortality during OAT. In the first 4 weeks of methadone treatment, rates of all-cause mortality and drug-related poisoning were almost double the rates during the remainder of OAT (RR, 2.01; 95% CI, 1.55-5.09) but not for buprenorphine (RR, 0.58; 95% CI, 0.18-1.85). All-cause mortality was 6 times higher in the 4 weeks after OAT cessation (RR, 6.01; 95% CI, 4.32-8.36), remaining double the rate for the remainder of time not receiving OAT (RR, 1.81; 95% CI, 1.50-2.18). Opioid agonist treatment was associated with a lower risk of mortality during incarceration (RR, 0.06; 95% CI, 0.01-0.46) and after release from incarceration (RR, 0.09; 95% CI, 0.02-0.56). Conclusions and relevance This systematic review and meta-analysis found that OAT was associated with lower rates of mortality. However, access to OAT remains limited, and coverage of OAT remains low. Work to improve access globally may have important population-level benefits.
```

### Paper 33/44 — `P-BCEF27D330`
- **paper_id:** `P-BCEF27D330`
- **Title:** The neurobiology of opioid dependence: implications for treatment
- **Authors:** Kosten TR, George TP (2002) · **Venue:** Science & practice perspectives
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 307 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Opioid tolerance, dependence, and addiction are all manifestations of brain changes resulting from chronic opioid abuse. The opioid abuser's struggle for recovery is in great part a struggle to overcome the effects of these changes. Medications such as methadone, LAAM, buprenorphine, and naltrexone act on the same brain structures and processes as addictive opioids, but with protective or normalizing effects. Despite the effectiveness of medications, they must be used in conjunction with appropriate psychosocial treatments.
```

### Paper 34/44 — `P-9280C2CB64`
- **paper_id:** `P-9280C2CB64`
- **Title:** Adverse childhood experience effects on opioid use initiation, injection drug use, and overdose among persons with opioid use disorder
- **Authors:** Stein MD, Conti MT, Kenney S, Anderson BJ et al. (2017) · **Venue:** Drug and alcohol dependence
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 143 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Adverse childhood experiences are associated with the development of substance use disorders. With opioid use disorder, a growing concern in the United States, we were interested in examining the relationship between adverse experiences and three landmarks of opioid use: age of opioid initiation, injection drug use, and lifetime overdose. Methods Between May and December 2015, we interviewed consecutive persons seeking inpatient opioid detoxification. Participants were asked about age of opioid initiation, last month injection drug use, and lifetime history of overdose, and completed the ten-item Adverse Childhood Experience (ACE) questionnaire. Results Participants (n=457) averaged 32.2 (±8.64) years of age, 71.3% were male, and 82.5% were non-Hispanic White. The mean score on the ACE scale was 3.64 (±2.75). Mean age at time of initiating opioid use was 21.7 (±7.1) years, 68.7% had injected drugs within the past month, and 39.0% had overdosed. After adjusting for age, gender, and ethnicity, the ACE score was inversely associated with age of initiating opioid use (b=-0.50, 95% CI -0.70; -0.29, p Conclusion Greater adverse childhood experiences are associated with three landmarks of opioid use risk. ACE screening may be useful in identifying high-risk subsets of opioid-using populations.
```

### Paper 35/44 — `P-BCADEB7FDD`
- **paper_id:** `P-BCADEB7FDD`
- **Title:** Cross-ancestry meta-analysis of opioid use disorder uncovers novel loci with predominant effects in brain regions associated with addiction
- **Authors:** Kember RL, Vickers-Smith R, Xu H, Toikumo S et al. (2022) · **Venue:** Nature neuroscience
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 128 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Despite an estimated heritability of ~50%, genome-wide association studies of opioid use disorder (OUD) have revealed few genome-wide significant loci. We conducted a cross-ancestry meta-analysis of OUD in the Million Veteran Program (N = 425,944). In addition to known exonic variants in OPRM1 and FURIN, we identified intronic variants in RABEPK, FBXW4, NCAM1 and KCNN1. A meta-analysis including other datasets identified a locus in TSNARE1. In total, we identified 14 loci for OUD, 12 of which are novel. Significant genetic correlations were identified for 127 traits, including psychiatric disorders and other substance use-related traits. The only significantly enriched cell-type group was CNS, with gene expression enrichment in brain regions previously associated with substance use disorders. These findings increase our understanding of the biological basis of OUD and provide further evidence that it is a brain disease, which may help to reduce stigma and inform efforts to address the opioid epidemic.
```

### Paper 36/44 — `P-A9CBD2C4F3`
- **paper_id:** `P-A9CBD2C4F3`
- **Title:** Medication for Opioid Use Disorder After Nonfatal Opioid Overdose and Association With Mortality: A Cohort Study
- **Authors:** Larochelle MR, Bernson D, Land T, Stopka TJ et al. (2018) · **Venue:** Annals of internal medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 953 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Opioid overdose survivors have an increased risk for death. Whether use of medications for opioid use disorder (MOUD) after overdose is associated with mortality is not known. Objective To identify MOUD use after opioid overdose and its association with all-cause and opioid-related mortality. Design Retrospective cohort study. Setting 7 individually linked data sets from Massachusetts government agencies. Participants 17 568 Massachusetts adults without cancer who survived an opioid overdose between 2012 and 2014. Measurements Three types of MOUD were examined: methadone maintenance treatment (MMT), buprenorphine, and naltrexone. Exposure to MOUD was identified at monthly intervals, and persons were considered exposed through the month after last receipt. A multivariable Cox proportional hazards model was used to examine MOUD as a monthly time-varying exposure variable to predict time to all-cause and opioid-related mortality. Results In the 12 months after a nonfatal overdose, 2040 persons (11%) enrolled in MMT for a median of 5 months (interquartile range, 2 to 9 months), 3022 persons (17%) received buprenorphine for a median of 4 months (interquartile range, 2 to 8 months), and 1099 persons (6%) received naltrexone for a median of 1 month (interquartile range, 1 to 2 months). Among the entire cohort, all-cause mortality was 4.7 deaths (95% CI, 4.4 to 5.0 deaths) per 100 person-years and opioid-related mortality was 2.1 deaths (CI, 1.9 to 2.4 deaths) per 100 person-years. Compared with no MOUD, MMT was associated with decreased all-cause mortality (adjusted hazard ratio [AHR], 0.47 [CI, 0.32 to 0.71]) and opioid-related mortality (AHR, 0.41 [CI, 0.24 to 0.70]). Buprenorphine was associated with decreased all-cause mortality (AHR, 0.63 [CI, 0.46 to 0.87]) and opioid-related mortality (AHR, 0.62 [CI, 0.41 to 0.92]). No associations between naltrexone and all-cause mortality (AHR, 1.44 [CI, 0.84 to 2.46]) or opioid-related mortality (AHR, 1.42 [CI, 0.73 to 2.79]) were identified. Limitation Few events among naltrexone recipients preclude confident conclusions. Conclusion A minority of opioid overdose survivors received MOUD. Buprenorphine and MMT were associated with reduced all-cause and opioid-related mortality. Primary funding source National Center for Advancing Translational Sciences of the National Institutes of Health.
```

### Paper 37/44 — `P-415EAB982D`
- **paper_id:** `P-415EAB982D`
- **Title:** The effectiveness of substance use interventions for homeless and vulnerably housed persons:  A systematic review of systematic reviews on supervised consumption facilities, managed alcohol programs, and pharmacological agents for opioid use disorder
- **Authors:** Magwood O, Salvalaggio G, Beder M, Kendall C et al. (2020) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 91 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Substance use is disproportionately high among people who are homeless or vulnerably housed. We performed a systematic overview of reviews examining the effects of selected harm reduction and pharmacological interventions on the health and social well-being of people who use substances, with a focus on homeless populations. Methods and findings We searched MEDLINE, EMBASE, PsycINFO, Joanna Briggs Institute EBP, Cochrane Database of Systematic Reviews and DARE for systematic reviews from inception to August 2019. We conducted a grey literature search and hand searched reference lists. We selected reviews that synthesized evidence on supervised consumption facilities, managed alcohol programs and pharmacological interventions for opioid use disorders. We abstracted data specific to homeless or vulnerably housed populations. We assessed certainty of the evidence using the GRADE approach. Our search identified 483 citations and 30 systematic reviews met all inclusion criteria, capturing the results from 442 primary studies. This included three reviews on supervised consumption facilities, 24 on pharmacological interventions, and three on managed alcohol programs. Supervised consumption facilities decreased lethal overdoses and other high risk behaviours without any significant harm, and improved access to care. Pharmaceutical interventions reduced mortality, morbidity, and substance use, but the impact on retention in treatment, mental illness and access to care was variable. Managed alcohol programs reduced or stabilized alcohol consumption. Few studies on managed alcohol programs reported deaths. Conclusions Substance use is a common chronic condition impacting homeless populations. Supervised consumption facilities reduce overdose and improve access to care, while pharmacological interventions may play a role in reducing harms and addressing other morbidity. High quality evidence on managed alcohol programs is limited.
```

### Paper 38/44 — `P-D62931FADC`
- **paper_id:** `P-D62931FADC`
- **Title:** Primary Care-Based Models for the Treatment of Opioid Use Disorder: A Scoping Review
- **Authors:** Korthuis PT, McCarty D, Weimer M, Bougatsos C et al. (2017) · **Venue:** Annals of internal medicine
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 251 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Greater integration of medication-assisted treatment (MAT) for opioid use disorder (OUD) in U.S. primary care settings would expand access to treatment for this condition. Models for integrating MAT into primary care vary in structure. This article summarizes findings of a technical report for the Agency for Healthcare Research and Quality describing MAT models of care for OUD, based on a literature review and interviews with key informants in the field. The report describes 12 representative models of care for integrating MAT into primary care settings that could be considered for adaptation across diverse health care settings. Common components of existing care models include pharmacotherapy with buprenorphine or naltrexone, provider and community education, coordination and integration of OUD treatment with other medical and psychological needs, and psychosocial services and interventions. Models vary in how each component is implemented. Decisions about adopting MAT models of care should be individualized to address the unique milieu of each implementation setting.
```

### Paper 39/44 — `P-5271319E49`
- **paper_id:** `P-5271319E49`
- **Title:** Improving Access to Evidence-Based Medical Treatment for Opioid Use Disorder: Strategies to Address Key Barriers within the Treatment System
- **Authors:** Madras BK, Ahmad NJ, Wen J, Sharfstein JS (2020) · **Venue:** NAM perspectives
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 163 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Even though evidence-based treatment for opioid use disorders (OUD) is effective, almost four in five Americans with OUD do not receive any form of treatment. The gap in access to evidence-based care, including treatment with medications for OUD, stems in part from barriers to change within the health care system. This paper includes nine key barriers that prevent access to evidence-based care, including stigma; inadequate clinical training; a dearth of addiction specialists; lack of integration of MOUD provision in practice; regulatory, statutory, and data sharing restrictions; and financial barriers. Action from a number of actors is urgently needed to address this crisis.
```

### Paper 40/44 — `P-106AC768CA`
- **paper_id:** `P-106AC768CA`
- **Title:** Risk factors for discontinuation of buprenorphine treatment for opioid use disorders in a multi-state sample of Medicaid enrollees
- **Authors:** Samples H, Williams AR, Olfson M, Crystal S (2018) · **Venue:** Journal of substance abuse treatment
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 217 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Recent U.S. trends demonstrate sharp rises in adverse opioid-related health outcomes, including opioid use disorder (OUD), overdose, and death. Yet few affected people receive treatment for OUD and a minority of those who receive treatment are effectively retained in care. The purpose of this study was to examine duration of buprenorphine treatment for OUD following treatment initiation to identify risk factors for early discontinuation. Methods We analyzed insurance claims from the 2013-2015 MarketScan multi-state Medicaid database. The sample included adults 18-64 years old with an OUD diagnosis in the 6 months before initiating buprenorphine treatment, defined as 6 months without a buprenorphine claim prior to the index buprenorphine claim (N = 17,329 individuals). We used Cox proportional hazards regression to estimate risk of discontinuing treatment (>30 days without buprenorphine supply), and logistic regression to estimate the odds of persistent treatment for a minimum of 180 days. Results Over one-quarter of the sample discontinued buprenorphine in the first month of treatment (N = 4928; 28.4%) and most discontinued before 180 days (N = 11,189; 64.6%). In the proportional hazards model, risk factors for discontinuation included a lower initial buprenorphine dose (≤4 mg; Hazard Ratio [HR] = 1.72, p Conclusion For Medicaid beneficiaries with OUD treated with buprenorphine, there is a need to implement treatment models that more effectively address barriers to treatment retention. These barriers are particularly challenging for minorities, younger individuals, and those with additional substance use disorders.
```

### Paper 41/44 — `P-4561FB7C0C`
- **paper_id:** `P-4561FB7C0C`
- **Title:** A systematic review of rural-specific barriers to medication treatment for opioid use disorder in the United States
- **Authors:** Lister JJ, Weaver A, Ellis JD, Himle JA et al. (2020) · **Venue:** The American journal of drug and alcohol abuse
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Opioid Use Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 200 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Opioid-related deaths have risen dramatically in rural communities. Prior studies highlight few medication treatment providers for opioid use disorder in rural communities, though literature has yet to examine rural-specific treatment barriers. Objectives We conducted a systematic review to highlight the state of knowledge around rural medication treatment for opioid use disorder, identify consumer- and provider-focused treatment barriers, and discuss rural-specific implications. Methods We systematically reviewed the literature using PsycINFO, Web of Science, and PubMed databases (January 2018). Articles meeting inclusion criteria involved rural samples or urban/rural comparisons targeting outpatient medication treatment for opioid use disorder, and were conducted in the U.S. to minimize healthcare differences. Our analysis categorized consumer- and/or provider-focused barriers, and coded barriers as related to treatment availability, accessibility, and/or acceptability. Results Eighteen articles met inclusion, 15 which addressed consumer-focused barriers, while seven articles reported provider-focused barriers. Availability barriers were most commonly reported across consumer (n = 10) and provider (n = 5) studies, and included the lack of clinics/providers, backup, and resources. Acceptability barriers, described in three consumer and five provider studies, identified negative provider attitudes about addiction treatment, and providers' perceptions of treatment as unsatisfactory for rural patients. Finally, accessibility barriers related to travel and cost were detailed in four consumer-focused studies whereas two provider-focused studies identified time constraints. Conclusions Our findings consistently identified a lack of medication providers and rural-specific implementation challenges. This review highlights a lack of rural-focused studies involving consumer participants, treatment outcomes, or barriers impacting underserved populations. There is a need for innovative treatment delivery for opioid use disorder in rural communities and interventions targeting provider attitudes.
```

### Paper 42/44 — `P-F46A0CDAA9`
- **paper_id:** `P-F46A0CDAA9`
- **Title:** Cellular and synaptic adaptations mediating opioid dependence
- **Authors:** Williams JT, Christie MJ, Manzoni O (2001) · **Venue:** Physiological reviews
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 605 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although opioids are highly effective for the treatment of pain, they are also known to be intensely addictive. There has been a massive research investment in the development of opioid analgesics, resulting in a plethora of compounds with varying affinity and efficacy at all the known opioid receptor subtypes. Although compounds of extremely high potency have been produced, the problem of tolerance to and dependence on these agonists persists. This review centers on the adaptive changes in cellular and synaptic function induced by chronic morphine treatment. The initial steps of opioid action are mediated through the activation of G protein-linked receptors. As is true for all G protein-linked receptors, opioid receptors activate and regulate multiple second messenger pathways associated with effector coupling, receptor trafficking, and nuclear signaling. These events are critical for understanding the early events leading to nonassociative tolerance and dependence. Equally important are associative and network changes that affect neurons that do not have opioid receptors but that are indirectly altered by opioid-sensitive cells. Finally, opioids and other drugs of abuse have some common cellular and anatomical pathways. The characterization of common pathways affected by different drugs, particularly after repeated treatment, is important in the understanding of drug abuse.
```

### Paper 43/44 — `P-AA55D250D2`
- **paper_id:** `P-AA55D250D2`
- **Title:** Assessment of Racial and Ethnic Disparities in the Use of Medication to Treat Opioid Use Disorder Among Pregnant Women in Massachusetts
- **Authors:** Schiff DM, Nielsen T, Hoeppner BB, Terplan M et al. (2020) · **Venue:** JAMA network open
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 150 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Key PointsQuestionDo differences by maternal race and ethnicity exist in the use of methadone or buprenorphine medications for the treatment of opioid use disorder during pregnancy?FindingsIn this cohort study of 5247 women with opioid use disorder who delivered a live infant, black non-Hispanic and Hispanic women with opioid use disorder were significantly less likely to use any medication for treatment and were less likely to consistently use medication for treatment during pregnancy compared with white non-Hispanic women with opioid use disorder.MeaningThis study found racial and ethnic disparities in the use of medications for the treatment of opioid use disorder during pregnancy among a large population-level sample of women with opioid use disorder in Massachusetts; further investigation is warranted to explore the factors associated with inequitable access to and receipt of medication.

INTRODUCTION:
The number of pregnant women with opioid use disorder (OUD) has increased 4-fold during the past decade, paralleling the increase of opioid use in the general population in the United States.1 During pregnancy, medication for the treatment of OUD (defined as buprenorphine or methadone) combined with behavioral therapy is the recommended management for women with OUD.2,3,4 The use of medications for the treatment of OUD has been associated with improvements in prenatal care adherence and pregnancy outcomes, including lower rates of preterm birth and low birth weight and reductions in maternal relapse and overdose.2,5,6,7 Although pregnancy provides a motivational opportunity for women with OUD to initiate treatment with medication to engage in care and increase their engagement with health care services,8 only 50% to 60% of pregnant women with OUD use any medication for the treatment of OUD.9,10,11The underuse of medication for the treatment of OUD in the general population has been attributed to a shortage of treatment programs and clinicians offering medications for OUD, insufficient insurance coverage of services, and persistent stigma and misunderstanding about the use of medications for the treatment of OUD.12,13,14,15,16,17 In addition, racial and ethnic disparities in the use of medications to treat OUD have been described, including differential access to buprenorphine prescribers by neighborhood,18 greater buprenorphine prescription rates for white non-Hispanic individuals compared with black non-Hispanic individuals,19 and less timely receipt of medication to treat OUD among black youths compared with white youths.20The prenatal period offers an opportunity to assess disparities in treatment use, as most pregnant individuals are eligible for health insurance, federal regulations emphasize priority access to addiction treatment during pregnancy, and the use of medication for the treatment of OUD (in contrast with medically assisted withdrawal from opioids) is recommended by all professional societies and public health agencies.2,3 To our knowledge, 2 studies have examined the use of medications to treat OUD by race among pregnant women with OUD. Among a cohort of Medicaid enrollees in Pennsylvania, pregnant women of color were reported to be less likely to receive any medication to treat OUD, and among women receiving buprenorphine treatment, women of color had higher rates of early discontinuation and decreasing adherence to buprenorphine treatment during pregnancy compared with white non-Hispanic women.9,21 However, it remains uncertain if racial and ethnic health disparities persist after adjusting for health status.22,23 Furthermore, health inequities, defined as disparities that are both preventable and unjust, have been identified across other key maternal health outcomes, including prenatal care engagement, maternal mortality, and preterm infant birth.24,25,26 Understanding at what point along the OUD treatment cascade (which includes OUD diagnosis, engagement in care, treatment use, and adherence in treatment)27 racial and ethnic disparities may be present is an important first step to addressing potential inequities in the use of medication for the treatment of OUD.Therefore, the objective of
```

### Paper 44/44 — `P-136A2D340E`
- **paper_id:** `P-136A2D340E`
- **Title:** Evidence of CNIH3 involvement in opioid dependence
- **Authors:** Nelson EC, Agrawal A, Heath AC, Bogdan R et al. (2016) · **Venue:** Molecular psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Opioid Use Disorder)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 117 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Opioid dependence, a severe addictive disorder and major societal problem, has been demonstrated to be moderately heritable. We conducted a genome-wide association study in Comorbidity and Trauma Study data comparing opioid-dependent daily injectors (N=1167) with opioid misusers who never progressed to daily injection (N=161). The strongest associations, observed for CNIH3 single-nucleotide polymorphisms (SNPs), were confirmed in two independent samples, the Yale-Penn genetic studies of opioid, cocaine and alcohol dependence and the Study of Addiction: Genetics and Environment, which both contain non-dependent opioid misusers and opioid-dependent individuals. Meta-analyses found five genome-wide significant CNIH3 SNPs. The A allele of rs10799590, the most highly associated SNP, was robustly protective (P=4.30E-9; odds ratio 0.64 (95% confidence interval 0.55-0.74)). Epigenetic annotation predicts that this SNP is functional in fetal brain. Neuroimaging data from the Duke Neurogenetics Study (N=312) provide evidence of this SNP's in vivo functionality; rs10799590 A allele carriers displayed significantly greater right amygdala habituation to threat-related facial expressions, a phenotype associated with resilience to psychopathology. Computational genetic analyses of physical dependence on morphine across 23 mouse strains yielded significant correlations for haplotypes in CNIH3 and functionally related genes. These convergent findings support CNIH3 involvement in the pathophysiology of opioid dependence, complementing prior studies implicating the α-amino-3-hydroxy-5-methyl-4-isoxazolepropionic acid (AMPA) glutamate system.
```
