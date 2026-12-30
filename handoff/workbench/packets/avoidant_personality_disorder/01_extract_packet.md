# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`avoidant_personality_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/avoidant_personality_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 6 scouted landmarks) across 12 disciplines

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

# TARGET DIAGNOSIS: Avoidant Personality Disorder (`avoidant_personality_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `personality` | **Prevalence:** ~1.9–2.4% community
- **DSM-5-TR:** F60.6 | **ICD-11:** 6D10 (Negative Affectivity + Detachment) | **HiTOP:** Detachment / Internalizing
- **Summary:** Pervasive social inhibition, feelings of inadequacy, and hypersensitivity to negative evaluation; heavily debated as a severe chronic pole of Social Anxiety Disorder.
- **Total Corpus Surveyed:** 247 works | **Core Packet:** 44 works across 12 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 4, core_primary: 38, manifestation_subtopic: 1
- **Discipline Mix:** Clinical Psychology: 6, Cognitive Psychology & Science: 3, Developmental Psychology: 4, Epidemiology: 3, Genetics & Genomics: 3, History of Psychiatry: 2, Lived Experience & Mad Studies: 2, Neuroscience: 3, Phenomenology: 2, Philosophy of Psychiatry: 3, Psychiatry & Clinical Medicine: 10, Psychopharmacology: 3

Write ONLY the valid JSON array to: `outputs/avoidant_personality_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-A6C34E2FC5`
- **paper_id:** `P-A6C34E2FC5`
- **Title:** Historical comment on DSM-III schizoid and avoidant personality disorders
- **Authors:** W. John Livesley, M West, Arlene Tanney (1985) · **Venue:** American Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 44 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that the DSM-III separation of schizoid from avoidant personality, based on Millon's theory and his reading of Kretschmer, is historically misconceived. Suggests Kretschmer's approach implies a polythetic model.
```

### Paper 2/44 — `P-65D73EC443`
- **paper_id:** `P-65D73EC443`
- **Title:** Psychopharmacological treatment of avoidant personality disorder
- **Authors:** Joseph A. Deltito, Madeleine Stam (1989) · **Venue:** Comprehensive Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 53 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Addresses drug treatment of avoidant personality disorder. Only the citation and reference list were seen; no abstract was available, so findings are not reported here.
```

### Paper 3/44 — `P-14FE32D4ED`
- **paper_id:** `P-14FE32D4ED`
- **Title:** Mindreading Dysfunction in Avoidant Personality Disorder Compared With Other Personality Disorders
- **Authors:** Fabio Moroni, Michele Procacci, Giovanni Pellecchia, Antonio Semerari et al. (2016) · **Venue:** The Journal of Nervous and Mental Disease
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 53 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Compared 63 patients with the disorder to 224 with other personality disorders. The avoidant group had particular difficulty with monitoring and decentration, even after controlling for severity of psychopathology.
```

### Paper 4/44 — `P-003AB2BBA5`
- **paper_id:** `P-003AB2BBA5`
- **Title:** Rorschach Assessment of Avoidant Personality Disorder
- **Authors:** Ronald J. Ganellen (2005) · **Venue:** Routledge eBooks
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Traces the category to its first formal inclusion in DSM-III and links it to earlier psychoanalytic ideas, including Fenichel's phobic character and the schizoid conflict between wanting and avoiding relationships.
```

### Paper 5/44 — `P-EE40D94B0F`
- **paper_id:** `P-EE40D94B0F`
- **Title:** The relationship of social phobia to avoidant personality disorder: a proposal to reclassify avoidant personality disorder based on clinical empirical findings
- **Authors:** Reich, J. (2000) · **Venue:** European Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Reviews the two diagnoses from DSM-III to DSM-IV and concludes there is no dividing line between social phobia and avoidant personality disorder. Offers suggestions for revising both categories.
```

### Paper 6/44 — `P-EB969509BF`
- **paper_id:** `P-EB969509BF`
- **Title:** Avoidant personality disorder and social phobia: Does mindreading make the difference?
- **Authors:** Giovanni Pellecchia, Fabio Moroni, Livia Colle, Antonio Semerari et al. (2017) · **Venue:** Comprehensive Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with social phobia)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 50 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Compared social phobia (22), avoidant personality disorder (32), both (43) and other personality disorders (50). Metacognitive ability was lowest in the avoidant group, which the authors read as a possible marker distinguishing it from social phobia.
```

### Paper 7/44 — `P-82EC09EE79`
- **paper_id:** `P-82EC09EE79`
- **Title:** Integrating personalized experience sampling methodology in schema therapy for late-life depression and comorbid avoidant personality disorder
- **Authors:** van Dijk SDM, Oude Voshaar RC, Riese H, Servaas MN (2026) · **Venue:** Experimental gerontology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives Case conceptualization is essential to provide a holistic and person-tailored working theory for psychotherapy. The objective of this study was to illustrate the way how personalized Experience Sampling Method (ESM) can support this process by systematically monitoring daily-life experiences and providing structured feedback during schema therapy in later life. Methods A mixed-method case illustration of a patient in her seventies diagnosed with a recurrent depressive disorder and avoidant personality disorder, whose schema therapy had stalled. During eight weeks of schema therapy in an outpatient clinic for geriatric mental health care, she completed a personalized ESM diary assessing momentary affect (e.g., sadness), activities, (social) context, core beliefs, and coping strategies five times daily, tailored to her case-conceptualization and treatment goals. Feedback was delivered in three sessions via interactive reports visualizing ESM data trajectories, person-specific network graphs, and contextual notes. Results The patient completed 228/235 (97%) ESM assessments during six weeks and five days. Feedback sessions focused on 1) sadness, showing a reactive pattern to psychosocial stressors; 2) energy and physical activity, in relation to somatic complaints and mood; and 3) restlessness, which partially improved but persisted as a residual symptom. Evaluation of the collaborative feedback sessions with patient, therapist and researcher showed enhanced shared understanding of psychiatric complaints and more informed therapeutic decision-making. Conclusions Integrating personalized ESM and ESM-based feedback in schema therapy appears feasible in later life, fostering awareness, insight, and self-management in patients. Systematic self-monitoring of complex symptom dynamics may complement case-conceptualization in psychotherapy.
```

### Paper 8/44 — `P-9F5C6DB737`
- **paper_id:** `P-9F5C6DB737`
- **Title:** Subjective experience of the origin and development of avoidant personality disorder
- **Authors:** Sørensen KD, Wilberg T, Berthelsen E, Råbu M (2020) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To better understand how persons diagnosed with avoidant personality disorder (AVPD) make sense of the origin and development of their current everyday struggles. Methods Persons with AVPD (N = 15) were interviewed twice using semi-structured qualitative interviews, which were analyzed through interpretative-phenomenological analysis. Persons with the first-hand experience of AVPD were included in the research. Results The superordinate theme, "a story of becoming forlorn," encompassed three main themes: "it goes all the way back to when I was little," "there was a distance between others and me," and "transitions made it worse." Conclusions Though the results are not necessarily specific to AVPD, the findings clarify how people with AVPD can make sense of their current struggles by constructing developmental life stories in the interplay between themselves as persons and the growing demands of their social world. Furthermore, childhood relational vulnerabilities may challenge the ongoing development of social cognition and skills.
```

### Paper 9/44 — `P-706CB4C8D2`
- **paper_id:** `P-706CB4C8D2`
- **Title:** The significance of connectedness: avoidant personality disorder patients' subjective experiences of change after attending a specialized treatment program
- **Authors:** Dahl K, Bremer K, Wilberg T (2024) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 1 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectivesThis study aimed to inquire into the subjective experiences and meaning-making of change of people diagnosed with avoidant personality disorder (AvPD) after attending a treatment program developed for AvPD.MethodsEighteen AvPD patients were interviewed 1 year after completing their treatment using a semi-structured interview guide. The interviews were analyzed through reflexive thematic analysis.ResultsThree main themes were found to capture the various subjective experiences of change. The first main theme “being more alive” included the subthemes “talking and listening together” and “opening up and grounding into myself.” The second main theme was “still longing for more,” and the third main theme “I cannot even manage therapy” included the subthemes “as if we were together” and “capitulation.”ConclusionAlthough these findings may not be specific to AvPD, they shed light on the importance of attending to the dynamic interplay of intersubjectivity, social motivations, and agency in a therapeutic context. Discovering a sense of agency within an interpersonal context in which the patient feels connected may lead to them opening up for development in accordance with their social motivational intentions.

