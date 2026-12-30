# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`intermittent_explosive_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/intermittent_explosive_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 4 scouted landmarks) across 12 disciplines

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

# TARGET DIAGNOSIS: Intermittent Explosive Disorder (`intermittent_explosive_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `impulse_disruptive` | **Prevalence:** ~1.5% (12-mo) / ~3.5% lifetime
- **DSM-5-TR:** F63.81 | **ICD-11:** 6C73 | **HiTOP:** Antagonistic & Disinhibited Externalizing
- **Summary:** Recurrent behavioral outbursts representing failure to control aggressive impulses disproportionate to provocation.
- **Total Corpus Surveyed:** 239 works | **Core Packet:** 44 works across 12 disciplines
- **Relevance Mix:** comorbidity_interface: 4, core_primary: 40
- **Discipline Mix:** Clinical Psychology: 4, Cognitive Psychology & Science: 2, Critical Psychiatry: 2, Developmental Psychology: 1, Epidemiology: 5, Genetics & Genomics: 4, Neuroscience: 4, Phenomenology: 2, Philosophy of Psychiatry: 1, Psychiatry & Clinical Medicine: 14, Psychopharmacology: 4, Sociology: 1

Write ONLY the valid JSON array to: `outputs/intermittent_explosive_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-B738957436`
- **paper_id:** `P-B738957436`
- **Title:** The relationship between childhood exposure to trauma and intermittent explosive disorder
- **Authors:** Angela Nickerson, Idan M. Aderka, Richard Allan Bryant, Stefan G. Hofmann (2012) · **Venue:** Psychiatry Research
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 55 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Uses 4844 trauma-exposed and 731 non-exposed adults from the National Comorbidity Survey Replication. The disorder was associated with greater trauma exposure, PTSD, generalized anxiety disorder and first trauma in childhood, with interpersonal trauma implicated.
```

### Paper 2/44 — `P-7D43C9D5EE`
- **paper_id:** `P-7D43C9D5EE`
- **Title:** Intermittent Explosive Disorder: The 'Illness' That Goes On Growing
- **Authors:** Hickey, Philip (2015) · **Venue:** Mad in America
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Traces how criteria loosened from serious assault or property destruction in DSM-III to verbal aggression in DSM-5. Contends that ordinary temper problems are being relabelled as illness to support drug treatment.
```

### Paper 3/44 — `P-7ADE2305CF`
- **paper_id:** `P-7ADE2305CF`
- **Title:** Intermittent Explosive Disorder and the Like: Overappreciated?
- **Authors:** Thienhaus, Ole J. (2007) · **Venue:** Psychiatric Times
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that any disproportionate reaction could be attributed to some poorly modulated brain circuit, turning bad behaviour into disease. Draws on correctional work, where a defendant planned to use a 'rage disorder' label to seek reduced responsibility.
```

### Paper 4/44 — `P-76AD977382`
- **paper_id:** `P-76AD977382`
- **Title:** A family history study of intermittent explosive disorder
- **Authors:** Coccaro, Emil F. (2010) · **Venue:** Journal of Psychiatric Research
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Tests whether the disorder is familial in an outpatient research centre for impulsive aggression. A related grant summary by the same investigator reports aggregation in first-degree relatives that comorbid conditions did not account for.
```

### Paper 5/44 — `P-B8DF042380`
- **paper_id:** `P-B8DF042380`
- **Title:** The experience of aggressive outbursts in Intermittent Explosive Disorder
- **Authors:** Kulper DA, Kleiman EM, McCloskey MS, Berman ME et al. (2015) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 48 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Conceptualizations of Intermittent Explosive Disorder (IED) have suffered from a scarcity of research investigating the subjective experience and phenomenology of the aggressive outbursts among those with IED relative to those who partake in more normative forms of aggression. Furthermore, though some studies have shown that individuals with IED are more impaired and have a poorer quality of life, few studies looked at negative outcomes specific to an individual with IED’s aggressive behavior. The purpose of this study was to examine the subjective experience and social, occupational, and legal consequences of aggressive outbursts in IED. We assessed individuals with IED (n = 410), psychiatric controls (n = 133), and healthy controls (n = 154) in the experiential correlates present before, during, and after an aggressive outburst as well as the consequences of aggressive outbursts. Results indicated that before and during aggressive outbursts, individuals with IED experienced more intense anger, physiological reactivity, and feelings of dyscontrol as well as more remorse after an aggressive outburst. Furthermore, individuals with IED report more negative consequences of their aggressive outbursts. These results provide an account of how the subjective experience and consequences of aggressive outbursts in IED differ from those with more normative forms of aggression.

1. INTRODUCTION:
Aggression, defined as behavior directed toward an individual with the intent to harm (Geen and Donnerstein, 1998) is a common occurrence, with over 80% of individuals engaging in some form of aggression in their lifetime (Newton et al., 2001). Homicide, aggression’s most extreme point, is the second leading cause of death among individuals aged 15-24 (National Center for Vital Statistics, 2010) and lesser acts of violence are even more ubiquitous (Barratt et al., 1999). Thus, aggression is both ever-present and dangerous. Moreover, billions of dollars in productivity are lost yearly due to aggression and its consequences, so much so that the World Health Organization (2002) has identified aggression as a major public health concern. Despite this, the phenomenology and consequences of aggression are not well understood.Aggression can vary in both form and function. With respect to form, aggression can be verbal (e.g., yelling, heated arguments) or physical (e.g., assaults against people or property), with the verbal more common and the physical typically more severe in its consequences (Baron and Neuman, 1996). The function of aggression can also vary as aggressive acts can be predominately instrumental, in which aggression is a tool to achieve a goal not directly connected to anger (e.g., knocking someone down to rob them) or affective (i.e., reactive) where aggression is used express anger and/or retaliate (Anderson and Bushman, 2002). Though some have argued that a strict dichotomy based on these functions is not valid as most acts of aggression have both instrumental and affective aspects (Feshbach, 1964), research suggests the large majority of aggressive acts or predominately affective (Anderson et al., 1995; Bushman and Anderson, 2001). As such, aggression is linked to the activation of the sympathetic nervous system, often producing the subjective experiences indicative of a “fight or flight” response such as racing heart, trembling, fear and/or rage, and feeling out of control (Böddeker and Stemmler, 2000). These emotional and physiological responses may be enhanced among more aggressive individuals, such as those with an aggressive disorder.Though several psychiatric disorders include aggression as a criterion, intermittent explosive disorder (IED) is the sole psychological disorder defined by recurrent acts of affective aggression (DSM-5; American Psychiatric Association [APA], 2013). Research on IED demonstrates that the frequency of the aggressive outbursts among individuals with IED is much higher than the general population with these individuals engaging in, on average, approximately 65-70 acts of assault and/or property destruction, causing over $1,000 in damage and leading to multiple hospitalizations in their life
```

### Paper 6/44 — `P-D76FB51C9B`
- **paper_id:** `P-D76FB51C9B`
- **Title:** Evidence-Based Assessment of <i>DSM</i>-5 Disruptive, Impulse Control, and Conduct Disorders
- **Authors:** Burke JD, Butler EJ, Shaughnessy S, Karlovich AR et al. (2024) · **Venue:** Assessment
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (conduct disorder) with secondary mention)
- **Discipline Hint:** `sociology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The assessment of oppositional defiant disorder, conduct disorder, antisocial personality disorder, and intermittent explosive disorder-the Disruptive, Impulse Control and Conduct Disorders-can be affected by biases in clinical judgment, including overestimating concerns about distinguishing symptoms from normative behavior and stigma associated with diagnosing antisocial behavior. Recent nosological changes call for special attention during assessment to symptom dimensions of limited prosocial emotions and chronic irritability. The present review summarizes best practices for evidence-based assessment of these disorders and discusses tools to identify their symptoms. Despite the focus on disruptive behavior disorders, their high degree of overlap with disruptive mood dysregulation disorder can complicate assessment. Thus, the latter disorder is also included for discussion here. Good practice in the assessment of disruptive behavior disorders involves using several means of information gathering (e.g., clinical interview, standardized rating scales or checklists), ideally via multiple informants (e.g., parent-, teacher-, and self-report). A commitment to providing a full and accurate diagnostic assessment, with careful and attentive reference to diagnostic guidelines, will mitigate concerns regarding biases.
```

### Paper 7/44 — `P-3D64C2B655`
- **paper_id:** `P-3D64C2B655`
- **Title:** Angry without Borders: Global prevalence and factors of intermittent explosive disorder: A systematic review and meta-analysis
- **Authors:** Liu F, Yin X (2025) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This systematic review and meta-analysis aimed to synthesise global data on the prevalence, determinants, and moderators of Intermittent Explosive Disorder (IED). Analysing 29 studies (N = 182,112 participants across 17 countries), pooled lifetime and 12-month prevalence estimates were 5.1 % (95 % CI: 3.4-7.5 %) and 4.4 % (95 % CI: 2.9-6.7 %), respectively. Prevalence varied significantly across subgroups, with higher rates in clinical (10.5 %), refugee (8.5 %), and adolescent populations. Male gender (OR = 3.39), younger age, trauma exposure, and psychiatric comorbidities (mood, anxiety, and substance use disorders) emerged as robust risk factors. Studies using DSM-5 criteria reported lower prevalence than DSM-IV. Regional disparities were notable, with elevated rates in conflict-affected and Global South regions. Heterogeneity was partially explained by population type, diagnostic criteria, and sociocultural context. Findings underscore the multifactorial etiology of IED, shaped by biological vulnerabilities, trauma, and structural adversities. A tiered intervention framework integrating universal prevention, targeted therapies, and policy advocacy is therefore proposed to address its global burden.
```

