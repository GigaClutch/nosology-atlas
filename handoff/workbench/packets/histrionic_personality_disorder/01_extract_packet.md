# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`histrionic_personality_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/histrionic_personality_disorder/01_extractions.json`
- **Papers in Packet:** 28 (including 10 scouted landmarks) across 9 disciplines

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

# TARGET DIAGNOSIS: Histrionic Personality Disorder (`histrionic_personality_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `personality` | **Prevalence:** ~0.8–1.2% community
- **DSM-5-TR:** F60.4 | **ICD-11:** 6D10 (Trait-based) | **HiTOP:** Antagonistic Externalizing / Internalizing
- **Summary:** Pervasive emotionality and attention-seeking; historically descended from 'hysteria' and heavily critiqued for gendered diagnostic bias and poor discriminant validity.
- **Total Corpus Surveyed:** 59 works | **Core Packet:** 28 works across 9 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 7, core_primary: 20
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Clinical Psychology: 9, Cognitive Psychology & Science: 1, Epidemiology: 5, Genetics & Genomics: 1, History of Psychiatry: 2, Philosophy of Psychiatry: 4, Psychiatry & Clinical Medicine: 4, Public Health & Policy: 1

Write ONLY the valid JSON array to: `outputs/histrionic_personality_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/28 — `P-3A0D1A498D`
- **paper_id:** `P-3A0D1A498D`
- **Title:** Prevalence, Correlates, Disability, and Comorbidity of DSM-IV Narcissistic Personality Disorder: Results From the Wave 2 National Epidemiologic Survey on Alcohol and Related Conditions
- **Authors:** Frederick S. Stinson, Deborah A. Dawson, Rise B. Golstein, Patricia S. Chou et al. (2008) · **Venue:** The Journal of Clinical Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (narcissistic personality disorder) with secondary mention)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 544 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectivesTo present nationally representative findings on prevalence, sociodemographic correlates, disability, and comorbidity of narcissistic personality disorder (NPD) among men and women.MethodsFace-to-face interviews with 34,653 adults participating in the Wave 2 National Epidemiologic Survey on Alcohol and Related Conditions.ResultsPrevalence of lifetime NPD was 6.2%, with rates greater for men (7.7%) than women (4.8%). NPD was significantly more prevalent among Black men and women and Hispanic women, younger adults, and separated/divorced/widowed and never married adults. NPD was associated with mental disability among men but not women. High co-occurrence rates of substance use, mood, anxiety, and other personality disorders (PDs) were observed. With additional comorbidity controlled for, associations with bipolar I disorder, PTSD, and schizotypal and borderline PDs remained significant, but weakened, among men and women. Similar associations were observed between NPD and specific phobia, generalized anxiety disorder, and bipolar II disorder among women; and alcohol abuse, alcohol dependence, drug dependence, and histrionic and obsessive-compulsive PDs among men. Dysthymia was significantly and negatively associated with NPD.ConclusionsNPD is a prevalent PD in the general U.S. population and is associated with considerable disability among men, whose rates exceed those of women. NPD may not be as stable as previously recognized or described in the DSM-IV. The results highlight the need for further research from numerous perspectives to identify the unique and common genetic and environmental factors underlying the disorder-specific associations with NPD observed in this study.

INTRODUCTION:
Narcissistic personality disorder (NPD) is characterized by a pervasive pattern of grandiosity, need for admiration, interpersonal exploitiveness, and lack of empathy, beginning in early adulthood and manifest in a variety of contexts.1 Among the 10 personality disorders (PDs) defined in the Diagnostic and Statistical Manual of Mental Disorders – Fourth Edition (DSM-IV), NPD has received the least empirical attention.2,3 NPD also appears to differ from other DSM-IV PDs with respect to comorbidity. The majority of clinical studies conducted between 1985 and 19944,5 and since that time6–15 have not found significant associations of NPD with most mood and anxiety disorders with the possible exception of bipolar disorder. Evidence linking NPD with substance use disorders, though strong in earlier clinical work,4 remains mixed when more recent clinical studies are considered.16,17 By contrast, NPD has consistently been shown to be associated with histrionic, antisocial, obsessive-compulsive, and schizotypal PDs,18–21 with mixed evidence for a relationship with borderline PD.20–24Relative to clinical work on NPD, very little is known about the correlates, disability, and comorbidity of NPD in general population samples. Although prevalence estimates of NPD are available from several early community surveys,25–35 these surveys were geographically restricted to states and usually to cities, in addition to being limited by small sample sizes (n=133–779). Others36–38 selected subsamples of individuals from larger general population samples based on responses to PD screening instruments or psychopathology in general, further limiting the sample size and precision of prevalence estimates. Only one large epidemiologic survey (n=2,053),39 conducted in Oslo, Norway, yielded information on basic sociodemographic factors. No prior epidemiologic work has examined disability among individuals with NPD or assessed comorbidity of NPD with other Axis I and II disorders.The objective of the present study was to address this gap in the PD literature by presenting current, comprehensive, and detailed information on DSM-IV NPD using data from a large epidemiologic survey of the United States, the Wave 2 National Epidemiologic Survey on Alcohol and Related Conditions (NESARC).40 The Wave 2 NESARC covered DSM-IV alcohol and specific drug use disorders, and mood and anxiety disorders assessed in the 2001–2002 Wave 1 NESARC,41,42 in addition to NP
```

