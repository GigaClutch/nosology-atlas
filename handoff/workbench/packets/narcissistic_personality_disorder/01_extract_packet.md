# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`narcissistic_personality_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/narcissistic_personality_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 3 scouted landmarks) across 11 disciplines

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

# TARGET DIAGNOSIS: Narcissistic Personality Disorder (`narcissistic_personality_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `personality` | **Prevalence:** ~1.0–1.6% community
- **DSM-5-TR:** F60.81 | **ICD-11:** 6D10 (Dissociality / Grandiosity) | **HiTOP:** Antagonistic Externalizing
- **Summary:** Grandiosity (overt or vulnerable), need for admiration, and impaired empathy; widely over-applied in pop psychology relative to clinical diagnostic criteria.
- **Total Corpus Surveyed:** 261 works | **Core Packet:** 44 works across 11 disciplines
- **Relevance Mix:** comorbidity_interface: 1, core_primary: 43
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Clinical Psychology: 8, Cognitive Psychology & Science: 1, Developmental Psychology: 2, Epidemiology: 4, Lived Experience & Mad Studies: 1, Neuroscience: 4, Phenomenology: 2, Philosophy of Psychiatry: 5, Psychiatry & Clinical Medicine: 14, Sociology: 1

Write ONLY the valid JSON array to: `outputs/narcissistic_personality_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-E4D3F16D67`
- **paper_id:** `P-E4D3F16D67`
- **Title:** Phenomenological analysis of the experience of interpersonal relationships in people with vulnerable narcissistic personality disorder
- **Authors:** Safaeian, Elahe, Khosravi, Zohreh, Farah Bijari, Azam, Zahraei, Shaghayegh (2023) · **Venue:** Journal of Research in Psychological Health
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Interpretative phenomenological analysis of six participants gave 11 themes. These include lack of sociability, fragile relationships, passivity and self-censorship out of fear. The article is in Persian with an English abstract, and the year is converted from the Persian date (autumn 1402).
```

### Paper 2/44 — `P-C43F78BDF4`
- **paper_id:** `P-C43F78BDF4`
- **Title:** Modernity and narcissistic personality disorder
- **Authors:** Joel Paris (2014) · **Venue:** Personality Disorders: Theory, Research, and Treatment
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 74 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Hypothesizes that growing cultural narcissism could affect how common NPD is. It warns that psychotherapy, itself a product of modern individualism, may reinforce narcissism unless adapted.
```

### Paper 3/44 — `P-D432025DB9`
- **paper_id:** `P-D432025DB9`
- **Title:** Narcissistic Personality Disorder in Children: Applying a Controversial Diagnosis to Guide Treatment
- **Authors:** Drisko, James Winship (2020) · **Venue:** Psychoanalytic Social Work
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Reviews the limited literature and notes that most criteria treat children as lacking a consolidated personality. A case example illustrates the difficulties of treatment.
```

### Paper 4/44 — `P-BFFBB6BE6C`
- **paper_id:** `P-BFFBB6BE6C`
- **Title:** Diagnosis, Classification, and Assessment of Narcissistic Personality Disorder Within the Framework of Object Relations Theory
- **Authors:** Caligor E, Stern BL (2020) · **Venue:** Journal of personality disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Narcissistic personality disorder (NPD) remains a controversial diagnosis, with lack of consensus on essential features of the disorder and its boundaries. Within the framework of object relations theory (ORT), core organizing, structural features define NPD and provide a coherent conceptual framework for understanding clinical features of the disorder. In the ORT model, both grandiose and vulnerable presentations of NPD are characterized by a specific form of self-pathology, reflecting the impact of a grandiose self-structure in the setting of borderline personality organization. The grandiose self-structure provides some stability of self-functioning but does not confer the self-regulatory capacities provided by normal identity formation and is reliant on maintaining a sense of the self as exceptional. We compare the ORT model of NPD to diagnostic criteria in the Alternative Model for Personality Disorders (AMPD) of the DSM-5, highlighting significant correspondence between the two models as well as conceptual differences.
```

### Paper 5/44 — `P-27F9AD8F34`
- **paper_id:** `P-27F9AD8F34`
- **Title:** "Labeled, Criticized, Looked Down On": Characterizing the Stigma of Narcissistic Personality Disorder
- **Authors:** Finch EF, Mellen EJ (2025) · **Venue:** Personality and mental health
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Narcissistic personality disorder (NPD) is widely thought to be highly stigmatized; however, little empirical research has characterized this stigma. In this investigation, we draw on seminal theories and constructs from the stigma literature to improve the field's understanding of NPD stigma across stigma levels (individual, interpersonal, and structural) and dimensions (concealability, origin, course, disruptiveness, aesthetics, and peril). Participants were mental health clinicians (N = 9) with experience treating NPD. Participants completed semistructured qualitative interviews exploring their observations of NPD stigma. Interview questions were guided by existing stigma frameworks. Responses were then coded thematically using inductive and deductive techniques. Results are reported by theme. Overall, clinicians agreed that NPD was a highly stigmatized disorder in both public and healthcare settings. NPD stigma was consistently reported at the individual, interpersonal, and structural levels and was most salient in the dimensions of course, origin, and peril. Stigma is thought to be a central barrier to diagnosing and treating NPD. More research and clinician education are critical next steps in reducing stigma. This investigation represents an important step forward in the characterization and conceptualization of NPD stigma. Additional work is needed to understand the experience of NPD stigma from the perspective of patients, further quantify potential mental health implications, and identify opportunities for stigma intervention.
```

### Paper 6/44 — `P-375D8E3AC1`
- **paper_id:** `P-375D8E3AC1`
- **Title:** Narcissistic Personality Disorder: Patterns, Processes, and Indicators of Change in Long-Term Psychotherapy
- **Authors:** Ronningstam E, Weinberg I (2023) · **Venue:** Journal of personality disorders
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Change in treatment of narcissistic personality disorder (NPD) has been considered difficult to attain. Aspects of narcissistic pathology, including interpersonal enhancement, avoidance, aggressivity, and control, have contributed to challenges in forming a therapeutic alliance and pursuing treatment towards attainable goals for change and remission. This study, based on a qualitative review of therapists' case reports of individual psychotherapy with eight patients diagnosed with NPD, is the first to identify and explore patterns, processes, and indicators of change in pathological narcissism. All patients showed significant improvement in personality and life functioning, including engagement in work or education and long-term close relationships, with remission of the NPD diagnosis. The process of change was gradual, with some noticeable changes occurring in specific life contexts. Additional factors indicating and contributing to change included patients' motivation and commitment to psychotherapy, reflective ability, emotion regulation, sense of agency, and interpersonal and social engagement.
```

### Paper 7/44 — `P-3711627B70`
- **paper_id:** `P-3711627B70`
- **Title:** Delay discounting and narcissism: A meta-analysis with implications for narcissistic personality disorder
- **Authors:** Coleman SRM, Oliver AC, Klemperer EM, DeSarno MJ et al. (2022) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `meta_analysis` | **Citations:** 5 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Several psychiatric conditions (e.g., substance use, mood, and personality disorders) are characterized, in part, by greater delay discounting (DD)—a decision-making bias in the direction of preferring smaller, more immediate over larger, delayed rewards. Narcissistic personality disorder (NPD) is highly comorbid with substance use, mood, and other personality disorders, suggesting that DD may be a process underpinning risk for NPD as well. This meta-analysis examined associations between DD and theoretically distinct, clinically relevant dimensions of narcissism (i.e., grandiosity, entitlement, and vulnerability). Literature searches were conducted and articles were included if they were written in English, published in a peer-reviewed journal, contained measures of DD and narcissism and reported their association, and used an adult sample. Narcissism measures had to be systematically categorized according to clinically relevant dimensions (Grijalva et al., 2015; Wright & Edershile, 2018). Seven studies met inclusion criteria (N = 2,705). DD was positively associated with narcissism (r = .21; 95% confidence interval [.10, .32]), with this association being largely attributable to measures of trait grandiosity that were used in each study (r = .24; 95% confidence interval [.11, .37]). No studies included diagnostic NPD assessments. These findings provide empirical evidence that DD is related to trait narcissism and perhaps risk for NPD (e.g., grandiosity listed in Criterion B of the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition, alternative model of personality disorders). Considering the positive evidence from this review, and the dearth of research examining DD in individuals with NPD, investigators studying NPD may consider incorporating DD measures in future studies to potentially inform clinical theory and novel adjunctive treatment options.

