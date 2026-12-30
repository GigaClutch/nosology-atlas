# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`illness_anxiety_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/illness_anxiety_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 14 scouted landmarks) across 16 disciplines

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

# TARGET DIAGNOSIS: Illness Anxiety Disorder (`illness_anxiety_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `somatic_dissociative` | **Prevalence:** ~1.3–3.0% community
- **DSM-5-TR:** F45.21 | **ICD-11:** 6B23 | **HiTOP:** Somatoform / Internalizing
- **Summary:** Preoccupation with having or acquiring a serious illness in the absence of major somatic symptoms; placed in Somatic chapter in DSM-5-TR but OC-related chapter in ICD-11.
- **Total Corpus Surveyed:** 231 works | **Core Packet:** 44 works across 16 disciplines
- **Relevance Mix:** comorbidity_interface: 2, core_primary: 42
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Clinical Psychology: 3, Cognitive Psychology & Science: 2, Critical Psychiatry: 1, Developmental Psychology: 4, Epidemiology: 4, Genetics & Genomics: 2, History of Psychiatry: 1, Lived Experience & Mad Studies: 2, Neuroscience: 3, Phenomenology: 3, Philosophy of Psychiatry: 6, Psychiatry & Clinical Medicine: 4, Psychopharmacology: 3, Public Health & Policy: 4, Sociology: 1

Write ONLY the valid JSON array to: `outputs/illness_anxiety_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-DC9F2CAA4C`
- **paper_id:** `P-DC9F2CAA4C`
- **Title:** Illness anxiety disorder: A qualitative study of people with health anxiety and their experiences seeking and avoiding medical care
- **Authors:** Katarina Kikas, Aliza Werner‐Seidler, Brittany Corkish, Emily L. Upton et al. (2025) · **Venue:** British Journal of Clinical Psychology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Thirty-seven people described why they seek and avoid care. Drivers included symptoms, worry, reassurance-seeking, cost and bad past experiences with health professionals.
```

### Paper 2/44 — `P-6BBC7D2C6C`
- **paper_id:** `P-6BBC7D2C6C`
- **Title:** Ethnic and migration-related inequalities in health anxiety: A systematic review and meta-analysis
- **Authors:** Barbek, Rieke (2022) · **Venue:** Frontiers in Psychology
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Fourteen North American studies (5,082 participants) gave higher risk in migrants and minorities (OR 1.39, 95% CI 1.01-1.92). After adjusting for publication bias the result was not robust (OR 1.18, 95% CI 0.83-1.69).
```

### Paper 3/44 — `P-FC41F4274A`
- **paper_id:** `P-FC41F4274A`
- **Title:** The global economic burden of health anxiety/hypochondriasis- a systematic review
- **Authors:** Kawka, Hannah (2023) · **Venue:** BMC Public Health
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Ten studies reported costs from about 857 to 21,138 US dollars per person per year. Indirect costs were rarely measured, so the authors think the burden is underestimated.
```

### Paper 4/44 — `P-EE848DE13F`
- **paper_id:** `P-EE848DE13F`
- **Title:** Fearing the worst yet to come: Derrida and health anxiety
- **Authors:** Molly Kelly (2021) · **Venue:** Theory & Psychology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Uses Derrida's readings of pharmakon and autoimmunity to explain why health anxiety is cyclical and ambivalent toward reassurance. It questions accounts of health anxiety as a signifier without a referent.
```

### Paper 5/44 — `P-089ACEFDED`
- **paper_id:** `P-089ACEFDED`
- **Title:** Challenging Interactions Between Patients With Severe Health Anxiety and the Healthcare System: A Qualitative Investigation
- **Authors:** Brady, Robert E. (2023) · **Venue:** Journal of Primary Care & Community Health
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Eleven primary care patients were interviewed, giving five themes. A trusting care relationship and noticing disconfirming evidence eased anxiety, and the themes largely fitted cognitive-behavioural theory.
```

### Paper 6/44 — `P-79857A3F79`
- **paper_id:** `P-79857A3F79`
- **Title:** A Helix of Anxiety: A Qualitative Analysis of the Personal Experiences of Individuals with Health Anxiety
- **Authors:** Bulut, Burcu Pınar (2022) · **Venue:** Psikoloji Çalışmaları / Studies in Psychology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Fourteen participants described loss at the core of their anxiety, being drawn into a vortex of symptoms and endless calls to experts. Medical information relaxed them only briefly.
```

### Paper 7/44 — `P-278DED4C21`
- **paper_id:** `P-278DED4C21`
- **Title:** All-Cause and Cause-Specific Mortality Among Individuals With Hypochondriasis
- **Authors:** David Mataix‐Cols, Kayoko Isomura, Anna Sidorchuk, Daniel Rautio et al. (2023) · **Venue:** JAMA Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 42 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Comparing 4,129 people with hypochondriasis and 41,290 matched controls, all-cause mortality was higher (HR 1.69, 95% CI 1.47-1.93). Both natural and unnatural deaths were increased.
```

### Paper 8/44 — `P-D5ECFD7B9A`
- **paper_id:** `P-D5ECFD7B9A`
- **Title:** Critical Incision: Hypochondria, Autotheory, and the Health-Illness Dialectic
- **Authors:** Saadawi, Ghalya (2022) · **Venue:** philoSOPHIA
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Presents hypochondria as an incision in the health-illness and mind-body divides and as a historical symptom of modernity. It mixes the history of hypochondriacal symptoms with autotheory.
```

### Paper 9/44 — `P-DC2C977AAE`
- **paper_id:** `P-DC2C977AAE`
- **Title:** The Transformation of Hypochondriasis in British Medicine, 1680-1830
- **Authors:** Russell Noyes (2011) · **Venue:** Social History of Medicine
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Describes how hypochondriasis moved from the abdominal organs to the nerves and brain and finally the mind. It links this to the shift from bedside to hospital medicine and to changing class meanings in English society.
```

### Paper 10/44 — `P-3A1E205106`
- **paper_id:** `P-3A1E205106`
- **Title:** Familial Clustering of Hypochondriasis
- **Authors:** Josep Pol-Fuster, Lorena Fernández de la Cruz, Daniel Rautio, Ebba Du Rietz et al. (2026) · **Venue:** Psychotherapy and Psychosomatics
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Among 5.8 million people born in Sweden, risk rose with relatedness: full siblings HR 9.5, half siblings 5.6 and cousins 2.6. The authors call the disorder familial and likely heritable.
```

### Paper 11/44 — `P-5BECBAFF08`
- **paper_id:** `P-5BECBAFF08`
- **Title:** Hypochondriasis and health anxiety: conceptual challenges
- **Authors:** Starcevic, Vladan (2013) · **Venue:** The British Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Asks whether the two proposed replacements are really distinct and whether together they cover the full range of hypochondriasis.
```

### Paper 12/44 — `P-EA3BED528B`
- **paper_id:** `P-EA3BED528B`
- **Title:** Annual Research Review: Health anxiety in children and adolescents—developmental aspects and cross-generational influences
- **Authors:** Rask, Charlotte Ulrikka (2023) · **Venue:** Journal of Child Psychology and Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Narrative review finding that childhood health anxiety can persist through adolescence. Early exposure to serious illness and transmission from parents are discussed as risks, and no youth-specific treatment had been tested.
```

### Paper 13/44 — `P-9B82E301EA`
- **paper_id:** `P-9B82E301EA`
- **Title:** Etiology of hypochondriasis: A preliminary behavioral genetic-investigation
- **Authors:** Taylor, Steven J. (2011) · **Venue:** International Journal of Genetics and Gene Therapy journal
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): In 167 identical and 140 fraternal twin pairs, additive genetic factors explained 54 to 69% of variance and shared environment none. The authors call the investigation preliminary.
```

### Paper 14/44 — `P-648ADA2594`
- **paper_id:** `P-648ADA2594`
- **Title:** The departure of hypochondriasis is no loss
- **Authors:** Tyrer, Peter J (2014) · **Venue:** Australian & New Zealand Journal of Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Replies to Starcevic's concerns about the DSM-5 change. It argues that placing the problem among anxiety disorders gives impetus to effective treatment such as CBT for health anxiety.
```