### Paper 2/28 — `P-8B29958177`
- **paper_id:** `P-8B29958177`
- **Title:** Co-occurrence of 12-Month Alcohol and Drug Use Disorders and PersonalityDisorders in the United States: Results From the National Epidemiologic Survey on Alcohol and RelatedConditions
- **Authors:** Bridget F. Grant, Frederick S. Stinson, Deborah A. Dawson, S. Patricia Chou et al. (2004) · **Venue:** Archives of General Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `epidemiological_cohort` | **Citations:** 765 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Very little information is available on the co-occurrence of different personality disorders (PDs) and alcohol and drug use disorders in the US population. OBJECTIVE: To present national data on sex differences in the co-occurrence of Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition (DSM-IV) alcohol and drug use disorders and 7 of the 10 DSM-IV PDs. DESIGN: Face-to-face interviews conducted in the 2001-2002 National Epidemiologic Survey on Alcohol and Related Conditions (N = 43 093). SETTING: The United States and the District of Columbia, including Alaska and Hawaii. PARTICIPANTS: Household and group-quarters residents, aged 18 years and older. RESULTS: Among individuals with a current alcohol use disorder, 28.6% (95% confidence interval [CI], 26.7-30.6) had at least 1 PD, whereas 47.7% (95% CI, 43.9-51.6) of those with a current drug use disorder had at least 1 PD. Further, 16.4% (95% CI, 15.1-17.6) of individuals with at least 1 PD had a current alcohol use disorder and 6.5% (95% CI, 5.7-7.3) had a current drug use disorder. Associations between PDs and alcohol and drug use disorders were overwhelmingly positive and significant (P <.05). Overall, alcohol use disorders were most strongly related to antisocial (odds ratio [OR], 4.8; 95% CI, 4.1-5.6), histrionic (OR, 4.7; 95% CI, 3.8-5.8), and dependent (OR, 3.0; 95% CI, 1.9-4.8) PDs. Drug use disorders also were more highly associated with antisocial (OR, 11.8; 95% CI, 9.7-14.3), histrionic (OR, 8.0; 95% CI, 6.0-10.7), and dependent (OR, 11.6; 95% CI, 7.1-19.1) PDs. Associations between obsessive-compulsive, histrionic, schizoid, and antisocial PDs and specific alcohol and drug use disorders were significantly stronger (P <.04) among women than men, whereas the association between dependent PD and drug dependence was significantly greater (P <.04) among men than women. CONCLUSIONS: The co-occurrence of PDs with alcohol and drug use disorders is pervasive in the US population. Results highlight the need for further research on the underlying structure of these disorders and the treatment implications of these disorders when comorbid.
```

### Paper 3/28 — `P-ADDEB4ABB9`
- **paper_id:** `P-ADDEB4ABB9`
- **Title:** Historical roots of histrionic personality disorder
- **Authors:** Filipa Novais, Andreia Araújo, Paula Godinho (2015) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Histrionic PD (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `historical` | **Citations:** 8 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Histrionic Personality Disorder is one of the most ambiguous diagnostic categories in psychiatry. Hysteria is a classical term that includes a wide variety of psychopathological states. Ancient Egyptians and Greeks blamed a displaced womb, for many women’s afflictions. Several researchers from the 18th and 19th centuries studied this theme, namely, Charcot who defined hysteria as a “neurosis” with an organic basis and Sigmund Freud who redefined “neurosis” as a re-experience of past psychological trauma. Histrionic personality disorder (HPD) made its first official appearance in the Diagnostic and Statistical Manual of Mental Disorders II (DSM-II) and since the DSM-III, HPD is the only disorder that kept the term derived from the old concept of hysteria. The subject of hysteria has reflected positions about health, religion and relationships between the sexes in the last 4000 years, and the discussion is likely to continue.

INTRODUCTION:
Histrionic personality disorder (HPD) is the only modern category in diagnostic classifications that conserved a derivative of the old concept Hysteria (Sulz, 2010). Several psychiatric disorders derived from the original term hysteria such as the conversion disorder, the somatization disorder, somatoform disorders, phobic anxiety, the term mass hysteria, and finally the HPD. Although different authors extensively studied this theme across time, the authors will focus on HPD.The word hysteria derived from the Greek term “hystera,” meaning the womb or uterus. It has been used since ancient times and appears in texts of the Egyptians, Greeks, and Romans. Since then, the meanings of hysteria have mirrored the preoccupations of the societies at each time.In the old Rome, the word “Histrione” was already used to define the actors that represented coarse farces representing those who are false and theatrical (Zimmerman, 1999).

FROM EGYPTIANS TO HIPPOCRATES:
The oldest record is an Egyptian medical papyrus dating from around 1990 BC, the Kahun Papyrus, which is the first known medical gynecological text. Plato (429 ± 347 BC) described this phenomenon as “The animal within them is desirous of procreating children, and when remaining unfruitful…gets discontented and angry, and wandering in every direction through the body…drives them to extremity, causing all varieties of disease…” (Illis, 2002). Many women’s afflictions, including choking, mutism, and paralysis were attributed to a condition called the “wandering womb” or “the wicked womb.” It was Hippocrates (460 ± 377 BC) who first introduced the term “Hysteria” and described it as the consequence of a dry womb rising toward the throat searching for humidity, thereby impeding breathing. The neurotoxic effects of the “frustrated uterus” would affect widows and virgins (Bogousslavsky, 2011). Galen (AD 129 ± 216 BC) instead blamed the blocked menstrual flow and sexual abstinence. One of his most striking views was that men could also suffer hysterical symptoms caused by retained sperm. His ideas contributed to initiate a debate, which had run for centuries, over whether men could or not have hysteria. Galen’s views persisted among the medical practitioners of Christian post-Roman Britain (Edwards, 2009).

FROM MIDDLE AGES TO THE 18TH CENTURY:
During Middle Ages, as the attitude toward sickness changed from naturalistic to demonotheologic, with Augustine of Hippo (354–430 AC) and other theologians, hysteria came to be seen as a manifestation of demonic possession. Convulsions and the so-called “suffocations of the matrix” were considered as an expression of sexual pleasure and, therefore, sin. Devil could enter women’s body to possess them and the hysterical become the witch, persecuted by the Catholic Church and many of those were killed by the inquisition (Roudinesco and Plon, 2000).With the renewed interest on empiricism and science during Renaissance, old Greek concepts of hysteria were recuperated. Similar therapies to those prescribed in ancient Greek civilizations, such as genital stimulation by horse riding, dancing and, in particular, marriage and sexual intercourse were still prescribed for such condition (Edwards, 2009).Severa
```