### Paper 8/44 — `P-6A60EAB7D9`
- **paper_id:** `P-6A60EAB7D9`
- **Title:** Substance use disorders: Relationship with intermittent explosive disorder and with aggression, anger, and impulsivity
- **Authors:** Coccaro EF, Fridberg DJ, Fanning JR, Grant JE et al. (2016) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 45 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundA relationship between substance use and aggression has been noted for decades. While substance use appears to be associated with an increased risk of aggressive behavior, no study has yet reported on the pattern of comorbidity and temporal relationship between impulsive aggression (i.e., intermittent explosive disorder) and substance use disorders (SUD), specifically.MethodsTo specify these relationships, we examined DSM-5 diagnosis data from diagnostic interviews of 1355 adults who met one of five non-overlapping diagnostic subgroups: those with intermittent explosive disorder (IED; n = 339), those with SUD (n = 136), IED+SUD (n = 280), adults with psychiatric disorders but no SUD or IED (n = 320), and healthy Controls: HC, n = 282).ResultsOccurrence of lifetime SUD was elevated in IED vs. all Non-IED subjects (Odds Ratio: 3.61 [95% CI: 2.82–4.63]) and onset of IED preceded SUD in 80% of comorbid IED+SUD cases. Examination of the severity of impulsive aggression and SUD revealed that IED increased SUD severity but the presence of SUD did not increase severity of IED core features, including aggression, anger, or impulsivity.ConclusionsSubjects with IED are at increased risk of developing substance use disorder, compared to those without IED. This suggests that history of recurrent, problematic, impulsive aggression is a risk factor for the later development of SUD rather than the reverse. Thus, effective treatment of impulsive aggression, before the onset of substance misuse, may prevent or delay the development of SUD in young individuals.

1. INTRODUCTION:
Intermittent Explosive Disorder (IED) is characterized by recurrent, problematic, impulsive aggressive behavior (Amercian Psychiatric Association, 2013). While it was previously thought that the impulsive aggressive behavior in IED was due to the presence of other psychiatric disorders, data from an early study revealed that IED exists in pure form and is more prevalent than once thought (Felthous et al., 1991). Subsequent epidemiologic data from adults and adolescents indicate that the prevalence of IED is greater than 3–5% and that the age of onset of IED is earlier than that of most other psychiatric disorders (Kessler et al., 2006; McLaughlin et al., 2012). Accordingly, when impulsive aggressive outbursts are not limited to episodes of another psychiatric or medical disorder, the diagnosis of IED may be made. In clinical samples, IED is typically comorbid with other disorders such as depression, anxiety, and substance use, disorders (Coccaro, 2012). While we previously reported on comorbidity issues of IED with depressive and anxiety disorders (Coccaro, 2011; Coccaro et al., 1998), to our knowledge there are no published studies addressing the pattern of comorbidity and temporal aspects of IED and substance use disorders (SUDs). This is important because associative data suggests that substance use/misuse leads to aggressive behavior and that aggressive behavior, in those who use/misuse substances, should be considered secondary to substance use/ misuse.The relationship between aggressive behavior and SUDs has been addressed in the literature for many years. A variety of substances have been linked to an increase in the risk of aggressive behavior, notably, alcohol, cannabis, cocaine, and amphetamines (Beck et al., 2014; Boles and Miotto, 2003; Hoaken and Stewart, 2003). This statement belies the complexity of such comorbidity. One important issue concerns how aggression is defined. For example, there are at least two forms of aggressive behavior: a) aggressive behavior that is impulsive or reactive/defensive in nature (Barratt et al., 1997a; Cornell et al., 1996; Kockler et al., 2006; Stanford et al., 2003); and b) aggressive behavior that is premeditated and is typically associated with psychopathy (Barratt et al., 1997a; Coccaro et al., 2014; Cornell et al., 1996). The second important issue in understanding this comorbidity is the association between substance use and aggression. Substance use may influence aggressive behavior directly through disinhibitory effects of acute intoxication (McCloskey et al., 2009) or indirectly through social
```

### Paper 9/44 — `P-712F74F607`
- **paper_id:** `P-712F74F607`
- **Title:** Relationship between psychopathy, aggression, anger, impulsivity, and intermittent explosive disorder
- **Authors:** Coccaro EF, Lee R, McCloskey MS (2014) · **Venue:** Aggressive behavior
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with psychopathy)
- **Discipline Hint:** `phenomenology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 37 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Intermittent explosive disorder (IED) in DSM-5 represents a disorder of recurrent, problematic, reactive (i.e., affective or impulsive), aggressive behavior that, over the lifetime, affects about 5-6% of individuals in the United States. While aggression is also observed in those with psychopathic personality, aggression in this context is frequently proactive rather than reactive, and neurobiological study suggests important differences between those with proactive aggression/psychopathy and those with reactive aggression. In this paper, we conducted two sets of analyses. First, a phenomenologic study to explore the frequency of psychopathic personality defined by the Psychopathology Checklist-Screening Version (PCL-SV) among IED and comparator participants and to explore differences in measures of aggression, anger, and impulsivity as a function of IED and psychopathic personality. Second, we re-analyzed data from five published studies to determine if psychopathic personality accounted for differences between IED and comparator participants. The first study found that only a modest proportion of IED participants display clinically substantial features of psychopathy and that measures of trait aggression and anger, rather than those of psychopathy, are the strongest correlates of IED. The second study found little evidence for any impact of psychopathy on reported findings in IED compared with various control participants.
```

### Paper 10/44 — `P-BD6596C406`
- **paper_id:** `P-BD6596C406`
- **Title:** Gender Moderates the Association Between Exposure to Interpersonal Violence and Intermittent Explosive Disorder Diagnosis
- **Authors:** Krick LC, Berman ME, McCloskey MS, Coccaro EF et al. (2022) · **Venue:** Journal of interpersonal violence
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Exposure to interpersonal violence (EIV) is a prevalent risk-factor for aggressive behavior; however, it is unclear whether the effect of EIV on clinically significant aggressive behavior is similar across gender. We examined whether gender moderates the association between experiencing and witnessing interpersonal violence and the diagnosis of intermittent explosive disorder (IED). We also examined potential pathways that might differentially account for the association between EIV and IED in men and women, including emotion regulation and social information processing (SIP). Adult men and women ( N = 582), who completed a semistructured clinical interview for syndromal and personality disorders, were classified as healthy controls (HC; n = 118), psychiatric controls (PC; n = 146) or participants with an IED diagnosis ( n = 318). Participants also completed the life history of experienced aggression (LHEA) and life history of witnessed aggression (Lhwa) structured interview and self-report measures of emotion regulation and SIP. Men reported more EIV over the lifetime. In multiple logistic regression analysis, experiencing and witnessing aggression within the family and experiencing aggression outside the family were associated with lifetime IED diagnosis. We found that the relationship between EIV and IED was stronger in women than in men. Affective dysregulation mediated certain forms of EIV, and this relation was observed in both men and women. SIP biases did not mediate the relation between EIV and IED. EIV across the lifespan is a robust risk factor for recurrent, clinically significant aggressive behavior (i.e., IED). However, the relationship between EIV and IED appears to be stronger in women. Further, this relation appears partially mediated by affective dysregulation.
```

### Paper 11/44 — `P-9BBA30F0FB`
- **paper_id:** `P-9BBA30F0FB`
- **Title:** A systematic review of the etiology and neurobiology of intermittent explosive disorder
- **Authors:** Paliakkara J, Ellenberg S, Ursino A, Smith AA et al. (2025) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Intermittent Explosive Disorder (IED) is characterized by repeated inability to control aggressive impulses. Although the etiology and neurobiology of impulsive anger and impulse control disorders have been reviewed, no systematic review on these aspects has been published for IED specifically. We conducted a systematic search in seven electronic databases for publications about IED, screened by two authors, and retained twenty-four studies for the review. Our findings highlight a multifactorial etiology and neurobiology of IED, emphasizing the role of the amygdala and orbitofrontal cortex in emotional regulation and impulse control, and supporting interventions that target serotonergic signaling. Research also shows that childhood trauma and adverse family environment may significantly contribute to the development of IED. Yet, genetic studies focusing on IED were largely lacking, despite many examining the genetics underlying aggression as a general trait or other related disorders. Future research using consistently defined IED as a phenotype is required to better understand the etiology and underlying mechanisms and assist in informing the development of more effective interventions for IED.
```

### Paper 12/44 — `P-3F936FC4B7`
- **paper_id:** `P-3F936FC4B7`
- **Title:** Theorizing the Role of Dopaminergic Polymorphic Risk Alleles with Intermittent Explosive Disorder (IED), Violent/Aggressive Behavior and Addiction: Justification of Genetic Addiction Risk Severity (GARS) Testing
- **Authors:** Modestino EJ, Blum K, Dennen CA, Downs BW et al. (2022) · **Venue:** Journal of personalized medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scientific studies have provided evidence that there is a relationship between violent and aggressive behaviors and addictions. Genes involved with the reward system, specifically the brain reward cascade (BRC), appear to be associated with various addictions and impulsive, aggressive, and violent behaviors. In our previous research, we examined the Taq A1 allele (variant D2 dopamine receptor gene) and the DAT-40 base repeat (a variant of the dopamine transporter gene) in 11 Caucasian boys at the Brown School in San Marcus, Texas, diagnosed with intermittent explosive disorder. Thirty supernormal controls were screened to exclude several reward-deficit behaviors, including pathological violence, and genotyped for the DRD2 gene. Additionally, 91 controls were screened to exclude ADHD, pathological violence, alcoholism, drug dependence, and tobacco abuse, and their results were compared with DAT1 genotype results. In the schoolboys vs. supercontrols, there was a significant association with the D2 variant and a trend with the dopamine transporter variant. Results support our hypothesis and the involvement of at least two gene risk alleles with adolescent violent/aggressive behaviors. This study and the research presented in this paper suggest that violent/aggressive behaviors are associated with a greater risk of addiction, mediated via various genes linked to the BRC. This review provides a contributory analysis of how gene polymorphisms, especially those related to the brain reward circuitry, are associated with violent behaviors.
```

