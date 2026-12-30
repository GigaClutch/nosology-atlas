# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`trichotillomania`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/trichotillomania/00_scout.json`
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
`outputs/trichotillomania/00_scout.json`.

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

# TARGET DIAGNOSIS: Trichotillomania (Hair-Pulling Disorder) (`trichotillomania`)
- **Status:** `core_dsm_icd` | **Cluster:** `obsessive_compulsive` | **Prevalence:** ~1.1% (12-mo) / ~1.7% lifetime
- **DSM-5-TR:** F63.3 | **ICD-11:** 6B25.0 | **HiTOP:** Internalizing / Compulsivity
- **Summary:** Recurrent hair-pulling resulting in hair loss despite repeated attempts to stop; grouped among body-focused repetitive behaviors.
- **Current Bibliography:** 280 total works (109 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 70 primary-focus works
- **Psychological** (`psychological`): 26 primary-focus works
- **Social & Population** (`social`): 7 primary-focus works
- **Philosophical & Critical** (`philosophical`): 6 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 51 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 8 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 11 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 19 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 7 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Epidemiology** (`epidemiology`, approach=`social`): 6 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Public Health & Policy** (`public_health`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Sociology** (`sociology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 4 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (1989) A double-blind comparison of clomipramine and desipramine in the treatment of trichotillomania (hair pulling) [psychiatry]
- (1991) Characteristics of 60 adult chronic hair pullers [psychiatry]
- (2009) N-acetylcysteine, a glutamate modulator, in the treatment of trichotillomania: a double-blind, placebo-control [psychiatry]
- (2006) The Trichotillomania Impact Project (TIP): exploring phenomenology, functional impairment, and treatment utili [psychiatry]
- (2000) A placebo-controlled trial of cognitive-behavioral therapy and clomipramine in trichotillomania [psychiatry]
- (2009) Multiple rare SAPAP3 missense variants in trichotillomania and OCD [psychiatry]
- (2006) A controlled evaluation of acceptance and commitment therapy plus habit reversal for trichotillomania [clinical_psychology]
- (2007) Systematic review: pharmacological and behavioral treatment for trichotillomania [psychopharmacology]
- (2016) Trichotillomania [psychiatry]
- (2010) Trichotillomania (hair pulling disorder), skin picking disorder, and stereotypic movement disorder: toward DSM [psychiatry]
- (1997) Reduced basal ganglia volumes in trichotillomania measured via morphometric magnetic resonance imaging [neuroscience]
- (1991) A placebo-controlled, double-blind crossover study of fluoxetine in trichotillomania [psychiatry]
- (2013) N-Acetylcysteine in the treatment of pediatric trichotillomania: a randomized, double-blind, placebo-controlle [developmental_psychology]
- (2010) Trichotillomania: A current review [clinical_psychology]
- (2003) Treatment of trichotillomania with behavioral therapy or fluoxetine: a randomized, waiting-list controlled stu [psychiatry]
- (2004) Barbering (fur and whisker trimming) by laboratory mice as a model of human trichotillomania and obsessive-com [psychiatry]
- (2012) How related are hair pulling disorder (trichotillomania) and skin picking disorder? A review of evidence for c [clinical_psychology]
- (2020) Prevalence, gender correlates, and co-morbidity of trichotillomania [psychiatry]
- (1992) Trichotillomania. An obsessive compulsive spectrum disorder? [psychiatry]
- (2005) Trichotillomania: impact on psychosocial functioning and quality of life [clinical_psychology]
- (2014) Treating trichotillomania: a meta-analysis of treatment effects and moderators for behavior therapy and seroto [psychiatry]
- (2002) Trichotillomania and skin-picking: a phenomenological comparison [phenomenology]
- (1991) Annotation: trichotillomania [epidemiology]
- (1998) Trichobezoars in trichotillomania: case report and literature overview [psychiatry]
- (1995) Childhood trichotillomania: clinical phenomenology, comorbidity, and family genetics [psychiatry]

Write ONLY the valid JSON array to: `outputs/trichotillomania/00_scout.json`