METHOD:
Search Strategy and Study SelectionThis review followed Preferred Reporting Items for Systematic Reviews and Meta-Analyses guidelines (Figure 1).1 Articles were identified through searches of the PubMed, PsycINFO, and Web of Science databases from inception through January 31, 2021. Search terms included (delay discounting OR temporal discounting OR future discounting OR delayed gratification OR deferred gratification OR delayed reward OR intertemporal choice OR intertemporal preference OR impulsivity OR risk-taking) AND (narcissism OR grandiosity OR entitlement OR exhibitionism OR psychopathy OR machiavellianism OR dark triad). The functional search term narciss* was included to produce studies on NPD and trait narcissism. Although the term vulnerability is associated with a specific narcissism dimension, it was not included in the search, as it was expected to produce excessive literature on irrelevant topics (e.g., socioeconomic vulnerability, childhood vulnerability). Search results were limited to full-text journal articles in the English language and reporting studies conducted with humans. After removing duplicates, the search identified 1,985 articles for title and abstract screening. Reference sections of relevant articles and reviews were also searched, yielding no additional articles.Sulamunn R. M. Coleman and Anthony C. Oliver screened titles and abstracts of these 1,985 articles using the following inclusion criteria: (a) written in English, (b) published in a peer-reviewed journal, (c) contained an assessment of DD, (d) contained a validated assessment of narcissism systematically categorized according to a clinically relevant dimension of narcissism (Grijalva et al., 2015; Wright & Edershile, 2018), (e) reported an association between DD and narcissism, and (f) used an adult sample. This meta-analysis focused on adults because narcissism (e.g., symptoms of NPD) may be highly prevalent during childhood and adolescence but generally decreases over time (Cohen et al., 2005; Hamlat et al., 2020). Articles that both authors recommended were advanced to full-text review (interob-server agreement = 99.7%). Disagreements were discussed until consensus was reached. Seventeen articles advanced to full-text review. Following full-text
```

### Paper 8/44 — `P-2E681D0A4A`
- **paper_id:** `P-2E681D0A4A`
- **Title:** The existential fracture model: reconceptualizing narcissistic personality disorder through a phenomenological-existential lens
- **Authors:** Sun J (2026) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `phenomenology` | **Track:** `neurobiology_genetics` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Current paradigms for understanding Narcissistic Personality Disorder (NPD)—including psychoanalytic, cognitive-behavioral, and neuroscientific approaches—offer valuable insights but remain fragmented. They largely fail to explain the deep motivational structure of narcissism, particularly the co-existence of grandiose and vulnerable subtypes and the disorder’s profound resistance to treatment. This paper proposes an integrative meta-theoretical framework, the Existential Fracture model, to re-conceptualize NPD not merely as a cluster of symptoms but as a fundamental crisis of meaning arising from a systematic dissociation between primary lived experience and secondary symbolic representation. Drawing on Jaspers’ phenomenological psychopathology and Heidegger’s existential analytics, the model posits that narcissistic pathology originates from a collapse of ontological security and the individual’s world-picture (Weltbild). In response to existential “boundary situations” (Grenzsituationen), such as the awareness of mortality, the individual constructs a rigid, performative “idealized self” as a defensive fantasy of special exemption. This paper further integrates the Buddhist critique of “self-grasping” (atma-graha) to illuminate the narcissistic attachment to a fictional self-entity and the instrumentalization of others. The analysis reveals that both grandiose and vulnerable narcissism represent divergent defensive strategies against the same core existential anxieties, rooted in a fractured relationship with time, death, and intersubjectivity. The clinical implications call for a paradigm shift from symptom correction to ontological transformation. Therapeutic practices informed by phenomenological reduction, death awareness meditation, and mindful non-attachment are proposed to facilitate the move from a performative existence to an authentic one by rebuilding the capacity for symbolic integration of primary experience. This theoretical synthesis provides a robust platform for future research and humane clinical intervention, bridging subjective meaning-making with objective clinical observation.

INTRODUCTION:
1IntroductionNarcissistic Personality Disorder (NPD) is a major diagnostic category within the DSM-5 classification of personality disorders, characterized by grandiosity, a need for admiration, and a marked deficit in empathy (1). While this descriptive diagnostic system demonstrates high clinical reliability, it possesses fundamental limitations in explaining the underlying dynamic mechanisms of narcissistic personality. As noted by Cain et al. (2), the current diagnostic criteria fail to adequately differentiate the qualitative distinctions between adaptive and pathological narcissism, nor do they elucidate the ontological roots of the collapse within the narcissist’s internal meaning system. Crucially, the DSM framework reduces narcissism to a collection of overt behavioral symptoms, overlooking its psychopathological essence as a rupture in the “self-world” relationship at an ontological level. This oversight is compounded by the model’s failure to adequately explain the distinction between grandiose and vulnerable manifestations of NPD—a distinction empirically established in contemporary personality psychology (e.g., 3). While often treated as stable subtypes, an alternative perspective, more aligned with the humanistic-existential tradition, views these as dynamic defensive positions that an individual may oscillate between, reflecting different strategies to manage the same core existential anxiety (4). This oversight often confines therapeutic interventions to behavioral modification, making fundamental structural change difficult to achieve.Current research on narcissism is marked by significant theoretical fragmentation. The psychoanalytic tradition (5, 6), while profoundly revealing the causal links between early attachment trauma and narcissistic defenses, falls into the pitfall of childhood determinism. It cannot sufficiently explain why similar traumatic experiences lead to markedly different personality manifestations—such as grandiose or vulnerable narcissism—or account for other nua
```

### Paper 9/44 — `P-1FD1994EB5`
- **paper_id:** `P-1FD1994EB5`
- **Title:** Gender Differences in Borderline Personality Disorder: Results From a Multinational, Clinical Trial Sample
- **Authors:** Silberschmidt A, Lee S, Zanarini M, Schulz SC (2015) · **Venue:** Journal of personality disorders
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (borderline personality disorder) with secondary mention)
- **Discipline Hint:** `anthropology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 43 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study aims to extend previous research by considering gender differences in borderline personality (BPD) using both dimensional self-reported and clinical measures of symptomatology. Drawing from a cross-cultural, clinical trial sample, the authors compared female and male BPD subjects (N = 770; 211 male) between the ages of 18 and 65 using diagnostic and self-report data. The authors found that women with BPD have greater hostility and relationship disruption than men. Gender differences in eating disorders, particularly bulimia, are more divergent than in the general population. Generally, gender differences in BPD in this sample are consistent with known general population differences. Women show greater overall symptomatology, including depressive, anxious, and somatic symptoms. Men have higher rates of antisocial personality disorder and a trend toward higher rates of narcissistic personality disorder. However, several gender differences consistently found in the general population are not present in this BPD sample. There are no differences in aggression, suicidality, substance abuse, panic disorder, or obsessive-compulsive disorder. Gender differences in major depression and posttraumatic stress disorder are attenuated. These findings support the conclusion that BPD may diminish normal gender differences.
```

### Paper 10/44 — `P-39D36D0197`
- **paper_id:** `P-39D36D0197`
- **Title:** Fear and decision-making in narcissistic personality disorder-a link between psychoanalysis and neuroscience
- **Authors:** Ronningstam E, Baskin-Sommers AR (2013) · **Venue:** Dialogues in clinical neuroscience
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Linking psychoanalytic studies with neuroscience has proven increasingly productive for identifying and understanding personality functioning. This article focuses on pathological narcissism and narcissistic personality disorder (NPD), with the aim of exploring two clinically relevant aspects of narcissistic functioning also recognized in psychoanalysis: fear and decision-making. Evidence from neuroscientific studies of related conditions, such as psychopathy, suggests links between affective and cognitive functioning that can influence the sense of self-agency and narcissistic self-regulation. Attention can play a crucial role in moderating fear and self-regulatory deficits, and the interaction between experience and emotion can be central for decision-making. In this review we will explore fear as a motivating factor in narcissistic personality functioning, and the impact fear may have on decision-making in people with pathological narcissism and NPD. Understanding the processes and neurological underpinnings of fear and decision-making can potentially influence both the diagnosis and treatment of NPD.
```

### Paper 11/44 — `P-8C322D4E60`
- **paper_id:** `P-8C322D4E60`
- **Title:** Structural brain alterations in young adult males with narcissistic personality disorder: a diffusion tensor imaging study
- **Authors:** Lou J, Sun Y, Cui Z, Gong L (2023) · **Venue:** The International journal of neuroscience
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purposes 1. To find a difference in white matter (WM) between young adult males with narcissistic personality disorder (NPD) and healthy controls (HCs). 2. To find some correlations between white matter in the abnormal regions of NPD group and the pathological narcissism inventory (PNI). Materials and methods Eighteen male participants with NPD (age M = 18.39, SD = 0.164; education M = 12.33, SD = 0.14) were included in our experiment. NPD participants met the DSM-IV criteria for NPD and without other personality disorders evaluated by trained clinical psychiatrists using the Structured Clinical Interview of DSM-IV for Personality Disorders (SCID-II). Moreover, healthy controls were also confirmed to be free of any axis I or II disorders and matched with education level, age and handedness (age M = 18.83 years, SD = 0.246; education M = 12.56, SD = 0.202; all participants were right handed). Those who have had major life events in the last six months, mental and physical illnesses, claustrophobia and oral implants have been excluded. We used tract-based spatial statistics (TBSS) on diffusion tensor images (DTI) and analysis of Pearson correlation between abnormal brain regions of white matter fibers and the pathological narcissism inventory. Results There was no significant difference in age and education level between NPD and HCs ( p > 0.05). There were significant differences in PNI score and its subscales between NPD group and HCs ( p Conclusions The decreased brain white matter microstructures among three clusters were found in the association, projection/thalamic and connection pathways of white matter in young adult males with NPD. The abnormal white matter brain regions may be one of the neuropathological basis of the pathogenesis of young males with NPD, and it may be related to white matter development in early adulthood.
```

