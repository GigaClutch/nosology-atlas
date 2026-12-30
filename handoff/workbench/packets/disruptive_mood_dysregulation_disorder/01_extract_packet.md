# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`disruptive_mood_dysregulation_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/disruptive_mood_dysregulation_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 6 scouted landmarks) across 15 disciplines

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

# TARGET DIAGNOSIS: Disruptive Mood Dysregulation Disorder (`disruptive_mood_dysregulation_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `mood` | **Prevalence:** ~0.8–3.3% youth
- **DSM-5-TR:** F34.81 | **ICD-11:** 6C90.0 (ODD w/ chronic irritability) | **HiTOP:** Internalizing / Externalizing Irritability
- **Summary:** Chronic severe irritability and temper outbursts in children; introduced in DSM-5 to curb pediatric bipolar overdiagnosis, yet rejected as a standalone disorder by ICD-11.
- **Total Corpus Surveyed:** 188 works | **Core Packet:** 44 works across 15 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 4, core_primary: 39
- **Discipline Mix:** Bioethics & Mental Health Law: 1, Clinical Psychology: 4, Cognitive Psychology & Science: 2, Critical Psychiatry: 1, Developmental Psychology: 6, Epidemiology: 5, Genetics & Genomics: 1, History of Psychiatry: 1, Lived Experience & Mad Studies: 1, Neuroscience: 3, Philosophy of Psychiatry: 3, Psychiatry & Clinical Medicine: 9, Psychopharmacology: 4, Public Health & Policy: 1, Sociology: 2

Write ONLY the valid JSON array to: `outputs/disruptive_mood_dysregulation_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-27D795AF7E`
- **paper_id:** `P-27D795AF7E`
- **Title:** Ethical Considerations of Off-Label Prescribing in Disruptive Mood Dysregulation Disorder
- **Authors:** Harinee J. Maiyuran, Charles F. Saylor, Jacob M. Appel, Timothy Rice (2024) · **Venue:** The Journal of Clinical Ethics
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Uses the case of a 12-year-old girl treated with amantadine to weigh off-label prescribing. It concludes that wider off-label use is warranted, subject to ethical limits and the risk-benefit profile of each drug.
```

### Paper 2/44 — `P-BD95434057`
- **paper_id:** `P-BD95434057`
- **Title:** Exploring Parenting Components for Children with Disruptive Mood Dysregulation Disorder: A Qualitative Study
- **Authors:** Azam Shahmohammadi-Ghahsareh, Ahmad Abedi, Flor Khayatan, Asghar Aghaei (2020) · **Venue:** Scientific research journal of Health System Research
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): A content analysis of attachment texts gave six components: behavioural, affective, cognitive, psychic, kinesthetic-tactile and physical security. It analysed texts rather than families, and the article is in Persian.
```

### Paper 3/44 — `P-5A15BF83AF`
- **paper_id:** `P-5A15BF83AF`
- **Title:** Disruptive mood dysregulation disorder, parental stress, and attachment styles
- **Authors:** Marit Melnæs Coldevin, Astrid Brænden, Pål Zeiner, Anne‐Siri Øyen et al. (2024) · **Venue:** Frontiers in Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): In 218 clinic-referred children aged 6-12, parents of those with DMDD reported more child-related parenting stress and more insecure attachment styles. The authors suggest involving parents more in treatment.
```

### Paper 4/44 — `P-478366BDDA`
- **paper_id:** `P-478366BDDA`
- **Title:** Examining the Lived Experiences of Parents Raising Children Diagnosed with Disruptive Mood Dysregulation Disorder
- **Authors:** Hutchings, Rosalyn Denise (2023) · **Venue:** Walden University (PhD dissertation)
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Five parents described less social life, higher costs, little school support and changes in mood and communication. Doctoral dissertation, not a journal article.
```

### Paper 5/44 — `P-02BDD7D5D3`
- **paper_id:** `P-02BDD7D5D3`
- **Title:** Clinical Characteristics and Comorbidity Patterns for Disruptive Mood Dysregulation Disorder in Mexican Adolescents: An Epidemiological Study
- **Authors:** Benjet, Corina L. (2024) · **Venue:** Zenodo (CERN European Organization for Nuclear Research)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Prevalence was 2.2%, rising to 3.5% if onset up to age 12 was allowed. Disruptive behaviour disorders co-occurred in 86%, which the authors say challenges its place among the depressive disorders. The version found is a repository deposit.
```

### Paper 6/44 — `P-B9795CF975`
- **paper_id:** `P-B9795CF975`
- **Title:** Leaving Melancholia
- **Authors:** Valerie Harwood (2015) · **Venue:** Palgrave Macmillan UK eBooks
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (melancholia) with secondary mention)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that DMDD is a new and problematic addition to the depressive disorders, turning an energetic, disruptive state into a form of depression. It cites Wakefield's warning that children often outgrow tantrums, so treatment and stigma could be applied needlessly.
```

### Paper 7/44 — `P-CCD8662030`
- **paper_id:** `P-CCD8662030`
- **Title:** Stability of Disruptive Mood Dysregulation Disorder Symptoms (Irritable-Angry Mood and Temper Outbursts) Throughout Childhood and Adolescence in a General Population Sample
- **Authors:** Mayes SD, Mathiowetz C, Kokotovich C, Waxmonsky J et al. (2015) · **Venue:** Journal of abnormal child psychology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 40 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
DSM-5 Disruptive Mood Dysregulation Disorder (DMDD) is a controversial new diagnosis. The DSM-5 conceptualizes DMDD as persistent and chronic, but the stability of the two DMDD symptoms (irritable-angry mood and temper outbursts) over time is not known. Mothers rated DMDD symptoms in a population-based sample of 376 children (54 % male) evaluated at 6-12 years (M 9) and again an average of 8 years later (M 16). Mean scores on irritable-angry mood plus temper outbursts at baseline and follow-up were below sometimes a problem, but were higher at baseline than follow-up. Irritable-angry mood and temper outbursts were both often or very often a problem for 9 % of children at baseline, 6 % at follow-up, and 3 % at baseline and follow-up. Only 29 % of children whose baseline symptoms were often or very often continued to have follow-up symptoms at this level (remission rate 71 %). Less than half (45 %) of the children whose symptoms were often or very often at follow-up had these symptoms 8 years earlier (55 % new cases). Our finding of 71 % remission and 55 % new cases indicates instability of DMDD symptoms over an 8-year period. However, the finding that 29 % still had symptoms often or very often 8 years later is clinically significant. DMDD symptoms were found in only one child who did not have symptoms of oppositional defiant disorder (ODD), conduct disorder, ADHD, anxiety, or depression. This suggests that DMDD symptoms are a feature of multiple disorders, particularly ODD, and do not occur in isolation, questioning the validity of DMDD as a unique and independent diagnosis.
```

### Paper 8/44 — `P-D0CCA551F2`
- **paper_id:** `P-D0CCA551F2`
- **Title:** Stigmatizing attitudes toward Disruptive Mood Dysregulation Disorder (DMDD) in parents vs. non-parents: Effects of medication and genetic etiology
- **Authors:** Isbell LM, Kang S, Barysky G, Quinn G (2022) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Stigmatizing attitudes toward children with psychopathology represent a barrier to treatment and well-being, yet almost no research has investigated what contributes to these attitudes. This study examines the effects of medication treatment and genetic etiology on stigmatizing attitudes toward a relatively new and controversial disorder–Disruptive Mood Dysregulation Disorder (DMDD). Participants (159 parents, 225 non-parents) completed a vignette study on Amazon’s Mechanical Turk (MTurk) in which a child displayed behaviors consistent with DMDD. The child was described as either taking psychiatric medication or not, and the vignette described the child’s condition as either genetic or did not mention etiology. Participants who were parents reported greater stigma when the etiology (genetic prime vs. no prime) matched the perceived appropriate treatment (medication vs. no medication). Among parents, a child treated with medication who had a genetic disorder, and a child who was not treated with medication and for whom genetic etiology was not primed, were most stigmatized. No differences emerged among non-parents. These findings highlight the importance of considering multiple factors (parental status, congruence between treatment and perceived disorder etiology) when investigating mental health stigma and underscore the need to further investigate such nuances to inform anti-stigma interventions.

INTRODUCTION:
Despite decades of research and efforts to reduce stigma, individuals with psychological disorders continue to be subjected to stigmatizing attitudes and negative stereotypes (e.g., perceived as dangerous, unpredictable [1]). Stigmatizing attitudes toward such individuals exacerbate their suffering beyond the symptoms of psychopathology, hinder treatment approachability, and alienate them from society [2]. Although much of this research has focused on adult psychopathology, the steadily increasing prevalence of childhood psychopathology [3], along with the low rate of treatment utilization for children [4], and the growing number of childhood disorders appearing in the Diagnostic and Statistical Manual of Mental Disorders (DSM) [5] all underscore a need to better understand factors that contribute to stigma toward childhood psychopathology.As an increasing number of children are diagnosed with psychological disorders, concerns about the medicalization of normative childhood behavior (i.e., turning behavioral or emotional problems into medical disorders to be treated) have been raised in the media, by the public, and in academic writing [6, 7]. Advancing the notion that society is turning normal childhood behaviors into medical conditions may fuel stigma toward children diagnosed with and treated for psychological disorders, which may steer affected children and their parents away from necessary treatment.Disruptive Mood Dysregulation Disorder (DMDD)One particularly controversial childhood disorder is Disruptive Mood Dysregulation Disorder (DMDD) [5, 8]. DMDD, a childhood mood disorder recently added to the DSM-5 [5, 9], is characterized by persistent irritability or anger along with severe and recurrent temper tantrums [5, 10, 11], and can be diagnosed in children as young as six. Given that DMDD symptoms can resemble “bad behavior,” it is not surprising that this disorder has been cited as an example of medicalization [8]. As Frances [7] noted, “the idea of turning temper tantrums into a mental disorder is terrible…we should not have the ambition to label as mental disorder every inconvenient or distressing aspect of childhood” (p. 177). Not surprisingly, the diagnostic validity of DMDD remains highly controversial [12].It is worth noting that the addition of DMDD to the DSM-5 was partly a response to concerns about misdiagnosis of pediatric bipolar disorder and overtreatment of children with antipsychotic medications, which can have potentially serious side effects, and for which the long-term safety is not well-established in children and adolescents [9, 13]. Introducing DMDD in the DSM-5 was expected to address this concern about misdiagnosing pediatric bipolar disorder. Indeed, the rate of DMDD diagn
```