### Paper 15/44 — `P-37DFE6003C`
- **paper_id:** `P-37DFE6003C`
- **Title:** Fear of Cancer Recurrence, Health Anxiety, Worry, and Uncertainty: A Scoping Review About Their Conceptualization and Measurement Within Breast Cancer Survivorship Research
- **Authors:** Maheu C, Singh M, Tock WL, Eyrenci A et al. (2021) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 54 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Objective: Fear of Cancer Recurrence (FCR), Health Anxiety (HA), worry, and uncertainty in illness are psychological concerns commonly faced by cancer patients. In survivorship research, these similar, yet different constructs are frequently used interchangeably and multiple instruments are used in to measure them. The lack of clear and consistent conceptualization and measurement can lead to diverse or contradictory interpretations. The purpose of this scoping review was to review, compare, and analyze the current conceptualization and measurements used for FCR, HA, worry, and uncertainty in the breast cancer survivorship literature to improve research and practice.Inclusion Criteria: We considered quantitative, qualitative, and mixed methods studies of breast cancer survivors that examined FCR, HA, worry, or uncertainty in illness as a main topic and included a definition or assessment of the constructs.Methods and Analysis: The six-staged framework was used to guide the scoping review process. Searches of PubMed, CINAHL, and PsycINFO databases were conducted. The principle-based qualitative analysis and simultaneous content analysis procedures were employed to synthesize and map the findings.Findings: After duplicate removal, the search revealed 3,299 articles, of which 82 studies met the inclusion criteria. Several critical attributes overlapped the four constructs, for example, all were triggered by internal somatic and external cues. However, several unique attributes were found (e.g., a sense of loss of security in the body is observed only among survivors experiencing FCR). Overall, findings showed that FCR and uncertainty in illness are more likely to be triggered by cancer-specific factors, while worry and HA have more trait-like in terms of characteristics, theoretical features, and correlates. We found that the measures used to assess each construct were on par with their intended constructs. Eighteen approaches were used to measure FCR, 15 for HA, 8 for worry, and 4 for uncertainty.Conclusion: While consensus on the conceptualization and measurement of the four constructs has not yet been reached, this scoping review identifies key similarities and differences to aid in their selection and measurement. Considering the observed overlap between the four studied constructs, further research delineating the unique attributes for each construct is warranted.

INTRODUCTION:
The psychosocial impact of a cancer diagnosis is increasingly recognized as a significant clinical issue. The most extensively assessed constructs in psycho-oncology are Fear of Cancer Recurrence (FCR), Health Anxiety (HA), worry, and uncertainty in illness (Miller, 2012; Costa et al., 2016; Lebel et al., 2016a; Strout et al., 2018; Mutsaers et al., 2019). Yet despite the rapid proliferation of psycho-oncology research, the standardized conceptualization and measurement of these four core constructs have not yet been established and they are frequently used interchangeably (Bradford et al., 2013; Jones et al., 2014; Butow et al., 2019). Further, although associations between these constructs have been established (Fink et al., 2004; Moye et al., 2014), their use as proxies for one another is not empirically supported (Consedine et al., 2004; Hirai et al., 2008). In part, this practice reflects a lack of clarity on their categorical distinctions. For example, health anxiety has been used to describe the fear and worry in response to living with a chronic illness (Asmundson et al., 2010; Lebel et al., 2020); similarly, fear and worry have also been used to characterize FCR (Lebel et al., 2016b). To further muddle the distinctions among these four constructs, uncertainty in illness has been defined as the phenomenological experience of anxiety arising from unpredictable real or unreal health issues (Grupe and Nitschke, 2013), using terms often found in the other studied constructs. While FCR has been proposed as a unique psychosocial issue (Mutsaers et al., 2019), its clinical characteristics overlap with the established diagnostic criteria for HA and are also related to worry (Commons et al., 2016).In an attempt to clarify the nature and
```

### Paper 16/44 — `P-7B8A86F3A6`
- **paper_id:** `P-7B8A86F3A6`
- **Title:** Anxiety disorders and healthcare utilization: A systematic review
- **Authors:** Horenstein A, Heimberg RG (2020) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 128 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Anxiety disorders and related traits have become increasingly relevant to the study of physical health and health behaviors over the years. One important health behavior is healthcare utilization, and both over- and under-use have important implications within both personal and public health domains. Anxiety disorders are associated with reassurance-seeking, avoidance behaviors, and other characteristics and traits that may impact patterns of healthcare utilization. The current paper reviews the literature on the known associations between anxiety disorders and healthcare utilization, including studies (N = 70) that examined the association of healthcare utilization with generalized anxiety disorder, social anxiety disorder, panic disorder and agoraphobia, dental and blood-injection-injury phobias, and illness anxiety disorder/health anxiety. Overall, the majority of the studies reviewed indicate that anxiety disorders and health anxiety are associated with increased healthcare utilization across multiple care settings. In addition, there is preliminary but limited evidence that, in some cases, anxiety can be associated with delayed, irregular, or inconsistent use of healthcare services. More work is needed to fine-tune our understanding of the impact of anxiety disorders in healthcare settings.
```