### Paper 12/44 — `P-27CBAE1027`
- **paper_id:** `P-27CBAE1027`
- **Title:** Impact of Parental Narcissistic Personality Disorder on Parent-Child Relationship Quality and Child Well-Being: A Systematic Review
- **Authors:** Orovou E, Jotautis V, Vousoura E, Koutelekos I et al. (2025) · **Venue:** Cureus
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Parental narcissistic personality disorder (NPD) and narcissistic traits have been increasingly implicated in maladaptive parenting behaviors, emotional unavailability, and disrupted parent-child relationships, all of which are critical determinants of children’s psychological and relational development. Despite growing clinical concern, empirical findings on the impact of parental narcissism on child mental health and attachment-related outcomes remain fragmented and conceptually inconsistent. This review synthesizes quantitative research published between 2015 and 2024 to examine the effects of parental NPD and narcissistic traits on parent-child relationship quality and child psychological outcomes. A systematic search of major electronic databases identified eight eligible empirical studies. Across studies, parental narcissism was associated with poorer relational and psychological outcomes in children, with effects varying by narcissism subtype, trait facet, and developmental context. Antagonistic facets of grandiose narcissism were consistently linked to colder and more conflictual parent-child relationships, whereas agentic facets showed neutral or context-dependent associations. Vulnerable narcissism was more strongly associated with child maladjustment through mechanisms such as attachment insecurity, scapegoating, and maladaptive parenting practices. Overall, the findings underscore the importance of differentiating narcissism subtypes and identifying relational mediators to clarify pathways of risk and to inform targeted preventive and clinical interventions.

INTRODUCTION AND BACKGROUND:
The parent-child relationship constitutes the cornerstone of children’s psycho-emotional development, shaping early expectations of interpersonal interactions, emotional regulation capacities, and the foundations of identity formation [1]. When this relationship is compromised by parental psychopathology, particularly personality disorders, the ability to respond consistently and sensitively to a child’s needs is disrupted [2]. Attachment theory posits that secure attachment develops when caregivers are consistently responsive and emotionally available, enabling children to regulate affect, explore their environment, and form stable internal working models of relationships [1]. In contrast, insecure attachment emerges in the context of inconsistent, rejecting, or emotionally dysregulated caregiving and is commonly associated with heightened emotional distress, maladaptive emotion regulation strategies, and increased vulnerability to internalizing and externalizing psychopathology across development [1,2].Narcissistic personality disorder (NPD), defined by an excessive need for admiration, a lack of empathy, and a distorted self-perception, is particularly concerning in this context [3]. Conceptually, NPD comprises two distinct dimensions: grandiose narcissism and vulnerable narcissism [4,5]. Grandiose narcissism is associated with inflated self-image, dominance, entitlement, and a propensity to exploit others, often accompanied by emotional coldness and lack of reciprocity [6,7]. Parents with such traits may view their child as an extension of the self, reinforcing achievement and conformity to parental expectations while withholding affection when the child demonstrates independence or perceived weakness [6,7]. In contrast, vulnerable narcissism is marked by fragile self-esteem, emotional hypersensitivity, and heightened reactivity to perceived criticism [8]. Parents characterized by this profile frequently misinterpret their child's behavior, reacting with distress and expecting the child to satisfy their own need for reassurance. This interaction risks leading to "parentification," a situation where the child takes on a caregiving role for the emotionally unstable parent [9].The present review conceptualizes NPD in accordance with the DSM-5, which characterizes NPD as a pervasive pattern of grandiosity (in fantasy or behavior), a need for admiration, and a lack of empathy [1,10]. However, contemporary research differentiates between grandiose and vulnerable subtypes, often operationalized through trait-based measur
```

### Paper 13/44 — `P-3A0D1A498D`
- **paper_id:** `P-3A0D1A498D`
- **Title:** Prevalence, correlates, disability, and comorbidity of DSM-IV narcissistic personality disorder: results from the wave 2 national epidemiologic survey on alcohol and related conditions
- **Authors:** Stinson FS, Dawson DA, Goldstein RB, Chou SP et al. (2008) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 174 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives To present nationally representative findings on prevalence, sociodemographic correlates, disability, and comorbidity of narcissistic personality disorder (NPD) among men and women. Method Face-to-face interviews with 34,653 adults participating in the Wave 2 National Epidemiologic Survey on Alcohol and Related Conditions conducted between 2004 and 2005 in the United States. Results Prevalence of lifetime NPD was 6.2%, with rates greater for men (7.7%) than for women (4.8%). NPD was significantly more prevalent among black men and women and Hispanic women, younger adults, and separated/divorced/widowed and never married adults. NPD was associated with mental disability among men but not women. High co-occurrence rates of substance use, mood, and anxiety disorders and other personality disorders were observed. With additional comorbidity controlled for, associations with bipolar I disorder, post-traumatic stress disorder, and schizotypal and borderline personality disorders remained significant, but weakened, among men and women. Similar associations were observed between NPD and specific phobia, generalized anxiety disorder, and bipolar II disorder among women and between NPD and alcohol abuse, alcohol dependence, drug dependence, and histrionic and obsessive-compulsive personality disorders among men. Dysthymic disorder was significantly and negatively associated with NPD. Conclusions NPD is a prevalent personality disorder in the general U.S. population and is associated with considerable disability among men, whose rates exceed those of women. NPD may not be as stable as previously recognized or described in the DSM-IV. The results highlight the need for further research from numerous perspectives to identify the unique and common genetic and environmental factors underlying the disorder-specific associations with NPD observed in this study.
```

### Paper 14/44 — `P-666940F572`
- **paper_id:** `P-666940F572`
- **Title:** Subtypes, dimensions, levels, and mental states in narcissism and narcissistic personality disorder
- **Authors:** Levy KN (2012) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Various conceptualizations of subtypes, levels, and dimensions of narcissism and narcissistic personality disorder (NPD) are considered with a particular focus on overt grandiose presentations and covert vulnerable presentations. Evidence supporting this distinction and clinical vignettes to illustrate it are presented as well as their implications for clinical work with NPD patients. The research and clinical evidence points to the conclusion that these broad categorical subtypes are better conceptualized as dimensions on which individual patients vary on relative levels, thus suggesting that grandiose and vulnerable presentations represent two sides of the same coin. A case example and clinical implications are provided and discussed.
```

### Paper 15/44 — `P-41203A04E2`
- **paper_id:** `P-41203A04E2`
- **Title:** Filling the form: Expressive Therapies Continuum-guided treatment of narcissistic personality disorder
- **Authors:** Hinz LD (2024) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Sara was a 65-year-old Caucasian woman who requested art therapy after the death of her partner. She had experienced incest by her father and verbal abuse by her mother until she left home at 21. Her life was characterized by broken relationships due to alienating anger outbursts and an interrupted work history; she met three criteria for narcissistic personality disorder. Sara initially was socially isolated and intellectualizing. She desired recognition but was fearful of exposure. The Expressive Therapies Continuum (ETC) theoretical framework, which consisted of a gradual progression from cognitively-dominated sessions to more emotionally focused processing, guided the therapeutic work. The ETC theory encourages transparency and collaboration between therapist and client regarding therapeutic tasks and goals, and provides a framework for addressing and repairing ruptures in the therapeutic alliance. Art therapy began with the cognitive tasks which Sara completed relatively comfortably, then encouraged integration of emotion via expressive writing, diagrams, and body mapping. Through careful attention to repair of ruptures by directly discussing and adapting the direction and tasks of therapy, Sara slowly was able to experience emotions other than anger. She integrated cognitive and emotional insights about her life and developed empathy for her childhood self. At termination Sara had cultivated two friendships and met only one criterion of NPD. Limitations of this case study include a lack of research evidence for ETC-guided art therapy with NPD clients and by the retrospective approach. Future research efforts could provide this support by encouraging clinicians to conduct prospective case study research.
```

### Paper 16/44 — `P-015AC09554`
- **paper_id:** `P-015AC09554`
- **Title:** A systematic review on the relationship between antisocial, borderline and narcissistic personality disorder diagnostic traits and risk of violence to others in a clinical and forensic sample
- **Authors:** Lowenstein J, Purvis C, Rose K (2016) · **Venue:** Borderline personality disorder and emotion dysregulation
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `systematic_review` | **Citations:** 13 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Risk assessments identify the presence of a Personality Disorder diagnosis as relevant to future violence. At present, risk assessments focus on the presence of the disorder rather than identifying key traits related to risk. Systematic searches of three databases were conducted from January 2000 until August 2014. Of 92,143, 15 studies met the inclusion criteria. A lack of empirical research was found focusing on individual traits; instead most considered PD diagnosis as a sole entity. A preliminary model has been developed detailing the link between potential interactions of diagnostic traits and risk of violence. Recommendations for future research are made.

