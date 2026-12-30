# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`dissociative_identity_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/dissociative_identity_disorder/00_scout.json`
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
`outputs/dissociative_identity_disorder/00_scout.json`.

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

# TARGET DIAGNOSIS: Dissociative Identity Disorder (`dissociative_identity_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `somatic_dissociative` | **Prevalence:** ~1.0–1.5% (contested range: 0.1–1.5%)
- **DSM-5-TR:** F44.81 | **ICD-11:** 6B64 | **HiTOP:** Internalizing / Trauma-Dissociative
- **Summary:** Disruption of identity characterized by two or more distinct personality states and amnesia; one of psychiatry's sharpest battlegrounds between the trauma model and sociocognitive/iatrogenic models.
- **Current Bibliography:** 269 total works (176 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 119 primary-focus works
- **Psychological** (`psychological`): 28 primary-focus works
- **Social & Population** (`social`): 16 primary-focus works
- **Philosophical & Critical** (`philosophical`): 13 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 97 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 20 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 22 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 4 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Epidemiology** (`epidemiology`, approach=`social`): 10 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Public Health & Policy** (`public_health`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Sociology** (`sociology`, approach=`social`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 6 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 4 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (1993) Validity of the Dissociative Experiences Scale in screening for multiple personality disorder: a multicenter s [psychiatry]
- (1986) The clinical phenomenology of multiple personality disorder: review of 100 recent cases [phenomenology]
- (2006) Hippocampal and amygdalar volumes in dissociative identity disorder [neuroscience]
- (2011) Guidelines for treating dissociative identity disorder in adults, third revision [psychiatry]
- (1989) Multiple personality disorder: an analysis of 236 cases [psychiatry]
- (2007) Prevalence of dissociative disorders among women in the general population [psychiatry]
- (2013) Dissociative disorders in DSM-5 [clinical_psychology]
- (1990) Structured interview data on 102 cases of multiple personality disorder from four centers [psychiatry]
- (1984) Treatment of multiple personality disorder. A study of 33 cases [psychiatry]
- (1991) Epidemiology of multiple personality disorder and dissociation [epidemiology]
- (2006) Prevalence of dissociative disorders in psychiatric outpatients [psychiatry]
- (1993) Multiple personality disorder in The Netherlands: a clinical investigation of 71 patients [psychiatry]
- (2006) Psychobiological characteristics of dissociative identity disorder: a symptom provocation study [psychiatry]
- (1987) First-rank symptoms as a diagnostic clue to multiple personality disorder [psychiatry]
- (1991) Disintegrated experience: the dissociative disorders revisited [clinical_psychology]
- (2014) Dissociative identity disorder: An empirical overview [psychiatry]
- (2008) Amygdala and hippocampal volumes and cognition in adult survivors of childhood abuse with dissociative disorde [neuroscience]
- (2006) Dissociative disorders among adults in the community, impaired functioning, and axis I and II comorbidity [epidemiology]
- (1992) Clinical phenomenology of child and adolescent dissociative disorders [phenomenology]
- (1998) Frequency of dissociative disorders among psychiatric inpatients in a Turkish University Clinic [psychiatry]
- (1997) Dissociative detachment relates to psychotic symptoms and personality decompensation [psychiatry]
- (2005) Dissociative disorders [clinical_psychology]
- (1996) Lifetime axis I and II comorbidity and childhood trauma history in dissociative identity disorder [psychiatry]
- (1994) Multiple identity enactments and multiple personality disorder: a sociocognitive perspective [anthropology]
- (1997) Objective documentation of child abuse and dissociation in 12 murderers with dissociative identity disorder [psychiatry]

Write ONLY the valid JSON array to: `outputs/dissociative_identity_disorder/00_scout.json`