INTRODUCTION:
1IntroductionWhat does it mean for people diagnosed with avoidant personality disorder (AvPD) to work for change in a specialized form of therapy that seeks to adapt to their specific challenges? Psychotherapy can be viewed as a co-constructive process that takes place within the matrix of interpersonal relations in a group setting or within a dyadic therapeutic relationship, which are influenced by the unique characteristics and meaning-making of the persons present and the dynamic between them (Clarkin, 2012; Shean, 2013; Timulak and Keogh, 2017). In this co-constructive process, the clients’ active engagement is considered pivotal for therapeutic change (Acke et al., 2022). People diagnosed with AvPD have been found to seek therapy to find greater self-confidence and inner strength to better stand their ground and cope with adversities as well as to get to know themselves better and feel connected and free to do what they want without fearing others’ evaluations and reactions (Sorensen et al., 2019b). At the same time, like in all relational settings, the psychological challenges associated with AvPD will naturally play out in therapy. Therefore, AvPD therapy may require adaptions to facilitate the development of the therapeutic relationship and/or group cohesion as well as specific therapeutic techniques to resolve or decrease patients’ challenges and symptoms.Avoidant personality disorder is characterized by “a pervasive pattern of social inhibition, feelings of inadequacy, and hypersensitivity to negative evaluation, beginning by early adulthood and present in a variety of contexts” and concerns difficulties related to fear of rejection and criticism as well as feelings of inferiority and restraint in intimate relations due to fear of being shamed or ridiculed (American Psychiatric Association, 1994, p. 672). Recent research has contributed to a richer understanding of the disorder beyond the diagnostic criteria. People diagnosed with AvPD are found to struggle with their sense of self and identity, impaired emotional awareness, problems with monitoring one’s own and others internal states, and impaired reflective functioning (Nicolo et al., 2011; Normann-Eide et al., 2015; Antonsen et al., 2016; Moroni et al., 2016; Johansen et al., 2018; Sorensen et al., 2019a). Avoidant personality disorder is associated with significant interpersonal and attachment difficulties, and patients often present extensive social impairment (Beeney et al., 2015; Eikenaes et al., 2015; Kvarstein et al., 2021). Many AvPD patients describe developmental experiences characterized by emotional distance and inhibition, a sense of detached insecurity in close relationships, reduced verbal sharing of psychological states, and deficient social learning experiences (Sorensen et al., 2020). People diagnosed with AvPD may struggle with ongoing insecurity and doubt, both longing for and fearing connecting relationally
```

### Paper 10/44 — `P-5FFF54A1C3`
- **paper_id:** `P-5FFF54A1C3`
- **Title:** Being an agent in daily life and therapy with avoidant personality difficulties: a qualitative internet survey
- **Authors:** Weme AV, Dahl K, Binder PE (2026) · **Venue:** BMC psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Avoidant personality disorder is a prevalent condition characterized by difficulties with agency, defined as the capacity to act intentionally and pursue goals. Although psychotherapy is recommended, individuals with an avoidant personality disorder often encounter challenges engaging in treatment. Developing a phenomenological understanding of agency within this population may enhance their well-being in daily life and inform future therapeutic approaches. The purpose of this study was to investigate how individuals with avoidant personality difficulties experience agency in daily life and psychotherapy. Methods 56 adults with current or past avoidant personality difficulties replied to a qualitative internet survey with 14 open-ended questions. We adopted a hermeneutic-phenomenological epistemological stance and analysed the dataset using reflexive thematic analysis. Results Five themes emerged: (1) A Threatening World: Escaping Judgment, withdrawal and self-constraint to avoid criticism; (2) When Boundaries Collapse: Over-Adaptation to Others, submissiveness to maintain relationships; (3) Disconnected from Within: Unclear Sense of Self, loss of emotional and motivational clarity; (4) Longing from a Fortress of Self-Protection: Frozen Dreams, foreclosed aspirations; and (5) Finding Space: Conditions for Moving Beyond Constraints, gradual self-expression supported by relational safety and understanding. Conclusions Individuals with avoidant personality difficulties actively navigate conflicting motives. Protective strategies paradoxically constrain authentic self-expression. Relational safety appears to foster therapeutic progress by supporting gradual self-expression.
```

### Paper 11/44 — `P-EAC2901B2A`
- **paper_id:** `P-EAC2901B2A`
- **Title:** Speed and accuracy of facial expression classification in avoidant personality disorder: a preliminary study
- **Authors:** Rosenthal MZ, Kim K, Herr NR, Smoski MJ et al. (2011) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of this preliminary study was to examine whether individuals with avoidant personality disorder (APD) could be characterized by deficits in the classification of dynamically presented facial emotional expressions. Using a community sample of adults with APD (n = 17) and non-APD controls (n = 16), speed and accuracy of facial emotional expression recognition was investigated in a task that morphs facial expressions from neutral to prototypical expressions (Multi-Morph Facial Affect Recognition Task; Blair, Colledge, Murray, & Mitchell, 2001). Results indicated that individuals with APD were significantly more likely than controls to make errors when classifying fully expressed fear. However, no differences were found between groups in the speed to correctly classify facial emotional expressions. The findings are some of the first to investigate facial emotional processing in a sample of individuals with APD and point to an underlying deficit in processing social cues that may be involved in the maintenance of APD.
```

### Paper 12/44 — `P-790D8C90EF`
- **paper_id:** `P-790D8C90EF`
- **Title:** Avoidant personality disorder: current insights
- **Authors:** Lampe L, Malhi GS (2018) · **Venue:** Psychology research and behavior management
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 44 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Avoidant personality disorder (AVPD) is a relatively common disorder that is associated with significant distress, impairment, and disability. It is a chronic disorder with an early age at onset and a lifelong impact. Yet it is underrecognized and poorly studied. Little is known regarding the most effective treatment. The impetus for research into this condition has waxed and waned, possibly due to concerns regarding its distinctiveness from other disorders, especially social anxiety disorder (SAD), schizoid personality disorder, and dependent personality disorder. The prevailing paradigm subscribes to the “severity continuum hypothesis”, in which AVPD is viewed essentially as a severe variant of SAD. However, areas of discontinuity have been described, and there is support for retaining AVPD as a distinct diagnostic category. Recent research has focused on the phenomenology of AVPD, factors of possible etiological significance such as early parenting experiences, attachment style, temperament, and cognitive processing. Self-concept, avoidant behavior, early attachments, and attachment style may represent points of difference from SAD that also have relevance to treatment. Additional areas of research not focused specifically on AVPD, including the literature on social cognition as it relates to attachment and personality style, report findings that are promising for future research aimed at better delineating AVPD and informing treatment.

INTRODUCTION:
Avoidant personality disorder (AVPD), as conceptualized in the Diagnostic and Statistical Manual of Mental Disorders, fifth edition (DSM-5), is characterized by extensive avoidance of social interaction driven by fears of rejection and feelings of personal inadequacy.1 It has received relatively little research attention, particularly in comparison with its nearest diagnostic relative, social anxiety disorder (SAD). The reasons for this are multifactorial, but likely relate to ongoing questions in the literature regarding the legitimacy of AVPD as a distinct category of disorder, and at least in part to a more general paucity of research into personality disorders outside of Cluster B.It was originally thought that AVPD occurred only in association with SAD; however, large community studies have since found that in these settings about two-thirds of those with AVPD consistently do not meet additional criteria for SAD.2–4 In terms of prevalence in clinical populations, there are numerous reports regarding AVPD in anxiety samples with SAD, but few in clinical samples with other diagnoses, such as depression or other personality disorders. In a study of major depression with and without personality disorder (PD), 29% of those diagnosed with AVPD met the criteria for SAD.5 In a clinical sample of patients attending day hospitals for the treatment of PD, 48% of those diagnosed with AVPD met the criteria for SAD.6 These studies strongly suggest that AVPD as defined by DSM-IV57 (and DSM-5,1 since no changes to the definition were made) occurs commonly in the absence of SAD. This raises the possibility that current criteria are defining a diagnostic group that is separate and potentially different from SAD, and that further research into AVPD is warranted. Treatment is a particularly neglected field, with the vast majority of controlled treatment trials focused on SAD with or without AVPD. Weinbrecht et al7 noted the inability of a proposed Cochrane Library review to find enough suitable studies for inclusion and argued for an urgent need for more research into treatment for AVPD.

AIM:
This review interpreted current insights from two perspectives: summarizing key information and opinion about AVPD and presenting novel insights from a broad literature. More specifically, the authors aimed to 1) summarize information about the nature, prevalence, and burden of AVPD; 2) briefly review its status as a diagnostic entity; 3) focus on original research with the potential to give new insights into AVPD, and especially that with potential relevance to treatment; and 4) provide a synthesis of the relevant literature rather than a detailed review of individual studies.

DEMOGRAPH
```

