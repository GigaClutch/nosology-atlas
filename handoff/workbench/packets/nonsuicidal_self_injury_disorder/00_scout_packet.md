# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`nonsuicidal_self_injury_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/nonsuicidal_self_injury_disorder/00_scout.json`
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
`outputs/nonsuicidal_self_injury_disorder/00_scout.json`.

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

# TARGET DIAGNOSIS: Non-Suicidal Self-Injury Disorder (`nonsuicidal_self_injury_disorder`)
- **Status:** `contested_emerging` | **Cluster:** `contested_emerging` | **Prevalence:** ~1.5–6% youth (behavior higher than disorder threshold)
- **DSM-5-TR:** Section III (Condition for Further Study) | **ICD-11:** MB23.E (Symptom/sign, not disorder) | **HiTOP:** Internalizing (Distress)
- **Summary:** Repetitive deliberate self-harm without suicidal intent; proposed as an independent diagnosis to separate self-injury from Borderline PD assumptions.
- **Current Bibliography:** 42 total works (28 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 21 primary-focus works
- **Psychological** (`psychological`): 1 primary-focus works
- **Social & Population** (`social`): 6 primary-focus works
- **Philosophical & Critical** (`philosophical`): 0 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 19 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Epidemiology** (`epidemiology`, approach=`social`): 6 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Public Health & Policy** (`public_health`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Sociology** (`sociology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (2012) International prevalence of adolescent non-suicidal self-injury and deliberate self-harm [psychiatry]
- (2017) Nonsuicidal Self-injury: A Systematic Review [epidemiology]
- (2019) Emotion dysregulation and non-suicidal self-injury: A systematic review and meta-analysis [psychiatry]
- (2017) Non-suicidal Self-Injury in Adolescence [epidemiology]
- (2015) The DSM-5 diagnosis of nonsuicidal self-injury disorder: a review of the empirical literature [psychiatry]
- (2022) Global prevalence and characteristics of non-suicidal self-injury between 2010 and 2021 among a non-clinical s [psychiatry]
- (2023) Non-suicidal self-injury in Chinese population: a scoping review of prevalence, method, risk factors and preve [epidemiology]
- (2023) The prevalence of self-injury in adolescence: a systematic review and meta-analysis [psychiatry]
- (2020) Nonsuicidal Self-Injury: Diagnostic Challenges And Current Perspectives [psychiatry]
- (2018) Characterizing gender differences in nonsuicidal self-injury: Evidence from a large clinical sample of adolesc [psychiatry]
- (2021) Advancing a temporal framework for understanding the biology of nonsuicidal self- injury: An expert review [neuroscience]
- (2018) The DSM-5 nonsuicidal self-injury disorder among incoming college students: Prevalence and associations with 1 [epidemiology]
- (2016) The prevalence of Nonsuicidal Self-Injury (NSSI) in a representative sample of the German population [psychiatry]
- (2020) Self-injury from early adolescence to early adulthood: age-related course, recurrence, and services use in mal [epidemiology]
- (2020) Non-suicidal self-injury disorder as a stand-alone diagnosis in a consecutive help-seeking sample of adolescen [psychiatry]
- (2016) Suicidality in Bipolar Disorder: The Role of Emotion‐Triggered Impulsivity [psychiatry]
- (2014) Non-suicidal self-injury disorder in a community sample of adults [psychiatry]
- (2024) The quest for a biological phenotype of adolescent non-suicidal self-injury: a machine-learning approach [psychiatry]
- (2021) Profile of non-suicidal self-injury in adolescents: interface with impulsiveness and loneliness [epidemiology]
- (2023) DSM-5 Non-Suicidal Self-Injury Disorder in a Clinical Sample of Adolescents with Recurrent Self-Harm Behavior [psychiatry]
- (2023) Enhanced reactive inhibition in adolescents with non‐suicidal self‐injury disorder [neuroscience]
- (2026) Non-suicidal self-injury: proposal to shift designation from disorder to a clinical specifier [psychiatry]
- (2025) Feasibility study of an embodied and embedded mindfulness- and compassion-based intervention for non-suicidal  [clinical_psychology]
- (2025) Association analysis of suicide risk assessed with Mini International Neuropsychiatric Interviews’ Suicidality [psychiatry]
- (2026) Parents' coping with their adolescent's negative emotions following internet-delivered emotion regulation ther [psychiatry]

Write ONLY the valid JSON array to: `outputs/nonsuicidal_self_injury_disorder/00_scout.json`
