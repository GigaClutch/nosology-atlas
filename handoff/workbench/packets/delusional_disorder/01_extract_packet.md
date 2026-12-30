# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`delusional_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/delusional_disorder/01_extractions.json`
- **Papers in Packet:** 30 (including 17 scouted landmarks) across 15 disciplines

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

# TARGET DIAGNOSIS: Delusional Disorder (`delusional_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `psychotic` | **Prevalence:** ~0.18–0.2% lifetime
- **DSM-5-TR:** F22 | **ICD-11:** 6A24 | **HiTOP:** Thought Disorder
- **Summary:** Persistent non-bizarre or bizarre delusions with relatively preserved functioning; central case study in philosophy of mind on what separates delusions from irrational or subcultural beliefs.
- **Total Corpus Surveyed:** 64 works | **Core Packet:** 30 works across 15 disciplines
- **Relevance Mix:** comorbidity_interface: 7, core_primary: 23
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Bioethics & Mental Health Law: 2, Clinical Psychology: 2, Cognitive Psychology & Science: 1, Critical Psychiatry: 1, Epidemiology: 2, Genetics & Genomics: 2, History of Psychiatry: 1, Lived Experience & Mad Studies: 1, Neuroscience: 1, Phenomenology: 1, Philosophy of Psychiatry: 3, Psychiatry & Clinical Medicine: 7, Psychopharmacology: 2, Sociology: 3

Write ONLY the valid JSON array to: `outputs/delusional_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/30 — `P-0168E9BF95`
- **paper_id:** `P-0168E9BF95`
- **Title:** Differences between delusional disorder and schizophrenia: A mini narrative review
- **Authors:** Alexandre González-Rodríguez, Mary V. Seeman (2022) · **Venue:** World Journal of Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with schizophrenia)
- **Discipline Hint:** `epidemiology` | **Track:** `neurobiology_genetics` | **Design Hint:** `epidemiological_cohort` | **Citations:** 38 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Psychotic syndromes are divided into affective and non-affective forms. Even among the non-affective forms, substantial differences exist. The aim of this relatively brief review is to synthesize what is known about the differences between two non-affective psychoses, schizophrenia and delusional disorder (DD), with respect to clinical, epidemiological, sociodemographic, and treatment response characteristics. A PubMed literature search revealed the following: in schizophrenia, hallucinations, negative symptoms and cognitive symptoms are prominent. They are rare in DD. Compared to schizophrenia patients, individuals with DD maintain relatively good function, and their delusions are believable; many are beliefs that are widely held in the general population. Treatments are generally similar in these two forms of psychosis, with the exception that antidepressants are used more frequently in DD and, for acute treatment, effective antipsychotic doses are lower in DD than in schizophrenia. It is with the hope that the contrasts between these two conditions will aid in the provision of safe and effective treatment for both that this review has been conducted.

INTRODUCTION:
Schizophrenia and delusional disorder (DD) are both non-affective psychoses and symptoms overlap in many ways. Both conditions are characterized by the presence of delusions although, in schizophrenia, hallucinations, cognitive deficits, and features such as thought disorder, apathy, and social isolation are as much in evidence as are delusions. In both disorders, delusions are usually centered around themes of persecution, but grandiosity, morbid jealousy, erotomania, and delusionally interpreted somatic sensations are also very common[1] (Table 1). According to the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition (DSM-5), delusions, in whatever psychotic illness they are found, are defined as fixed beliefs that are not easily amenable to correction, despite proof to the contrary.Table 1Subtypes of delusional disorder in Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition[1] Subtypes of delusional content Persecutory typeA preoccupation with the belief that one is being persecuted or conspired against Somatic typeA conviction that one’s body is defective or infested or malformedJealous typeA conviction that one’s lover is unfaithful Grandiose typeA belief that one is somehow superior to othersErotomanic typeA false belief that one has aroused the passionate love of someone importantMixed typeFalse beliefs that combine the above themesUnspecified typeA vagueness in the expression of one’s beliefs that does not permit sub-classificationAlthough Table 1 represents the current sub-classification of DD, several investigators have attempted to introduce different groupings within this diagnostic category. Wustmann and collaborators[2] classified DD patients into three groups: erotocentric (erotomanic delusions and delusions of jealousy), somatocentric (delusions of health threat and somatic delusions) and securocentric (persecutory, querulous, litigious delusions, and delusions of reference). Some patients present with two or more different types of delusion over time. In the schizophrenia literature, although some contemporary writers still refer to paranoid schizophrenia as a subtype, sub-grouping according to delusional content is largely obsolete.The aim of this brief narrative review is to search the existing psychiatric literature in order to address the following questions: (1) Do epidemiological data differentiate DD from schizophrenia? (2) Do clinical features or psychiatric comorbidities differ in DD and schizophrenia? And (3) Are there data that show differences between DD and schizophrenia with respect to response to treatment, both pharmacological and psychosocial?

THEORETICAL SPECULATIONS ON THE ORIGIN OF DELUSIONS:
How delusions take root and grow in a human mind is a much-debated topic, which, it is agreed, results from the interaction of biological, psychological and environmental factors.Theorists believe that delusions arise from chance exposure to an event that feels special, out of the ordinary[3
```

