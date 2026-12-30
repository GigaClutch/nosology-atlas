# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`obsessive_compulsive_personality_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/obsessive_compulsive_personality_disorder/00_scout.json`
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
`outputs/obsessive_compulsive_personality_disorder/00_scout.json`.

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

# TARGET DIAGNOSIS: Obsessive-Compulsive Personality Disorder (`obsessive_compulsive_personality_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `personality` | **Prevalence:** ~2.1–3.2% community
- **DSM-5-TR:** F60.5 | **ICD-11:** 6D11.4 (Anankastia) | **HiTOP:** Internalizing / Low Disinhibition (Compulsivity)
- **Summary:** Rigid preoccupation with orderliness, perfectionism, and control; conceptually distinct from ego-dystonic OCD yet frequently conflated in popular usage.
- **Current Bibliography:** 243 total works (96 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 50 primary-focus works
- **Psychological** (`psychological`): 24 primary-focus works
- **Social & Population** (`social`): 16 primary-focus works
- **Philosophical & Critical** (`philosophical`): 6 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 36 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 8 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 4 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 21 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Epidemiology** (`epidemiology`, approach=`social`): 14 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Public Health & Policy** (`public_health`, approach=`social`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Sociology** (`sociology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 5 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (2010) Probing compulsive and impulsive behaviors, from animal models to endophenotypes: a narrative review [psychopharmacology]
- (2002) Functional impairment in patients with schizotypal, borderline, avoidant, or obsessive-compulsive personality  [epidemiology]
- (2006) The Brown Longitudinal Obsessive Compulsive Study: clinical features and symptoms of the sample at intake [epidemiology]
- (2003) Childhood obsessive-compulsive personality traits in adult women with eating disorders: defining a broader eat [psychiatry]
- (2005) Stability of functional impairment in patients with schizotypal, borderline, avoidant, or obsessive-compulsive [clinical_psychology]
- (2005) Two-year prevalence and stability of individual DSM-IV criteria for schizotypal, borderline, avoidant, and obs [epidemiology]
- (2000) Mood, personality disorder symptoms and disability in obsessive compulsive hoarders: a comparison with clinica [clinical_psychology]
- (1994) Factor analysis of symptom subtypes of obsessive compulsive disorder and their relation to personality and tic [psychiatry]
- (1993) The nature and measurement of compulsive indecisiveness [clinical_psychology]
- (1996) Hoarding and obsessive-compulsive symptoms [clinical_psychology]
- (2006) Early alliance, alliance ruptures, and symptom change in a nonrandomized trial of cognitive therapy for avoida [clinical_psychology]
- (2002) Anorexia nervosa: obsessive-compulsive disorder, obsessive-compulsive personality disorder, or neither? [clinical_psychology]
- (2020) Work Addiction, Obsessive-Compulsive Personality Disorder, Burn-Out, and Global Burden of Disease: Implication [public_health]
- (2008) OCD with comorbid OCPD: a subtype of OCD? [epidemiology]
- (1997) Obsessive compulsive comorbidity in the dieting disorders [psychiatry]
- (1997) Predictive value of obsessive-compulsive personality disorder in antiobsessional pharmacological treatment [psychopharmacology]
- (2005) Who sees trees before forest? The obsessive-compulsive style of visual attention [clinical_psychology]
- (2012) Prevalence, correlates, and comorbidity of DSM-IV obsessive-compulsive personality disorder: results from the  [epidemiology]
- (2015) Obsessive-compulsive personality disorder: a current review [epidemiology]
- (2002) Confirmatory factor analysis of DSM-IV borderline, schizotypal, avoidant and obsessive-compulsive personality  [psychiatry]
- (2012) A five-factor measure of obsessive-compulsive personality traits [clinical_psychology]
- (2011) Obsessive compulsive personality disorder as a predictor of exposure and ritual prevention outcome for obsessi [clinical_psychology]
- (2007) Does obsessive-compulsive personality disorder belong within the obsessive-compulsive spectrum? [phenomenology]
- (2004) DSM-IV obsessive-compulsive personality disorder: prevalence in patients with anxiety disorders and in healthy [psychiatry]
- (2015) The neuropsychology of obsessive-compulsive personality disorder: a new analysis [cognitive_psychology]

Write ONLY the valid JSON array to: `outputs/obsessive_compulsive_personality_disorder/00_scout.json`