### Paper 13/44 — `P-BCA55DED1C`
- **paper_id:** `P-BCA55DED1C`
- **Title:** Avoidant Personality Disorder
- **Authors:** Torrico TJ, Sapra A (2024) · **Venue:** Scholarly source
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Avoidant personality disorder (AVPD) is characterized by a persistent pattern of social anxiety, heightened sensitivity to rejection, and pervasive feelings of inadequacy, coupled with a deep-rooted longing for meaningful connections with others. Swiss psychiatrist Eugen Bleuler first described an avoidant personality type in his 1911 work Dementia Praecox: Or the Group of Schizophrenias. German psychiatrist Ernst Kretschmer clarified the distinction between schizoid personality types and avoidant personality types in 1921. In 1980, the Diagnostic and Statistical Manual of Mental Disorders (DSM), 3rd edition, formally included avoidant personality disorder. Historically, there has been some controversy regarding AVPD and social anxiety disorder similarities. The DSM-5-TR divides personality disorders into Cluster A, Cluster B, and Cluster C. Each cluster encompasses a distinct set of personality disorders with commonalities regarding symptoms, behaviors, and underlying psychological patterns. Cluster A refers to personality disorders with odd or eccentric characteristics. These include paranoid personality disorder, schizoid personality disorder, and schizotypal personality disorder. Individuals within this cluster often exhibit social withdrawal, peculiar or paranoid beliefs, and difficulties forming close relationships. Cluster B comprises personality disorders with dramatic, emotional, or erratic behaviors. This cluster includes antisocial personality disorder, borderline personality disorder, histrionic personality disorder, and narcissistic personality disorder. Individuals within this cluster often display impulsive actions, emotional instability, and challenges in maintaining stable relationships. Cluster C involves personality disorders with anxious and fearful characteristics. These include avoidant personality disorder, dependent personality disorder, and obsessive-compulsive personality disorder. Individuals within this cluster tend to experience significant anxiety, fear of abandonment, and an excessive need for control or perfectionism. Despite the historical context of using the "cluster" system, there are limitations when approaching personality disorders in this manner, and it is not consistently validated in the literature.
```

### Paper 14/44 — `P-4805E4B74C`
- **paper_id:** `P-4805E4B74C`
- **Title:** Avoidant personality disorder versus social phobia: the significance of childhood neglect
- **Authors:** Eikenaes I, Egeland J, Hummelen B, Wilberg T (2015) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives Avoidant personality disorder (AvPD) and social phobia (SP) are common disorders both in the community and in clinical settings. Whether the two disorders represent different severity levels of social anxiety disorder is currently in dispute. The relationship between AvPD and SP is probably more complex than previously assumed. Several environmental, temperamental, and constitutional factors may play a role in the etiology of AvPD and SP. Better knowledge about childhood experiences may shed light on similarities and differences between the two disorders. The aim of this study was to compare self-reported childhood experiences in AvPD and SP patients. Design This is a cross-sectional multi-site study of 91 adult patients with AvPD and/ or SP. We compared patients with AvPD with and without SP (AvPD group) to patients with SP without AvPD (SP group). Methods The patients were examined using structured diagnostic interviews and self-report measures, including Child Trauma Questionnaire, Parental Bonding Instrument, and Adult Temperament Questionnaire. Results Both AvPD and SP were associated with negative childhood experiences. AvPD patients reported more severe childhood neglect than patients with SP, most pronounced for physical neglect. The difference between the disorders in neglect remained significant after controlling for temperamental factors and concurrent abuse. Conclusions The study indicates that childhood neglect is a risk factor for AvPD and may be one contributing factor to phenomenological differences between AvPD and SP.
```

### Paper 15/44 — `P-B227F6447D`
- **paper_id:** `P-B227F6447D`
- **Title:** Prevalence, Factor Structure, and Heritability of Avoidant Personality Disorder
- **Authors:** Reich J, Schatzberg A (2021) · **Venue:** The Journal of nervous and mental disease
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Abstract To review the community prevalence, factor structure, and heritability of avoidant personality disorder (AVPD), we reviewed the literature of empirical studies reported between years 1980 and 2020. Community point prevalence rates ranged from 0.8% to 5%, with one study of women older than 25 years finding a lifetime rate of 9.3%. A weighted point prevalence for studies involving both men and women was 3.3%. All factor analytic studies indicated a one factor solution. The themes were social inadequacy, feeling inferior, and fears of social rejection. Family studies of heritability for AVPD ranged from 0.18 to 0.56. Twin studies ranged from 0.28 to 0.71. The weighted average for heritability was 0.55. AVPD is an important clinical issue because it is prevalent in the community and has high morbidity and high heritability. Its single factor seems to suggest evaluation and treatment should be straightforward, but despite this, it tends to be underdiagnosed and undertreated.
```

### Paper 16/44 — `P-4A4DE2FA0F`
- **paper_id:** `P-4A4DE2FA0F`
- **Title:** Lived Experience of Treatment for Avoidant Personality Disorder: Searching for Courage to Be
- **Authors:** Sørensen KD, Wilberg T, Berthelsen E, Råbu M (2019) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 4 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Objective: To inquire into the subjective experience of treatment by persons diagnosed with avoidant personality disorder.Methods: Persons with avoidant personality disorder (n = 15) were interviewed twice, using semi-structured in-depth interviews, and the responses subject to interpretative-phenomenological analysis. Persons with first-hand experience of avoidant personality disorder were included in the research process.Results: The super ordinate theme emerging from the interviews, “searching for courage to be” encompassed three main themes: “seeking trust, strength, and freedom,” “being managed,” and “discovering the possibility for change and development.” The main theme, “being managed,” included the subthemes: “getting a diagnosis,” “receiving medication,” and “attending therapy.”Conclusion: Although this may not be specific to avoidant personality disorder, the findings highlight the importance of being met inter-subjectively as a person with intentionality and agency, even when one does not feel like one. The importance of establishing an emotional bond and emergent trust for open therapeutic collaboration, learning, and becoming able to build courage to begin to approach that which one fears is emphasized.

INTRODUCTION:
Avoidant personality disorder (AVPD) is characterized by fear of rejection and feelings of personal inadequacy, leading to extensive avoidance of social interaction, and is associated with significant distress, impairment, and disability (American Psychiatric Association, 2013; Lampe and Malhi, 2018). Despite AVPD being one of the most prevalent personality disorders encountered in clinical settings (Karterud et al., 2017), there is little research on specific treatment for this condition (Lampe and Malhi, 2018).Various treatment and case studies of psychotherapy for AVPD indicate that psychological treatments may be helpful (Bartak et al., 2010; Weinbrecht et al., 2016; Lampe and Malhi, 2018; Simonsen et al., 2019). Examples of promising specialized therapy approaches for AVPD are cognitive behavioral therapy (Alden and Kazdin, 1989; Svartberg et al., 2004; Emmelkamp et al., 2006); metacognitive interpersonal therapy (Dimaggio et al., 2015, 2017; Gordon-King et al., 2018); emotion-focused therapy (Pos, 2014); acceptance and commitment therapy, combined with dialectical behavior therapy (Chan et al., 2015); interpersonal psychotherapy (Gilbert and Gordon, 2013); and short-term dynamic psychotherapy (Svartberg et al., 2004); as well as schema therapy (Bamelis et al., 2014). These specialized approaches spring from various theories of the core difficulties of AVPD and corresponding therapeutic strategies for adaptive change; however, it remains unclear if any particular forms of psychotherapy are more beneficial than others (Weinbrecht et al., 2016; Lampe and Malhi, 2018; Simonsen et al., 2019).Although outcome studies have shown promising results regarding symptom reduction or other self-reported measures, it is unknown how these findings coincide with the clients’ personal views on their progress or on whether they felt supported in making positive changes (Katsakou and Pistrang, 2018). The concept of “symptom reduction” can in itself be seen as representing a medical view on personality disorders that has traditionally focused on finding “cures” for mental illness (Gillard et al., 2015). This medical view may lead us into a problem focused, and hence problem solving, view of psychotherapy, in which the therapist gathers information, forms ideas about solutions, and plans interventions to change, remediate, and heal the patient (Atwood, 1996). Furthermore, experiments, such as randomized controlled trials, can tell us something about whether treatment causes change but do not tell us why the variable or intervention led to change, as they do not address the question of which of the mechanisms and mediators the change occurred through (Kazdin, 2007).The ongoing focus on how psychotherapy orientations, specific interventions, or therapist and client contributions influence treatment effectiveness has generated important knowledge but may direct our attention away from how clients experie
```

### Paper 17/44 — `P-D0B553E1ED`
- **paper_id:** `P-D0B553E1ED`
- **Title:** Social phobia and avoidant personality disorder as related to parental history of social anxiety: a general population study
- **Authors:** Tillfors M, Furmark T, Ekselius L, Fredrikson M (2001) · **Venue:** Behaviour research and therapy
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 30 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Using a validated and DSM-IV compatible questionnaire, the present study related family history of excessive social anxiety to social phobia and avoidant personality disorder (APD) in epidemiologically identified probands in the general population. Probands met diagnostic criteria for social phobia with or without APD and APD with or without social phobia. A two- to three-fold increased relative risk of social anxiety was observed for all diagnostic groups. Increasing severity in probands by varying diagnostic criteria did not affect the relative risk. Because familial aggregation of social anxiety was not modulated by Axis I or II diagnosis or diagnostic cut-off levels, data imply that social phobia and APD may represent a dimension of social anxiety rather than separate disorders. Thus, having an affected family member is associated with a two- to three-fold risk increase for both social phobia and APD.
```

### Paper 18/44 — `P-09F231F1D4`
- **paper_id:** `P-09F231F1D4`
- **Title:** Social anxiety in body dysmorphic disorder
- **Authors:** Pinto A, Phillips KA (2005) · **Venue:** Body image
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (social anxiety) with secondary mention)
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 48 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although clinical impressions suggest that patients with body dysmorphic disorder (BDD) experience distress in social situations, social anxiety in BDD has received little investigation. This study examined social anxiety in 81 patients with BDD and change in social anxiety with pharmacotherapy. Subjects completed the Social Avoidance and Distress Scale (SADS) and were assessed with measures of BDD symptomatology. Participants in a placebo-controlled fluoxetine trial completed measures at baseline and endpoint. The mean SADS score was 1.3 SD units higher than nonclinical sample means but consistent with other clinical sample means. Social anxiety was significantly correlated with BDD severity. Greater depressive symptoms as well as comorbid avoidant personality disorder, but not comorbid social phobia, were also associated with higher SADS scores. Social anxiety did not improve more with fluoxetine than placebo, yet it improved significantly more in fluoxetine responders than in nonresponders. Understanding social anxiety in BDD has implications for reducing rates of misdiagnosis and treatment dropout.
```

