# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`disruptive_mood_dysregulation_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/disruptive_mood_dysregulation_disorder/00_scout.json`
- **Target Volume:** 12–20 strictly primary-focus, verified scholarly sources targeting the HIGH PRIORITY GAPS below.

---

# Agent 2B — Interdisciplinary Primary Source Scout (Regular Web Search)

## Role & Mission
You are **Agent 2B (Interdisciplinary Research Scout)** for **Nosology Atlas**, a meta-research platform mapping psychiatric diagnoses across **4 Broad Epistemic Approaches** and **17 Granular Disciplines**:

**Biological & Biomedical (`biological`)**
1. `psychiatry` (Psychiatry & Nosology)
2. `neuroscience` (Neuroscience & Neuroimaging)
3. `genetics` (Genetics & Genomics)
4. `psychopharmacology` (Psychopharmacology & Neurochemistry)

**Psychological (`psychological`)**
5. `clinical_psychology` (Clinical Psychology & Psychotherapy)
6. `cognitive_psychology` (Cognitive & Affective Psychology)
7. `developmental_psychology` (Developmental Psychology)

**Social & Population (`social`)**
8. `epidemiology` (Epidemiology & Biostatistics)
9. `public_health` (Public Health & Global Mental Health)
10. `sociology` (Sociology of Health & Medicine)
11. `anthropology` (Cultural & Medical Anthropology)
12. `history_of_psychiatry` (History of Psychiatry & Medicine)

**Philosophical & Critical (`philosophical`)**
13. `philosophy_of_psychiatry` (Philosophy of Psychiatry)
14. `phenomenology` (Phenomenology & Hermeneutics)
15. `bioethics_law` (Bioethics, Forensic & Mental Health Law)
16. `critical_psychiatry` (Critical Psychiatry & Medicalization Studies)
17. `lived_experience` (Lived Experience, Mad Studies & Recovery)

Automated biomedical crawlers (PubMed / Europe PMC / OpenAlex) already retrieve clinical trials and medical reviews, **but they systematically miss**:
- Landmark **Philosophy of Psychiatry**, **Phenomenology**, and **Bioethics & Law** papers, book chapters, and PhilArchive/PPP essays on construct validity, natural kinds, looping effects, self-experience, and value-laden diagnostic boundaries.
- **Sociology**, **Anthropology**, and **History of Psychiatry** scholarship on medicalization, cultural variation, social determinants, and DSM/ICD committee history.
- **Critical Psychiatry** and **Lived Experience / Mad Studies** research (service-user studies, epistemic injustice, neurodiversity, recovery).
- Seminal **heterodox / contested / fringe** hypotheses and foundational primary meta-analyses or clinical guidelines.

**Your job is genuine scholarly search (NOT transcribing abstracts).** Use **regular Web Search** (Deep Research is NOT required) to find **12–20 high-impact, strictly primary-focus scholarly sources** for the target diagnosis below — prioritizing the **underrepresented approaches and disciplines listed in the Gap Report**!

---

## Strict Primary Relevance Rules (Agent 2.5 Quality Gate)
Every source you recommend MUST pass these standards:
1. **PRIMARY FOCUS ONLY:** The target diagnosis MUST be the central subject of the work (do NOT include generic methodology papers, broad encyclopedia articles that barely mention the diagnosis, veterinary/animal-serology studies, or studies primarily about a *different* disorder unless it is a landmark nosological boundary paper explicitly debating whether the target is a distinct construct).
2. **NO HALLUCINATED CITATIONS:** Only include real, published works you verified via search. Always include the exact **DOI**, **PMID**, **PhilArchive/SEP/publisher URL**, or **ISBN** so our backend verifier can cross-check and fetch metadata automatically.
3. **DO NOT DUPLICATE EXISTING SOURCES:** Check the `ALREADY INDEXED LANDMARK TITLES` list below and focus on genuinely missing landmarks, books, humanities/social-science essays, and major recent meta-analyses.
4. **BALANCED EPISTEMIC SPECTRUM:** Include mainstream consensus landmarks, active scientific debates, and notable heterodox/critical works (never fabricate fringe theories).

---

