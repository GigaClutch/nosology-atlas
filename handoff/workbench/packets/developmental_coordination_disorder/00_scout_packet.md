# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`developmental_coordination_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/developmental_coordination_disorder/00_scout.json`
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
`outputs/developmental_coordination_disorder/00_scout.json`.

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

# TARGET DIAGNOSIS: Developmental Coordination Disorder (`developmental_coordination_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `neurodevelopmental` | **Prevalence:** ~5–6% school-age children
- **DSM-5-TR:** F82 | **ICD-11:** 6A04 | **HiTOP:** Neurodevelopmental
- **Summary:** Marked impairment in acquisition and execution of coordinated motor skills; heavily comorbid with ADHD and autism yet chronically under-recognized.
- **Current Bibliography:** 280 total works (164 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 83 primary-focus works
- **Psychological** (`psychological`): 46 primary-focus works
- **Social & Population** (`social`): 32 primary-focus works
- **Philosophical & Critical** (`philosophical`): 3 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 43 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 39 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 14 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 11 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 21 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Epidemiology** (`epidemiology`, approach=`social`): 27 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Public Health & Policy** (`public_health`, approach=`social`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Sociology** (`sociology`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (2019) International clinical practice recommendations on the definition, diagnosis, assessment, intervention, and ps [neuroscience]
- (2000) Natural outcome of ADHD with developmental coordination disorder at age 22 years: a controlled, longitudinal,  [epidemiology]
- (2013) Understanding performance deficits in developmental coordination disorder: a meta-analysis of recent research [neuroscience]
- (2001) Psychosocial implications of poor motor coordination in children and adolescents [developmental_psychology]
- (2012) Developmental coordination disorder: a review and update [neuroscience]
- (2009) Prevalence of developmental coordination disorder using the DSM-IV at 7 years of age: a UK population-based st [epidemiology]
- (2002) Developmental coordination disorder: associated problems in attention, learning, and psychosocial adjustment [psychiatry]
- (2005) The Oxford-Durham study: a randomized, controlled trial of dietary supplementation with fatty acids in childre [developmental_psychology]
- (1999) Developmental coordination disorder in Swedish 7-year-old children [psychiatry]
- (2013) Efficacy of interventions to improve motor performance in children with developmental coordination disorder: a [neuroscience]
- (2011) Physical activity and fitness in children with developmental coordination disorder: a systematic review [neuroscience]
- (2013) Quality of life domains affected in children with developmental coordination disorder: a systematic review [clinical_psychology]
- (2003) Developmental coordination disorder: a review of research on subtypes and comorbidities [psychiatry]
- (2001) Clinical and research diagnostic criteria for developmental coordination disorder: a review and discussion [psychiatry]
- (2005) Developmental coordination disorder, generalized self-efficacy toward physical activity, and participation in  [developmental_psychology]
- (1999) Motor coordination and kinaesthesis in boys with attention deficit-hyperactivity disorder [neuroscience]
- (1998) Information processing deficits associated with developmental coordination disorder: a meta-analysis of resear [psychiatry]
- (2004) The relationship between motor coordination, executive functioning and attention in school aged children [cognitive_psychology]
- (2011) Developmental coordination disorder in school-aged children born very preterm and/or at very low birth weight: [developmental_psychology]
- (2012) Mental health difficulties in children with developmental coordination disorder [epidemiology]
- (2017) Cognitive and neuroimaging findings in developmental coordination disorder: new insights from a systematic rev [neuroscience]
- (2004) Sensory-motor deficits in children with developmental coordination disorder, attention deficit hyperactivity d [psychiatry]
- (2011) Brain activation associated with motor skill practice in children with developmental coordination disorder: an [neuroscience]
- (2003) Developmental coordination impairments in adulthood [cognitive_psychology]
- (2007) A trajectory of troubles: parents' impressions of the impact of developmental coordination disorder [developmental_psychology]

Write ONLY the valid JSON array to: `outputs/developmental_coordination_disorder/00_scout.json`