### Paper 2/30 — `P-6B0FDDBFBD`
- **paper_id:** `P-6B0FDDBFBD`
- **Title:** Association of Schizophrenia Spectrum Disorders and Violence Perpetration in Adults and Adolescents From 15 Countries: A Systematic Review and Meta-analysis
- **Authors:** Daniel Whiting, Gautam Gulati, John Richard Geddes, Seena Fazel (2021) · **Venue:** JAMA Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (schizophrenia) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `meta_analysis` | **Citations:** 281 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance: Violence perpetration outcomes in individuals with schizophrenia spectrum disorders contribute to morbidity and mortality at a population level, disrupt care, and lead to stigma. Objective: To conduct a systematic review and meta-analysis of the risk of perpetrating interpersonal violence in individuals with schizophrenia spectrum disorders compared with general population control individuals. Data Sources: Multiple databases were searched for studies in any language from January 1970 to March 2021 using the terms violen* or homicid* and psychosis or psychoses or psychotic or schizophren* or schizoaffective or delusional and terms for mental disorders. Bibliographies of included articles were hand searched. Study Selection: The study included case-control and cohort studies that allowed risks of interpersonal violence perpetration and/or violent criminality in individuals with schizophrenia spectrum disorders to be compared with a general population group without these disorders. Data Extraction and Synthesis: The study followed the Preferred Reporting Items for Systematic Reviews and Meta-Analysis (PRISMA) guidelines and the Meta-analyses of Observational Studies in Epidemiology (MOOSE) proposal. Two reviewers extracted data. Quality was assessed using the Newcastle-Ottawa Quality Assessment Scale. Data were pooled using a random-effects model. Main Outcomes and Measures: The main outcome was violence to others obtained either through official records, self-report and/or collateral-report, or medical file review and included any physical assault, robbery, sexual offenses, illegal threats or intimidation, and arson. Results: The meta-analysis included 24 studies of violence perpetration outcomes in 15 countries over 4 decades (N = 51 309 individuals with schizophrenia spectrum disorders; reported mean age of 21 to 54 years at follow-up; of those studies that reported outcomes separately by sex, there were 19 976 male individuals and 14 275 female individuals). There was an increase in risk of violence perpetration in men with schizophrenia and other psychoses (pooled odds ratio [OR], 4.5; 95% CI, 3.6-5.6) with substantial heterogeneity (I2 = 85%; 95% CI, 77-91). The risk was also elevated in women (pooled OR, 10.2; 95% CI, 7.1-14.6), with substantial heterogeneity (I2 = 66%; 95% CI, 31-83). Odds of perpetrating sexual offenses (OR, 5.1; 95% CI, 3.8-6.8) and homicide (OR, 17.7; 95% CI, 13.9-22.6) were also investigated. Three studies found increased relative risks of arson but data were not pooled for this analysis owing to heterogeneity of outcomes. Absolute risks of violence perpetration in register-based studies were less than 1 in 20 in women with schizophrenia spectrum disorders and less than 1 in 4 in men over a 35-year period. Conclusions and Relevance: This systematic review and meta-analysis found that the risk of perpetrating violent outcomes was increased in individuals with schizophrenia spectrum disorders compared with community control individuals, which has been confirmed in new population-based longitudinal studies and sibling comparison designs.
```

### Paper 3/30 — `P-F7F902C49F`
- **paper_id:** `P-F7F902C49F`
- **Title:** Lifetime Prevalence of Psychotic and Bipolar I Disorders in a General Population
- **Authors:** Jonna Perälä, Jaana Suvisaari, Samuli I. Saarni, Kimmo I. Kuoppasalmi et al. (2007) · **Venue:** Archives of General Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (bipolar i disorder) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 2042 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
CONTEXT: Recent general population surveys of psychotic disorders have found low lifetime prevalences. However, this may be owing to methodological problems. Few studies have reported the prevalences of all specific psychotic disorders. OBJECTIVE: To provide reliable estimates of the lifetime prevalences of specific psychotic disorders. DESIGN: General population survey. SETTING AND PARTICIPANTS: A nationally representative sample of 8028 persons 30 years or older was screened for psychotic and bipolar I disorders using the Composite International Diagnostic Interview, self-reported diagnoses, medical examination, and national registers. Those selected by the screens were then re-interviewed with the Structured Clinical Interview for DSM-IV. Best-estimate DSM-IV diagnoses were formed by combining the interview and case note data. Register diagnoses were used to estimate the effect of the nonresponders. MAIN OUTCOME MEASURES: Diagnosis of any psychotic or bipolar I disorder according to the DSM-IV criteria. RESULTS: The lifetime prevalence of all psychotic disorders was 3.06% and rose to 3.48% when register diagnoses of the nonresponder group were included. Lifetime prevalences were as follows: 0.87% for schizophrenia, 0.32% for schizoaffective disorder, 0.07% for schizophreniform disorder, 0.18% for delusional disorder, 0.24% for bipolar I disorder, 0.35% for major depressive disorder with psychotic features, 0.42% for substance-induced psychotic disorders, and 0.21% for psychotic disorders due to a general medical condition. The National Hospital Discharge Register was the most reliable of the screens (kappa = 0.80). Case notes supplementing the interviews were essential for specific diagnoses of psychotic disorders. CONCLUSIONS: Multiple sources of information are essential for accurate estimation of lifetime prevalences of psychotic disorders. The use of comprehensive methods reveals that their lifetime prevalence exceeds 3%.
```

### Paper 4/30 — `P-ECDC7084E9`
- **paper_id:** `P-ECDC7084E9`
- **Title:** Induced delusional disorder: A case series
- **Authors:** B Shailaja, Nishtha Gupta, Supriya Davis, Sana Dhamija et al. (2021) · **Venue:** Industrial Psychiatry Journal
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 7 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Phenomenon of induced delusional disorder has a relatively long, controversial history of conceptualization. It is a rare entity and goes undiagnosed mostly as only the primary partner is brought to clinical attention. We present a case series of induced delusional disorder with different presentations. For effective management, understanding the dynamics of relationship shared by the partners and addressing the biopsychosocial factors are crucial. Failure to adhere to treatment poses additional challenge in these cases.

CASE REPORT:
Case 1They used to be a family of six, comprising parents and four children. Three daughters got married and moved out. Son died in a road traffic accident, following which the father decided to lead a spiritual life and left the house. To be of some help and support to mother who was living alone, two married daughters moved to the same neighborhood. Mother and daughters shared a close bond.MotherA 62-year-old woman, illiterate, homemaker, living alone, hailing from low socioeconomic class was apparently alright 5 months back until she believed that her body is malodorous. She reported that it all started with the return of her husband after 10 years of separation. When he returned, he had multiple infected wounds on his body oozing pus and blood. He would stench. Though with medication and regular dressings, his wounds healed within 1½–2 months, and bad odor from his body persisted. Initially, whatever household articles he touched/used would smell. However, as the days passed, everything in the house started to stink. When their daughters learned about it, they enquired their father if he is hiding any illness that he is suffering, which led to a heated argument. Following which, the father again left the house. She added that malodor did not fade away with him leaving but persisted despite cleaning of the house and washing all the household articles several times. She was convinced that her husband had already transmitted his disease of foul body odor to her. She firmly believed that her body is emitting a pungent odor of pus and blood mixed discharge like how her husband's wounds would. Whatever household object she touched or used would stink; moreover, house as a whole would always stink. It would neither fade away with bathing/repeated cleaning nor get neutralized with strong fresh/pleasant odors of fragrance/bleach/soaps/detergents. She had consulted multiple physicians and dermatologists; however, no treatment helped. Her second and third daughters residing in the same neighborhood who visit her often could not pick the smell initially but eventually could smell. When her first daughter residing in Tamil Nadu visited her for 3 weeks, she initially negated but while leaving admitted to have smelled bad odor.Daughter 1A 37-year-old homemaker was residing in the same neighborhood. Seeing the mother in distress, she requested her mother to stay with her. She provided her mother with new cloths and good-quality personal hygiene products and sought treatment for the malodor from different physicians/dermatologists. None of it helped. By the end of 2 weeks, the household objects her mother used started to stink. By the end of 1 month, she noted the malodor from her body. She believed to have contracted the disease of body malodor from her mother and was quite distressed. She was concerned that it may spread to her children so requested her mother to go back to her own residence.Daughter 2A 34-year-old homemaker was living in the same neighborhood with her family. She would pay her mother daily visits. After a while, she noted malodor from her body and believed that she has contracted the disease due to contact.Both the daughters reported that their body would smell of pus and blood, exactly like how their father would smell initially and then mother. They had consulted many physicians/dermatologists and engaged in excessive cleaning practices to get rid of the odor. When asked if their spouses could smell/have spoken about the malodor anytime, both said no. They added that very recently, few of their children have admitted that their mother and grandmother smell badly and have st
```

### Paper 5/30 — `P-30E3530621`
- **paper_id:** `P-30E3530621`
- **Title:** Argyria in a patient with a delusional disorder
- **Authors:** Krzysztof Grzegorz Sadko, Adrianna Opalska-Tuszyńska, Martyna Sławińska, Aleksandra Wilkowska et al. (2022) · **Venue:** Dermatology Review
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction: Argyria is a rare condition caused by the body's over--exposure to silver compounds marked by blue-gray discoloration of the skin, mucous membranes, nails and internal organs. Case report: A 55-year-old man was referred to the dermatology clinic for diagnosing melanoderma present for about 5 years. Physical examination revealed a bluish-gray discoloration of the skin with highest intensity in the head and neck area. The patient had a history of an untreated delusional syndrome. He reported that he had consumed a colloid silver solution for several years as a method for self-treatment for viral warts. The presence of silver deposits was confirmed in the histological examination. Conclusions: The disease should be included in the differential diagnosis of abnormalities in skin color. The diagnosis for argyria is based on a medical history with clinical assessment for the skin in combination with the results of histological examination.
```