### Paper 4/28 — `P-0BBBA6A7B1`
- **paper_id:** `P-0BBBA6A7B1`
- **Title:** Histrionic personality disorder: Definition, clinical profiles, differential diagnosis and therapeutic framework
- **Authors:** Perrotta Giulio (2021) · **Venue:** Archives of Community Medicine and Public Health
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Histrionic PD (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Starting from the general concept of “histrionic personality”, the present work focuses on the essential aspects of personality disorder that defi ne the clinical and diagnostic contexts, laying the foundations for a correct differential diagnosis, without neglecting the neural characteristics developed by the scientific community. The discussion ends with the best suggested therapeutic approaches.
```

### Paper 5/28 — `P-7192BC556F`
- **paper_id:** `P-7192BC556F`
- **Title:** The Validity of DSM-III Borderline Personality Disorder: A Phenomenologic, Family History, Treatment Response, and Long-term Follow-up Study
- **Authors:** Harrison Graham Pope, J M Jonas, James I. Hudson, B M Cohen et al. (1983) · **Venue:** Archives of General Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (borderline personality disorder) with secondary mention)
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 517 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
To test the validity of the DSM-III diagnosis of borderline personality disorder (BPD), we examined the phenomenology, family history, treatment response, and four-to-seven-year long-term outcome of a cohort of 33 patients meeting DSM-III criteria for BPD. We found that (1) BPD could be distinguished readily from DSM-III schizophrenia; (2) BPD did not appear to represent "borderline affective disorder," although many patients displayed BPD and major affective disorder concomitantly; and (3) BPD could not be distinguished on any of the indices from histrionic and antisocial personality disorders.
```

### Paper 6/28 — `P-101F4EFAED`
- **paper_id:** `P-101F4EFAED`
- **Title:** Prevalence, Correlates, and Disability of Personality Disorders in the United States: Results From the National Epidemiologic Survey on Alcohol and Related Conditions
- **Authors:** Bridget F. Grant, Deborah S. Hasin, Frederick S. Stinson, Deborah A. Dawson et al. (2004) · **Venue:** The Journal of Clinical Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 862 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVE: To present nationally representative data on the prevalence, sociodemographic correlates, and disability of 7 of the 10 DSM-IV personality disorders. METHOD: The data were derived from the 2001-2002 National Epidemiologic Survey on Alcohol and Related Conditions (N = 43,093). Diagnoses were made using the Alcohol Use Disorder and Associated Disabilities Interview Schedule-DSM-IV Version, and associations between personality disorders and sociodemographic correlates were determined. The relationship between personality disorders and 3 emotional disability scores (Short-Form 12, version 2) was also examined. RESULTS: Overall, 14.79% of adult Americans (95% CI = 14.08 to 15.50), or 30.8 million, had at least 1 personality disorder. The most prevalent personality disorder in the general population was obsessive-compulsive personality disorder, 7.88% (95% CI = 7.43 to 8.33), followed by paranoid personality disorder 4.41% (95% CI = 4.12 to 4.70), antisocial personality disorder 3.63% (95% CI = 3.34 to 3.92), schizoid personality disorder 3.13% (95% CI = 2.89 to 3.37), avoidant personality disorder 2.36% (95% CI = 2.14 to 2.58), histrionic personality disorder 1.84% (95% CI = 1.66 to 2.02), and dependent personality disorder 0.49% (95% CI = 0.40 to 0.58). The risk of avoidant, dependent, and paranoid personality disorders was significantly greater among women than men (p <.05); the risk of antisocial personality disorder was greater among men compared with women (p <.05); and no sex differences were observed in the risk of obsessive-compulsive, schizoid, or histrionic personality disorders. In general, risk factors for personality disorders included being Native American or black, being a young adult, having low socioeconomic status, and being divorced, separated, widowed, or never married. Avoidant, dependent, schizoid, paranoid, and antisocial personality disorders (p <.02 to p <.0001) were each statistically significant predictors of disability. Obsessive-compulsive personality disorder was inconsistently related to disability. In contrast, disability was not significantly different among individuals with histrionic personality disorder compared with those without the disorder. CONCLUSION: Personality disorders are prevalent in the general population and are generally highly associated with disability. This study highlights the need to develop more effective and targeted prevention and intervention initiatives for personality disorders.
```

### Paper 7/28 — `P-F2B96408A4`
- **paper_id:** `P-F2B96408A4`
- **Title:** Sexual Coercion by Women: The Influence of Pornography and Narcissistic and Histrionic Personality Disorder Traits
- **Authors:** Abigail Hughes, Gayle Brewer, Roxanne Khan (2020) · **Venue:** Archives of sexual behavior
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Largely overlooked in the literature, this study investigated factors influencing women’s use of sexual coercion. Specifically, pornography use and personality disorder traits linked with poor impulse control, emotional regulation, and superior sense of sexual desirability were considered. Women (N = 142) aged 16–53 years (M = 24.23, SD = 7.06) were recruited from community and student populations. Participants completed the Narcissistic and Histrionic subscales of the Personality Diagnostic Questionnaire-4, in addition to the Cyber-Pornography Use Inventory to explore the influence of their pornography use (interest, efforts to engage with pornography, and compulsivity) on their use of sexual coercion. This was measured using four subscales of the Postrefusal Sexual Persistence Scale: nonverbal sexual arousal, emotional manipulation and deception, exploitation of the intoxicated, and use of physical force or threats. Multiple regression analyses revealed that pornography use, narcissistic traits, and histrionic traits significantly predicted the use of nonverbal sexual arousal, emotional manipulation and deception, and exploitation of the intoxicated. Effort to engage with pornography was a significant individual predictor of nonverbal sexual arousal and emotional manipulation and deception, while histrionic traits were a significant individual predictor of exploitation of the intoxicated. Findings were discussed in relation to existing sexual coercion literature and potential future research.

INTRODUCTION:
Sexual aggression research has historically focused on male perpetration and female victimization. This approach most likely reflects the global pervasiveness of men’s sexual violence and perceptions of women as sexually passive (Denov, 2017; Krahé & Berger, 2013). However, females also sexually aggress against unwilling partners (Erulkar, 2004; Hines, 2007) and researchers have increasingly acknowledged nuances in how this might be expressed (e.g., by harassment, abuse, and coercion) (Grayston & De Luca, 1999; Ménard, Hall, Phung, Ghebrial, & Martin, 2003). Despite this, and the negative physical and psychological consequences experienced by male victims (Visser, Smith, Rissel, Richters, & Grulich, 2003), a dominant gendered perspective has resulted in a relative paucity of information on factors that may explain female sexual aggression (Campbell & Kohut, 2017; Denov, 2017). This area is worthy of investigation as pathways to sexual aggression differ for men and women (Krahé & Berger, 2017), and factors associated with sexual coercion by men may not be generalizable to female perpetrators. Indeed, Schatzel-Murphy, Harris, Knight, and Milburn (2009) found that while men and women’s sexually coercive behavior may be similar, factors symptomatic of its use might be different, with sexual compulsivity (i.e., difficulty controlling sexual urges) shown to be a dynamic influence for females. Our study, therefore, aimed to investigate factors associated with sexual compulsivity in women that might explain their use of sexually coercive behavior. Specifically, the influence of three elements of pornography use (interest, efforts to engage with pornography, and compulsivity) and narcissistic and histrionic personality traits was explored due to associations in the literature with coercive sexual tactics to obtain intimate relations.Sexual coercion lies on the sexual aggression continuum and is defined as “the act of using pressure, alcohol or drugs, or force to have sexual contact with someone against his or her will” (Struckman-Johnson, Struckman-Johnson, & Anderson, 2003, p.76). Sexual coercion may include a range of behaviors that can be separated into four categories of increasing exploitation: (1) sexual arousal (e.g., persistent kissing and touching), (2) emotional manipulation (e.g., blackmail, questioning, or using authority), (3) alcohol and drug intoxication (e.g., purposefully getting a person drunk or taking advantage while intoxicated), and (4) physical force or threats (e.g., using physical harm). As a large body of research has established that men are more likely than women to perpetrate sexual coerc
```

### Paper 8/28 — `P-5137B14100`
- **paper_id:** `P-5137B14100`
- **Title:** Se-duction is not sex-duction: Desexualizing and de-feminizing hysteria
- **Authors:** Milena Mancini, Martina Scudiero, Silvio Mignogna, Valentina Urso et al. (2022) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (hysteria) with secondary mention)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 4 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The psychopathological analysis of hysteria is a victim of narrow conceptualizations. Among these is the inscription of hysteria in the feminine sphere, about body and sexuality, which incentivized conceptual reductionism. Hysteria has been mainly considered a gendered pathology, almost exclusively female, and it has been associated with cultural and/or religious features over time rather than treated as a psychopathological world. Further, hysteria has been dominated by conceptual inaccuracies and indecision, not only in terms of clinical features but also in terms of its definition. For this reason, it seems necessary to “undress” hysteria from this feminization, sexualization, and corporealization with which it has been abundantly clothed over the years. “Undressing” hysteria will make possible a reconfiguring and deconstructing of the explanatory-causal model of Charcot and Freud. However, if we take out this cultural heritage, the stigma accompanying this diagnosis, and the weight of the enormous historical tradition that hysteria carries, the world of hysteria continues to constitute a domain full of complexity and nosographic challenges. Hysteria has been considered a sum of psychological behaviors and states illustrated by drama, mystery, or falsity. The difficulty in understanding the multiple somatic manifestations which characterize this clinical condition created several controversies and much confusion. In the current nosography, the personological component of hysteria has been separated from its symptomatic manifestation, in the Histrionic Personality Disorder and Conversion Disorder categories, respectively. This segmentation by descriptive nosography does contribute to a unitary understanding of the phenomenon and, consequently, of daily clinical practice. Clinical complexity can be grasped and deciphered only if the symptom is inscribed in the patient’s lifeworld and his/her subjective life history. Clinical practice is thus thought of in terms of a structural aggregation of a homogeneous set of phenomena, together constituting a specific way of being in the world. The starting point of this article is the evident modalities characterizing this life-world, taking care not to confuse the point of origin with the point of expression.

