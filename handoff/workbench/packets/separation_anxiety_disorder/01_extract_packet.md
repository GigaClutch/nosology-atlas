# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`separation_anxiety_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/separation_anxiety_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 17 scouted landmarks) across 16 disciplines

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

# TARGET DIAGNOSIS: Separation Anxiety Disorder (`separation_anxiety_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `anxiety` | **Prevalence:** ~1.4% adults (12-mo) / ~4.8% lifetime
- **DSM-5-TR:** F93.0 | **ICD-11:** 6B05 | **HiTOP:** Internalizing (Fear)
- **Summary:** Developmentally excessive fear regarding separation from attachment figures; DSM-5 removed childhood-only onset restriction, revealing substantial adult cases.
- **Total Corpus Surveyed:** 297 works | **Core Packet:** 44 works across 16 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 4, core_primary: 39
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Clinical Psychology: 4, Cognitive Psychology & Science: 3, Critical Psychiatry: 1, Developmental Psychology: 4, Epidemiology: 3, Genetics & Genomics: 4, History of Psychiatry: 1, Lived Experience & Mad Studies: 1, Neuroscience: 3, Phenomenology: 2, Philosophy of Psychiatry: 4, Psychiatry & Clinical Medicine: 5, Psychopharmacology: 3, Public Health & Policy: 3, Sociology: 1

Write ONLY the valid JSON array to: `outputs/separation_anxiety_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-5E85DC8A19`
- **paper_id:** `P-5E85DC8A19`
- **Title:** Can separation anxiety disorder escape its attachment to childhood?
- **Authors:** Derrick M. Silove, Vijaya L Manicavasagar, Stefano Pini (2016) · **Venue:** World Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 23 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Sets out arguments for and against lifting the childhood-onset restriction in DSM-5. The authors trace the restriction to developmental, psychoanalytic and attachment theories that treat separation anxiety as a childhood response.
```

### Paper 2/44 — `P-ACAC2312CD`
- **paper_id:** `P-ACAC2312CD`
- **Title:** Hidden in Plain Sight: A Qualitative Exploration of Adult Separation Anxiety Disorder among Individuals with Depression in Pakistan
- **Authors:** Rashid, Aliha (2026) · **Venue:** The Critical Review of Social Sciences Studies
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Thematic analysis of interviews with eight adults with depression in Lahore who were screened for adult separation anxiety. Themes include fear of abandonment, stressful life events and personality transformation.
```

### Paper 3/44 — `P-FC284B8B44`
- **paper_id:** `P-FC284B8B44`
- **Title:** Explaining separation anxiety: A qualitative study
- **Authors:** Behmanesh, Behnood, Abolmaali Alhosseini, Khadijeh, Azadi, Mehran (2023) · **Venue:** Journal of Research in Psychopathology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Interviews with 10 mothers in Tehran produced a central category of early sensitivity to interactions and environment. The authors recommend parent education and more involvement of fathers.
```

### Paper 4/44 — `P-0CE0D82D69`
- **paper_id:** `P-0CE0D82D69`
- **Title:** Exploring childhood separation anxiety in resource-limited contexts: a mixed-methods study with children and caregivers
- **Authors:** Chamorro Coneo, Ana María (2026) · **Venue:** Child and Adolescent Psychiatry and Mental Health
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): In Colombia, 202 children aged 8-12 completed an anxiety scale and 12 caregivers were interviewed. Girls scored higher than boys at ages 10 and 12, and caregivers described anger, withdrawal and heavy practical demands.
```

### Paper 5/44 — `P-09AB84B247`
- **paper_id:** `P-09AB84B247`
- **Title:** A randomized controlled pilot trial of vilazodone for adult separation anxiety disorder
- **Authors:** Franklin R. Schneier, Danielle M. Moskow, Tse-Hwei J. Choo, Hanga Galfalvy et al. (2017) · **Venue:** Depression and Anxiety
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 41 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Twenty-four adults received vilazodone (n = 13) or placebo (n = 11) for 12 weeks. Response rates did not differ significantly at week 12, though some continuous measures favoured vilazodone.
```

### Paper 6/44 — `P-D364E784D9`
- **paper_id:** `P-D364E784D9`
- **Title:** Vigilance and Avoidance of Threat in the Eye Movements of Children with Separation Anxiety Disorder
- **Authors:** Tina In‐Albon, Joe Kossowsky, Silvia Schneider (2009) · **Venue:** Research on Child and Adolescent Psychopathology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 122 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Children with the disorder looked more than controls at separation pictures after 1 second and less after 3 seconds. The authors read this as support for a vigilance-avoidance pattern. (An experimental study; no matching study-type value exists.)
```

### Paper 7/44 — `P-2528363FFD`
- **paper_id:** `P-2528363FFD`
- **Title:** Associations of adult separation anxiety disorder with conflict-related trauma, ongoing adversity, and the psychosocial disruptions of mass conflict among West Papuan refugees
- **Authors:** Alvin Kuowei Tay, Susan J. Rees, Moses Kareth, Derrick M. Silove (2016) · **Venue:** American Journal of Orthopsychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 31 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Among 230 refugees, latent class analysis found a PTSD class (23%), a combined posttraumatic and separation anxiety class (22%) and a low-symptom class (55%). The combined class was linked to the widest psychosocial disruption.
```

### Paper 8/44 — `P-5B3CD0C49C`
- **paper_id:** `P-5B3CD0C49C`
- **Title:** Separation Anxiety: The Core of Attachment and Separation-Individuation
- **Authors:** Diamond, Diana (2024) · **Venue:** The Psychoanalytic Study of the Child
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Compares separation anxiety in Bowlby's attachment theory and Mahler's separation-individuation theory. It then reviews recent work treating separation anxiety as a transdiagnostic risk factor that contributed to the DSM-5 diagnosis.
```

### Paper 9/44 — `P-DF2298C256`
- **paper_id:** `P-DF2298C256`
- **Title:** Genetic and environmental contributions to separation anxiety: a meta-analytic approach to twin data
- **Authors:** Scaini, Simona (2012) · **Venue:** Depression and Anxiety
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Pooling 18 cohorts and 31,859 subjects, genetic factors explained 43% and shared environment 17% of individual differences. Heritability was higher in females (.52) than males (.26).
```

### Paper 10/44 — `P-D64A0A1CC2`
- **paper_id:** `P-D64A0A1CC2`
- **Title:** Risk for Separation Anxiety Disorder Among Girls: Paternal Absence, Socioeconomic Disadvantage, and Genetic Vulnerability
- **Authors:** Nikole J. Cronk, Wendy S. Slutske, Pamela A. F. Madden, Kathleen Keenan Bucholz et al. (2004) · **Venue:** Journal of Abnormal Psychology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 59 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The authors examined genetic and environmental influences, including the contributions of 2 measured aspects of the shared environment of twins (paternal absence, socioeconomic disadvantage) on the development of mother-reported separation anxiety disorder (SAD) history in a sample of 1,887 female twin pairs. Four different symptom categories of SAD were considered. Results revealed that all 4 SAD symptom categories were significantly heritable, whereas the contribution of shared environmental influences to the variation in risk was significant for only 2 of the 4 SAD categories. Paternal absence was found to have an important influence in vulnerability for SAD, whereas the effect of socioeconomic disadvantage was less robust. Evidence for race differences in the etiology of SAD was not found.
```

