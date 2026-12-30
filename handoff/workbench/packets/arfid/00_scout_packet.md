# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`arfid`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/arfid/00_scout.json`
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
`outputs/arfid/00_scout.json`.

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

# TARGET DIAGNOSIS: Avoidant/Restrictive Food Intake Disorder (`arfid`)
- **Status:** `core_dsm_icd` | **Cluster:** `eating_feeding` | **Prevalence:** ~0.5–1.5% community (higher in pediatric/autistic samples)
- **DSM-5-TR:** F50.82 | **ICD-11:** 6B83 | **HiTOP:** Internalizing / Neurodevelopmental overlap
- **Summary:** Clinically significant food avoidance driven by sensory sensitivity, low appetite, or fear of aversive consequences rather than body-weight concerns.
- **Current Bibliography:** 192 total works (115 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 52 primary-focus works
- **Psychological** (`psychological`): 36 primary-focus works
- **Social & Population** (`social`): 23 primary-focus works
- **Philosophical & Critical** (`philosophical`): 4 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 44 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 7 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 12 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 23 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Epidemiology** (`epidemiology`, approach=`social`): 22 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Public Health & Policy** (`public_health`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Sociology** (`sociology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (2017) Avoidant/Restrictive Food Intake Disorder: a Three-Dimensional Model of Neurobiology with Implications for Eti [psychiatry]
- (2018) Initial validation of the Nine Item Avoidant/Restrictive Food Intake disorder screen (NIAS): A measure of thre [epidemiology]
- (2014) Characteristics of avoidant/restrictive food intake disorder in children and adolescents: a "new disorder" in  [psychiatry]
- (2014) Prevalence and characteristics of avoidant/restrictive food intake disorder in a cohort of young patients in d [epidemiology]
- (2017) Burden and health-related quality of life of eating disorders, including Avoidant/Restrictive Food Intake Diso [epidemiology]
- (2014) Exploring avoidant/restrictive food intake disorder in eating disordered patients: a descriptive study [epidemiology]
- (2019) Development of the Pica, ARFID, and Rumination Disorder Interview, a multi-informant, semi-structured intervie [developmental_psychology]
- (2023) What do we know about the epidemiology of avoidant/restrictive food intake disorder in children and adolescent [epidemiology]
- (2021) Validation of the nine item ARFID screen (NIAS) subscales for distinguishing ARFID presentations and screening [psychiatry]
- (2015) Early-onset restrictive eating disturbances in primary school boys and girls [psychiatry]
- (2014) Predictors of outcome at 1 year in adolescents with DSM-5 restrictive eating disorders: report of the national [psychiatry]
- (2020) Prevalence and correlates of psychiatric comorbidities in children and adolescents with full and subthreshold  [psychiatry]
- (2015) Prevalence of DSM-5 avoidant/restrictive food intake disorder in a pediatric gastroenterology healthcare netwo [developmental_psychology]
- (2020) Avoidant/restrictive food intake disorder: A systematic scoping review of the current literature [psychiatry]
- (2015) Avoidant/Restrictive Food Intake Disorder: Illness and Hospital Course in Patients Hospitalized for Nutritiona [psychiatry]
- (2018) Building evidence for the use of descriptive subtypes in youth with avoidant restrictive food intake disorder [psychiatry]
- (2017) Avoidant/Restrictive Food Intake Disorder (ARFID) [developmental_psychology]
- (2020) Prevalence and Characteristics of Avoidant/Restrictive Food Intake Disorder in Adult Neurogastroenterology Pat [epidemiology]
- (2018) Clinical and psychological features of children and adolescents diagnosed with avoidant/restrictive food intak [developmental_psychology]
- (2020) Cognitive-behavioral therapy for avoidant/restrictive food intake disorder: Feasibility, acceptability, and pr [clinical_psychology]
- (2019) Further support for diagnostically meaningful ARFID symptom presentations in an adolescent medicine partial ho [developmental_psychology]
- (2016) Adult picky eaters with symptoms of avoidant/restrictive food intake disorder: comparable distress and comorbi [psychiatry]
- (2019) Eating behaviour, behavioural problems and sensory profiles of children with avoidant/restrictive food intake  [psychiatry]
- (2018) Evaluation and Treatment of Avoidant/Restrictive Food Intake Disorder (ARFID) in Adolescents [developmental_psychology]
- (2016) Update on eating disorders: current perspectives on avoidant/restrictive food intake disorder in children and  [epidemiology]

Write ONLY the valid JSON array to: `outputs/arfid/00_scout.json`