## Required JSON Output Format
Return **ONLY** a valid JSON array `[ { ... }, ... ]` (a ` ```json ` block is fine). Save/upload the JSON to:
`outputs/disruptive_mood_dysregulation_disorder/00_scout.json`.

```json
[
  {
    "title": "Exact published title of the paper, chapter, or book",
    "authors": ["Last, First", "Second Author"],
    "year": 2021,
    "venue": "Journal Name or Book Publisher",
    "doi": "10.xxxx/xxxxx (or empty string if book/non-DOI)",
    "pmid": "12345678 (or empty string)",
    "url": "https://doi.org/... or verified PhilArchive/publisher/PMC URL",
    "primary_discipline": "philosophy_of_psychiatry",
    "secondary_disciplines": ["psychiatry"],
    "study_type_hint": "philosophical_conceptual",
    "epistemic_tier": "active_debate",
    "why_primary": "1-2 sentences explaining why this work is a central, direct primary source on the target diagnosis.",
    "key_thesis": "2-3 sentence summary of its core argument, empirical finding, or conceptual critique."
  }
]
```

### Allowed Enum Values
- `primary_discipline` / `secondary_disciplines`: `"psychiatry"`, `"neuroscience"`, `"genetics"`, `"psychopharmacology"`, `"clinical_psychology"`, `"cognitive_psychology"`, `"developmental_psychology"`, `"epidemiology"`, `"public_health"`, `"sociology"`, `"anthropology"`, `"history_of_psychiatry"`, `"philosophy_of_psychiatry"`, `"phenomenology"`, `"bioethics_law"`, `"critical_psychiatry"`, `"lived_experience"`
- `study_type_hint`: `"meta_analysis"`, `"systematic_review"`, `"rct"`, `"genetics_gwas"`, `"neuroimaging"`, `"epidemiological_cohort"`, `"qualitative"`, `"philosophical_conceptual"`, `"historical"`, `"clinical_guideline"`, `"review_or_commentary"`
- `epistemic_tier`: `"mainstream_consensus"`, `"active_debate"`, `"heterodox_minority"`, `"fringe_or_discredited"`, `"historical"`

---

# TARGET DIAGNOSIS: Disruptive Mood Dysregulation Disorder (`disruptive_mood_dysregulation_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `mood` | **Prevalence:** ~0.8–3.3% youth
- **DSM-5-TR:** F34.81 | **ICD-11:** 6C90.0 (ODD w/ chronic irritability) | **HiTOP:** Internalizing / Externalizing Irritability
- **Summary:** Chronic severe irritability and temper outbursts in children; introduced in DSM-5 to curb pediatric bipolar overdiagnosis, yet rejected as a standalone disorder by ICD-11.
- **Current Bibliography:** 182 total works (90 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 64 primary-focus works
- **Psychological** (`psychological`): 13 primary-focus works
- **Social & Population** (`social`): 11 primary-focus works
- **Philosophical & Critical** (`philosophical`): 2 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 47 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 13 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 5 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 6 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Epidemiology** (`epidemiology`, approach=`social`): 10 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Public Health & Policy** (`public_health`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Sociology** (`sociology`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (2013) Prevalence, comorbidity, and correlates of DSM-5 proposed disruptive mood dysregulation disorder [psychiatry]
- (2014) Adult diagnostic and functional outcomes of DSM-5 disruptive mood dysregulation disorder [psychiatry]
- (2018) Practitioner Review: Definition, recognition, and treatment challenges of irritability in young people [developmental_psychology]
- (2021) Emotional Dysregulation in Children and Adolescents With Psychiatric Disorders. A Narrative Review [psychiatry]
- (2012) Examining the proposed disruptive mood dysregulation disorder diagnosis in children in the Longitudinal Assess [epidemiology]
- (2016) Neural Correlates of Irritability in Disruptive Mood Dysregulation and Bipolar Disorders [psychiatry]
- (2014) DSM-5 disruptive mood dysregulation disorder: correlates and predictors in young children [clinical_psychology]
- (2016) An Open Pilot Study of Training Hostile Interpretation Bias to Treat Disruptive Mood Dysregulation Disorder [psychopharmacology]
- (2017) Randomized Clinical Trial of Dialectical Behavior Therapy for Preadolescent Children With Disruptive Mood Dysr [clinical_psychology]
- (2014) Disruptive mood dysregulation disorder: a new diagnostic approach to chronic irritability in youth [psychiatry]
- (2016) A Randomized Clinical Trial of an Integrative Group Therapy for Children With Severe Mood Dysregulation [developmental_psychology]
- (2016) Disruptive Mood Dysregulation Disorder Symptoms and Association with Oppositional Defiant and Other Disorders  [psychopharmacology]
- (2015) An empirically based alternative to DSM-5's disruptive mood dysregulation disorder for ICD-11 [psychiatry]
- (2016) Disruptive Mood Dysregulation Disorder at Ages 13-18: Results from the National Comorbidity Survey-Adolescent  [psychopharmacology]
- (2012) Will disruptive mood dysregulation disorder reduce false diagnosis of bipolar disorder in children? [psychiatry]
- (2018) Psychosocial Treatment of Irritability in Youth [psychiatry]
- (2016) Disruptive Mood Dysregulation Disorder in a Community Mental Health Clinic: Prevalence, Comorbidity and Correl [psychopharmacology]
- (2016) Longitudinal Associations Between Preschool Disruptive Mood Dysregulation Disorder Symptoms and Neural Reactiv [psychopharmacology]
- (2020) Sensory Processing Difficulties in Youths With Disruptive Mood Dysregulation Disorder [psychiatry]
- (2021) Toward a Developmental Nosology for Disruptive Mood Dysregulation Disorder in Early Childhood [developmental_psychology]
- (2019) Heritability, stability, and prevalence of tonic and phasic irritability as indicators of disruptive mood dysr [genetics]
- (2015) Stability of Disruptive Mood Dysregulation Disorder Symptoms (Irritable-Angry Mood and Temper Outbursts) Throu [philosophy_of_psychiatry]
- (2018) Improvements in Irritability with Open-Label Methylphenidate Treatment in Youth with Comorbid Attention Defici [psychopharmacology]
- (2014) Disruptive mood dysregulation disorder and chronic irritability in youth at familial risk for bipolar disorder [psychiatry]
- (2017) Disruptive Mood Dysregulation Disorder (DMDD): An RDoC perspective [epidemiology]

Write ONLY the valid JSON array to: `outputs/disruptive_mood_dysregulation_disorder/00_scout.json`