INTRODUCTION: A SHORT HISTORY OF HYSTERIA AS A GENDER DISORDER:
There is a clinical condition that throughout history has been responsible for much of the stigma associated with feminine corporeality and sexuality, known as “female hysteria” (Tasca et al., 2012; Ussher, 2013; Hooper et al., 2019; Gallic, 2021). Before its classification as a mental disorder, hysteria was considered a gender-specific physical disorder affecting individuals with a uterus. The first evidence of hysteria can be found in ancient Egyptian and Greek cultures. Hippocrates (459–376 BC), who first introduced the clinical use of the term “hysteria,” believed that the uterus (hysteron means “uterus” in ancient Greek) could migrate around the body, pressuring other internal organs and causing several diseases (Sigerist, 1951; Trimble and Reynolds, 2016). According to ancient physicians, sexual deprivation was frequently the cause of hysteria (Williams, 2022). Symptoms associated with hysteria included swollen abdomen, suffocating angina or dyspnea, dysphagia, cold extremities, tears/laughter oscitation, pandiculation, delirium, and irregular heart rate. The treatment of hysteria involved the repositioning of the uterus through various techniques.From the advent of Christianity until the Middle Ages, hysteria was associated with phenomena such as witchcraft and demonic possession. The mainstream view of those times conceived the woman as a physically and theologically inferior being, i.e., a “failed man,” an idea with its roots in the Aristotelian concept of male superiority. Thus, women were considered sinful and defective creatures (the Latin term foemina means “who has less faith”). From the 13th century onwards, many manifestations of mental illness were seen as the consequences of bonds with forces of evil. At that time, the gold-standard treatment to heal “hysterical” women was an exorcism.
```

### Paper 9/28 — `P-9ACA0F51E7`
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

### Paper 10/28 — `P-10090F954E`
- **paper_id:** `P-10090F954E`
- **Title:** Case Report: A possible association between significant dissociations after esketamine treatment and histrionic personality disorder
- **Authors:** Veronika Savica, Liene Sīle, Māris Taube (2025) · **Venue:** Frontiers in Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Histrionic PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Dissociation is a complex and transdiagnostic phenomenon defined as a disruption of, or discontinuity in, the normal, subjective integration of one or more aspects of psychological functioning. Dissociation has been identified as one of the most frequently occurring adverse effects associated with the use of esketamine nasal sprays. Individuals with high trait dissociation may be at a higher risk of experiencing an induced dissociative state and a significantly higher risk of experiencing severe induced dissociation. High esketamine-induced dissociation may act as a predictor of optimal therapeutic response, rather than solely an adverse effect. This case report describes an unusually intense and persistent dissociative reaction in a patient with histrionic personality disorder (HPD) undergoing esketamine therapy. The patient’s marked dissociation upon treatment initiation raises the possibility that certain personality traits characteristic of HPD may heighten vulnerability to esketamine-induced dissociation. By explicitly examining a potential link between HPD and dissociation severity, this case highlights the importance of identifying patient-level factors that may amplify dissociative responses. Such knowledge has practical clinical implications for risk stratification, patient education regarding expected side effects, ensuring increased attention during the procedure.

INTRODUCTION:
1IntroductionDissociation is a complex and transdiagnostic phenomenon defined as a “disruption of and/or discontinuity in the normal, subjective integration of one or more aspects of psychological functioning, including – but not limited to – memory, identity, consciousness, perception, and motor control” (1).In randomized controlled trials, dissociation was identified as one of the most frequently occurring adverse effects associated with the use of esketamine nasal sprays, and the severity of dissociation was found to be dose-dependent (2). While this adverse reaction is usually transient and resolves on its own without the need for medical intervention, it can cause discomfort for patients. Therefore, it is essential to educate patients about this potential side effect to ensure they are in a safe and calming environment that allows for the use of psychological interventions.Although dissociation has often been characterized as an adverse effect of esketamine, growing evidence indicates that it may also serve as a predictive variable of therapeutic response. Several studies have demonstrated that greater dissociative intensity during ketamine or esketamine administration is associated with more robust short-term antidepressant effects, suggesting that dissociation may reflect engagement of neural mechanisms critical to treatment efficacy (3). While large-scale trials have reported mixed results, the overall pattern of findings supports the view that treatment-emergent dissociation may function as a potential biomarker of clinical response.Recent multicenter and observational studies have shown that treatment-emergent behavioral and subjective responses to esketamine vary significantly across subgroups of patients. The paper by Martiadis V, et al. illustrates how individual traits and demographic factors can influence treatment-emergent emotional and behavioral responses, underscoring the broader principle that esketamine experiences are not uniform across patients (4). Similarly, prospective work focusing on psychological and cognitive dimensions, such as Olivola M, et al. suggests that individual differences in emotional–cognitive style may influence subjective states during treatment (5).Identifying factors that may be associated with the severity of dissociation when using esketamine is clinically important as it would help predict the intensity of this side effect, allow clinicians to prepare and monitor patients, reduce patient distress, and may also provide insight into treatment response, since dissociation has been suggested as a potential predictive variable of therapeutic efficacy.The clinical case described here highlights a possible link between the severity of dissociation and histrionic personality disorder.

C
```