### Paper 19/44 — `P-9ACA0F51E7`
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

### Paper 20/44 — `P-34C0074E53`
- **paper_id:** `P-34C0074E53`
- **Title:** Treating Avoidant Personality Disorder With Combined Individual Metacognitive Interpersonal Therapy and Group Mentalization-Based Treatment: A Pilot Study
- **Authors:** Simonsen S, Popolo R, Juul S, Frandsen FW et al. (2022) · **Venue:** The Journal of nervous and mental disease
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Abstract Avoidant personality disorder (AvPD) is a severe but understudied condition. The current pilot project reports data on acceptability and outcomes of a novel treatment combining biweekly individual metacognitive interpersonal therapy (MIT) and weekly mentalization-based therapy (MBT) group therapy. A total of 30 patients with AvPD were consecutively included in the program. The primary outcome was AvPD-specific personality functioning measured by self-report after treatment. Secondary outcomes were symptom distress, interpersonal problems, quality of life, and psychosocial functioning. Twenty-two patients completed treatment, with a mean duration of 13 months. On the primary outcome, effect sizes were generally moderate to large (effect size range: 0.59-1.10). On secondary outcomes, effect sizes were large (effect size range: 0.77-2.3). Both in terms of acceptability and outcomes, results are promising for the combination of MIT and MBT for AvPD. The approach is a strong candidate for further investigation in future large-scale randomized controlled trial.
```

### Paper 21/44 — `P-ADC21AD5D6`
- **paper_id:** `P-ADC21AD5D6`
- **Title:** Is the alternative model for personality disorders able to capture avoidant personality disorder according to Section II of the DSM-5? A systematic review
- **Authors:** Hummelen B, Ulltveit-Moe Eikenæs I, Wilberg T (2022) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This review aims at examining the continuity between the categorical model for personality disorders (PDs) as defined by Section II of the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition, and the alternative model for personality disorders (AMPD) with respect to Section II avoidant personality disorder (AvPD). Because the Criterion A of the AMPD, that is, the Level of Personality Functioning Scale (LPFS), is a prerequisite for a PD diagnosis, only studies assessing the LPFS were included, whether or not the Criterion B, that is, pathological personality traits, were assessed as well. A total of 13 studies met the inclusion criteria, with 6 studies comprising community/undergraduate samples and 7 studies comprising clinical samples. Weighted correlation between global LPFS and AvPD was .39 (rw = .55 for community/undergraduate studies; rw =.17 for clinical studies). When AvPD-specific impairment was evaluated, that is, impairment of personality functioning characterizing AvPD in the AMPD, correlations were substantially larger. In studies using regression analyses, the Criterion B appeared to have incremental utility in predicting the presence of Section II AvPD. To capture Section II AvPD in a sufficient degree by the AMPD, it might be necessary to use an AvPD-specific impairment questionnaire. (PsycInfo Database Record (c) 2022 APA, all rights reserved).
```

### Paper 22/44 — `P-18CDE85464`
- **paper_id:** `P-18CDE85464`
- **Title:** Phenomenology and severity of major depression and comorbid lifetime anxiety disorders in primary medical care practice
- **Authors:** Brown C, Schulberg HC, Shear MK (1996) · **Venue:** Anxiety
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (major depression) with secondary mention)
- **Discipline Hint:** `phenomenology` | **Track:** `social_cultural_historical` | **Design Hint:** `rct` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The psychiatric history and presenting clinical characteristics of 276 depressed primary care patients with and without a lifetime comorbid anxiety disorder were studied in a randomized control trial of treatments for major depression. Our findings indicate that distinctive patterns of depressive symptoms and severity, functional impairment, comorbidity of other DSM-III-R Axis I and Axis II disorders, and treatment participation are associated with lifetime histories of panic and generalized anxiety disorder. The most consistent differences are evident between patients with major depression alone and those with major depression and a lifetime panic disorder. The latter presented with greater depressive severity, greater impairment in physical and psychosocial functioning, and were more likely to have a history of alcohol dependence, somatization disorder, and avoidant personality disorder. Discriminant function analysis indicated that 66% of depressed patients with lifetime panic disorder could be correctly distinguished from those without such comorbidity on the basis of the severity of somatic and affective symptoms but not cognitive symptoms of depression. Further, depressed patients with lifetime panic disorder were more likely to prematurely terminate both pharmacotherapy and psychotherapy during each treatment's acute phase. Implications for the diagnosis and treatment of major depression with comorbid anxiety disorder in primary care patients are discussed.
```

### Paper 23/44 — `P-5E7FC72CBE`
- **paper_id:** `P-5E7FC72CBE`
- **Title:** Predictors of withdrawal: possible precursors of avoidant personality disorder
- **Authors:** Eggum ND, Eisenberg N, Spinrad TL, Valiente C et al. (2009) · **Venue:** Development and psychopathology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 38 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Relations of avoidant personality disorder (AvPD) with shyness and inhibition suggest that a precursor of AvPD is withdrawal. Using a sample of 4.5- to 7-year-olds studied four times, 2 years apart, four and three classes of children differing in trajectories of mother- and teacher-reported withdrawal, respectively, were identified. Mothers and teachers generally did not agree on children’s trajectories but the pattern of findings in the two contexts did not differ markedly. The mother-identified high and declining withdrawal class, in comparison with less withdrawn classes, and the teacher-identified high and declining class compared with low withdrawal classes, were associated with relatively high levels of anger and low levels of attentional control and resiliency. The mother-identified moderate and increasing withdrawal class was distinguished from less problematic withdrawal classes by higher anger, lower resiliency, and sometimes, lower attentional control. The teacher-identified low and increasing withdrawal class was distinguished from less problematic withdrawal classes by lower resiliency and lower attentional control. Findings are discussed in terms of the developmental precursors to social withdrawal and avoidant behavior.

PREDICTORS OF AVPD AND SP:
The developmental psychopathology framework suggests that precursors of AvPD include childhood personality/temperament, that is, enduring dispositional characteristics, including those observed early and with some constitutional bases (Rothbart & Bates, 2006). Shiner and Caspi (2003; Caspi & Shiner, 2006), for example, argued that relations between early temperament/personality and the emergence of psychopathology are to be expected for several reasons: because psychopathology may be an extreme manifestation of personality/temperament or personality/temperament may put children at risk for the development of psychopathology, avert its development in the face of stress, and/or affect the presentation and course of psychopathology (in addition, they suggested that psychopathology may alter personality functioning). Geiger and Crick (2001) discussed similar mechanisms related to vulnerability to personality disorders and suggested, for example, that personality rigidity may be a risk factor for AvPD because individuals do not take personal risks or engage in new activities that might prove embarrassing. They also suggested that hypersensitivity, fearfulness of novelty, and an overly active behavioral inhibition system may confer risk for later disorders, as might poor emotion regulation skills. Thus, shy or inhibited children may experience aversive social interactions, and hence, develop attributions/cognitions that put them at risk for AvPD. Such arguments are consistent with the call for the DSM criteria to be more dimensional and hence to relate better to personality/temperament (Watson & Clark, 2006).The antecedents of AvPD have seldom been examined with prospective longitudinal research, although there is a modest amount of research on the childhood antecedents of SP. Investigators have argued that AvPD has roots in, or at least is predicted by, childhood temperamental characteristics such as shyness and behavioral inhibition (Geiger & Crick, 2001; Rettew, 2000) and severe shyness also appears to overlap with SP (Heiser, Turner, & Beidel, 2003). Behavioral inhibition in childhood is a pattern of behavior in response to unfamiliar and/or challenging situations, which often includes anxiety, distress, disorganization, or avoidance (Kagan & Fox, 2006; Rubin, Hastings, Stewart, Henderson, & Chen, 1997). Kagan and Fox (2006) noted that “An inhibited temperament assumes that a child can display an avoidant style in any one of a number of contexts” (p. 198). Shyness is defined by withdrawn, timid behavior in social contexts, especially with unfamiliar people. SP has been hypothesized to be related to childhood passive withdrawal, which includes shyness, and behavioral inhibition (Neal & Edelmann, 2003). Rettew (2000) reviewed relevant research and argued that shyness, generalized SP, and AvPD exist along a continuum.Empirical findings support an association b
```