### Paper 11/44 — `P-A3788C4762`
- **paper_id:** `P-A3788C4762`
- **Title:** Looking for balance between promoting adult separation anxiety disorder and overlooking it
- **Authors:** Vladan Starčević (2013) · **Venue:** Australian & New Zealand Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that a pathological form of separation anxiety does not by itself imply a distinct disorder. It adds that symptom overlap with panic disorder and agoraphobia may account for some of the high co-occurrence. Only an excerpt was seen.
```

### Paper 12/44 — `P-804DDB2584`
- **paper_id:** `P-804DDB2584`
- **Title:** Separation anxiety disorder: Lumping or splitting?
- **Authors:** Paul Terence Dignam (2013) · **Venue:** Australian & New Zealand Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Responds to the Starcevic and Marnane-Silove exchange on categorising separation anxiety as a discrete disorder, and compares it with other contested DSM-5 categories. Only an excerpt was seen, not the full text.
```

### Paper 13/44 — `P-F9B67FA5AC`
- **paper_id:** `P-F9B67FA5AC`
- **Title:** Let’s not abandon separation anxiety disorder in adulthood
- **Authors:** Derrick M. Silove, Vijaya L Manicavasagar (2013) · **Venue:** Australian & New Zealand Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Replies to the sceptics that comorbidity is similar to that of several other anxiety disorders and that removing the age restriction simplifies the nosology. Only an excerpt was seen.
```

### Paper 14/44 — `P-97EC6A288C`
- **paper_id:** `P-97EC6A288C`
- **Title:** Separation anxiety: at the neurobiological crossroads of adaptation and illness
- **Authors:** Battaglia, Marco (2015) · **Venue:** Dialogues in Clinical Neuroscience
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Treats the disorder as an exaggerated form of an evolved adaptive response. It combines epidemiological, genetic and animal evidence to explain links between early separation anxiety and later health problems.
```

### Paper 15/44 — `P-4F36E31F64`
- **paper_id:** `P-4F36E31F64`
- **Title:** A Cross-Cultural Comparison of Parental Perceptions of Childhood Separation Anxiety Disorder Symptoms and Likelihood to Seek Help
- **Authors:** Nguyen, Sarah-Anne (2018) · **Venue:** Journal of Cross-Cultural Psychology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Among 108 Caucasian and Asian parents, ratings of pathology were similar. Caucasian parents reported being more likely to seek help, and acculturation was not a significant predictor. (An empirical vignette study; no matching study-type value exists.)
```

### Paper 16/44 — `P-1A5160E6F9`
- **paper_id:** `P-1A5160E6F9`
- **Title:** Separation anxiety in adulthood: A phenomenological investigation
- **Authors:** Manicavasagar, V. (1997) · **Venue:** Comprehensive Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Forty-four volunteers had semistructured interviews and 36 met criteria for a putative adult diagnosis. One third reported first onset in adulthood, and only six (17%) had dependent personality disorder. Phenomenology here means descriptive psychopathology.
```

### Paper 17/44 — `P-8A6C7C4F69`
- **paper_id:** `P-8A6C7C4F69`
- **Title:** Adult separation anxiety disorder among war‐affected Bosnian refugees: Comorbidity with PTSD and associations with dimensions of trauma
- **Authors:** Derrick M. Silove, Shakeh Momartin, Claire Marnane, Zachary Steel et al. (2010) · **Venue:** Journal of Traumatic Stress
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with ptsd)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 109 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Among 126 Bosnian refugees in Australia, the adult disorder was associated with PTSD but not with complicated grief or depression. Its link with traumatic loss was weak and nonspecific.
```

### Paper 18/44 — `P-766E163860`
- **paper_id:** `P-766E163860`
- **Title:** A transdiagnostic, dimensional classification of anxiety shows improved parsimony and predictive noninferiority to DSM
- **Authors:** Stade EC, DeRubeis RJ, Ungar L, Ruscio AM (2023) · **Venue:** Journal of psychopathology and clinical science
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Transdiagnostic / cross-disorder study covering multiple conditions)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 2 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The current conceptualization of anxiety in the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition (DSM-5) – which includes 11 anxiety disorders plus additional anxiety-related conditions – does not align with accumulating evidence that anxiety is transdiagnostic and dimensional in nature. Transdiagnostic dimensional anxiety models have been proposed, yet they measure anxiety at either a very broad (e.g., “anxiety”) or very narrow (e.g., “performance anxiety”) level, overlooking intermediate properties of anxiety that cut across DSM disorders. Using indicators from a well-validated semi-structured interview of anxiety-related disorders, we constructed intermediate-level transdiagnostic dimensions representing the intensity, avoidance, pervasiveness, and onset of anxiety. We captured these content-agnostic dimensions in a sample representing varying levels and forms of anxiety (N = 268), including individuals with generalized anxiety disorder, social anxiety disorder, panic disorder, agoraphobia, specific phobia, separation anxiety disorder, posttraumatic stress disorder, and obsessive-compulsive disorder (n = 205) and individuals with no psychopathology (n = 63). In preregistered analyses, our dimensional anxiety model showed noninferiority to DSM-5 diagnoses in predicting concurrent and prospective measures of anxiety-related impairment, anxiety vulnerabilities, comorbid depression, and suicidal ideation. These results held regardless of whether the dimensions were combined into a single composite or retained as separate components. Our transdiagnostic dimensional model offers meaningful gains in parsimony over DSM, with no loss of predictive power. This project provides a methodological framework for the empirical evaluation of other transdiagnostic dimensional models of psychopathology that have been proposed as alternatives to the DSM.

A TRANSDIAGNOSTIC MODEL OF ANXIETY FOCUSING ON CONTENT-AGNOSTIC, INTERMEDIATE DIMENSIONS:
Paralleling efforts to identify key dimensions for characterizing and managing depression at the intermediate level of specificity (e.g., Klein, 2008), Ruscio (2019) identified four content-agnostic dimensions that cut across the anxiety disorders: intensity, avoidance, pervasiveness, and course. Each of these dimensions is orthogonal to the DSM-5 anxiety disorders and has empirical support for characterizing anxiety pathology. First, evidence for a dose-response relationship between anxiety symptoms and outcomes hints that the intensity of anxiety may be one of its core features (Kessler et al., 2006; Ruscio et al., 2007, 2008). Intensity is also the most common feature assessed by anxiety measures, recognizing that the magnitude of fear and anxiety varies widely across individuals and is a major determinant of clinical severity and impairment. Second, avoidance of the feared stimulus has long been recognized as a cardinal feature and key maintaining factor for anxiety (Lang, 1968; Mowrer, 1960a, 1960b). The extent of avoidance is critical in determining the level of functional impairment and in informing treatment planning (Arnaudova et al., 2017). Third, outcomes worsen monotonically with number of fears (McTeague & Lang, 2012; Ruscio et al., 2008) and number of comorbid anxiety disorders (Kroenke et al., 2007). This implies that the pervasiveness of anxiety – that is, the range of stimuli and situations that are feared – is an important individual difference and determinant of impairment. Lastly, although temporal features have received less attention for anxiety than for episodic conditions like depression (Klein, 2008), we explored the utility of including temporal information in our model. Age of onset is an important marker of illness severity and prognosis for psychopathology in general (e.g., de Girolamo et al., 2012) and for anxiety in particular (e.g., Ramsawh et al., 2011). Thus, we used onset to operationalize the course dimension in our model of anxiety.

THE CURRENT STUDY:
Past evidence for these four dimensions is promising, but indirect. Given the costs associated with shifting to a new classification model (First, 2005), empirical evaluation is needed,
```