### Paper 13/44 — `P-3717673A22`
- **paper_id:** `P-3717673A22`
- **Title:** Prevalence and psychiatric comorbidities of intermittent explosive disorders in Metropolitan São Paulo, Brazil
- **Authors:** Pereira DCS, Coutinho ESF, Corassa RB, Andrade LH et al. (2021) · **Venue:** Social psychiatry and psychiatric epidemiology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `broad_landscape` | **Design Hint:** `qualitative` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose To estimate the prevalence of intermittent explosive disorder (IED) in comorbidity with other psychiatric disorders and to describe the temporal sequencing of disorders in the São Paulo Metropolitan Area, Brazil. Methods Data from the São Paulo Megacity Mental Health Survey, a population-based study of 5037 adult individuals, were analyzed. The World Health Organization Composite International Diagnostic Interview (CID 3.0) was used to assess lifetime DSM-IV disorders, including IED, with a response rate of 81.3%. Results The majority (76.8%) of respondents with IED meet the criteria for at least one other psychiatric disorder, with a prevalence almost twice as high as that observed in individuals without IED. The prevalence of any anxiety, mood, impulse control or substance use disorders in respondents with IED was more than two times higher compared to those without IED, with prevalence ratios ranging from 2.1 (95% CI 1.74-2.48) to 2.9 (95% CI 2.12-4.06). The diagnosis of IED occurred earlier than most of the other mental disorders, except for those with usual onset in early childhood, as Specific and Social Phobias and Attention Deficit Disorder. Conclusion Considering that IED is a highly comorbid disorder and has an earlier onset than most other mental comorbidities in the Brazilian general population, these results may be useful in guiding governmental mental health actions.
```

### Paper 14/44 — `P-7E274963F3`
- **paper_id:** `P-7E274963F3`
- **Title:** Psychological and pharmacological treatments of intermittent explosive disorder: a meta-analysis protocol
- **Authors:** Liu F, Yin X (2024) · **Venue:** BMJ open
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `philosophy_epistemology` | **Design Hint:** `meta_analysis` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Intermittent explosive disorder (IED) is characterised by recurrent, sudden episodes of impulsive aggression that are disproportionate to the provocation. The condition's management remains challenging due to the variability in treatment efficacy and the absence of Food and Drug Administration-approved interventions specifically for IED. This meta-analysis aims to evaluate the effectiveness of existing treatments for IED. Methods and analysis Adhering to Preferred Reporting Items for Systematic Reviews and Meta-Analyses guidelines, a comprehensive literature search was conducted in November 2023, yielding 17 randomised controlled trials after screening and eligibility assessments. Studies were included based on participants' confirmed diagnosis of IED, sufficient statistical power and provision of data for effect size calculation. Interventions analysed included pharmacological treatments, psychotherapies and combination therapies, with an emphasis on cognitive-behavioural therapy and selective serotonin reuptake inhibitors. Quality assessment was performed using the Cochrane Risk of Bias Tool. Ethics and dissemination Given that our study is a synthesis of published data, ethical approval from a research ethics committee is not required. Nevertheless, the methodology of this review was designed to ensure full transparency and accountability. All efforts have been made to respect the confidentiality and intellectual property rights of the original data sources. Any ethical issues encountered during the data collection process were addressed in accordance with the guidelines of the Declaration of Helsinki. As this research involves the analysis of existing published data, there are no direct safety concerns related to patient interactions. Our primary focus has been on ensuring the secure handling and processing of data to uphold the ethical standards set by previous original studies. To ensure the findings of our meta-analysis reach both the academic community and the public effectively, we aim to submit our findings to peer-reviewed journals within the fields of psychology to ensure rigorous review and broad academic dissemination. Prospeo registration number CRD42024497587.
```

### Paper 15/44 — `P-D754E206F4`
- **paper_id:** `P-D754E206F4`
- **Title:** Comprehensive Review and Meta-Analysis of Psychological and Pharmacological Treatment for Intermittent Explosive Disorder: Insights From Both Case Studies and Randomized Controlled Trials
- **Authors:** Liu F, Yin X, Jiang W (2025) · **Venue:** Clinical psychology & psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Intermittent explosive disorder (IED) is characterized by sudden, disproportionate outbursts of anger that can severely impact individuals' quality of life, causing difficulties in maintaining relationships, issues at work or school and potential legal troubles. This study aimed to systematically review and meta-analyse the effectiveness of psychological and pharmacological treatments for IED, drawing insights from both case studies and randomized controlled trials (RCTs). A total of 12 RCTs and 14 case studies were included in this comprehensive analysis. The meta-analysis revealed that psychological treatments, particularly cognitive behavioural therapy (CBT), showed significant effectiveness in reducing aggression and achieving full remission compared to pharmacological treatments. However, the latter, notably fluoxetine, demonstrated notable efficacy in managing irritability and achieving treatment response. Subgroup analysis identified follow-up time and intervention type as significant moderators of treatment outcomes. The systematic review of case studies highlighted the successful application of deep brain stimulation (DBS) and various off-label medications, including SSRIs and mood stabilizers, in managing IED symptoms. Despite these insights, the study emphasizes the need for more robust evidence-based treatment protocols and further research into the underlying mechanisms of IED to develop targeted treatments.
```

### Paper 16/44 — `P-8AA09BAB4B`
- **paper_id:** `P-8AA09BAB4B`
- **Title:** DSM-IV intermittent explosive disorder: a report of 27 cases
- **Authors:** McElroy SL, Soutullo CA, Beckman DA, Taylor P Jr et al. (1998) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 60 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The authors' objective was to provide data regarding the demographic, phenomenological, course of illness, associated psychiatric and medical comorbidity, family history, and psychiatric treatment response characteristics of rigorously diagnosed subjects who met DSM-IV criteria for intermittent explosive disorder. Method Twenty-seven subjects meeting DSM-IV criteria for a current or past history of intermittent explosive disorder were given structured diagnostic interviews. The subjects' medical histories, family histories of psychiatric disorders, and responses to psychiatric treatments were also assessed. Results Most subjects described their intermittent explosive disorder symptoms as very distressing and/or highly problematic. All 27 subjects described aggressive impulses prior to their aggressive acts. Of 24 subjects who were systematically queried, 21 (88%) experienced tension with the impulses; 18 (75%), relief with the aggressive acts; and 11 (48%), pleasure with the acts. Most subjects stated that their aggressive impulses and acts were also associated with affective symptoms, particularly changes in mood and energy level. Twenty-five (93%) subjects had lifetime DSM-IV diagnoses of mood disorders; 13 (48%), substance use disorders; 13 (48%), anxiety disorders; 6 (22%), eating disorders; and 12 (44%), an impulse-control disorder other than intermittent explosive disorder. Subjects also displayed high rates of comorbid migraine headaches. First-degree relatives displayed high rates of mood, substance use, and impulse-control disorders. Twelve (60%) of 20 subjects receiving monotherapy with an antidepressant or a mood stabilizer reported moderate or marked reduction of their aggressive impulses and/or episodes. Conclusion Intermittent explosive disorder appears to be a bona fide impulse-control disorder that may be related to mood disorder and may represent another form of affective spectrum disorder.
```

### Paper 17/44 — `P-8A07AB17E6`
- **paper_id:** `P-8A07AB17E6`
- **Title:** Clinical phenomenology of episodic rage in children with Tourette syndrome
- **Authors:** Budman CL, Rockmore L, Stokes J, Sossin M (2003) · **Venue:** Journal of psychosomatic research
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (tourette syndrome) with secondary mention)
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 78 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Episodic rage of unknown etiology causes significant morbidity in children with Tourette's syndrome (TS). Using modified Diagnostic and Statistical Manual of Mental Disorders (DSM-IV) criteria for intermittent explosive disorder (IED), we developed a screen and symptom questionnaire to explore rage attack phenomenology and to preliminarily investigate whether symptom clusters can identify clinical subgroups of TS children with rage attacks. Methods 48 children with TS between ages 7 and 17 years consecutively presenting with rage attacks completed the Rage Attacks Screen and Questionnaire. Data was subjected to factor analysis. Cluster analytic procedures were used to identify clinical subgroups. Results Final cluster solution revealed four homogeneous subgroups of TS children with rage who were differentiated by predominant clinical characteristics: specific urge resolution, environmentally secure reactivity, nonspecific urge resolution or labile nonresolving. Conclusion Episodic rage in TS has stereotypic features, but diverse and complex etiologies. Identifying particular symptom clusters may facilitate improved treatment strategies.
```

### Paper 18/44 — `P-360CA226BD`
- **paper_id:** `P-360CA226BD`
- **Title:** Spatial working memory across psychiatric disorders in young adults
- **Authors:** Wang K, Grant JE (2026) · **Venue:** CNS spectrums
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Transdiagnostic / cross-disorder study covering multiple conditions)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Impairments in spatial working memory (SWM) have been observed in several disparate psychiatric conditions. The present study investigated how SWM varied across a range of psychiatric disorders in a large sample of young adults using the SWM test from the Cambridge Neuropsychological Test Automated Battery. Methods A sample of 575 participants aged 18-29 years was enrolled from the general community and evaluated for psychiatric disorders using several screening evaluations. Performance on the SWM test was assessed, with outcome measures of strategy and total errors. Using Z -scores and Cohen's d effect sizes, SWM was compared between each psychiatric disorder and healthy controls. Results The majority of psychiatric diagnoses examined demonstrated SWM deficits in both strategy and total errors. Large effect sizes in strategy were observed for bulimia, post-traumatic stress disorder, major depressive disorder, social phobia, and agoraphobia. Large effect sizes in total errors were observed for agoraphobia, major depressive disorder, social phobia, intermittent explosive disorder, obsessive-compulsive disorder, bulimia, post-traumatic stress disorder, and gambling disorder. Conclusions Our findings suggest that SWM impairment is a transdiagnostic element of psychiatric illness rather than serving as a specific feature of any one diagnosis. Future directions include the exploration of how SWM deficits may be utilized in prognostic and therapeutic interventions.
```