### Paper 24/44 — `P-1357559C92`
- **paper_id:** `P-1357559C92`
- **Title:** Posttraumatic stress symptoms mediate the relationship between adverse childhood experiences, avoidant personality traits and resilience
- **Authors:** Rawlins B, Brooks M, Khan R (2020) · **Venue:** Anxiety, stress, and coping
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background and Objectives: It is widely recognized that posttraumatic stress (PTS) symptoms, resulting from adverse childhood experiences (ACEs), have a myriad of detrimental effects on the wellbeing of sufferers. Yet the extent to which PTS symptoms mediate positive and negative outcomes is less well-known. This study, therefore, explored whether PTS symptoms indirectly explain avoidant personality disorder (AVPD) traits and resilience following multiple ACEs. Design: A correlational design using mediation analyses was conducted. Method: One-hundred and seventy-seven participants (68.4% female; aged 18-73 years) completed an online survey measuring experiences of childhood adversity, AVPD traits, resilience, and PTS symptoms. Results: The pathway from ACEs to AVPD mediated by PTS symptoms was both positive and significant. The indirect relationship from ACEs to resilience was also significantly and negatively mediated by PTS symptoms. Of the PTS dimensions, avoidance and hyperarousal mediated the relationship between the number of ACEs and AVPD traits, while intrusions mediated the association between the number of ACEs and resilience. Conclusions: These findings indicate that PTS symptoms can have both detrimental and adaptive effects on psychological wellbeing. Treatment and management of PTS symptoms is, therefore, key to the improvement of overall psychological functioning following ACEs.
```

### Paper 25/44 — `P-31EF1E965B`
- **paper_id:** `P-31EF1E965B`
- **Title:** Relationships Among Avoidant Personality Disorder, Social Anxiety Disorder, and Normative Personality Traits: A Twin Study
- **Authors:** Welander-Vatn A, Torvik FA, Czajkowski N, Kendler KS et al. (2019) · **Venue:** Journal of personality disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Avoidant personality disorder (AvPD) and social anxiety disorder (SAD) share risk factors to a substantial degree, and both are characterized by the experience of anxiety in social situations. The authors investigated whether these disorders are differentially related to the Big Five personality traits. They also examined the underlying genetic and environmental influences on these associations. A population-based sample of 1,761 female twins was interviewed at baseline, and 1,471 of these were re-interviewed 10 years later. Associations between AvPD, SAD, and personality traits were investigated with multivariate biometric analyses. The authors found that AvPD and SAD are differentially related to several personality traits at the phenotypic, genetic, and environmental level. The genetic and environmental liability to AvPD could be fully accounted for by the genetic and environmental factors influencing SAD and personality. The findings may increase current etiological understanding of these disorders and inform future classification and treatment efforts.
```

### Paper 26/44 — `P-DDC4700F5F`
- **paper_id:** `P-DDC4700F5F`
- **Title:** Struggling to be a person: Lived experience of avoidant personality disorder
- **Authors:** Sørensen KD, Råbu M, Wilberg T, Berthelsen E (2019) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To better understand the subjective lived experience of persons diagnosed with avoidant personality disorder (AVPD). Methods Persons with an AVPD (N = 15) were interviewed twice with semistructured qualitative interviews and analyzed through interpretative-phenomenological analysis. Persons with first-hand experience of AVPD were included in the research process. Results The superordinate theme, "struggling to be a person," encompassed two main themes. The first, "fear and longing," incorporated the subthemes "longing for connection," "dreading to get close" and "being alone, for better or for worse." The second main theme, "a doubting self," included the subthemes "feeling insecure" and "searching for a sense of self." Conclusions The findings shed light on how the reflexive selves of people with AVPD might struggle with sense-making, sense of agency, and identity. This study underscores how impaired tacit knowledge of social behavior can hamper the process of being a person in relation to others.
```

### Paper 27/44 — `P-0D01346583`
- **paper_id:** `P-0D01346583`
- **Title:** Avoidant personality disorder and social functioning: A longitudinal, observational study investigating predictors of change in a clinical sample
- **Authors:** Kvarstein EH, Antonsen BT, Klungsøyr O, Pedersen G et al. (2021) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Avoidant personality disorder (AvPD) is an understudied, severe disorder. This study includes a clinical sample of AvPD patients ( N = 460) treated within specialist mental health services. Social functioning was repeatedly assessed by self-report: Work and Social Adjustment Scale. Personality functioning (self-report), pretreatment occupational activity, civil status/family situation (self-report), and comorbidity; personality and symptom disorders were assessed at baseline. More extensive baseline impairment of social functioning was significantly associated with poorer personality functioning, occupational inactivity, and a larger number of comorbid PD traits and symptom disorders. Poorer personality functioning and greater comorbidity did not impede improvement. More persisting impairment of functioning was associated with living alone. The study confirms major impairments of social functioning in AvPD, strongly related to personality dysfunction. A slow improvement of social functioning was demonstrated. With the exception of the civil status, living alone, improvement was not impeded by baseline severity aspects. (PsycInfo Database Record (c) 2021 APA, all rights reserved).
```

### Paper 28/44 — `P-1DEBEDB35B`
- **paper_id:** `P-1DEBEDB35B`
- **Title:** [Developmental psychopathology perspective of Social Anxiety Disorder]
- **Authors:** Strell-Zimonyi F, Kovacs A, Miklosi M (2020) · **Venue:** Neuropsychopharmacologia Hungarica : a Magyar Pszichofarmakologiai Egyesulet lapja = official journal of the Hungarian Association of Psychopharmacology
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (social anxiety disorder) with secondary mention)
- **Discipline Hint:** `psychopharmacology` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This review aims to present social anxiety disorder from a developmental psychopathological perspective. Evolutionary theories share the view that social anxiety might be adaptive in specific contexts, and suggest several mechanisms of dysfunction (adaptive trade-off , mismatch, individual differences). The aetiology of social anxiety disorder is characterized by a complex interplay of genetic and environmental factors including gene-environment interactions,correlations and epigenetic mechanisms. Although the main diagnostic criteria of social anxiety disorder are the same throughout the lifespan, developmental characteristics alter its presentation. In children, behavioural symptoms are common. We can view refusal of speech as a specific manifestation of avoidant behaviour related to young age. Therefore, some researchers suggest that selective mutism is an age-specific subtype of the disorder. Even though the majority of researchers agree that behavioural inhibition is an age-specific temperamental risk factor of social anxiety disorder, it might also be viewed as an early, subclinical form of the disorder. In adolescence, as part of the normal development, there is a temporary increase of social anxiety. In this age group, however, there is also an increase in the prevalence of socialanxiety disorder. Adult-onset social anxiety disorder is rare. In adults, social anxiety disorder has to be diff erentiated from avoidant personality disorder. Social anxiety disorder is characterized by strong homotypic continuity, but evidence for a heterotypic continuity is also available,especially with other anxiety disorders and major depression, probably due to shared genetic factors. The developmental psychopathological approach of social anxiety - developmental paths, age-specific characteristics, etc. - may contribute to an early recognition of the disorder and facilitate more effective therapeutic interventions.
```

### Paper 29/44 — `P-E598455F06`
- **paper_id:** `P-E598455F06`
- **Title:** Incorporating narrative repair in the treatment of avoidant personality disorders: A case in point
- **Authors:** Lind M, Simonsen S, Dunlop WL (2021) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Avoidant personality disorder (AvPD) is characterized by multiple struggles, including shyness, feelings of inadequacy, and hypersensitivity to interpersonal judgments. Research indicates that people with AvPD also show disturbances in narrative identity, which is an internal and evolving story created about the personal past, present, and presumed future. Here, the novel Guide for Narrative Repair (GNaR) recently developed by (Thomsen et al., 2020) is introduced as a potentially useful tool to help people with AvPD in crafting more adaptive narrative identities. The guide is brought to life via a case study analysis of Adam, a male outpatient suffering from AvPD. Consistent with the GNaR, disturbances in Adam's storied self are brought to light and ways to facilitate his narrative repair are proposed. We conclude with implications related to the case as well as the potential narrative turn in AvPD treatment.
```

### Paper 30/44 — `P-7893ED8CA3`
- **paper_id:** `P-7893ED8CA3`
- **Title:** The societal costs of avoidant personality disorder
- **Authors:** Sveen CA, Pedersen G, Wilberg T, Kvarstein EH (2025) · **Venue:** Personality and mental health
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 2 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractThe study aims to estimate the societal costs of avoidant personality disorder (AvPD). Cross‐sectional data on AvPD patients during 2017–2020 were retrieved from the quality register of the Norwegian Network for Personality Disorders. Cost estimations were based on a bottom‐up approach, using a structured interview covering the 6‐month period prior to initial assessment. Unit costs were retrieved from public records. The human capital approach was used to calculate productivity losses. Diagnoses were determined according to DSM‐5 by semi‐structured diagnostic interviews (SCID‐5‐PD). Mean societal costs were €19,378 for the total group (N = 410). The subgroup with a single diagnosis (n = 270) incurred €18,818, whereas the subgroup with at least one comorbid PD (n = 140) incurred €20,458. The difference between the two subgroups was not statistically significant. The largest cost component was productivity loss (69%), whereas health service costs constituted 31%. The main contributors to societal costs from the health service cost components were inpatient treatment (18%) and individual outpatient treatment (11%). In conclusion, societal costs for AvPD patients were high, on the same level as borderline PD, schizotypal PD, and schizophrenia, and higher than anxiety disorders, depression, and rheumatoid arthritis. In the future, development of effective AvPD treatment programs enhancing personality functioning and workforce participation is important in order reduce the cost of illness.

