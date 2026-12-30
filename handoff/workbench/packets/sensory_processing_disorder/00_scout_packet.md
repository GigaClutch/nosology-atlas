# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`sensory_processing_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/sensory_processing_disorder/00_scout.json`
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
`outputs/sensory_processing_disorder/00_scout.json`.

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

# TARGET DIAGNOSIS: Sensory Processing Disorder (`sensory_processing_disorder`)
- **Status:** `contested_emerging` | **Cluster:** `contested_emerging` | **Prevalence:** Unstandardized (widely used in OT, not DSM/ICD)
- **DSM-5-TR:** Not in DSM-5-TR | **ICD-11:** Not in ICD-11 | **HiTOP:** Neurodevelopmental (contested)
- **Summary:** Atypical modulation of sensory input championed in occupational therapy but excluded from DSM-5-TR due to heavy overlap with autism, ADHD, and anxiety.
- **Current Bibliography:** 42 total works (22 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 12 primary-focus works
- **Psychological** (`psychological`): 6 primary-focus works
- **Social & Population** (`social`): 4 primary-focus works
- **Philosophical & Critical** (`philosophical`): 0 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 4 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Neuroscience** (`neuroscience`, approach=`biological`): 8 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 2 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Epidemiology** (`epidemiology`, approach=`social`): 4 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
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
- (2019) Sensory Processing Sensitivity in the context of Environmental Sensitivity: A critical review and development  [neuroscience]
- (2020) Sensory Processing and Attention Profiles Among Children With Sensory Processing Disorders and Autism Spectrum [neuroscience]
- (2022) Sensory Processing Disorders in Children and Adolescents: Taking Stock of Assessment and Novel Therapeutic Too [neuroscience]
- (2019) The Importance of Sensory Processing in Mental Health: A Proposed Addition to the Research Domain Criteria (RD [clinical_psychology]
- (2008) Sensory processing disorder in a primate model: evidence from a longitudinal study of prenatal alcohol and pre [epidemiology]
- (2022) Behavioural Differences in Sensorimotor Profiles: A Comparison of Preschool-Aged Children with Sensory Process [psychiatry]
- (2019) Sensory over-responsivity: parent report, direct assessment measures, and neural architecture [epidemiology]
- (2021) Characteristics of Idiopathic Sensory Processing Disorder in Young Children [neuroscience]
- (2019) Sensory Processing Difficulties Correlate With Disease Severity and Quality of Life Among Children With Migrai [neuroscience]
- (2024) A Systematic Review of Treatment for Children with Autism Spectrum Disorder: The Sensory Processing and Sensor [epidemiology]
- (2019) Utilization of a Novel Pathway in a Tertiary Pediatric Hospital to Meet the Sensory Needs of Acutely Ill Pedia [developmental_psychology]
- (2025) Sensory processing in medically unexplained pain syndrome. A systematic review [clinical_psychology]
- (2025) Sensory Processing Measure and Sensory Integration Theory: A Scientometric and Narrative Synthesis [clinical_psychology]
- (2023) Hemispheric lateralization of white matter microstructure in children and its potential role in sensory proces [neuroscience]
- (2020) Safe Place: Clinical Utility and Feasibility of a Multi-Disciplinary Intervention for Children with Sensory Pr [psychiatry]
- (2019) PET Measures of D1, D2, and DAT Binding Are Associated With Heightened Tactile Responsivity in Rhesus Macaques [neuroscience]
- (2021) Association between cesarean section and sensory integration dysfunction in preschool children: a prospective  [epidemiology]
- (2026) Performance of Daily Living Activities of Autistic Children With Sensory Processing Difficulties: Caregivers'  [cognitive_psychology]
- (2025) A neural substrate for sensory over-responsivity defined by exogenous and endogenous brain systems [neuroscience]
- (2025) Internalizing/Externalizing Problems and Sensory Processing Alteration in Children Referred to Child Mental He [psychiatry]
- (2026) Auditory integration training techniques for brain stimulation to reduce attention deficit hyperactivity disor [developmental_psychology]
- (2019) Sensory processing of women diagnosed with genito-pelvic pain/penetration disorder: a research proposal [psychiatry]

Write ONLY the valid JSON array to: `outputs/sensory_processing_disorder/00_scout.json`