### Paper 9/44 — `P-DB9F90CF88`
- **paper_id:** `P-DB9F90CF88`
- **Title:** DSM-5 disruptive mood dysregulation disorder: correlates and predictors in young children
- **Authors:** Dougherty LR, Smith VC, Bufferd SJ, Carlson GA et al. (2014) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 98 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Despite the inclusion of disruptive mood dysregulation disorder (DMDD) in DSM-5, little empirical data exist on the disorder. We estimated rates, co-morbidity, correlates and early childhood predictors of DMDD in a community sample of 6-year-olds. Method DMDD was assessed in 6-year-old children (n = 462) using a parent-reported structured clinical interview. Age 6 years correlates and age 3 years predictors were drawn from six domains: demographics; child psychopathology, functioning, and temperament; parental psychopathology; and the psychosocial environment. Results The 3-month prevalence rate for DMDD was 8.2% (n = 38). DMDD occurred with an emotional or behavioral disorder in 60.5% of these children. At age 6 years, concurrent bivariate analyses revealed associations between DMDD and depression, oppositional defiant disorder, the Child Behavior Checklist - Dysregulation Profile, functional impairment, poorer peer functioning, child temperament (higher surgency and negative emotional intensity and lower effortful control), and lower parental support and marital satisfaction. The age 3 years predictors of DMDD at age 6 years included child attention deficit hyperactivity disorder, oppositional defiant disorder, the Child Behavior Checklist - Dysregulation Profile, poorer peer functioning, child temperament (higher child surgency and negative emotional intensity and lower effortful control), parental lifetime substance use disorder and higher parental hostility. Conclusions A number of children met DSM-5 criteria for DMDD, and the diagnosis was associated with numerous concurrent and predictive indicators of emotional and behavioral dysregulation and poor functioning.
```

### Paper 10/44 — `P-06959F1606`
- **paper_id:** `P-06959F1606`
- **Title:** Adult diagnostic and functional outcomes of DSM-5 disruptive mood dysregulation disorder
- **Authors:** Copeland WE, Shanahan L, Egger H, Angold A et al. (2014) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 161 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectiveDisruptive mood dysregulation disorder is a new disorder for DSM-5 that is uncommon and frequently co-occurs with other psychiatric disorders. Here, we test whether meeting diagnostic criteria for this disorder in childhood predicts adult diagnostic and functional outcomes.MethodsIn a prospective, population-based study, subjects were assessed with structured interviews up to 6 times in childhood and adolescence (ages 10 to 16; 5336 observations of 1420 subjects) for symptoms of disruptive mood dysregulation disorder and 3 times in young adulthood (ages 19, 21, and 24-26; 3215 observations of 1273 subjects) for psychiatric and functional outcomes (health, risky/illegal behavior, financial/educational and social functioning).ResultsYoung adults with a history of childhood disruptive mood dysregulation disorders had elevated rates of anxiety and depression and were more likely to meet criteria for more than one adult disorder as compared to controls with no history of childhood psychiatric problems (noncases) or subjects meeting criteria for psychiatric disorders other than disruptive mood dysregulation disorder in childhood/adolescence (psychiatric controls). Participants with a history of disruptive mood dysregulation disorder also were more likely to have adverse health outcomes, be impoverished, have reported police contact, and have low educational attainment as adults compared to either psychiatric or noncase controls.ConclusionsThe long-term prognosis of children with disruptive mood dysregulation disorder cases is one of pervasive impaired functioning that in many cases is worse than that of other childhood psychiatric cases.

INTRODUCTION:
Disruptive mood dysregulation disorder was added to DSM-5 to account for nonepisodic irritability (1) and includes many of the criteria first proposed for severe mood dysregulation (hyperarousal criterion was eliminated and age of onset criteria changed to 10 years old) (2). In a prior study of 3,258 participants covering ages 2 to 17, disruptive mood dysregulation disorder was uncommon and frequently comorbid with other common childhood disorders, most commonly oppositional defiant disorder and depressive disorders (3). In fact, it was rare for disruptive mood dysregulation disorder to occur without comorbid disorder (overlap 63-92%). Given their high levels of mood and behavioral dysregulation and also comorbidity, children with disruptive mood dysregulation disorder may be at elevated risk for long–term problems. This paper uses the community-based, longitudinal Great Smoky Mountains study to look at adult psychiatric and functional outcomes of children with disruptive mood dysregulation disorder.Several community and clinical studies have looked at long-term psychiatric outcomes of irritability (4-6). Brotman and colleagues followed up children with severe mood dysregulation in late adolescence in a community, longitudinal study (4). Children with severe mood dysregulation had seven-fold higher odds of having a depressive disorder than those without severe mood dysregulation. A follow-up of chronically irritable children from another community, longitudinal study found increased risk of major depression in early adulthood (6). This same study looked at outcomes predicted after 20 years of follow-up and found that after adjustment for baseline comorbidities, childhood irritability predicted adult major depressive disorder, generalized anxiety and dysthymia (5). Together, these studies suggest that irritability is a key feature in risk for adult mood, and possibly anxiety, disorders. None of these long-term follow-up studies have, however, applied the new DSM-5 criteria for testing adult outcomes of childhood disruptive mood dysregulation disorder.Psychiatric functioning is only one measure of long-term functioning. Individuals may or may not meet full criteria for an adult psychiatric disorder, but may still fail to attain optimal functioning in important life areas. The developmental literature on severe childhood irritability had previously reported that severely dysregulated children “move against” the world as they grow up—into a spiral of downward mobili
```

### Paper 11/44 — `P-8A1EF7E754`
- **paper_id:** `P-8A1EF7E754`
- **Title:** Differential Effects of Disruptive Mood Dysregulation Disorder Comorbidity in Attention Deficit Hyperactivity Disorder on Social Cognition and Empathy
- **Authors:** Özyurt G, Öztürk Y, Tufan AE, Akay A et al. (2024) · **Venue:** Journal of attention disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective This study aimed to investigate social cognition and empathy properties in children among Disruptive Mood Dysregulation Disorder (DMDD) + Attention and Hyperactivity Disorder(ADHD); ADHD and healthy controls from Türkiye. Methods Twenty-two children with DMDD were compared to matched 30 children with ADHD and 60 healthy controls. We administered Affective Reactivity Index (ARI), KaSi Empathy Scale, Kiddie-SADS, and Reading Mind in the Eyes Test (RMET) to evaluate Theory of Mind skills to all study participants. Results DMDD + ADHD group had lower performance in ToM skills and empathy than in two groups. The ARI scores were found to be statistically significantly higher in the DMDD group than in two groups. It was also found that ARI, empathy, and ToM scores were significantly related in children with DMDD + ADHD. Conclusion These results might be important to understand the difficulties in social functioning and interpersonal relationship in children with DMDD and ADHD. Children with DMDD may attend specific therapeutic programs which include specific techniques in social cognition, emotion regulation, and irritability.
```

### Paper 12/44 — `P-534CB7BFB4`
- **paper_id:** `P-534CB7BFB4`
- **Title:** Underlying mechanisms of disruptive mood dysregulation disorder in children: A systematic review by means of research domain criteria
- **Authors:** Brænden A, Zeiner P, Coldevin M, Stubberud J et al. (2022) · **Venue:** JCPP advances
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background A systematic overview of underlying mechanisms in the new disruptive mood dysregulation disorder (DMDD) diagnosis is needed. The Research Domain Criteria (RDoC) represent a system of six domains of human functioning, which aims to structure the understanding of the nature of mental illnesses. By means of the RDoC framework, the objective of this systematic review is to synthesize available data on children and youths Methods A literature search guided by PRISMA was conducted using Medline, PsychInfo, and Embase, while the RDoC domains were employed to systematize research findings. Risk of bias in the included studies was examined. Results We identified 319 studies. After study selection, we included 29 studies. Twenty-one of these had findings relating to >1 RDoC domain. The risk of bias assessment shows limitations in the research foundation of current knowledge on mechanisms of DMDD. Discussion Reviewing self-report, behavior and neurocircuit findings by means of RDoC domains, we suggest that DMDD youths have a negative interpretation bias in social processes and valence systems. In occurrence of a negative stimuli interpretation, aberrant cognitive processing may arise. However, current knowledge of DMDD is influenced by lack of sample diversity and open science practices. Conclusion We found the six RDoC domains useful in structuring current evidence of the underlying mechanisms of DMDD. Important opportunities for future studies in this field of research are suggested. In clinical practice, this comprehensive summary on DMDD mechanisms can be used in psychoeducation and treatment plans.
```

### Paper 13/44 — `P-BCCED14F39`
- **paper_id:** `P-BCCED14F39`
- **Title:** Disruptive mood dysregulation disorder: does variance in treatment responses also add to the conundrum? The widening gap in the evidence is a signal needing attention
- **Authors:** Gupta M, Gupta N (2022) · **Venue:** CNS spectrums
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `critical_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The new diagnosis of disruptive mood dysregulation disorder (DMDD) was introduced in the Diagnostic and Statistical Manual of Mental Disorders, fifth edition, to address the overdiagnosis of bipolar disorder in children and adolescents. However, there are ongoing debates about its nosology given chronic persistent irritability in children and adolescents has contextual valence. Those meeting the criteria for DMDD may, in fact, have an oppositional defiant disorder, attention deficit hyperactivity disorder, or other behavioral disorders. Similarly, in the last few years, there are many different types of treatment studies that have also yielded mixed results. These counterintuitive findings need a meticulous review for a wider debate given its clinical utility for patients, families, and practicing clinicians.
```

