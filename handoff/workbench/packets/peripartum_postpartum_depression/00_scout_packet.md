# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`peripartum_postpartum_depression`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/peripartum_postpartum_depression/00_scout.json`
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
`outputs/peripartum_postpartum_depression/00_scout.json`.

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

# TARGET DIAGNOSIS: Peripartum / Postpartum Depression (`peripartum_postpartum_depression`)
- **Status:** `core_dsm_icd` | **Cluster:** `mood` | **Prevalence:** ~12–17% of postpartum mothers
- **DSM-5-TR:** F32.x / F53.0 | **ICD-11:** 6E20 | **HiTOP:** Internalizing (Distress)
- **Summary:** Depressive onset during pregnancy or postpartum; illustrates interplay of dramatic endocrine shifts, sleep deprivation, and social caregiving structures.
- **Current Bibliography:** 279 total works (224 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 94 primary-focus works
- **Psychological** (`psychological`): 63 primary-focus works
- **Social & Population** (`social`): 64 primary-focus works
- **Philosophical & Critical** (`philosophical`): 3 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 72 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 9 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 4 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 9 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 24 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 38 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Epidemiology** (`epidemiology`, approach=`social`): 54 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Public Health & Policy** (`public_health`, approach=`social`): 7 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Sociology** (`sociology`, approach=`social`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (2005) Perinatal depression: a systematic review of prevalence and incidence [epidemiology]
- (2004) Antenatal risk factors for postpartum depression: a synthesis of recent literature [psychiatry]
- (2001) Predictors of postpartum depression: an update [cognitive_psychology]
- (2013) Postpartum depression: current status and future directions [clinical_psychology]
- (2017) A systematic review and meta-regression of the prevalence and incidence of perinatal depression [epidemiology]
- (2019) Consequences of maternal postpartum depression: A systematic review of maternal and infant outcomes [developmental_psychology]
- (2010) Postpartum depression effects on early interactions, parenting, and safety practices: a review [developmental_psychology]
- (2016) Epidemiology of maternal depression, risk factors, and child outcomes in low-income and middle-income countrie [epidemiology]
- (2009) A systematic review of studies validating the Edinburgh Postnatal Depression Scale in antepartum and postpartu [psychiatry]
- (2010) Prenatal and postpartum depression in fathers and its association with maternal depression: a meta-analysis [developmental_psychology]
- (1996) The impact of postnatal depression and associated adversity on early mother-infant interactions and later infa [developmental_psychology]
- (2018) Prevalence and incidence of postpartum depression among healthy mothers: A systematic review and meta-analysis [epidemiology]
- (2005) Perinatal depression: prevalence, screening accuracy, and screening outcomes [epidemiology]
- (2014) Perinatal mental illness: definition, description and aetiology [psychiatry]
- (2008) Cognitive behaviour therapy-based intervention by community health workers for mothers with depression and the [developmental_psychology]
- (2020) Elevated depression and anxiety symptoms among pregnant individuals during the COVID-19 pandemic [clinical_psychology]
- (2000) Effects of gonadal steroids in women with a history of postpartum depression [psychiatry]
- (2018) ACOG Committee Opinion No. 757: Screening for Perinatal Depression [psychiatry]
- (2021) Mapping global prevalence of depression among postpartum women [epidemiology]
- (2003) The effect of postpartum depression on child cognitive development and behavior: a review and critical analysi [developmental_psychology]
- (2006) Postpartum depression help-seeking barriers and maternal treatment preferences: a qualitative systematic revie [psychiatry]
- (2015) Magnitude and risk factors for postpartum symptoms: a literature review [epidemiology]
- (2008) Risk factors for antenatal depression, postnatal depression and parenting stress [psychiatry]
- (2020) Association Between Maternal Perinatal Depression and Anxiety and Child and Adolescent Development: A Meta-ana [developmental_psychology]
- (2015) Biological and psychosocial predictors of postpartum depression: systematic review and call for integration [clinical_psychology]

Write ONLY the valid JSON array to: `outputs/peripartum_postpartum_depression/00_scout.json`