### Paper 19/44 — `P-BBC4CA50EA`
- **paper_id:** `P-BBC4CA50EA`
- **Title:** Amygdala hyperactivation to angry faces in intermittent explosive disorder
- **Authors:** McCloskey MS, Phan KL, Angstadt M, Fettich KC et al. (2016) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 72 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Individuals with intermittent explosive disorder (IED) were previously found to exhibit amygdala hyperactivation and relatively reduced orbital medial prefrontal cortex (OMPFC) activation to angry faces while performing an implicit emotion information processing task during functional magnetic resonance imaging (fMRI). This study examines the neural substrates associated with explicit encoding of facial emotions among individuals with IED. Method Twenty unmedicated IED subjects and twenty healthy, matched comparison subjects (HC) underwent fMRI while viewing blocks of angry, happy, and neutral faces and identifying the emotional valence of each face (positive, negative or neutral). We compared amygdala and OMPFC reactivity to faces between IED and HC subjects. We also examined the relationship between amygdala/OMPFC activation and aggression severity. Results Compared to controls, the IED group exhibited greater amygdala response to angry (vs. neutral) facial expressions. In contrast, IED and control groups did not differ in OMPFC activation to angry faces. Across subjects amygdala activation to angry faces was correlated with number of prior aggressive acts. Conclusions These findings extend previous evidence of amygdala dysfunction in response to the identification of an ecologically-valid social threat signal (processing angry faces) among individuals with IED, further substantiating a link between amygdala hyperactivity to social signals of direct threat and aggression.
```

### Paper 20/44 — `P-5C7E12CF98`
- **paper_id:** `P-5C7E12CF98`
- **Title:** Gene expression in peripheral blood mononuclear cells in impulsive aggression: Intermittent explosive disorder compared with non-aggressive healthy and psychiatric controls
- **Authors:** Coccaro EF, Irwin M, Arevalo JMG, Dizon T et al. (2022) · **Venue:** Psychoneuroendocrinology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `genetics` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Evidence of chronic, systemic, low levels of inflammation is present in several stress-related psychiatric conditions including schizophrenia, depression, and intermittent explosive disorder (IED). We analyzed leukocyte gene expression (mRNA) to quantify the activity of pro and anti-inflammatory signaling pathways. Work performed in non-aggressive populations has uncovered a Conserved Transcriptional Response to Adversity (CTRA) characterized by an upregulation of pro-inflammatory gene transcription in chronically stressed individuals. We used pathway-based bioinformatic analyses of genome-wide transcriptional profiles of peripheral blood leukocyte samples from IED study participants (N = 45) and controls [healthy (n = 45) and psychiatric (n = 34)], with analyses focusing on the pro-inflammatory transcription control pathway mediated by the NF-kB family of transcription factors (typically upregulated in CTRA) and the antiviral transcription control pathway mediated by anti-viral response (IRF) family transcription factors (typically downregulated in CTRA). Compared with both healthy and psychiatric controls, individuals with IED had upregulated transcriptional activity of the antiviral response (IRF), but no evidence of pro-inflammatory NF-kB activation. Analyses implicated CD4 + T cells, CD8 + T cells, and B lymphocytes in IED-related transcriptional alterations, but showed no significant indication of monocyte involvement. This suggests that the inflammatory profile of IED differs substantially from that observed previously in other stress-related disorders, and may involve a pathogen-driven adaptive immune etiology.
```

### Paper 21/44 — `P-0101A557F0`
- **paper_id:** `P-0101A557F0`
- **Title:** Prevalence and correlates of DSM-IV and DSM-5 Intermittent Explosive Disorder amongst Myanmar refugees living in Malaysia: a population-based study
- **Authors:** Tay AK, Mohsin M, Rees S, Silove D (2022) · **Venue:** Epidemiology and psychiatric sciences
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aims We investigate the prevalence and risk factor profiles of Intermittent Explosive Disorder (IED) and comparison between two diagnostic measures for IED in a large population-based study of three ethnic groups of refugees (Chin, Kachin and Rohingya) from Myanmar resettled in Malaysia. Methods Trained field personnel interviewed in total 2058 refugees, applying a clustered, probabilistic, proportional-to-size sampling framework and using the DSM-IV and DSM-5 criteria to diagnose IED. We used descriptive and bivariate analyses to explore associations of IED (using DSM IV or DMS 5) with ethnic group membership, sociodemographic characteristics and exposure to premigration traumatic events (TEs) and postmigration living difficulties (PMLDs). We also examined associations of IED with other common mental disorders (CMDs) (depression, anxiety and posttraumatic stress disorder) and with domains of functional impairment. Finally, we compared whether IED measured using DSM IV or DSM 5 generated the same or different prevalence. Results For the whole sample ( n = 2058), the 12-month prevalence of DSM-IV IED was 5.9% ( n = 122) and for DSM-5, 3.4% ( n = 71). Across the three ethnic groups, 12-month DSM-5 IED prevalence was 2.1% (Chin), 2.9% (Rohingya) and 8.0% (Kachin), whereas DSM-IV defined IED prevalence was 3.2% (Chin), 7% (Rohingya) and 9.2% (Kachin). Being single, and exposure to greater premigration TEs and PMLDs were each associated with IED. Over 80% of persons with IED recorded one or more comorbid CMDs. Persons with IED also showed greater levels of functional impairment compared with those without IED. Conclusions The pooled IED prevalence was higher than global norms but there was substantial variation in prevalence across the three study groups.
```

### Paper 22/44 — `P-A5057A5BAE`
- **paper_id:** `P-A5057A5BAE`
- **Title:** Genome-Wide DNA Methylation Changes Associated with Intermittent Explosive Disorder: A Gene-Based Functional Enrichment Analysis
- **Authors:** Montalvo-Ortiz JL, Zhang H, Chen C, Liu C et al. (2018) · **Venue:** The international journal of neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `genetics_gwas` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Intermittent explosive disorder is defined as a recurrent, problematic, and impulsive aggression that affects 3% to 4% of the US population. While behavioral genetic studies report a substantial degree of genetic influence on aggression and impulsivity, epigenetic mechanisms underlying aggression and intermittent explosive disorder are not well known. Methods The sample included 44 subjects (22 with a DSM-5 diagnosis of intermittent explosive disorder and 22 comparable subjects without intermittent explosive disorder). Peripheral blood DNA methylome was profiled using the Illumina Infinium HumanMethylation450 Beadchip. Intermittent explosive disorder-associated genome-wide DNA methylation changes were analyzed using the CpGassoc R package, with covariates age, sex, and race being adjusted. A gene-based functional enrichment analysis was performed to identify pathways that were overrepresented by genes harboring highly differentially methylated CpG sites. Results A total of 27 CpG sites were differentially methylated in IED participants (P Conclusions Consistent with our previous studies showing an association of inflammatory response with aggressive behavior in intermittent explosive disorder subjects, our gene-based pathway analysis using differentially methylated CpG sites supports inflammatory response as an important mechanism involved in intermittent explosive disorder and reveals other novel biological processes possibly associated with intermittent explosive disorder.
```

### Paper 23/44 — `P-DA1E55EFD1`
- **paper_id:** `P-DA1E55EFD1`
- **Title:** Cognitive-Behavioral Versus Supportive Psychotherapy for Intermittent Explosive Disorder: A Randomized Controlled Trial
- **Authors:** McCloskey MS, Chen EY, Olino TM, Coccaro EF (2022) · **Venue:** Behavior therapy
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `rct` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Few clinical trials have evaluated the efficacy of psychotherapy for Intermittent Explosive Disorder (IED). The present study tested the efficacy of a cognitive behavioral intervention (versus supportive psychotherapy) among adults with IED. In this randomized clinical trial, 44 participants with IED (22 men and 22 women) aged 20-55 years completed twelve 50-minute individual sessions of either a multi-component cognitive behavioral intervention for IED (n = 19) or a time equated supportive psychotherapy (n = 25). At baseline, posttreatment, and 3-month follow-up, all participants received the Overt Aggression Scale-Modified, which was conducted by an interviewer who was blind to the participant's study condition. During these visits, participants also completed self-report measures of relational aggression (Self-Report of Relational Aggression and Social Behavior), anger (State-Trait Anger Expression Inventory-2), cognitive biases (e.g., Social Information Processing Questionnaire Attribution and Emotional Response Questionnaire), and associated symptoms (e.g., Beck Depression Inventory). Primary study outcomes were aggressive behavior and anger. Though participants in both treatments tended to improve over time, the cognitive behavioral intervention was superior to supportive psychotherapy in decreasing aggressive behavior and relational aggression. These findings support the efficacy of a multicomponent cognitive behavioral intervention in treating aggression in IED.
```

### Paper 24/44 — `P-2F1CF3CA22`
- **paper_id:** `P-2F1CF3CA22`
- **Title:** Hidden storms within: Psychiatric comorbidity in intermittent explosive disorder: A systematic review and Bayesian meta-analysis
- **Authors:** Liu F, Leonard S, Xiao Z, Lennox C (2026) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `meta_analysis` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Intermittent Explosive Disorder (IED) is characterised by sudden, disproportionate outbursts of aggression. High rates of psychiatric comorbidity suggest that IED represents a complex transdiagnostic profile, yet its comorbidity profile has not yet been synthesised quantitatively. OBJECTIVE: This meta-analysis aimed to (1) estimate the prevalence of psychiatric comorbidities among individuals with IED, (2) quantify the odds ratios for these comorbidities relative to non-IED populations and (3) identify contextual and methodological factors that may shape the strength and nature of these associations. METHODS: Following PRISMA guidelines and PROSPERO registration (CRD420251048183), 47 studies comprising over 80,000 participants were included. Of these, 29 contributed quantitative data to the meta-analytic synthesis, although some studies drew on overlapping datasets. Random-effects and Bayesian models were used to synthesise data across seven psychiatric disorders. Meta-regression and sensitivity analyses were conducted to assess the influence of potential moderators and the robustness of findings. Publication bias was evaluated using funnel-plot asymmetry and Bayesian selection models. RESULTS: Individuals with IED demonstrated markedly elevated odds of comorbidity across several domains, including Agoraphobia (OR = 3.79), Alcohol Use Disorder (OR = 3.08), Drug Use Disorder (OR = 3.31), Generalised Anxiety Disorder (OR = 3.45), Major Depressive Disorder (OR = 2.12), Post-Traumatic Stress Disorder (OR = 2.75), and Social Phobia (OR = 2.90). Comorbidity prevalence ranged from 8.1% (Agoraphobia) to 30.7% (Drug Use Disorder). General population samples yielded relatively higher comorbidity estimates than clinical samples in most comorbid disorders, while diagnostic criteria did not significantly moderate these associations. CONCLUSIONS: To our knowledge, this is the first meta-analysis of comorbidity with IED. The findings reveal a pervasive comorbidity burden that bridges mood, anxiety, and substance-use spectra, reinforcing the view that shared transdiagnostic mechanisms, including emotional dysregulation, impaired impulse control, and heightened arousability, underpin IED. Importantly, while the meta-analysis provides replicated evidence for these seven comorbidities, the qualitative review suggests that the comorbidity of IED extends to nearly every major diagnostic category. Our findings highlight the urgent need for integrated screening approaches, transdiagnostic treatment models, and formal recognition of IED within global mental health agendas.
```

