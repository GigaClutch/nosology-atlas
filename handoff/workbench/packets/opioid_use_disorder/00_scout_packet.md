# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`opioid_use_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/opioid_use_disorder/00_scout.json`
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
`outputs/opioid_use_disorder/00_scout.json`.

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

# TARGET DIAGNOSIS: Opioid Use Disorder (`opioid_use_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `substance_addictive` | **Prevalence:** ~0.5–0.9% global / higher in North America
- **DSM-5-TR:** F11.10 / F11.20 | **ICD-11:** 6C43 | **HiTOP:** Disinhibited Externalizing
- **Summary:** Compulsive opioid use with severe physiological dependence and overdose mortality; stark intersection of pharmacology, pain medicine, socioeconomic despair, and policy.
- **Current Bibliography:** 257 total works (213 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 128 primary-focus works
- **Psychological** (`psychological`): 19 primary-focus works
- **Social & Population** (`social`): 65 primary-focus works
- **Philosophical & Critical** (`philosophical`): 1 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 79 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 11 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 11 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 27 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 8 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 10 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Epidemiology** (`epidemiology`, approach=`social`): 32 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Public Health & Policy** (`public_health`, approach=`social`): 25 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Sociology** (`sociology`, approach=`social`): 6 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (2016) CDC Guideline for Prescribing Opioids for Chronic Pain--United States, 2016 [public_health]
- (2022) CDC Clinical Practice Guideline for Prescribing Opioids for Pain - United States, 2022 [psychiatry]
- (2016) Increases in Drug and Opioid-Involved Overdose Deaths - United States, 2010-2015 [epidemiology]
- (2017) Mortality risk during and after opioid substitution treatment: systematic review and meta-analysis of cohort s [psychiatry]
- (2018) Medication for Opioid Use Disorder After Nonfatal Opioid Overdose and Association With Mortality: A Cohort Stu [epidemiology]
- (2017) Vital Signs: Changes in Opioid Prescribing in the United States, 2006-2015 [clinical_psychology]
- (2020) Comparative Effectiveness of Different Treatment Pathways for Opioid Use Disorder [psychopharmacology]
- (2021) The rise of illicit fentanyls, stimulants and the fourth wave of the opioid overdose crisis [psychiatry]
- (2015) Emergency department-initiated buprenorphine/naloxone treatment for opioid dependence: a randomized clinical t [public_health]
- (2014) Buprenorphine maintenance versus placebo or methadone maintenance for opioid dependence [psychiatry]
- (2017) Prescription Opioid Use, Misuse, and Use Disorders in U.S. Adults: 2015 National Survey on Drug Use and Health [epidemiology]
- (2001) Cellular and synaptic adaptations mediating opioid dependence [neuroscience]
- (1999) A validity study of the SSAGA--a comparison with the SCAN [anthropology]
- (2018) Opioid Use Disorder Documented at Delivery Hospitalization - United States, 1999-2014 [public_health]
- (2013) Global burden of disease attributable to illicit drug use and dependence: findings from the Global Burden of D [epidemiology]
- (2018) Comparative effectiveness of extended-release naltrexone versus buprenorphine-naloxone for opioid relapse prev [psychopharmacology]
- (2017) Committee Opinion No. 711: Opioid Use and Opioid Use Disorder in Pregnancy [sociology]
- (2009) Methadone maintenance therapy versus no opioid replacement therapy for opioid dependence [psychiatry]
- (2021) Association of Opioid Agonist Treatment With All-Cause Mortality and Specific Causes of Death Among People Wit [psychiatry]
- (2020) Opioid use disorder [neuroscience]
- (2015) American Society of Addiction Medicine (ASAM) National Practice Guideline for the Use of Medications in the Tr [public_health]
- (2019) Prevention and Treatment of Opioid Misuse and Addiction: A Review [psychiatry]
- (2021) Neonatal Abstinence Syndrome and Maternal Opioid-Related Diagnoses in the US, 2010-2017 [psychiatry]
- (2021) The changing opioid crisis: development, challenges and opportunities [psychiatry]
- (2011) Adjunctive counseling during brief and extended buprenorphine-naloxone treatment for prescription opioid depen [psychiatry]

Write ONLY the valid JSON array to: `outputs/opioid_use_disorder/00_scout.json`