BACKGROUND:
Personality disorders and riskThe process of assessing and managing risk continues to evolve, with the hope of ever increasing accuracy. This is never truer than in the domain of Personality Disorder (PD), with current approaches to risk assessment “failing to provide a systematic framework for assessors to use to make sense of the heterogeneous presentations typically found in individuals with Personality Disorder and violence” ([33], pp.610).Davison and Janca [8] emphasise the need to employ an integrated risk framework that considers the diagnostic traits of PDs and their co-morbidity with other known risk factors. Although the HCR-20 V3 [12] includes the concept of PD in its assessment proforma, there is the need for a more expansive approach, as it fails to attend to individual traits which are considered to be linked to violence and are thus relevant when developing a formulation for the management in the long and short term. It also regards Antisocial Personality Disorder (ASPD) and/or psychopathy as the leading PD diagnosis to consider in risk management.Identifying relevant personality traits that are empirically linked to violence, would be a more comprehensive method of formulating individualised risk assessment and management plans, than purely relying on a diagnostic entity which can often be heterogeneous. Focusing on PD diagnoses alone in risk assessment is precarious as it fails to take into account the complexity of a clinical diagnosis, and risks the oversight of relevant information [10] such as severity of personality difficulties, protective personality traits and treatment responsiveness.Defining violenceViolence has been explicitly identified as a significant public health problem and currently, a number of widely used definitions and concepts of violence are used within the public health field [39]. For the purposes of this paper, violence is defined as “actual, attempted, or threatened infliction of bodily harm of another person” ([12], pp.2), and includes serious psychological harm, defined as causing “fear of physical injury, as well as other emotional, mental, or cognitive consequences that subsequently interfere with health or well-being” ([12], pp.3). This definition is taken from the widely used HCR-20 Version 3 violence risk assessment tool and is consistent with the World Health Organisation’s definition of ‘interpersonal violence’ [30]. Five key aspects of this definition are deemed important by Douglas and colleagues:The focus is on behaviour that is, or can be linked to physical or serious psychological harm as previously defined. Acts serious enough for the perpetrator to be charged are considered violent.The physical or serious psychological harm must impact on others aside from the perpetrator (e.g. self-harm may be included if others also suffer harm).Diverse behaviour including complete, incomplete and planned/attempted acts may be included as well as a single incident versus a more chronic pattern.The behaviours above are purposeful and engaged in with the general aim of inciting physical or serious psychological harm on others.The behaviour is not sanctioned either through legal means or through consent from a victim (e.g. Mixed martial arts). Overall, Douglas et al. [12] acknowledge the difficulties in defining the term (and the implications that this has on risk assessment) but suggest an overall summary of violence as occurring when; a person engaged in an act (or omission) with some degree of wilf
```

### Paper 17/44 — `P-4C5EEDF9AA`
- **paper_id:** `P-4C5EEDF9AA`
- **Title:** Computational phenomenology of self and time in borderline and narcissistic personality disorders: cross-group supervised semantic differential
- **Authors:** Plisiecki H, Sterna A, Maciejewska E, Moskalewicz M (2026) · **Venue:** Scholarly source
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Bridging computational phenomenology with phenomenological psychopathology requires methods that preserve the lived, contextual texture of clinical narratives while still enabling statistical inference. The Supervised Semantic Differential (SSD) supports this goal by measuring and explaining how speakers construe target concepts from language, aggregating pretrained word embeddings from local contexts around lexically anchored concept references to derive interpretable semantic directions. Here, we adapt SSD for cross-group comparison by combining permutation-based inference with centroid-contrast interpretation of personal concept vectors. We apply the method to Polish life-story clinical interviews from in-patients with Borderline Personality Disorder (BPD), Narcissistic Personality Disorder (NPD), and a non-clinical control group ($N=62$), focusing on the concepts of self and time. Self-concept representations show robust omnibus and pairwise separations across all groups, indicating broad cross-diagnostic differences in narrative self-construal. In contrast, time-concept differences are driven primarily by BPD-related contrasts, with no reliable separation between NPD and controls, suggesting BPD-specific disruption of lived temporality. Qualitative cluster interpretation indicates that BPD narratives organize experience through relationally contextualized affective episodes and potentially crisis-linked temporal scaffolding (explicit dates, durations, and waiting), whereas NPD self-construal is comparatively decontextualized and self-referential, emphasizing regulation, stability/variability talk, and low-arousal negative affect. We relate these findings to existing phenomenological accounts of disturbed self-experience and temporality in personality disorders.
```

### Paper 18/44 — `P-0E2BA2D508`
- **paper_id:** `P-0E2BA2D508`
- **Title:** Reduced frontal cortical tracking of conflict between self-beneficial versus prosocial motives in Narcissistic Personality Disorder
- **Authors:** Stolz DS, Vater A, Schott BH, Roepke S et al. (2021) · **Venue:** NeuroImage. Clinical
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Narcissistic Personality Disorder (NPD) entails severe impairments in interpersonal functioning that are likely driven by self-beneficial and exploitative behavior. Here, we investigate the underlying motivational and neural mechanisms of prosocial decision-making by experimentally manipulating motivational conflict between self-beneficial and prosocial incentives. One group of patients diagnosed with NPD and a group of healthy controls (CTL) were scanned using functional magnetic resonance imaging while performing a prosocial decision-making task. In this task, we systematically varied the level of conflict between self-beneficial and prosocial options on each trial. We analyzed choice behavior, response times, and neural activity in regions associated with conflict monitoring to test how motivational conflict drives prosocial choice behavior. Participants in the NPD group behaved less prosocially than the CTL group overall. Varying degrees of motivational conflict between self-beneficial and prosocial options induced response variability in both groups, but more so in the CTL group. The NPD group responded faster than the CTL group, unless choosing prosocially, which slowed response times to a level comparable to the CTL group. Additionally, neural activity tracking motivational conflict in dorsomedial prefrontal cortex was reduced in the NPD group. Collectively, low generosity in NPD appears to arise from reduced consideration of prosocial motives, which obviates motivational conflict with self-beneficial motives and entails reduced activity in neural conflict monitoring systems. Yet, our data also indicate that NPD is not marked by an absolute indifference to others' needs. This points to potentials for improving interpersonal relationships, effectively supporting the well-being of patients and their peers.
```

### Paper 19/44 — `P-6AA4F30597`
- **paper_id:** `P-6AA4F30597`
- **Title:** Prevalence and Interpersonal Implications of Narcissistic Traits Among University Students in Bangladesh: An Explanatory Sequential Mixed-Methods Study
- **Authors:** Akter S, Sharior F, Chowdhury NMRA, Baset Ku (2026) · **Venue:** Scholarly source
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Abstract Background Narcissistic personality disorder (NPD) is a multifaceted mental disorder that has consequences for people’s self-efficacy, interaction with others, and social behavior. NPD exists along a continuum within the general population and can influence interpersonal functioning even at subclinical levels. Emerging adulthood represents a critical developmental period during which personality characteristics interact with evolving social roles and relationships. Although narcissistic traits have been widely studied in Western contexts, limited research has examined their prevalence and interpersonal implications among university students in South Asian societies such as Bangladesh, where collectivist norms and kinship-based social structures remain influential. This study examined the prevalence of narcissistic traits among Bangladeshi university students and explored how elevated narcissistic traits influence interpersonal relationships. Methods We conducted an explanatory sequential mixed-methods study to investigate narcissistic traits among undergraduate and postgraduate students at Comilla University, Bangladesh. A cross-sectional survey of 249 students assessed narcissistic tendencies via an adapted Likert-scale version of the Narcissistic Personality Inventory-16 (NPI-16). Descriptive statistics and subgroup comparisons were used to examine variation across demographic characteristics. In the qualitative phase, 15 students with relatively high narcissistic scores were purposively selected for in-depth semistructured interviews to explore how narcissistic traits influence friendships, family relationships, and communication patterns. Qualitative data were analyzed via thematic analysis. Results Narcissistic trait scores were moderately distributed across the sample, with minimal variation by gender, age group, or previous mental health history, although rural students reported slightly higher average scores than urban students did. The qualitative analysis identified five interconnected themes: friendship as reciprocal exchange, selective association and control, emotional distance in communication, defensiveness and fragility in relationships, and conditional family connectedness. The participants commonly described relationships as instrumental and self-protective, characterized by limited emotional disclosure, heightened sensitivity to criticism, and selective emotional investment. Conclusions Narcissistic traits are relatively common among the university students we studied and can influence interpersonal relationships in both peer and family contexts. Addressing relational competencies such as empathy, communication, and conflict management within university support programs may help promote healthier interpersonal environments and improve student well-being.
```

### Paper 20/44 — `P-A717E2852F`
- **paper_id:** `P-A717E2852F`
- **Title:** Two subtypes of narcissistic personality disorder
- **Authors:** Gabbard GO (1989) · **Venue:** Bulletin of the Menninger Clinic
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 73 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The spectrum of narcissistic disturbances described in the psychoanalytic literature is not reflected in the rather narrow criteria of the third revised edition of the Diagnostic and Statistical Manual of Mental Disorders (DSM-III-R, American Psychiatric Association, 1987). Narcissistic personality disorder can be conceptualized as occurring on a continuum between two extremes. At one end of the continuum is the oblivious subtype, and on the other end is the hypervigilant subtype. These two entities may be distinguished by characteristic transference and countertransference patterns.
```

### Paper 21/44 — `P-5F4A92BD8B`
- **paper_id:** `P-5F4A92BD8B`
- **Title:** Pathological narcissism and narcissistic personality disorder
- **Authors:** Pincus AL, Lukowitsky MR (2010) · **Venue:** Annual review of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 351 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
We review the literature on pathological narcissism and narcissistic personality disorder (NPD) and describe a significant criterion problem related to four inconsistencies in phenotypic descriptions and taxonomic models across clinical theory, research, and practice; psychiatric diagnosis; and social/personality psychology. This impedes scientific synthesis, weakens narcissism's nomological net, and contributes to a discrepancy between low prevalence rates of NPD and higher rates of practitioner-diagnosed pathological narcissism, along with an enormous clinical literature on narcissistic disturbances. Criterion issues must be resolved, including clarification of the nature of normal and pathological narcissism, incorporation of the two broad phenotypic themes of narcissistic grandiosity and narcissistic vulnerability into revised diagnostic criteria and assessment instruments, elimination of references to overt and covert narcissism that reify these modes of expression as distinct narcissistic types, and determination of the appropriate structure for pathological narcissism. Implications for the fifth edition of the Diagnostic and Statistical Manual of Mental Disorders and the science of personality disorders are presented.
```