### Paper 25/44 — `P-2274C580B6`
- **paper_id:** `P-2274C580B6`
- **Title:** Common and distinct neural correlates of inhibitory dysregulation: stroop fMRI study of cocaine addiction and intermittent explosive disorder
- **Authors:** Moeller SJ, Froböse MI, Konova AB, Misyrlis M et al. (2014) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Despite the high prevalence and consequences associated with externalizing psychopathologies, little is known about their underlying neurobiological mechanisms. Studying multiple externalizing disorders, each characterized by compromised inhibition, could reveal both common and distinct mechanisms of impairment. The present study therefore compared individuals with intermittent explosive disorder (IED) (N = 11), individuals with cocaine use disorder (CUD) (N = 21), and healthy controls (N = 17) on task performance and functional magnetic resonance imaging (fMRI) activity during an event-related color-word Stroop task; self-reported trait anger expression was also collected in all participants. Results revealed higher error-related activity in the two externalizing psychopathologies as compared with controls in two subregions of the dorsolateral prefrontal cortex (DLPFC) (a region known to be involved in exerting cognitive control during this task), suggesting a neural signature of inhibitory-related error processing common to these psychopathologies. Interestingly, in one DLPFC subregion, error-related activity was especially high in IED, possibly indicating a specific neural correlate of clinically high anger expression. Supporting this interpretation, error-related DLPFC activity in this same subregion positively correlated with trait anger expression across all participants. These collective results help to illuminate common and distinct neural signatures of impaired self-control, and could suggest novel therapeutic targets for increasing self-control in clinical aggression specifically and/or in various externalizing psychopathologies more generally.
```

### Paper 26/44 — `P-17FB615593`
- **paper_id:** `P-17FB615593`
- **Title:** Genomic architecture of aggression: rare copy number variants in intermittent explosive disorder
- **Authors:** Vu TH, Coccaro EF, Eichler EE, Girirajan S (2011) · **Venue:** American journal of medical genetics. Part B, Neuropsychiatric genetics : the official publication of the International Society of Psychiatric Genetics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Copy number variants (CNVs) are known to be associated with complex neuropsychiatric disorders (e.g., schizophrenia and autism) but have not been explored in the isolated features of aggressive behaviors such as intermittent explosive disorder (IED). IED is characterized by recurrent episodes of aggression in which individuals act impulsively and grossly out of proportion from the involved stressors. Previous studies have identified genetic variants in the serotonergic pathway that play a role in susceptibility to this behavior, but additional contributors have not been identified. Therefore, to further delineate possible genetic influences, we investigated CNVs in individuals diagnosed with IED and/or personality disorder (PD). We carried out array comparative genomic hybridization on 113 samples of individuals with isolated features of IED (n = 90) or PD (n = 23). We detected a recurrent 1.35-Mbp deletion on chromosome 1q21.1 in one IED subject and a novel ∼350-kbp deletion on chromosome 16q22.3q23.1 in another IED subject. While five recent reports have suggested the involvement of an ∼1.6-Mbp 15q13.3 deletion in individuals with behavioral problems, particularly aggression, we report an absence of such events in our study of individuals specifically selected for aggression. We did, however, detect a smaller ∼430-kbp 15q13.3 duplication containing CHRNA7 in one individual with PD. While these results suggest a possible role for rare CNVs in identifying genes underlying IED or PD, further studies on a large number of well-characterized individuals are necessary.
```

### Paper 27/44 — `P-0789A0BA65`
- **paper_id:** `P-0789A0BA65`
- **Title:** The prevalence and correlates of DSM-IV intermittent explosive disorder in the National Comorbidity Survey Replication
- **Authors:** Kessler RC, Coccaro EF, Fava M, Jaeger S et al. (2006) · **Venue:** Archives of general psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 199 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Context Little is known about the epidemiology of intermittent explosive disorder (IED). Objective To present nationally representative data on the prevalence and correlates of DSM-IV IED. Design The World Health Organization Composite International Diagnostic Interview was used to assess DSM-IV anxiety disorders, mood disorders, substance use disorders, and impulse control disorders. Setting The National Comorbidity Survey Replication, a face-to-face household survey carried out in 2001-2003. Participants A nationally representative sample of 9282 people 18 years and older. Main outcome measure Diagnoses of DSM-IV IED. Results Lifetime and 12-month prevalence estimates of DSM-IV IED were 7.3% and 3.9%, with a mean 43 lifetime attacks resulting in 1359 dollars in property damage. Intermittent explosive disorder-related injuries occurred 180 times per 100 lifetime cases. Mean age at onset was 14 years. Sociodemographic correlates were uniformly weak. Intermittent explosive disorder was significantly comorbid with most DSM-IV mood, anxiety, and substance disorders. Although the majority of people with IED (60.3%) obtained professional treatment for emotional or substance problems at some time in their life, only 28.8% ever received treatment for their anger, while only 11.7% of 12-month cases received treatment for their anger in the 12 months before interview. Conclusions Intermittent explosive disorder is a much more common condition than previously recognized. The early age at onset, significant associations with comorbid mental disorders that have later ages at onset, and low proportion of cases in treatment all make IED a promising target for early detection, outreach, and treatment.
```

### Paper 28/44 — `P-330AACED91`
- **paper_id:** `P-330AACED91`
- **Title:** 5-HT<sub>2c</sub> agonist, lorcaserin, reduces aggressive responding in intermittent explosive disorder: A pilot study
- **Authors:** Coccaro EF, Lee RJ (2019) · **Venue:** Human psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Rationale Impulsive aggressive behavior is associated with reduced central function of serotonin (5-HT). Although selective serotonin reuptake inhibitors can reduce such behaviors, many with history of impulsive aggression do not respond adequately to selective serotonin reuptake inhibitors and may require treatment with a direct 5-HT agonist. Objectives To test the hypothesis that pretreatment with the selective 5-HT2c agonist, lorcaserin, can reduce aggressive responding in impulsively aggressive individuals. Methods Ten male and female adults were given lorcaserin (20 mg), or a matching placebo, in random order, on 2 days separated by at least 1 week. The Taylor aggression paradigm was used to assess aggressive responding, which was represented by mean shock setting administered to an opponent and by frequency of setting high and extreme shock levels to the opponent. Results Compared with placebo, lorcaserin attenuated provoked, but not unprovoked, aggression during the Taylor aggression paradigm. This was manifest by reduction in the frequency of selecting high and extreme levels of shock against the opponent. Conclusion Lorcaserin may possess anti-aggressive properties that could prove useful in the treatment of impulsive aggressive behavior in human subjects. These data, thus, provide a rationale for a follow-up randomized clinical trial of lorcaserin in individuals with prominent histories of impulsive aggressive behavior.
```

### Paper 29/44 — `P-C43655EFAF`
- **paper_id:** `P-C43655EFAF`
- **Title:** Predictors of treatment outcome in cognitive behavioral therapy for intermittent explosive disorder: A preliminary analysis
- **Authors:** Ciesinski NK, Zajac MK, McCloskey MS (2024) · **Venue:** Journal of consulting and clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The present study examined potential treatment outcome predictors of a multicomponent cognitive behavioral intervention for intermittent explosive disorder (IED). Method The sample ( n = 64; 22 female) consisted of individuals with a current diagnosis of IED that completed treatment across three study trials. Treatment outcome predictors assessed included demographic variables, psychiatric comorbidity, symptom severity, and treatment motivation/engagement. Treatment outcomes were (a) change in number of past-week aggressive acts from pretreatment to posttreatment and (b) presence of IED diagnosis at posttreatment. Results Results indicated those who endorsed lower trait anger were more likely to remit from IED diagnosis at posttreatment. No other variables were found to significantly predict treatment outcome. Conclusions These findings support the notion that cognitive behavioral therapy can be effective for a wide range of individuals with IED, with little variation in efficaciousness based on presence of demographic characteristics, comorbid disorders, or treatment motivation/engagement. This seems to be particularly the case for individuals with lower levels of trait anger. (PsycInfo Database Record (c) 2024 APA, all rights reserved).
```

### Paper 30/44 — `P-9AEF9BFB07`
- **paper_id:** `P-9AEF9BFB07`
- **Title:** History of childhood maltreatment in intermittent explosive disorder and suicidal behavior
- **Authors:** Fanning JR, Meyerhoff JJ, Lee R, Coccaro EF (2014) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `historical` | **Citations:** 31 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Intermittent Explosive Disorder (IED) is a relatively common disorder of impulsive aggression that typically emerges by adulthood. Maltreatment in childhood (CM) may contribute to the development of IED, but little is known about the association between CM and IED, including about how subtypes of CM may specifically relate to IED. This study aimed to test the association between CM and IED diagnosis. A second aim was to examine history of CM in suicide attempters, and to explore whether impulsivity and aggression account for the relationship between CM and suicide attempt (SA). Adults with Intermittent Explosive Disorder (IED; n = 264), with non-IED psychiatric (Axis I or II) disorders (psychiatric controls; PC; n = 199), and with no psychiatric disorder (healthy control subjects; HC; n = 185) were assessed for history of childhood maltreatment, aggression, impulsivity, and history of SA. IED subjects reported significantly greater CM compared to PC and HC subjects, and suicide attempters (n = 62) reported greater CM compared to non-attempters (n = 586). Physical abuse in childhood was independently associated with IED, while sexual abuse and emotional abuse were independently associated with SA. Impulsivity and aggression were potential mediators of the relationship between physical abuse and IED and emotional abuse and SA, but sexual abuse was associated with SA independently of aggression and impulsivity. The results suggest pathways by which environmental factors may influence impulsivity and aggression and, in turn, clinically significant self- and other-directed aggression.
```