### Paper 6/30 — `P-A35372F19F`
- **paper_id:** `P-A35372F19F`
- **Title:** Delusional Disorder
- **Authors:** Shawn M. Joseph, Waquar Siddiqui (2023) · **Venue:** PubMed
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A delusion is a fixed false belief based on an inaccurate interpretation of an external reality despite evidence to the contrary. The belief is not congruent with one’s culture or subculture, and almost everyone else knows it to be false. The diagnosis of a delusional disorder occurs when a person has 1 or more non-bizarre (situations that can take place in real life, although not real but are possible) delusional thoughts for 1 month or more, that has no explanation by another physiological, substance-induced, medical condition, or any other mental health condition. An individual's cultural beliefs merit consideration before coming to a diagnosis. Cultural beliefs also impact the content of delusions. Other than the delusions, the functionality is not impacted, and the behavior is not obviously bizarre. Some of the most frequently encountered types of delusions are: 1. Delusional jealousy: That one’s sexual partner is unfaithful. 2. Bizarre: A delusion involving a phenomenon that is impossible, not understandable, and unrelated to normal life. 3. Erotomanic: A delusion that another person, more frequently someone of higher status, is in love with the individual. 4. Grandiose: A conviction of great talent, discovery, inflated self-worth, power, knowledge, or a relationship with someone famous or a deity. 5. Persecutory: The central theme is being conspired against, attacked, harassed, and obstructed in the pursuit of long-term goals. 6. Somatic: These involve bodily functions and sensations. 7. Mixed: No single theme is prevalent. 8. Thought broadcasting: Delusion that one's thought is projected and perceived by others. 9. Thought insertion: A delusion that one's thoughts are not one's own but are inserted into one's mind by an external source or entity.
```

### Paper 7/30 — `P-23B6EC4126`
- **paper_id:** `P-23B6EC4126`
- **Title:** Delusion (Stanford Encyclopedia of Philosophy)
- **Authors:** Bortolotti, Lisa (2009) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — SEP philosophy entry directly discussing Delusional Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
1. The Philosophical Significance of Delusion 

In the last thirty years, delusions have attracted the attention of
philosophers in at least three distinct areas. Here is a summary of
the general issues that have been addressed and some examples of
specific debates for each of these areas.

 1.1 Delusions in the philosophy of mind and the philosophy of psychology 

In the philosophy of mind and the philosophy of psychology, the study
of delusions raises conceptual questions about intentionality,
rationality, agency, and self-knowledge. Moreover, it invites us to
reconsider how perception, cognition, affect, and intentional behavior
interact. There have been various attempts to understand the cognitive
processes responsible for the formation of delusions, based on the
assumption, widely shared in cognitive neuropsychology, that
understanding such processes can lead to the formulation of more
empirically sound theories of neurotypical cognition (see Marshall and
Halligan 1996, pp. 5–6; Langdon and Coltheart 2000, pp.
185–6). Understanding how delusions emerge, whether they are
responses to unusual experiences, and whether a reasoning deficit or
some other dysfunction is responsible for their development can shed
light on standard processes of belief formation. One basic question is
what comes first in delusion formation, perceptual experience or
belief (see Campbell 2001). Are delusions frames of mind that, once
adopted, alter our way of seeing the world? Or do we adopt them as
explanations for our unusual experiences? Does having delusions signal
a breakdown of rationality, and if so, what makes us irrational when
we sincerely report a delusional belief?

Another debated issue is whether delusions should be characterized as
beliefs at all, given that they share features with acts of
imagination (Currie 2000), desires (Egan 2009), acceptances (Frankish
2009), and perceptual states (Hohwy and Rajan 2012). Can delusions
qualify as beliefs when they are inconsistent with other things that
we believe? And when they fail to be responsive to the evidence
available to us? Bayne and Pacherie 2005, Bortolotti 2009 and 2012,
and Miyazono 2018 have offered defenses of the doxastic nature of
delusions, whereas other authors have emphasised the differences
between delusions and typical instances of belief. An interesting
position defended by Schwitzgebel 2012 is that delusions are
in-between states, because they match the dispositional profile of
beliefs only in part. Schwitzgebel’s position has been
challenged by philosophers who argue that delusions play a belief-role
in explaining and predicting intentional action (see Bortolotti 2012;
Bayne and Hattiangadi 2013). More recently, the doxastic nature of
delusions has been further discussed and called into question by
authors emphasising the experiential, affective and social nature of
delusions (see for instance, Feyaerts et al . 2021; Bell,
Raihani and Wilkinson 2021; Miyazono and Salice 2021; Ritunnano et
al. 2026; Williams, Miyazono and Wilkinson 2026). The nature of
delusions is still a hotly debated issue.

Another strand of investigation in this area is whether the presence
of delusions signals a failure of self knowledge. There are several
apparent manifestations of poor knowledge of the self in delusions
(see Kircher and David 2003; Amador and David 1998). When we are
attributed delusions of passivity, we may not recognize a movement as
our own, and thus have a distorted sense of our personal boundaries;
in thought insertion, we come to believe that there is a thought in
our head that has been placed there by a third party (e.g., Stephens
and Graham 2000). Sometimes we act or feel in a way that is
incompatible with the content of our delusions, or are unable to
endorse the content of our delusion with reasons that are regarded by
others as good reasons (e.g., Gallagher 2009; Bortolotti and Broome
2008, 2009; Fernández 2010). Finally, the presence of delusions
may make it difficult for us to remember our experienced past
accurately and to plan for the future, because we are unreliable
autobiographers (e.g., Gerrans 2009, 2014).

 1.2 Delusions in the philosophy of psychiatry 

In
```