### Paper 14/44 — `P-2DF4A4EB8E`
- **paper_id:** `P-2DF4A4EB8E`
- **Title:** Characterizing Early Childhood Disruptive Mood Dysregulation Disorder
- **Authors:** Hong JS, Bettencourt AF, Luby J, Tillman R et al. (2026) · **Venue:** JAACAP open
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectiveIn DSM-5, disruptive mood dysregulation disorder (DMDD) is defined as chronic irritability with intense temper outbursts in children aged 6 and older. However, these problems often emerge before age 6. This study aimed to characterize early childhood DMDD (EC-DMDD) in a preschool sample enriched for depression and disruptive behaviors.MethodChildren 3 to 5 years old (N = 302) received comprehensive assessments, including the Preschool Age Psychiatric Assessment, MacArthur Health and Behavior Questionnaire–Parent Version 1.0, and Preschool and Early Childhood Functional Assessment Scale. Latent class analysis was used to identify classes varying in intensity and frequency of irritability and temper tantrums. Children with EC-DMDD were compared with children with oppositional defiant disorder (ODD) and children with major depressive disorder (MDD). Regression analysis examined independent associations between EC-DMDD and functional impairment.ResultsLatent class analysis identified 3 classes: regulated, EC-DMDD, and transient irritability. Compared with the other classes, the EC-DMDD class was characterized by higher frequency of co-occurring mental disorders and symptoms and more functional impairment. Compared with the ODD group, the EC-DMDD group exhibited more frequent irritability and temper tantrums and more impairment. The EC-DMDD group was characterized by more externalizing symptoms, whereas the MDD group was characterized by more internalizing symptoms; the EC-DMDD + MDD group was associated with increased risk of multiple comorbidities and functional impairments. In regression analysis, EC-DMDD was associated with functional impairment after controlling for covariates.ConclusionThis study systematically investigated the latent class of EC-DMDD and the association between EC-DMDD, ODD, and MDD in preschoolers, demonstrating that EC-DMDD can be detected in preschoolers and may be distinctly related to elevated risk of impairment. Future studies should investigate larger samples with longitudinal follow-up.Diversity & Inclusion StatementWe worked to ensure race, ethnic, and/or other types of diversity in the recruitment of human participants. One or more of the authors of this paper self-identifies as a member of one or more historically underrepresented racial and/or ethnic groups in science.

METHOD:
ParticipantsThe original Preschool Depression Study included 306 children, aged 3 to 5.11 years, recruited from primary care facilities, preschools, and day care centers in the St. Louis metropolitan area. A screening process with a reliable checklist was employed to identify children with MDD symptoms or disruptive behavior, as well as a healthy control group. Children with chronic medical conditions, developmental delays, autism spectrum disorder, and neurological disorders were excluded. Full details of the study protocol are described in Luby et al..34 The current study is a secondary data analysis of 302 children from the baseline diagnostic assessment. Four additional participants were not included due to not having reliable diagnostic data at the baseline assessment.MeasuresDemographic data including age, sex, race, annual family income, number of people in the household, and parental education were obtained from parent report at the baseline assessment. Income-to-needs ratio was calculated by dividing the family’s annual income by the federal poverty guideline based on family size, and poverty was defined as income-to-needs ratio <1.The Preschool Age Psychiatric Assessment (PAPA) was used to evaluate EC-DMDD and other mental disorders. The PAPA is an interviewer-based structured diagnostic assessment providing developmentally modified probes and questions for diagnostic criteria and yields mental health diagnoses of children aged 2 to 6 years.35 As the PAPA does not have a section for DMDD, we developed an EC-DMDD algorithm using existing PAPA items (Table S2, available online). The duration cutoffs of mental disorders were set to 3 months in the PAPA. In the current study, we applied this rule except for the duration cutoff of irritability items, which was set to 6 months. This decision was
```

### Paper 15/44 — `P-92D4B10736`
- **paper_id:** `P-92D4B10736`
- **Title:** Heritability, stability, and prevalence of tonic and phasic irritability as indicators of disruptive mood dysregulation disorder
- **Authors:** Moore AA, Lapato DM, Brotman MA, Leibenluft E et al. (2019) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 42 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Little is known about genetic and environmental influences on the components of disruptive mood dysregulation disorder (DMDD), tonic irritability (i.e., irritable mood) and phasic irritability (i.e., temper outbursts). This study examined prevalence, stability, and heritability of tonic irritability, phasic irritability, and a DMDD proxy (pDMDD) based on DSM-5 criteria. Methods pDMDD was derived using data from clinical interviews of parents and their twins (N = 1,431 twin pairs), ages 8-17, participating in Waves 1 and 2 of the Virginia Twin Study of Adolescent Behavioral Development. Biometrical modeling was used to compare a common pathway model (CPM) and an independent pathway model (IPM), and heritability estimates were obtained for pDMDD using the symptoms of irritable mood (tonic irritability; DMDD Criterion D), intense temper outbursts (phasic irritability; DMDD Criterion A), and frequent temper outbursts (phasic irritability; DMDD Criterion C). Results Lifetime prevalence of pDMDD was 7.46%. The stability of DMDD symptoms and the pDMDD phenotype across approximately one year were moderate (.30-.69). A CPM was a better fit to the data than an IPM. Phasic irritability loaded strongly onto the pDMDD latent factor (.89-.96) whereas tonic irritability did not (.28). Genetic influences accounted for approximately 59% of the variance in the latent pDMDD phenotype, with the remaining 41% of the variance due to unique environmental effects. The heritability of tonic irritability (54%) was slightly lower than that of frequent and intense temper (components of phasic irritability; 61% and 63%, respectively). Conclusions Compared to tonic irritability, phasic irritability appears to be slightly more stable and heritable, as well as a stronger indicator of the latent factor. Furthermore, environmental experiences appear to play a substantial role in the development of irritability and DMDD, and researchers should seek to elucidate these mechanisms in future work.
```

### Paper 16/44 — `P-3DE8E3DC3E`
- **paper_id:** `P-3DE8E3DC3E`
- **Title:** Prevalence and comorbidity rates of disruptive mood dysregulation disorder in epidemiological and clinical samples: systematic review and meta-analysis
- **Authors:** Benarous X, Lahaye H, Consoli A, Cohen D et al. (2025) · **Venue:** European psychiatry : the journal of the Association of European Psychiatrists
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `meta_analysis` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background This systematic review and meta-analysis evaluates the prevalence of disruptive mood dysregulation disorders (DMDD) in community-based and clinical populations. Methods PubMed and PsychINFO databases were searched, using terms specific to DMDD, for studies of prevalence and comorbidity rates conducted in youths below 18. Results Fourteen studies reporting data from 2013 to 2023 were included. The prevalence of DMDD in the community-based samples was 3.3% (95% confidence interval [CI], 1.4-6.0) and 21.9% (95% CI, 15.5-29.0) in the clinical population. The differences in the identification strategy of DMDD were associated with significant heterogeneity between studies in the community-based samples, with a prevalence of 0.82% (95% CI, 0.11-2.13) when all diagnosis criteria were considered. Anxiety, depressive disorders, and ADHD were the most frequent comorbidity present with DMDD. The association with other neurodevelopmental disorders remained poorly investigated. Conclusions Caution is required when interpreting these findings, considering the quality of the reviewed data and the level of unexplained heterogeneity among studies. This review stresses the importance of considering a strict adhesion to DMDD criteria when exploring its clinical correlates.
```

### Paper 17/44 — `P-531198A919`
- **paper_id:** `P-531198A919`
- **Title:** Systematic Review and Meta-Analysis: Pharmacological and Nonpharmacological Interventions for Disruptive Mood Dysregulation Disorder
- **Authors:** Zhang Y, Zhang W, Yu E (2024) · **Venue:** Journal of child and adolescent psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives: Disruptive mood dysregulation disorder (DMDD) is a relatively new diagnosis that comprises severe, nonepisodic irritability and recurrent outbursts of emotional instability in adolescents. This meta-analysis examined the efficacy of the available pharmacological and nonpharmacological interventions for DMDD. Methods: Literature searches were conducted in July 2023. To determine relevant articles, 330 abstracts were reviewed, and 39 articles were identified for full review. A random-effects model was used for the meta-analysis, and a subgroup analysis was performed to assess the effects of study design and intervention type. Results: Eleven studies were reviewed, including six pharmacological and five nonpharmacological. Despite high heterogeneity in effects ( I 2 = 85%), we showed statistically significant improvements in irritability symptoms following intervention. We showed statistically significant enhancements in symptoms of irritability following the intervention. The subgroup analysis revealed that, compared with randomized controlled trials (RCTs), open trials showed significant improvements in irritability. In addition, drug intervention significantly improved irritability compared to nondrug interventions. Atomoxetine (ATX), optimized stimulants, and stimulants combined with other drugs and behavioral therapy effectively improved irritability. Conclusions: With research indicating potential benefits for irritability from a combination of pharmacological interventions and therapy, including ATX, stimulants in conjunction with antipsychotic or antidepressant medications, and cognitive-behavioral techniques such as Dialectical Behavior Therapy for Children. Future large-scale RCTs are essential to further explore and refine these treatment approaches, especially focusing on the efficacy of combining pharmacological with effective nonpharmacological to improve irritability and overall outcomes in this population.
```