### Paper 22/44 — `P-A0AD305128`
- **paper_id:** `P-A0AD305128`
- **Title:** Prevalence and treatment of narcissistic personality disorder in the community: a systematic review
- **Authors:** Dhawan N, Kunik ME, Oldham J, Coverdale J (2010) · **Venue:** Comprehensive psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Few studies have examined the prevalence and treatment of narcissistic personality disorder (NPD). Method We systematically reviewed studies of NPD that used suitable diagnostic methods in adult nonclinical samples and evaluated their strengths and weaknesses. Searches were conducted of MEDLINE (using both MeSH category and free-word search terms), PsycINFO, and PsycLIT for articles in English from January 1980 to August 2008 using the terms Narcissis* and prevalence, of unpublished work identified via contacts with experts in the field, of books on personality disorders, and of reference lists from relevant articles and books. We evaluated articles using a 6-point epidemiologic quality tool that we developed. To determine the most efficacious treatments for NPD without other comorbidities, we performed searches using Narcissis*, pharmacology, clinical pharmacology, therapeutics, and psychotherapy for reports of controlled trials from January 1980 to August 2008. Results We identified 7 prevalence studies that had used a structured or semistructured interview, 5 of which scored 5/6 using the epidemiologic quality tool. Mean prevalence was 1.06%, and the range was 0% to 6.2%. We found no studies of treatment meeting our inclusion criteria. Conclusions There was an overall finding of a low prevalence of NPD in adult nonclinical samples. Changes in the classification system might promote further empirical investigations.
```

### Paper 23/44 — `P-79CC2CE05A`
- **paper_id:** `P-79CC2CE05A`
- **Title:** Local inefficiency of the default mode network in young men with narcissistic personality disorder
- **Authors:** Cao C, Lou J, Liu W (2022) · **Venue:** Neuroscience letters
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Neuroimaging studies have shown structural deficits in the default mode network (DMN) in patients with narcissistic personality disorder (NPD); however, the functional basis of the DMN in NPD remains unclear. This study aimed to explore the functional basis of the DMN in NPD from the perspective of the connectome. Nineteen young male patients with NPD (mean age, 18.47 ± 0.77 years; range, 18-20 years) and 19 young male healthy control (HC) participants (mean age, 19.05 ± 1.31 years; range, 18-22 years) were recruited for resting-state functional magnetic resonance imaging examinations. The DMN architecture was depicted by 20 DMN subregions. Graph theory approaches were applied to investigate the functional topology within the DMN in NPD, and Pearson correlations between network parameters and psychological scores were assessed. The NPD group demonstrated topological anomalies in the DMN indicated by a decrease in the clustering coefficient and local efficiency compared with the HC group. Additionally, the NPD group showed increased nodal clustering and efficiency in the right posterior cingulate cortex. In the NPD group, local efficiency within the DMN was found to be positively correlated with the Narcissistic Personality Inventory score and negatively correlated the Hiding the Self score. The NPD group showed abnormal topology within the DMN, indicating that the functional segregation of the DMN is disturbed in NPD. The destroyed topology of the DMN may represent a functional basis of the pathogenesis of NPD in young adult males and may be related to the increased vulnerability in NPD, including hiding the self.
```

### Paper 24/44 — `P-AD282A14E9`
- **paper_id:** `P-AD282A14E9`
- **Title:** Measurement non-invariance of DSM-IV narcissistic personality disorder criteria across age and sex in a population-based sample of Norwegian twins
- **Authors:** Kubarych TS, Aggen SH, Kendler KS, Torgersen S et al. (2010) · **Venue:** International journal of methods in psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `neurobiology_genetics` | **Design Hint:** `epidemiological_cohort` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
We investigated measurement non-invariance of DSM-IV narcissistic personality disorder (NPD) criteria across age and sex in a population-based cohort sample of 2794 Norwegian twins. Age had a statistically significant effect on the factor mean for NPD. Sex had a statistically significant effect on the factor mean and variance. Controlling for these factor level effects, item-level analysis indicated that the criteria were functioning differently across age and sex. After correcting for measurement differences at the item level, the latent factor mean effect for age was no longer statistically significant. The mean difference for sex remained statistically significant after correcting for item threshold effects. The results indicate that DSM-IV NPD criteria perform differently in males and females and across age. Differences in diagnostic rates across groups may not be valid without correcting for measurement non-invariance.
```

### Paper 25/44 — `P-895181FFA4`
- **paper_id:** `P-895181FFA4`
- **Title:** [Comparison of Kernbergs and Kohuts Theory of Narcissistic Personality Disorder]
- **Authors:** Schmıdt A (2019) · **Venue:** Turk psikiyatri dergisi = Turkish journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Narcissism is a recurring topic of psychoanalysis since its beginningand has gained a place in everyday language of modern societies.However, there still exist gaps and limitations in our knowledge ofnarcissistic personality disorder (NPD), which presents the need forbetter integration of already existent theoretical conceptualisations ofthe disorder. In the present paper, we have examined the theories of,Otto Kernberg and Heinz Kohut, the two most influential, howeverdisagreeing, psychoanalytic thinkers on the topic. For the purpose ofthe comparative review, we have examined multiple convergences anddivergences of their theories. We have examined the development ofnormal narcissism of infancy and childhood, which is essential forhealthy development of the individual; characteristics and course ofpathology conceptualisation, in which we also addressed the cause andsource of the pathology; attitudes and behaviours relating to objectrelations; classification of the pathology; and treatment applications.The review indicates that, despite divergences, both theories represent avaluable theoretical perspective of the disorder, which can be observedin the modern application of these theories in different evidence basedpsychoanalytic treatments.
```

### Paper 26/44 — `P-D79A36F343`
- **paper_id:** `P-D79A36F343`
- **Title:** A comparison of the criterion validity of popular measures of narcissism and narcissistic personality disorder via the use of expert ratings
- **Authors:** Miller JD, McCain J, Lynam DR, Few LR et al. (2014) · **Venue:** Psychological assessment
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 82 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The growing interest in the study of narcissism has resulted in the development of a number of assessment instruments that manifest only modest to moderate convergence. The present studies adjudicate among these measures with regard to criterion validity. In the 1st study, we compared multiple narcissism measures to expert consensus ratings of the personality traits associated with narcissistic personality disorder (NPD; Study 1; N = 98 community participants receiving psychological/psychiatric treatment) according to the Diagnostic and Statistical Manual of Mental Disorders (4th ed., text rev.; DSM-IV-TR; American Psychiatric Association, 2000) using 5-factor model traits as well as the traits associated with the pathological trait model according to the Diagnostic and Statistical Manual of Mental Disorders (5th ed.; American Psychiatric Association, 2013). In Study 2 (N = 274 undergraduates), we tested the criterion validity of an even larger set of narcissism instruments by examining their relations with measures of general and pathological personality, as well as psychopathology, and compared the resultant correlations to the correlations expected by experts for measures of grandiose and vulnerable narcissism. Across studies, the grandiose dimensions from the Five-Factor Narcissism Inventory (FFNI; Glover, Miller, Lynam, Crego, & Widiger, 2012) and the Narcissistic Personality Inventory (Raskin & Terry, 1988) provided the strongest match to expert ratings of DSM-IV-TR NPD and grandiose narcissism, whereas the vulnerable dimensions of the FFNI and the Pathological Narcissism Inventory (Pincus et al., 2009), as well as the Hypersensitive Narcissism Scale (Hendin & Cheek, 1997), provided the best match to expert ratings of vulnerable narcissism. These results should help guide researchers toward the selection of narcissism instruments that are most well suited to capturing different aspects of narcissism.
```

### Paper 27/44 — `P-B1B0EEA900`
- **paper_id:** `P-B1B0EEA900`
- **Title:** Can Patients With Narcissistic Personality Disorder Change? A Case Series
- **Authors:** Weinberg I, Ronningstam E, Ravichandran C, Gunderson JG (2024) · **Venue:** The Journal of nervous and mental disease
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `qualitative` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Abstract The study was set out to establish the potential for psychotherapy to effect improvements in patients with narcissistic personality disorder (NPD). Eight patients with NPD who improved in treatment were identified. Consensus clinician/investigator diagnostic scores from before and after the psychotherapies were retroactively established on the Diagnostic Interview for Narcissism (DIN) and the Diagnostic Statistic Manual for Psychiatric Disorders, 5th Edition (DSM-5) Personality Disorder Section II criteria. Psychosocial functioning (work or school, romantic relationships) before and after the psychotherapies was retroactively evaluated as well. At the completion of the therapies after 2.5 to 5 years, all patients had improved, no longer met DIN or DSM-5 criteria for NPD, and showed better psychosocial functioning. Symptomatic improvements were associated with large effect sizes. In conclusion, changes in NPD can occur in treatment after 2.5 to 5 years. Future research should identify patient characteristics, interventions, and common processes in such improved cases that could help with development of treatments.
```