### Paper 31/44 — `P-1A6341E9EA`
- **paper_id:** `P-1A6341E9EA`
- **Title:** Gray Matter Deficits and Dysfunction in the Insula Among Individuals With Intermittent Explosive Disorder
- **Authors:** Seok JW, Cheong C (2020) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `neuroimaging` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although numerous neuroimaging studies have evaluated the characteristics of intermittent explosive disorder (IED), studies on the structural alterations and focal dysfunction in the brain in this condition are limited. This study aimed to identify gray matter deficits and functional alterations in individuals with IED using voxel-based morphometry (VBM) and functional magnetic resonance imaging (fMRI) analyses. Fifteen men with IED and 15 age- and sex-matched healthy controls participated in this study. Gray matter volume and brain activation while viewing the anger-inducing films were measured using 7T MRI. VBM results indicated that individuals with IED had significantly reduced gray matter volume in the insula, amygdala, and orbitofrontal area, relative to controls. Gray matter volume in the left insula was negatively correlated with composite aggression scores. fMRI results demonstrated that relative to healthy controls, individuals with IED showed greater activation in the insula, putamen, anterior cingulate cortex, and amygdala during anger processing. Left insular activity was positively correlated with composite aggression scores. Collectively, these findings suggest that structural and functional alterations in the left insula are linked to IED; this provides insight into the neural mechanisms underlying IED.
```

### Paper 32/44 — `P-9AFFBE9DE7`
- **paper_id:** `P-9AFFBE9DE7`
- **Title:** Intermittent explosive disorder in the National Comorbidity Survey Replication Adolescent Supplement
- **Authors:** McLaughlin KA, Green JG, Hwang I, Sampson NA et al. (2012) · **Venue:** Archives of general psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 242 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ContextEpidemiologic studies of adults show that DSM-IV intermittent explosive disorder (IED) is a highly prevalent and seriously impairing disorder. Although retrospective reports in these studies suggest that IED typically begins in childhood, no previous epidemiologic research has directly examined the prevalence or correlates of IED among youth.ObjectiveTo present epidemiologic data on the prevalence and correlates of IED among US adolescents in the National Comorbidity Survey Replication Adolescent Supplement.DesignUnited States survey of adolescent (age, 13–17 years) DSM-IV anxiety, mood, behavior, and substance disorders.SettingDual-frame household-school samples.ParticipantsA total of 6483 adolescents (interviews) and parents (questionnaires).Main Outcome MeasuresThe DSM-IV disorders were assessed with the World Health Organization Composite International Diagnostic Interview (CIDI).ResultsNearly two-thirds of adolescents (63.3%) reported lifetime anger attacks that involved destroying property, threatening violence, or engaging in violence. Of these, 7.8% met DSM-IV/CIDI criteria for lifetime IED. Intermittent explosive disorder had an early age at onset (mean age, 12.0 years) and was highly persistent, as indicated by 80.1% of lifetime cases (6.2% of all respondents) meeting 12-month criteria for IED. Injuries related to IED requiring medical attention reportedly occurred 52.5 times per 100 lifetime cases. In addition, IED was significantly comorbid with a wide range of DSM-IV/CIDI mood, anxiety, and substance disorders, with 63.9% of lifetime cases meeting criteria for another such disorder. Although more than one-third (37.8%) of adolescents with 12-month IED received treatment for emotional problems in the year before the interview, only 6.5% of respondents with 12-month IED were treated specifically for anger.ConclusionsIntermittent explosive disorder is a highly prevalent, persistent, and seriously impairing adolescent mental disorder that is both understudied and undertreated. Research is needed to uncover risk and protective factors for the disorder, develop strategies for screening and early detection, and identify effective treatments.

METHODS:
SAMPLEThe NCS-A was carried out between February 5, 2001, and January 31, 2004, in dual-frame household and school samples of adolescents aged 13 to 17 years (face-to-face interviews) and their parents (self-administered questionnaires [SAQs]).7,8 The household sample (86.8% response rate) included 904 adolescents (879 in school and 25 who had dropped out of school) from households that participated in the NCS-R, a national survey of adults.9 The school sample (82.6% response rate) included 9244 adolescents from a representative sample of schools in the NCS-R counties. The proportion of initially selected schools that participated in the NCS-A was low (28.0%). Matched replacement schools were selected for schools that declined to participate. A comparison of household sample respondents who attended nonparticipating schools with school sample respondents from replacement schools found no evidence of bias in estimates of prevalence or correlates of mental disorders.8 One parent or guardian was asked to complete an SAQ about the adolescent’s developmental history and mental health. The SAQ response rate, conditional on adolescent participation, was 82.5% in the household sample and 83.7% in the school sample. This report focuses on the 6483 adolescent-parent pairs for whom data were available from adolescent interviews and parent SAQs.Written informed consent was obtained from parents before adolescents were approached. Written assent from adolescents was then obtained before surveying either the adolescents or parents. Each respondent was given $50 for participation. These recruitment and consent procedures were approved by the human subjects committees of Harvard Medical School and the University of Michigan. Once the survey was completed, cases were weighted for variation in within-household probability of selection in the household sample and residual discrepancies between sample and population sociodemographic and geographic distributions. The househ
```

### Paper 33/44 — `P-02EDDCF319`
- **paper_id:** `P-02EDDCF319`
- **Title:** Aggression, suicidality, and intermittent explosive disorder: serotonergic correlates in personality disorder and healthy control subjects
- **Authors:** Coccaro EF, Lee R, Kavoussi RJ (2010) · **Venue:** Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 59 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Central serotonergic (5-HT) activity has long been implicated in the regulation of impulsive aggressive behavior. This study was performed to use a highly selective agent for 5-HT (d-Fenfluramine, d-FEN) in a large group of human subjects to further explore this relationship dimensionally and categorically. One hundred and fifty healthy subjects (100 with personality disorder, PD and 50 healthy volunteer controls, HV) underwent d-FEN challenge studies. Residual peak delta prolactin (DeltaPRL[d-FEN]-R; ie, after the removal of potentially confounding variables) was used as the primary 5-HT response variable. Composite measures of aggression and impulsivity were used as dimensional measures, and history of suicidal/self-injurious behavior as well as the presence of intermittent explosive disorder (IED) were used as categorical variables. DeltaPRL[d-FEN]-R responses correlated inversely with composite aggression, but not composite impulsivity, in all subjects and in males and females examined separately. The correlation with composite aggression was strongest in male PD subjects. DeltaPRL[d-FEN]-R values were reduced in PD subjects with a history of suicidal behavior but not, self-injurious behavior. DeltaPRL[d-FEN]-R values were also reduced in patients meeting Research Criteria for IED. Physiologic responses to 5-HT stimulation are reduced as a function of aggression (but not generalized impulsivity) in human subjects. The same is true for personality disordered subjects with a history of suicidal, but not self-injurious, behavior and for subjects with a diagnosis of IED by research criteria. These data have particular relevance to the notion of impulsive aggression and the biological validity of IED.
```

### Paper 34/44 — `P-A56AE3251D`
- **paper_id:** `P-A56AE3251D`
- **Title:** The Overt Aggression Scale Modified (OAS-M) for clinical trials targeting impulsive aggression and intermittent explosive disorder: Validity, reliability, and correlates
- **Authors:** Coccaro EF (2020) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
While aggressive behavior is common, and a disorder of impulsive aggression has been defined in the DSM-5 (Intermittent Explosive Disorder: IED), there are no currently FDA approved interventions to reduce these behaviors. One obstacle to the development of interventions to treat aggression is the paucity of psychometrically valid measures to assess aggressive behavior in the context of clinical trials, especially those in the outpatients setting. While there are many assessment of trait aggression, very few attempt to assess current aggressive behavior over time and/or in individuals not in a closed setting. The Overt Aggression Scale Modified (OAS-M) was developed to fill this void and this paper reviews its development along with presenting new data on its validity, reliability, and correlates with related constructs. Overall, the OAS-M is a valid and reliable measure of state (e.g., week to week) aggression, has good psychometric properties, and shows evidence of change in clinical trials of agents with putative anti-aggressive efficacy.
```