### Paper 11/28 — `P-98FE70A116`
- **paper_id:** `P-98FE70A116`
- **Title:** Construction and Validation of the Identity Crisis and Histrionic Personality Disorder Scale for Young Adult Girls
- **Authors:** Rajeev Misra, Monika Agarwal, Divyanshi Singh, Akanksha Mishra et al. (2025) · **Venue:** Cureus
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background This study centers on the development and validation of a psychometric scale designed to assess identity crisis and histrionic personality disorder (HPD), addressing a significant gap in current diagnostic tools. Identity crises, often characterized by confusion about one's self-concept and societal roles, commonly emerge during adolescence and can lead to maladaptive behaviors. HPD, marked by attention-seeking and emotional dysregulation, shares notable overlaps with identity crises, particularly in disrupted self-concept and a heightened dependence on external validation. Methods A multiphase process guided the scale's development, including a comprehensive literature review, expert evaluations, and pilot testing. Initially, 38 items were generated based on core theoretical constructs of identity crisis and HPD. Following expert review, the scale was refined to 28 items and pilot-tested on a diverse sample of 275 participants aged 18-25. Results Exploratory factor analysis identified five core dimensions: identity instability, dramatic expression, excessive concern with physical appearance, impulsivity, and relational intimacy. Confirmatory factor analysis further supported the model's robustness, yielding strong fit indices (Comparative Fit Index = 0.918, Root Mean Square Error of Approximation = 0.045). Conclusions The scale demonstrated excellent internal consistency (Cronbach's α = 0.94) and strong construct validity. Its multidimensional framework holds substantial value for both clinicians and researchers in assessing identity-related disturbances and HPD traits. While developed for young adults, future research should explore its applicability across broader populations and cultural contexts. This tool effectively bridges theoretical understanding with practical application, offering a foundation for targeted interventions and advancing the study of identity and personality disorders.
```

### Paper 12/28 — `P-B1F4F65594`
- **paper_id:** `P-B1F4F65594`
- **Title:** Narcissistic and Histrionic Personality Disorders
- **Authors:** Sindes Dawood, Leila Z. Wu, Chloe F. Bliton, Aaron Lee Pincus (2020) · **Venue:** Cambridge University Press eBooks
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This chapter reviews Narcissistic and Histrionic Personality Disorders (NPD, HPD) from three current perspectives. The categorical approach is exemplified in the DSM-5 Section II chapter on personality disorders. The categorical/dimensional hybrid approach is characterized by the DSM-5 Section III Alternative Model for Personality Disorders. Finally, both personality disorders are also conceptualized by purely dimensional and multidimensional models (e.g., pathological narcissism, histrionism). Integrative, interdisciplinary research and theory on NPD and pathological narcissism is expanding rapidly, providing novel clinical insights into classification, etiology, maintenance, patient presentation, and treatment. The clinical science of narcissism is robust, and its future appears quite promising. In contrast, contemporary research and theory on HPD and histrionism is scant and declining. Some have called for its elimination as a diagnostic entity. If the current trend of waning empirical and clinical interest persists, it is unlikely that HPD will be retained in future revisions of the DSM and other personality disorder classification systems.
```