### Paper 18/44 — `P-9D3413358D`
- **paper_id:** `P-9D3413358D`
- **Title:** Structural Equation Modeling (SEM): Gaming Disorder Leading Untreated Attention-Deficit/Hyperactivity Disorder to Disruptive Mood Dysregulation
- **Authors:** Tzang RF, Chang CH, Chang YC (2022) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with attention-deficit/hyperactivity disorder)
- **Discipline Hint:** `public_health` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
(1) Background: Internet gaming disorder (IGD) in youths likely leads to disruptive mood dysregulation, especially among those with attention-deficit/hyperactivity disorder (ADHD). Whether IGD mediates the pathways leading ADHD to disruptive emotional dysfunction remains unclear. This study aims to elucidate the direct or indirect influence of IGD on ADHD; (2) Method: The Swanson, Nolan, and Pelham Version IV questionnaire was used to evaluate symptoms of ADHD and oppositional defiant disorder, and the Chen gaming disorder scale was used to measure IGD. A psychiatrist diagnosed ADHD, IGD, and disruptive mood dysregulation disorder (DMDD)-like symptoms. Structural equation modeling was applied to evaluate the role of IGD in mediating ADHD progression to disruptive mood dysregulation; (3) Results: Among a total of 102 ADHD youths, 53 (52%) of them with IGD were significantly more likely to have poor interpersonal relationships (p < 0.01) and DMDD-like symptoms (p < 0.01) than ADHD youths without IGD. IGD played a mediating role in increasing the risk of disruptive mood dysregulation in ADHD youths; (4) Conclusions: The findings suggest that IGD mediates ADHD’s progression to disruptive mood dysregulation. Intensive biopsychosocial interventions are warranted for ADHD youths with IGD. More children and adolescents became mood-dysregulated after excessive gaming during the COVID-19 pandemic; this study’s results suggest that child mental health experts develop earlier detection and prevention strategies for children and adolescents hidden behind internet addiction.
```

### Paper 19/44 — `P-F0DB393EF8`
- **paper_id:** `P-F0DB393EF8`
- **Title:** The association between Disruptive Mood Dysregulation Disorder symptoms and sleep problems in children with and without ADHD
- **Authors:** Waxmonsky JG, Mayes SD, Calhoun SL, Fernandez-Mendoza J et al. (2017) · **Venue:** Sleep medicine
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside adhd)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 44 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Many youth experience persistent irritability and recurrent temper outbursts, conceptualized by DSM-5 as Disruptive Mood Dysregulation Disorder (DMDD). Sleep deprivation impairs emotion regulation which could increase rates of DMDD symptoms, especially in those with preexisting regulatory impairments, as seen with ADHD. However, there has been little examination of the relationship between chronic sleep problems and DMDD symptoms. Methods Associations between DMDD symptoms and sleep parameters in children were assessed using parent-report and objective measures of sleep in a general population sample (N = 665) and an ADHD sample (N = 784). Irritability, temper outbursts, sleep problems and other psychological problems were assessed with the Pediatric Behavior Scale. The general population study also completed overnight polysomnography (PSG). Results DMDD symptoms were reported in 9.2% of the community sample and 31.4% of the ADHD sample. In both samples, children with DMDD symptoms had significantly higher parent-reported sleep problems than children without DMDD symptoms. Children with sleep problems had significantly higher DMDD scores than children without sleep problems. However, DMDD symptoms were most strongly associated with oppositional behavior. Sleep problems were not a significant contributor. Hyperactivity-impulsivity was most strongly associated with sleep problems, and DMDD was not a significant contributor. Children with and without DMDD symptoms did not differ significantly on any PSG parameter. Conclusions Associations between parent-reported sleep problems and DMDD symptoms were due to their shared relationship with other behavioral problems. Therefore, chronic sleep problems do not appear to be a primary source of DMDD symptoms in children with or without ADHD.
```

### Paper 20/44 — `P-D76FB51C9B`
- **paper_id:** `P-D76FB51C9B`
- **Title:** Evidence-Based Assessment of <i>DSM</i>-5 Disruptive, Impulse Control, and Conduct Disorders
- **Authors:** Burke JD, Butler EJ, Shaughnessy S, Karlovich AR et al. (2024) · **Venue:** Assessment
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with conduct disorder)
- **Discipline Hint:** `sociology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The assessment of oppositional defiant disorder, conduct disorder, antisocial personality disorder, and intermittent explosive disorder-the Disruptive, Impulse Control and Conduct Disorders-can be affected by biases in clinical judgment, including overestimating concerns about distinguishing symptoms from normative behavior and stigma associated with diagnosing antisocial behavior. Recent nosological changes call for special attention during assessment to symptom dimensions of limited prosocial emotions and chronic irritability. The present review summarizes best practices for evidence-based assessment of these disorders and discusses tools to identify their symptoms. Despite the focus on disruptive behavior disorders, their high degree of overlap with disruptive mood dysregulation disorder can complicate assessment. Thus, the latter disorder is also included for discussion here. Good practice in the assessment of disruptive behavior disorders involves using several means of information gathering (e.g., clinical interview, standardized rating scales or checklists), ideally via multiple informants (e.g., parent-, teacher-, and self-report). A commitment to providing a full and accurate diagnostic assessment, with careful and attentive reference to diagnostic guidelines, will mitigate concerns regarding biases.
```

### Paper 21/44 — `P-26E1540AB4`
- **paper_id:** `P-26E1540AB4`
- **Title:** Exposure-Based Cognitive-Behavioral Therapy for Disruptive Mood Dysregulation Disorder: An Evidence-Based Case Study
- **Authors:** Linke J, Kircanski K, Brooks J, Perhamus G et al. (2020) · **Venue:** Behavior therapy
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Severe, chronic irritability is one of the most frequently reported problems in youth referred for psychiatric care. Irritability predicts adult depressive and anxiety disorders, and long-term impairment. Reflecting this pressing public health need, severe, chronic, and impairing irritability is now codified by the DSM-5 diagnosis of disruptive mood dysregulation disorder (DMDD). Since DMDD has only recently been added as its own nosological class, efficacious treatments that specifically target severe irritability as it presents in DMDD are still being developed. In a recent pilot study, we described the general concept of exposure-based cognitive-behavioral therapy (CBT) for irritability. This mechanism-driven treatment is based on our pathophysiological model of irritability that postulates two underlying mechanisms, which potentiate each other: (1) heightened reactivity to frustrative nonreward, and (2) aberrant approach responses to threat. In this case report, we describe and illustrate the specific therapeutic techniques used to address severe irritability in an 11-year-old boy with a primary diagnosis of DMDD. Specific techniques within this CBT include motivational interviewing to build commitment and target oppositionality; creation of an anger hierarchy; in-session controlled, gradual exposure; and parent training focusing on contingency management to counteract the instrumental learning deficits in irritable youth. Parents learn to tolerate their own emotional responses to their youth's irritability (e.g., parents engage in their own exposure) and increase their adaptive contingencies for their youth's behavior (e.g., withdraw attention during unwanted behavior, praise desirable behavior). Future directions in the context of this CBT, such as leveraging technology, computational modeling, and pathophysiological targets, are discussed.
```

### Paper 22/44 — `P-9AE2FA0BB3`
- **paper_id:** `P-9AE2FA0BB3`
- **Title:** Prevalence, comorbidity, and correlates of DSM-5 proposed disruptive mood dysregulation disorder
- **Authors:** Copeland WE, Angold A, Costello EJ, Egger H (2013) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 240 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectiveThere are no published empirical studies on the DSM-5 proposed Disruptive Mood Dysregulation disorder. This study will estimate prevalence, comorbidity, and correlates of this proposed disorder in the community.MethodsPrevalence rates were estimated using data from three community studies involving 7,881 observations of 3,258 participants covering ages 2 to 17. Disruptive mood dysregulation disorder was diagnosed using items from structured psychiatric interviews.ResultsThree-month prevalence rates for meeting disruptive mood dysregulation disorder criteria ranged from 0.8% to 3.3% with the highest rate in preschoolers. These rates dropped slightly with strict application of the exclusion criterion, but were largely unaffected by application of the onset and duration criteria. Disruptive mood dysregulation disorder co-occurred with all common psychiatric disorders. The highest levels of co-occurrence were with depressive disorders (odds ratios between 9.9 and 23.5) and oppositional defiant disorder (odds ratios between 52.9 and 103.0). Sixty-two to 92% of the time disruptive mood dysregulation disorder occurred with another disorder and 32 to 68% of the time it occurred with both an emotional and a behavioral disorder. Affected children displayed elevated rates of social impairments, school suspension, service use, and poverty.ConclusionsDisruptive mood dysregulation disorder is relatively uncommon after early childhood, frequently co-occurs with other psychiatric disorders, and meets common standards for psychiatric “caseness.” This disorder identifies children with severe levels of both emotional and behavioral dysregulation.

INTRODUCTION:
Disruptive Mood Dysregulation disorder (briefly labeled temper dysregulation disorder with dysphoria) has been proposed by the DSM-5 Childhood Disorders and Mood Disorders Work Groups to account for children with severe emotional and behavioral problems of which a prominent feature is nonepisodic (or chronic) irritability (1). Such a phenotype had been conceptualized as pediatric bipolar disorder (1, 2), but evidence from both community and clinical longitudinal studies has suggested that such irritability is associated with later unipolar, but not bipolar, mood disorders (3–5). The Work Groups adapted the “severe mood disturbance” category proposed by Leinbenluft and colleagues(6) by opting for a more descriptive name and eliminating hyperarousal as a criterial symptom. Thus the criteria for the proposed disorder include frequent (3+ weekly) severe temper outbursts combined with persistently negative mood between outbursts. These symptoms must be present for at least 12 months in multiple settings, have an onset before age 10, and the child must be at least 6 years of age. This has proven to be one of the more controversial proposals for DSM-5 (7–10).Concerns related to this proposed diagnosis fall into two groups: 1) the potential negative consequences of adding a new childhood diagnostic category (e.g., the possibility that it might result in increased medication use with young children, or a popular backlash against pathologizing “normal” behavior); and 2) the lack of any empirical basis for this definition (7–10). The justification for disruptive mood dysregulation disorder itself states that “It can certainly be argued that it is premature to suggest the addition of the disruptive mood dysregulation disorder diagnosis to DSM-5, since the work has been done predominately by one research group in a select research setting and many questions remain unanswered”(1). But this understates the problem. All research to date has focused on severe mood dysregulation, not the proposed disruptive mood dysregulation disorder criteria. As noted above, the latter omitted the hyperarousal criterion, and also differ in terms of criteria related to the onset of symptoms (age 10 for disruptive mood dysregulation disorder as compared to age 12 for severe mood dysregulation). There are, in fact, no published empirical studies that have focused on the newly proposed criteria for disruptive mood dysregulation disorder. The goal of this analysis is to provide a review of the relative
```