### Paper 35/44 — `P-4D296E7A00`
- **paper_id:** `P-4D296E7A00`
- **Title:** Self-regulation in adults with intermittent explosive disorder and a history of suicide attempts
- **Authors:** Timmins MA, Ng SYC, Coccaro EF (2025) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `historical` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Both suicide attempts and aggression aim to cause harm and are associated with numerous personal and societal consequences but differ on intended targets. Aggression towards others is associated with increased risk of suicidal behavior. Research has demonstrated commonalities with impulsiveness and affect regulation for both. This study's purpose was to compare self-regulation between those meeting criteria for a psychiatric condition characterized by unplanned aggression (intermittent explosive disorder [IED]), a lifetime history of a suicide attempt (SA), and those with both (IED + SA), as well as compared to participants meeting criteria for non-aggressive psychopathology (PC) or no psychiatric disorder (HC). Adult community participants (n = 735) completed diagnostic assessments and self-report measures on suicidal behaviors, aggression, trait anger, impulsivity, and affect regulation as part of a larger aggression research program. Pairwise comparisons found IED + SA was associated with the highest scores on all outcome variables except compared to IED on anger. IED had higher aggression and anger scores than SA but did not differ on general impulsivity and affect regulation scores. PC did not differ from SA on anger or from IED and SA on affect regulation; PC scored lower on aggression and anger than IED + SA and IED. HC scored lowest on all variables. Such results imply IED with past suicidal behavior may be associated with heightened self-regulation difficulties overall compared to IED alone and non-aggressive psychopathology. Future research may build upon this by further recruiting for both unplanned aggression and suicidal behavior, as well as including comparisons with other impulsivity-related diagnoses.
```

### Paper 36/44 — `P-01FEB58014`
- **paper_id:** `P-01FEB58014`
- **Title:** Personality Disorder Symptoms in Intermittent Explosive Disorder: A Latent Class Analysis
- **Authors:** Ciesinski NK, Drabick DAG, Berman ME, McCloskey MS (2024) · **Venue:** Journal of personality disorders
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Intermittent explosive disorder (IED) is characterized by recurrent reactive aggression. IED is associated with significant personality pathology which is suggestive of higher levels of general personality disorder (PD). However, little is known about how personality factors impact severity and presentation of IED. The present study employed a latent class analysis to assess for distinct PD symptom classes within IED and evaluate whether these classes differed in terms of severity and behavioral presentation. Statistical and clinical indicators revealed a four-class model, with latent classes distinguished primarily on general levels of PD symptoms (low, high, moderate). However, the two moderate PD symptom classes distinguished from other classes on avoidant PD. Additionally, classes differed in terms of severity and presentation, suggesting important implications for both general PD and avoidant PD comorbidity within IED. Results provide further insight into the heterogeneity within IED and suggest a more nuanced approach in treating this serious condition.

METHOD:
ParticipantsThe full sample consisted of 221 adults (56.6% women, 0% transgender) aged 18 to 55 years old (M = 30.65, SD = 11.40) who identified as predominantly Caucasian (44.3%), Black American (38.5%), or Asian (collapsed across East/Southeast and South Asian, 7.2%); non-Hispanic/Latinx (85.5%); with highest level of education obtained being partial college training (52.5%). Participants were included in the study if they received a lifetime (either current or past) DSM-5 IED diagnosis. There were no exclusionary criteria. Participants were either undergraduate students recruited from a large urban Northeastern University (33%), or members of the ethnically and socioeconomically diverse surrounding community (67%).ProcedureTemple University’s Institutional Review Board reviewed and approved all study procedures. Written informed consent was obtained from all participants prior to completing study procedures. As a part of a larger ongoing study assessing the affective, cognitive, and behavioral correlates of impulsive other- and self-directed aggression, participants were invited to complete a diagnostic interview conducted by one of several graduate-level diagnosticians who were trained and supervised by the senior author, a licensed clinical psychologist. All interviewers were blind to the current study’s hypotheses. The interview began with an assessment of the participant’s demographic characteristics and relevant personal history, then a diagnostic assessment of IED, personality disorders, and other major DSM-5 diagnoses. Subsequently, comprehensive assessment of lifetime history of aggression, non-suicidal self-injury (NSSI), and suicidal behaviors was conducted. After completion of the diagnostic interview, participants received either research credit (students only) or monetary compensation (students and community members) for their involvement. Diagnoses were confirmed using a best estimate procedure wherein following the clinical interview, a diagnostic report for each participant was written by the diagnostician who conducted the interview, then the report was presented to and reviewed by a team of diagnosticians under the supervision of a licensed clinical psychologist (Dr. McCloskey), after which formal diagnoses were determined (Klein et al., 1994). The best estimate procedure yields strong inter-rater reliabilities in previous studies (kappa = .79–.93) across psychiatric diagnoses (Klein et al., 1994; Leckman et al., 1982). This team also assessed each participant’s Global Assessment of Functioning (GAF; Jones et al., 1995), which is a single-score evaluation of symptom severity and functional impairment.MeasuresDemographics Interview.Participants answered questions relating to demographic information such as age, gender identity, race, and highest level of education obtained.Intermittent Explosive Disorder Interview-Modified (IED-M).The IED-M (Coccaro & McCloskey, 2004) is a semi-structured clinical interview used to diagnose lifetime (either current or remitted) DSM-5 IED. The IED-M obtains quantitative (e.g., frequency) and quali
```

### Paper 37/44 — `P-2520B52431`
- **paper_id:** `P-2520B52431`
- **Title:** Childhood and parental characteristics of adults with DSM-5 intermittent explosive disorder compared with healthy and psychiatric controls
- **Authors:** Shevidi S, Timmins MA, Coccaro EF (2023) · **Venue:** Comprehensive psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Intermittent Explosive Disorder (IED) is a disorder primarily of aggression, defined by recurrent behavioral outbursts out of proportion to provocations or stressors. IED first appears in childhood and adolescence. This study examines the underlying childhood environment of those with IED, particularly familial and school-related factors. Methods Adult participants from a larger study completed diagnostic assessments and a battery of self-report measures. Group assignment was based on the assessment: 1) IED diagnosis; 2) non-IED psychiatric diagnosis; and 3) no significant psychiatric history. Groups were compared on factors of parental demographics, intrafamilial aggression, lifetime syndromal and personality diagnoses, neurodevelopmental and learning difficulties, childhood peer relationships, and juvenile legal issues. Results Significant patterns emerged specific to IED for not being raised by both parents, greater physical aggression to participant, and greater degree of fighting with peers by age ten. Limitations The retrospective, and cross-sectional, nature of the study, which prevent the making of causal inferences, and the basic nature of the questions asked of participants which limit a more nuanced interpretation of the data. A further limitation is bias associated with self-reported responses. Conclusions Results suggest the prevalence childhood adversaries may be linked with IED; the childhood environment of those with IED likely is substantially more tumultuous than individuals with or without other psychiatric disorders.
```

### Paper 38/44 — `P-6D704D7CA7`
- **paper_id:** `P-6D704D7CA7`
- **Title:** Intermittent explosive disorder as a disorder of impulsive aggression for DSM-5
- **Authors:** Coccaro EF (2012) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 118 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A disorder of impulsive aggression has been included in DSM since the first edition. In DSM-III, this disorder was codified as intermittent explosive disorder, and it was thought to be rare. However, the diagnostic criteria for the disorder were poorly operationalized, and empirical research was limited until research criteria were developed a decade ago. Subsequently, renewed interest in disorders of impulsive aggression led to a recent series of community-based studies that have documented intermittent explosive disorder to be as common as many other psychiatric disorders. Other recent research indicates that compared with DSM-IV criteria for intermittent explosive disorder, research criteria for the disorder better identify individuals with elevated levels of aggression, impulsivity, familial risk of aggression, and abnormalities in neurobiological markers of aggression. In addition, other data strongly suggest important delimitation from other disorders previously thought to obscure the diagnostic uniqueness of intermittent explosive disorder. Overall, these data suggest that the diagnostic validity for the integrated research criteria is substantial and is now sufficient for recognition and inclusion in DSM-5.
```

### Paper 39/44 — `P-4811397F0F`
- **paper_id:** `P-4811397F0F`
- **Title:** Proactive, reactive, and romantic relational aggression in adulthood: measurement, predictive validity, gender differences, and association with Intermittent Explosive Disorder
- **Authors:** Murray-Close D, Ostrov JM, Nelson DA, Crick NR et al. (2010) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 66 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The psychometric properties of a recently introduced adult self-report of relational aggression are presented. Specifically, the predictive utility of proactive and reactive peer-directed relational aggression, as well as romantic relational aggression, are explored in a large (N = 1387) study of adults. The measure had adequate reliability and validity and the subscales demonstrated unique predictive abilities for a number of dependent variables. In particular, reactive but not proactive relational aggression was uniquely associated with history of abuse, hostile attribution biases, and feelings of distress regarding relational provocation situations. Reactive relational aggression was also more strongly related to anger and hostility than proactive aggression. In addition, relational aggression in the context of romantic relationships was uniquely related to anger, hostility, impulsivity, history of abuse, hostile attribution biases, and emotional sensitivity to relational provocations, even when controlling for peer-directed relational aggression. Gender differences in overall levels of relational aggression were not observed; however, males were most likely to engage in peer-directed proactive and reactive relational aggression whereas females were most likely to engage in romantic relational aggression. In a second study (N = 150), relational aggression was higher in a sample of adults with Intermittent Explosive Disorder than in a sample of healthy controls or psychiatric controls. The findings highlight the importance of assessing subtypes of relational aggression in adult samples. Ways in which this measure may extend research in psychology and psychiatry are discussed.

GOALS AND HYPOTHESES:
Few psychometrically sound methods are currently available for investigating relational aggression in adulthood. The first goal of the present study was to evaluate the psychometric properties of a self-report measure of relationally aggressive behavior (developed by Morales and Crick, 1998) in a large (N = 1387) community sample of adults (Study 1). To date, this instrument has been used only with college samples (e.g., Bailey & Ostrov, 2008; Goldstein et al., 2008; Lento-Zwolinski, 2007; Miller & Lynam, 2003; Ostrov & Houston, 2008). Several hypotheses were tested in relation to this goal. First, romantic relational aggression, peer-directed proactive relational aggression, and peer-directed reactive relational aggression were expected to exhibit good internal consistency and stability over time. Second, it was expected that a confirmatory factor analysis (CFA) would confirm that a three-factor model would yield the best fit for the data. In addition, the inter-correlations between these subscales were predicted to be moderate in nature, indicating the shared but yet unique components of each construct. Third, in keeping with past findings (e.g., Dodge et al., 1997; Hubbard et al., 2002) we predicted that reactive relational aggression would be uniquely correlated with indices of anger, impulsivity, hostility, abuse, HAB, and feelings of distress following relational provocation. Fourth, we expected romantic relational aggression to be uniquely associated with all of these indices, even when controlling for peer-directed proactive and reactive aggression. The second goal was to examine gender differences in relational aggression in adulthood; given previous research findings (e.g., Bailey & Ostrov, 2008), no gender differences in relational aggression were expected. The third goal was to examine whether relational aggression was elevated in adults with a history of impulsive aggression (i.e., IED) when compared to healthy controls and psychiatric controls (N = 150; Study 2). We expected that adults with IED would exhibit heightened levels of relational aggression when compared to their peers, and that this effect would persist even when controlling for physically aggressive conduct.