### Paper 28/44 — `P-B5E3D692AE`
- **paper_id:** `P-B5E3D692AE`
- **Title:** Precision Dissociation in Hierarchical Predictive Coding: A Computational Principle Illustrated in Narcissistic Personality Disorder
- **Authors:** Fronzi M (2026) · **Venue:** Scholarly source
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Abstract We introduce precision dissociation as a general computational principle in hierarchical predictive coding, and illustrate its consequences in the context of Narcissistic Personality Disorder (NPD). The principle holds that opposing precision assignments across parallel inference streams produce characteristic dissociations in the behaviours those streams govern — without any deficit in the underlying generative model capacity. Applied to NPD, the principle predicts two clinically prominent but mechanistically unexplained features of the disorder: (i) intact cognitive empathy (Theory of Mind, mentalising) co-occurring with substantially impaired affective empathy (emotional resonance, empathic concern); and (ii) episodic, disproportionate self-esteem collapse following ego-threatening events. We formalise the framework as a three-level Bayesian hierarchy in which the affective inference stream carries systematically lower precision (π aff) than the cognitive stream (π cog), while the self-model carries a high-precision, inflated prior (Π (0) self). Under sustained social threat this self-model precision erodes exponentially, shifting the free-energy landscape from a deep-grandiose to a deep-vulnerable attractor basin — the formal correlate of narcissistic collapse. Proof-of-concept simulations across two-group agent ensembles (n = 50 per group, 300-trial social paradigm with embedded narcissistic injury block) are consistent with the predicted dissociation: empathic accuracy is near-equivalent between groups (HC = 0.783 ± 0.010 vs. NPD = 0.771 ± 0.010, absolute difference
```

### Paper 29/44 — `P-3B50A206C8`
- **paper_id:** `P-3B50A206C8`
- **Title:** Symptom severity and mindreading in narcissistic personality disorder
- **Authors:** Bilotta E, Carcione A, Fera T, Moroni F et al. (2018) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Grandiose narcissism has been associated with poor ability to understand one's own mental states and the mental states of others. In particular, two manifestations of Narcissistic Personality Disorder (NPD) can be explained by poor mindreading abilities: absence of symptomatic subjective distress and lack of empathy. Methods We conducted two studies to investigate the relationships between mindreading capacity, symptomatic subjective distress and narcissistic personality. In the first study (N = 246), we compared mindreading capacities and symptomatic distress in three outpatient samples: narcissistic patients (NPD); patients with other Personality Disorders (PD); patients without PD. In the second study (N = 1357), we explored the relationships between symptomatic distress, mindreading and specific NPD criteria. Results In the first study, the NPD patients showed poorer mindreading than the patients without PD and comparable to patients with other PDs. Symptomatic subjective distress in the narcissistic group was less severe than in the other PDs group and comparable to the group without PDs. However, no relationship emerged between mindreading and symptomatic subjective distress. In the second study, taking the clinical sample as a whole, symptomatic distress appeared negatively linked to grandiosity traits, while mindreading scores were negatively linked to empathy. Conclusions NPD showed specific mindreading impairments. However, mindreading capacity did not appear to be directly connected with subjective distress, but did appear to be connected with specific aspects of narcissistic pathology.
```

### Paper 30/44 — `P-A7ABB3D0A3`
- **paper_id:** `P-A7ABB3D0A3`
- **Title:** Narcissistic Personality Disorder and suicidal behavior in mood disorders
- **Authors:** Coleman D, Lawrence R, Parekh A, Galfalvy H et al. (2017) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The relationship of Narcissistic Personality Disorder (NPD) to suicidal behavior is understudied. The modest body of existing research suggests that NPD is protective against low-lethality suicide attempts, but is associated with high lethality attempts. Mood-disordered patients (N = 657) received structured interviews including Axis I and II diagnosis and standardized clinical measures. Following chi-square and t-tests, a logistical regression model was constructed to identify predictors of suicide attempt. While there was no bivariate relationship of NPD on suicide attempt, in the logistic regression patients with NPD were 2.4 times less likely to make a suicide attempt (OR = 0.41; 95% CI = 0.19 - 0.88; p < 0.05), compared with non-NPD patients and controlling for possible confounding variables. NPD was not associated with attempt lethality. NPD patients were more likely to be male, to have a substance use disorder, and to have high aggression and hostility scores. Limitations include that the sample consists of only mood-disordered patients, a modest sample size of NPD, and the data are cross-sectional. The multivariate protective effect of NPD on suicide attempt is consistent with most previous research. The lower impulsivity of NPD patients and less severe personality pathology relative to other personality disorders may contribute to this effect. No relationship of NPD to attempt lethality was found, contradicting other research, but perhaps reflecting differences between study samples. Future studies should oversample NPD patients and include suicide death as an outcome. Clinical implications include discussion of individualized suicide risk assessment with NPD patients.
```

### Paper 31/44 — `P-029D943569`
- **paper_id:** `P-029D943569`
- **Title:** Narcissistic personality disorder in the ICD-11: Severity and trait profiles of grandiosity and vulnerability
- **Authors:** Day NJS, Green A, Denmeade G, Bach B et al. (2024) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `historical` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Modern diagnostic and classification frameworks such as the ICD-11 and DSM-5-AMPD have adopted a dimensional approach to diagnosing personality disorder using a dual "severity" and "trait" model. As narcissistic personality has historically struggled to be adequately captured in dominant diagnostic systems, this study investigated the utility of the new ICD-11 framework in capturing diverse narcissistic expressions. Participants were mental health clinicians (N = 180, 67% female, age = 38.9), who completed ratings of ICD-11 personality severity, trait domains and a clinical reflection for two hypothetical case vignettes reflecting either prototypical "grandiose" or "vulnerable" narcissism. The majority of clinicians (82%) endorsed a diagnosis of personality disorder for both grandiose and vulnerable vignettes. Discriminant elements of personality impairment included rigid, unrealistically positive self-view, low empathy and high conflict with others for grandiosity, and incoherent identity, low self-esteem and hypervigilant, avoidant relations with others for vulnerability. Regarding trait profile, grandiose narcissism was predominately dissocial whereas vulnerable narcissism was primarily associated with negative affectivity and detachment. Qualitative responses highlight distinct clinical themes for each presentation. These findings suggest that clinicians using the ICD-11 framework are able to identify common core elements of personality dysfunction in grandiose and vulnerable narcissism while also recognizing their distinctive differences.
```

### Paper 32/44 — `P-AE14C4761C`
- **paper_id:** `P-AE14C4761C`
- **Title:** Narcissistic Personality Disorder: Progress in Understanding and Treatment
- **Authors:** Weinberg I, Ronningstam E (2022) · **Venue:** Focus (American Psychiatric Publishing)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 37 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This review summarizes current knowledge about narcissistic personality disorder (NPD). Each section brings the reader up to date on advances in our knowledge during the last decade. In terms of NPD diagnosis, this review describes the addition of the dimensional model to the categorical model. The accumulating knowledge has led to the description of grandiose and vulnerable narcissism as well as their complex interrelationship. Strong support exists for co-occurrence of these presentations among people with high levels of grandiose narcissism. Studies have identified mechanisms, in domains such as self-esteem dysregulation, emotion dysregulation, cognitive style, interpersonal relations, and empathy, and possible developmental and temperamental antecedents of the disorder. Thus, it appears that NPD has a multifactorial etiology and pathogenesis, with numerous mechanisms associated with each area of dysfunction. Longitudinal studies support the view that these patients can improve, but such improvement is gradual and slow. Several treatments have been developed for the disorder, and a majority share commonalities, including clear goals, attention to treatment frame, attention to relationships and self-esteem, alliance building, and monitoring of countertransference.
```

### Paper 33/44 — `P-823CAEA327`
- **paper_id:** `P-823CAEA327`
- **Title:** A latent structure analysis of Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition, Narcissistic Personality Disorder criteria
- **Authors:** Fossati A, Beauchaine TP, Grazioli F, Carretta I et al. (2005) · **Venue:** Comprehensive psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 45 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of this study was to examine the latent structure of the Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition (DSM-IV), Narcissistic Personality Disorder (NPD) criteria in a group of 641 outpatients. The consecutively admitted outpatients were administered the Structured Clinical Interview for DSM-IV Axis II Personality Disorders, Version 2.0, and the Personality Questionnaire. Both confirmatory and exploratory factor analyses (CFA and EFA, respectively) were used to evaluate whether the NPD criteria measure a single latent trait. Latent class analysis was used to assess the diagnostic accuracy of the individual DSM-IV NPD criteria. Mean above minus below a cut (MAMBAC) and maximum covariance (MAXCOV) taxometric analyses were used to evaluate whether the latent distribution of the DSM-IV NPD features is actually discrete. Both CFA and EFA results showed that the 9 DSM-IV NPD criteria loaded on 2 correlated factors. The latent class analysis results suggested a 3-class solution for NPD criteria; relevant differences in diagnostic efficiency were observed among the NPD criteria. MAMBAC and MAXCOV analyses provided consistent evidence of taxonic (ie, discrete) latent structure for NPD. This study gave only partial support to the validity of the DSM-IV NPD construct. Taxometric analyses indicated that a typological model is appropriate for describing NPD, but CFA and EFA suggested the existence of 2 distinct-albeit correlated-clusters of narcissistic features. As a whole, the DSM-IV criteria discriminated NPD from other personality disorders, but diagnostic accuracy statistics did not replicate the rank order of diagnostic efficiency of NPD criteria proposed by the DSM-IV.
```

### Paper 34/44 — `P-4536ACB0C7`
- **paper_id:** `P-4536ACB0C7`
- **Title:** Principles of Psychodynamic Treatment for Patients With Narcissistic Personality Disorder
- **Authors:** Crisp H, Gabbard GO (2020) · **Venue:** Journal of personality disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Narcissistic personality disorder is a pleomorphic entity that requires the psychodynamically oriented therapist to tailor the approach to the characteristics of the individual patient. Psychodynamic principles encompass a broad range of interventions depending on the patient's specific characteristics. The therapist's interventions range from interpretation of the transference to supportive approaches that emphasize empathic validation and direct advice. In the absence of systematic data on these variations, this article attempts to offer clinically based principles. Several themes are emphasized: the experience of shame, the predictable transference-countertransference developments, the role of comorbidity with other personality disorders and traits, and the approach to resistances.
```

### Paper 35/44 — `P-CFFF660936`
- **paper_id:** `P-CFFF660936`
- **Title:** Intersect between self-esteem and emotion regulation in narcissistic personality disorder - implications for alliance building and treatment
- **Authors:** Ronningstam E (2017) · **Venue:** Borderline personality disorder and emotion dysregulation
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Building an alliance with patients with pathological narcissism or narcissistic personality disorder, NPD, can be challenging and include avoidance, negative reactivity and disruptions. A main contributing factor can be the complex interaction between emotion and self-esteem regulation, which affects patients' ability to engage in a therapeutic alliance and treatment. Recent studies, especially in neuroscience have identified functional characteristic and compromises in self-esteem and emotion regulation related to NPD. Self-enhancement, hyper reactivity and need for control, which patients within the range of disordered narcissism often present, can have different roots and underpinnings that require thorough exploration in the process of building the therapeutic alliance and promote change in treatment. Clinical examples with treatment implications and strategies will be discussed to highlight both internal fluctuations and external features and shifts in narcissistic personality functioning.
```

### Paper 36/44 — `P-F7BE4D95AD`
- **paper_id:** `P-F7BE4D95AD`
- **Title:** Experiential techniques and therapeutic relationship in the treatment of narcissistic personality disorder: The case of Laura
- **Authors:** Centonze A, Popolo R, Panagou C, MacBeth A et al. (2023) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Experiential techniques can be used to address maladaptive interpersonal patterns in patients with personality disorders (PDs) as long as they are delivered minding about the therapeutic relationship. We present the case study of Laura, a 38-year-old woman presenting with covert narcissism, generalized anxiety disorder, depression, and complicated grief treated with metacognitive interpersonal therapy. Laura initially refused to engage in any experiential work out of fear of being judged and abandoned by her therapist. To navigate this therapeutic obstacle, the therapist focused on exploring and eventually repairing early alliance ruptures. Thereafter, Laura engaged in experiential work, which helped her address her narcissistic interpersonal patterns. After 2 years, Laura's symptoms and narcissistic problematic behaviors decreased. This case study can help us understand how experiential techniques can be successfully used in PD psychotherapy as long as attention to the therapy relationship is paid.
```

### Paper 37/44 — `P-859333ABA5`
- **paper_id:** `P-859333ABA5`
- **Title:** Narcissistic Personality Disorder: Are Psychodynamic Theories and the Alternative DSM-5 Model for Personality Disorders Finally Going to Meet?
- **Authors:** Schalkwijk F, Luyten P, Ingenhoven T, Dekker J (2021) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Narcissistic Personality Disorder is the new borderline personality disorder of our current era. There have been recent developments on narcissism that are certainly worthwhile examining. Firstly, relational and intersubjective psychoanalysts have been rethinking the underlying concepts of narcissism, focusing on the development of self and relations to others. Secondly, in the DSM-5, the Alternative DSM-5 Model for Personality Disorders (AMPD) was presented for a dimensional evaluation of the severity of personality disorder pathology. The combined dimensional and trait conceptualization of NPD opened the door to new integrated diagnostic perspectives, including both internal and interpersonal functioning. Finally, Pincus and Lukowitsky encourage clinicians to use a hierarchical model of pathological narcissism, as it opens up opportunities for shared points of interest in empirical research from different scholarly perspectives. As for most non-psychodynamic clinicians and researchers the DSM-5 clearly bears dominant weight in their work, we will take the AMPD model for NPD as our point of reference. We will discuss the narcissist's unique pattern of self-impairments in identity and self-direction, and of interpersonal disfunctioning (evaluated by assessing empathy and intimacy). Subsequently, we will examine how contemporary psychodynamic theories and the hierarchical model of Pincus and Lukowitsky additionally inform or contradict the AMPD. For us, one of the big advantages of the AMPD is the use of structured clinical evaluations of disturbances of the self and interpersonal functioning and the dimensional evaluation of severity. As psychodynamically oriented therapists, we are enthusiastic about the opportunities for inclusion of psychodynamic concepts, but we also discuss a number of sticking points.
```

### Paper 38/44 — `P-2FBFA22093`
- **paper_id:** `P-2FBFA22093`
- **Title:** Refining the construct of narcissistic personality disorder: diagnostic criteria and subtypes
- **Authors:** Russ E, Shedler J, Bradley R, Westen D (2008) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 105 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Narcissistic personality disorder has received relatively little empirical attention. This study was designed to provide an empirically valid and clinically rich portrait of narcissistic personality disorder and to identify subtypes of the disorder. Method A random national sample of psychiatrists and clinical psychologists (N=1,201) described a randomly selected current patient with personality pathology. Clinicians provided detailed psychological descriptions of the patients using the Shedler-Westen Assessment Procedure-II (SWAP-II), completed a checklist of axis II diagnostic criteria, and provided construct ratings for each axis II personality disorder. Descriptions of narcissistic patients based on both raw and standardized SWAP-II item scores were aggregated to identify, respectively, the most characteristic and the most distinctive features of narcissistic personality disorder. Results A total of 255 patients met DSM-IV criteria for narcissistic personality disorder based on the checklist and 122 based on the construct ratings; 101 patients met criteria by both methods. Q-factor analysis identified three subtypes of narcissistic personality disorder, which the authors labeled grandiose/malignant, fragile, and high-functioning/exhibitionistic. Core features of the disorder included interpersonal vulnerability and underlying emotional distress, along with anger, difficulty in regulating affect, and interpersonal competitiveness, features that are absent from the DSM-IV description of narcissistic personality disorder. Conclusions These findings suggest that DSM-IV criteria for narcissistic personality disorder are too narrow, underemphasizing aspects of personality and inner experience that are empirically central to the disorder. The richer and more differentiated view of narcissistic personality disorder suggested by this study may have treatment implications and may help bridge the gap between empirically and clinically derived concepts of the disorder.
```

### Paper 39/44 — `P-4CC9601DD5`
- **paper_id:** `P-4CC9601DD5`
- **Title:** Narcissistic Traits and Narcissistic Personality Disorder in Dermatology With a Focus on Body-Dysmorphic Disorder
- **Authors:** Szlávicz E, Osváth P, Major J, Bancsók T et al. (2026) · **Venue:** International journal of dermatology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ABSTRACTNarcissistic personality disorder has experienced intense attention in recent years, however, only scant reports illluminate this topic in consideration of skin and aesthetic care. Contrary to popular belief, the central element of narcissistic personality disorder is fragile self‐esteem, fear of shame and abandonment. Patients compensate by relying on external reinforcements and drawing attention to themselves, in which they demand the admiration of others. We often encounter cases in which narcissistic pathology is present, particularly, in the realm of aesthetic care. Narcissistic personality disorder can also be exacerbated by the influence of dysmorphophobia and other psychiatric disorders. Doctor‐patient relationships can prove to be particularly challenging, in which professionals possess vast responsibility in how they manage the performance of interventions. Moreover, the use of the term, narcissistic, requires caution: the topic of narcissism has become extremely popular in recent years, yet unprofessional approaches (e.g., in social media) hinders the recognition of serious personality disorders. In our article, a dermatologically focused examination of narcissistic personality disorder is presented, including general misconceptions and contradictions.

INTRODUCTION:
1IntroductionNowadays, the topic of narcissistic personality disorder (NPD) typically attracts attention, in which the adjective “narcissistic” is frequently used, to the point of overuse. However, the use of the term, in some cases, is incorrect, preventing the recognition of cases in which there is the distinct possibility of a personality disorder. Since narcissistic pathologies are closely related to the search for positive feedback and the expectation of admiration from others, achieving an attractive appearance can be particularly paramount for those affected [1]. Therefore, one expects to see more individuals suffering from NPD in dermatological and aesthetic clinics. However, relatively few publications confront this dilemma [2, 3, 4, 5].In this article, we wish to present how narcissistic pathologies are linked to skin and/or aesthetic complaints. Our broader goal is to draw attention to the true nature of NPD and the most important misconceptions associated with it. We emphasize the premise that this type of personality disorder profoundly affects the individual's ability to maintain and nurture interpersonal relationships and characterizes a vulnerable population from the perspective of mental health. Recently, the rise of social media has also been linked to the more frequent appearance of narcissistic traits, since active posting is also a means of gaining admiration and feedback. The use of filters and image editing reflects the need for perfectionism among patients afflicted with NPD; it may set unattainably high standards and also harm reality testing [6, 7]. Additionally, the topic of narcissism itself has developed into a trend often depicted on social media platforms, in which there are countless posts referencing narcissism, resulting in a vast number of individuals eliciting arbitrary diagnoses [8]. Based on what has been formerly described, we want to emphasize that this is a sensitive topic, knowledge of which may also be crucial to health professionals employed in dermatological and aesthetic practices.

NARCISSISTIC TRAITS AND NARCISSISTIC PERSONALITY DISORDER:
2Narcissistic Traits and Narcissistic Personality DisorderHavelock Ellis is the first reference associated with the myth of Narcissus in a psychological context, the Greek youth who falls in love with his own reflection. The term narcissism originates with Paul Adolf Nacke. However, these descriptions characterize narcissism in a completely different sense than when compared with contemporary history, often times sexually perverse. At one time, narcissism was used to designate a condition in which the object of a person's sexual desires was his own body [9, 10, 11]. In Three Essays on the Theory of Sexuality, Sigmund Freud, the founder of psychoanalysis, introduced the concept of “narcissistic libido”. This suggests psychic energy is directed towards
```

### Paper 40/44 — `P-5A857EFE6F`
- **paper_id:** `P-5A857EFE6F`
- **Title:** Narcissistic personality disorder in DSM-5
- **Authors:** Skodol AE, Bender DS, Morey LC (2014) · **Venue:** Personality disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The criteria for personality disorders in Section II of DSM-5 have not changed from those in DSM-IV. Therefore, the diagnosis of Section II narcissistic personality disorder (NPD) will perpetuate all of the well-enumerated shortcomings associated with the diagnosis since DSM-III. In this article, we will briefly review problems associated with Section II NPD and then discuss the evolution of a new model of personality disorder and the place in the model of pathological narcissism and NPD. The new model was intended to be the official approach to the diagnosis of personality pathology in DSM-5, but was ultimately placed as an alternative in Section III for further study. The new model is a categorical-dimensional hybrid based on the assessment of core elements of personality functioning and of pathological personality traits. The specific criteria for NPD were intended to rectify some of the shortcomings of the DSM-IV representation by acknowledging both grandiose and vulnerable aspects, overt and covert presentations, and the dimensionality of narcissism. In addition, criteria were assigned and diagnostic thresholds set based on empirical data. The Section III representation of narcissistic phenomena using dimensions of self and interpersonal functioning and relevant traits offers a significant improvement over Section II NPD.
```

### Paper 41/44 — `P-419CFB2C50`
- **paper_id:** `P-419CFB2C50`
- **Title:** Narcissistic pathology as core personality dysfunction: comparing the DSM-IV and the DSM-5 proposal for narcissistic personality disorder
- **Authors:** Morey LC, Stagner BH (2012) · **Venue:** Journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Narcissistic PD (NPD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Narcissistic personality disorder and related concepts have a complex history and have been subject to extensive theoretical discourse but relatively little empirical research. An initial proposal for the Diagnostic and Statistical Manual of Mental Disorders Fifth Edition (DSM-5) that suggested eliminating this disorder as a discrete personality disorder type met with considerable controversy that ultimately led to its reinstatement in subsequent proposals. Nonetheless, the DSM-5 proposal for personality disorders as a whole would involve a significantly different formulation of narcissistic personality from that described in DSM-IV-one that places a greater emphasis on shared deficits among all personality disorders that tap elements thought to fall on the narcissistic spectrum, such as deficits in empathic capacity. This article describes this revised formulation, and presents a case study that illustrates the similarities and differences in the DSM-IV and proposed DSM-5 portrayal of narcissistic issues and related clinical problems over the course of a particular treatment.
```

### Paper 42/44 — `P-F63807CA59`
- **paper_id:** `P-F63807CA59`
- **Title:** Borderline personality disorder, bipolar disorder, depression, attention deficit/hyperactivity disorder, and narcissistic personality disorder: Practical differential diagnosis
- **Authors:** Kernberg OF, Yeomans FE (2013) · **Venue:** Bulletin of the Menninger Clinic
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 56 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The challenge of accurate diagnosis remains at the heart of good psychiatric treatment. In the current state of psychiatry, a confluence of forces has increased this challenge for the clinician. These include practical pressures-such as limited time for diagnostic evaluation, the question of what is reimbursed by insurance, and the issue of directing patients to acute treatments-and also trends in nosology, such as the descriptive focus on signs and symptoms in the current official diagnostic system. The authors offer observations that we hope will help clinicians who have to make difficult diagnostic differentiations often under pressured circumstances. The paper is motivated both by the high frequency of diagnostic errors observed under such conditions and also by the belief that considering symptoms in the context of the patient's sense of self, quality of interpersonal relations, and level of functioning over time will help guide the diagnostic process.
```

### Paper 43/44 — `P-DEACC14483`
- **paper_id:** `P-DEACC14483`
- **Title:** Narcissistic acts in everyday life
- **Authors:** Buss DM, Chiodo LM (1991) · **Venue:** Journal of personality
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 46 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This article presents a series of studies on narcissism, a personality syndrome receiving increasing theoretical and practical attention. Four empirical studies were carried out to (a) identify narcissistic acts in everyday life, (b) identify the acts subsumed by dispositions that are seen as central components of narcissism, (c) identify which acts and which dispositions are most and least central to narcissism, (d) test the hypothesis that the conceptually specified component dispositions of the narcissistic personality disorder indeed covary sufficiently to merit the designation of narcissism as a syndrome, (e) identify sex differences in the acts through which narcissism is manifested, (f) validate the Narcissistic Personality Inventory (a major personality instrument developed to assess narcissism), and (g) locate narcissistic act performance within each of three major taxonomies of personality psychology.
```

### Paper 44/44 — `P-B5DCCE26A1`
- **paper_id:** `P-B5DCCE26A1`
- **Title:** Tracing the Link Between Narcissistic Personality Disorder and Childhood Overgratification
- **Authors:** Irfan Thalib H, Zobairi A, Khan S, Abou Touk M et al. (2024) · **Venue:** Cureus
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Narcissistic PD (NPD))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Narcissistic personality disorder (NPD) is a psychiatric disorder that remains largely undiagnosed in modern society. Theories claim that the roots of this disorder can often be traced back to childhood experiences and parenting styles. The prevalence of NPD in the general population is estimated to be significantly high, although rates may vary widely depending on the assessment method and population being considered as a significant portion of the population remains largely unaware of this disorder or though the patient is aware of his/her condition, the bad reputation for the illness demotivates him/her from seeking professional help. This is the main reason why it is difficult to know the real prevalence of these disorders that are so frequently encountered in psychiatric practice but still largely undiagnosed. This review collects and analyzes several research studies and literature reviews found in the electronic databases. The inclusion criteria prioritize studies focusing on the effect of overgratification on the development of NPD. Empirical evidence suggests a link between childhood overgratification and the development of narcissistic traits in adulthood. However, the relationship between childhood overgratification and NPD is much more complex and is deeply influenced by various factors, such as parent-child attachment, individual nature, and cultural context. This paper aims to simplify and illustrate the complex interplay between childhood overgratification and the manifestation of NPD, thereby revealing underlying mechanisms and identifying potential interventions for treatment. This article explores the intriguing correlation between NPD and overgratification during childhood, exploring how early indulgence may sow the seeds for narcissistic personality traits in adulthood.

