# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`arfid`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/arfid/01_extractions.json`
- **Papers in Packet:** 44 (including 9 scouted landmarks) across 15 disciplines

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

# TARGET DIAGNOSIS: Avoidant/Restrictive Food Intake Disorder (`arfid`)
- **Status:** `core_dsm_icd` | **Cluster:** `eating_feeding` | **Prevalence:** ~0.5–1.5% community (higher in pediatric/autistic samples)
- **DSM-5-TR:** F50.82 | **ICD-11:** 6B83 | **HiTOP:** Internalizing / Neurodevelopmental overlap
- **Summary:** Clinically significant food avoidance driven by sensory sensitivity, low appetite, or fear of aversive consequences rather than body-weight concerns.
- **Total Corpus Surveyed:** 201 works | **Core Packet:** 44 works across 15 disciplines
- **Relevance Mix:** comorbidity_interface: 3, core_primary: 40, manifestation_subtopic: 1
- **Discipline Mix:** Anthropology & Cross-Cultural: 4, Bioethics & Mental Health Law: 1, Clinical Psychology: 5, Cognitive Psychology & Science: 2, Developmental Psychology: 4, Epidemiology: 4, Genetics & Genomics: 1, History of Psychiatry: 1, Lived Experience & Mad Studies: 2, Neuroscience: 4, Phenomenology: 1, Philosophy of Psychiatry: 4, Psychiatry & Clinical Medicine: 7, Psychopharmacology: 1, Public Health & Policy: 3

Write ONLY the valid JSON array to: `outputs/arfid/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-6A6549F84C`
- **paper_id:** `P-6A6549F84C`
- **Title:** Treatment of children and adolescents with avoidant/restrictive food intake disorder: a case series examining the feasibility of family therapy and adjunctive treatments
- **Authors:** Wendy J. Spettigue, Mark L. Norris, Alexandre Santos, Nicole Obeid (2018) · **Venue:** Journal of Eating Disorders
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 89 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Describes six patients treated with medical monitoring, family therapy, cognitive behavioural therapy and medication, including olanzapine, fluoxetine and in two cases cyproheptadine. With combined treatment and no controls, it cannot show which part helped.
```

### Paper 2/44 — `P-46F4829A25`
- **paper_id:** `P-46F4829A25`
- **Title:** Parental Experiences of Accessing Healthcare in England for Children with Avoidant/Restrictive Food Intake Disorder
- **Authors:** Bamigbade, Sandra-Eve (2024) · **Venue:** University of Hertfordshire (DClinPsy thesis)
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Surveyed 437 parents and interviewed six mothers of autistic children with ARFID. Going first to specialists was linked to shorter diagnostic delay than going to primary care, and satisfaction with NHS processes was generally low. Mothers described dismissal and repeated referral rejections.
```

### Paper 3/44 — `P-410512E6BC`
- **paper_id:** `P-410512E6BC`
- **Title:** Avoidant/restrictive food intake disorder (ARFID) in New Zealand and Australia: a scoping review
- **Authors:** Hannah L. Kennedy, Leonie M. Hitchman, Michaela A. Pettie, Cynthia Marie Bulik et al. (2023) · **Venue:** Journal of Eating Disorders
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Included 29 studies and one thesis from 138 screened sources. ARFID appeared in a range of settings and was associated with poorer quality of life and significant functional impairment.
```

### Paper 4/44 — `P-03C691CF20`
- **paper_id:** `P-03C691CF20`
- **Title:** Prevalence, Phenotype, and Correlates of Avoidant/Restrictive Food Intake Disorder Symptoms in the Gulf Cooperation Council: An Underserved Region
- **Authors:** Bernou Melisse, Hassan Fakhri, Lynne Alexandra Kennedy, Maria João Figueiras et al. (2025) · **Venue:** International Journal of Eating Disorders
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
About 23.4% of those aged 14 and over without weight-driven eating disorder symptoms screened positive on a questionnaire. Sensory-based avoidance was the most common pattern. These are symptom screens, not diagnoses.
```

### Paper 5/44 — `P-7F09951AA0`
- **paper_id:** `P-7F09951AA0`
- **Title:** Children and Young People’s Experience of Avoidant/Restrictive Food Intake Disorder
- **Authors:** Doleman, Rebecca (2022) · **Venue:** University of East London (DClinPsych thesis)
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Interviewed eight people aged 10 to 17. They described unpleasant sensations and food as a threat, with effects on school, hobbies and social life. Invalidating comments and adults' lack of understanding were common and led to shame.
```

### Paper 6/44 — `P-5D4EADB153`
- **paper_id:** `P-5D4EADB153`
- **Title:** A tradeoff between safety and freedom: Adults’ lived experiences of ARFID
- **Authors:** Megan M. Ruiz Fischer, Rachel A. Starr (2024) · **Venue:** Journal of Eating Disorders
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Interviewed nine adult women recruited through social media. The theme reported here is that restricting food makes participants feel safe while limiting their freedom to go places and do things.
```

### Paper 7/44 — `P-BA82E696CC`
- **paper_id:** `P-BA82E696CC`
- **Title:** Avoidant/Restrictive Food Intake Disorder in an 11-Year Old South American Boy: Medical and Cultural Challenges
- **Authors:** Schermbrucker, Jonah, Kimber, Melissa, Johnson, Natasha, Kearney, Sarah et al. (2017) · **Venue:** Journal of the Canadian Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Describes an 11-year-old boy of Colombian ancestry and suggests that a cultural mismatch between the family and the Canadian team may have contributed to failed treatment. The authors call for research on cultural challenges in diagnosing and treating ARFID. A single case.
```

### Paper 8/44 — `P-6B7198BFCB`
- **paper_id:** `P-6B7198BFCB`
- **Title:** Eating disorders in children: is avoidant-restrictive food intake disorder a feeding disorder or an eating disorder and what are the implications for treatment?
- **Authors:** Grace A. Kennedy, Madeline R. Wick, Pamela K. Keel (2018) · **Venue:** F1000Research
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 40 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Follows ARFID back to the DSM-IV category of feeding disorder of infancy or early childhood. Argues from this history that ARFID may be a feeding disorder, although it has mostly been studied alongside eating disorders.
```

### Paper 9/44 — `P-F61132CC3A`
- **paper_id:** `P-F61132CC3A`
- **Title:** Clinical Considerations for Gastrostomy Feeding in Patients with Avoidant Restrictive Food Intake Disorder (ARFID)
- **Authors:** Ellison, Clare, Fuller, Sarah J., Philpot, Ursula, Green, Annabelle et al. (2026) · **Venue:** British Dietetic Association
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `clinical_guideline` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Holds that gastrostomy should not be a first-line intervention or one discipline's decision. Frames the choice through human rights law, asking whether action is necessary and proportionate. It does not cover how to assess a child's capacity.
```

### Paper 10/44 — `P-560FD9C426`
- **paper_id:** `P-560FD9C426`
- **Title:** The Intersection of Disorders of Gut-Brain Interaction With Avoidant/Restrictive Food Intake Disorder
- **Authors:** Weeks I, Abber SR, Thomas JJ, Calabrese S et al. (2023) · **Venue:** Journal of clinical gastroenterology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 47 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
High rates of overlap exist between disorders of gut-brain interaction (DGBI) and eating disorders, for which common interventions conceptually conflict. There is particularly increasing recognition of eating disorders not centered on shape/weight concerns, specifically avoidant/restrictive food intake disorder (ARFID) in gastroenterology treatment settings. The significant comorbidity between disorders of gut-brain interaction (DGBI) and ARFID highlights its importance, with 13–40% of DGBI patients meeting full criteria for or having clinically significant symptoms of ARFID. Notably, exclusion diets may put some patients at risk for developing ARFID and continued food avoidance may perpetuate preexisting ARFID symptoms. In this review, we introduce the provider and researcher to ARFID and describe the possible risk and maintenance pathways between ARFID and DGBI. As DGBI treatment recommendations may put some patients at risk for developing ARFID, we offer recommendations for practical treatment management including evidence-based diet treatments, treatment risk counseling, and routine diet monitoring. When implemented thoughtfully, DGBI and ARFID treatments can be complementary rather than conflicting.

WHAT IS ARFID?:
Avoidant/restrictive food intake disorder (ARFID) differs from other EDs in that it does not involve concerns about body shape or weight3,8 (see Table 1 for comparison of symptoms across various eating disorder diagnoses). ARFID was introduced in the Diagnostic and Statistical Manual of Mental Disorders-fifth edition (DSM-5) and is defined as dietary restriction (reduced overall food intake and/or dietary variety) that results in nutritional deficiency, significant weight loss/inability to gain/grow taller, dependence on supplemental nutrition, and/or impairment in psychosocial functioning.3 ARFID can be diagnosed in the presence of any of these four consequences of dietary restriction, allowing for significant clinician judgment to be used in diagnosis.9Motivations Behind Restriction in ARFIDThree primary presentations, or motivations, of ARFID have been described in the literature: fear of aversive consequences, lack of interest/low appetite; and sensory sensitivity (Table 2).3,8 Fear of aversive consequences is characterized by fear of a negative outcome around eating (e.g., choking, vomiting, abdominal pain, diarrhea).3,8 Lack of interest/low appetite is characterized by forgetting to eat, not feeling interested in/enjoying eating, and/or appetite dysregulation (e.g., early satiation, low hunger).3,8 Sensory sensitivity is characterized by avoidance of specific foods due to hypersensitivity to texture, taste, and/or smell.3,8 Importantly, these motivations are not mutually exclusive, and patients can present with any combination of the three.4,10,11Medical and Psychosocial ConsequencesAvoidant/restrictive eating crosses the diagnostic threshold for ARFID when it causes medical (e.g., nutritional deficiencies, compromised weight status, dependence on supplemental nutrition) and/or psychosocial problems (e.g., inability to maintain relationships or participate in social activities due to restrictive eating). To meet criteria for ARFID, at least one of these consequences must be present (see Box 1 for a summary of each).Nutritional deficiency.Even when individuals with ARFID are eating a sufficient amount of food, limited dietary variety due to food avoidance can lead to nutritional deficiency.3,12 One study in children, adolescents, and young adults found that in comparison to healthy controls, individuals with ARFID symptoms reported a significantly lower dietary intake of vitamins K and B12.12 This study also showed ARFID symptoms were associated with significantly lower protein and vegetable intake, with participants frequently not meeting USDA dietary recommendations for protein (in 76%) and vegetable intake (in 86%).12 However, further research is needed to characterize dietary patterns in ARFID, especially in adults.Compromised weight status.Low body weight is not an essential criterion for nutritional deficiency. Nevertheless, weight loss or failure to gain weight/grow taller can be a co
```