### Paper 13/28 — `P-ACED734815`
- **paper_id:** `P-ACED734815`
- **Title:** Persona Unveiled: Psychological Insights into Histrionic Personality Disorder
- **Authors:** Ashra Fathima A, Hritika Mishra (2024) · **Venue:** International Journal For Multidisciplinary Research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The complicated and sometimes misdiagnosed disorder known as Histrionic Personality Disorder (HPD) is marked by a constant need for acceptance, excessive emotional outbursts, and attention-seeking behaviour. This study tries to give a thorough introduction to HPD by looking at its prevalence, aetiology, and diagnostic standards. The paper investigates the interaction between genetic, environmental, and psychological factors that contribute to the development of HPD through a thorough analysis of the body of available literature. The study emphasises how HPD affects relationships with others and daily functioning while highlighting the difficulties in identifying and treating the illness because of its symptom overlap with other personality disorders. The paper assesses the effectiveness of contemporary treatment modalities, such as medication and psychotherapy, and examines them
```

### Paper 14/28 — `P-326509A96C`
- **paper_id:** `P-326509A96C`
- **Title:** Change processes in psychotherapy for patients presenting with histrionic personality disorder
- **Authors:** Anna Margarete Babl, Juan Martín Gómez Penedo, Thomas Berger, Noemi Schneider et al. (2022) · **Venue:** Clinical Psychology & Psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractObjectiveHistrionic personality disorder (HPD) with a lifetime prevalence rate of 1.8% is an under‐researched psychiatric diagnosis. The present study therefore aimed to investigate both the processes and outcomes of psychotherapy for HPD in a non‐controlled study.MethodsA total of 159 patients diagnosed with HPD were recruited and received clarification‐oriented psychotherapy. Sessions 15, 20, and 25 were video‐recorded and analysed using the Process‐Content‐Relationship Scale. Therapy outcome was assessed with symptom measures at intake and discharge. Hierarchical linear modelling was applied to estimate the changes in the psychotherapeutic outcome and associations with patient and therapist process developments.ResultsImprovements in relationship processes of patients and therapists were systematically related to outcome while only partial relationships were found on the levels of process and content.ConclusionThe present study represents the first systematic insight into core changes in patients with HPD undergoing psychotherapy.

INTRODUCTION:
1INTRODUCTIONPersonality disorders (PDs) are described as relationship or interactional disorders, and problematic interpersonal behaviour is agreed to be at the heart of these disorders (Clarkin, 2012; Livesley & Larstone, 2018). In the case of individuals with histrionic personality disorder (HPD), behaviour is characterized by self‐dramatization, suggestibility, and attention‐seeking (Dilling & Freyberger, 2014). Theatricality, shallowness, egocentricity, and being easily hurt are other descriptions of patients presenting HPD (Dilling & Freyberger, 2014). Furthermore, individuals belonging to that particular diagnostic group often show a tendency towards sexually provocative behaviour (Sorokowski et al., 2016). In the short run, patients with HPD may provoke attention from their interaction partners using the abovementioned disruptive behaviours. However, in the long run, this behaviour may lead to the withdrawal and ultimately relationship termination by the interaction partner. HPD patients may use border‐crossing behaviours also in the therapeutic relationship, for example, by presenting as particularly needy and asking their therapists for extraordinary treatment. This may have the function of (a) testing the stability of the relationship (see Gazzillo et al., 2019, 2021) and/or (b) deterring attention from the core content of therapeutic work (Sachse, 2020). The challenge posed on therapists in such situations is to satisfy the basic human need for recognition in their HPD patients without reinforcing the involved dysfunctional behaviour to obtain it.Depending on the source, prevalence rates of HPD vary between 0.6% (Winsper et al., 2019) and 1–3% (Bakkevig & Karterud, 2010) in the general population, and Hasin and Grant (2015) report a lifetime prevalence rate of 1.8%. Although there is an ongoing debate about the validity of the diagnosis (Blashfield et al., 2012), overall, patients with HPD‐consistent features show signs of heavy distress and the need for treatment: a higher rate of major depression, anxiety disorders, somatic disorders, and substance‐related addictions (Sachse et al., 2012). In a longitudinal study, histrionic symptoms during adolescence were also related to a higher risk of developing binge‐eating disorder and recurring purging behaviour during mid‐adult age (Johnson et al., 2006). Moreover, significant comorbidities with other personality disorders, mostly narcissistic, dependent, and borderline PDs, were found (Bakkevig & Karterud, 2010).To date and to our best knowledge, no studies investigating the effects of psychological treatments in HPD samples exist (Leichsenring et al., 2016). There are some case and single‐subject studies in which patients with HPD exhibited improvements after functional analytic therapy (Callaghan et al., 2003) as well as clarification‐oriented psychotherapy (COP; Sachse & Sachse & Sachse, 2016). Taking the current state of psychotherapy research on HPD into account, it is crucial not only to develop and evaluate effective treatments for HPD but also to better understand the underlying processes of chan
```

### Paper 15/28 — `P-04CD4F7E3B`
- **paper_id:** `P-04CD4F7E3B`
- **Title:** Overview on Histrionic Personality Disorder
- **Authors:** Mu Yang (2023) · **Venue:** Communications in Humanities Research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `genetics` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Histrionic Personality Disorder (HPD) is a mental disorder characterized by the excessive expression of emotions and attention-seeking behavior. This paper provides an overview of HPD, including its diagnostic criteria, prevalence, etiology, and treatment options. The Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition (DSM-5) criteria for diagnosing HPD are being talked about. The article also explores the etiology of HPD, including the role of genetic factors and environments, and analyzes the impact of early life experiences on the development of the disorder. Besides, the paper outlines various treatment options for HPD, including psychotherapy and medication management, and highlights the importance of early diagnosis and intervention in improving outcomes for individuals with this disorder. Finally, this paper also gives some suggestions on the field of HPD. Through this paper, people can gain a better understanding of histrionic personality disorder. Overall, this paper provides a comprehensive overview of HPD and its associated features, with the goal of increasing understanding and awareness of this often-misunderstood condition.
```

### Paper 16/28 — `P-B1BE225B2B`
- **paper_id:** `P-B1BE225B2B`
- **Title:** Gender Differences and Possible Improvement in Histrionic Personality Disorders
- **Authors:** Yufei Wang (2023) · **Venue:** Lecture Notes in Education Psychology and Public Media
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Histrionic personality disorder has been found to have potential gender differences in not only genetic level but also social expectation. Women have the familial link and more inheritance than men, which suggests the vulnerability of getting HPD because of gender. Females also exhibit HPD differently from men, with less aggressive behavior and more seductive actions. This has made clinicians misdiagnose men as having antisocial personality disorder simply because they seek attention differently. In this way, clinicians should identify the purpose of each patient when they report distress performances. Even though DSM does not account for sex-typed behavior written specifically, women do manifest those criteria more often normally in life. In addition, females and males also have different strategies to seek professional help. Thus, classification systems can focus on more sex-related written descriptions or provide examples of behaviors that different gender would have to diagnose HPD more accurately. Treatment can also target sex-typed solutions.
```