INTRODUCTION:
Avoidant personality disorder (AvPD) is a severe mental disorder characterized by pervasive patterns of social inhibition, feelings of inadequacy, and hypersensitivity to negative evaluation (APA, 2013; Weinbrecht et al., 2016). It is a common personality disorder (PD) with a pooled global population prevalence rate of 2.7% (Winsper et al., 2019). In outpatient specialist PD mental health services reported prevalence ranges are 39%–56% (Alnaes & Torgersen, 1988; Hummelen et al., 2007; Sveen, Pedersen, Ulvestad, et al., 2023a). Research on AvPD outlines a pattern of significant psychosocial and occupational impairment, isolation, and experiences of poor life quality (Weinbrecht et al., 2016). With extensive problems of inhibition, introversion, anxiety, and low self‐esteem, relational contexts are challenging, and such problems may complicate AvPD treatment processes (Kvarstein & Karterud, 2013). Although ill health, high costs of health services, poor work functioning, negative stigma, and effective treatments have been documented for borderline PD (BPD) (Keuroghlian et al., 2013; Klein et al., 2022; Storebo et al., 2020), there is far less research on AvPD. The disorder has therefore been characterized as both underrecognized and poorly studied (Lampe & Malhi, 2018; Weinbrecht et al., 2016). More recent studies indicate possible effects of specially focused treatment for patients with AvPD, but evidence is still limited (Simonsen et al., 2022; Weinbrecht et al., 2016; Wibbelink et al., 2023; Wilberg et al., 2023).It is increasingly established that mental disorders constitute a major economic burden to society, due to treatment costs, lost productivity, and high levels of disability‐adjusted life years (Jo, 2014; Murray et al., 2015; Trautmann et al., 2016). In the pursuit of prevention, treatment, and/or rehabilitation, cost‐of‐illness (COI) studies provide useful information on societal costs, which helps policymakers to formulate and prioritize health‐care policies and interventions and eventually allocate health‐care resources in accordance with budget constraints in order to achieve policy efficiency. Furthermore, COI studies identify relevant cost items to be included in cost‐effectiveness or cost‐utility analyses of new interventions (Jo, 2014). Among mental disorders, COI studies are still limited for PDs. Existing research has documented high health service costs and productivity loss among patients with PD in general (Soeteman et al., 2008; Sveen, Pedersen, Ulvestad, et al., 2023a). A few studies have outlined societal costs for BPD, and a single study has focused on the societal costs of schizotypal
```

### Paper 31/44 — `P-296B4E5DB5`
- **paper_id:** `P-296B4E5DB5`
- **Title:** Elevated amygdala activity during reappraisal anticipation predicts anxiety in avoidant personality disorder
- **Authors:** Denny BT, Fan J, Liu X, Ochsner KN et al. (2015) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Avoidant personality disorder is characterized by pervasive anxiety, fear of criticism, disapproval, and rejection, particularly in anticipation of exposure to social situations. An important but underexplored question concerns whether anxiety in avoidant patients is associated with an impaired ability to engage emotion regulatory strategies in anticipation of and during appraisal of negative social stimuli. Methods We examined the use of an adaptive emotion regulation strategy, cognitive reappraisal, in avoidant patients. In addition to assessing individual differences in state and trait anxiety levels, self-reported affect as well as measures of neural activity were compared between 17 avoidant patients and 21 healthy control participants both in anticipation of and during performance of a reappraisal task. Results Avoidant patients showed greater state and trait-related anxiety relative to healthy participants. In addition, relative to healthy participants, avoidant patients showed pronounced amygdala hyper-reactivity during reappraisal anticipation, and this hyper-reactivity effect was positively associated with increasing self-reported anxiety levels. Limitations Our finding of exaggerated amygdala activity during reappraisal anticipation could reflect anxiety about the impending need to reappraise, anxiety about the certainty of an upcoming negative image, or anxiety relating to anticipated scrutiny of task responses by the experimenters. While we believe that all of these possibilities are consistent with the phenomenology of avoidant personality disorder, future research may clarify this ambiguity. Conclusions These results suggest that amygdala reactivity in anticipation of receiving negative social information may represent a key component of the neural mechanisms underlying the heightened anxiety present in avoidant patients.
```

### Paper 32/44 — `P-81F8ABA645`
- **paper_id:** `P-81F8ABA645`
- **Title:** Childhood antecedents of avoidant personality disorder: a retrospective study
- **Authors:** Rettew DC, Zanarini MC, Yen S, Grilo CM et al. (2003) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To explore potential risk factors and early manifestations of avoidant personality disorder (AVPD) by examining retrospective reports of social functioning and adverse childhood experiences. Method Early social functioning and pathological childhood experiences were assessed using the Childhood Experiences Questionnaire-Revised. The responses of 146 adults diagnosed with primary AVPD were compared with a group of 371 patients with other personality disorders as a primary diagnosis and a group of 83 patients with current major depression disorder and no personality disorders, using chi2 analyses. Diagnoses were based on semistructured interviews by trained reliable clinicians. Results Adults with AVPD reported poorer child and adolescent athletic performance, less involvement in hobbies during adolescence, and less adolescent popularity than the depressed comparison group and the other personality disorder group. Reported rates of physical and emotional abuse were higher than the depressed group, but this result was influenced by comorbid diagnoses. Conclusions These results suggest that early manifestations of AVPD are present in childhood but that various forms of abuse are not specific to the disorder.
```

### Paper 33/44 — `P-9A02275666`
- **paper_id:** `P-9A02275666`
- **Title:** Avoidant personality disorder is a separable schizophrenia-spectrum personality disorder even when controlling for the presence of paranoid and schizotypal personality disorders The UCLA family study
- **Authors:** Fogelson DL, Nuechterlein KH, Asarnow RA, Payne DL et al. (2007) · **Venue:** Schizophrenia research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 37 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
It is unresolved whether avoidant personality disorder (APD) is an independent schizophrenia (Sz)-spectrum personality disorder (PD). Some studies find APD and social anxiety symptoms (Sxs) to be separable dimensions of psychopathology in relatives (Rels) of schizophrenics while other studies find avoidant Sxs to be correlated with schizotypal and paranoid Sxs. Rates of APD among first-degree Rels of Sz probands, attention-deficit/hyperactivity disorder (ADHD) probands, and community control (CC) probands were examined. Further analyses examined rates when controlling for the presence of schizotypal (SPD) and paranoid (PPD) personality disorders, differences in APD Sxs between relative groups, and whether APD in Rels of Szs reflects a near miss for another Sz-spectrum PD. Three hundred sixty-two first-degree Rels of Sz probands, 201 relatives of ADHD probands, and 245 Rels of CC probands were interviewed for the presence of DSM-III-R Axis I and II disorders. Diagnoses, integrating family history, interview information, and medical records, were determined. APD occurred more frequently in Rels of Sz probands compared to CC probands (p<0.001) and also when controlling for SPD and PPD (p<0.005). Two Sxs of APD were most characteristic of the Rels of Sz probands: "avoids social or occupational activities..." and "exaggerates the potential difficulties..." 65% of the Rels of Sz probands who had diagnoses of APD were more than one criterion short of a DSM-III-R diagnosis of either SPD or PPD. This indicates that APD is a separate Sz-spectrum disorder, and not merely a sub-clinical form of SPD or PPD.
```