### Paper 11/44 — `P-4097F11422`
- **paper_id:** `P-4097F11422`
- **Title:** Preliminary validation of the pica, ARFID and rumination disorder interview ARFID questionnaire (PARDI-AR-Q)
- **Authors:** Bryant-Waugh R, Stern CM, Dreier MJ, Micali N et al. (2022) · **Venue:** Journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 66 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The Pica, ARFID, and Rumination Disorder Interview (PARDI) is a structured interview that can be used to determine diagnosis, presenting characteristics, and severity across three disorders, including avoidant/restrictive food intake disorder (ARFID). The purpose of this study was to evaluate the psychometric properties of a questionnaire focused specifically on ARFID (PARDI-AR-Q), which has the potential to provide related information with less participant burden. Methods Adolescents and adults (n = 71, ages 14-40 years) with ARFID (n = 42) and healthy control participants (HC, n = 29) completed the PARDI-AR-Q and other measures. A subset of the ARFID group (n = 27) also completed the PARDI interview. Results An exploratory factor analysis of proposed subscale items identified three factors corresponding to the ARFID phenotypes of avoidance based on the sensory characteristics of food, lack of interest in eating or food, and concern about aversive consequences of eating. Further analyses supported the internal consistency and convergent validity of the PARDI-AR-Q subscales, and subscale ratings on the questionnaire showed large and significant correlations (all p-values Conclusions Though replication in larger and more diverse samples is needed, findings provide early support for the validity of the PARDI-AR-Q as a self-report measure for possible ARFID in clinical or research settings.
```

### Paper 12/44 — `P-F6D33758F3`
- **paper_id:** `P-F6D33758F3`
- **Title:** Assessment and Treatment of Avoidant/Restrictive Food Intake Disorder
- **Authors:** Kambanis PE, Thomas JJ (2023) · **Venue:** Current psychiatry reports
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 46 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose of review To review the literature pertaining to the assessment and treatment of avoidant/restrictive food intake disorder (ARFID) ten years following its introduction to DSM-5. Recent findings Several structured clinical interviews for assessing ARFID have been developed, each with its own strengths and limitations. There is no clear leading self-report measure for tracking treatment progress and outcome in ARFID. Medical assessment is comprised of examining anthropometrics, vitamin deficiencies, and other comorbidities. To date, several studies have reported on cognitive behavioral therapy, family-based treatment, and other approaches to the treatment of ARFID. These treatments appear promising; however, they rely on data from clinical case series and very small randomized controlled trials. Several promising assessments and treatments for ARFID are in the early stages of research. Yet, controversies remain. These include (a) overlap with criteria for pediatric feeding disorder; (b) the optimal method for assessing nutrient deficiencies; (c) disciplines involved in treatment. Future research innovation is necessary to improve the psychometric properties of ARFID assessments and evaluate treatment efficacy with larger samples and randomized designs.
```

### Paper 13/44 — `P-DFC8D3FE15`
- **paper_id:** `P-DFC8D3FE15`
- **Title:** Characteristics of outpatients diagnosed with the selective/neophobic presentation of avoidant/restrictive food intake disorder
- **Authors:** Zickgraf HF, Murray HB, Kratz HE, Franklin ME (2019) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `phenomenology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 59 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Although Avoidant/Restrictive Food Intake Disorder (ARFID) has existed since the publication of DSM-5 in 2013, research on the descriptive psychopathology of treatment-seeking patients with formal ARFID diagnoses is sparse, and limited to tertiary eating disorder-focused treatment settings where most patients present with weight loss/malnutrition. In these settings, the selective/neophobic symptom presentation is rare compared to other primary eating restrictions. We aimed provide initial descriptive psychopathology of ARFID primary selective/neophobic symptom presentation in an outpatient setting, and to explore the prevalence of the core ARFID symptoms and clinical differences among patients meeting criteria based on weight/nutritional symptoms versus psychosocial impairment only. Method We reviewed the charts of 22 consecutive outpatients diagnosed with ARFID caused by selective/neophobic eating, and describe symptoms, impairment, illness trajectory, and demographic features. Patients who met ARFID criteria because of weight loss/nutritional problems were compared to those who met for psychosocial impairment only on demographic and clinical characteristics. Results Patients were predominantly male (81.8%) and school-aged (4-11 years). 81.8% had no weight/nutritional symptoms documented by a medical provider. All met criteria for significant psychosocial impairment. There were few differences between patients who did versus did not meet weight loss/nutritional criteria for ARFID; they differed only in age and in the presence of appetite disturbances consistent with another proposed presentation of ARFID. Discussion These results provide novel data on the clinical characteristics of individuals who present with a primary presentation of selective/neophobic ARFID, including support for psychosocial impairment as sufficient for fulfilling ARFID criterion A.
```

### Paper 14/44 — `P-44777F667B`
- **paper_id:** `P-44777F667B`
- **Title:** Rethinking Screening, and Considering Cross-Cultural Similarities and Differences in the Clinical Presentation of Avoidant/Restrictive Food Intake Disorder (ARFID): A Commentary Building Upon Presseller et al. (2024)
- **Authors:** Mulkens S (2025) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `anthropology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Avoidant/restrictive food intake disorder (ARFID) is increasingly recognized globally, yet its clinical presentation may vary across cultures. This commentary highlights the importance of considering cultural context in the assessment of ARFID. We begin by reflecting on a study by Presseller et al. which examines the utility of the nine-item ARFID screen (NIAS) in a large Swedish sample, finding that the NIAS alone may not adequately differentiate ARFID from eating disorders driven by shape/weight concerns. Building upon this, we broaden the discussion to include the potential comorbidity of ARFID and other eating disorders driven by weight/shape concern, which also requires additional assessment. Furthermore, we explore potential cross-cultural similarities and differences in ARFID presentation, drawing on clinical experience in the Netherlands, Europe, and globally. Factors such as cultural norms surrounding eating, the acceptability of expressing feeding difficulties, and food availability itself may all influence how ARFID manifests. A deeper understanding of these cultural nuances is essential for accurate diagnosis, culturally sensitive treatment approaches, and ultimately, improved outcomes for individuals with ARFID worldwide. The nuanced interplay of cultural factors and diagnostic tools underscores the imperative for tailored approaches in addressing ARFID across diverse populations.
```

### Paper 15/44 — `P-D71B7F7B6C`
- **paper_id:** `P-D71B7F7B6C`
- **Title:** Avoidant/restrictive food intake disorder differs from anorexia nervosa in delay discounting
- **Authors:** Stern CM, McPherson I, Dreier MJ, Coniglio K et al. (2024) · **Venue:** Journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Avoidant/restrictive food intake disorder (ARFID) and anorexia nervosa (AN) are the two primary restrictive eating disorders; however, they are driven by differing motives for inadequate dietary intake. Despite overlap in restrictive eating behaviors and subsequent malnutrition, it remains unknown if ARFID and AN also share commonalities in their cognitive profiles, with cognitive alterations being a key identifier of AN. Discounting the present value of future outcomes with increasing delay to their expected receipt represents a core cognitive process guiding human decision-making. A hallmark cognitive characteristic of individuals with AN (vs. healthy controls [HC]) is reduced discounting of future outcomes, resulting in reduced impulsivity and higher likelihood of favoring delayed gratification. Whether individuals with ARFID display a similar reduction in delay discounting as those with AN (vs. an opposing bias towards increased delay discounting or no bias) is important in informing transdiagnostic versus disorder-specific cognitive characteristics and optimizing future intervention strategies. Method To address this research question, 104 participants (ARFID: n = 57, AN: n = 28, HC: n = 19) completed a computerized Delay Discounting Task. Groups were compared by their delay discounting parameter (ln)k. Results Individuals with ARFID displayed a larger delay discounting parameter than those with AN, indicating steeper delay discounting (M ± SD = -6.10 ± 2.00 vs. -7.26 ± 1.73, p = 0.026 [age-adjusted], Hedges' g = 0.59), with no difference from HC (p = 0.514, Hedges' g = -0.35). Conclusion Our findings provide a first indication of distinct cognitive profiles among the two primary restrictive eating disorders. The present results, together with future research spanning additional cognitive domains and including larger and more diverse samples of individuals with ARFID (vs. AN), will contribute to identifying maintenance mechanisms that are unique to each disorder as well as contribute to the optimization and tailoring of treatment strategies across the spectrum of restrictive eating disorders.
```

### Paper 16/44 — `P-9C34113747`
- **paper_id:** `P-9C34113747`
- **Title:** The factor structure and validity of a diagnostic interview for avoidant/restrictive food intake disorder in a sample of children, adolescents, and young adults
- **Authors:** Cooper-Vince CE, Nwaka C, Eddy KT, Misra M et al. (2022) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective There is a paucity of validated diagnostic interviews for avoidant/restrictive food intake disorder (ARFID) to aid identification and classification of cases for both clinical and research purposes. To evaluate the factor structure, construct validity, and criterion validity of the Pica ARFID and Rumination Disorder Interview (PARDI; ARFID module), we administered the PARDI to 129 children and adolescents ages 9-23 years (M = 16.1) with ARFID (n = 84), subclinical ARFID (n = 11), and healthy controls (n = 34). Method We used exploratory factor analysis to examine the factor structure of the PARDI in children, adolescents, and young adults with an ARFID diagnosis, the Kruskal-Wallis analysis of variance and Spearman correlations to test the construct validity of the measure, and non-parametric receiver operating characteristic curves to evaluate the criterion validity of the PARDI. Results Exploratory factor analysis yielded a 3-factor structure: (1) concern about aversive consequences of eating, (2) low appetite/low interest in food, and (3) sensory sensitivity. Participants with ARFID demonstrated significantly higher levels of sensory sensitivity, low appetite/low-food interest, and concern about aversive consequences of eating symptoms relative to control participants. The construct validity for each PARDI subscale was supported and clinical cutoffs for the low appetite/low interest in food (1.1) and sensory sensitivity subscales (0.6) were established. Discussion These data present evidence for the factor structure and validity of the PARDI diagnostic interview for diagnosing ARFID in children, adolescents, and young adults, supporting the use of this tool to facilitate ARFID clinical assessment and research. Public significance Due to the paucity of validated diagnostic interviews for avoidant/restrictive food intake disorder (ARFID), we evaluated the factor structure and validity of the Pica ARFID and Rumination Disorder Interview (ARFID module). Findings suggest that the interview assesses 3 components of ARFID: concern about aversive consequences of eating, low-appetite, and sensory sensitivity, and that clinical threshold scores on the latter two subscales can be used to advance ARFID assessment.
```

### Paper 17/44 — `P-E0F3CD67F9`
- **paper_id:** `P-E0F3CD67F9`
- **Title:** Development of the Pica, ARFID, and Rumination Disorder Interview, a multi-informant, semi-structured interview of feeding disorders across the lifespan: A pilot study for ages 10-22
- **Authors:** Bryant-Waugh R, Micali N, Cooke L, Lawson EA et al. (2019) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 157 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Avoidant/restrictive food intake disorder (ARFID), pica, and rumination disorder (RD) were added to the revised DSM-5 Feeding and Eating Disorders chapter in 2013. We developed a structured interview-the Pica, ARFID, and Rumination Disorder Interview (PARDI)-to assess the presence and severity of these diagnoses for evaluation and treatment planning in clinical and research settings. Here, we describe the development of the PARDI and provide a preliminary report on feasibility, acceptability, reliability, and validity in relation to ARFID. Method We created an initial item pool from existing measures of similar constructs and clinical experience. The PARDI includes items assessing the level of endorsement and overall severity of common ARFID features organized into profiles (i.e., sensory sensitivity, lack of interest in eating, and fear of aversive consequences) and algorithms for diagnosing ARFID, pica, and RD. We collected initial psychometric data from participants (10-22 years) with ARFID (n = 39), clinically significant avoidant/restrictive eating (n = 8), and healthy controls (n = 10). Results On average, the PARDI took 39 min to complete and was acceptable to participants. All subscales achieved internal consistency greater ≥0.77, and inter-rater reliability for the ARFID diagnosis was moderate (κ = 0.75). Individuals with ARFID scored significantly higher than healthy controls on ARFID severity and ARFID profiles. Discussion The PARDI appears acceptable to respondents and preliminary evidence of reliability and validity has been demonstrated in an initial sample. Larger-scale validation studies are currently underway. The PARDI is freely available to clinicians and researchers.
```

### Paper 18/44 — `P-3A388B3B7C`
- **paper_id:** `P-3A388B3B7C`
- **Title:** How genetic analysis may contribute to the understanding of avoidant/restrictive food intake disorder (ARFID)
- **Authors:** Kennedy HL, Dinkler L, Kennedy MA, Bulik CM et al. (2022) · **Venue:** Journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Avoidant/restrictive food intake disorder (ARFID) was introduced in the fifth edition of the Diagnostic and Statistical Manual of Mental Disorders (DSM-5). Unlike anorexia nervosa, ARFID is characterised by avoidant or restricted food intake that is not driven by weight or body shape-related concerns. As with other eating disorders, it is expected that ARFID will have a significant genetic risk component; however, sufficiently large-scale genetic investigations are yet to be performed in this group of patients. This narrative review considers the current literature on the diagnosis, presentation, and course of ARFID, including evidence for different presentations, and identifies fundamental questions about how ARFID might fit into the fluid landscape of other eating and mental disorders. In the absence of large ARFID GWAS, we consider genetic research on related conditions to point to possible features or mechanisms relevant to future ARFID investigations, and discuss the theoretical and clinical implications an ARFID GWAS. An argument for a collaborative approach to recruit ARFID participants for genome-wide association study is presented, as understanding the underlying genomic architecture of ARFID will be a key step in clarifying the biological mechanisms involved, and the development of interventions and treatments for this serious, and often debilitating disorder.
```

### Paper 19/44 — `P-C011B5FBB4`
- **paper_id:** `P-C011B5FBB4`
- **Title:** What do we know about the epidemiology of avoidant/restrictive food intake disorder in children and adolescents? A systematic review of the literature
- **Authors:** Sanchez-Cerezo J, Nagularaj L, Gledhill J, Nicholls D (2023) · **Venue:** European eating disorders review : the journal of the Eating Disorders Association
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 143 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Avoidant/restrictive food intake disorder (ARFID) was a new diagnosis in DSM-5. This systematic review explores what is known to date about the epidemiology of ARFID in children and adolescents. Method Embase, Medline and PsycInfo were used to identify studies meeting inclusion criteria. PRISMA guidelines were followed. Results Thirty studies met inclusion criteria, with most coming from specialised eating disorder services where prevalence rates were 5%-22.5%. Three studies from specialist feeding clinics showed the highest prevalence rates, ranging from 32% to 64%. Studies from non-clinical samples reported ARFID prevalence estimates ranging from 0.3% to 15.5%. One study, using national surveillance methodology, reported the incidence of ARFID in children and adolescents reaching clinical care to be 2.02 per 100,000 patients. Psychiatric comorbidity was common, especially anxiety disorders (9.1%-72%) and autism spectrum disorder (8.2%-54.75%). Conclusion The current literature on the epidemiology of ARFID in children and adolescents is limited. Studies are heterogeneous with regard to setting and sample characteristics, with a wide range of prevalence estimates. Further studies, especially using surveillance methodology, will help to better understand the nature of this disorder and estimate clinical service needs.
```

### Paper 20/44 — `P-47CA14422C`
- **paper_id:** `P-47CA14422C`
- **Title:** Avoidant/Restrictive Food Disorder (ARFID), Food Neophobia, Other Eating-Related Behaviours and Feeding Practices among Children with Autism Spectrum Disorder and in Non-Clinical Sample: A Preliminary Study
- **Authors:** Kozak A, Czepczor-Bernat K, Modrzejewska J, Modrzejewska A et al. (2023) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with autism spectrum disorder)
- **Discipline Hint:** `public_health` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Previous research shows that children with autism spectrum disorder (ASD) may experience several difficulties-including those related to eating-and this area of research needs to be explored further. This study had two main objectives: (1) comparison of the clinical (autism spectrum disorder) and non-clinical sample of children in terms of avoidant/restrictive food disorder, food neophobia, other eating-related behaviours and feeding practices; (2) assessment of selected predictors of food neophobia. The final sample included 54 children and parents from the clinical sample (ASD) and 51 from the non-clinical sample. Parents completed: the autism spectrum rating scales (ASRS), the eating disorders in youth questionnaire (EDY-Q), the children food neophobia scale (CFNS), the child eating behaviour questionnaire (CEBQ), the child feeding questionnaire (CFQ), and a socio-demographic survey. Our analysis allowed us to partially confirm the first hypothesis since the clinical sample (vs. the non-clinical group) had significantly higher scores in such variables as (a) avoidant/restrictive food disorder (ARFID), (b) food neophobia, (c) other eating-related behaviours: emotional under-eating, desire to drink, food fussiness, (d) feeding practices: pressure to eat. Moreover, our analysis of predictors of food neophobia in the clinical and non-clinical samples also allowed us to partially confirm the second hypothesis because it turned out that only in the clinical sample (vs. the non-clinical sample) were the predictors significantly associated with food neophobia, but only two of them (food fussiness and selective eating). In conclusion, our study showed that children with ASD (compared to children without this diagnosis) experience increased difficulties in eating behaviours, and their parents present a stronger intensity of the feeding practice based on pressure to eat. This study showed that feeding problems for children in the ASD sample are a significant problem, and it is still worth exploring this area in research.
```

### Paper 21/44 — `P-26FD8B710B`
- **paper_id:** `P-26FD8B710B`
- **Title:** A systematic scoping review of diagnostic validity in avoidant/restrictive food intake disorder
- **Authors:** Strand M, von Hausswolff-Juhlin Y, Welch E (2019) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 43 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Avoidant/restrictive food intake disorder (ARFID) was introduced as a new diagnosis in the DSM-5. This systematic scoping review explores how ARFID as a diagnostic entity is conceptualized in the research literature and evaluates the diagnostic validity according to the Feighner criteria. Method A systematic scoping review of papers on ARFID in PubMed/MEDLINE and Web of Science was undertaken, following PRISMA and Joanna Briggs Institute guidelines. Results Fifty-one original research publications, 23 reviews and commentaries, and 20 case reports were identified. The use of ARFID as a conceptual category varies significantly within this literature. At this time, the ARFID diagnosis does not fulfil the Feighner criteria for evaluating the validity of diagnostic constructs, the most urgent problem being the demarcation toward other disorders. A three-dimensional model-lack of interest in food, selectivity based on sensory sensitivity, and fear of aversive consequences-is gaining support in the research literature. Discussion The introduction of the ARFID diagnosis has undoubtedly increased the recognition of a previously largely neglected group of patients. However, this article points to an inability of the current DSM-5 diagnostic criteria to ensure optimal diagnostic validity, which risks making them less useful in clinical practice and in epidemiological research. To increase the conceptual validity of the ARFID construct, several possible alterations to the current diagnostic criteria are suggested, including a stronger emphasis of the three identified subdomains and further clarifying the boundaries of ARFID.
```

### Paper 22/44 — `P-429770E408`
- **paper_id:** `P-429770E408`
- **Title:** Development of a brief cognitive-behavioral treatment for avoidant/restrictive food intake disorder in the context of disorders of gut-brain interaction: Initial feasibility, acceptability, and clinical outcomes
- **Authors:** Burton Murray H, Weeks I, Becker KR, Ljótsson B et al. (2023) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 34 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Background:Avoidant/restrictive food intake disorder (ARFID) symptoms are common (up to 40%) among adults with disorders of gut-brain interaction (DGBI), but treatments for this population (DGBI + ARFID) have yet to be evaluated. We aimed to identify initial feasibility, acceptability, and clinical effects of an exposure-based cognitive-behavioral treatment (CBT) for adults with DGBI + ARFID.Methods:Patients (N=14) received CBT as part of routine care in an outpatient gastroenterology clinic. A two-part investigation of the CBT included a retrospective evaluation of patients who were offered a flexible (8–10) session length and an observational prospective study of patients who were offered eight sessions. Feasibility benchmarks were ≥75% completion of sessions, quantitative measures (for treatment completers), and qualitative interviews. Acceptability was assessed with a benchmark of ≥70% patients reporting a pos-treatment satisfaction scores ≥3 on 1–4 scale and with post-treatment qualitative interviews. Mixed model analysis explored signals of improvement in clinical outcomes.Results:All feasibility and acceptability benchmarks were achieved (and qualitative feedback revealed high satisfaction with the treatment and outcomes). There were improvements in clinical outcomes across treatment (all p’s<.0001) with large effects for ARFID fear (−78%; Hedge’s g=1.5; 95% CI=0.6, 2.5) and gastrointestinal-specific anxiety (−42%; Hedge’s g=1.0; 95% CI=0.5, 16). Among those who needed to gain weight (n=10), 94%−103% of expected weight gain goals were achieved.Discussion:Initial development and testing of a brief 8-session CBT protocol for DGBI + ARFID showed high feasibility, acceptability, and promising clinical improvements. Findings will inform an NIH Stage 1B randomized control trial.

INTRODUCTION:
Cognitive-behavioral treatments (CBTs) for avoidant/restrictive food intake disorder (ARFID) have been pilot tested showing improvements in ARFID symptom severity with 47–80% remission rates (Dumont et al., 2019; Thomas et al., 2021; Thomas et al., 2020). CBT for ARFID protocols have been created in outpatient feeding and eating disorder clinics, but have yet to be adapted to other clinic settings or populations. Due to emerging research suggesting that a significant subset of patients with medical conditions can develop ARFID, there is an opportunity to develop CBT approaches for ARFID in the context of these conditions and their treatment settings.Disorders of gut-brain interaction (DGBI; also known as functional gastrointestinal disorders; Drossman 2016) are characterized by gastrointestinal symptoms without underlying structural abnormalities (i.e., no cancer, ulcers) and affect approximately 40% of adults (Sperber et al., 2021). Food avoidance via exclusion diets is commonly self-initiated or prescribed for patients with DGBI (Atkins et al., in press; Lenhart et al., 2018; Manning & Biesiekierski, 2018). While food avoidance may be adaptive, helpful, and non-problematic for some DGBI patients, a significant subset may develop nutritional and/or quality of life impairments crossing the line into ARFID (Burton Murray & Staller, 2021). In fact, ARFID symptoms have been identified in 13–40% of adults with DGBI (Burton Murray, Bailey, et al., 2020; Burton Murray, Jehangir, et al., 2020; Burton Murray, Kuo, et al., 2021; Burton Murray, Rao, et al., 2022; Burton Murray, Riddle, et al., 2022; Harer et al., 2018) and have been significantly associated with a history of using exclusion diets (Atkins et al., in press). While CBT approaches have demonstrated efficacy for DGBI (Keefer et al. 2022; Laird et al. 2016), they do not directly address food avoidance/restriction in the context of DGBI.CBTs for ARFID primarily include exposure and response prevention principles to systematically expose patients to avoided foods, food amounts, and/or eating-related situations. Some CBTs for DGBI have also included exposure and response prevention to varying degrees (some protocols as a primary component; Craske et al. 2011; Lalouni et al. 2021; Ljótsson et al. 2014) and others as one component of many (Hunt et al. 2009; Lackner et al. 2018
```

### Paper 23/44 — `P-26651C607A`
- **paper_id:** `P-26651C607A`
- **Title:** Avoidant/Restrictive Food Intake Disorder: a Three-Dimensional Model of Neurobiology with Implications for Etiology and Treatment
- **Authors:** Thomas JJ, Lawson EA, Micali N, Misra M et al. (2017) · **Venue:** Current psychiatry reports
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 268 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose of review DSM-5 defined avoidant/restrictive food intake disorder (ARFID) as a failure to meet nutritional needs leading to low weight, nutritional deficiency, dependence on supplemental feedings, and/or psychosocial impairment. We summarize what is known about ARFID and introduce a three-dimensional model to inform research. Recent findings Because ARFID prevalence, risk factors, and maintaining mechanisms are not known, prevailing treatment approaches are based on clinical experience rather than data. Furthermore, most ARFID research has focused on children, rather than adolescents or adults. We hypothesize a three-dimensional model wherein neurobiological abnormalities in sensory perception, homeostatic appetite, and negative valence systems underlie the three primary ARFID presentations of sensory sensitivity, lack of interest in eating, and fear of aversive consequences, respectively. Now that ARFID has been defined, studies investigating risk factors, prevalence, and pathophysiology are needed. Our model suggests testable hypotheses about etiology and highlights cognitive-behavioral therapy as one possible treatment.
```

### Paper 24/44 — `P-2416344D6A`
- **paper_id:** `P-2416344D6A`
- **Title:** Chinese Version of the Nine Item ARFID Screen: Psychometric Properties and Cross-Cultural Measurement Invariance
- **Authors:** He J, Zickgraf HF, Ellis JM, Lin Z et al. (2021) · **Venue:** Assessment
- **Relevance (Agent 2.5):** `manifestation_subtopic` (52.0/100 — Single-language psychometric scale translation/adaptation)
- **Discipline Hint:** `anthropology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 34 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective: The current study aimed to provide initial psychometric evidence for a Chinese version of the Nine-Item ARFID Screen (C-NIAS), which measures the symptoms of avoidant/restrictive food intake disorder (ARFID), including picky eating, poor appetite/limited interest in eating, and fear of aversive consequences from eating. Method: The NIAS was translated into Chinese according to standard procedures. A total of 1,069 college students from mainland China responded to the C-NIAS. The factor structure was confirmed using confirmatory factor analysis. Convergent and divergent validity were assessed using regression analyses. Finally, measurement invariance was tested, and latent mean differences were compared, between Chinese and American college samples. Results: The measure's original three-factor structure was confirmed. Strong measurement invariance between college samples of the United States and China was supported, and Chinese students had significantly higher latent mean scores on all three factors. The subscales showed the expected patterns of correlations with other validity constructs. Conclusions: The C-NIAS shows good psychometric characteristics and holds promise to facilitate much-needed research on subclinical symptoms of this understudied eating disorder in Chinese-speaking adult populations. Moreover, Chinese college students demonstrate greater potential ARFID symptomatology than American counterparts. More attention to ARFID should be called for in China.
```

### Paper 25/44 — `P-9F67E852B3`
- **paper_id:** `P-9F67E852B3`
- **Title:** Avoidant/restrictive food intake disorder: Psychopathological similarities and differences in comparison to anorexia nervosa and the general population
- **Authors:** Cañas L, Palma C, Molano AM, Domene L et al. (2021) · **Venue:** European eating disorders review : the journal of the Eating Disorders Association
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside anorexia nervosa)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 42 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Avoidant/restrictive food intake disorder (ARFID) categorises patients with selective and/or restrictive eating patterns in the absence of distorted cognition concerning weight, food, and body image. Objective To examine the sociodemographic and clinical profile of patients with ARFID in comparison to those with anorexia nervosa (AN) and to a non-clinical group (NCG). Method A descriptive, observational, comparative study made up of three groups (ARFID, AN and NCG). Ninety-nine children and adolescents were analyzed by means of a semi-structured diagnostic interview and questionnaires on depression, anxiety, clinical fears and general psychopathology. Results The ARFID group was significantly younger (10.8 vs. 14.1 years of age), with a greater proportion of males (60.6% vs. 6.1%), an earlier onset of illness (6.2 vs. 13.4 years of age), and a longer period of evolution of the illness (61.2 vs. 8.4 months) compared to the AN group. Clinically, patients with ARFID showed greater medical (42.4% vs. 12.1%) and psychiatric (81.8% vs. 33.3%) comorbidity-assessed with a semi-structured diagnostic interview-greater clinical fear (p Conclusions ARFID is a serious disorder with a significant impact on the physical and mental health of the pediatric population. Likewise, some of these physical and mental conditions may be a risk factor in developing ARFID. Attention problems and clinical fears in ARFID, and the greater presence of internalised symptoms in AN, were the main differences found in the psychopathological profiles.
```

### Paper 26/44 — `P-0DC67417A7`
- **paper_id:** `P-0DC67417A7`
- **Title:** Neural Response to Food Cues in Avoidant/Restrictive Food Intake Disorder
- **Authors:** Thomas JJ, Holsen L, Van De Water AL, Becker KR et al. (2025) · **Venue:** JAMA network open
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance The neurobiology of avoidant/restrictive food intake disorder (ARFID) is poorly understood. Objective To evaluate whether individuals with ARFID exhibit disruptions in fear, appetite, and disgust brain regions compared with healthy control (HC) participants when shown images of food and objects. Design, setting, and participants In this case-control study conducted from July 2016 to January 2021, children, adolescents, and young adults completed structured interviews and a validated functional magnetic resonance imaging (fMRI) food cue paradigm. The study was conducted at a single academic medical center. Data analysis was conducted from April 2023 to August 2024. Exposures Presence vs absence of ARFID and its phenotypes (ARFID-fear, ARFID-lack of interest in eating, ARFID-sensory sensitivity); pictures of food vs objects during fMRI food cue paradigm. Main outcomes and measures Blood oxygenation level-dependent activation in regions of interest (ROIs; amygdala, hypothalamus, insula, anterior cingulate cortex [ACC]) and the whole brain. Results Participants were 110 children, adolescents, and young adults with full or subthreshold ARFID (75 participants; mean [SD] age, 16.2 [3.8] years; 41 [55%] female) and age-matched HC participants (35 participants; mean [SD] age, 17.3 [4.0] years; 27 [69%] female) recruited for studies of the neurobiology of ARFID and restrictive eating disorders. Participants with ARFID demonstrated greater activation than HC participants of the ACC (mean difference, 0.48 [95% CI, 0.19 to 0.77]; P = .009), sensory association cortex (mean difference on left side, 0.54 [95% CI, 0.29 to 0.79]; P = .005; right side, 0.52 [95% CI, 0.28 to 0.76]; P = .02), and supplementary motor cortex (mean difference, 0.81 [95% CI, 0.47 to 1.15]; P = .04). The ARFID-fear group showed greater amygdala activation vs HC (mean difference, 0.49 [95% CI, 0.16 to 0.82]; P = .04), and greater lack of interest was associated with lower hypothalamus activation in the ARFID-lack of interest group (r = -0.38 [95% CI, -0.69 to -0.11]; P = .03). The ARFID-sensory sensitivity group did not show greater insula activation vs HC but showed greater activation of the ACC (mean difference, 0.48 [95% CI, 0.22 to 0.74]; P = .005) and somatosensory cortex (mean difference on left side, 0.60 [95% CI, 0.33-0.87]; P = .001; right side, 0.54 [95% CI, 0.29 to 0.80]; P = .03). Conclusions and relevance Results indicate generalized hyperactivation of ACC, sensory association cortex, and supplementary motor cortex in response to visual food stimuli in children, adolescents, and young adults with ARFID, suggesting a novel neurobiological circuit associated with this disorder. Activation appears consistent with ARFID phenotypic rationales for food avoidance, with hyperactivation of fear regions in ARFID-fear and hypoactivation of appetite regions with increasing ARFID-lack of interest severity.
```

### Paper 27/44 — `P-5D93EED3F5`
- **paper_id:** `P-5D93EED3F5`
- **Title:** Clinical characteristics, treatment course and outcome of adults treated for avoidant/restrictive food intake disorder (ARFID) at a tertiary care eating disorders program
- **Authors:** MacDonald DE, Liebman R, Trottier K (2024) · **Venue:** Journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 37 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundAvoidant/restrictive food intake disorder (ARFID) is now recognized as a feeding/eating disorder that affects individuals across the lifespan, but research on ARFID in general and particularly in adults remains limited. The purpose of this study was to describe the demographic and clinical characteristics of adults with ARFID seeking treatment at a tertiary care eating disorders program, and to describe the course and outcomes of treatment at three levels of care—inpatient, intensive outpatient, and outpatient individual therapy.MethodThis retrospective chart review study examined the charts of 42 patients who received treatment for ARFID between April 2020 and March 2023. Following diagnostic assessment, patients were referred to either inpatient treatment, intensive outpatient treatment, or outpatient individual therapy. All three levels of care involved individual cognitive behaviour therapy. Inpatients typically transitioned to one of the outpatient treatments as part of a continuous care plan. We examined demographic and clinical characteristics, treatment length and completion, and changes in key indicators during treatment.ResultsPatients were diverse with respect to demographics (e.g., 62% cisgender women; 21% cisgender men; 17% transgender, non-binary, or other gender) and comorbid concerns (e.g., 43% had neurodevelopmental disorders; > 50% had mood and anxiety disorders; 40% had posttraumatic stress disorder [PTSD]; 35% had medical conditions impacting eating/digestion). Most patients presented with more than one ARFID maintaining mechanism (i.e., lack of appetite/interest, sensory sensitivities, and/or fear of aversive consequences of eating). Treatment completion rates and outcomes were good. On average, patients showed significant improvement in impairment related to their eating disorder, and those who were underweight significantly improved on BMI and were not underweight at end of treatment.DiscussionThese findings add to the literature by indicating that ARFID patients are commonly male or have diverse gender identities, and have high rates of neurodevelopmental, mood, anxiety, and gastrointestinal disorders. We also found high rates of PTSD. The findings show promise for treatment outcomes across the continuum of care. Next steps in ARFID treatment and research include incorporating ARFID-specific assessments into routine care, and ongoing research investigating the efficacy and effectiveness of treatments such as CBT-AR.

BACKGROUND:
Avoidant/restrictive food intake disorder (ARFID) is characterized by inadequate food intake that is associated with significant physical and/or psychosocial consequences and is not due to weight or shape concerns. Rather, in ARFID, food avoidance and/or restriction is related to lack of appetite or interest in eating, sensory aversions (i.e., related to the taste, texture, odor, or appearance of food), and/or fear of aversive consequences of eating (e.g., choking, vomiting) [1]. Individuals with ARFID are often significantly underweight, may have substantial nutritional deficiencies, and may be dependent on oral supplements or tube feeding [1]. ARFID was previously classified as a feeding/eating disorder limited to infancy and early childhood [2]. More recently, it has become clear that ARFID can affect individuals across the age spectrum, from early childhood to adulthood. As a result of this increased recognition in older youth and adults, the diagnostic criteria for ARFID were revised in the Diagnostic and Statistical Manual of Mental Disorders, fifth edition (DSM-5) to reflect that the illness can occur across the lifespan [1]. Epidemiological research on ARFID is in its infancy, and there has been significant methodological and sampling variability between the studies to date, meaning the true prevalence of ARFID in the general population and in clinical settings is not yet known [3]. In the ten years since the DSM-5 formally recognized ARFID as affecting individuals of all ages, clinical recognition and research on assessment, classification, and treatment has grown, yet remains limited, particularly in adults.A systemic scoping review that include
```

### Paper 28/44 — `P-2B66EF973A`
- **paper_id:** `P-2B66EF973A`
- **Title:** Prevalence and characteristics of avoidant/restrictive food intake disorder in a cohort of young patients in day treatment for eating disorders
- **Authors:** Nicely TA, Lane-Loney S, Masciulli E, Hollenbeak CS et al. (2014) · **Venue:** Journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 246 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Avoidant/Restrictive Food Intake Disorder (ARFID) is a "new" diagnosis in the recently published DSM-5, but there is very little literature on patients with ARFID. Our objectives were to determine the prevalence of ARFID in children and adolescents undergoing day treatment for an eating disorder, and to compare ARFID patients to other eating disorder patients in the same cohort. Methods A retrospective chart review of 7-17 year olds admitted to a day program for younger patients with eating disorders between 2008 and 2012 was performed. Patients with ARFID were compared to those with anorexia nervosa, bulimia nervosa, and other specified feeding or eating disorder/unspecified feeding or eating disorder with respect to demographics, anthropometrics, clinical symptoms, and psychometric testing, using Chi-square, ANOVA, and post-hoc analysis. Results 39/173 (22.5%) patients met ARFID criteria. The ARFID group was younger than the non-ARFID group and had a greater proportion of males. Similar degrees of weight loss and malnutrition were found between groups. Patients with ARFID reported greater fears of vomiting and/or choking and food texture issues than those with other eating disorders, as well as greater dependency on nutritional supplements at intake. Children's Eating Attitudes Test scores were lower for children with than without ARFID. A higher comorbidity of anxiety disorders, pervasive developmental disorder, and learning disorders, and a lower comorbidity of depression, were found in those with ARFID. Conclusions This study demonstrates that there are significant demographic and clinical characteristics that differentiate children with ARFID from those with other eating disorders in a day treatment program, and helps substantiate the recognition of ARFID as a distinct eating disorder diagnosis in the DSM-5.
```

### Paper 29/44 — `P-B2D144D997`
- **paper_id:** `P-B2D144D997`
- **Title:** Anticipatory and consummatory pleasure in avoidant/restrictive food intake disorder
- **Authors:** Dolan SC, Kambanis PE, Stern CM, Becker KR et al. (2023) · **Venue:** Journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `philosophical_conceptual` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Recent research suggests that individuals with eating disorders (EDs) report elevated anhedonia, or loss of pleasure. Although individuals with avoidant/restrictive food intake disorder (ARFID) often express that they do not look forward to eating, it is unclear whether they experience lower pleasure than those without EDs. Thus, identifying whether individuals with ARFID experience anhedonia may yield important insights that inform clinical conceptualization and treatment. Methods A sample of 71 participants ages 10-23 with full and subthreshold ARFID and 33 healthy controls (HCs) completed the Pica, ARFID, and Rumination Disorder Interview, a diagnostic interview to assess ARFID profile severity (lack of interest in food, sensory sensitivity, fear of aversive consequences) and the Temporal Experience of Pleasure Scale (TEPS), a self-report measure of consummatory and anticipatory pleasure. Statistical analyses were performed using the full TEPS and also the TEPS with food-related items removed. Results The ARFID group reported significantly lower anticipatory and consummatory pleasure compared to HCs, but these differences were no longer significant after controlling for depression, nor after removing food items from the TEPS. Within the ARFID sample, greater ARFID severity was associated with lower anticipatory pleasure across analyses, and greater endorsement of the lack of interest in food profile was related to lower anticipatory pleasure. ARFID severity was also associated with lower consummatory pleasure using the full TEPS, but this relationship was no longer significant with food items removed. Conclusions These results provide initial evidence for lower pleasure before potentially pleasurable events in individuals with more severe ARFID, particularly those with the lack of interest phenotype. Our findings also suggest that depression is likely to contribute low pleasure in this population. Future research should seek to further characterize how dimensions of pleasure relate to the maintenance and treatment of ARFID symptoms.
```

### Paper 30/44 — `P-564330A03A`
- **paper_id:** `P-564330A03A`
- **Title:** A scoping review of psychological interventions and outcomes for avoidant and restrictive food intake disorder (ARFID)
- **Authors:** Willmott E, Dickinson R, Hall C, Sadikovic K et al. (2024) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 56 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective This scoping review identifies and describes psychological interventions for avoidant restrictive food intake disorder (ARFID) and summarizes how outcomes are measured across such interventions. Method Five databases (Cochrane, Embase, Medline, PsycInfo, Web of Science) were searched up to December 22, 2022. Studies were included if they reported on psychological interventions for ARFID. Studies were excluded if participants did not have an ARFID diagnosis and if psychological interventions were not delivered or detailed. Results Fifty studies met inclusion criteria; almost half were single-case study designs (23 studies) and most studies reported on psychological interventions for children and adolescents with ARFID (42 studies). Behavioral interventions (16 studies), cognitive-behavioral therapy (10 studies), and family therapy (5 studies), or combinations of these therapeutic approaches (19 studies) were delivered to support patients with ARFID. Many studies lacked validated measures, with outcomes most commonly assessed via physical health metrics such as weight. Discussion This review provides a comprehensive summary of psychological interventions for ARFID since its introduction to the DSM-5. Across a range of psychological interventions and modalities for ARFID, there were common treatment components such as food exposure, psychoeducation, anxiety management, and family involvement. Currently, studies reporting on psychological interventions for ARFID are characterized by small samples and high levels of heterogeneity, including in how outcomes are measured. Based on reviewed studies, we outline suggestions for clinical practice and future research. Public significance Avoidant restrictive food intake disorder (ARFID) is an eating disorder characterized by avoidance or restriction of food due to fear, sensory sensitivities, and/or a lack of interest in food. We reviewed the literature on psychological interventions for ARFID and the outcomes used to measure change. Several psychological interventions have been developed and applied to patients with ARFID. Outcome measurement varies widely and requires further development and greater consensus.
```

### Paper 31/44 — `P-B1B4FEC890`
- **paper_id:** `P-B1B4FEC890`
- **Title:** Prevalence and correlates of psychiatric comorbidities in children and adolescents with full and subthreshold avoidant/restrictive food intake disorder
- **Authors:** Kambanis PE, Kuhnle MC, Wons OB, Jo JH et al. (2020) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 120 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective We aimed to characterize the current and lifetime prevalence of comorbid psychiatric diagnoses and suicidality in treatment- and nontreatment-seeking individuals with full and subthreshold avoidant/restrictive food intake disorder (ARFID). We also sought to examine unique associations between the three DSM-5 ARFID profiles (i.e., sensory sensitivity, fear of aversive consequences, and lack of interest in food or eating) and specific categories of psychiatric diagnoses and suicidality. Method We conducted structured clinical interviews with 74 children and adolescents with full or sub threshold ARFID to assess the presence of comorbid psychiatric diagnoses, suicidality, and the severity of each of the three ARFID profiles. Results Nearly half of the sample (45%) met criteria for a current comorbid psychiatric diagnosis, and over half (53%) met criteria for a lifetime comorbid diagnosis. A total of 8% endorsed current suicidality and 14% endorsed lifetime suicidality. Severity in the sensory sensitivity profile was uniquely associated with greater odds of comorbid disorders in the neurodevelopmental, disruptive, and conduct disorders category; the anxiety, obsessive-compulsive, and trauma-related disorders category; and the depressive and bipolar-related disorders category. Severity in the fear of aversive consequences profile was associated with greater odds of disorders in the anxiety, obsessive-compulsive, and trauma-related disorders category. Discussion Our findings underscore the severity of psychopathology among individuals with ARFID and related presentations, and also highlight the potential that shared psychopathology between specific ARFID profiles and other psychiatric disorders represent transdiagnostic constructs (e.g., avoidant behavior) that may be relevant treatment targets.
```

### Paper 32/44 — `P-32D69617DC`
- **paper_id:** `P-32D69617DC`
- **Title:** Avoidant restrictive food intake disorder: recent advances in neurobiology and treatment
- **Authors:** Fonseca NKO, Curtarelli VD, Bertoletti J, Azevedo K et al. (2024) · **Venue:** Journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 33 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Avoidant restrictive food intake disorder (ARFID) is an eating disorder characterized by persistent insufficient nutritional and/or energy intake. ARFID, before referred to as "selective eating disorder", was introduced recently in the DSM-5 as a replacement for and expansion of the previous diagnosis. Individuals with ARFID may limit food variety and intake due to avoidance based on the sensory characteristics of the food or related to any adverse consequences of eating without the intention of losing weight and concerns of body image. The limited understanding of avoidant and restrictive eating poses challenges to effective treatment and management, impacting directly on the growth and development of children and adolescents. The ARFID neurobiological concept has not yet been clearly defined to clinical practice for nutritionists, thereby hindering screening and impeding the development of treatment recommendations. This narrative review provide useful practical information to consult the pathophysiology, the neurobiology, the clinical features, the assessment and the treatment for healthcare professionals seeking to enhance their clinical knowledge and management of this disorder.
```

### Paper 33/44 — `P-301C20F390`
- **paper_id:** `P-301C20F390`
- **Title:** History of trying exclusion diets and association with avoidant/restrictive food intake disorder in neurogastroenterology patients: A retrospective chart review
- **Authors:** Atkins M, Zar-Kessler C, Madva EN, Staller K et al. (2023) · **Venue:** Neurogastroenterology and motility
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `historical` | **Citations:** 33 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Exclusion diets for gastrointestinal symptom management have been hypothesized to be a risk factor for avoidant/restrictive food intake disorder (ARFID; a non-body image-based eating disorder). In a retrospective study of pediatric and adult neurogastroenterology patients, we aimed to (1) identify the prevalence and characteristics of an exclusion diet history and (2) evaluate if an exclusion diet history was concurrently associated with the presence of ARFID symptoms. Methods We conducted a chart review of 539 consecutive referrals (ages 6-90, 69% female) to adult (n = 410; January-December 2016) and pediatric (n = 129; January 2016-December 2018) neurogastroenterology clinics. Masked coders (n = 4) retrospectively applied DSM-5 criteria for ARFID and a separate coder assessed documentation of exclusion diet history. We excluded patients with no documentation of diet in the chart (n = 35) or who were not orally fed (n = 9). Results Of 495 patients included, 194 (39%) had an exclusion diet history, and 118 (24%) had symptoms of ARFID. Of reported diets, dairy-free was the most frequent (45%), followed by gluten-free (36%). Where documented, exclusion diets were self-initiated by patients/parents in 66% of cases, and recommended by gastroenterology providers in 30%. Exclusion diet history was significantly associated with the presence of ARFID symptoms (OR = 3.12[95% CI 1.92-5.14], p Conclusions History of following an exclusion diet was common and was most often patient-initiated among pediatric and adult neurogastroenterology patients. As patients with self-reported exclusion diet history were over three times as likely to have ARFID symptoms, providers should be cognizant of this potential association when considering dietary interventions.
```

### Paper 34/44 — `P-B25E59A911`
- **paper_id:** `P-B25E59A911`
- **Title:** Prevalence and Characteristics of Avoidant/Restrictive Food Intake Disorder in Adult Neurogastroenterology Patients
- **Authors:** Murray HB, Bailey AP, Keshishian AC, Silvernale CJ et al. (2020) · **Venue:** Clinical gastroenterology and hepatology : the official clinical practice journal of the American Gastroenterological Association
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 99 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background & aims Avoidant/restrictive food intake disorder (ARFID) is a feeding and eating disorder that is characterized by avoidant or restrictive eating not primarily motivated by body shape or weight concerns. We aimed to determine the frequency of ARFID symptoms and study its characteristics and associated gastrointestinal symptoms. Methods We conducted a retrospective review of charts from 410 consecutive referrals (ages, 18-90 y; 73.0% female) to a tertiary care center for neurogastroenterology examination, from January through December 2016. Blinded coders (n = 4) applied Diagnostic and Statistical Manual of Mental Disorders, 5th edition, criteria for ARFID, with substantial diagnostic agreement (κ = 0.66). Results Twenty-six cases (6.3%) met the full criteria for ARFID and 71 cases (17.3%) had clinically significant avoidant or restrictive eating behaviors with insufficient information for a definitive diagnosis of ARFID. Of patients with ARFID symptoms (n = 97), 90 patients (92.8%) cited fear of gastrointestinal symptoms as motivation for their avoidant or restrictive eating. A series of binary logistic regressions showed that the likelihood of having ARFID symptoms increased significantly in patients with eating- or weight-related complaints (odds ratio [OR], 5.09; 95% CI, 2.54-10.21); with dyspepsia, nausea, or vomiting (OR, 3.59; 95% CI, 2.04-6.32); with abdominal pain (OR, 4.72; 95% CI, 1.87-11.81); or with lower GI diagnoses (OR, 2.40; 95% CI, 1.34-4.32). Conclusions In a retrospective study of patients undergoing neurogastroenterology examinations, we found ARFID symptoms to be related most frequently to fear of gastrointestinal symptoms. Patients undergoing neurogastroenterology or motility examinations should be evaluated for symptoms of ARFID, particularly when providers consider dietary interventions.
```

### Paper 35/44 — `P-A2A24C90C2`
- **paper_id:** `P-A2A24C90C2`
- **Title:** Differential comorbidity profiles in avoidant/restrictive food intake disorder and anorexia nervosa: Does age play a role?
- **Authors:** Kambanis PE, Harshman SG, Kuhnle MC, Kahn DL et al. (2022) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside anorexia nervosa)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `philosophical_conceptual` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Research comparing psychiatric comorbidities between individuals with avoidant/restrictive food intake disorder (ARFID) and anorexia nervosa (AN) is limited. ARFID often develops in childhood, whereas AN typically develops in adolescence or young adulthood. Understanding how age may impact differential psychological comorbidity profiles is important to inform etiological conceptualization, differential diagnosis, and treatment planning. We aimed to compare the lifetime frequency of psychiatric comorbidities and suicidality between females with ARFID (n = 51) and AN (n = 40), investigating the role of age as a covariate. Method We used structured interviews to assess the comparative frequency of psychiatric comorbidities/suicidality. Results When age was omitted from analyses, females with ARFID had a lower frequency of depressive disorders and suicidality compared to AN. Adjusting for age, only suicidality differed between groups. Discussion This is the first study to compare comorbidities in a similar number of individuals with ARFID and AN, and a structured clinical interview to confer ARFID and comorbidities, covarying for age, and the first to compare suicidality. Although suicidality is at least three times less common in ARFID than AN, observed differences in other psychiatric comorbidities may reflect ARFID's relatively younger age of presentation compared to AN. Public significance Our results highlight that, with the exception of suicidality, which was three times less common in ARFID than AN irrespective of age, observed differences in psychiatric comorbidities in clinical practice may reflect ARFID's younger age at clinical presentation compared to AN.
```

### Paper 36/44 — `P-B7FEFD534E`
- **paper_id:** `P-B7FEFD534E`
- **Title:** Cognitive-behavioral therapy for avoidant/restrictive food intake disorder: Feasibility, acceptability, and proof-of-concept for children and adolescents
- **Authors:** Thomas JJ, Becker KR, Kuhnle MC, Jo JH et al. (2020) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 94 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Little is known about the optimal treatment of avoidant/restrictive food intake disorder (ARFID). The purpose of this study was to evaluate feasibility, acceptability, and proof-of-concept for cognitive-behavioral therapy for ARFID (CBT-AR) in children and adolescents. Method Males and females (ages 10-17 years) were offered 20-30 sessions of CBT-AR delivered in a family-based or individual format. Results Of 25 eligible individuals, 20 initiated treatment, including 17 completers and 3 dropouts. Using intent-to-treat analyses, clinicians rated 17 patients (85%) as "much improved" or "very much improved." ARFID severity scores (on the Pica, ARFID, and Rumination Disorder Interview) significantly decreased per both patient and parent report. Patients incorporated a mean of 16.7 (SD = 12.1) new foods from pre- to post-treatment. The underweight subgroup showed a significant weight gain of 11.5 (SD = 6.0) pounds, moving from the 10th to the 20th percentile for body mass index. At post-treatment, 70% of patients no longer met criteria for ARFID. Discussion This is the first study of an outpatient manualized psychosocial treatment for ARFID in older adolescents. Findings provide evidence of feasibility, acceptability, and proof-of-concept for CBT-AR. Randomized controlled trials are needed.
```

### Paper 37/44 — `P-17FF2D0BB0`
- **paper_id:** `P-17FF2D0BB0`
- **Title:** Characteristics of avoidant/restrictive food intake disorder in children and adolescents: a "new disorder" in DSM-5
- **Authors:** Fisher MM, Rosen DS, Ornstein RM, Mammel KA et al. (2014) · **Venue:** The Journal of adolescent health : official publication of the Society for Adolescent Medicine
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 259 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose To evaluate the DSM-5 diagnosis of Avoidant/Restrictive Food Intake Disorder (ARFID) in children and adolescents with poor eating not associated with body image concerns. Methods A retrospective case-control study of 8-18-year-olds, using a diagnostic algorithm, compared all cases with ARFID presenting to seven adolescent-medicine eating disorder programs in 2010 to a randomly selected sample with anorexia nervosa (AN) and bulimia nervosa (BN). Demographic and clinical information were recorded. Results Of 712 individuals studied, 98 (13.8%) met ARFID criteria. Patients with ARFID were younger than those with AN (n = 98) or BN (n = 66), (12.9 vs. 15.6 vs. 16.5 years), had longer durations of illness (33.3 vs. 14.5 vs. 23.5 months), were more likely to be male (29% vs. 15% vs. 6%), and had a percent median body weight intermediate between those with AN or BN (86.5 vs. 81.0 and 107.5). Patients with ARFID included those with selective (picky) eating since early childhood (28.7%); generalized anxiety (21.4%); gastrointestinal symptoms (19.4%); a history of vomiting/choking (13.2%); and food allergies (4.1%). Patients with ARFID were more likely to have a comorbid medical condition (55% vs. 10% vs. 11%) or anxiety disorder (58% vs. 35% vs. 33%) and were less likely to have a mood disorder (19% vs. 31% vs. 58%). Conclusions Patients with ARFID were demographically and clinically distinct from those with AN or BN. They were significantly underweight with a longer duration of illness and had a greater likelihood of comorbid medical and/or psychiatric symptoms.
```

### Paper 38/44 — `P-281AC5385C`
- **paper_id:** `P-281AC5385C`
- **Title:** Neurobiology of Avoidant/Restrictive Food Intake Disorder in Youth with Overweight/Obesity Versus Healthy Weight
- **Authors:** Kerem L, Van De Water AL, Kuhnle MC, Harshman S et al. (2022) · **Venue:** Journal of clinical child and adolescent psychology : the official journal for the Society of Clinical Child and Adolescent Psychology, American Psychological Association, Division 53
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 23 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Avoidant/restrictive food intake disorder (ARFID) occurs across the weight spectrum, however research addressing the coexistesnce of ARFID with overweight/obesity (OV/OB) is lacking. We aimed to establish co-occurrence of OV/OB and ARFID and to characterize divergent neurobiological features of ARFID by weight. Method Youth with full/subthreshold ARFID (12 with healthy weight [HW], 11 with OV/OB) underwent fasting brain fMRI scan while viewing food/non-food images (M age = 16.92 years, 65% female, 87% white). We compared groups on BOLD response to high-calorie foods (HCF) (vs. objects) in food cue processing regions of interest. Following fMRI scanning, we evaluated subjective hunger pre- vs. post-meal. We used a mediation model to explore the association between BMI, brain activation, and hunger. Results Participants with ARFID and OV/OB demonstrated significant hyperactivation in response to HCF (vs. objects) in the orbitofrontal cortex (OFC) and anterior insula compared with HW participants with ARFID. Mediation analysis yielded a significant indirect effect of group (HW vs. OV/OB) on hunger via OFC activation (effect = 18.39, SE = 11.27, 95% CI [-45.09, -3.00]), suggesting that OFC activation mediates differences in hunger between ARFID participants with HW and OV/OB. Conclusions Compared to youth with ARFID and HW, those with OV/OB demonstrate hyperactivation of brain areas critical for the reward value of food cues. Postprandial changes in subjective hunger depend on BMI and are mediated by OFC activation to food cues. Whether these neurobiological differences contribute to selective hyperphagia in ARFID presenting with OV/OB and represent potential treatment targets is an important area for future investigation.
```

### Paper 39/44 — `P-DC6574C1E1`
- **paper_id:** `P-DC6574C1E1`
- **Title:** Avoidant/restrictive food intake disorder: A diagnosis at the intersection of feeding and eating disorders necessitating subtype differentiation
- **Authors:** Sharp WG, Stubbs KH (2019) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `historical` | **Citations:** 51 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Avoidant/restrictive food intake disorder (ARFID) is a diagnosis that sits squarely at the cross roads of feeding disorders and eating disorders. It is historically tied to feeding disorders as a replacement of the DSM-IV diagnosis of feeding disorder of infancy or early childhood. The revision process, however, extended the diagnostic umbrella by removing its predecessor's weight loss requirement and age of onset restriction (i.e., 6 years). Implications of this extension include capturing an older cohort of patients with ARFID accessing care at eating disorders clinics, as well as providing a diagnostic home to previously orphaned pediatric subgroups with feeding disorders that lacked a diagnostic home prior to DSM-5. While recognizing notable strengths of this now 5-year-old diagnostic entity, ARFID is largely recognized as a very heterogeneous condition that lacks specificity to best guide clinical and research activities. The current commentary discusses the implications of ARFID as a replacement and extension of the DSM-IV diagnosis of feeding disorder of infancy or early childhood and provides the rationale and guidance for developing a subtype taxonomy.
```

### Paper 40/44 — `P-A29D6C38DA`
- **paper_id:** `P-A29D6C38DA`
- **Title:** Initial validation of the Nine Item Avoidant/Restrictive Food Intake disorder screen (NIAS): A measure of three restrictive eating patterns
- **Authors:** Zickgraf HF, Ellis JM (2018) · **Venue:** Appetite
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 267 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Avoidant/Restrictive Food Intake Disorder (ARFID) is an eating or feeding disorder characterized by inadequate nutritional or caloric intake leading to weight loss, nutritional deficiency, supplement dependence, and/or significant psychosocial impairment. DSM-5 lists three different eating patterns that can lead to symptoms of ARFID: avoidance of foods due to their sensory properties (e.g., picky eating), poor appetite or limited interest in eating, or fear of negative consequences from eating. Research on the prevalence and psychopathology of ARFID is limited by the lack of validated instruments to measure these eating behaviors. The present study describes the development and validation of the nine-item ARFID screen (NIAS), a brief multidimensional instrument to measure ARFID-associated eating behaviors. Participants were 455 adults recruited on Amazon's Mechanical Turk, 505 adults recruited from a nationally-representative subject pool, and 311 undergraduates participating in research for course credit. Exploratory and confirmatory factor analyses provided evidence for three factors. The NIAS subscales demonstrated high internal consistency, test-retest reliability, invariant item loadings between two samples, and convergent/discriminant validity with other measures of picky eating, appetite, fear of negative consequences, and psychopathology. The scales were also correlated with measures of ARFID-like symptoms (e.g., low BMI, low fruit/vegetable variety and intake, and eating-related psychosocial interference/distress), although the picky eating, appetite, and fear scales had distinct independent relationships with these constructs. The NIAS is a brief, reliable instrument that may be used to further investigate ARFID-related eating behaviors.
```

### Paper 41/44 — `P-A5AC482D23`
- **paper_id:** `P-A5AC482D23`
- **Title:** Macro- and Micronutrient Intake in Children with Avoidant/Restrictive Food Intake Disorder
- **Authors:** Schmidt R, Hiemisch A, Kiess W, von Klitzing K et al. (2021) · **Venue:** Nutrients
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `qualitative` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although case studies in avoidant/restrictive food intake disorder (ARFID) indicate severe nutritional deficiencies in those with a highly limited amount or variety of food intake, systematic analyses on food intake in treatment-seeking children and adolescents with ARFID are lacking. Within this study, n = 20 patients with an interview-based diagnosis of ARFID (0-17 years) were included and compared to n = 20 healthy controls individually matched for age and sex. Children or parents completed three-day food diaries and a food list. Macronutrient, vitamin, and mineral supply was determined based on the percentage of their recommended intake. The results showed a significantly lower total energy and protein intake in ARFID versus controls, with trends for lower fat and carbohydrate intake. ARFID subtypes of limited amount versus variety of food intake significantly differed in macro-, but not micronutrient intake. Those with ARFID met only 20%-30% of the recommended intake for most vitamins and minerals, with significantly lower intake relative to controls for vitamin B1, B2, C, K, zinc, iron, and potassium. Variety of food intake was significantly reduced in ARFID versus controls in all food groups except carbohydrates. This study demonstrated that ARFID goes along with reduced everyday life macro- and micronutrient intake, which may increase the risk for developmental and health problems. Future studies additionally assessing serum nutrient levels in a larger sample may further explore differences in food intake across diverse ARFID presentations.
```

### Paper 42/44 — `P-3C2F1E9008`
- **paper_id:** `P-3C2F1E9008`
- **Title:** Interview-based assessment of avoidant/restrictive food intake disorder (ARFID): A pilot study evaluating an ARFID module for the Eating Disorder Examination
- **Authors:** Schmidt R, Kirsten T, Hiemisch A, Kiess W et al. (2019) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 45 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Although avoidant/restrictive food intake disorder (ARFID) has been included as a new diagnostic entity of childhood feeding and eating disorders, there is a lack of measures to reliably and validly assess ARFID. In addition, virtually nothing is known about clinical characteristics of ARFID in nonclinical samples. Method The present study presents the development and validation of an ARFID module for the child and parent version of the Eating Disorder Examination (EDE) in a nonclinical sample of N = 39 children between 8 and 13 years with underweight and/or restrictive eating behaviors. For evaluating the ARFID module's reliability, the convergence of diagnoses between two independent raters and between the child and parent module was determined. The module's validity was evaluated based on the full-length child version of the EDE, a 24 h food record, parent-reported psychosocial functioning and self-reported quality of life, and objective anthropometric measures. Results In total, n = 7 children received an ARFID diagnosis. The ARFID module showed high interrater reliability, especially for the parent version, and high convergence between child and parent report. Evidence for the module's convergent, divergent, and discriminant validity was provided. Specifically, children with versus without ARFID reported significantly less macro- and micronutrient intake and were more likely to be underweight. Discussion This pilot study indicates the child and parent version of the EDE ARFID module to be promising for diagnosing ARFID in a structured way but still necessitates a validation in a larger clinical and community-based sample.
```

### Paper 43/44 — `P-F114B13C1E`
- **paper_id:** `P-F114B13C1E`
- **Title:** Validation of the nine item ARFID screen (NIAS) subscales for distinguishing ARFID presentations and screening for ARFID
- **Authors:** Burton Murray H, Dreier MJ, Zickgraf HF, Becker KR et al. (2021) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on ARFID)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 133 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The Nine Item Avoidant/Restrictive Food Intake Disorder (ARFID) Screen (NIAS) has three subscales aligned with ARFID presentations but clinically validated cutoff scores have not been identified. We aimed to examine NIAS subscale (picky eating, appetite, fear) validity to: (1) capture clinically-diagnosed ARFID presentations; (2) differentiate ARFID from other eating disorders (other-ED); and (3) capture ARFID symptoms among individuals with ARFID, individuals with other-ED, and nonclinical participants. Method Participants included outpatients (ages 10-76 years; 75% female) diagnosed with ARFID (n = 49) or other-ED (n = 77), and nonclinical participants (ages 22-68 years; 38% female, n = 40). We evaluated criterion-related concurrent validity by conducting receiver operating curve (ROC) analyses to identify potential subscale cutoffs and by testing if cutoffs could capture ARFID with and without use of the Eating Disorder Examination-Questionnaire (EDE-Q). Results Each NIAS subscale had high AUC for capturing those who fit versus do not fit each ARFID presentation, resulting in proposed cutoffs of ≥10 (sensitivity = .97, specificity = .63), ≥9 (sensitivity = .86, specificity = .70), and ≥ 10 (sensitivity = .68, specificity = .89) on the NIAS-picky eating, NIAS-appetite, and NIAS-fear subscales, respectively. ARFID versus other-ED had high AUC on the NIAS-picky eating (≥10 proposed cutoff), but not NIAS-appetite or NIAS-fear subscales. NIAS subscale cutoffs had a high association with ARFID diagnosis, but only correctly classified other-ED in combination with EDE-Q Global Discussion To screen for ARFID, we recommend using a screening tool for other-ED (e.g., EDE-Q) in combination with a positive score on any NIAS subscale (i.e., ≥10, ≥9, and/or ≥10 on the NIAS-picky eating, NIAS-appetite, and NIAS-fear subscales, respectively).
```

### Paper 44/44 — `P-31A5856CAD`
- **paper_id:** `P-31A5856CAD`
- **Title:** Cognitive-behavioral therapy for adults with avoidant/restrictive food intake disorder
- **Authors:** Thomas JJ, Becker KR, Breithaupt L, Murray HB et al. (2021) · **Venue:** Journal of behavioral and cognitive therapy
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on ARFID (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 64 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There are currently no evidence-based treatments for adults with avoidant/restrictive food intake disorder (ARFID). The purpose of this study was to evaluate the acceptability, feasibility, and proof-of-concept of cognitive-behavioral therapy for ARFID (CBT-AR) for adults. Males and females (ages 18-55 years) were offered 20-30 outpatient sessions of CBT-AR delivered by one of five therapists. Of 18 eligible adults offered CBT-AR, 15 chose to participate and 14 completed treatment. All patients endorsed high ratings of treatment credibility and expected improvement after the first session, and 93% of completers provided high ratings of satisfaction at the conclusion of treatment. Therapists rated the majority (80%) of patients as "much improved" or "very much improved." Based on intent-to-treat analyses, ARFID severity on the Pica, ARFID, and Rumination Disorder Interview (PARDI) showed a large and significant decrease from pre- to post-treatment; and patients incorporated a mean of 18.0 novel foods. The underweight subgroup ( n = 4) gained an average of 11.38 pounds, showing a large and significant increase in mean BMI from the underweight to the normal-weight range. At post-treatment, 47% of patients no longer met criteria for ARFID. To our knowledge, this is the first prospective treatment study of ARFID in adults. The findings of this study provide preliminary evidence of feasibility, acceptability, and proof-of-concept of CBT-AR for heterogeneous presentations of ARFID in adults. Randomized controlled trials are needed to confirm these findings. ClinicalTrials.gov Identifier: NCT02963220.
```