### Paper 19/44 — `P-A25FC43998`
- **paper_id:** `P-A25FC43998`
- **Title:** Development and Preliminary Evaluation of a 1-Week Summer Treatment Program for Separation Anxiety Disorder
- **Authors:** Santucci LC, Ehrenreich JT, Trosper SE, Bennett SM et al. (2009) · **Venue:** Cognitive and behavioral practice
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Separation Anxiety (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 18 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Numerous clinical trials have demonstrated the efficacy of cognitive behavior therapy (CBT) for the treatment of childhood Separation Anxiety Disorder (SAD) and other anxiety disorders (Velting, Setzer, & Albano, 2004), yet additional research may still be needed to better access and engage anxious youth (Kendall, Suveg, & Kingery, 2006). In this study, we investigated the acceptability and preliminary utility of a group cognitive-behavioral intervention for school-aged girls with SAD provided within an intensive, 1-week setting. The development of the proposed treatment strategy, a 1-week summer treatment program, was predicated on evidence supporting the need for childhood treatments that are developmentally sensitive, allow for creative application of intervention components, incorporate a child’s social context, and ultimately establish new pathways for dissemination to the community. The summer treatment program for SAD was pilot-tested using a case-series design with 5 female children, aged 8 to 11, each with a principal diagnosis of SAD. For 4 of the 5 participants, treatment gains were evidenced by changes in diagnostic status, significant reductions in measures of avoidance, and improvements on self- and parent-report measures of anxiety symptomology. Specifically, severity of SAD symptoms decreased substantially at posttreatment for each participant and, 2 months following treatment, none of the participants met diagnostic criteria for the disorder. A fifth participant experienced substantive improvement in diagnostic status prior to the onset of treatment and, though she evidenced continued improvements following treatment, the role of the intervention in such improvements is less clear.

METHOD:
ParticipantsOverview of Sample CharacteristicsThe summer treatment program for SAD was pilot tested with five female children1, aged 8 to 11, each with a principal diagnosis of SAD. Four of the participants were Caucasian and 1 participant was Latina. An average family income of over $100,000 was reported (see Table 2 for a description of participant characteristics). The education level of the parents was also quite high, ranging from bachelor’s degree to doctorate. None of the participants were prescribed any psychotropic medications at any point during the study. Three of the participants received some degree of previous psychological treatment; however, in each case, SAD symptomology and interference remained at a clinical level prior to enrollment in the summer treatment program. Within this case-series design, participants were assigned to varying waitlist periods (1 to 6 weeks prior to group treatment onset) based on point of entry into the study.Inclusion and Exclusion CriteriaChildren were eligible for participation in the study if they were (a) female; (b) between 8 and 12 years of age; (c) assigned a diagnosis of principal or co-principal SAD based on DSM-IV criteria. It was decided that only females would be included at this stage in treatment development. This choice was a pragmatic one, as treatment involved a therapeutic sleepover for which a single gender group would be most acceptable to parents and participants, as well as a method of enhancing group cohesion (Marziali et al., 1997). The age range of 8 to 12 was chosen largely because another study was concurrently underway within our clinic for separation-anxious youth under age 8. Due to the difficulty of recruiting participants to both studies simultaneously, we chose not to greatly overlap the age range of our two samples. From a different, yet also pragmatic point of view, the authors felt sleepover away from parents might not be an appropriate expectation for children under the age of 7 or acceptable to their parents, while the interactive, creative tone set forth by the program might not be well-suited for more mature adolescents. Finally, while several controlled studies have demonstrated the efficacy of CBT for anxiety disorders in children and adolescents (e.g., Barrett, Dadds, & Rapee, 1996; Kendall, 1994; Kendall et al., 1997), the majority of these investigations have excluded youth under the age of 7. Thus, we chose this age ran
```

### Paper 20/44 — `P-635D2E37BC`
- **paper_id:** `P-635D2E37BC`
- **Title:** The separation anxiety hypothesis of panic disorder revisited: a meta-analysis
- **Authors:** Kossowsky J, Pfaltz MC, Schneider S, Taeymans J et al. (2013) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Separation Anxiety (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 77 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Evidence suggests that childhood separation anxiety disorder may be associated with a heightened risk for the development of other disorders in adulthood. The authors conducted a meta-analysis to examine the relationship between childhood separation anxiety disorder and future psychopathology. Method PubMed, PsycINFO, and Embase were searched for studies published through December 2011. Case-control, prospective, and retrospective cohort studies comparing children with and without separation anxiety disorder with regard to future panic disorder, major depressive disorder, any anxiety disorder, and substance use disorders were included in the analysis. Effects were summarized as pooled odds ratios in a random-effects model. Results Twenty-five studies met all inclusion criteria (14,855 participants). A meta-analysis of 20 studies indicated that children with separation anxiety disorder were more likely to develop panic disorder later on (odds ratio=3.45; 95% CI=2.37-5.03). Five studies suggested that a childhood diagnosis of separation anxiety disorder increases the risk of future anxiety (odds ratio=2.19; 95% CI=1.40-3.42). After adjusting for publication bias, the results of 14 studies indicated that childhood separation anxiety disorder does not increase the risk of future depression (odds ratio=1.06; 95% CI=0.78-1.45). Five studies indicated that childhood separation anxiety disorder does not increase the risk of substance use disorders (odds ratio=1.27; 95% CI=0.80-2.03). Of the subgroup analyses performed, differences in comparison groups and sample type significantly affected odds ratio sizes. Conclusions A childhood diagnosis of separation anxiety disorder significantly increases the risk of panic disorder and any anxiety disorder. These results support a developmental psychopathology conceptualization of anxiety disorders.
```

### Paper 21/44 — `P-F98F3A494A`
- **paper_id:** `P-F98F3A494A`
- **Title:** Prevalence and Phenomenology of Anxiety in Preschool-Aged Children with Autism Spectrum Disorder
- **Authors:** Chan N, Fenning RM, Neece CL (2023) · **Venue:** Research on child and adolescent psychopathology
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (autism spectrum disorder) with secondary mention)
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Individuals with autism spectrum disorder (ASD) are at a higher risk for developing co-occurring anxiety symptoms and diagnosable anxiety disorders compared to children with neurotypical development (NTD). The objective of the current study was to characterize the prevalence and phenomenology of anxiety in preschool-aged children with ASD. Our sample consisted of preschoolers (M = 52.8 months, SD = 10.8 months) with ASD (n = 77, 66% with co-occurring intellectual disability, ID) and NTD (n = 55). We employed multi-method (questionnaire and semi-structured diagnostic interview) and multi-informant (parent- and teacher-report) assessments of anxiety. Children with ASD were significantly more likely to meet criteria for an anxiety disorder than children with NTD. Over 70% of our sample with ASD met DSM-5 criteria for an anxiety disorder, with Specific Phobia and Separation Anxiety Disorder being the most prevalent. A range of specific fears was endorsed in the group with ASD, many of which overlapped with ASD symptoms. Parents, but not teachers, also reported greater anxiety symptoms for children with ASD relative to the comparison sample. Prevalence and phenomenology of anxiety in our sample with ASD generally did not differ between those with and without co-occurring ID, with the exception of higher rates of generalized anxiety in those without ID. Results showed poor concordance between parent questionnaires and a semi-structured diagnostic interview in detecting clinically-elevated anxiety in children with ASD. Implications for clinical practice and research are discussed.
```

### Paper 22/44 — `P-8C29FD02AE`
- **paper_id:** `P-8C29FD02AE`
- **Title:** The Adult Separation Anxiety Questionnaire (ASA-27): reliability of the German translation, factor structure, and concurrent validity with anxiety sensitivity and agoraphobic cognition
- **Authors:** Seuling PD, Gottschalk MG, Vietz M, Lueken U et al. (2025) · **Venue:** Der Nervenarzt
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Separation Anxiety (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Separation anxiety disorder (SEPAD) is characterized by pronounced fear or anxiety concerning separation from attachment figures. Despite its high lifetime prevalence, adult SEPAD often remains undetected due to a lack of diagnostic tools in multiple languages. The Adult Separation Anxiety Questionnaire (ASA-27) is a key instrument for assessing symptoms of SEPAD in adults. However, no validated German version is available. Objectives This study addressed the translation and validation of the ASA-27 in a German-speaking population to introduce the first German questionnaire assessing SEPAD. Materials and methods A consecutive forward and backward translation was conducted. Reliability and validity of the German ASA-27 against several established anxiety-related psychometric scores were assessed in a large sample of 1520 healthy participants. Results Results revealed robust internal consistency (Cronbach's α = 0.87) and a factor structure explaining 49.7% of variations in answers. Concurrent validity was confirmed through significant correlations with established anxiety measures. Younger age and female sex were positively correlated with ASA-27 scores. Conclusion The German ASA-27 constitutes a promising diagnostic tool for adult SEPAD with sound psychometric properties and a coherent factor structure, offering a structured and reliable assessment of SEPAD and its dimensional evaluation in German-speaking populations.
```

