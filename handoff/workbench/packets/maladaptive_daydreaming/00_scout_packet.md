# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`maladaptive_daydreaming`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/maladaptive_daydreaming/00_scout.json`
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
`outputs/maladaptive_daydreaming/00_scout.json`.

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

# TARGET DIAGNOSIS: Maladaptive Daydreaming (`maladaptive_daydreaming`)
- **Status:** `contested_emerging` | **Cluster:** `contested_emerging` | **Prevalence:** Unstandardized (~2.5% preliminary community)
- **DSM-5-TR:** Not in DSM-5-TR | **ICD-11:** Not in ICD-11 | **HiTOP:** Dissociative / Internalizing (proposed)
- **Summary:** Compulsive, immersive fantasy activity interfering with daily functioning; notable example of a bottom-up internet-community-amplified construct entering psychiatric literature.
- **Current Bibliography:** 44 total works (27 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 9 primary-focus works
- **Psychological** (`psychological`): 11 primary-focus works
- **Social & Population** (`social`): 3 primary-focus works
- **Philosophical & Critical** (`philosophical`): 4 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 8 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 8 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Epidemiology** (`epidemiology`, approach=`social`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Public Health & Policy** (`public_health`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Sociology** (`sociology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (2018) Trapped in a Daydream: Daily Elevations in Maladaptive Daydreaming Are Associated With Daily Psychopathologica [psychiatry]
- (2018) Maladaptive daydreaming as a new form of behavioral addiction [phenomenology]
- (2016) Parallel lives: A phenomenological study of the lived experience of maladaptive daydreaming [lived_experience]
- (2018) The association of celebrity worship with problematic Internet use, maladaptive daydreaming, and desire for fa [clinical_psychology]
- (2016) Childhood Antecedents and Maintaining Factors in Maladaptive Daydreaming [clinical_psychology]
- (2022) Maladaptive Daydreaming: Epidemiological Data on a Newly Identified Syndrome [epidemiology]
- (2020) Childhood Trauma and Maladaptive Daydreaming: Fantasy Functions and Themes In A Multi-Country Sample [developmental_psychology]
- (2020) Maladaptive Daydreaming, Dissociation, and the Dissociative Disorders [psychiatry]
- (2020) Different cultures, similar daydream addiction? An examination of the cross-cultural measurement equivalence o [anthropology]
- (2025) Maladaptive daydreaming should be included as a dissociative disorder in psychiatric manuals: position paper [psychiatry]
- (2020) Heightened Levels of Maladaptive Daydreaming Are Associated With COVID-19 Lockdown, Pre-existing Psychiatric D [psychiatry]
- (2019) A daily diary study on maladaptive daydreaming, mind wandering, and sleep disturbances: Examining within-perso [epidemiology]
- (2025) Maladaptive Daydreaming and Psychopathology: A Meta‐Analysis [clinical_psychology]
- (2024) The everchanging maladaptive daydreaming – a thematic analysis of lived experiences of Reddit users [lived_experience]
- (2020) Psychometric properties of the Maladaptive Daydreaming Scale in a sample of Hungarian daydreaming-prone indivi [clinical_psychology]
- (2024) A Cognitive Approach to Maladaptive Daydreaming [clinical_psychology]
- (2023) Body Movements During Maladaptive Daydreaming: A Thematic Analysis of Asynchronous Email Interviews [cognitive_psychology]
- (2024) Maladaptive daydreaming: A shortened assessment measure and its mental health correlates in a large United Sta [psychiatry]
- (2025) Introducing a psychological formulation model of maladaptive daydreaming [clinical_psychology]
- (2023) Is this the real life? Or just a fantasy? A closer look at maladaptive daydreaming [philosophy_of_psychiatry]
- (2024) Intense Imagery Movements May Lead to Maladaptive Daydreaming: A Case Series and Literature Review [neuroscience]
- (2022) ‘MALADAPTIVE DAYDREAMING’: An introduction to a new condition [psychiatry]
- (2021) Reality shifting: psychological features of an emergent online daydreaming culture [clinical_psychology]
- (2024) Exploring the nexus between childhood adversities, trauma-related fantasy and memory in maladaptive daydreamin [developmental_psychology]
- (2024) The Role of Momentary Dissociation in the Sensory Cortex: A Neurophysiological Review and its Implications for [clinical_psychology]

Write ONLY the valid JSON array to: `outputs/maladaptive_daydreaming/00_scout.json`