### Paper 34/44 — `P-0484A8FDF4`
- **paper_id:** `P-0484A8FDF4`
- **Title:** Childhood predictors of avoidant personality disorder traits in adolescence: a seven-wave birth cohort study
- **Authors:** Wichstrøm L, Wilberg T, Hartveit Kvarstein E, Steinsbekk S (2025) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `epidemiology` | **Track:** `neurobiology_genetics` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Although it is widely assumed that avoidant personality disorder (AvPD) originates in childhood, there is little prospective research to substantiate this claim. We therefore aimed to determine whether presumed childhood risk factors predict AvPD traits at 16 years. Methods A population-based sample (n = 1,077; 50.9% female) from the 2003 and 2004 birth cohorts in Trondheim, Norway was examined biennially from 4 to 16 years. The number of AvPD traits at the age of 16 was assessed with the structured clinical interview for DSM-5 personality disorders and regressed on the intercept and growth in child risk and protective factors until the age of 14. Results The prevalence of AvPD at the age of 16 was 3.2% (95% CI: 2.2-4.1). Higher levels and an increased number of social anxiety symptoms over time, as well as increased negative affectivity/neuroticism, predicted a higher number of AvPD traits. When the levels and changes in these factors were adjusted for, less and decreasing extraversion forecasted more AvPD traits, as did declining self-worth, higher levels of parental AvPD traits, and increased onlooking behavior. Conclusions Neuroticism, low extraversion, social anxiety symptoms, passive onlooking behavior, and low self-worth predicted a higher number of AvPD traits in adolescence, as did more AvPD traits in parents. Efforts to enhance self-worth, reduce social anxiety, and promote peer interaction among onlooking children may reduce the development of AvPD traits in adolescence.
```

### Paper 35/44 — `P-204E8436AE`
- **paper_id:** `P-204E8436AE`
- **Title:** Explicit and inferred motives for nonsuicidal self-injurious acts and urges in borderline and avoidant personality disorders
- **Authors:** Snir A, Rafaeli E, Gadassi R, Berenson K et al. (2015) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 48 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Non-suicidal self-injury (NSSI) is a perplexing phenomenon that may have differing motives. The present study employed experience sampling methods (ESM) which inquired explicitly about the motives for NSSI, but also enabled a temporal examination of the antecedents/consequences of NSSI, these allowed us to infer other motives which were not explicitly endorsed.Adults (N=152, aged 18–65) with borderline personality disorder (BPD), avoidant personality disorder (APD), or no psychopathology participated in a 3-week computerized diary study. We examined 5 classes of explicit motives for engaging in NSSI, finding support primarily for internally-directed rather than interpersonally-directed ones. We then used multi-level regression to examine changes in affect, cognition, and behavior surrounding moments of NSSI acts/urges compared to control moments (i.e., without NSSI). We examined changes in five scales of inferred motives, designed to correspond to the five classes of explicit motives.The results highlight differing motives for NSSI among individuals with BPD and APD, with some similarities (mostly in the explicit motives) and some differences (mostly in the inferred motives) between the disorders. Despite their infrequent explicit endorsement, fluctuations in interpersonally-oriented scales were found surrounding NSSI acts/urges. This highlights the need to continue attending to interpersonal aspects of NSSI in research and in clinical practice. Additionally, NSSI urges, like acts, were followed by decline in affective/interpersonal distress (although in a delayed manner). Thus, interventions that build distress tolerance and enhance awareness for affective changes, and for antecedent/consequence patterns in NSSI, could help individuals resist the urge to self-injure.

MOTIVES FOR NSSI:
Most recent research on motives for NSSI relies on explicit methods and points to the involvement of aversive self-directed affect (Armey & Crowther, 2008) emotional reactivity (Najmi, Wegner, & Nock, 2007), or emotion regulation processes (Gratz, 2001). Despite the prevalence of NSSI in personality disorders, few of these focused specifically on BPD (Brown, Comtois & Linehan, 2002; Kleindienst, et al., 2008) and none have focused on APD. Nock and Prinstein (2004) proposed a model of NSSI functions defined by the intersection of two dimensions, the first distinguishing internally-directed from interpersonally-directed motives, and the second distinguishing positive and negative reinforcement motives.Internally-directed motives include Emotion Relief (ER) – seen in behaviors enacted to reduce tension or other negative affective states, which is at the center of one influential model of NSSI, the experiential avoidance model (Chapman, Gratz, & Brown, 2006). They also include Feeling Generation (FG) – seen in behaviors enacted to produce a desirable psychological state. Some self-injurers describe a cascade beginning with aversive negative tension, which leads to unreal or numb feelings (Stiglmayr, et al., 2008); this dissociative state precipitates, and is then relieved by, NSSI (Brown, Wilson, & Linehan, 2002). A third class of internally-directed motives, Self-punishment (SP), is seen in self-injury occurring out of self-devaluation, or a belief that one deserves punishment. As it explicitly seeks to generate an experience and not to suppress it, Nock and Prinstein (2004) conceptualized SP as a subtype of FG, Yet SP motives may actually be more similar to ER motives (Turner, Chapman, & layden, 2012), as they serve to reduce aversive states, especially self-focused NA such as shame or guilt.Interpersonally-directed motives include Interpersonal Avoidance (IA) – seen in behaviors enacted to create social distance. Though individuals do endorse IA motives for NSSI (Nock & Prinstein, 2004), these have received little theoretical or empirical attention to date. Interpersonally-directed motives also include Interpersonal Communication (IC) – seen in behaviors enacted to produce some desired response from others, be it attention, care, or help (Brown, Comtois, et al., 2002).

METHODS FOR STUDYING THE MOTIVES FOR NSSI:
Nock and Prinstein’
```

### Paper 36/44 — `P-8CACE98C43`
- **paper_id:** `P-8CACE98C43`
- **Title:** Avoidant personality disorder as a social anxiety phenotype: risk factors, associations and treatment
- **Authors:** Lampe L (2016) · **Venue:** Current opinion in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose of review This article identifies research trends and synthesizes information from recent studies of avoidant personality disorder (AVPD). Recent findings AVPD and social anxiety disorder (SAD) share genetic vulnerability, but may have distinct environmental risk factors that shape qualitative differences. Negative self-concept, shame proneness, and interpersonal hypersensitivity are characteristic of AVPD and may be predisposed to by heritable traits of high negative affectivity and low positive affectivity, and experiences of neglectful or emotionless parents. The interpersonal difficulties of AVPD may be associated with both anxious and avoidant attachment. Most individuals with AVPD do not also meet criteria for SAD. Summary Integrative treatments incorporating cognitive behavioral strategies effective in SAD but also targeting shame aversion and avoidance may be most helpful for AVPD. Therapy adapted to both anxious attachment, associated with heightened interpersonal sensitivity and distress, and avoidant attachment, associated with experiential avoidance, may be optimal, though this is yet to be tested. Effective treatment of AVPD may enhance the outcome of comorbid conditions. More research is needed which compares three social anxiety groups (SAD alone, AVPD alone, and SAD plus AVPD) to further explore these disorders which are highly related, but which may have differences that are clinically relevant for individuals.
```

### Paper 37/44 — `P-616770BC95`
- **paper_id:** `P-616770BC95`
- **Title:** Negative childhood accounts, sensitivity, and pessimism: a study of avoidant personality disorder features in college students
- **Authors:** Meyer B, Carver CS (2000) · **Venue:** Journal of personality disorders
- **Relevance (Agent 2.5):** `manifestation_subtopic` (58.0/100 — Specific clinical subtype or narrow subpopulation slice)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Theory suggests that individuals with avoidant personality disorder (APD) may have experienced rejection or isolation during childhood, that they may be temperamentally hypersensitive, and that they may hold pessimistic expectancies. In a sample of 127 undergraduates, negative childhood memories, sensory-processing sensitivity, and pessimism were assessed. To measure childhood memories, participants wrote open-ended narratives that were evaluated for valence by independent raters. To measure APD features, participants rated the degree of which verbatim DSM-IV criteria were descriptive of themselves. Negative childhood accounts, self-reports of sensory-processing sensitivity, and pessimism were correlated with DSM-IV APD features, even after controlling for the influence of present negative mood. Interactions suggested that pessimism was more strongly related to APD features among participants who were either highly sensitive or recalled adverse childhood experiences (e.g., isolation, rejection, conflict). Implications for theory and intervention are discussed.
```

### Paper 38/44 — `P-3F9F2A9BEA`
- **paper_id:** `P-3F9F2A9BEA`
- **Title:** Association of positive, negative, and disorganized schizotypy with cluster a, borderline, and avoidant personality disorders and traits
- **Authors:** Kwapil TR, Clark HE, Rbeiz KS, Bathery AJ et al. (2022) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `qualitative` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The present study examined the associations of positive, negative, and disorganized schizotypy dimensions assessed by the Multidimensional Schizotypy Scale with 5 interview-rated personality disorder diagnoses and traits in 151 young adults. As hypothesized, all 3 schizotypy dimensions were associated with impaired functioning. Positive schizotypy was associated with schizotypal and borderline personality traits; negative schizotypy was associated with schizotypal, schizoid, paranoid, and avoidant personality traits; and disorganized schizotypy was associated with paranoid, borderline, and avoidant personality disorder traits. Negative schizotypy predicted broad diagnoses of Cluster A personality disorders. Both negative and disorganized schizotypy predicted the broad diagnosis of any of the 5 personality disorders. The study further examined the association of the schizotypy dimensions with the individual personality disorder criteria to better understand the overall associations. Given the common origins and high comorbidity, we examined whether the schizotypy dimensions explained the association of borderline and schizotypal personality disorder traits. Positive and disorganized schizotypy fully mediated the association between borderline and schizotypal traits. In summary, the study replicated and extended previous findings that the schizotypy dimensions are uniquely associated with personality disorders and traits, as well as impaired functioning, in young adults. The study also provided additional support for the construct validity of the Multidimensional Schizotypy Scale and for the use of psychometric assessment of schizotypy. (PsycInfo Database Record (c) 2022 APA, all rights reserved).
```

### Paper 39/44 — `P-BF97526E09`
- **paper_id:** `P-BF97526E09`
- **Title:** The neural correlates of anomalous habituation to negative emotional pictures in borderline and avoidant personality disorder patients
- **Authors:** Koenigsberg HW, Denny BT, Fan J, Liu X et al. (2014) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 60 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectiveExtreme emotional reactivity is a defining feature of borderline personality disorder, yet the neural-behavioral mechanisms underlying this affective instability are poorly understood. One possible contributor would be diminished ability to engage the mechanism of emotional habituation. We tested this hypothesis by examining behavioral and neural correlates of habituation in borderline patients, healthy controls, and a psychopathological control group of avoidant personality disorder patients.MethodDuring fMRI scan acquisition, borderline patients, healthy controls and avoidant personality disorder patients viewed novel and repeated pictures, providing valence ratings at each presentation. Statistical parametric maps of the contrasts of activation during repeat versus novel negative picture viewing were compared between groups. Psychophysiological interaction analysis was employed to examine functional connectivity differences between groups.ResultsUnlike healthy controls, neither borderline nor avoidant personality disorder participants showed increased activity in dorsal anterior cingulate cortex when viewing repeat versus novel pictures. This failure to increase dorsal anterior cingulate activity was associated with greater affective instability in borderline participants. In addition, borderline and avoidant participants showed smaller insula-amygdala connectivity increases than healthy participants and did not show habituation in ratings of the emotional intensity of the images as did healthy participants. Borderline patients differed from avoidant patients in insula-ventral anterior cingulate connectivity during habituation.ConclusionsBorderline patients fail to habituate to negative pictures as do healthy participants and differ from both healthy controls and avoidant patients in neural activity during habituation. A failure to effectively engage emotional habituation processes may contribute to affective instability in borderline patients.

METHODS AND MATERIALS:
ParticipantsA total of 23 borderline patients, 27 avoidant patients, and 28 healthy controls were recruited from outpatient clinics at the Mount Sinai Medical Center and the James J Peters VA Medical Center in New York City and from newspaper and on-line advertisements. Written informed consent was obtained after procedures were fully explained. Four borderline patients, 4 avoidant patients, and 3 healthy controls were excluded because of excessive head motion or inadequate response rates (see supplement for details). Participants in the borderline group met criteria for DSM-IV borderline personality disorder, including the DSM-IV criteria for affective instability (DSM-IV borderline criterion 6) and not meet criteria for schizotypal or avoidant personality disorder. Participants in the avoidant group met DSM-IV criteria for avoidant personality disorder and but not criteria for borderline or schizotypal personality disorder. Participants with potentially confounding Axis I diagnoses and medical conditions, as described in detail in the supplement, were excluded. Participants were required to be free of psychotropic medications for 2 weeks (6 weeks in the case of fluoxetine). Healthy participants did not meet criteria for any DSM-IV Axis I or Axis II disorder. Diagnostic assessments were obtained using the Structured Interview for Personality Disorders for Axis II and Structured Clinical Interview for DSM-IV Axis I Disorders – Patient Edition for Axis I. Our group has achieved an interrater reliability of 0.81 (kappa) for diagnosing borderline personality disorder. All participants were rated for affective instability by means of the Affective Lability Scale (23), and for depression using the Hamilton Depression Rating Scale (HAMD).Sample characteristics are presented in Table 1. The borderline and avoidant groups did not significantly differ in age from the control group. The avoidant participants were slightly younger than the borderline participants (p < .05). The female to male ratio did not differ between groups. As expected, the borderline patients demonstrated greater affective instability as measured by the Affective Lability Sca
```