### Paper 23/44 — `P-25C26B6D21`
- **paper_id:** `P-25C26B6D21`
- **Title:** Are you gonna leave me? Separation anxiety is associated with increased amygdala responsiveness and volume
- **Authors:** Redlich R, Grotegerd D, Opel N, Kaufmann C et al. (2015) · **Venue:** Social cognitive and affective neuroscience
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 54 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The core feature of separation anxiety is excessive distress when faced with actual or perceived separation from people to whom the individual has a strong emotional attachment. So far little is known about the neurobiological underpinnings of separation anxiety. Therefore, we investigated functional (amygdala responsiveness and functional connectivity during threat-related emotion processing) and structural (grey matter volume) imaging markers associated with separation anxiety as measured with the Relationship Scale Questionnaire in a large sample of healthy adults from the Münster Neuroimaging Cohort (N = 320). We used a robust emotional face-matching task and acquired high-resolution structural images for morphometric analyses using voxel-based morphometry. The main results were positive associations of separation anxiety scores with amygdala reactivity to emotional faces as well as increased amygdala grey matter volumes. A functional connectivity analysis revealed positive associations between separation anxiety and functional coupling of the amygdala with areas involved in visual processes and attention, including several occipital and somatosensory areas. Taken together, the results suggest a higher emotional involvement in subjects with separation anxiety while watching negative facial expressions, and potentially secondary neuro-structural adaptive processes. These results could help to understand and treat (adult) separation anxiety.
```

### Paper 24/44 — `P-60BBC87CBA`
- **paper_id:** `P-60BBC87CBA`
- **Title:** Separation Anxiety-An Unseen Cause for Development of Abnormal Oral and Paraoral Habits and Malocclusion: A Review of Literature and Report of Two Cases
- **Authors:** Dhote VS, Dharmadhikari PM, Bahadure RN, Thosar NR et al. (2021) · **Venue:** International journal of clinical pediatric dentistry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `developmental_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractA child's overall well-being depends on its mutual relationship with the caregiver and social environment. Its attachment with the caregiver forms an emotional bond at six months to two years of age. Separation anxiety refers to fear of separation from the attachment figure. In some neglected children in early age of attachment formation, symptoms of separation anxiety persist and they may show debilitating nervous behaviors during growth. It thus becomes an unseen cause of psychological problem and development of abnormal oral habits occlusal dysfunctions and further psychological problems. Oral habits being learnt patterns of muscle contraction are displayed for release of mental tension due to fear and anxiety often associated with anger, hunger, sleep, tooth eruption and fear. Pediatric dentist plays an important role in patient education through anticipatory guidance. Proper diagnosis and early interception of oral habits as a result of separation anxiety disorder can prevent occlusal disturbances in children. The present paper includes review of literature along with the management of two cases of separation anxiety as an unseen cause of development of unique socially unacceptable abnormal oral and paraoral habits and resultant malocclusion.How to cite this article: Dhote VS, Dharmadhikari PM, Bahadure RN, et al. Separation Anxiety—An Unseen Cause for Development of Abnormal Oral and Paraoral Habits and Malocclusion: A Review of Literature and Report of Two Cases. Int J Clin Pediatr Dent 2021;14(S-2):S199-S205.

INTRODUCTION:
Separation anxiety refers to excessive fear about separation from an attachment figure. It is a developmentally appropriate reaction of distress to separation of the caregiver during infancy and is crucial to the child's psychological development.1 In some neglected children in early age of attachment formation, symptoms of separation anxiety persist and they may show debilitating nervous behaviors during growth. It thus becomes an unseen cause of psychological problem and development of abnormal oral habits occlusal dysfunctions and further psychological problems.2 Early separation has been clearly linked to insecure attachment and concomitant mental health problems. It is mostly related to attachment loss.3 If the separation period is extended for more than a month before age five, the child will show definite symptoms of personality disorder in adolescence and adulthood.4 If not controlled by responsive parenting it may culminate into separation anxiety disorder.5 Behavioral problems result from anxious reactions. Many times child may get indulged into obsessive compulsive behavior that emerge abnormal nervous habits like trichotillomania. Child may also develop abnormal oral and paraoral habits leading to malocclusion. Oral habits are learned patterns of muscle contraction with a very complex nature. They are often associated with anger, hunger, sleep, tooth eruption and fear. Sometimes oral habits are displayed for release of mental tension. These can be non-nutritive sucking like thumb, finger, pacifier and/or tongue, lip biting, and bruxism and result in damage of dentoalveolar structures. The present article reports two such cases of children affected by separation anxiety and subsequent development of unique combination of abnormal nervous habits of excoriation and trichotillomania with oral habits and their effects on developing malocclusion. The abnormal oral habits are successfully managed with appropriate treatment plan (Fig. 1).Figs 1A to F(A) Hand-sucking habit; (B) Scar mark on forearm; (C) Open bite with tongue thrust; (D) Fixed modified habit-breaking appliance with Quad-helix; (E) Intraoral view of fixed modified habit breaking appliance with Quad-helix; (F) Reduced open bite after habit breaking; (G) Mamelons present on axillary and mandibular anterior teeth