### Paper 8/30 — `P-92AE4A4DE2`
- **paper_id:** `P-92AE4A4DE2`
- **Title:** Delusional disorder and its differentiation from schizophrenia: A narrative review
- **Authors:** Daniele Rossi Grauenfels, Mads Gram Henriksen, Julie Nordgaard (2026) · **Venue:** Psychological Medicine
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The nosological status and psychopathology of delusional disorder have been a subject of debate since Kraepelin distinguished it from schizophrenia and affective psychoses. Contemporary diagnostic manuals define delusional disorder primarily by the presence of delusions, offering limited guidance for its differentiation from schizophrenia. Notably, DSM-5 introduced a major, seemingly unexplained change by allowing bizarre delusions in delusional disorder, contrary to ICD-11, prior DSM editions, and classical descriptions. This narrative review revisits the seminal works of six classical authors (Kraepelin, Jaspers, Kretschmer, Sérieux and Capgras, and De Clérambault), who shaped the concept of delusional disorder (paranoia), and their detailed clinical cases of the disorder. All considered delusional disorder to be an independent psychotic disorder, characterized by chronic, systematized, nonbizarre delusions, preservation of personality, and minimal hallucinations, with a largely intact experiential framework outside of the delusional theme. Additional features such as delusional misinterpretations, illusions, and false memories were also emphasized in the classical literature. We examined these authors’ clinical cases of delusional disorder for the presence of delusional features characteristic of schizophrenia (delusional mood, first-rank symptoms, autistic-solipsistic delusions, and double bookkeeping), which index alterations in the structure of experience rather than mere delusional content. Such delusions were rarely found in the classical clinical cases of delusional disorder. Our findings highlight psychopathological distinctions between delusional disorder and schizophrenia, suggesting that schizophrenia involves a qualitative alteration of the experiential framework that is absent in delusional disorder. These findings raise concerns about the validity of the DSM-5 change, allowing bizarre delusions in delusional disorder.

INTRODUCTION:
Prior to Kraepelin’s seminal nosological work, the term ‘paranoia’ was used inconsistently to describe a broad spectrum of mental disorders (Lacan, 1975; Lévy, 2019). With Kraepelin’s diagnostic categories established in 1899, paranoia came to designate a mental disorder distinct from other psychotic disorders such as schizophrenia and affective psychosis (Munro, 1999; Kendler, 2018). Throughout much of the 20th century, ambiguity surrounded both the very name of the disorder, which, following Winokur (1977), eventually was renamed delusional disorder in DSM-III-R (American Psychiatric Association, 1987), and its nosological status as an independent psychotic disorder as championed by Kraepelin (1899, 1903, 1915). Some scholars, like Schneider, argued that what now is known as delusional disorder was in fact a subtype of schizophrenia (Schneider, 1959), while others, like Specht, argued that it was a form of affective psychosis (Specht, 1901). In the early 1980s, the nosological status of delusional disorder as an independent psychotic disorder gained renewed support, following influential reviews by Kendler (1980, 1982), and it has maintained this status in ICD-11 (World Health Organization, 2024) and DSM-5-TR (American Psychiatric Association, 2022).Still, the differential diagnosis between delusional disorder and schizophrenia can be difficult (Kraepelin, 1903). In ICD-11 and DSM-5-TR, delusional disorder is defined by one positive symptom (delusion); all other diagnostic criteria are exclusionary. Delusions, however, are also characteristic of schizophrenia and other psychotic disorders. Crucially, the diagnostic manuals differ on a key issue, namely, regarding the type of delusion allowed in delusional disorder. While ICD-11 excludes delusions, traditionally considered characteristic of schizophrenia (‘experiences of influence, passivity or control’) (World Health Organization, 2024) (pp. 163, 185), DSM-5-TR does not restrict the type of delusion allowed in delusional disorder. This marks not only a difference from ICD-11 but also a major and, to our knowledge, unaddressed change in the conceptualization of delusional disorder from prior versions of DSM, which, si
```

### Paper 9/30 — `P-DE4E2BF190`
- **paper_id:** `P-DE4E2BF190`
- **Title:** Overlooked and misunderstood: delusional disorders revisited
- **Authors:** Paul Edward Mullen, Michele T. Pathé, Frank R. Farnham, David James (2026) · **Venue:** The British Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Delusional disorders form a discrete group of psychotic conditions with a characteristic phenomenology, course and outcome. Failing to recognise these disorders by relegating them to manifestations of personality disorders or overvalued ideas compromises clinical management. A conceptualisation and diagnostic basis clearer than those in the DSM and ICD are proposed.
```