### Paper 17/44 — `P-40A2F9B1FD`
- **paper_id:** `P-40A2F9B1FD`
- **Title:** The relationships between health anxiety, online health information seeking, and cyberchondria: Systematic review and meta-analysis
- **Authors:** McMullan RD, Berle D, Arnáez S, Starcevic V (2019) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 201 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Cyberchondria refers to an abnormal behavioral pattern in which excessive or repeated online searches for health-related information are distressing or anxiety-provoking. Health anxiety has been found to be associated with both online health information seeking and cyberchondria. The aims of the present systematic review and meta-analysis were to examine the magnitude of these associations and identify any moderator variables. Methods A systematic literature search was performed across several databases (PsycINFO, PubMed, Embase) and reference lists of included studies. Results Twenty studies were included across two independent meta-analyses, with 7373 participants. Random effects meta-analyses showed that there was a positive correlation between health anxiety and online health information seeking [r = 0.34, 95% CI (0.20, 0.48), p Limitations The generalizability and validity of our findings are restricted by the methodological limitations of the primary studies, namely, an over-reliance on a single measure of cyberchondria, the Cyberchondria Severity Scale. Conclusions Our review found a positive correlation between health anxiety and online health information seeking, and between health anxiety and cyberchondria. Further research should aim to explore the contexts for these associations as well as address the identified limitations of the extant literature.
```

### Paper 18/44 — `P-A875187C8C`
- **paper_id:** `P-A875187C8C`
- **Title:** Cyberchondria and intolerance of uncertainty: examining when individuals experience health anxiety in response to Internet searches for medical information
- **Authors:** Fergus TA (2013) · **Venue:** Cyberpsychology, behavior and social networking
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 91 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Individuals frequently use the Internet to search for medical information. However, for some individuals, searching for medical information on the Internet is associated with an exacerbation of health anxiety. Researchers have termed this phenomenon as cyberchondria. The present research sought to shed further light onto the phenomenology of cyberchondria. In particular, the moderating effect of intolerance of uncertainty (IU) on the relationship between the frequency of Internet searches for medical information and health anxiety was examined using a large sample of medically healthy community adults located in the United States (N=512). The purported moderating effect of IU was supported. More specifically, the relationship between the frequency of Internet searches for medical information and health anxiety grew increasingly stronger as IU increased. This moderating effect of IU was not attributable to general distress. These results suggest that IU is important for better understanding the exacerbation of health anxiety in response to Internet searches for medical information. Conceptual and therapeutic implications of these results are discussed.
```

### Paper 19/44 — `P-A946AF325A`
- **paper_id:** `P-A946AF325A`
- **Title:** Women's experience of infertility & treatment - A silent grief and failed care and support
- **Authors:** Assaysh-Öberg S, Borneskog C, Ternström E (2023) · **Venue:** Sexual & reproductive healthcare : official journal of the Swedish Association of Midwives
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `anthropology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 64 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Infertility is one of the components of sexual and reproductive health and rights, but is not as widely addressed as pregnancy, birth, and contraception. Infertility is a global problem, and it is estimated that around 186 million individuals are affected worldwide. Infertility and infertility treatment impact on women's overall wellbeing including their mental, emotional, sexual and spiritual health. Anxiety and depression is prevalent in these women. This study sought to explore the experiences of women going through infertility and IVF in a global context. This study is a metasynthesis with a meta-ethnographic analysis design based on 19 qualitative research studies, including 503 women, focusing on women's experiences of infertility and IVF treatments. Three main themes were identified; the personal reproductive trauma, the impact of and on relationships, and being failed by the healthcare system and society. The personal trauma and experiences included stress, grief, inability to focus, chock, insomnia, anxiety, withdrawing from others, sense of hopelessness and guilt and shame. The infertility and IVF journey also either caused conflicts in relationships or helped the couples to grow stronger. At the same time, relationships with friends and family were strained due to isolation and feeling stigmatized, and not understood. Finally, the healthcare system and providers lacked adequate support, holistic and caring care, and the women felt dehumanized and failed by the healthcare system. It is therefore critical that the healthcare system provide the time, information and support needed to deal with infertility and IVF to maintain quality of life and wellbeing.
```

### Paper 20/44 — `P-2D30169428`
- **paper_id:** `P-2D30169428`
- **Title:** Characterizing the dissemination of misinformation on social media in health emergencies: An empirical study based on COVID-19
- **Authors:** Zhou C, Xiu H, Wang Y, Yu X (2021) · **Venue:** Information processing & management
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 39 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The dissemination of misinformation in health emergencies poses serious threats to public health and increases health anxiety. To understand the underlying mechanism of the dissemination of misinformation regarding health emergencies, this study creatively draws on social support theory and text mining. It also explores the roles of different types of misinformation, including health advice and caution misinformation and health help-seeking misinformation, and emotional support in affecting individuals’ misinformation dissemination behavior on social media and whether such relationships are contingent on misinformation ambiguity and richness. The theoretical model is tested using 12,101 textual data about COVID-19 collected from Sina Weibo, a leading social media platform in China. The empirical results show that health caution and advice, help seeking misinformation, and emotional support significantly increase the dissemination of misinformation. Furthermore, when the level of ambiguity and richness regarding misinformation is high, the effect of health caution and advice misinformation is strengthened, whereas the effect of health help-seeking misinformation and emotional support is weakened, indicating both dark and bright misinformation ambiguity and richness. This study contributes to the literature on misinformation dissemination behavior on social media during health emergencies and social support theory and provides implications for practice.

INTRODUCTION:
1IntroductionIn December 2019, a new type of coronavirus was identified and then an outbreak began in Wuhan, China. On February 11, 2020, the World Health Organization (WHO) renamed this disease COVID-19. With the spread of the virus around the world, on March 11, 2020, the WHO declared that COVID-19 caused a global pandemic, urging governments and organizations around the world to take action to minimize the spread of the virus.During health emergencies, the number of people who use social media to seek health-related information, such as health advice, prevention and treatment information, is high and continues to grow (Chu et al., 2017). To date, social media has increasingly influenced people's daily lives and their health behaviors (Zhao, Da & Yan, 2020). The ubiquity of social media allows people to find useful health-related information more effectively and efficiently (Zhao, Zhang & Wu, 2019). In health emergencies, the public feels anxious and tends to search for relevant information to cope with the uncertainty caused (Lifang, Zhiqiang, ZHANG & Hong, 2020). Thus, social media plays a critical role in spreading information about a health emergency (Waszak, Kasprzycka-Waszak & Kubanek, 2018).However, due to the popularity of social media, health-related misinformation has become a critical issue in the health care system (Ghenai & Mejova, 2018; Zhao et al., 2020), especially in times of health emergencies. Chou, Oh and Klein (2018)) noted that “A piece of health-related information is false because of a lack of scientific evidence”. This definition mainly focuses on misinformation on health lifestyles or how to prevent or treat diseases. In fact, health help-seeking is another type of information during health emergencies (Li et al., 2020). Thus, misinformation in health emergencies includes two main dimensions in the current study: health advice and caution and health help seeking. Health advice and caution misinformation is defined as when “A health-related advice or suggestion of how to prevent or treat diseases is absolutely false”. Health help-seeking misinformation, as its name suggests, expresses misinformation, such as seeking health donations, to gain improper benefits or attract public attention. Recently, health misinformation has received increasing attention from stakeholders (e.g., the health industry, social media platforms, and academia) because it, as an important kind of information, has been frequently disseminated on social media and can mislead people's health behaviors. Consequently, understanding the spread mechanism of misinformation in health emergencies on social media has been a key issue that attracts much attention
```

### Paper 21/44 — `P-1D1CE92ED4`
- **paper_id:** `P-1D1CE92ED4`
- **Title:** Mindfulness based interventions in multiple sclerosis--a systematic review
- **Authors:** Simpson R, Booth J, Lawrence M, Byrne S et al. (2014) · **Venue:** BMC neurology
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (4 mentions))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 98 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Multiple sclerosis (MS) is a stressful condition; depression, anxiety, pain and fatigue are all common problems. Mindfulness based interventions (MBIs) mitigate stress and prevent relapse in depression and are increasingly being used in healthcare. However, there are currently no systematic reviews of MBIs in people with MS. This review aims to evaluate the effectiveness of MBIs in people with MS. Methods Systematic searches were carried out in seven major databases, using both subject headings and key words. Papers were screened, data extracted, quality appraised, and analysed by two reviewers independently, using predefined criteria. Study quality was assessed using the Cochrane Collaboration risk of bias tool. Perceived stress was the primary outcome. Secondary outcomes include mental health, physical health, quality of life, and health service utilisation. Statistical meta-analysis was not possible. Disagreements were adjudicated by a third party reviewer. Results Three studies (n = 183 participants) were included in the final analysis. The studies were undertaken in Wales (n = 16, randomised controlled trial - (RCT)), Switzerland (n = 150, RCT), and the United States (n = 17, controlled trial). 146 (80%) participants were female; mean age (SD) was 48.6 (9.4) years. Relapsing remitting MS was the main diagnostic category (n = 123, 67%); 43 (26%) had secondary progressive disease; and the remainder were unspecified. MBIs lasted 6-8 weeks; attrition rates were variable (5-43%); all employed pre- post- measures; two had longer follow up; one at 3, and one at 6 months. Socio-economic status of participants was not made explicit; health service utilisation and costs were not reported. No study reported on perceived stress. All studies reported quality of life (QOL), mental health (anxiety and depression), physical (fatigue, standing balance, pain), and psychosocial measures. Statistically significant beneficial effects relating to QOL, mental health, and selected physical health measures were sustained at 3- and 6- month follow up. Conclusion From the limited data available, MBIs may benefit some MS patients in terms of QOL, mental health, and some physical health measures. Further studies are needed to clarify how MBIs might best serve the MS population.
```

### Paper 22/44 — `P-55625A7485`
- **paper_id:** `P-55625A7485`
- **Title:** Online Health Information Seeking by Parents for Their Children: Systematic Review and Agenda for Further Research
- **Authors:** Kubb C, Foran HM (2020) · **Venue:** Journal of medical Internet research
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 154 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Parents commonly use the internet to search for information about their child's health-related symptoms and guide parental health-related decisions. Despite the impact of parental online health seeking on offline health behaviors, this area of research remains understudied. Previous literature has not adequately distinguished searched behaviors when searching for oneself or one`s child. Objective The purpose of this review is to examine prevalences and associated variables of parent-child online health information seeking; investigate parents' health-related online behavior regarding how they find, use, and evaluate information; and identify barriers and concerns that they experience during the search. Based on this analysis, we develop a conceptual model of potentially important variables of proxy online health information seeking, with a focus on building an agenda for further research. Methods We conducted a comprehensive systematic literature review of the PsycINFO, JMIR, and PubMed electronic databases. Studies between January 1994 and June 2018 were considered. The conceptual model was developed using an inductive mixed methods approach based on the investigated variables in the study sample. Results A total of 33 studies met the inclusion criteria. Findings suggest that parents worldwide are heavy online users of health-related information for their children across highly diverse circumstances. A total of 6 studies found high parental health anxiety, with prevalences ranging from 14% to 52%. Although parents reported wishing for more guidance from their pediatrician on how to find reliable information, they rarely discussed retrieved information from the web. The conceptual model of proxy online health information seeking includes 49 variables. Conclusions This systematic review identifies important gaps regarding the influence of health-related information on parents' health behavior and outcomes. Follow-up studies are required to offer parents guidance on how to use the web for health purposes in an effective way, as well as solutions to the multifaceted problems during or after online health information seeking for their child. The conceptual model with the number of studies in each model category listed highlights how previous studies have hardly considered relational variables between the parent and child. An agenda for future research is presented.
```

### Paper 23/44 — `P-C67FBD5A11`
- **paper_id:** `P-C67FBD5A11`
- **Title:** Health anxiety and illness-related fears across diverse chronic illnesses: A systematic review on conceptualization, measurement, prevalence, course, and correlates
- **Authors:** Lebel S, Mutsaers B, Tomei C, Leclair CS et al. (2020) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 128 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Patients with chronic diseases commonly report fears of illness or symptoms recurring or worsening. These fears have been addressed from an illness-specific perspective (e.g., fear of cancer recurrence), a generic illness perspective (e.g., fear of progression), and a psychiatric perspective (DSM-5 illness anxiety disorder and somatic symptom disorder). The broader concept of health anxiety (HA) can also be applied to patients with a chronic disease. This review was conducted to investigate the conceptual, theoretical, measurement-overlap, and differences between these distinct perspectives. We also aimed to summarize prevalence, course, and correlates of these fears in different chronic illnesses. Methods We used PsycINFO, PubMED, CINAHL, Web of Science, SCOPUS, and PSYNDEX to conduct a systematic review of studies pertaining to these fears in chronic illness published from January 1996 to October 2017. A total of 401 articles were retained. Results There were commonalities across different conceptualizations and diseases: a high prevalence of clinical levels of fears (>20%), a stable course over time, and a deleterious impact on quality of life. Reviewed studies used definitions, models, and measures that were illness-specific, with only a minority employing a psychiatric perspective, limiting cross-disease generalizability. There appears to be some applicability of DSM-5 disorders to the experience of fear of illness/symptoms in patients with a chronic illness. While conceptualizing HA on a continuum ranging from mild and transient to severe may be appropriate, there is a lack of agreement about when the level of fear becomes 'excessive.' The definitions, models, and measures of HA across chronic illnesses involve affective, cognitive, behavioral, and perceptual features. Conclusions The concept of HA may offer a unifying conceptual perspective on the fears of illness/symptoms worsening or returning commonly experienced by those with chronic disease.
```

### Paper 24/44 — `P-DFF39C73FF`
- **paper_id:** `P-DFF39C73FF`
- **Title:** Common CYP2D6, CYP2C9, and CYP2C19 Gene Variants, Health Anxiety, and Neuroticism Are Not Associated With Self-Reported Antidepressant Side Effects
- **Authors:** Maggo S, Kennedy MA, Barczyk ZA, Miller AL et al. (2019) · **Venue:** Frontiers in genetics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Many patients prescribed an antidepressant stop taking it because of side effects. Genetic factors and psychological factors including state or trait anxiety, may explain variation in side effect outcomes. Our aim was to examine the relative contribution of genetic and psychological factors in people with self-reported antidepressant side effects. We undertook a case control study (n = 194) of people who took a selective serotonin reuptake inhibitor (SSRI) or serotonin/noradrenaline reuptake inhibitor (SNRI) in the past 2 years, recruited via social media advertising. Cases had previously not tolerated at least one trial of an SSRI or SNRI, evidenced by stopping the drug or reducing the dose by at least 50% because of a side effect. Control participants had taken an SSRI or SNRI but did not meet case criteria. Variation in the genes CYP2D6 , CYP2C19 , and CYP2C9 was analyzed by Sanger sequencing on DNA extracted from blood or saliva. Participants completed the Short Health Anxiety Inventory-18, K10, and NEO-FFI-3 personality questionnaire. Participants were 87.1% female. 70.8% had a current K10 score of 22 or more. There was no consistent evidence that cases had higher psychological distress, health anxiety, or neuroticism. There was low correspondence between participants' CYP2D6, CYP2C19, and CYP2C9 phenotypes and their history of antidepressant tolerability. For this cohort of patients a history of not tolerating SSRI or SNRI therapy was not associated with variation in the pharmacogenes we tested, nor was it associated with health anxiety or neuroticism.
```

### Paper 25/44 — `P-4DACF5591C`
- **paper_id:** `P-4DACF5591C`
- **Title:** Effects of Olympic Combat Sports on Older Adults' Health Status: A Systematic Review
- **Authors:** Valdés-Badilla P, Herrera-Valenzuela T, Ramirez-Campillo R, Aedo-Muñoz E et al. (2021) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 29 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of this systematic review was to analyse the studies centered on the effects of Olympic combat sports (OCS [i.e., boxing, fencing, judo, karate, taekwondo, wrestling]) on older adults' physical-functional, physiological, and psychoemotional health status. The review comprised randomised-controlled trials with OCS interventions, including older adults (≥60 years), and measures of physical-functional, physiological, and/or psychoemotional health. The studies were searched through SCOPUS, PubMed/MEDLINE, Web of Science, PsycINFO, and EBSCO databases until 5 January 2021. The PRISMA-P and TESTEX scales were used to assess the quality of the selected studies. The protocol was registered in PROSPERO (code: CRD42020204034). Twelve OCS intervention studies were found (scored ≥ 60% for methodological quality), comprising 392 females and 343 males (mean age: 69.6 years), participating in boxing, judo, karate, and taekwondo. The qualitative analysis revealed that compared to controls, OCS training improved muscle strength, cardiorespiratory capacity, agility, balance, movement, attention, memory, mental health, anxiety, and stress tolerance. Meta-analysis was available only for the chair stand test, and an improvement was noted after OCS training compared to control. In conclusion, OCS interventions improves older adults' physical-functional, physiological, and psychoemotional health. Our systematic review confirms that OCS training has high adherence (greater than 80%) in older adults.
```

### Paper 26/44 — `P-4EF2C76765`
- **paper_id:** `P-4EF2C76765`
- **Title:** The Short Health Anxiety Inventory: Psychometric Properties and Construct Validity in a Non-clinical Sample
- **Authors:** Abramowitz JS, Deacon BJ, Valentiner DP (2007) · **Venue:** Cognitive therapy and research
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 175 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Contemporary conceptualizations of hypochondriasis (HC) as severe health anxiety have led to the development of cognitive-behavioral approaches to understanding, assessing, and treating this problem. The Short Health Anxiety Inventory (SHAI) is a new instrument that measures cognitive factors associated with HC. In the present study, we examined the psychometric properties and factor structure of the SHAI in a large sample of medically healthy university students. We also examined the scale's convergent, divergent, and predictive validity. Results indicated that the SHAI has good psychometric properties and contains three factors that assess the perceived likelihood and perceived severity of becoming ill, and body vigilance. Facets of health anxiety uniquely predicted increased safety-seeking behavior and medical utilization, behaviors that are commonly observed in HC. Results are discussed in terms of the cognitive-behavioral model of HC.
```

### Paper 27/44 — `P-7D5AD63B85`
- **paper_id:** `P-7D5AD63B85`
- **Title:** Cognitive-behavioral therapy for hypochondriasis/health anxiety: a meta-analysis of treatment outcome and moderators
- **Authors:** Olatunji BO, Kauffman BY, Meltzer S, Davis ML et al. (2014) · **Venue:** Behaviour research and therapy
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 97 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The present investigation employed meta-analysis to examine the efficacy of cognitive-behavioral therapy (CBT) for hypochondriasis/health anxiety as well as potential moderators that may be associated with outcome. A literature search revealed 15 comparisons among 13 randomized-controlled trials (RCTs) with a total sample size of 1081 participants that met inclusion criteria. Results indicated that CBT outperformed control conditions on primary outcome measures at post-treatment (Hedges's g = 0.95) and at follow-up (Hedges's g = 0.34). CBT also outperformed control conditions on measures of depression at post-treatment (Hedges's g = 0.64) and at follow-up (Hedges's g = 0.35). Moderator analyses revealed that higher pre-treatment severity of hypochondriasis/health anxiety was associated with greater effect sizes at follow-up visits and depression symptom severity was significantly associated with a lower in effect sizes at post-treatment. Although effect size did not vary as a function of blind assessment, smaller effect sizes were observed for CBT vs. treatment as usual control conditions than for CBT vs. waitlist control. A dose response relationship was also observed, such that a greater number of CBT sessions was associated with larger effect sizes at post-treatment. This review indicates that CBT is efficacious in the treatment of hypochondriasis/health anxiety and identifies potential moderators that are associated with outcome. The implications of these findings for further delineating prognostic and prescriptive indicators of CBT for hypochondriasis/health anxiety are discussed.
```

### Paper 28/44 — `P-D994D9B9C7`
- **paper_id:** `P-D994D9B9C7`
- **Title:** School-related physical activity interventions and mental health among children: a systematic review and meta-analysis
- **Authors:** Andermo S, Hallgren M, Nguyen TT, Jonsson S et al. (2020) · **Venue:** Sports medicine - open
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 191 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Low levels of physical activity, sedentary behaviour and mental health problems are issues that have received considerable attention in the last decade. The aim of this systematic review and meta-analysis was to investigate effects of interventions targeting school-related physical activity or sedentary behaviour on mental health in children and adolescents and to identify the features of effective interventions. Methods Scientific articles published between January 2009 and October 2019 fulfilling the following criteria were included: general populations of children and adolescents between age 4 and 19, all types of school-related efforts to promote physical activity or reduce sedentary behaviour. Study selection, data extraction and quality assessment were done by at least two authors independently of each other. Data were analysed with a random effects meta-analysis and by narrative moderator analyses. Results The literature search resulted in 10265 unique articles. Thirty-one articles, describing 30 interventions, were finally included. Eleven relevant outcomes were identified: health-related quality of life, well-being, self-esteem and self-worth, resilience, positive effect, positive mental health, anxiety, depression, emotional problems, negative effect and internalising mental health problems. There was a significant beneficial effect of school-related physical activity interventions on resilience (Hedges' g = 0.748, 95% CI = 0.326; 1.170, p = 0.001), positive mental health (Hedges' g = 0.405, 95% CI = 0.208; 0.603, p = 2 = 59-98%) between studies for all outcomes except positive effect, where heterogeneity was low (I 2 = 2%). The narrative moderator analyses of outcomes based on 10 or more studies showed that age of the children moderated the effect of the intervention on internalising mental health problems. Interventions in younger children showed a significantly negative or no effect on internalising mental health problems while those in older children showed a significant positive or no effect. Moreover, studies with a high implementation reach showed a significant negative or no effect while those with a low level of implementation showed no or a positive effect. No signs of effect moderation were found for self-esteem, well-being or positive mental health. Risk of publication bias was evident for several outcomes, but adjustment did not change the results. Conclusions School-related physical activity interventions may reduce anxiety, increase resilience, improve well-being and increase positive mental health in children and adolescents. Considering the positive effects of physical activity on health in general, these findings may reinforce school-based initiatives to increase physical activity. However, the studies show considerable heterogeneity. The results should therefore be interpreted with caution. Future studies should report on implementation factors and more clearly describe the activities of the control group and whether the activity is added to or replacing ordinary physical education lessons in order to aid interpretation of results. Trial registration PROSPERO, CRD42018086757.
```

### Paper 29/44 — `P-7F79BA7F1F`
- **paper_id:** `P-7F79BA7F1F`
- **Title:** Mindfulness-based cognitive therapy for severe health anxiety (hypochondriasis): an interpretative phenomenological analysis of patients' experiences
- **Authors:** Williams MJ, McManus F, Muse K, Williams JM (2011) · **Venue:** The British journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `rct` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVE. Severe health anxiety (hypochondriasis) is a common and disabling condition for which existing psychological treatments have limited effects (Thomson & Page, 2007). Hence, it is a priority to examine both the efficacy and acceptability of new psychological treatments for health anxiety. The aim of this study was to explore the experiences of participants with severe health anxiety who received Mindfulness-based Cognitive Therapy (MBCT) as part of a randomized controlled trial. DESIGN. Semi-structured interviews were carried out 3 months after participants completed MBCT in order to explore their experiences of the course and subsequent self-managed practice. METHODS. Interpretative Phenomenological Analysis (Smith, 1996) was used to analyze interview transcripts from nine participants who had received MBCT. RESULTS. Two main themes emerged from the analysis: (1) My awareness of barriers to experiencing change through MBCT, and (2) Cultivation of a new approach to health anxiety and my life in general. CONCLUSIONS. The majority of participants considered MBCT to be an acceptable and beneficial treatment for health anxiety. Participants reported beneficial impacts of MBCT both on their health anxiety and on their broader functioning. Importantly, the focusing of attention upon bodily sensations required in MBCT practice did not exacerbate participants' health anxiety.
```

### Paper 30/44 — `P-16E2D9C416`
- **paper_id:** `P-16E2D9C416`
- **Title:** The structural model of cyberchondria based on personality traits, health-related metacognition, cognitive bias, and emotion dysregulation
- **Authors:** Nasiri M, Mohammadkhani S, Akbari M, Alilou MM (2022) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Cyberchondria is excessive seeking for online health-related information related to increasing health anxiety and distress levels. The current study investigated the mediating role of health-related metacognition, cognitive bias, and emotion dysregulation in the relationship between personality traits and cyberchondria. Methods Participants were 703 individuals 18+ years old who had access to the internet (males = 43.8%, mean age = 33.82 ± 10.09 years and females = 56.2%, mean age = 34.37 ± 11.16 years). They voluntarily completed a questionnaire package that included the Cyberchondria Severity Scale (CSS), the revised NEO Personality Inventory (NEO-PI-R), the Difficulties in Emotion Regulation Scale (DERS), the Meta-Cognitions about Health Questionnaire (MCQ-HA), and the Health Cognitions Questionnaire (HCQ). Results The initial evaluation of the model demonstrated that the personality traits of openness to experience, agreeableness, and conscientiousness had no significant relationship with other variables in the structural model, and the effects of neuroticism and extroversion were the only significant results. Rerunning the model with the removal of non-significant variables revealed a full mediation of health-related metacognition, cognitive bias, and emotion dysregulation in the relation between personality traits (neuroticism and extraversion) and cyberchondria. Fit indices demonstrated the acceptable fit of the model with the collected data (χ 2 = 979.24, p R 2 = 54% of cyberchondria variance. Discussion These findings suggest that health-related metacognition, cognitive bias, and emotion dysregulation could demonstrate a full mediating role in the correlation between personality traits and cyberchondria.
```

### Paper 31/44 — `P-B9DB466C05`
- **paper_id:** `P-B9DB466C05`
- **Title:** Incorporating cancer risk information into general practice: a qualitative study using focus groups with health professionals
- **Authors:** Usher-Smith JA, Silarova B, Ward A, Youell J et al. (2017) · **Venue:** The British journal of general practice : the journal of the Royal College of General Practitioners
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background It is estimated that approximately 40% of all cases of cancer are attributable to lifestyle factors. Providing people with personalised information about their future risk of cancer may help promote behaviour change. Aim To explore the views of health professionals on incorporating personalised cancer risk information, based on lifestyle factors, into general practice. Design and setting Qualitative study using data from six focus groups with a total of 24 general practice health professionals from the NHS Nene Clinical Commissioning Group in England. Method The focus groups were guided by a schedule covering current provision of lifestyle advice relating to cancer and views on incorporating personalised cancer risk information. Data were audiotaped, transcribed verbatim, and then analysed using thematic analysis. Results Providing lifestyle advice was viewed as a core activity within general practice but the influence of lifestyle on cancer risk was rarely discussed. The word 'cancer' was seen as a potentially powerful motivator for lifestyle change but the fact that it could generate health anxiety was also recognised. Most focus group participants felt that a numerical risk estimate was more likely to influence behaviour than generic advice. All felt that general practice should provide this information, but there was a clear need for additional resources for it to be offered widely. Conclusion Study participants were in support of providing personalised cancer risk information in general practice. The findings highlight a number of potential benefits and challenges that will inform the future development of interventions in general practice to promote behaviour change for cancer prevention.
```

### Paper 32/44 — `P-816214B3E7`
- **paper_id:** `P-816214B3E7`
- **Title:** Waiting-list interventions for children and young people using child and adolescent mental health services: a systematic review
- **Authors:** Valentine AZ, Hall SS, Sayal K, Hall CL (2024) · **Venue:** BMJ mental health
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Question Children and young people experience delays in assessment and/or treatment within mental health services. The objective of this systematic review, funded by the Emerging Minds Network, was to explore the current evidence base for mental health waiting list interventions to support children and young people. Study selection and analysis A literature search was conducted in MEDLINE, PsycINFO, Web of Science and the Cochrane databases from 2000 to 2023 (last searched October 2023). Included studies described interventions to support children and young people and/or their family while on a waiting list for child and adolescent mental health services. Titles and abstracts were screened independently by two reviewers, data were extracted by one reviewer, confirmed by a second and a narrative synthesis was provided. Findings Eighteen studies including 1253 children and young people were identified. Studies described waiting list interventions for autism spectrum disorders, eating disorders, generic conditions, transgender health, anxiety/depression, self-harm and suicide and behavioural issues. Many interventions were multicomponent; 94% involved psychoeducation, other components included parental support, bibliotherapy and coaching. Duration of the interventions ranged from a single session to over a year; 66% involved face-to-face contact. All studies demonstrated benefits in terms of improved clinical outcomes and/or feasibility/acceptability. Evidence for service outcomes/efficiency was largely unexplored. Limitations of the underpinning research, such as sample size and low-quality papers, limit the findings. Conclusions There is limited research exploring waiting list interventions, however, the findings from small-scale studies are promising. Further research using robust study designs and real-world implementation studies are warranted.
```

### Paper 33/44 — `P-9CD92EB203`
- **paper_id:** `P-9CD92EB203`
- **Title:** Health anxiety in Australia: prevalence, comorbidity, disability and service use
- **Authors:** Sunderland M, Newby JM, Andrews G (2013) · **Venue:** The British journal of psychiatry : the journal of mental science
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `epidemiological_cohort` | **Citations:** 175 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Health anxiety is associated with high distress, disability and increased health service utilisation. However, there are relatively few epidemiological studies examining the extent of health anxiety or the associated sociodemographic and health risk factors in the general population. Aims To provide epidemiological data on health anxiety in the Australian population. Method Lifetime and current prevalence estimates, associations between comorbid disorders, psychological distress, impairment, disability and mental health service utilisation were generated using the Australian 2007 National Survey of Mental Health and Wellbeing. Results Health anxiety affects approximately 5.7% of the Australian population across the lifespan and 3.4% met criteria for health anxiety at the time of the interview. Age, employment status, smoking status and comorbid physical conditions were significantly related to health anxiety symptoms. Health anxiety was associated with significantly more distress, impairment, disability and health service utilisation than that found in respondents without health anxiety. Conclusions Health anxiety is non-trivial; it affects a significant proportion of the population and further research and clinical investigation of health anxiety is required.
```

### Paper 34/44 — `P-81AA8ABF61`
- **paper_id:** `P-81AA8ABF61`
- **Title:** Comorbidity of irritable bowel syndrome in general practice: a striking feature with clinical implications
- **Authors:** Vandvik PO, Wilhelmsen I, Ihlebaek C, Farup PG (2004) · **Venue:** Alimentary pharmacology & therapeutics
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (4 mentions))
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 114 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Somatic comorbid symptoms might identify irritable bowel syndrome patients with different aetiologies and needs of treatment. Aims To measure comorbid symptoms in patients with irritable bowel syndrome in general practice, and to explore characteristics of patients with low, intermediate and high somatic comorbidity. Methods Prospective study of 208 of 278 consecutive patients with irritable bowel syndrome (Rome II) in nine general practices. Questionnaires assessed 22 comorbid symptoms (subjective health complaint inventory), psychosocial factors including psychological distress (Symptom Check list-10) and quality of life (Short form-12). Subjective health complaint data from 1240 adults (controls) constituted a reference material. Patients with low, intermediate and high somatic comorbidity were identified by a somatic comorbidity score (17 subjective health complaint items). Health care seeking was assessed after 6-9 months. Results Patients with irritable bowel syndrome (67% females, mean age 50, s.d. 16) reported 20 of 22 comorbid symptoms significantly more frequent than controls (odds ratios = 2-7, P Conclusions Our findings support the hypothesis that structured assessment of comorbid somatic symptoms might identify subgroups with different aetiology and needs of treatment.
```

### Paper 35/44 — `P-C1D315DD50`
- **paper_id:** `P-C1D315DD50`
- **Title:** Lifestyle Habits and Mental Health in Light of the Two COVID-19 Pandemic Waves in Sweden, 2020
- **Authors:** Blom V, Lönn A, Ekblom B, Kallings LV et al. (2021) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `public_health` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 59 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The COVID-19 pandemic has become a public health emergency of international concern, which may have affected lifestyle habits and mental health. Based on national health profile assessments, this study investigated perceived changes of lifestyle habits in response to the COVID-19 pandemic and associations between perceived lifestyle changes and mental health in Swedish working adults. Among 5599 individuals (50% women, 46.3 years), the majority reported no change (sitting 77%, daily physical activity 71%, exercise 69%, diet 87%, alcohol 90%, and smoking 97%) due to the pandemic. Changes were more pronounced during the first wave (April-June) compared to the second (October-December). Women, individuals <60 years, those with a university degree, white-collar workers, and those with unhealthy lifestyle habits at baseline had higher odds of changing lifestyle habits compared to their counterparts. Negative changes in lifestyle habits and more time in a mentally passive state sitting at home were associated with higher odds of mental ill-health (including health anxiety regarding one's own and relatives' health, generalized anxiety and depression symptoms, and concerns regarding employment and economy). The results emphasize the need to support healthy lifestyle habits to strengthen the resilience in vulnerable groups of individuals to future viral pandemics and prevent health inequalities in society.
```

### Paper 36/44 — `P-FA347D1D2F`
- **paper_id:** `P-FA347D1D2F`
- **Title:** Hypochondriasis
- **Authors:** Warwick HM, Salkovskis PM (1990) · **Venue:** Behaviour research and therapy
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 338 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Hypochondriasis and other syndromes in which health anxiety is prominent are frequently seen in clinical practice and often pose problems of management. In contrast with other anxiety problems, the conceptualization and treatment of health anxiety has developed very little in recent years. Behavioural approaches to treatment have only recently been applied. In the present paper, current theoretical models are critically evaluated and a cognitive-behavioural approach is proposed to account for the development and maintenance of hypochondriacal problems. Principles of cognitive-behavioural treatment based on this approach are outlined, together with some suggestions for research.
```

### Paper 37/44 — `P-F85CE185A7`
- **paper_id:** `P-F85CE185A7`
- **Title:** The Short Health Anxiety Inventory: a systematic review and meta-analysis
- **Authors:** Alberts NM, Hadjistavropoulos HD, Jones SL, Sharpe D (2013) · **Venue:** Journal of anxiety disorders
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 168 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction The Short Health Anxiety Inventory (SHAI) measures health anxiety in medical and non-medical contexts. Objective To review the literature pertaining to the psychometric properties of the SHAI in non-clinical, clinical, and medical samples. Meta-analysis was also conducted to examine the strength of associations between the SHAI and other constructs. Methods Direct search of digital databases for papers that cited the original SHAI publication. Results Seventy-eight papers were identified, with 42 providing relevant information. The SHAI has acceptable Cronbach's alpha scores, strong construct validity, and is sensitive to treatment. Discrepancies have been observed between the findings of factor analytic studies, largely as a result of varying methods used. Overall, there appears to be greatest support for the original two factors, with one factor assessing health anxiety and one factor assessing negative consequences of illness. As expected, individuals with hypochondriasis score higher as compared to non-clinical samples. The strongest association was observed between the SHAI and other measures of health anxiety, followed by measures related to health anxiety vulnerability, and then general anxiety and worry. Conclusions The SHAI is a psychometrically sound tool for assessing health anxiety across samples. Future studies are needed, however, to assess test-retest reliability, incremental validity, and cut-off scores as well as use of the SHAI among diverse samples.
```

### Paper 38/44 — `P-BA39492085`
- **paper_id:** `P-BA39492085`
- **Title:** Comparison of mental health symptoms before and during the covid-19 pandemic: evidence from a systematic review and meta-analysis of 134 cohorts
- **Authors:** Sun Y, Wu Y, Fan S, Dal Santo T et al. (2023) · **Venue:** BMJ (Clinical research ed.)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Illness Anxiety (Hypochondriasis) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 191 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To synthesise results of mental health outcomes in cohorts before and during the covid-19 pandemic. Design Systematic review. Data sources Medline, PsycINFO, CINAHL, Embase, Web of Science, China National Knowledge Infrastructure, Wanfang, medRxiv, and Open Science Framework Preprints. Eligibility criteria for selecting studies Studies comparing general mental health, anxiety symptoms, or depression symptoms assessed from 1 January 2020 or later with outcomes collected from 1 January 2018 to 31 December 2019 in any population, and comprising ≥90% of the same participants before and during the covid-19 pandemic or using statistical methods to account for missing data. Restricted maximum likelihood random effects meta-analyses (worse covid-19 outcomes representing positive change) were performed. Risk of bias was assessed using an adapted Joanna Briggs Institute Checklist for Prevalence Studies. Results As of 11 April 2022, 94 411 unique titles and abstracts including 137 unique studies from 134 cohorts were reviewed. Most of the studies were from high income (n=105, 77%) or upper middle income (n=28, 20%) countries. Among general population studies, no changes were found for general mental health (standardised mean difference (SMD) change 0.11, 95% confidence interval -0.00 to 0.22) or anxiety symptoms (0.05, -0.04 to 0.13), but depression symptoms worsened minimally (0.12, 0.01 to 0.24). Among women or female participants, general mental health (0.22, 0.08 to 0.35), anxiety symptoms (0.20, 0.12 to 0.29), and depression symptoms (0.22, 0.05 to 0.40) worsened by minimal to small amounts. In 27 other analyses across outcome domains among subgroups other than women or female participants, five analyses suggested that symptoms worsened by minimal or small amounts, and two suggested minimal or small improvements. No other subgroup experienced changes across all outcome domains. In three studies with data from March to April 2020 and late 2020, symptoms were unchanged from pre-covid-19 levels at both assessments or increased initially then returned to pre-covid-19 levels. Substantial heterogeneity and risk of bias were present across analyses. Conclusions High risk of bias in many studies and substantial heterogeneity suggest caution in interpreting results. Nonetheless, most symptom change estimates for general mental health, anxiety symptoms, and depression symptoms were close to zero and not statistically significant, and significant changes were of minimal to small magnitudes. Small negative changes occurred for women or female participants in all domains. The authors will update the results of this systematic review as more evidence accrues, with study results posted online (https://www.depressd.ca/covid-19-mental-health). Review registration PROSPERO CRD42020179703.
```

### Paper 39/44 — `P-40BA0E44D3`
- **paper_id:** `P-40BA0E44D3`
- **Title:** Resting-state connectivity and neural response to emotional images in patients with severe health anxiety: An fMRI study
- **Authors:** Gehrt TB, Macoveanu J, Bailey CJ, Fisher PM et al. (2023) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Severe health anxiety is a disorder characterized by a persistent preoccupation with one's health. In behavioral studies, biases in the processing of health-related stimuli (e.g., pictures, words) are consistently associated with health anxiety symptoms. The neural correlates of the observed behavioral abnormalities remain however poorly understood. Methods In this functional magnetic resonance imaging study, 22 treatment-seeking patients with severe health anxiety and 22 control participants performed a resting-state and a picture matching task. Immediately after the resting-state, participants completed a questionnaire quantifying their thoughts and feelings during rest along several dimensions. The picture task included images of health-related and neutral scenes and of disgusted and neutral faces. Results Compared to controls, patients with health anxiety showed increased functional connectivity in the dorsolateral prefrontal cortex within the left fronto-parietal resting-state network, which correlated positively with the self-reported thought dimensions of Self, Health Concern, and Thought Suppression. In the picture matching task, no significant group differences were found in the hypothesised regions (amygdala and insula) or at a whole-brain level in response to either health-related versus neural scenes or disgust versus neutral faces contrasts. Limitations A relatively small sample size and that no information about patients declining to participate was obtained. Conclusions Our findings suggest that behavioral biases in health anxiety may be related to aberrant left dorsolateral prefrontal cortex functional connectivity at rest. In contrast, the health anxiety patients did not show significant hyperactivations of amygdala and insula during processing of emotional stimuli, contrasting findings in other anxiety disorders.
```

### Paper 40/44 — `P-3466E0BC41`
- **paper_id:** `P-3466E0BC41`
- **Title:** Effects of maternal childhood trauma on child emotional health: maternal mental health and frontoamygdala pathways
- **Authors:** Uy JP, Tan AP, Broeckman BBFP, Gluckman PD et al. (2023) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `developmental_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `epidemiological_cohort` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Experiences of early life adversity pose significant psychological and physical health risks to exposed individuals. Emerging evidence suggests that these health risks can be transmitted across generations; however, the mechanisms underlying the intergenerational impacts of maternal early-life trauma on child health remain unknown. Methods The current study used a prospective longitudinal design to determine the unique and joint contributions of maternal childhood trauma (neglect and abuse) and maternal prenatal and postnatal mental health (anxiety and depressive symptoms) (N = 541) to children's resting frontoamygdala functional connectivity at 6 years (N = 89) and emotional health at 7-8 years, as indexed by parent-reported internalizing problems and child self-reported anxiety and depressive symptoms (N = 268-418). Results Greater maternal childhood neglect was indirectly associated with greater internalizing problems serially through a pathway of worse maternal prenatal and postnatal mental health (greater maternal anxiety and depressive symptoms). Worse maternal postnatal mental health was also uniquely associated with more negative child frontoamygdala resting-state functional connectivity, over and above maternal childhood trauma (both neglect and abuse) and prenatal mental health. More negative frontoamygdala functional connectivity was, in turn, associated with poorer child emotional health outcomes. Conclusions Findings from the current study provide support for the existence of intergenerational influences of parental exposure to childhood trauma on childhood risk for psychopathology in the next generation and point to the importance of maternal factors proximal to the second generation (maternal prenatal and postnatal mental health) in determining the intergenerational impact of maternal early experiences.
```

### Paper 41/44 — `P-A51141357F`
- **paper_id:** `P-A51141357F`
- **Title:** Relationships between changes in self-reported physical activity, sedentary behaviour and health during the coronavirus (COVID-19) pandemic in France and Switzerland
- **Authors:** Cheval B, Sivaramakrishnan H, Maltagliati S, Fessler L et al. (2021) · **Venue:** Journal of sports sciences
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `epidemiology` | **Track:** `broad_landscape` | **Design Hint:** `epidemiological_cohort` | **Citations:** 204 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
To assess whether changes in physical activity and sedentary behaviour during the COVID-19 lockdown are associated with changes in mental and physical health. Observational longitudinal study. Participants living in France or Switzerland responded to online questionnaires measuring physical activity, physical and mental health, anxiety, and depressive symptoms. Paired sample t-tests were used to assess differences in physical activity and sedentary behaviour before and during lockdown. Multiple linear regressions were used to investigate associations between changes in physical activity and changes in mental and physical health during lockdown. 267 (wave1) and 110 participants (wave2; 2 weeks later) were recruited. Lockdown resulted in higher time spent in walking and moderate physical activity (~10min/day) and in sedentary behaviour (~75min/day), compared to pre COVID-19. Increased physical activity during leisure time from week 2 to week 4 of lockdown was associated with improved physical health (β=.24, p =.002). Additionally, an increase in sedentary behaviour during leisure time was associated with poorer physical health (β=-.35, p =.002), mental health (β=-.25, p =.003), and subjective vitality (β=-.30, p =.004). Ensuring sufficient levels of physical activity and reducing sedentary time can play a vital role in helping people to cope with a major stressful event, such as the COVID-19 pandemic.
```

### Paper 42/44 — `P-128D7F2F6B`
- **paper_id:** `P-128D7F2F6B`
- **Title:** PTSD symptoms among health workers and public service providers during the COVID-19 outbreak
- **Authors:** Johnson SU, Ebrahimi OV, Hoffart A (2020) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with ptsd)
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 160 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In the frontline of the pandemic stand healthcare workers and public service providers, occupations which have proven to be associated with increased mental health problems during pandemic crises. This cross-sectional, survey-based study collected data from 1773 healthcare workers and public service providers throughout Norway between March 31, 2020 and April 7, 2020, which encompasses a timeframe where all non-pharmacological interventions (NPIs) were held constant. Post-traumatic stress disorder (PTSD), anxiety and depression were assessed by the Norwegian version of the PTSD checklist (PCL-5), General Anxiety Disorder -7, and Patient Health Questionnaire-9 (PHQ-9), respectively. Health anxiety and specific predictors were assessed with specific items. Multiple regression analysis was used for predictor analysis. A total of 28.9% of the sample had clinical or subclinical symptoms of PTSD, and 21.2% and 20.5% were above the established cut-offs for anxiety and depression. Those working directly in contrast to indirectly with COVID-19 patients had significantly higher PTSD symptoms. Worries about job and economy, negative metacognitions, burnout, health anxiety and emotional support were significantly associated with PTSD symptoms, after controlling for demographic variables and psychological symptoms. Health workers and public service providers are experiencing high levels of PTSD symptoms, anxiety and depression during the COVID-19 pandemic. Health workers working directly with COVID-19 patients have significantly higher levels of PTSD symptoms and depression compared to those working indirectly. Appropriate action to monitor and reduce PTSD, anxiety, and depression among these groups of individuals working in the frontline of pandemic with crucial societal roles should be taken immediately.
```

### Paper 43/44 — `P-7243195BF0`
- **paper_id:** `P-7243195BF0`
- **Title:** Resource utilization of patients with hypochondriacal health anxiety and somatization
- **Authors:** Barsky AJ, Ettner SL, Horsky J, Bates DW (2001) · **Venue:** Medical care
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Illness Anxiety (Hypochondriasis))
- **Discipline Hint:** `public_health` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 183 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives To examine the resource utilization of patients with high levels of somatization and health-related anxiety. Design Consecutive patients on randomly chosen days completed a self-report questionnaire assessing somatization and health-related, hypochondriacal anxiety. Their medical care utilization in the year preceding and following completion of the questionnaire was obtained from an automated patient record. The utilization of patients above and below a predetermined threshold on the questionnaire was then compared. Patients and setting Eight hundred seventy-six patients attending a primary care clinic in a large, urban, teaching hospital. Outcome measures Number of ambulatory physician visits (primary care and specialist), outpatient costs (total, physician services, and laboratory procedures), proportion of patients hospitalized, and proportion of patients receiving emergency care. Results Patients in the uppermost 14% of the clinic population on somatization and hypochondriacal health anxiety had appreciably and significantly higher utilization in the year preceding and the year following completion of the somatization questionnaire than did the rest of the patients in the clinic. After adjusting for group differences in sociodemographic characteristics and medical comorbidity, significant differences in utilization remained. In the year preceding the assessment of somatization, their adjusted total outpatient costs were $1,312 (95% CI $1154, $1481) versus $954 (95% CI $868, $1057) for the remainder of the patients and the total number of physician visits was 9.21 (95% CI 7.94, 10.40) versus 6.33 (95% CI 5.87, 6.90). In the year following the assessment of somatization, those above the threshold had adjusted total outpatient costs of $1,395 (95% CI $1243, $1586) versus $1,145 (95% CI $1038, $1282), 9.8 total physician visits (95% CI 8.66, 11.07) versus 7.2 (95% CI 6.62, 7.77), and had a 24% (95% CI 19%, 30%) versus 17% (95% CI 14%, 20%) chance of being hospitalized. Conclusions Primary care patients who somatize and have high levels of health-related anxiety have considerably higher medical care utilization than nonsomatizers in the year before and after being assessed. This differential persists after adjusting for differences in sociodemographic characteristics and medical morbidity.
```

### Paper 44/44 — `P-E538207F83`
- **paper_id:** `P-E538207F83`
- **Title:** Conceptualisations of health in orthorexia nervosa: a mixed-methods study
- **Authors:** Greville-Harris M, Talbot CV, Moseley RL, Vuillier L (2022) · **Venue:** Eating and weight disorders : EWD
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside orthorexia nervosa)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `philosophical_conceptual` | **Citations:** 22 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose Limited research has explored conceptualisations of health and healthy eating in orthorexia nervosa (ON). This mixed-methods study aimed to investigate how 'health' and 'healthy eating' are conceptualised by individuals at risk for ON. This study examined the potential relationships between health anxiety, beliefs about health controllability and orthorexic symptomatology in our broader sample. Methods A total of 362 participants took a survey on health anxiety (measured with the HAQ), beliefs about the controllability of one's own health (IMHLC) and ON symptomatology (E-DOS and EHQ). Participants 'at risk' for ON (n = 141), also completed an online qualitative survey about conceptualisations of health and healthy eating. Qualitative data were analysed using thematic analysis (part A). The PROCESS macro for SPSS was used for the quantitative analysis (part B). Results Conceptualisations of health and healthy eating were complex. Four themes were generated from our qualitative data: 'health is more than thin ideals', 'healthy food equals healthy mind', 'a body that works for you' and 'taking control of your body'. Our quantitative analysis revealed that health anxiety and beliefs in health controllability independently predicted ON symptomatology. Conclusion A richer understanding of what health means in the context of ON is important, given the centrality of this concept to the proposed classification of this disordered eating style. Our findings highlight that both health anxiety and health controllability are important targets for future investigation, given their potential relevance to the aetiology and treatment of ON. Level of evidence Level V, based on a descriptive study.
```