REVIEW OF SEPARATION ANXIETY AND DEVELOPMENT OF ABNORMAL ORAL HABITS:
Child Birth and ParentingArrival of a new baby brings joy and a sense of responsibility on parents. A child's birth starts a life-long process of mutual adaptation between the child, caregivers and social environment and their relatio
```

### Paper 25/44 — `P-9DD3BDE87F`
- **paper_id:** `P-9DD3BDE87F`
- **Title:** Duplication of GTF2I results in separation anxiety in mice and humans
- **Authors:** Mervis CB, Dida J, Lam E, Crawford-Zelli NA et al. (2012) · **Venue:** American journal of human genetics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 67 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Duplication (dup7q11.23) and deletion (Williams syndrome) of chromosomal region 7q11.23 cause neurodevelopmental disorders with contrasting anxiety phenotypes. We found that 30% of 4- to 12-year-olds with dup7q11.23 but fewer than 5% of children with WS or in the general population met diagnostic criteria for a separation-anxiety disorder. To address the role of one commonly duplicated or deleted gene in separation anxiety, we compared mice that had varying numbers of Gtf2i copies. Relative to mouse pups with one or two Gtf2i copies, pups with additional Gtf2i copies showed significantly increased maternal separation-induced anxiety as measured by ultrasonic vocalizations. This study links the copy number of a single gene from 7q11.23 to separation anxiety in both mice and humans, highlighting the utility of mouse models in dissecting specific gene functions for genomic disorders that span many genes. This study also offers insight into molecular separation-anxiety pathways that might enable the development of targeted therapeutics.
```