### Paper 10/30 — `P-4614C17BF0`
- **paper_id:** `P-4614C17BF0`
- **Title:** A COMPARATIVE STUDY OF PHENOMENOLOGY BETWEEN EARLY ONSET AND LATE ONSET PSYCHOSIS
- **Authors:** Chayanika Choudhury, Utpal Bora (2021) · **Venue:** Indian Journal Of Applied Research
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (psychosis) with secondary mention)
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction: Phenomenology is the study of subjective experience. Psychiatric diagnoses are based on cross-sectional psychopathological features, for example, the presence of first-rank symptoms in the case of schizophrenia. Phenomenological investigation focuses on the form of experience, i.e. the way in which the content is experienced, while the content itself is of secondary importance. This study was conducted to investigate the subtle differences between early-onset group (onset before 18 years of age) and late onset (onset after age of 40 years). Aim And Objectives: To study the socio-demographic profile and phenomenology of early onset psychosis and late onset psychosis compare them based on the variables studied. It is a cross sectional observational Materials And Methods: study carried out in the Department of Psychiatry, Gauhati Medical College and Hospital during the period of June 2018- May 2019. A semi structured, self designed proforma has been used to collect the socio-demographic data and personal details of the patients and their treatment history. The ICD-10 Classification of Mental and Behavioural Disorders, WHO, 1992, Brief Psychiatric Rating Scale (BPRS) Version 4.0, Modified Kuppuswamy Socio-economic status scale were used along with. All the data that was derived from the study were analyzed by using the software IBM SPSS 21.0. Observations And Results: Mean age of presentation in early onset psychosis is 19.22 years with Standard Deviation ±5.69. Mean age of presentation in early onset psychosis is 54.5 years with Standard Deviation ±11.9. Significantly higher ratio of male was noted in early onset group and higher ratio of female was noted in that of the late onset group. Somatic concern, anxiety, depression and suspiciousness was significantly more in late onset psychosis. In comparison to the group of late onset psychosis, self-neglect, blunted affect, emotional withdrawn, motor retardation, motor hyperactivity, mannerisms and posturing were significantly more in early-onset psychosis. Major distinction was noted in the Conclusion: distribution of delusional disorders and acute and transient psychotic disorders. Age of onset was skewed to late adolescence with more number of male patients. Late onset psychosis group had more uneducated patients with considerable proportion of adults left unmarried in the late onset group. Late onset psychosis group shows predominance of somatic concern, anxiety, depression and suspiciousness in contrast to early onset psychosis group which shows predominance of motor hyperactivity, self-neglect, blunted affect, motor retardation, mannerisms and posturing
```

### Paper 11/30 — `P-085F93E714`
- **paper_id:** `P-085F93E714`
- **Title:** Collaboration between Psychiatrists and Other Allied Medical Specialists for the Treatment of Delusional Disorders
- **Authors:** Alexandre González-Rodríguez, José Antonio Monreal, Mentxu Natividad, Mary V. Seeman (2022) · **Venue:** Healthcare
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Delusional Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Background: There is increasing evidence that individuals with psychosis are at increased risk for cardiovascular disease, diabetes, metabolic syndrome, and several other medical comorbidities. In delusional disorder (DD), this is particularly so because of the relatively late onset age. Aims: The aim of this narrative review is to synthesize the literature on the necessity for medical collaboration between psychiatrists and other specialists. Methods: A non-systematic narrative review was carried out of papers addressing referrals and cooperation among specialists in the care of DD patients. Results: Psychiatrists, the primary care providers for DD patients, depend on neurology to assess cognitive defects and rule out organic sources of delusions. Neurologists rely on psychiatry to help with patient adherence to treatment and the management of psychotropic drug side effects. Psychiatrists require ophthalmology/otolaryngology to treat sensory deficits that often precede delusions; reciprocally, psychiatric consults can help in instances of functional sensory impairment. Close collaboration with dermatologists is essential for treating delusional parasitosis and dysmorphophobia to ensure timely referrals to psychiatry. Conclusions: This review offers many other examples from the literature of the extent of overlap among medical specialties in the evaluation and effective treatment of DD. Optimal patient care requires close collaboration among specialties.

1. INTRODUCTION:
Delusional disorder (DD) is diagnosed by the presence of one or more delusions for a month or longer in individuals who do not fulfil the diagnostic criteria for schizophrenia, affective illness, or primary substance use disorder [1]. The current Diagnostic and Statistical Manual for Mental Disorders, fifth edition (DSM-5) adds the stipulation that delusional disturbances are not attributable to the effects of a medical condition or substance use and do not meet criteria for other mental disorders such as obsessive-compulsive disorder [1].DD is classified into seven types according to the content of the delusions. The DSM-5 groups these into erotomanic, grandiose, jealous, persecutory, somatic, mixed, and unspecified types [1]. There is often psychiatric comorbidity, the most common being depression, followed by anxiety [2,3].In schizophrenia and other psychotic disorders, recent evidence has underscored premature mortality when compared to the general population [4]; this has been attributed partly to suicide but mainly to an increased risk of physical health multimorbidity across the psychosis spectrum. An extra risk of metabolic abnormalities has been associated with the use of antipsychotic medications, but occurs in antipsychotic-naïve patients as well [5]. The cardiovascular risk seems to be higher with second-generation antipsychotic (SGA) treatment than with first-generation (FGA) drugs. SGA use has been correlated with weight gain, type 2 diabetes, high blood pressure, and dyslipidemia [6]. Furthermore, several studies have confirmed increased mortality from breast, colon, and lung cancer in patients with schizophrenia (the disorder that has attracted most academic attention), although relative incidence rates remain controversial [7].In a recent study in patients with a psychosis diagnosis, the strongest comorbid associations were with hearing disturbances and visual impairment, with asthma, diabetes, angina, and arthritis coming next [4]. The relationship between psychosis and comorbid physical illness is complex; among strategies aimed at reducing the burden of physical comorbidity, early detection, and early treatment rank first [8].The need for early, effective treatment has led to calls for improvements in the collaboration between psychiatry and other medical specialties, particularly neurology [9].In the context of DD, comorbid medical illnesses have been investigated infrequently. There have been no studies demonstrating the effectiveness of close collaboration between psychiatric experts and other allied medical specialties for this condition. Although a schizophrenia-related disorder, DD differs in many ways from schizophreni
```

### Paper 12/30 — `P-A78152DF72`
- **paper_id:** `P-A78152DF72`
- **Title:** Magical Thinking and Mystical Experience: An Exploration of Delusional Disorder in Schizophrenic Patients
- **Authors:** Arum Pratiwi, Joko Sri Pujianto, Sukardi Sukardi, Erna Herawati et al. (2025) · **Venue:** Iranian Journal of Nursing and Midwifery Research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `lived_experience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 5 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Background:Delusions are common positive symptoms in schizophrenic patients. Individuals with delusional disorders have different experiences in memory and beliefs. Exploring patients’ delusional beliefs is crucial to ascertaining appropriate psychotherapy programs. A few studies have explored the meanings of delusions for delusional patients. This study explores how schizophrenic patients lived experiences about their delusional beliefs.Materials and Methods:The study was carried out at a psychiatric hospital in Indonesia in 2021. The participants included 30 adult schizophrenic patients who had delusional life experiences and were able to communicate. Open-ended questions and probes were applied during in-depth interviews. We interviewed family members as well to improve the rigor of the research. Interpretative Phenomenological Analysis was used in this study.Results:The patients’ clinical history revealed the experiences of failure and loss. Two main themes shaping their delusional experiences included demonic forces and magical powers.Conclusions:Patients with delusions had similar themes, but each had a different specific experience. The findings suggest that each patient may require a unique cognitive therapy based on their experience.

INTRODUCTION:
Mental disorders are increasing worldwide, significantly impacting human health and quality of life. Psychological disturbances such as schizophrenia impact 20 million people worldwide[1]; in Indonesia, which has a prevalence of mental disorders, approximately 400,000 people—that is, 1.7 per 1,000 populations—suffer from schizophrenia.[2] Existing studies have identified several different mental illnesses diagnoses but did not indicate the prevalence of mental illnesses. They showed that even mild mental health problems could impact the quality of life and physical health.[345] Schizophrenia is a mental disorder that leads to failure in adapting to reality and impacts all aspects of human life, including personal, familial, social, educational, and occupational functioning.[1] Schizophrenic disorders have signs and symptoms related to fundamental and characteristic distortions of thinking, perception, and inappropriate affect. Reality and intellectual awareness are sometimes present, but usually, a certain cognitive impairment develops over time. Positive symptoms include delusions, hallucinations, and speech disorders[67]—delusions are one of the most significant positive symptoms of schizophrenia. The World Health Organization (WHO) concluded after a study of 811 schizophrenic patients that 52% of them showed signs and symptoms of persecutory delusions, 50% showed reference delusions, and 49% had other delusions.[8] According to the DSM-V, the prevalence of delusional disorder is approximately 0.02% in schizophrenic patients.[910] Delusions are cognitive disorders that are difficult to recover from but whose relapse can be controlled.[11] A few studies have argued that delusions arise when the cognitive mechanisms associated with the interpretation of environmental events related to perception are abnormal. These signs and symptoms appear in certain types of delusions.[1213] A few studies have concluded that each individual who experiences delusions expresses delusional ideas differently, which is related to individual and cultural perceptions. The findings include the feelings of meeting invisible beings, being controlled by God, and believing that everyone is jealous of them.[1314] Delusions appear in individuals with schizophrenia where the patient has experienced pressure or severe stressors in life.[15] Patients with delusional experiences usually have had life experiences that impact the balance between self-ideal and reality.[7] Observations conducted in a mental hospital in February 2021 on five delusional patients identified that they had different expressions of experience, although the type of delusion was the same—for example, persecutory delusions. Therefore, it is significant to explore patients’ experiences in relation to their delusional ideas. Previous studies have identified many types of delusions in schizophrenic patients; however, they f
```