### Paper 23/44 — `P-95ED67EF06`
- **paper_id:** `P-95ED67EF06`
- **Title:** Deficits in emotion recognition are associated with depressive symptoms in youth with disruptive mood dysregulation disorder
- **Authors:** Vidal-Ribas P, Brotman MA, Salum GA, Kaiser A et al. (2018) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Although severe irritability is a predictor of future depression according to recent meta-analytic evidence, other mechanisms for this developmental transition remain unclear. In this study, we test whether deficits in emotion recognition may partially explain this specific association in youth with severe irritability, defined as disruptive mood dysregulation disorder (DMDD). Methods Participants aged 8-20 years (M = 13.3, SD = 2.8) included youth with DMDD, split by low depressive (DMDD/LD; n = 52) and high depressive (DMDD/HD; n = 25) symptoms, and healthy controls (HC; n = 39). A standardized computer task assessed emotion recognition of faces and voices of adults and children expressing happiness, fear, sadness, and anger. A Group (3) × Emotion (4) × Actor (2) × Modality (2) repeated measures analysis of covariance examined the number of errors and misidentification of emotions. Linear regression was then used to assess whether deficits in emotion recognition were predictive of depressive symptoms at a 1 year follow-up. Results DMDD/HD youth were more likely to interpret happy stimuli as angry and fearful compared to DMDD/LD (happy as angry: p = 0.018; happy as fearful: p = 0.008) and HC (happy as angry: p = 0.014; happy as fearful: p = 0.024). In youth with DMDD, the misidentification of happy stimuli as fearful was associated with higher depressive symptoms at follow-up (β = 0.43, p = 0.017), independent of baseline depressive and irritability symptoms. Conclusions Deficits in emotion recognition are associated, cross-sectionally and longitudinally, with depressive symptoms in youth with severe irritability. Future studies should examine the neural correlates that contribute to these associations.
```

### Paper 24/44 — `P-BAE20725ED`
- **paper_id:** `P-BAE20725ED`
- **Title:** Autistic Symptoms and Empathy in Adolescents With Disruptive Mood Dysregulation and Those With Bipolar Disorders
- **Authors:** Özyurt G, Baykara B, Tufan AE, Öztürk Y et al. (2026) · **Venue:** International journal of developmental neuroscience : the official journal of the International Society for Developmental Neuroscience
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `neuroscience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The aim of the present study is to compare autistic symptoms and empathy of adolescents aged 12-18 years with bipolar disorder (BPSD) and disruptive mood dysregulation disorder (DMDD) to healthy adolescents. Methods In this study, 21 adolescents diagnosed with BPSD, 21 adolescents diagnosed with DMDD and 21 healthy adolescents similar in age and gender were included. Autistic symptoms were evaluated using the Autism Diagnostic Interview-Revised (ADI-R) and Social Communication Questionnaire (SCQ), and empathy was evaluated with the KA-SI Empathic Tendency Scale for Children and Adolescents (KA-SI ETS). Results Significant differences were detected among the groups in ADI-R and SCQ, and healthy adolescents received statistically significantly lower scores. Empathy skills of healthy adolescents were evaluated as better than those in the BPSD and DMDD groups. Conclusion In our study, it was shown that young people with a diagnosis of DMDD had more difficulties in empathy skills, and they had more autistic symptoms than young people with BPSD and healthy adolescents. Providing support in terms of these empathy skills and evaluation of autistic symptoms in the treatment of young people diagnosed with BPSD and DMDD may affect both the psychosocial functionality of the cases and the course of the disease.
```

### Paper 25/44 — `P-0ADB5830A1`
- **paper_id:** `P-0ADB5830A1`
- **Title:** White Matter Microstructure in Pediatric Bipolar Disorder and Disruptive Mood Dysregulation Disorder
- **Authors:** Linke JO, Adleman NE, Sarlls J, Ross A et al. (2020) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 19 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Disruptive mood dysregulation disorder (DMDD) codifies severe, chronic irritability. Youths with bipolar disorder (BD) also present with irritability, but with an episodic course. To date, it is not clear whether aberrant white matter microstructure-a well-replicated finding in BD-can be observed in DMDD and relates to symptoms of irritability. Method We acquired diffusion tensor imaging data from 118 participants (BD = 36, DMDD = 44, healthy volunteers (HV = 38). Images of fractional anisotropy (FA), axial diffusivity (AD), and radial diffusivity (RD) were processed with tract-based spatial statistics controlling for age and sex. The data were also used to train Gaussian process classifiers to predict diagnostic group. Results In BD vs DMDD, FA in the corticospinal tract was reduced. In DMDD vs HV, reductions in FA and AD were confined to the anterior corpus callosum. In BD vs HV, widespread reductions in FA and increased RD were observed. FA in the anterior corpus callosum and corticospinal tract was negatively associated with irritability. The Gaussian process classifier could not discriminate between BD and DMDD, but achieved 68% accuracy in predicting DMDD vs HV and 75% accuracy in predicting BD vs HV. Conclusion Aberrant white matter microstructure was associated with both categorical diagnosis and the dimension of irritability. Alterations in DMDD were regionally discrete and related to reduced AD. In BD, we observed widespread increases in RD, supporting the hypothesis of altered myelination in BD. These findings will contribute to the pathophysiological understanding of DMDD and its differentiation from BD. Clinical trial registration information Studies of Brain Function and Course of Illness in Pediatric Bipolar Disorder; https://clinicaltrials.gov/; NCT00025935; Child & Adolescent Bipolar Disorder Brain Imaging and Treatment Study; https://clinicaltrials.gov/; NCT00006177.
```

### Paper 26/44 — `P-6E84BDCE06`
- **paper_id:** `P-6E84BDCE06`
- **Title:** Examining the proposed disruptive mood dysregulation disorder diagnosis in children in the Longitudinal Assessment of Manic Symptoms study
- **Authors:** Axelson D, Findling RL, Fristad MA, Kowatch RA et al. (2012) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 110 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectiveTo examine the proposed disruptive mood dysregulation disorder (DMDD) diagnosis in a child psychiatric outpatient population. Evaluation of DMDD included 4 domains: clinical phenomenology, delimitation from other diagnoses, longitudinal stability, and association with parental psychiatric disorders.MethodData were obtained from 706 children aged 6–12 years who participated in the Longitudinal Assessment of Manic Symptoms (LAMS) study (sample was accrued from November 2005 to November 2008). DSM-IV criteria were used, and assessments, which included diagnostic, symptomatic, and functional measures, were performed at intake and at 12 and 24 months of follow-up. For the current post hoc analyses, a retrospective diagnosis of DMDD was constructed using items from the K-SADS-PL-W, a version of the Schedule for Affective Disorders and Schizophrenia for School-Age Children, which resulted in criteria closely matching the proposed DSM-5 criteria for DMDD.ResultsAt intake, 26% of participants met the operational DMDD criteria. DMDD+ vs DMDD– participants had higher rates of oppositional defiant disorder (relative risk [RR] = 3.9, P < .0001) and conduct disorder (RR = 4.5, P < .0001). On multivariate analysis, DMDD+ participants had higher rates of and more severe symptoms of oppositional defiant disorder (rate and symptom severity P values < .0001) and conduct disorder (rate, P < .0001; symptom severity, P = .01), but did not differ in the rates of mood, anxiety, or attention-deficit/hyperactivity disorders or in severity of inattentive, hyperactive, manic, depressive, or anxiety symptoms. Most of the participants with oppositional defiant disorder (58%) or conduct disorder (61%) met DMDD criteria, but those who were DMDD+ vs DMDD– did not differ in diagnostic comorbidity, symptom severity, or functional impairment. Over 2-year follow-up, 40% of the LAMS sample met DMDD criteria at least once, but 52% of these participants met criteria at only 1 assessment. DMDD was not associated with new onset of mood or anxiety disorders or with parental psychiatric history.ConclusionsIn this clinical sample, DMDD could not be delimited from oppositional defiant disorder and conduct disorder, had limited diagnostic stability, and was not associated with current, future-onset, or parental history of mood or anxiety disorders. These findings raise concerns about the diagnostic utility of DMDD in clinical populations.

METHOD:
Detailed description of the LAMS study methodology has been published previously.9,10 The LAMS study screened children presenting for initial psychiatric assessment at 9 outpatient clinics affiliated with 4 academic medical centers: Case Western Reserve University, Cincinnati Children's Medical Center, the Ohio State University, and the University of Pittsburgh Medical Center. The institutional review boards at each site approved all study procedures prior to commencing the study. Parents provided written consent to complete the screening procedure described below. Parents then provided written consent, and children assented to participate in the intake assessment and longitudinal study. The sample was accrued from November 14, 2005, to November 28, 2008.Participant AscertainmentParents/guardians of eligible children who were new patients to LAMS outpatient clinics completed the Parent General Behavior Inventory 10-Item Mania Scale (PGBI-10M) to screen for elevated symptoms of mania (ESM).11 Total scores range from 0 to 30. Each patient whose parent or guardian rated the child at or above a score of 12 (ESM+) was invited to participate in the study. Subsequently, a smaller demographically matched comparison group of patients who scored 11 or lower (ESM–) was also enrolled.To be eligible, patients must (1) not have received mental health treatment in the LAMS-affiliated outpatient clinics within the past year, (2) be 6–12 years of age, (3) speak English, (4) have an accompanying parent/guardian who speaks English, and (5) not have a sibling or other child in the same household who already participated in the LAMS screening.9The PGBI-10M screen was completed by the parents/guardians of 2,622 children; 1,124 (
```

### Paper 27/44 — `P-8E4D340BC2`
- **paper_id:** `P-8E4D340BC2`
- **Title:** Disruptive Mood Dysregulation Disorder in a Community Mental Health Clinic: Prevalence, Comorbidity and Correlates
- **Authors:** Freeman AJ, Youngstrom EA, Youngstrom JK, Findling RL (2016) · **Venue:** Journal of child and adolescent psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 49 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The revision of the Diagnostic and Statistical Manual of Mental Disorders, 5th ed. (DSM-5) added a new diagnosis of disruptive mood dysregulation disorder (DMDD) to depressive disorders. This study examines the prevalence, comorbidity, and correlates of the new disorder, with a particular focus on its overlap with oppositional defiant disorder (ODD), with which DMDD shares core symptoms. Methods Data were obtained from 597 youth 6-18 years of age who participated in a systematic assessment of symptoms offered to all intakes at a community mental health center (sample accrued from July 2003 to March 2008). Assessment included diagnostic, symptomatic, and functional measures. DMDD was diagnosed using a post-hoc definition from item-level ratings on the Schedule for Affective Disorders and Schizophrenia for School-Age Children that closely matches the DSM-5 definition. Caregivers rated youth on the Child Behavior Checklist. Results Approximately 31% of youth met the operational definition of DMDD, and 40% had Diagnostic and Statistical Manual of Mental Disorders, 4th ed. (DSM-IV) diagnoses of ODD. Youth with DMDD almost always had ODD (odds ratio [OR] = 53.84) and displayed higher rates of comorbidity with attention-deficit/hyperactivity disorder (ADHD) and conduct disorder than youth without DMDD. Caregivers of youth with DMDD reported more symptoms of aggressive behavior, rule-breaking, social problems, anxiety/depression, attention problems, and thought problems than all other youth without DMDD. Compared with youth with ODD, youth with DMDD were not significantly different in terms of categorical or dimensional approaches to comorbidity and impairment. Conclusions The new diagnosis of DMDD might be common in community mental health clinics. Youth with DMDD displayed more severe symptoms and poorer functioning than youth without DMDD. However, DMDD almost entirely overlaps with ODD and youth with DMDD were not significantly different than youth with ODD. These findings raise concerns about the potentially confusing effects of using DMDD in clinical settings, particularly given that DSM-5 groups DMDD with depressive disorders, but ODD remains a disruptive behavior disorder, potentially changing the decision-making framework that clinicians use to select treatments.
```

