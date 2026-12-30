# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`gender_dysphoria`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/gender_dysphoria/00_scout.json`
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
`outputs/gender_dysphoria/00_scout.json`.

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

# TARGET DIAGNOSIS: Gender Dysphoria / Gender Incongruence (`gender_dysphoria`)
- **Status:** `core_dsm_icd` | **Cluster:** `contested_emerging` | **Prevalence:** ~0.3–0.6% self-identified (clinical lower)
- **DSM-5-TR:** F64.0 | **ICD-11:** HA60 (moved out of Mental Disorders) | **HiTOP:** Non-psychopathological (ICD-11) / Distress (DSM-5-TR)
- **Summary:** Distress from incongruence between experienced gender and assigned sex; landmark nosological split where ICD-11 depathologized it out of mental disorders while DSM-5-TR retains it to preserve care access.
- **Current Bibliography:** 44 total works (27 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 13 primary-focus works
- **Psychological** (`psychological`): 7 primary-focus works
- **Social & Population** (`social`): 4 primary-focus works
- **Philosophical & Critical** (`philosophical`): 3 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 7 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 6 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Epidemiology** (`epidemiology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Public Health & Policy** (`public_health`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Sociology** (`sociology`, approach=`social`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (2022) Standards of Care for the Health of Transgender and Gender Diverse People, Version 8 [psychiatry]
- (2012) Standards of Care for the Health of Transsexual, Transgender, and Gender-Nonconforming People, Version 7 [clinical_psychology]
- (2009) Sex, Gender, and Pain: A Review of Recent Clinical and Experimental Findings [clinical_psychology]
- (2017) Endocrine Treatment of Gender-Dysphoric/Gender-Incongruent Persons: An Endocrine Society* Clinical Practice Gu [clinical_psychology]
- (2016) Mental Health in Lesbian, Gay, Bisexual, and Transgender (LGBT) Youth [clinical_psychology]
- (2016) Transgender people: health at the margins of society [sociology]
- (2020) Gender incongruence and gender dysphoria in childhood and adolescence—current insights in diagnostics, managem [developmental_psychology]
- (2022) Mental health in transgender individuals: a systematic review [psychiatry]
- (2016) A Review of the Status of Brain Structure Research in Transsexualism [neuroscience]
- (2018) The Biological Contributions to Gender Identity and Gender Diversity: Bringing Data to the Table [genetics]
- (2021) How gender dysphoria and incongruence became medical diagnoses – a historical review [history_of_psychiatry]
- (2022) The lived experience of gender dysphoria in autistic adults: An interpretative phenomenological analysis [lived_experience]
- (2016) Perceptions of Sex, Gender, and Puberty Suppression: A Qualitative Analysis of Transgender Youth [psychiatry]
- (2019) Gender-confirming Rhinoplasty [sociology]
- (2018) Transsexualism: A Different Viewpoint to Brain Changes [psychopharmacology]
- (2023) The influence of sex steroid treatment on insular connectivity in gender dysphoria [neuroscience]
- (2025) Examining gender-specific mental health risks after gender-affirming surgery: a national database study [clinical_psychology]
- (2022) DXA Scan Variants in Transgender Patients [psychiatry]
- (2024) Perspectives of Thai Transgender Adults on Diagnostic Criteria for Transsexualism, Gender Incongruence, and Ge [psychiatry]
- (2024) Embracing Spectrum: Celebrating LGBTQIA+ Journeys in Aesthetic Medicine: A Kaleidoscope of Identity [neuroscience]
- (2019) Improving health access for gender diverse children, youth, and emerging adults? [psychiatry]
- (2023) Gender Dysphoria and DNA [genetics]
- (2023) Partial Regret After Gender Affirmation Surgery of a 35-Year-Old Taiwanese Transgender Woman [psychiatry]
- (2021) "Masculine" Describes Gender Expressions, Not Neurobiologies: Response to Dutton and Madison (2020) [clinical_psychology]
- (2022) [Sociology of transidentity] [sociology]

Write ONLY the valid JSON array to: `outputs/gender_dysphoria/00_scout.json`