### Paper 13/30 — `P-14B2E6786B`
- **paper_id:** `P-14B2E6786B`
- **Title:** The Nature of the Familial Risk for Psychosis in Bipolar Disorder
- **Authors:** Kenneth S Kendler, Linda Abrahamsson, Jan Sundquist, Kristina Sundquist (2024) · **Venue:** Schizophrenia bulletin
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (psychosis) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND AND HYPOTHESIS: To clarify whether the familial liability to psychosis associated with bipolar disorder (BD) is nonspecific or has a greater effect on risk for psychosis in cases with prominent mood symptoms and/or a remitting course. STUDY DESIGN: We examined, in 984 809 offspring raised in intact families in Sweden, born 1980-1996 and followed-up through 2018, by multivariable Cox proportional hazards regression, risk in offspring of parents with BD for 7 psychotic disorders: Psychotic MD (PMD), psychotic BD (PBD), schizoaffective disorder (SAD), acute psychoses, psychosis NOS, delusional disorder (DD) and schizophrenia (SZ). Diagnoses were obtained from national registers. STUDY RESULTS: In the offspring of BD parents, the hazard ratios (HR) for these 7 disorders formed an inverted U-shaped curve, rising from 2.98 for PMD, to peak at 4.49 for PBD and 5.25 for SAD, and then declining to a HR of 3.48 for acute psychoses and 3.22 for psychosis NOS, to a low of 2.19 for DD and 2.33 for SZ. A similar pattern of risks was seen in offspring of mothers and fathers affected with BD and in offspring predicted from age at onset in their BD parent. CONCLUSIONS: The BD-associated risk for psychosis impacts most strongly on mood disorders, moderately on episodic psychotic syndromes, and least on chronic psychotic disorders. These results support prior clinical studies suggesting a qualitative difference in the familial substrate for psychosis occurring in BD and SZ.
```

### Paper 14/30 — `P-319A299BC2`
- **paper_id:** `P-319A299BC2`
- **Title:** The nosologic validity of paranoia (simple delusional disorder). A review
- **Authors:** Kendler KS (1980) · **Venue:** Archives of general psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Delusional Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 119 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The diagnostic status of paranoia (renamed simple delusional disorder [SDD]) has been debated since the time of Kraepelin. Three main views have emerged that consider paranoia (1) a subtype of schizophrenia, (2) a subtype of affective illness, or (3) a distinct nosologic entity. The literature pertinent to the diagnostic validity of a SDD is examined. Although the methodology of a number of the studies reviewed would not be considered rigorous by today's standards, certain tentative conclusions can nonetheless be reached. The available data do not suggest that SDD is a subtype of affective illness. The evidence reviewed also does not strongly support the hypothesis that SDD is a subtype of schizophrenia. Although some of the data is consistent with the view that SDD is a "mild" form of schizophrenia, the bulk of the evidence suggests that SDD and schizophrenia are distinct syndromes.
```