### Paper 17/28 — `P-9F6CAF8E5E`
- **paper_id:** `P-9F6CAF8E5E`
- **Title:** Histrionic Personality Disorder, A Comparative Study With Bipolar Disorder
- **Authors:** Zaid Ehtsham Khan, Vinayak Chauhan, Hemakshi Gulia, Chhavi Gupta et al. (2026) · **Venue:** IOSR Journal of Research & Method in Education (IOSRJRME)
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction: In the modern world, as we move forward; there are various types of advancements that have been taking place in all the different sectors, be it healthcare, research and development or the overall growth of the world. At the same time when there is much growth and success to find new revelations, there are also various types of conditions that sometimes go unnoticed or undiagnosed. Predominantly talking about[1] the neurodegenerative and the psychotic disorders. Histrionic personality disorder is the same one condition that hides the eye of most of us, yet going by the conditioning and symptoms, we can learn that it might be present In a lot of people around us and goes undiagnosed and untreated. Objective: Via this research paper, we will be looking at the extend of the psychotic disorders, predominantly the histrionic Personality disorder, what and how is it causes, what it can lead to and how can one actually prevent it. We will be going through various case studies of the patients around the world to analyse the symptoms and to predict who can and who can not have this disease. Because when we are talking about psychotic disorders, we can never be completely sure about the inference that we draw. The reason to write a review about this disease, is that the symptoms that the person presents with is very commonly present in our surroundings. Histrionic Personality disorder involves people that seek “attention” or in better words it involves people to seek an environment that is completely based on their mood and thoughts, its almost as the person wants others to focus only on them/ their problems even if the present conditions can be detrimental to others. This behaviour if persistent, can lead to various problems in households, friends, colleague and family. We will also be studying it with a comparison with the bipolar disorder, which majorly involves a person showing two personalities, at different times as a reaction to different people or things; in order to validate themselves or their feelings. This can sometimes be confused with histrionic Personality disorder, if we go to the depth of it. Hence, its much important to make a differential Diagnosis between the two and to learn what conditions and circumstances makes them prevalent and how can one understand it. Conclusion: For a better future, we must recognise the conditions that are flicking in our population so that we can work on it to improve the health system of the country. If ignored, these diseases can be fatal to the basic structure of the country and cause harm in many ways.
```

### Paper 18/28 — `P-90983FE66A`
- **paper_id:** `P-90983FE66A`
- **Title:** Was Queen Jezebel intelligent? Insight in individuals with histrionic personality disorder
- **Authors:** Małgorzata Starzomska (2023) · **Venue:** Kwartalnik Naukowy Fides et Ratio
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In this article, the author attempts to answer the question of whether it is possible to speak of insight in individuals with histrionic personality disorder. In principle, this question is rhetorical, since researchers, and not only psychoanalytic ones, have long had no doubt that the answer to this question is „no”. However, it is worth asking the question again and answering it in the context of a very specific group of women whose symptoms manifest themselves in places of religious worship. People associated with theology, especially clergymen, describe such people as functioning in the „spirit of Jezebel,” the amoral queen described in the Bible. The author of the article attempts to look at this phenomenon with the help of an imposing analogy of the characterization of Jezebel in women with histrionic personality disorder. Highlighting the danger that these individuals pose in places of worship in the area of respect for the sacrum, the author tries to explain the motivations for their actions. This allows us to look at them as individuals who hide inner despair under the mask of unconscious defenses, most often in the form of sexualizing even formal relationships.
```

### Paper 19/28 — `P-498413BC80`
- **paper_id:** `P-498413BC80`
- **Title:** Why the Histrionic Personality Disorder Should Not Be in the DSM: A New Taxonomic and Moral Analysis
- **Authors:** Gould, Carol Steinberg (2011) · **Venue:** IJFAB: International Journal of Feminist Approaches to Bioethics
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Uses Aristotelian notions of character to argue that HPD is a cultural disorder and not a personality disorder, resulting from attitudes toward traditionally feminine styles of interaction. Notes that HPD does not carry the negative ethical implications of the other Cluster B diagnoses.
```

### Paper 20/28 — `P-4680FEB9A6`
- **paper_id:** `P-4680FEB9A6`
- **Title:** Hysteria and women
- **Authors:** Chodoff P (1982) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (hysteria) with secondary mention)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 96 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Through the ages, hysteria has been considered to be a female disease. The author explores the historical record and concludes that the hysterical (histrionic) personality is a caricature of femininity. It develops under the influence of cultural forces, particularly male domination, and is not a natural attribute of women. He then inquires whether the concept of a distinct femininity is itself a stereotype or is based on inborn personality differences between the sexes. Citing current biological and ethological evidence, he favors the latter explanation. He suggests that the hypothesis of sex role distortion include not only the equation femininity-caricature-hysterical personality but also the cognate one, masculinity-caricature-"machoism."
```