STUDY 1: PSYCHOMETRIC PROPERTIES OF SELF REPORTS OF RELATIONAL AGGRESSION:
MethodParticipantsThe participants in this study include unrelated male and females from a population based twin sample from the PENN Twins Cohort (Coccaro & Ja
```

### Paper 40/44 — `P-2D2FEBB952`
- **paper_id:** `P-2D2FEBB952`
- **Title:** Cognitive distortions and emotion dysregulation in the association between intermittent explosive disorder symptom severity and violent behaviour
- **Authors:** Liu F, Lennox C, Leonard S (2026) · **Venue:** BMC psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intermittent Explosive)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundIntermittent explosive disorder (IED) symptoms are reliably associated with aggressive and violent outcomes, yet the mechanistic architecture linking affective dyscontrol to behavioural expression remains inadequately specified. This study interrogated whether cognitive distortions and emotion dysregulation operate as parallel or sequentially organised processes in the IED–violence pathway, and whether these structural relations exhibit gender-differentiated patterning.MethodsA demographically heterogeneous UK general-population sample (N = 791; age range 19–81 years) recruited via Prolific. Cross-sectional survey design with validated multi-dimensional assessment of IED symptom severity, aggression-supportive cognitive distortions, emotion dysregulation, trait impulsivity, and violent behaviour frequency. Competing mediation architectures (parallel vs. serial) were evaluated using bias-corrected bootstrapped inference. Trait impulsivity was modelled as an exogenous covariate. Gender moderation was examined via interaction terms. Sensitivity analyses included robust regression and cross-validation.ResultsIED symptom severity demonstrated a robust zero-order association with violent behaviour (r = .58). In the parallel mediation model, cognitive distortions emerged as the only significant mediator of the IED–violence association; the indirect effect through emotion dysregulation was not significant, and the hypothesised sequential cognitive-to-affective pathway was not supported. Gender moderated the direct IED–violence association, with males showing a stronger association than females.ConclusionsThese findings challenge purely affect-centric accounts of explosive aggression by demonstrating that maladaptive cognitive appraisals, rather than emotion regulation deficits, account for unique indirect associations between IED symptoms and violence, particularly among men. Results reposition aggression-supportive cognitions as a theoretically and clinically prioritised target for violence risk formulation and intervention in populations characterised by impulsive anger dyscontrol.

INTRODUCTION:
Violent behaviour imposes a substantial and enduring burden on individuals, families and societies. Beyond physical injury and economic costs, violent behaviour erodes trust in institutions, fractures social bonds, and perpetuates cycles of fear and retaliation [69, 91]. Yet many violent behaviours are not always the product of cold, instrumental calculation. Victims, practitioners and justice-involved individuals themselves frequently describe violent behaviour as emerging from moments of overwhelming rage: a sudden, disproportionate reaction to perceived provocation, humiliation, or disrespect [21, 27, 85]. Understanding how people move from a state in which they can still reflect to one dominated by reactive aggression is therefore central to improving violence-risk conceptualisation and informing prevention strategies. This transition may reflect failures in the regulatory processes required to manage affect under emotionally charged conditions, rather than the engagement of “hot” executive functions per se [18, 28, 82, 118].A substantial proportion of such incidents align with reactive or impulsive aggression, which are rapid, affect-laden acts that arise under perceived threat, provocation, or social defeat, rather than deliberate instrumental gain [6, 11, 14, 108]. To move beyond descriptive accounts of rage-driven violence, it is therefore necessary to anchor this phenomenon in constructs that are clinically definable, measurable, and comparable across studies and settings. One such construct is Intermittent Explosive Disorder (IED), which provides a formal diagnostic framework for recurrent episodes of disproportionate anger and aggression [4, 33, 80]. IED is defined by recurrent behavioural outbursts reflecting failures to control aggressive impulses, expressed as verbal aggression or physical aggression toward property, animals, or other people, and grossly out of proportion to any provocation or psychosocial stressor [4]. Episodes are typically brief, impulsive rather than premeditated, and often followed
```

### Paper 41/44 — `P-F9BB2F1B67`
- **paper_id:** `P-F9BB2F1B67`
- **Title:** Inverse relationship between numbers of 5-HT transporter binding sites and life history of aggression and intermittent explosive disorder
- **Authors:** Coccaro EF, Lee R, Kavoussi RJ (2010) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 28 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The objective of this study was to determine if platelet 5-HT transporter (5-HTT) sites vary as a function of aggression, and/or impulsiveness, and differ as a function of Intermittent Explosive Disorder (IED). Accordingly, the number of platelet 5-HTT sites was assessed in 100 personality disordered (PD) individuals with varying degrees of aggressiveness. The number of platelet 5-HTT sites was assessed by examining the Bmax of H(3)-Paroxetine Binding to the blood platelet. Life history of aggression was assessed by Life History of Aggression. Impulsivity was assessed by the Barratt Impulsiveness Scale. Diagnoses of IED were made by both DSM-IV and Research Criteria. Examination of the data revealed that Bmax, but not Kd, values of Platelet H(3)-Paroxetine Binding correlated inversely with the LHA Aggression score (r=-.42 n=87, p<.001) but not with the BIS-11 Impulsivity score (r=.03, n=77, p=.777). PD subjects meeting Research Criteria for IED demonstrated a significant reduction in Bmax values for Platelet H(3)-Paroxetine Binding. These results were similar after accounting for the effect of lifetime history of depressive mood disorder on Bmax values for Platelet H(3)-Paroxetine Binding. These data indicate a significant inverse relationship between platelet 5-HTT and aggression, though not impulsivity, as a dimensional variable in personality disordered individuals. Results from the examination of IED as a categorical aggression variable suggest that Research, rather than DSM-IV, criteria better identify individuals with reduced numbers of platelet 5-HTT sites.
```

### Paper 42/44 — `P-9CBE4974EA`
- **paper_id:** `P-9CBE4974EA`
- **Title:** The cross-national epidemiology of DSM-IV intermittent explosive disorder
- **Authors:** Scott KM, Lim CC, Hwang I, Adamowski T et al. (2016) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `epidemiological_cohort` | **Citations:** 31 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background This is the first cross-national study of intermittent explosive disorder (IED). Method A total of 17 face-to-face cross-sectional household surveys of adults were conducted in 16 countries (n = 88 063) as part of the World Mental Health Surveys initiative. The World Health Organization Composite International Diagnostic Interview (CIDI 3.0) assessed DSM-IV IED, using a conservative definition. Results Lifetime prevalence of IED ranged across countries from 0.1 to 2.7% with a weighted average of 0.8%; 0.4 and 0.3% met criteria for 12-month and 30-day prevalence, respectively. Sociodemographic correlates of lifetime risk of IED were being male, young, unemployed, divorced or separated, and having less education. The median age of onset of IED was 17 years with an interquartile range across countries of 13-23 years. The vast majority (81.7%) of those with lifetime IED met criteria for at least one other lifetime disorder; co-morbidity was highest with alcohol abuse and depression. Of those with 12-month IED, 39% reported severe impairment in at least one domain, most commonly social or relationship functioning. Prior traumatic experiences involving physical (non-combat) or sexual violence were associated with increased risk of IED onset. Conclusions Conservatively defined, IED is a low prevalence disorder but this belies the true societal costs of IED in terms of the effects of explosive anger attacks on families and relationships. IED is more common among males, the young, the socially disadvantaged and among those with prior exposure to violence, especially in childhood.
```

### Paper 43/44 — `P-BF533E28E7`
- **paper_id:** `P-BF533E28E7`
- **Title:** Evidence for the taxonic latent structure for DSM-5 intermittent explosive disorder in adults
- **Authors:** Fanning JR, Marcus DK, Preszler JR, Coccaro EF (2021) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Identification of individuals with clinically significant aggressive behavior is critical for the prevention and management of human aggressive behavior. A previous population-based taxometric study reported that the Diagnostic and Statistical Manual of Mental Disorders-4th Edition (DSM-IV) intermittent explosive disorder (IED) belongs to its own discrete class (taxon) rather than existing along a continuum. Methods This study sought to extend previous population-based findings in a clinical research sample of adults with DSM-5 IED (n = 346), adults with non-aggressive DSM-5 disorders (n = 293), and adults without any DSM-5 disorder (n = 174), using standardized assessments of DSM-5 diagnoses, aggression, and other related measures not available in past studies. Results Analyses revealed a taxonic latent structure that overlapped with the DSM-5 diagnosis of IED. Within the sample, taxon group members had higher scores on a variety of measures of psychopathology than did the complement members of the sample. Comorbidity of other diagnoses with IED did not affect these results. Conclusion These findings support the proposition that DSM-5 IED represents a distinct behavioral disorder rather than the severe end of an aggressive behavior continuum.
```

### Paper 44/44 — `P-04B19DDB8D`
- **paper_id:** `P-04B19DDB8D`
- **Title:** Intermittent explosive disorder-revised: development, reliability, and validity of research criteria
- **Authors:** Coccaro EF, Kavoussi RJ, Berman ME, Lish JD (1998) · **Venue:** Comprehensive psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Intermittent Explosive (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 95 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The study of human aggression has been hindered by the lack of reliable and valid diagnostic categories that specifically identify individuals with clinically significant displays of impulsive aggressive behavior. DSM intermittent explosive disorder (IED) ostensibly identifies one such group of individuals. In its current form, IED suffers from significant theoretical and psychometric shortcomings that limit its use in clinical or research settings. This study was designed to develop a revised criteria set for IED and present initial evidence supporting its reliability and validity in a well characterized group of personality disordered subjects. Accordingly, research criteria for IED-Revised (IED-R) were developed. Clinical, phenomenologic, and diagnostic data from 188 personality disordered individuals were reviewed. IED-R diagnoses were assigned using a best-estimate process. The reliability and construct validity of IED-R were examined. IED-R diagnoses had high interrater reliability (kappa = .92). Subjects meeting IED-R criteria had higher scores on dimensional measures of aggression and impulsivity, and had lower global functioning scores than non-IED-R subjects, even when related variables were controlled. IED-R criteria were more sensitive than DSM-IV IED criteria in identifying subjects with significant impulsive-aggressive behavior by a factor of four. We conclude that in personality disordered subjects, IED-R criteria can be reliably applied and appear to have sufficient validity to warrant further evaluation in field trials and in phenomenologic, epidemiologic, biologic, and treatment-outcome research.
```