### Paper 15/30 — `P-0DA79CCE4C`
- **paper_id:** `P-0DA79CCE4C`
- **Title:** The Clinical Features of Paranoia in the 20th Century and Their Representation in Diagnostic Criteria From DSM-III Through DSM-5
- **Authors:** Kendler KS (2017) · **Venue:** Schizophrenia bulletin
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delusional Disorder (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This review traces, through psychiatric textbooks, the history of the Kraepelinian concept of paranoia in the 20th century and then relates the common reported symptoms and signs to the diagnostic criteria for paranoia/delusional disorder in DSM-III through DSM-5. Clinical descriptions of paranoia appearing in 10 textbooks, published 1899 to 1970, revealed 11 prominent symptoms and signs reported by 5 or more authors. Three symptoms (systematized delusions, minimal hallucinations, and prominent ideas of reference) and 2 signs (chronic course and minimal affective deterioration) were reported by 8 or 9 of the authors. Four textbook authors rejected the Kraepelinian concept of paranoia. A weak relationship was seen between the frequency with which the clinical features were reported and the likelihood of their inclusion in modern DSM manuals. Indeed, the diagnostic criteria for paranoia/delusional disorder shifted substantially from DSM-III to DSM-5. The modern operationalized criteria for paranoia/delusional disorder do not well reflect the symptoms and signs frequently reported by historical experts. In contrast to results of similar reviews for depression, schizophrenia and mania, the clinical construct of paranoia/delusional disorder has been somewhat unstable in Western Psychiatry since the turn of the 20th century as reflected in both textbooks and the DSM editions.
```

### Paper 16/30 — `P-F1E0DF9319`
- **paper_id:** `P-F1E0DF9319`
- **Title:** Structural and functional brain changes in delusional disorder
- **Authors:** Vicens V, Radua J, Salvador R, Anguera-Camós M et al. (2016) · **Venue:** The British journal of psychiatry : the journal of mental science
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `neuroimaging` | **Citations:** 49 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Delusional disorder has been the subject of very little investigation using brain imaging. Aims To examine potential structural and/or functional brain abnormalities in this disorder. Method We used structural imaging (voxel-based morphometry, VBM) and functional imaging (during performance of the n-back task and whole-brain resting connectivity analysis) to examine 22 patients meeting DSM-IV criteria for delusional disorder and 44 matched healthy controls. Results The patients showed grey matter reductions in the medial frontal/anterior cingulate cortex and bilateral insula on unmodulated (but not on modulated) VBM analysis, failure of de-activation in the medial frontal/anterior cingulate cortex during performance of the n-back task, and decreased resting-state connectivity in the bilateral insula. Conclusions The findings provide evidence of brain abnormality in the medial frontal/anterior cingulate cortex and insula in delusional disorder. A role for the former region in the pathogenesis of delusions is consistent with several other lines of evidence.
```

### Paper 17/30 — `P-C809379AED`
- **paper_id:** `P-C809379AED`
- **Title:** Psychiatric illness in first-degree relatives of patients with paranoid psychosis, schizophrenia and medical illness
- **Authors:** Kendler KS, Masterson CC, Davis KL (1985) · **Venue:** The British journal of psychiatry : the journal of mental science
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (schizophrenia) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 138 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study examines the respective morbid risk for psychiatric illness determined by the family history method in the first-degree relatives of medical controls and patients with delusional disorder (paranoid psychosis) and schizophrenia. The morbid risk for schizophrenia and schizoid-schizotypal personality disorder was significantly greater in the relatives of the schizophrenic patients than in those of the delusional disorder or medical control patients, but no difference in the risk for affective illness or alcoholism was found in the three groups of relatives. Paranoid personality disorder was significantly more common in the relatives of the delusional disorder patients than in those of the medical controls. These results support the familial independence of delusional disorder and schizophrenia.
```

### Paper 18/30 — `P-B0AFA15C07`
- **paper_id:** `P-B0AFA15C07`
- **Title:** Delusional disorder and schizophrenia: a comparative study across multiple domains
- **Authors:** Peralta V, Cuesta MJ (2016) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with schizophrenia)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 42 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Delusional disorder (DD) is an under-researched condition and its relationship to schizophrenia (SZ) controversial. This study aimed to further characterize DD and to examine multi-domain evidence for the distinction between DD and SZ. Method Using univariate analyses we examined 146 subjects with DD, 114 subjects with paranoid SZ and 244 subjects with non-paranoid SZ on 52 characteristics from several domains including demographics, risk factors, premorbid features, illness characteristics, index episode features, delusional-related features, response to treatment and outcome. In a further step, we searched for independent associations of the examined characteristics with DD v. SZ. Results Univariate analyses showed that DD differed from either form of SZ in 40 characteristics, the pattern of findings indicated that paranoid SZ was much more similar to non-paranoid SZ than DD. Relative to subjects with SZ, those with DD were more likely to have drug abuse before illness onset, better premorbid sexual adjustment, later age at illness onset, higher levels of affective symptoms and lack of insight, poorer response to antipsychotic medication, better functioning in the domains of personal care, paid work and social functioning; last, subjects with DD had fewer but more severe delusions and higher ratings of conviction of delusional experience than those with SZ. Predom
```

### Paper 19/30 — `P-41495D3A52`
- **paper_id:** `P-41495D3A52`
- **Title:** A descriptive case-register study of delusional disorder
- **Authors:** de Portugal E, González N, Haro JM, Autonell J et al. (2008) · **Venue:** European psychiatry : the journal of the Association of European Psychiatrists
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 76 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective A few empirically based studies' data on delusional disorder (DD) exist. We aim to describe sociodemographic and clinical correlates of DD and to identify clinical profiles associated to DD and its subtypes. Methods This is a case-register study based on all those subjects attending community mental health services within a geographically well-defined area. Four hundred and sixty-seven patients had been diagnosed as DD cases at psychiatric services serving a catchment area of some 607,494 inhabitants living in South Barcelona (Spain) during a three-year period (2001-2003). A thorough systematic review of computerised medical records was used to establish DSM-IV diagnosis, rendering a valid sample of 370 patients who fulfilled DSM-IV criteria for DD. Independent variables gathered include sociodemographic data, family and personal psychiatric history, and comorbid diagnoses on all DSM-IV axes (including GAF). We used descriptive and univariate statistical methods to explore sample frequencies and correlates across DD types. Results The mean age of the patients was 55 years and the sample had a mean GAF score of 51 suggesting a poor functionality; 56.5% of the patients were female. The most frequent DD types were persecutory (48%), jealous (11%), mixed (11%) and somatic (5%), whilst 23% qualified for the NOS type. Most frequent symptoms identified were self-reference (
```

### Paper 20/30 — `P-AAFADD0994`
- **paper_id:** `P-AAFADD0994`
- **Title:** Treatments for delusional disorder
- **Authors:** Skelton M, Khokhar WA, Thacker SP (2015) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Delusional Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 73 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Delusional disorder is commonly considered to be difficult to treat. Antipsychotic medications are frequently used and there is growing interest in a potential role for psychological therapies such as cognitive behavioural therapy (CBT) in the treatment of delusional disorder. Objectives To evaluate the effectiveness of medication (antipsychotic medication, antidepressants, mood stabilisers) and psychotherapy, in comparison with placebo in delusional disorder. Search methods We searched the Cochrane Schizophrenia Group's Trials Register (28 February 2012). Selection criteria Relevant randomised controlled trials (RCTs) investigating treatments in delusional disorder. Data collection and analysis All review authors extracted data independently for the one eligible trial. For dichotomous data we calculated risk ratios (RR) and their 95% confidence intervals (CI) on an intention-to-treat basis with a fixed-effect model. Where possible, we calculated illustrative comparative risks for primary outcomes. For continuous data, we calculated mean differences (MD), again with a fixed-effect model. We assessed the risk of bias of the included study and used the GRADE approach to rate the quality of the evidence. Main results Only one randomised trial met our inclusion criteria, despite our initial search yielding 141 citations. This was a small study, with 17 people completing
```

### Paper 21/30 — `P-F3BDC74326`
- **paper_id:** `P-F3BDC74326`
- **Title:** A systematic review of studies with clinician-rated scales on the pharmacological treatment of delusional disorder
- **Authors:** Muñoz-Negro JE, Gómez-Sierra FJ, Peralta V, González-Rodríguez A et al. (2020) · **Venue:** International clinical psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Delusional Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
To collect the best available evidence and to compare the first-generation antipsychotics (FGAs) vs. the second-generation antipsychotics (SGAs) in the treatment of delusional disorder (DD). Systematic review including studies evaluating treatment response in DD using clinician-rated scales appearing in PubMed and Web of Science databases from inception till September 2019. Those studies meeting inclusion criteria were selected. Outcomes were summarized into two response categories: (1) response to treatment equal to or greater than 50% and (2) response less than 50%. Biases and quality of the studies were evaluated, and relevant data were extracted. Finally, both narrative review and quantitative synthesis were performed. The final sample included six studies (437 patients, 318 on treatment with SGAs). Antipsychotics achieved a good response in 32.3% of patients. Effectiveness differences between FGA and SGA were only marginal favouring the former. Among the most used antipsychotics, risperidone and olanzapine showed, respectively, 34.3 and 33.7% good response. Pimozide (n = 35) demonstrated a higher response rates compared with other antipsychotics. Inpatients showed the best treatment outcomes. Antipsychotics appeared to be an effective treatment in patients with DD. FGA were slightly superior to SGA. Pimozide does not seem to provide any advantage in most DD subtypes.
```

### Paper 22/30 — `P-A32D1426C4`
- **paper_id:** `P-A32D1426C4`
- **Title:** Treating delusional disorder: a comparison of cognitive-behavioural therapy and attention placebo control
- **Authors:** O'Connor K, Stip E, Pélissier MC, Aardema F et al. (2007) · **Venue:** Canadian journal of psychiatry. Revue canadienne de psychiatrie
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 80 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Cognitive-behavioural therapy (CBT) has proved effective in treating delusions, both in schizophrenia and delusional disorder (DD). Clinical trials of DD have mostly compared CBT with either treatment as usual, no treatment, or a wait-list control. This current study aimed to assess patients with DD who received CBT, compared with an attention placebo control (APC) group. Method Twenty-four individuals with DD were randomly allocated into either CBT or APC groups for a 24-week treatment period. Patients were diagnosed on the basis of structured clinical interviews for mental disorders and the Maudsley Assessment of Delusion Schedule (MADS). Results Completers in both groups (n = 11 for CBT; n = 6 for APC) showed clinical improvement on the MADS dimensions of Strength of Conviction, Insight, Preoccupation, Systematization, Affect Relating to Belief, Belief Maintenance Factors, and Idiosyncrasy of Belief. Conclusion When compared with APC, CBT produced more impact on the MADS dimensions for Affect Relating to Belief, Strength of Conviction, and Positive Actions on Beliefs.
```

### Paper 23/30 — `P-A86A8F1294`
- **paper_id:** `P-A86A8F1294`
- **Title:** Deficits in executive and memory processes in delusional disorder: a case-control study
- **Authors:** Ibanez-Casas I, De Portugal E, Gonzalez N, McKenney KA et al. (2013) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 37 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Delusional disorder has been traditionally considered a psychotic syndrome that does not evolve to cognitive deterioration. However, to date, very little empirical research has been done to explore cognitive executive components and memory processes in Delusional Disorder patients. This study will investigate whether patients with delusional disorder are intact in both executive function components (such as flexibility, impulsivity and updating components) and memory processes (such as immediate, short term and long term recall, learning and recognition). Methods A large sample of patients with delusional disorder (n = 86) and a group of healthy controls (n = 343) were compared with regard to their performance in a broad battery of neuropsychological tests including Trail Making Test, Wisconsin Card Sorting Test, Colour-Word Stroop Test, and Complutense Verbal Learning Test (TAVEC). Results When compared to controls, cases of delusional disorder showed a significantly poorer performance in most cognitive tests. Thus, we demonstrate deficits in flexibility, impulsivity and updating components of executive functions as well as in memory processes. These findings held significant after taking into account sex, age, educational level and premorbid IQ. Conclusions Our results do not support the traditional notion of patients with delusional disorder being cognitively inta
```

### Paper 24/30 — `P-624C7382CF`
- **paper_id:** `P-624C7382CF`
- **Title:** Paranoia and the Dynamics of Exclusion
- **Authors:** Lemert (1962) · **Venue:** Sociometry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
One later paper calls it seminal; another disputes it as a classic that did not prove its case. It predates the term delusional disorder. Only the citation was seen, so no findings are given here. The URL is a catalogue page for a paper that cites it.
```

### Paper 25/30 — `P-5158D04D10`
- **paper_id:** `P-5158D04D10`
- **Title:** Understanding Paranoia: Toward A Social Explanation
- **Authors:** May, David, Kelly, Michael P. (1992) · **Venue:** Clinical Sociology Review
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that paranoia is best understood not as a disease but as a desperate attempt to protect the self from a public identity at odds with self-image. Locates its origins in frustrated ambition, persistent failure and emotional isolation. Rests on one case.
```

### Paper 26/30 — `P-18CB5F5A61`
- **paper_id:** `P-18CB5F5A61`
- **Title:** Conspiracy, Paranoia and the problem of knowledge
- **Authors:** Charles W. Lidz (1978) · **Venue:** Qualitative Sociology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Criticises Lemert's classic paper, arguing that he did not prove his case and that there are no clear-cut grounds for deciding such claims. Only part of the abstract was seen.
```

### Paper 27/30 — `P-E43C1CC989`
- **paper_id:** `P-E43C1CC989`
- **Title:** Querulous paranoia in Chinese patients: a cultural paradox
- **Authors:** Pang AH, Ungvari GS, Lum F, Lai K et al. (1996) · **Venue:** The Australian and New Zealand journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Delusional Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective There has been no reported case of querulous paranoia from the Asian population. A prospective study was undertaken to identify patients with querulous paranoia in an outpatient clinic. Method One thousand, five hundred and fifty-one new referrals to a university-affiliated psychiatric outpatient clinic in Hong Kong were screened for querulous paranoia during routine clinical work. Results Three patients with querulous paranoia (0.19%) were identified during 1 year. The case histories of these three patients are reported. Conclusion Possible reasons for the low reporting rate are discussed and the importance of sociocultural traditions in the development and recognition of querulous paranoia is emphasised.
```

### Paper 28/30 — `P-1C4A35EFCD`
- **paper_id:** `P-1C4A35EFCD`
- **Title:** Querulous paranoia: diagnosis and dissent
- **Authors:** Stålström OW (1980) · **Venue:** The Australian and New Zealand journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Delusional Disorder (landmark/synthesis design))
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The possible misuse of psychiatric diagnosis for political and social purposes not originally intended as coming within the domain of diagnostic categories is reviewed. One such example, the category of querulous paranoia, is described in terms of both diagnostic criteria and actual applications. Possible applications and potential for abuse of this classification are noted also, particularly with regard to the classification including reactions to actual, as well as imagined, persecution. The relationship between the use of the concept of querulous paranoia and psychiatric abuse, as well as points of difference are discussed.
```

### Paper 29/30 — `P-B9D303C03F`
- **paper_id:** `P-B9D303C03F`
- **Title:** Involuntary medication treatment for competency restoration of 22 defendants with delusional disorder
- **Authors:** Herbel BL, Stelmach H (2007) · **Venue:** The journal of the American Academy of Psychiatry and the Law
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Delusional Disorder (landmark/synthesis design))
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There are no published data on the rates of competency restoration for adjudicated incompetent felony criminal defendants diagnosed with delusional disorder. A retrospective record review was conducted of all incompetent defendants with the principal diagnosis of delusional disorder who had undergone involuntary medication treatment for competency restoration during a 13-year period at a federal psychiatric prison hospital. Of the 181 defendants who were involuntarily medicated for competency restoration during this period, 22 had delusional disorder. Seventeen (77%) of the defendants with delusional disorder improved sufficiently for the forensic evaluators to opine that they had been restored to competency after involuntary treatment with antipsychotic medication. These results are similar to the published data of the relatively high rates of competency restoration for incompetent defendants with diagnosed schizophrenia.
```

### Paper 30/30 — `P-BADD555826`
- **paper_id:** `P-BADD555826`
- **Title:** Vexatious litigant vs paranoia querulans: A systematic review
- **Authors:** Pinzón-Espinosa J, González-Rodríguez A, Guàrdia A, Sabaté M et al. (2021) · **Venue:** European psychiatry : the journal of the Association of European Psychiatrists
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Delusional Disorder (landmark/synthesis design))
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction  Paranoia querulans is a type of persistent delusional disorder of the persecutory subtype, recognized under ICD-10 and DSM-IV. Being a classically described entity, evidence is lacking from its conceptualization as a nosological entity to diagnosis and treatment. Furthermore, controversy still exists regarding its interplay between the judicial and mental health systems.  Objectives  To summarize current evidence and knowledge regarding Paranoia querulans on its conceptualization, ethiopathological explanations, therapeutical management and interface between psychiatry and the law.  Methods  A systematic review was undertaken between June and October 2020 in the PubMed, Web of Science and Scopus databases according to PRISMA directive. Key-terms: ((querul* OR vexatious) AND (paranoia OR delusio* OR neuros* OR behavi* OR complai*) OR litig*) AND psychiatry. No language or time restrictions were established.  Results  A total of 1648 studies were initially identified (PubMed: 679; WOS: 945; Scopus: 24; other: 0); after duplicates were removed, n=1381 studies remained. After screening title and abstract, 56 studies were included. Their main content was categorized into: 1. Conceptualization (n=26): Neurosis (n=5), psychosis (n=9), behavioral disorder (n=5); no psychiatric diagnosis (n=7). 2. Descriptive psychopathology (n=8) 3. Etiopathogenesis (n=9): Social or pers
```