### Paper 21/28 — `P-AB0804DAA3`
- **paper_id:** `P-AB0804DAA3`
- **Title:** The concept of hysteria as mirror of the relation between clinical and cultural psychology
- **Authors:** Guenther, Linus Paul Frederic (2024) · **Venue:** Culture & Psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (hysteria) with secondary mention)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Examines the change from an exclusively female diagnosis rooted in physiological theories to later terms such as histrionic personality disorder. Attributes the change to medical findings combined with political movements, especially feminism. Hysteria is the main subject and HPD its end point.
```

### Paper 22/28 — `P-35249043BC`
- **paper_id:** `P-35249043BC`
- **Title:** Sex bias in the diagnosis of histrionic and antisocial personality disorders
- **Authors:** Maureen R. Ford, Thomas A. Widiger (1989) · **Venue:** Journal of Consulting and Clinical Psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside antisocial personality disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 178 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Psychologists (N = 354) either diagnosed case histories or rated whether features met criteria, with the patient's sex given as male, female or unspecified. Sex bias was evident for the diagnoses but not for the individual criteria. This was a vignette study, not a treatment trial.
```

### Paper 23/28 — `P-1644A8EB9B`
- **paper_id:** `P-1644A8EB9B`
- **Title:** Histrionic personality disorder and antisocial personality disorder: sex-differentiated manifestations of psychopathy?
- **Authors:** Cale EM, Lilienfeld SO (2002) · **Venue:** Journal of personality disorders
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with antisocial personality disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 111 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Little is known about the etiology of histrionic personality disorder (HPD) or its relation to other personality disorders. In this study, we examined whether HPD is etiologically related to psychopathy and more specifically whether HPD and antisocial personality disorder (ASPD) are sex-typed alternative manifestations of psychopathy. In addition, based on Newman's (1987) response modulation hypothesis of psychopathy, we examined the associations between psychopathic, HPD, and ASPD features and performance on laboratory measures of passive avoidance errors and interference effects. Seventy-five live theater actors completed self-report questionnaires and two laboratory measures of response modulation, and peers completed questionnaires concerning the participants' personality disorder features. The results provided weak and inconsistent support for the hypotheses that HPD is a female-typed variant of psychopathy and that ASPD is a male-typed variant of psychopathy. Contrary to previous findings, scores on response modulation tasks were not significantly related to psychopathy, or to either HPD or ASPD. The limitations of this study and possibilities for future research in this area are outlined.
```

### Paper 24/28 — `P-D721BDFE7E`
- **paper_id:** `P-D721BDFE7E`
- **Title:** Psychopathy, Gender, and Gender Roles: Implications for Antisocial and Histrionic Personality Disorders
- **Authors:** Merle E. Hamburger, Scott Owen Lilienfeld, Matthew Hogben (1996) · **Venue:** Journal of Personality Disorders
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 155 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): In 180 undergraduates, structural equation modelling of self-reports supported the first two hypotheses, including that biological gender moderates whether psychopathy shows as antisocial or histrionic traits. The third hypothesis, moderation by gender roles, was not supported.
```

### Paper 25/28 — `P-4840F8CF6E`
- **paper_id:** `P-4840F8CF6E`
- **Title:** An epidemiological study of histrionic personality disorder
- **Authors:** Nestadt G, Romanoski AJ, Chahal R, Merchant A et al. (1990) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 92 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In conjunction with the Epidemiological Catchment Area (ECA) survey conducted in Baltimore, MD, a two-stage probability sample of community subjects was developed with a full psychiatric examination employing DSM-III criteria. This report details the observations on those subjects diagnosed with the DSM-III diagnosis Histrionic Personality Disorder. The results indicate that this condition can be diagnosed reliably and that it is a valid construct. It has a prevalence of 2.1% in a general population. Males and females are equally affected, suggesting that prior reports of an increased prevalence in females was an expression of ascertainment bias found in hospital-based studies. The diagnosis is associated with clear evidence of disturbance in the emotional, behavioural, and social realms. Individuals with this disorder tend to use health care facilities more frequently than others.
```

### Paper 26/28 — `P-926C72BE52`
- **paper_id:** `P-926C72BE52`
- **Title:** B - 85 Verbal Memory Predicts Histrionic Personality Disorder Characteristics
- **Authors:** Folk, Kaila, Arnburg, Angela, Jacquin, Kristine M. (2024) · **Venue:** Archives of Clinical Neuropsychology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): In 109 undergraduates, better immediate verbal memory was the only significant predictor of HPD characteristics; other attention and memory measures were not. This is a conference abstract with a non-clinical sample.
```

### Paper 27/28 — `P-586D3D33D3`
- **paper_id:** `P-586D3D33D3`
- **Title:** Psychotherapy for histrionic personality disorder
- **Authors:** Horowitz MJ (1997) · **Venue:** The Journal of psychotherapy practice and research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Histrionic PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The author uses a configurational analysis method for case formulation and to establish links between individualized formulation and treatment techniques. A prototype of formulation for the histrionic personality disorder is presented, using theories for formulation about states of mind, defensive control processes, and person schemas. A phase-oriented prototype of a treatment plan is linked to these levels of formulation. The result can provide a guideline for clinicians and a teaching document for trainees.
```

### Paper 28/28 — `P-54DAD0D761`
- **paper_id:** `P-54DAD0D761`
- **Title:** A time series evaluation of the treatment of histrionic personality disorder with cognitive analytic therapy
- **Authors:** Kellett S (2007) · **Venue:** Psychology and psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Histrionic PD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 41 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The central aim of this study was to assess the effectiveness of cognitive analytic therapy (CAT) with a patient presenting with Histrionic Personality Disorder (HPD). The methodology employed an A/B single case time-series experimental design, with additionally 6 months of continuous follow-up in the experimental measures. Five HPD experimental variables were collected on a daily basis, creating 357 days of continual data for analysis, across various phases of assessment baseline (A), treatment (B) and follow-up. The therapy contract was 24 sessions of CAT, with 4 additional follow-up sessions, spread over the 6-month's post-therapy period. Three out of the five HPD experimental variables (focus on physical appearance, emptiness and child inside) displayed statistically significant phase of treatment effects. Graphing of such data indicated that a 'sudden deterioration' occurred at the point of termination, with eventual recovery and maintenance of the progress made during the intervention. A battery of validated clinical measures were also completed at assessment, termination and final follow-up sessions; analysis of the general measures illustrated clinically significant change, indexing personality integration and reductions to depression. The study is discussed in terms of methodological and clinical limitations, the central importance of process issues and effective termi
```