### Paper 28/44 — `P-9ACA0F51E7`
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

### Paper 29/44 — `P-42FD8C91A9`
- **paper_id:** `P-42FD8C91A9`
- **Title:** Cognitive-Behavioral Therapy for a 9-Year-Old Girl With Disruptive Mood Dysregulation Disorder
- **Authors:** Tudor ME, Ibrahim K, Bertschinger E, Piasecka J et al. (2016) · **Venue:** Clinical case studies
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `historical` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Disruptive mood dysregulation disorder (DMDD) is a relatively new diagnosis in the field of childhood onset disorders. Characterized by both behavior and mood disruption, DMDD is a purportedly unique clinical presentation with few relevant treatment studies to date. The current case study presents the application of cognitive-behavioral therapy (CBT) for anger and aggression in a 9-year-old girl with DMDD, co-occurring attention deficit hyperactivity disorder (ADHD), and a history of unspecified anxiety disorder. At the time of intake evaluation, she demonstrated three to four temper outbursts and two to three episodes of aggressive behavior per week, in addition to prolonged displays of non-episodic irritability lasting hours or days at a time. A total of 12 CBT sessions were conducted over 12 weeks and 5 follow-up booster sessions were completed over a subsequent 3-month period. Irritability-related material was specially designed to target the DMDD clinical presentation. Post-treatment and 3-month follow-up assessments, including independent evaluation, demonstrated significant decreases in the target symptoms of anger, aggression, and irritability. Although the complexities of diagnosing and treating DMDD warrant extensive research inquiry, the current case study suggests CBT for anger and aggression as a viable treatment for affected youth.
```

### Paper 30/44 — `P-B52764F0B2`
- **paper_id:** `P-B52764F0B2`
- **Title:** Emotional Dysregulation in Children and Adolescents With Psychiatric Disorders. A Narrative Review
- **Authors:** Paulus FW, Ohmann S, Möhler E, Plener P et al. (2021) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 144 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Background: Emotional dysregulation (ED) is a transdiagnostic construct defined as the inability to regulate the intensity and quality of emotions (such as, fear, anger, sadness), in order to generate an appropriate emotional response, to handle excitability, mood instability, and emotional overreactivity, and to come down to an emotional baseline. Because ED has not been defined as a clinical entity, and because ED plays a major role in child and adolescent psychopathology, we decided to summarize current knowledge on this topic based on a narrative review of the current literature.Methods: This narrative review is based on a literature search of peer-reviewed journals. We searched the databases ERIC, PsycARTICLES, PsycINFO and PSYNDEX on June 2, 2020 for peer reviewed articles published between 2000 and 2020 in English language for the preschool, school, and adolescent age (2–17 years) using the following search terms: “emotional dysregulation” OR “affect dysregulation,” retrieving 943 articles.Results: The results of the literature search are presented in the following sections: the relationship between ED and psychiatric disorders (ADHD, Mood Disorders, Psychological Trauma, Posttraumatic Stress Disorder, Non-suicidal Self-Injury, Eating Disorders, Oppositional Defiant Disorder, Conduct Disorder, Disruptive Disruptive Mood Dysregulation Disorder, Personality Disorders, Substance Use Disorder, Developmental Disorders, Autism Spectrum Disorder, Psychosis and Schizophrenia, and Gaming Disorder), prevention, and treatment of ED.Conclusion: Basic conditions of ED are genetic disposition, the experience of trauma, especially sexual or physical abuse, emotional neglect in childhood or adolescence, and personal stress. ED is a complex construct and a comprehensive concept, aggravating a number of various mental disorders. Differential treatment is mandatory for individual and social functioning.

INTRODUCTION:
Emotions are strong and visible feelings that allow us to adapt to our environment. These feelings emerge in reaction to pleasant or unpleasant internal or external stimuli, helping us to react even before we rationally may analyze and deal with the stimulus.Emotion regulation (ER) is the ability to recognize, evaluate, modify, and manage emotions in a personal and socially acceptable way, in order to maintain mental control over strong feelings, and arrive at adaptive functioning (1–4). This is achieved by applying various goal oriented, adaptive strategies, e.g., acceptance, problem solving, and reappraisal (5). One frequently cited definition (1, pp. 27–8) states that ER “consists of the extrinsic and intrinsic processes responsible for monitoring, evaluating and modifying emotional reactions, especially their intensive and temporal features, to accomplish one's goals.” Another attempt to define ER (2) emphasizes awareness, understanding, accepting emotions, and the ability to implement strategies that modulate emotional responses in a flexible and appropriate way, while considering situational demands.Social cognition comprises the mental operations that enable social interactions. Social cognition and interactions need well-functioning ER abilities and (later on) intact theory of mind (TOM) capacities. Newborn infants and toddlers learn ER through the interaction with their sensitive and reliable attachment persons. ER helps in initiating, inhibiting and modulating actions that are triggered by emotions. TOM, the ability to reason about one's own and others' mental states, develops later, and is necessary to understand and predict the actions of other persons. It is learned by experiencing and analyzing synchronuous and asynchronuous social interactions.Neurobiologically, the basic emotions are represented subcortically with projections throughout the brain, reaching the cingulate cortex, hippocampus, amygdala, and the insular cortex (6), and are modulated by forebrain structures. Glutamatergic/GABA-ergic balance plays an important role in emotional control (7). The “limbic cerebellum” is also involved in ER, and congential malformations or later acquired lesions may lead to ED (8). ER neural circuits incl
```

### Paper 31/44 — `P-F95C1BF78A`
- **paper_id:** `P-F95C1BF78A`
- **Title:** Mediating effect of amygdala activity on response to fear vs. happiness in youth with significant levels of irritability and disruptive mood and behavior disorders
- **Authors:** Suk JW, Blair RJR, Vaughan B, Lerdahl A et al. (2023) · **Venue:** Frontiers in behavioral neuroscience
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Irritability, characterized by a tendency to exhibit increased anger, is a common clinical problem in youth. Irritability is a significant clinical issue in youth with various psychiatric diagnoses, especially disruptive behavior, and mood disorders (Attention-Deficit/Hyperactivity Disorder, Oppositional Defiant Disorder, Conduct Disorder, and Disruptive Mood Dysregulation Disorder). Although there have been previous studies focusing on functional alteration in the amygdala related to irritability, there is no comprehensive model between emotional, neuronal, and behavioral characteristics. Methods Using an functional magnetic resonance imaging (fMRI) procedure, we investigated the relationships between behavioral irritability, selective impairments in processing facial emotions and the amygdala neural response in youth with increased irritability. Fifty-nine youth with disruptive mood and behavior disorder completed a facial expression processing task with an event-related fMRI paradigm. The severity of irritability was evaluated using the Affective Reactivity Index. Results In the result of behavioral data, irritability, and reaction time (RT) differences between interpreting negative (fear) and positive (happiness) facial expressions were positively correlated. In the fMRI result, youth showed higher activation in the right cingulate gyrus, bilateral cerebellum, right amygdala, right precuneus, right superior frontal gyrus, right middle occipital gyrus, and middle temporal gyrus, during the happiness condition vs. fear condition. No brain region exhibited greater activation in the fear than in the happiness conditions. In the result of the mediator analysis, increased irritability was associated with a longer RT toward positive vs. negative facial expressions. Irritability was also positively associated with the difference in amygdala blood oxygen level-dependent responses between the two emotional conditions (happiness > fear). This difference in amygdala activity mediated the interaction between irritability and the RT difference between negative and positive facial expressions. Discussion We suggest that impairment in the implicit processing of facial emotional expressions with different valences causes distinct patterns of amygdala response, which correlate with the level of irritability. These results broaden our understanding of the biological mechanism of irritability at the neural level and provide information for the future direction of the study.
```

### Paper 32/44 — `P-77F3087330`
- **paper_id:** `P-77F3087330`
- **Title:** Practitioner Review: Definition, recognition, and treatment challenges of irritability in young people
- **Authors:** Stringaris A, Vidal-Ribas P, Brotman MA, Leibenluft E (2018) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 145 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Irritability is one of the most common reasons for referral to child and adolescent mental health services and is the main characteristic of the new diagnosis of disruptive mood dysregulation disorder (DMDD). However, the recognition and management of irritability presents a major challenge in clinical practice and may be partly responsible for the dramatic increase in antipsychotic prescribing in recent years. Methods In this review, we provide up-to-date information on the definition and mechanisms underlying irritability, and its assessment in clinical practice. We aim to discuss the latest research on DMDD, and the presence of severe irritability in the context of other disorders, as well as to recommend a treatment algorithm. Results Severe irritability is associated with aberrant reward processing and bias toward threatening stimuli. Several measures are available to easily assess irritability. The recent diagnosis of DMDD captures children whose main problem is severe irritability and differ from those with bipolar disorder in longitudinal outcomes, family history, and behavioral and neural correlates. Treatment of irritability might depend on the context it appears. Indirect evidence suggests that parent management training (PMT) and cognitive behavioral therapy (CBT) are the most supported psychological treatments for irritability. Conclusions Irritability, recognized as a mood problem rather than a purely behavioral manifestation, is a common condition for young people. Practitioners should not ignore irritability as it is associated with substantial morbidity and impairment. Although there are no trials with irritability as main outcome, clinicians can apply several existing pharmacological and psychological interventions for its treatment. Also, new promising approaches relying on pathophysiological findings, such as exposure-based cognitive behavioral therapy techniques and interpretation bias training (IBT), are being currently investigated.
```