### Paper 40/44 — `P-92211F7947`
- **paper_id:** `P-92211F7947`
- **Title:** A Preliminary Study of the Interactive Effect of Avoidant Personality Disorder Symptoms and Expressive Suppression on the Outcome of a Psychodynamically Oriented Day Treatment Program
- **Authors:** Ogrodniczuk JS, Kealy D, Cox DW, Mielimąka M et al. (2023) · **Venue:** Psychodynamic psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction: Patients with avoidant personality disorder (AvPD) pathology tend to have poor prognosis in psychotherapy, yet there has been little research conducted to better understand why their outcomes are limited, making it difficult to improve treatments for them. Expressive suppression is a dysfunctional emotion regulation strategy that may exacerbate avoidant tendencies, further complicating the therapeutic process. Methods: Using data from a naturalistic study ( N = 34) of a group-based day treatment program, we examined whether there was an interactive effect of AvPD symptoms and expressive suppression on treatment outcome. Results: Findings revealed a significant moderating effect of expressive suppression on the association between AvPD symptoms and treatment outcome. The outcome for patients with more severe AvPD symptoms was particularly poor when they engaged in high levels of expressive suppression. Discussion: The findings suggest that the combination of significant AvPD pathology and high expressive suppression is associated with poorer responsiveness to treatment.
```

### Paper 41/44 — `P-99721BA00E`
- **paper_id:** `P-99721BA00E`
- **Title:** The development of narrative identity in the psychodynamic treatment of avoidant personality disorder: A case study
- **Authors:** Timberlake AFV, Fesel D (2023) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Avoidant PD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Avoidant personality disorder (AvPD) is characterized by feelings of shyness, inadequacy, and restraint in intimate relationships and has been associated with a disturbance in narrative identity, which is the internalized and evolving story of past, present, and future experiences. Study findings have indicated that an improvement in overall mental health through psychotherapy may increase narrative identity. However, there is a lack of studies incorporating not only the examination of narrative identity development before and after psychotherapy but also within psychotherapy sessions. This case study examined the development of narrative identity in short-term psychodynamic psychotherapy treatment of a patient with AvPD, using therapy transcripts and life narrative interviews before, after, and 6 months following treatment termination. Narrative identity development was assessed in terms of agency, communion fulfillment, and coherence. Results showed that the patient's agency and coherence increased over the course of therapy, whereas communion fulfillment decreased. At the six-month follow-up, agency and communion fulfillment increased, whereas coherence remained stable. The results of this case study suggest that the patient's sense of narrative agency and ability to narrate coherently improved after undergoing short-term psychodynamic therapy. The decrease of communion fulfillment during psychotherapy and later increase after termination suggests that the patient became more aware of conflictual patterns in their relationships, therefore realizing that their wishes and desires were not being fulfilled in their current relationships. This case study displays the possible impact short-term psychodynamic therapy may have by helping patients with AvPD develop a narrative identity.
```

### Paper 42/44 — `P-4245A17A72`
- **paper_id:** `P-4245A17A72`
- **Title:** Level of alexithymia as a measure of personality dysfunction in avoidant personality disorder
- **Authors:** Simonsen S, Eikenaes IU, Bach B, Kvarstein E et al. (2021) · **Venue:** Nordic journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background and objectives Avoidant Personality Disorder (AvPD) is considered a mild to moderate personality disorder. However, few studies have focused on the heterogeneity of AvPD in terms of symptoms and severity. In the current study we set out to replicate and extend earlier findings showing that there is variation among patients with AvPD in terms of alexithymia and, further, that this variation is especially associated with specific facets of personality functioning and is not explained by measures of depression, symptom severity, or co-occurring personality disorder traits. Method We used intake data from a sample of AvPD patients ( n = 56) who had been treated in similar outpatient services. Alexithymia was measured using the Toronto Alexithymia Scale (TAS-20). Patients filled out questionnaires that were analysed using linear regression models. Results and conclusions Using well-established cut-off points for low, intermediate and high levels of alexithymia we found an almost equal distribution of alexithymia groups in our sample. Alexithymia was associated with higher personality dysfunction on twelve out of sixteen facets of personality functioning. For eight of these personality facets the alexithymia total score explained significant variance even after controlling for self-reported depression, symptom severity and clinician ratings of personality disorder. Results suggest that AvPD is heterogeneous and that alexithymia may be important as an indicator of severity of specific personality dysfunction.
```

### Paper 43/44 — `P-4BE38913CC`
- **paper_id:** `P-4BE38913CC`
- **Title:** Combined group and individual therapy for patients with avoidant personality disorder-A pilot study
- **Authors:** Wilberg T, Pedersen G, Bremer K, Johansen MS et al. (2023) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Avoidant personality disorder (AvPD) is a common disorder within mental health services, associated with significant psychosocial impairment. The disorder has been neglected in research. There are currently no evidence-based treatments for AvPD, and there is a need for treatment studies focusing particularly on this form of personality pathology. The present study was a pilot study of combined group and individual therapy for patients with AvPD, based on mentalization-based and metacognitive interpersonal therapy. The aim was to investigate the feasibility of the treatment program and the course of symptoms and personality functioning during treatment and 1-year follow-up. Methods The study included 28 patients. Clinical evaluation at baseline comprised structured diagnostic interviews and patients' self-report of symptoms, psychosocial function, interpersonal problems, personality functioning, alexithymia, self-esteem, attachment style, therapeutic alliance, and client satisfaction. Patients' self-report were repeated at the end of treatment and 1-year follow-up. Results The drop-out rate was 14%. Average treatment length among the 22 treatment completers was 17 months. Mean levels of therapeutic alliance and client satisfaction were satisfactory. Effect sizes were large for global symptom distress, depression, anxiety, and psychosocial adjustment, and in the moderate range for aspects of personality functioning. Yet, the results showed a wide range of outcomes among the patients. Conclusions This pilot study shows promising results for combined group- and individual therapy for AvPD patients with moderate to severe impairment. Larger scale studies should be conducted to increase empirically based knowledge to guide development of differentiated treatments adapted to patients' various levels of AvPD severity and profiles of personality dysfunction.
```

### Paper 44/44 — `P-A78A680170`
- **paper_id:** `P-A78A680170`
- **Title:** Building the alliance and using experiential techniques in the early phases of psychotherapy for avoidant personality disorder
- **Authors:** Centonze A, Popolo R, MacBeth A, Dimaggio G (2021) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Avoidant PD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Individuals experiencing avoidant personality disorder (AvPD) tend to make sense of social interactions via maladaptive self-and other attributions. They also experience difficulties in recognizing emotions. A further feature of AvPD psychopathology is the tendency to resort to maladaptive coping strategies, such as behavioral avoidance and perfectionism. Despite its impact, psychological treatments for AvPD remains poorly investigated. Herein, we describe the first five sessions of Metacognitive Interpersonal Therapy with a 28-year-old woman, whose treatment goal was to reduce social avoidance. We describe how this goal was achieved through a combination of working through the therapeutic relationship, alongside experiential techniques such as guided imagery, rescripting, and bodily work. Through this treatment configuration, the patient was able to increase self-awareness of her own emotions, enabling her to realize that she was guided by rigid schemas; specifically seeing herself as inadequate and others as judgmental. Finally, implications for the treatment of AvPD are discussed.
```
