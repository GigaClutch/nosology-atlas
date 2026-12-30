# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`dissociative_amnesia`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).
- **Exact Output Path (write ONLY this file):** `outputs/dissociative_amnesia/00_scout.json`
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
`outputs/dissociative_amnesia/00_scout.json`.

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

# TARGET DIAGNOSIS: Dissociative Amnesia (`dissociative_amnesia`)
- **Status:** `core_dsm_icd` | **Cluster:** `somatic_dissociative` | **Prevalence:** ~0.8–1.8% (strongly contested)
- **DSM-5-TR:** F44.0 / F44.1 | **ICD-11:** 6B61 | **HiTOP:** Internalizing / Trauma-Dissociative
- **Summary:** Inability to recall important autobiographical information, typically traumatic; sits at the heart of the 'repressed memory' debate between trauma clinicians and cognitive memory scientists.
- **Current Bibliography:** 221 total works (101 primary-focus works)

## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH
- **Biological & Biomedical** (`biological`): 69 primary-focus works
- **Psychological** (`psychological`): 20 primary-focus works
- **Social & Population** (`social`): 10 primary-focus works
- **Philosophical & Critical** (`philosophical`): 2 primary-focus works

## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)
- **Psychiatry & Clinical Medicine** (`psychiatry`, approach=`biological`): 39 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Neuroscience** (`neuroscience`, approach=`biological`): 29 primary works → *WELL COVERED — ONLY ADD MISSING LANDMARKS*
- **Genetics & Genomics** (`genetics`, approach=`biological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Psychopharmacology** (`psychopharmacology`, approach=`biological`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Clinical Psychology** (`clinical_psychology`, approach=`psychological`): 7 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Cognitive Psychology & Science** (`cognitive_psychology`, approach=`psychological`): 13 primary works → *MODERATE — ADD KEY MONOGRAPHS/REVIEWS*
- **Developmental Psychology** (`developmental_psychology`, approach=`psychological`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Epidemiology** (`epidemiology`, approach=`social`): 5 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Public Health & Policy** (`public_health`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Sociology** (`sociology`, approach=`social`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Anthropology & Cross-Cultural** (`anthropology`, approach=`social`): 3 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **History of Psychiatry** (`history_of_psychiatry`, approach=`social`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Philosophy of Psychiatry** (`philosophy_of_psychiatry`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Phenomenology** (`phenomenology`, approach=`philosophical`): 1 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Bioethics & Mental Health Law** (`bioethics_law`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Critical Psychiatry** (`critical_psychiatry`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*
- **Lived Experience & Mad Studies** (`lived_experience`, approach=`philosophical`): 0 primary works → *HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES*

## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)
- (2011) Dissociative disorders in DSM-5 [epidemiology]
- (2001) Psychiatric disorders among tortured Bhutanese refugees in Nepal [psychiatry]
- (2008) Amygdala and hippocampal volumes and cognition in adult survivors of childhood abuse with dissociative disorde [neuroscience]
- (2006) Dissociative disorders among adults in the community, impaired functioning, and axis I and II comorbidity [epidemiology]
- (2015) Functional (Psychogenic) Cognitive Disorders: A Perspective from the Neurology Clinic [neuroscience]
- (2014) Dissociative amnesia [neuroscience]
- (2003) Psychogenic amnesia [neuroscience]
- (1994) The Autobiographical Memory Interview (AMI) in organic and psychogenic amnesia [clinical_psychology]
- (2009) Functional brain imaging in 14 patients with dissociative amnesia reveals right inferolateral prefrontal hypom [psychiatry]
- (1987) Amnesia: organic and psychogenic [psychiatry]
- (1997) A PET Study of Persistent Psychogenic Amnesia Covering the Whole Life Span [psychiatry]
- (1994) The great escape: a neuropsychological study of psychogenic amnesia [cognitive_psychology]
- (2010) Memory repression: brain mechanisms underlying dissociative amnesia [neuroscience]
- (2007) Dissociative disorders in the psychiatric emergency ward [psychiatry]
- (2012) Global functioning and disability in dissociative disorders [psychiatry]
- (1997) Impaired episodic memory retrieval in a case of probable psychogenic amnesia [psychiatry]
- (1999) Dissociative detachment and memory impairment: reversible amnesia or encoding failure? [psychiatry]
- (2019) A correlation network analysis of dissociative experiences [psychiatry]
- (1998) The dissociative disorders. Rarely considered and underdiagnosed [psychiatry]
- (2008) A case of persistent retrograde amnesia following a dissociative fugue: neuropsychological and neurofunctional [cognitive_psychology]
- (1995) Persistent retrograde, amnesia following a minor trauma [psychiatry]
- (2005) The validity of DSM-IV dissociative disorders categories in south-west Uganda [anthropology]
- (1998) Questionable validity of 'dissociative amnesia' in trauma victims. Evidence from prospective studies [psychiatry]
- (1996) Neural mechanisms in dissociative amnesia for childhood abuse: relevance to the current controversy surroundin [psychiatry]
- (2010) Dissociative disorders in a psychiatric institute in India--a selected review and patterns over a decade [psychiatry]

Write ONLY the valid JSON array to: `outputs/dissociative_amnesia/00_scout.json`