### Paper 33/44 — `P-7F85852E4E`
- **paper_id:** `P-7F85852E4E`
- **Title:** Diagnostic Trends and Prescription Patterns in Disruptive Mood Dysregulation Disorder and Bipolar Disorder
- **Authors:** Findling RL, Zhou X, George P, Chappell PB (2022) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `epidemiological_cohort` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Disruptive mood dysregulation disorder (DMDD) was introduced in DSM-5 to distinguish a subset of chronically irritable youth who may be incorrectly diagnosed and/or treated for pediatric bipolar disorder (BPD). This study characterized the rate of new treatment episodes and treated prevalence of BPD and DMDD from a longitudinal electronic health record database and examined the impact of DMDD on prescription trends. Method A retrospective cohort study using 2008-2018 Optum electronic health record data was conducted. Youth aged 10 to Results There were 7,677 youths with DMDD and 6,480 youths with BPD identified. Mean age (13-15 years) and ethnicity were similar for both groups. A rise in new treatment episode rates (0.87-1.75 per 1,000 patient-years, p Conclusion Diagnosis of DMDD has had rapid uptake in clinical practice but is associated with increased antipsychotic and polypharmacy prescriptions and higher rates of comorbidity and inpatient hospitalization in youth with a DMDD diagnosis compared with a BPD diagnosis.
```

### Paper 34/44 — `P-28FE69A9A2`
- **paper_id:** `P-28FE69A9A2`
- **Title:** Improvements in Irritability with Open-Label Methylphenidate Treatment in Youth with Comorbid Attention Deficit/Hyperactivity Disorder and Disruptive Mood Dysregulation Disorder
- **Authors:** Winters DE, Fukui S, Leibenluft E, Hulvershorn LA (2018) · **Venue:** Journal of child and adolescent psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The purpose of this open-label study was to examine the effects of long-acting methylphenidate (MPH) treatment on irritability and related emotional symptoms associated with disruptive mood dysregulation disorder (DMDD) in youth with comorbid attention-deficit/hyperactivity disorder (ADHD). Methods The sample included 22 medication-free male and female subjects (ages 9-15) who met criteria for both DMDD and ADHD. Participants underwent a 4-week trial of long-acting MPH treatment (Concerta ® ), with weekly dosing increases until a therapeutic dose was reached. Repeated measures t-tests were used to compare pre- and posttreatment ratings of primary and secondary measures. The primary outcome was self-report irritability. Secondary outcomes included parent and child ratings of emotional frequency, emotional lability, and negative affect (NA). Multiple regression was used to examine the impact baseline hyperactivity, age, gender, race, socioeconomic status, or comorbid diagnosis had on treatment outcomes. Results Significant improvements (medium to large effect sizes) in child-rated irritability as well as parent and child ratings of emotional lability, NA, and anger were found. As anticipated, ADHD symptoms also improved. While a majority of the sample saw improvement in child-rated irritability (71%), symptoms worsened a small proportion (19%), and an even smaller portion experienced no change (10%). No demographics, psychiatric comorbidities, or severity of ADHD symptoms influenced treatment outcomes. Conclusions Study findings suggest that MPH treatment significantly improved mood and emotional symptoms associated with DMDD comorbid with ADHD. These findings, coupled with good tolerability in this open-label pilot study supports further research into the use of MPH as a first-line treatment for DMDD. Future work examining MPH treatment of youth with DMDD with and without comorbid ADHD is needed.
```

### Paper 35/44 — `P-B5B8223209`
- **paper_id:** `P-B5B8223209`
- **Title:** Randomized Clinical Trial of Dialectical Behavior Therapy for Preadolescent Children With Disruptive Mood Dysregulation Disorder: Feasibility and Outcomes
- **Authors:** Perepletchikova F, Nathanson D, Axelrod SR, Merrill C et al. (2017) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `rct` | **Citations:** 72 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Persistent irritability and behavior outbursts in disruptive mood dysregulation disorder (DMDD) are associated with severe impairment in childhood and with negative adolescent and adult outcomes. There are no empirically established treatments for DMDD. This study examined the feasibility and preliminary efficacy of dialectical behavior therapy adapted for preadolescent children (DBT-C) with DMDD. Method Children 7 to 12 years old with DMDD (N = 43) were randomly assigned 1:1 to DBT-C or treatment as usual (TAU). The 6 domains of feasibility included recruitment, randomization, retention, attendance, participants' satisfaction, and therapist adherence. Blinded raters assessed participants at baseline, after 8, 16, 24, and 32 weeks, and at 3-month follow-up. The primary efficacy outcome was the positive response rate on the Clinical Global Impression-Improvement scale. Improvements in behavior outbursts and angry/irritable mood were assessed by the Clinical Global Impression-Severity scale. Results Mean number of participants randomized per month was 2.53 ± 2.72. Participants in DBT-C (n = 21) attended 89% of sessions compared with 48.6% in TAU (n = 22). Eight TAU participants (36.4%) dropped out compared with none in DBT-C. Parents and children in DBT-C expressed significantly higher treatment satisfaction than those in TAU. The rate of positive response was 90.4% in DBT-C compared with 45.5% in TAU, despite 3 times as many participants in TAU receiving psychiatric medications. Remission rates were 52.4% for DBT-C and 27.3% for TAU. Improvements were maintained at 3-month follow-up. Therapists showed adherence to DBT-C. Conclusion DBT-C demonstrated feasibility in all prespecified domains. Outcomes also indicated preliminary efficacy of DBT-C. Clinical trial registration information-Adapting DBT for Children With DMDD: Pilot RCT; http://clinicaltrials.gov/; NCT01862549.
```

### Paper 36/44 — `P-5CA0216C60`
- **paper_id:** `P-5CA0216C60`
- **Title:** Diagnostic instruments for the assessment of disruptive mood dysregulation disorder: a systematic review of the literature
- **Authors:** Mürner-Lavanchy I, Kaess M, Koenig J (2023) · **Venue:** European child & adolescent psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Disruptive mood dysregulation disorder (DMDD) involves non-episodic irritability and frequent severe temper outbursts in children. Since the inclusion of the diagnosis in the DSM-5, there is no established gold-standard in the assessment of DMDD. In this systematic review of the literature, we provide a synopsis of existing diagnostic instruments for DMDD. Bibliographic databases were searched for any studies assessing DMDD. The systematic search of the literature yielded K = 1167 hits, of which n = 110 studies were included. The most frequently used measure was the Kiddie Schedule for Affective Disorders and Schizophrenia DMDD module (25%). Other studies derived diagnostic criteria from interviews not specifically designed to measure DMDD (47%), chart review (7%), clinical diagnosis without any specific instrument (6%) or did not provide information about the assessment (9%). Three structured interviews designed to diagnose DMDD were used in six studies (6%). Interrater reliability was reported in 36% of studies (ranging from κ = 0.6-1) while other psychometric properties were rarely reported. This systematic review points to a variety of existing diagnostic measures for DMDD with good reliability. Consistent reporting of psychometric properties of recently developed DMDD interviews, as well as their further refinement, may help to ascertain the validity of the diagnosis.
```

### Paper 37/44 — `P-2F0812B243`
- **paper_id:** `P-2F0812B243`
- **Title:** Toward a Developmental Nosology for Disruptive Mood Dysregulation Disorder in Early Childhood
- **Authors:** Wiggins JL, Briggs-Gowan MJ, Brotman MA, Leibenluft E et al. (2021) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 42 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Disruptive mood dysregulation disorder (DMDD) in DSM, characterized by severe, chronic irritability, currently excludes children Method Data (N = 425) were from 3 longitudinal assessments of the MAPS Study, spanning preschool (means = 4.7 and 5.5 years) to early school age (mean = 6.8 years). The Multidimensional Assessment Profile of Disruptive Behavior (MAP-DB) Temper Loss scale captured irritability, the Family Life Impairment Scale (FLIS) assessed cross-domain impairment at the preschool time points and the Schedule for Affective Disorders and Schizophrenia for School-Age Children (K-SADS) was used to assess clinical status at early school age. Latent transition analyses differentiated children with EC-DMDD from children with low, transient, or nonimpairing irritability. Results Developmental patterning of irritability proved important for normal:abnormal differentiation. Of children, 27% had initially high irritability, but only two-thirds of these were persistently highly irritable. Thus, "false positives" based on a single screen would be substantial. Yet, "false negatives" are low, as Conclusion These findings provide empirical thresholds for preschool-age clinical identification of DMDD patterns. The results lay the foundation for validation of DMDD in early childhood and inform revision of DSM criteria.
```

### Paper 38/44 — `P-AE3F893F72`
- **paper_id:** `P-AE3F893F72`
- **Title:** Disruptive Mood Dysregulation Disorder (DMDD): An RDoC perspective
- **Authors:** Meyers E, DeSerisy M, Roy AK (2017) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `epidemiology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In recent years, there has been much debate regarding the most appropriate diagnostic classification of children exhibiting emotion dysregulation in the form of irritability and severe temper outbursts. Most recently, this has resulted in the addition of a new diagnosis, Disruptive Mood Dysregulation Disorder (DMDD) in the DSM 5. The impetus for including this new disorder was to reduce the number of diagnoses that these children would typically receive; however, there is concern that it has only complicated matters rather than simplifying them. For example, a recent epidemiologic study shows that DMDD cannot be differentiated from oppositional defiant disorder (ODD) based on symptoms alone. Thus, these children are an ideal population in which to apply RDoC constructs in order to obtain greater clarity in terms of underlying processes and ultimately, inform nosology and appropriate interventions. The aim of this article is to provide a foundation for future research by examining extant theoretical and empirical evidence for the role of four key RDoC constructs in DMDD.
```

### Paper 39/44 — `P-8A74F40E36`
- **paper_id:** `P-8A74F40E36`
- **Title:** Disruptive Mood Dysregulation Disorder Symptoms and Association with Oppositional Defiant and Other Disorders in a General Population Child Sample
- **Authors:** Mayes SD, Waxmonsky JD, Calhoun SL, Bixler EO (2016) · **Venue:** Journal of child and adolescent psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 57 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The new Diagnostic and Statistical Manual of Mental Disorders, 5th ed. (DSM-5) diagnosis, disruptive mood dysregulation disorder (DMDD), has generated appreciable controversy since its inception, primarily in regard to its validity as a distinct disorder from oppositional defiant disorder (ODD). The goal of our study was to determine if the two DSM-5 DMDD symptoms (persistently irritable or angry mood and severe recurrent temper outbursts) occurred independently of other disorders, particularly ODD. Other DSM-5 DMDD criteria were not assessed. Methods Maternal ratings of the two DMDD symptoms, clinical diagnosis of ODD using DSM-5 symptom criteria, and psychological problem scores (anxiety, depression, oppositional behavior, conduct disorder, and attention-deficit/hyperactivity disorder [ADHD]) on the Pediatric Behavior Scale were analyzed in a population sample, 6-12 years of age (n = 665). Results The prevalence of DMDD symptoms (irritable-angry mood and temper outbursts both rated by mothers as often or very often a problem) was 9%. In all, 92% of children with DMDD symptoms had ODD, and 66% of children with ODD had DMDD symptoms, indicating that it is very unlikely to have DMDD symptoms without ODD, but that ODD can occur without DMDD symptoms. Comorbid psychological problems (anxiety, depression, conduct disorder, and ADHD) in addition to ODD did not increase the risk of having DMDD symptoms beyond that for ODD alone. Only 3% of children with psychological problems other than ODD had DMDD symptoms. Conclusions Our general population findings are similar to those for a psychiatric sample, suggesting that DMDD cannot be differentiated from ODD based on symptomatology. Therefore, it is important to assess all DSM criteria and to examine for comorbid psychopathology when considering a diagnosis of DMDD. Our results support the recommendation made by the World Health Organization's International Classification of Diseases, 11th Revision (ICD-11) panel of experts that DMDD symptoms may be more appropriately classified as an ODD specifier than a separate diagnosis.
```

### Paper 40/44 — `P-64C6F372C2`
- **paper_id:** `P-64C6F372C2`
- **Title:** Evidence-based treatments for youths with severely dysregulated mood: a qualitative systematic review of trials for SMD and DMDD
- **Authors:** Benarous X, Consoli A, Guilé JM, Garny de La Rivière S et al. (2017) · **Venue:** European child & adolescent psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of this literature review was to examine the evidence for psychotherapeutic and pharmacological treatments in subjects with severely dysregulated mood and to identify potential areas for improvements in research designs. A literature search was conducted using several databases for published (PubMed, PsycINFO) and ongoing (clinical trial registries) studies conducted in youths who met NIMH's criteria for Severe Mood Dysregulation (SMD) or the DSM-5 diagnosis of Disruptive Mood Dysregulation Disorder (DMDD). Eight completed studies were identified: three randomized trials, four open pilot studies and one case report. Seven ongoing studies were found in trial registries. The available evidence suggests potential efficacy of psychotherapies which have previously been developed for internalizing and externalizing disorders. The two main pharmacological strategies tested are, first, a monotherapy of psychostimulant or atypical antipsychotic such as risperidone, already used in the treatment of severe irritability in youths with developmental disorders; and second, the use of a serotonergic antidepressant as an add-on therapy in youths treated with psychostimulant. Ongoing studies will further clarify the effectiveness of psychotherapeutic interventions for DMDD individuals and whether they should be given alone or in conjunction with other treatments. The short duration of the trials for a chronic disorder, the low number of studies, the lack of placebo or active comparator arm, and restrictive inclusion criteria in most of the controlled trials dramatically limit the interpretation of the results. Finally, future research should be conducted across multiple sites, with standardized procedures to measure DMDD symptoms reduction, and include a run-in period to limit placebo effect.
```

### Paper 41/44 — `P-A6BB674581`
- **paper_id:** `P-A6BB674581`
- **Title:** Development and Initial Validation of the Disruptive Mood Dysregulation Disorder Questionnaire Among Adolescents From Clinic Settings
- **Authors:** Boudjerida A, Labelle R, Bergeron L, Berthiaume C et al. (2022) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on DMDD)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `qualitative` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives Disruptive mood dysregulation disorder (DMDD) is a new DSM-5 diagnosis. It is observed in youths and is characterized by chronic irritability and temper outbursts. This study aimed (i) to develop a brief questionnaire administered during a semi-structured interview and (ii) to assess its psychometric properties with adolescents 12-15 years old by estimating its internal consistency and its concurrent association with measures of depressive symptoms and borderline personality traits. Methods A 10-item questionnaire was developed based on the DSM-5 criteria and input from mental health professionals. The questionnaire was administered to 192 adolescents from youth centres, inpatient units and specialized outpatient clinics in Montreal, as were the Schedule for Affective Disorders and Schizophrenia for School-Aged Children (K-SADS-PL), the Abbreviated version of the Diagnostic Interview for Borderlines revised (Ab-DIB), and the Dominic Interactive for Adolescents-Revised (DIA-R). Results A DMDD Questionnaire among adolescents from clinic settings is obtained. The content of the instrument's items was initially developed based on DSM-5 criteria and expert judgment to ensure that this new instrument covered the theoretical concepts of DMDD in English and French. Twelve participants (6.3%) met nine or more criteria and 11 youths (5.7%) met the three main criteria of DMDD (A, C, and D), which suggested the likely presence of DMDD. The total Cronbach's alpha was 0.90. In addition, the DMDD Questionnaire was significantly associated with depressive symptoms and borderline personality traits. Conclusion The reliability and concurrent validity indices suggest that the questionnaire as a decision-support tool may be used with adolescents in clinical settings. It highlights that the DSM-5 DMDD criteria seem associated with depressive symptoms and borderline personality traits. Finally, future studies will be necessary to establish more robust calculations in relation to the validity and reliability of this questionnaire.
```

### Paper 42/44 — `P-1B0CFB2720`
- **paper_id:** `P-1B0CFB2720`
- **Title:** Review of the clinical approach to the treatment of disruptive mood dysregulation disorder
- **Authors:** Hendrickson B, Girma M, Miller L (2020) · **Venue:** International review of psychiatry (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Though a decade of research led to the creation of disruptive mood dysregulation disorder (DMDD), it was not until the 2013 publication of the DSM-5 that DMDD became an official diagnosis. The conception of DMDD was largely due to increasing rates of paediatric bipolar disorder (PBD) diagnoses, which significantly impacted treatment for these youth. The core symptoms of DMDD include persistent irritability and recurrent outbursts; the absence of a previous diagnostic category for youth experiencing these symptoms may have led to the over diagnosis of PBD. Due to the chronicity of symptoms, these youth are impaired in multiple areas of functioning. This article will present background information about DMDD, discuss clinical assessment strategies including scales for measuring irritability and aggression, and review pharmacologic and psychosocial treatments for youth with DMDD and clinical phenotypes similar to DMDD.
```

### Paper 43/44 — `P-2693F5366F`
- **paper_id:** `P-2693F5366F`
- **Title:** Trends in diagnosis of bipolar and disruptive mood dysregulation disorders in children and youth
- **Authors:** Le J, Feygin Y, Creel L, Lohr WD et al. (2020) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Rates of pediatric bipolar disorders have increased and some are concerned about diagnostic accuracy. Disruptive mood dysregulation disorder (DMDD) was added to the DSM-5 in 2013. The purpose of this study was to assess diagnostic trends of bipolar disorders and DMDD and to identify predictors of receiving the DMDD diagnosis since implementation of DSM-5. Method Kentucky Medicaid claims from 2012-2017 for children under 18 years (N = 814,919; 2012 n = 473,389; 2013 n = 470,918; 2014 n = 499,094; 2015 n = 517,199; 2016 n = 529,048; 2017 n = 535,814) were used. Logistic regression was used to identify predictors of a diagnosis of DMDD in 2015-2017 for a sub-sample (n = 5,071). Results The use of DMDD rose after 2013 and mood disorder NOS decreased steadily through 2017. This decrease was seen when there was a diagnosis of bipolar and oppositional defiant disorder (ODD) combined with mood disorder NOS. A diagnosis of only mood disorder NOS in 2012 did not predict DMDD in 2015-2017, but the same diagnosis in 2013 was predictive (OR 2.14, p = 0.049). The reverse is true for a diagnosis of only ADHD in 2013, which did not predict DMDD in later years, but its presence in 2012 was predictive (OR 1.36, p = 0.010). Conclusions DMDD increased after 2013, and this was associated with a diagnosis of mood disorder NOS, ADHD, as well as with bipolar disorders comorbid with ODD. Given the complexity of comorbid diagnoses, DMDD may be more accurate in classifying some children. Administrative claims data have limitations, which are discussed; and the data represent only children living in Kentucky.
```

### Paper 44/44 — `P-32608FB2E6`
- **paper_id:** `P-32608FB2E6`
- **Title:** Editorial: From Bipolar Disorder to Disruptive Mood Dysregulation Disorder: Challenges to Diagnostic and Treatment Specificity in Traumatized Youths
- **Authors:** Havens JF, Marr MC, Hirsch E (2022) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on DMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This valuable contribution by Findling et al. reports on trends in diagnostic patterns since the inclusion of disruptive mood dysregulation disorder (DMDD) in the DSM-5. As the authors note, the introduction of the DMDD diagnosis was designed to address the problematic over-diagnosis of bipolar disorder and the associated rise in antipsychotic and polypharmacy use in youths. 1 Using a large, national, electronic health record database (n = 14,157), this study showed a clear increase in the treated prevalence of DMDD from 2016 to 2018 (0.08-0.35%, p 1 This suggests that the introduction of DMDD did seem to achieve the aim of reducing the rates of bipolar diagnoses. In what is discouraging but not surprising news, the study demonstrates a troubling increase in the use of antipsychotics (58.9% DMDD vs 51.0% bipolar disorder) and polypharmacy in the DMDD cohort compared to the bipolar disorder cohort (45.0% DMDD vs 37.4% bipolar disorder). 1 .
```