INTRODUCTION AND BACKGROUND:
Narcissistic personality disorder (NPD) is a mental health condition characterized by a constant need for praise and a lack of empathy for others. Individuals with NPD often feel an exaggerated sense of self-importance. They display a pattern of grandeur and excessively fantasize about limitless success, power, and beauty. They strongly believe that they are special and unique [1]. They exploit, manipulate, or harm others to achieve their goals and display arrogant or arrogant behavior. The effects of NPD can be profoundly harmful. This can have serious consequences for the person suffering from the disorder and those around them [2]. People with NPD may have difficulty creating and maintaining healthy, meaningful relationships. This is because being self-centered and lacking empathy can drive others away. They may also face a number of difficulties in academic and professional environments. This is because the need for praise and approval can lead to strained relationships with officials or coworkers [3]. The relentless pursuit of success and power can lead to stress, constant anxiety, rage, and dissatisfaction with life. In extreme cases, a person with NPD may engage in harmful, manipulative, or exploitative behaviors, such as emotional abuse in the family [4].Narcissism comes in many different forms. Each form has its own characteristics. Grandiose narcissism is what most people think of first. It includes a person who is arrogant, confident, and always seeking admiration. They often feel superior and take advantage of others to get what they want. Vulnerable narcissism, on the other hand, looks very different. These people are insecure and sensitive to criticism. Even if they seem shy or reserved, they also feel entitled and can be easily hurt when others receive attention. Malignant narcissism is even more dangerous because it combines narcissistic traits with aggression and a lack of empathy. Such people can be manipulative and dangerous in their quest for control. Community narcissism occurs when someone is viewed as generous or extremely selfless but they are primarily driven by a desire to be praised and accepted for their "kindness." Finally, covert narcissism, also known as "closet narcissism," is more subtle. These people may appear humble but inside they feel like they deserve more rec
```