### Paper 26/44 — `P-F3E00FF4D5`
- **paper_id:** `P-F3E00FF4D5`
- **Title:** Prevalence and correlates of estimated DSM-IV child and adult separation anxiety disorder in the National Comorbidity Survey Replication
- **Authors:** Shear K, Jin R, Ruscio AM, Walters EE et al. (2006) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Separation Anxiety (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 152 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Despite its inclusion in DSM-IV, little is known about the prevalence or correlates of adult separation anxiety disorder or its relationship to the childhood disorder. Results of the first epidemiological study of adult separation anxiety disorder, to the authors' knowledge, and its relationship to childhood separation anxiety disorder are presented. Method Data were from the National Comorbidity Survey Replication (NCS-R), a nationally representative survey of U.S. households. A fully structured, lay-administered diagnostic interview assessed a wide range of DSM-IV disorders, including separation anxiety disorder. No independent clinical validation was obtained of the assessment. Results Lifetime prevalence estimates of childhood and adult separation anxiety disorders were 4.1% and 6.6%, respectively. Approximately one-third of the respondents who were classified as childhood cases (36.1%) had an illness that persisted into adulthood, although the majority classified as adult cases (77.5%) had first onset in adulthood. The assessment of separation anxiety disorder in the NCS-R was comorbid with other NCS-R or DSM-IV disorders and associated with severe role impairment in roughly half of the comorbid cases and one-fourth of the pure cases. The majority of people with estimated adult separation anxiety disorder are untreated, even though many obtain treatment for comorbid conditions. Conclusions Criteria for adult separation anxiety disorder should be refined in future editions of DSM because the disorder is likely to be much more common in adults than previously recognized. Research is needed to develop and evaluate treatments that take into consideration its high comorbidity with other DSM-IV disorders.
```

### Paper 27/44 — `P-2B4A899925`
- **paper_id:** `P-2B4A899925`
- **Title:** Oxytocin Levels in Children with Separation Anxiety and Their Mothers before and after Treatment
- **Authors:** Üstün NSG, Gümüş ŞN, Soylu N (2023) · **Venue:** Clinical psychopharmacology and neuroscience : the official scientific journal of the Korean College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Separation Anxiety (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The purpose of this study was to compare the plasma oxytocin levels of children with separation anxiety disorder (SAD) and their mothers with those of healthy controls and to examine the relationship between oxytocin levels and changes in anxiety three months after treatment. Methods Thirty children aged 6-12 years with SAD, 30 healthy children, and mothers of both groups were included in the study. All cases were evaluated with semi-structured interview and Clinical Global Impression Scale. All cases and mothers of both groups filled out scales to determine various psychological variables (anxiety, depression, and attachment). The patient group children were re-evaluated with their mothers after three months, following treatment. Plasma oxytocin levels were evaluated from both groups and their mothers before and after treatment. Results The plasma oxytocin levels of mothers of children with SAD were significantly lower than those of the controls and increased significantly three months after their children were treated. No difference was found between the plasma oxytocin levels of children with SAD and the control group, and these children's levels decreased significantly after treatment. A positive correlation was found between changes in the plasma oxytocin levels of children with SAD and the change in anxiety scores. Conclusion Our results show that the change in plasma oxytocin levels in both children and mothers after treatment suggests that oxytocin may be important in the etiology of SAD.
```

### Paper 28/44 — `P-E3D5FE2E96`
- **paper_id:** `P-E3D5FE2E96`
- **Title:** Factors Affecting Separation Anxiety Disorder in Adolescent Earthquake Survivors: The Case of Kahramanmaraş Earthquakes (2023)
- **Authors:** Kiymis I, Dogan AA (2025) · **Venue:** Disaster medicine and public health preparedness
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `public_health` | **Track:** `critical_lived_heterodox` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The Kahramanmaras Earthquakes (2023) are the largest and most devastating earthquakes in the history of the Republic. The effects of these earthquakes are particularly deeply felt among younger generations and trigger various psychological factors. Therefore, the aim of this study is to measure the levels of post-traumatic stress disorder (PTSD), social phobia (SP), generalized anxiety disorder (GAD), and depression on separation anxiety disorder (SAD) among adolescent earthquake survivors affected by the Kahramanmaras Earthquakes (2023). Methods In the study, the data were obtained using a survey method. A total of 605 adolescent earthquake survivors exposed to the Kahramanmaras earthquakes were reached. The research was analyzed using structural equation modeling (SEM). Results Surprisingly, according to the research findings, there was no significant and positive relationship between SP (β = -0.006, P > 0.05) and Depression (β = -0.117, P > 0.05) on SAD. Conclusions Consequently, while PTSD and GAD had significant and positive effects on SAD in those adolescent earthquake survivors affected by the Kahramanmaras Earthquakes (2023), SP and Depression did not have significant and positive effects on SAD. Therefore, it is recommended that future studies examine the effects of SP and Depression on SAD more comprehensively and in detail through qualitative research.
```

### Paper 29/44 — `P-9ACA0F51E7`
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

### Paper 30/44 — `P-32C2E8125C`
- **paper_id:** `P-32C2E8125C`
- **Title:** Adult separation anxiety disorder: The human-animal bond
- **Authors:** Dowsett E, Delfabbro P, Chur-Hansen A (2020) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The introduction of an adult onset Separation Anxiety Disorder in the DSM-V recognises that separation anxiety can occur at any stage across the lifespan. In this paper, we examine whether adult separation anxiety, which is known to occur when people are apart from other people close to them, can also develop when people are separated from animal companions. The social and individual psychological correlates of this reported phenomenon are examined. Methods Participants (N = 313, aged 18-76, M = 41.89 years), completed demographic information and questionnaires measuring separation anxiety from companion animals and humans, attachment towards companion animals and humans, and social support. Results Significant positive relationships were observed between separation anxiety from humans, people substitution and separation anxiety from animals. Participants with greater separation anxiety from animals also reported less social support and greater attachment anxiety involving humans. People substitution was also positively related to greater animal-related separation anxiety. Associations were generally weaker when cats were identified as the principal companion animal. Participants without children reported significantly less attachment-related avoidance (human); less perceived social support; greater people substitution; and, greater separation anxiety towards companion animals. Separation anxiety from humans, attachment avoidance, and attachment anxiety accounted for 41% of variance in separation anxiety from animals. Limitations The correlational design does not allow the investigation of causal associations. Conclusions A strong, positive relationship was observed between human-related separation anxiety and animal-related separation anxiety, which was significantly stronger for people with lower levels of social support.
```

### Paper 31/44 — `P-BC865C2B2F`
- **paper_id:** `P-BC865C2B2F`
- **Title:** Exploring the Impact of Family Separation on Refugee Mental Health: A Systematic Review and Meta-narrative Analysis
- **Authors:** Ali-Naqvi O, Alburak TA, Selvan K, Abdelmeguid H et al. (2023) · **Venue:** The Psychiatric quarterly
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Separation Anxiety (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The refugee crisis is spreading rapidly, with the number of global refugees this decade doubling in comparison to the last, leading to further concern regarding asylum policies and their psychological impacts. The aim of this systematic review is to further emphasize the correlation between familial separation and the risk of mental health disorders in refugees. This particular review uses quantitative and qualitative data sourced from a variety of countries to comparatively view the mental health status of approximately 8,737 refugees ages 15 and older. This was done to determine if familial separation could potentially impact their overall quality of life. As a result, separation from one's family was found to be correlated with symptoms of posttraumatic stress disorder, depression, anxiety, adult separation anxiety disorder, intermittent explosive disorder, and more. Studies reported a high variance in the prevalence of mental health disorders when models were adjusted for family separation. Methods to improve asylum procedure and mental health services for refugees is taken into consideration.
```

### Paper 32/44 — `P-3A4F1DB72D`
- **paper_id:** `P-3A4F1DB72D`
- **Title:** Dysfunctional cognitions in children with social phobia, separation anxiety disorder, and generalized anxiety disorder
- **Authors:** Bögels SM, Zigterman D (2000) · **Venue:** Journal of abnormal child psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside social phobia)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 122 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
According to cognitive theories of anxiety, anxious adults interpret ambiguous situations in a negative way: They overestimate danger and underestimate their abilities to cope with danger. The present study investigated whether children with social phobia, separation anxiety disorder, and generalized anxiety disorder have such a bias, compared to a clinical and a normal control group. Children were exposed to stories in which ambiguous situations were described, and asked to give their interpretations, using open and closed responses. Results showed that anxious children reported more negative cognitions than control children. However, anxious children did not overestimate danger on the free responses, but they did judge the situations as more dangerous on the closed responses. Anxious children had lower estimations of their own competency to cope with danger than the control groups on both open and closed responses. The results indicate that children with anxiety disorders have dysfunctional cognitions about ambiguous situations.
```

### Paper 33/44 — `P-03C70D4CB9`
- **paper_id:** `P-03C70D4CB9`
- **Title:** Oxytocin response to youth-mother interactions in clinically anxious youth is associated with separation anxiety and dyadic behavior
- **Authors:** Lebowitz ER, Silverman WK, Martino AM, Zagoory-Sharon O et al. (2017) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 30 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Anxiety disorders are common in youth and cause significant distress and impairment to the individual and family. Oxytocin (OT), a nine amino acid peptide, is implicated in anxiety regulation and modulation of close interpersonal and attachment behavior. Anxiety disorders have been linked to low levels of salivary OT in youth. Research has also linked oxytocinergic functioning to social support, warm contact, and bonding, and indicated that contact with attachment figures stimulates OT response. We examined OT response to a brief, positive youth-mother interaction in clinically anxious youth. We investigated whether quality of the youth-mother interaction as well as the presence of particular anxiety disorders, are associated with youth OT response. Method Salivary OT from 41 youth with primary DSM-5 anxiety disorders was assayed before and after a 7-min youth-mother interaction that was later systematically coded by two reliable coders. Youth and mothers also completed rating scales of youth anxiety symptoms. Results Affective touch, maternal sensitivity, maternal intrusiveness, youth engagement, and youth initiative all contributed significantly to predicting youth OT response. Repeated measures analyses showed that when affective touch was high youth had greater OT response. OT response was positively associated with the presence of separation anxiety disorder (SAD) and with child ratings of separation anxiety. Conclusions The findings highlight the importance of maternal and dyadic behavior patterns to oxytocinergic response in clinically anxious youth, shed light on the association between OT and SAD, and point to possible intervention strategies.
```

### Paper 34/44 — `P-59C001346B`
- **paper_id:** `P-59C001346B`
- **Title:** Attachment Style and Its Relationships with Early Memories of Separation Anxiety and Adult Separation Anxiety Symptoms among Emerging Adults
- **Authors:** Bassi G, Mancinelli E, Spaggiari S, Lis A et al. (2022) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Emerging adulthood concerns the transition from adolescence to adulthood. It foresees the separation from the family and the creation of new significant relationships, whereby specific attachment styles might be triggered when facing these challenges. The present study investigates the influence of retrospective memories associated with childhood separation anxiety symptoms upon emerging adults' romantic avoidant vs. anxious attachment styles including adult separation anxiety symptoms as mediators. Age and gender were included as covariates. A community sample of N = 394 Italian emerging adults (Mage = 23.64, SD = 4.00, 70% females) completed self-report measures. The results showed that the participants presented a greater anxious attachment rather than an avoidant attachment style. Moreover, both adult separation anxiety and the memories of early separation anxiety were positively and significantly associated with anxious attachment and not with avoidant attachment. A mediation model conducted and focused on anxious attachment showed that, although not directly associated, child separation anxiety did show a significant positive indirect effect on anxious attachment as mediated by adult separation anxiety symptoms. Thus, the findings highlighted the influence of adult separation anxiety symptoms and retrospective childhood memories of separation anxiety upon anxious adult romantic attachment, yet not on avoidant attachment style. Clinical implications are discussed and suggestions for future research are provided.
```

### Paper 35/44 — `P-B34390FC54`
- **paper_id:** `P-B34390FC54`
- **Title:** Childhood separation anxiety disorder and adult onset panic attacks share a common genetic diathesis
- **Authors:** Roberson-Nay R, Eaves LJ, Hettema JM, Kendler KS et al. (2012) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 42 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Childhood separation anxiety disorder (SAD) is hypothesized to share etiologic roots with panic disorder. The aim of this study was to estimate the genetic and environmental sources of covariance between childhood SAD and adult onset panic attacks (AOPA), with the primary goal to determine whether these two phenotypes share a common genetic diathesis. Methods Participants included parents and their monozygotic or dizygotic twins (n = 1,437 twin pairs) participating in the Virginia Twin Study of Adolescent Behavioral Development and those twins who later completed the Young Adult Follow-Up (YAFU). The Child and Adolescent Psychiatric Assessment was completed at three waves during childhood/adolescence followed by the Structured Clinical Interview for DSM-III-R at the YAFU. Two separate, bivariate Cholesky models were fit to childhood diagnoses of SAD and overanxious disorder (OAD), respectively, and their relation with AOPA; a trivariate Cholesky model also examined the collective influence of childhood SAD and OAD on AOPA. Results In the best-fitting bivariate model, the covariation between SAD and AOPA was accounted for by genetic and unique environmental factors only, with the genetic factor associated with childhood SAD explaining significant variance in AOPA. Environmental risk factors were not significantly shared between SAD and AOPA. By contrast, the genetic factor associated with childhood OAD did not contribute significantly to AOPA. Results of the trivariate Cholesky reaffirmed outcomes of bivariate models. Conclusions These data indicate that childhood SAD and AOPA share a common genetic diathesis that is not observed for childhood OAD, strongly supporting the hypothesis of a specific genetic etiologic link between the two phenotypes.
```

### Paper 36/44 — `P-D70F98B9A2`
- **paper_id:** `P-D70F98B9A2`
- **Title:** Trends in psychopathology across the adolescent years: what changes when children become adolescents, and when adolescents become adults?
- **Authors:** Costello EJ, Copeland W, Angold A (2011) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 525 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Little is known about changes in the prevalence of psychiatric disorders between childhood and adolescence, and adolescence and adulthood. Methods We reviewed papers reporting prevalence rates of psychiatric disorders separately for childhood, adolescence, and early adulthood. Both longitudinal and cross-sectional papers published in the past 15 years were included. Results About one adolescent in five has a psychiatric disorder. From childhood to adolescence there is an increase in rates of depression, panic disorder, agoraphobia, and substance use disorders (SUD), and a decrease in separation anxiety disorder (SAD) and attention-deficit hyperactivity disorder (ADHD). From adolescence to early adulthood there is a further increase in panic disorder, agoraphobia, and SUD, and a further decrease in SAD and ADHD. Other phobias and disruptive behavior disorders also fall. Conclusions Further study of changes in rates of disorder across developmental stages could inform etiological research and guide interventions.
```

### Paper 37/44 — `P-301BF3FBAA`
- **paper_id:** `P-301BF3FBAA`
- **Title:** A neurobiological framework of separation anxiety and related phenotypes
- **Authors:** Schiele MA, Bandelow B, Baldwin DS, Pini S et al. (2020) · **Venue:** European neuropsychopharmacology : the journal of the European College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In the DSM-5, separation anxiety disorder (SAD) is newly classified in the chapter on anxiety, renewing research efforts into its etiology. In this narrative review, we summarize the current literature on the genetic, endocrine, physiological, neural and neuropsychological underpinnings of SAD per se, SAD in the context of panic disorder, separation anxiety symptoms, and related intermediate phenotypes. SAD aggregates in families and has a heritability of ~43%. Variants in the oxytocin receptor, serotonin transporter, opioid receptor µ1, dopamine D4 receptor and translocator protein genes have all been associated with SAD. Dysregulation of the hypothalamus-pituitary-adrenal axis, dysfunctional cortico-limbic interaction and biased cognitive processing seem to constitute further neurobiological markers of separation anxiety. Hypersensitivity to carbon dioxide appears to be an endophenotype shared by SAD, panic disorder and anxiety sensitivity. The identification of biological risk markers and its multi-level integration hold great promise regarding the prediction of SAD risk, maintenance and course, and in the future may allow for the selection of indicated preventive and innovative, personalized therapeutic interventions.
```

### Paper 38/44 — `P-3157BCE313`
- **paper_id:** `P-3157BCE313`
- **Title:** Separation anxiety in a community sample of Italian emerging adults and its relationship with dimensions of borderline personality
- **Authors:** Bassi G, Mancinelli E, Di Riso D, Lis A et al. (2021) · **Venue:** Research in psychotherapy (Milano)
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Research studies focusing on separation anxiety and its relation with other measures of anxiety and personality-relevant variables in community samples are still scarce. This study aimed to describe in a dimensional perspective the relationship between separation anxiety symptoms, anxiety levels, and personality traits in a community sample of Italian emerging adults. A sample of 260 college students [mean age (M age )=21.22, standard deviation (SD)=1.91, 79.6% females] completed the adult separation anxiety questionnaire-27 (ASA-27), the state and trait anxiety inventory-Y (STAI-Y), and the personality assessment inventory borderline scale (PAI-BOR). ASA-27 was significantly and positively correlated with the PAI borderline scale. The mediation model showed that ASA-27 influenced the PAI-BOR through trait anxiety. Clinical implications of the study for psychotherapy research are discussed.
```

### Paper 39/44 — `P-25D1BFB0D5`
- **paper_id:** `P-25D1BFB0D5`
- **Title:** Is adult separation anxiety associated with offspring risk for internalizing psychiatric problems?
- **Authors:** Finsaas MC, Klein DN (2023) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Separation Anxiety (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Awareness of adult separation anxiety (ASA) is growing, but there is a dearth of knowledge about how separation anxiety aggregates in families. We examined the intergenerational associations of separation anxiety and other forms of internalizing problems in an American community sample of 515 predominantly white children and their parents. Methods Children's separation anxiety (CSA), depression, and other anxiety disorders were modeled as latent factors using diagnoses from interviews and symptom scores from questionnaires completed by mothers, fathers, and children when children were 9 years old and again 3 years later. Parents' separation anxiety was assessed via a questionnaire and parents' other anxiety, depressive, and substance use disorders were assessed with a diagnostic interview when children were nine. Relationships between parents' and children's psychopathology were modeled using s.e.m. Results Mothers' and fathers' ASA were related to all three psychopathology factors in offspring, over and above other parental disorders, in concurrent and prospective analyses. CSA was also related to maternal depression concurrently and prospectively and to maternal anxiety prospectively. Of all paternal psychopathology variables, only ASA was significantly related to children's psychopathology in either model. Conclusions Results indicate that parental separation anxiety is an important, but non-specific, risk factor for children's psychopathology. The pathway by which this risk is transmitted may be genetic or environmental, and the observed statistical associations likely also encompass child-to-parent effects.
```

### Paper 40/44 — `P-0E71213D1F`
- **paper_id:** `P-0E71213D1F`
- **Title:** Adult Separation Anxiety and Childhood Traumas: The Mediating Role of Cognitive Distortions
- **Authors:** Colak M, Sireli O, Dayi A (2023) · **Venue:** Journal of child & adolescent trauma
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
While there are many studies on the relationship between anxiety disorders and childhood traumas in the literature, there are limited studies on the relationship between separation anxiety disorders and traumatic experiences in early life. It is widely known that trauma and negative cognitive processes are important factors in the etiology and prognosis of psychiatric disorders. In this study, it was aimed to determine the relationship between adult separation anxiety levels and childhood traumas and cognitive distortions, and to examine the mediating role of cognitive distortions in the relationship between childhood traumas and separation anxiety. A total of 366 students attending a private university were included in the study. The scales, which were converted into online questionnaires by the researchers, were sent to the students via e-mail, and were administered online. The participants were evaluated using "Adult Separation Anxiety Questionnaire", "Childhood Trauma Questionnaire", and "Cognitive Distortions Scale". The results of the study indicated that there was a positive and significant relationship between adult separation anxiety levels and childhood sexual abuse while there was no statistically significant correlation between adult separation anxiety levels and physical and emotional abuse, or physical and emotional neglect. A positive and significant relationship was found between separation anxiety levels and the sub-dimensions of cognitive distortions' self-image, self-blame, helplessness, hopelessness, and preoccupation with danger. In addition, it was determined that the helplessness and preoccupation with danger sub-dimensions of cognitive distortions had a full mediator effect on the relationship between sexual abuse and separation anxiety. Our results show that there is a positive relationship between separation anxiety disorder and childhood sexual abuse, and cognitive distortions play a mediating role between both variables.
```

### Paper 41/44 — `P-BB44F25B75`
- **paper_id:** `P-BB44F25B75`
- **Title:** Separation Anxiety and Measures of Suicide Risk Among Patients With Mood and Anxiety Disorders
- **Authors:** Pini S, Abelli M, Costa B, Martini C et al. (2021) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `epidemiological_cohort` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Separation anxiety disorder may be important when considering risk of suicide. The aim of this study was to examine the association between both childhood and adult separation anxiety (disorder) and measures of suicide risk in a large cohort of outpatients with anxiety and mood disorders. Methods The sample included 509 consecutive adult psychiatric outpatients with DSM-IV mood disorders or anxiety disorders as a principal diagnosis recruited at the Department of Psychiatry, University of Pisa, Italy, between 2015 and 2018. Suicide risk was evaluated by the Hamilton Depression Rating Scale (HDRS) item 3. Patients were classified in 2 groups: those with a score ≥ 1 and those with a score of 0 on HDRS item 3. Suicide risk was also evaluated by specific items within the Mood Spectrum, Self-Report (MOODS-SR), a questionnaire evaluating lifetime suicidal symptoms. Separation anxiety (disorder) was assessed based on the Structured Interview for Separation Anxiety Symptoms in Adulthood/Childhood (SCI-SAS-A/C), the Separation Anxiety Symptom Inventory (SASI), and the Adult Separation Anxiety Scale (ASA-27). Results Of the 509 patients, 97 had an HDRS item 3 score ≥ 1, and 412 had a score of 0. Adult separation anxiety disorder was more frequent among individuals who had suicidal thoughts (53.6%) than those who did not (39.6%) (P = .01). Dimensional separation anxiety symptoms on all scales were elevated in patients with suicidality when compared to patients without (SASI: P = .02; SCI-SAS-C: P Conclusions This study indicates a substantial role of separation anxiety in predicting suicidal thoughts, both as state-related symptoms (evaluated by HDRS item 3) and as longitudinal dimensional symptoms (as evaluated by MOODS-SR). Greater understanding of the influence of separation anxiety in patients with affective disorders may encourage personalized interventions for reducing suicide risk.
```

### Paper 42/44 — `P-40CA36C33B`
- **paper_id:** `P-40CA36C33B`
- **Title:** Depression, anxiety, and stress in polycystic ovary syndrome: understanding the impact of adult separation anxiety and uncertainty intolerance
- **Authors:** Gül Ö, Akkuş M, Akkuş F (2025) · **Venue:** BMC women's health
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `clinical_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Polycystic Ovary Syndrome (PCOS) is a common endocrine disorder affecting up to 10% of women of reproductive age, with significant physical and psychological consequences. This study aimed to investigate the prevalence of adult separation anxiety in women with PCOS. The secondary objective was to investigate the relationship between ASA (Adult Separation Anxiety) symptoms and the levels of depression, anxiety, stress, and intolerance of uncertainty. Methods This cross-sectional study included 114 women with PCOS. Participants were administered the Sociodemographic Data Form, Adult Separation Anxiety Scale (ASA-27), Depression Anxiety Stress Scale (DASS-21) and Intolerance of Uncertainty Scale (IUS-12). Data were analyzed using SPSS 22.0 with Mann-Whitney U, chi-square tests, and Spearman correlations (significance set at p Results The findings revealed that 28.9% of women with PCOS exhibited separation anxiety symptoms above the cut-off score of 25. These symptoms were significantly correlated with elevated levels of stress, anxiety, depression, and intolerance of uncertainty. Moreover, individuals with separation anxiety above the cut-off score demonstrated notably higher levels of anxiety, depression, stress, and intolerance of uncertainty compared to those below the cut-off score. They also exhibited greater rates of clinical symptoms such as weight gain, acne, and infertility, as well as higher levels of testosterone, DHEAS, and LH/FSH ratio. Conclusion Adult separation anxiety may be relatively common among women with PCOS and may be linked to both psychological distress and hormonal/metabolic characteristics.These findings suggest that considering ASA during psychological assessments of PCOS could be valuable and warrant further investigation through longitudinal research.
```

### Paper 43/44 — `P-F56343F97B`
- **paper_id:** `P-F56343F97B`
- **Title:** A self-report questionnaire for measuring separation anxiety in adulthood
- **Authors:** Manicavasagar V, Silove D, Wagner R, Drobny J (2003) · **Venue:** Comprehensive psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Separation Anxiety (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 112 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Little attention has been given to measuring symptoms of separation anxiety (SA) in adulthood. The development of an Adult Separation Anxiety Questionnaire (ASA-27) is described and compared to a previously derived Adult Separation Anxiety Semistructured Interview (ASA-SI). Principal components analysis revealed a coherent construct of SA with high internal consistency (Cronbach's alpha =.95) and sound test-retest reliability (r =.86; P <.001). A receiver operation characteristic (ROC) analysis against the semistructured interview yielded a high area under the curve index (AUC = 0.9) suggesting that the questionnaire is an adequate alternative measure of SA. Results of this study support previous research suggesting that a construct of SA may be readily measured in adults.
```

### Paper 44/44 — `P-B73B21DB7F`
- **paper_id:** `P-B73B21DB7F`
- **Title:** Early detection of paediatric and adolescent obsessive-compulsive, separation anxiety and attention deficit hyperactivity disorder using machine learning algorithms
- **Authors:** Haque UM, Kabir E, Khanam R (2023) · **Venue:** Health information science and systems
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Separation Anxiety)
- **Discipline Hint:** `developmental_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose Mental health issues of young minds are at the threshold of all development and possibilities. Obsessive-compulsive disorder (OCD), separation anxiety disorder (SAD), and attention deficit hyperactivity disorder (ADHD) are three of the most common mental illness affecting children and adolescents. Several studies have been conducted on approaches for recognising OCD, SAD and ADHD, but their accuracy is inadequate due to limited features and participants. Therefore, the purpose of this study is to investigate the approach using machine learning (ML) algorithms with 1474 features from Australia's nationally representative mental health survey of children and adolescents. Methods Based on the internal cross-validation (CV) score of the Tree-based Pipeline Optimization Tool (TPOTClassifier), the dataset has been examined using three of the most optimal algorithms, including Random Forest (RF), Decision Tree (DT), and Gaussian Naïve Bayes (GaussianNB). Results GaussianNB performs well in classifying OCD with 91% accuracy, 76% precision, and 96% specificity as well as in detecting SAD with 79% accuracy, 62% precision, 91% specificity. RF outperformed all other methods in identifying ADHD with 91% accuracy, 94% precision, and 99% specificity. Conclusion Using Streamlit and Python a web application was developed based on the findings of the analysis. The application will assist parents/guardians and school officials in detecting mental illnesses early in their children and adolescents using signs and symptoms to start the treatment at the earliest convenience.
```
