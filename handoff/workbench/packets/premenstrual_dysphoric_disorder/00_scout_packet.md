# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`premenstrual_dysphoric_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/premenstrual_dysphoric_disorder/00_scout.json`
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
`outputs/premenstrual_dysphoric_disorder/00_scout.json`.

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

# TARGET DIAGNOSIS: Premenstrual Dysphoric Disorder (`premenstrual_dysphoric_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `mood` | **Prevalence:** ~1.8–5% of menstruating individuals
- **DSM-5-TR:** N94.3 | **ICD-11:** GA34.41 | **HiTOP:** Internalizing (Distress)
- **Summary:** Severe cyclical mood and somatic disturbance during the luteal phase tied to neurosteroid sensitivity; debated across feminist sociology, gynecology, and psychiatry.
- **Current Bibliography:** 259 total works (172 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 110 primary-focus works
- **Psychological** (`psychological`): 22 primary-focus works
- **Social & Population** (`social`): 38 primary-focus works
- **Philosophical & Critical** (`philosophical`): 2 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 77 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 19 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 12 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 17 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Epidemiology** (`epidemiology`, approach=`social`): 34 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Public Health & Policy** (`public_health`, approach=`social`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Sociology** (`sociology`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (2003) The premenstrual symptoms screening tool (PSST) for clinicians [psychiatry]
- (2008) Premenstrual syndrome [psychiatry]
- (2006) Daily Record of Severity of Problems (DRSP): reliability and validity [psychiatry]
- (2002) Prevalence, incidence and stability of premenstrual dysphoric disorder in the community [epidemiology]
- (2002) Cortical gamma-aminobutyric acid levels across the menstrual cycle in healthy women and those with premenstrua [psychiatry]
- (2003) The prevalence, impairment, impact, and burden of premenstrual dysphoric disorder (PMS/PMDD) [epidemiology]
- (2012) Premenstrual dysphoric disorder: evidence for a new category for DSM-5 [epidemiology]
- (2005) Efficacy of a new low-dose oral contraceptive with drospirenone in premenstrual dysphoric disorder [psychiatry]
- (2001) Allopregnanolone levels and reactivity to mental stress in premenstrual dysphoric disorder [psychiatry]
- (2015) Premenstrual Dysphoric Disorder: Epidemiology and Treatment [epidemiology]
- (2017) Premenstrual Dysphoric Disorder Symptoms Following Ovarian Suppression: Triggered by Change in Ovarian Steroid [psychiatry]
- (1997) Symptomatic improvement of premenstrual dysphoric disorder with sertraline treatment. A randomized controlled  [psychiatry]
- (2003) Premenstrual syndrome and premenstrual dysphoric disorder: definitions and diagnosis [psychiatry]
- (2005) Treatment of premenstrual dysphoric disorder with a new drospirenone-containing oral contraceptive formulation [psychiatry]
- (2016) Premenstrual Syndrome and Premenstrual Dysphoric Disorder [psychiatry]
- (2015) Premenstrual syndrome: A mini review [neuroscience]
- (2009) Premenstrual syndrome and premenstrual dysphoric disorder: quality of life and burden of illness [epidemiology]
- (2002) Prevalence and predictors of premenstrual dysphoric disorder (PMDD) in older premenopausal women. The Harvard  [epidemiology]
- (2010) Sleep, Hormones, and Circadian Rhythms throughout the Menstrual Cycle in Healthy Women and Women with Premenst [psychiatry]
- (2016) 5α-Reductase Inhibition Prevents the Luteal Phase Increase in Plasma Allopregnanolone Levels and Mitigates Sym [psychopharmacology]
- (2018) Premenstrual disorders [clinical_psychology]
- (2020) Allopregnanolone in premenstrual dysphoric disorder (PMDD): Evidence for dysregulated sensitivity to GABA-A re [neuroscience]
- (2012) Pathophysiology of premenstrual syndrome and premenstrual dysphoric disorder [neuroscience]
- (2007) Risk for premenstrual dysphoric disorder is associated with genetic variation in ESR1, the estrogen receptor a [psychiatry]
- (2006) Prevalence of premenstrual syndrome and premenstrual dysphoric disorder in Japanese women [epidemiology]

Write ONLY the valid JSON array to: `outputs/premenstrual_dysphoric_disorder/00_scout.json`
