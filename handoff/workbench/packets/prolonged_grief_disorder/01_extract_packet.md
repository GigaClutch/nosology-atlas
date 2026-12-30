# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`prolonged_grief_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/prolonged_grief_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 15 scouted landmarks) across 17 disciplines

---

# Agent 3 — Stratified Evidence Extraction Specification (External Handoff)

## Role & Scope
You are **Agent 3 (Evidence Extraction Agent)** for **Nosology Atlas**, an interdisciplinary meta-research platform mapping psychiatric diagnoses across **4 Broad Epistemic Approaches** and **17 Granular Disciplines**.

Your sole task is to read the **SOURCE PAPERS** provided below and output a **single JSON array** containing one structured extraction object for **every paper** in the packet. Stay strictly within the source texts provided — do NOT invent findings, sample sizes, comorbidities, or quotes that do not appear in each paper's `SOURCE_TEXT`.

## Strict Output Rules
1. Return **ONLY** a valid JSON array `[ { ... }, { ... } ]` (wrapped in a ` ```json ` block or raw JSON; no prose before or after).
2. Include **every single `paper_id`** listed in the packet (exact string match, e.g. `"P-1A2B3C4D5E"`).
3. **HARD VERBATIM QUOTE RULE (PROGRAMMATICALLY VERIFIED):**
   - For each paper with substantive text (>150 chars), extract **1–2 `verbatim_excerpts`**.
   - Every `quote` MUST be **copied character-for-character (exact contiguous substring, 40–280 characters)** from that paper's `SOURCE_TEXT` below!
   - Do **NOT** paraphrase, add `[...]`, merge non-contiguous sentences, or fix typos inside `quote`. Our Python verifier checks exact substring match and rejects any modified quote!
4. **ALLOWED ENUMS (use exact lowercase strings):**
   - `primary_discipline` & `secondary_disciplines` items (choose the most specific distinct field):
     - Biological: `"psychiatry"` | `"neuroscience"` | `"genetics"` | `"psychopharmacology"`
     - Psychological: `"clinical_psychology"` | `"cognitive_psychology"` | `"developmental_psychology"`
     - Social: `"epidemiology"` | `"public_health"` | `"sociology"` | `"anthropology"` | `"history_of_psychiatry"`
     - Philosophical & Critical: `"philosophy_of_psychiatry"` | `"phenomenology"` | `"bioethics_law"` | `"critical_psychiatry"` | `"lived_experience"`
   - `epistemic_tier`:
     - `"mainstream_consensus"` | `"active_debate"` | `"heterodox_minority"` | `"fringe_or_discredited"` | `"historical"`
   - `validity_stance`:
     - `"supportive"` | `"mixed_critical"` | `"skeptical"` | `"not_addressed"`
   - `study_design` (use canonical snake_case):
     - `"meta_analysis"` | `"systematic_review"` | `"rct"` | `"genetics_gwas"` | `"neuroimaging"` | `"epidemiological_cohort"` | `"qualitative"` | `"philosophical_conceptual"` | `"historical"` | `"clinical_guideline"` | `"review_or_commentary"`
   - `key_findings[].dimension`:
     - `"validity_state_of_research"` | `"controversy_fault_lines"` | `"biopsychosocial_balance"` | `"historical_trajectory"` | `"interdisciplinary_interfaces"` | `"mainstream_vs_fringe"` | `"nosology_heterogeneity"` | `"evidence_quality_replication"` | `"treatment_landscape"` | `"cross_cultural_demographic"` | `"lived_experience_epistemic"`
   - `key_findings[].strength`:
     - `"strong"` | `"moderate"` | `"preliminary"` | `"theoretical"`
5. **Biopsychosocial Weights (`bps_bio`, `bps_psycho`, `bps_social`):**
   - Three floats in `[0.0, 1.0]` summing to `1.0` (e.g. `0.7, 0.2, 0.1`) reflecting **this paper's causal emphasis** (NOT your personal view of the condition!).
   - A GWAS or neuroimaging study should score high `bps_bio` (0.65–0.90); a CBT trial or cognitive-process paper high `bps_psycho`; a cultural/stigma/sociology/critical-psychiatry paper high `bps_social`!

## Exact JSON Schema (Per Paper Object)
```json
[
  {
    "paper_id": "P-XXXXXXXXXX",
    "primary_discipline": "psychiatry",
    "secondary_disciplines": ["clinical_psychology"],
    "epistemic_tier": "active_debate",
    "study_design": "meta_analysis",
    "sample_size": 4250,
    "population_region": "North America / Europe",
    "bps_bio": 0.35,
    "bps_psycho": 0.45,
    "bps_social": 0.20,
    "validity_stance": "mixed_critical",
    "controversy_themes": ["diagnostic_boundary_overlap", "cultural_variance"],
    "key_findings": [
      {
        "dimension": "validity_state_of_research",
        "claim": "Concise, specific finding strictly supported by SOURCE_TEXT.",
        "strength": "strong"
      }
    ],
    "fringe_or_heterodox_theories": [
      {
        "theory_name": "Name of heterodox/contested model if discussed in paper (else empty array [])",
        "tier": "heterodox_minority",
        "summary": "1-sentence charitable summary.",
        "evidence_assessment": "1-sentence evidence evaluation."
      }
    ],
    "comorbidity_mentions": [
      {
        "condition_name": "Exact diagnosis name if co-occurrence is reported (else empty array [])",
        "odds_ratio": null,
        "co_occurrence_pct": 38.5,
        "note": "Brief context from SOURCE_TEXT."
      }
    ],
    "verbatim_excerpts": [
      {
        "quote": "Exact contiguous substring copied verbatim from SOURCE_TEXT without edits.",
        "context": "What claim this excerpt anchors."
      }
    ]
  }
]
```

## Checklist Before Returning JSON
- [ ] Every `paper_id` from the packet is present exactly once.
- [ ] Every `quote` is an unmodified verbatim substring of its paper's `SOURCE_TEXT`.
- [ ] `sample_size` is an integer or `null` (never a string like `"N=500"`).
- [ ] `bps_bio + bps_psycho + bps_social` ≈ `1.0` on every item.
- [ ] Output is valid, parseable JSON with no trailing commas.

---

# TARGET DIAGNOSIS: Prolonged Grief Disorder (`prolonged_grief_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `trauma_stress` | **Prevalence:** ~7–10% of bereaved adults (~0.9% pop)
- **DSM-5-TR:** F43.81 | **ICD-11:** 6B42 | **HiTOP:** Internalizing (Distress)
- **Summary:** Intense, disabling yearning and identity disruption persisting long after bereavement; added to DSM-5-TR in 2022 amidst intense philosophical debate over medicalizing grief.
- **Total Corpus Surveyed:** 283 works | **Core Packet:** 44 works across 17 disciplines
- **Relevance Mix:** core_primary: 44
- **Discipline Mix:** Anthropology & Cross-Cultural: 4, Bioethics & Mental Health Law: 2, Clinical Psychology: 3, Cognitive Psychology & Science: 3, Critical Psychiatry: 2, Developmental Psychology: 3, Epidemiology: 3, Genetics & Genomics: 1, History of Psychiatry: 2, Lived Experience & Mad Studies: 1, Neuroscience: 3, Phenomenology: 2, Philosophy of Psychiatry: 5, Psychiatry & Clinical Medicine: 3, Psychopharmacology: 2, Public Health & Policy: 3, Sociology: 2

Write ONLY the valid JSON array to: `outputs/prolonged_grief_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-31DF5BFB57`
- **paper_id:** `P-31DF5BFB57`
- **Title:** Diagnosing Prolonged Grief Disorder: Cultural Challenges to the DSM-5-TR Criteria
- **Authors:** Moore, Brianne S. (2025) · **Venue:** Culture, Medicine and Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Identifies three problem areas: duration of mourning, intensity of emotion and anomalous cognitions. It discusses the role that rituals and traditional healing might play.
```

### Paper 2/44 — `P-D21BB1679D`
- **paper_id:** `P-D21BB1679D`
- **Title:** “I would feel misunderstood and diminished:” Perceived helpfulness of a grief diagnosis among grievers
- **Authors:** Thieleman, Kara (2025) · **Venue:** Death Studies
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Of 755 bereaved adults, 72.2% thought a grief-related diagnosis unhelpful, 11.4% helpful and 16.4% were unsure. Themes included grief as a measure of love and the harms of pathologizing it.
```

### Paper 3/44 — `P-689B6A5A88`
- **paper_id:** `P-689B6A5A88`
- **Title:** A qualitative phenomenological exploration of prolonged grief in New Delhi, India
- **Authors:** Sarkar, Siddharth (2023) · **Venue:** Transcultural Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Focus groups with professionals and interviews with affected people found different social contexts, magico-religious beliefs and idioms of distress. The authors doubt that the disorder has the same content across cultures.
```

### Paper 4/44 — `P-AF201B73C9`
- **paper_id:** `P-AF201B73C9`
- **Title:** Prolonged Grief Disorder: An Implementation Gone Awry and a Researcher Going Gonzo
- **Authors:** Peter Clement Lund (2021) · **Venue:** International Journal of Qualitative Methods
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Describes the muddled implementation of the diagnosis in Denmark and how it broke the author's original research design. Only the opening of the abstract was seen.
```

### Paper 5/44 — `P-EB6640F055`
- **paper_id:** `P-EB6640F055`
- **Title:** The Iatrogenic Consequences of Medicalising Grief: Resetting the Research Agenda
- **Authors:** Gurley-Green, Sarah, Cosgrove, Lisa, Kostic, Milutin, Koa, Lauren et al. (2024) · **Venue:** Sociology of Health & Illness
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that medicalising grief feeds a search for drug and psychological 'magic bullets', including naltrexone. It proposes an ecopsychosocial approach that takes environment and context into account.
```

### Paper 6/44 — `P-30F3AC0A04`
- **paper_id:** `P-30F3AC0A04`
- **Title:** An Antidote to the Pathologizing of Grief: Applying the Power–Threat–Meaning Framework
- **Authors:** Poxon, Lucy (2024) · **Venue:** Ethical Human Psychology and Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): A counselling psychologist argues that a pathologizing approach can harm bereaved people. She applies the Power Threat Meaning Framework to treat grief as an understandable response to loss.
```

### Paper 7/44 — `P-A2402EE365`
- **paper_id:** `P-A2402EE365`
- **Title:** Applying the phenomenology of grief: An autoethnographic study
- **Authors:** Ter Haar, Arnout (2024) · **Venue:** Death Studies
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): The first author's grief after his husband's death shows two strands of time drifting apart: everyday life and the lingering presence of the dead. Suggested uses include recognising existential signs of prolonged grief disorder.
```

### Paper 8/44 — `P-AB4F7FEB8F`
- **paper_id:** `P-AB4F7FEB8F`
- **Title:** Voluntary Assisted Dying for Grief: Medicalisation, a Proposed Autonomy—Only Approach, and Lessons From Prepubescent Gender Care
- **Authors:** Holzman, Tessa Jane (2025) · **Venue:** Bioethics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Notes that in the Netherlands the diagnosis is the only pathway to assisted dying for unrelenting grief. It explores an autonomy-only approach and proposes a 'watchful grief affirming waiting' model.
```

### Paper 9/44 — `P-A064E9A7D7`
- **paper_id:** `P-A064E9A7D7`
- **Title:** Impairing Social Connectedness: The Dangers of Treating Grief With Naltrexone
- **Authors:** Thieleman, Kara (2022) · **Venue:** Journal of Humanistic Psychology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that blunting social bonding with naltrexone demeans the bond with the dead person and may isolate grievers. It warns of greater harm to marginalized communities that rely on informal support.
```

### Paper 10/44 — `P-A6BC29076D`
- **paper_id:** `P-A6BC29076D`
- **Title:** Proposing a new history of grief's medicalisation: A critical discourse analysis
- **Authors:** Smith, Grace (2024) · **Venue:** Sociology of Health & Illness
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that psychology and psychiatry medicalised grief between 1975 and 1995, decades before the diagnosis. Neoliberal and other cultural influences are said to have shaped the process.
```

### Paper 11/44 — `P-00A4554282`
- **paper_id:** `P-00A4554282`
- **Title:** Could grief be a mental disorder?
- **Authors:** Brinkmann, Svend (2017) · **Venue:** Nordic Psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Discusses the diagnosis in light of Boorse, Wakefield, the Jaspers tradition and Bolton. It recommends seeing grief mainly as an existential condition that may lead to mental disorder but is not one in itself.
```

### Paper 12/44 — `P-AF1A7B7C81`
- **paper_id:** `P-AF1A7B7C81`
- **Title:** User acceptability of the diagnosis of prolonged grief disorder: How do professionals think about inclusion in ICD-11?
- **Authors:** Dietl, Leonie (2018) · **Venue:** Journal of Affective Disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Mostly German professionals preferred a 12-month criterion (49.2%) to the proposed 6 months (11.3%). Objections centred on pathologizing normal grief and on use across cultures. (Cross-sectional survey.)
```

### Paper 13/44 — `P-1EDF04B74F`
- **paper_id:** `P-1EDF04B74F`
- **Title:** The Looping Effects of Medicalizing Grief
- **Authors:** Kelley, Alice Elizabeth (2024) · **Venue:** Crítica
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that fears of harmful looping effects are less troubling than they first appear. It points to overlooked benefits of medicalizing some experiences of grief.
```

### Paper 14/44 — `P-A44DA2F351`
- **paper_id:** `P-A44DA2F351`
- **Title:** Mourner's Little Helper: The Use of Psychotropics in the Treatment of Grief-Related Distress From Opium to Opioid Antagonists
- **Authors:** Duarte, Larissa Costa (2026) · **Venue:** OMEGA - Journal of Death and Dying
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Uses a Foucauldian, biopolitical approach to show how changing medical ideas of grief shaped drug use for the bereaved over a century.
```

### Paper 15/44 — `P-3E1F67B730`
- **paper_id:** `P-3E1F67B730`
- **Title:** Oxytocin receptor gene variation, behavioural inhibition, and adult separation anxiety: Role in complicated grief
- **Authors:** Schiele, Miriam A. (2018) · **Venue:** The World Journal of Biological Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): The OXTR variant rs2254298 interacted with behavioural inhibition, and at trend level with separation anxiety, to increase grief severity. It is a single candidate-gene study and needs replication. (Not a genome-wide study; no matching study-type value exists.)
```

### Paper 16/44 — `P-6E02E7C1A6`
- **paper_id:** `P-6E02E7C1A6`
- **Title:** Prolonged grief disorder for ICD-11: the primacy of clinical utility and international applicability
- **Authors:** Killikelly C, Maercker A (2017) · **Venue:** European journal of psychotraumatology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 112 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A new mental health disorder, prolonged grief disorder (PGD), will be included in the 11th edition of the International Classification of Diseases (ICD-11). We provide a brief overview of the historical conceptualizations of disordered grief and the previous research efforts to assess and define this condition. We describe the new ICD-11 PGD symptom criteria and how they are conceptualized in terms of the World Health Organization's call for improved clinical utility. Finally, we review the research evidence for the clinical utility of the new ICD-11 PGD symptom structure and usability in the international arena.
```

### Paper 17/44 — `P-4D5C88C867`
- **paper_id:** `P-4D5C88C867`
- **Title:** Grief interventions for people bereaved by suicide: A systematic review
- **Authors:** Linde K, Treml J, Steinig J, Nagl M et al. (2017) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 66 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Adaption to the loss of a loved one due to suicide can be complicated by feelings of guilt, shame, responsibility, rejection, and stigmatization. Therefore people bereaved by suicide have an increased risk for developing complicated grief which is related to negative physical and mental disorders and an increased risk for suicidal behavior. Grief interventions are needed for this vulnerable population. The aim of this systematic review was to provide an overview of the current state of evidence concerning the effectiveness of interventions that focus on grief for people bereaved by suicide. Methods We conducted a systematic literature search using PubMed, Web of Science, and PsycINFO for articles published up until November 2016. Relevant papers were identified and methodological quality was assessed by independent raters. A narrative synthesis was conducted. Results Seven intervention studies met the inclusion criteria. Two interventions were based on cognitive-behavioral approaches, four consisted of bereavement groups, and one utilized writing therapy. As five of the seven interventions were effective in reducing grief intensity on at least one outcome measure, there is some evidence that they are beneficial. Bereavement groups tend to be effective in lowering the intensity of uncomplicated grief, as are writing interventions in lowering suicide-specific aspects of grief. Cognitive-behavioral programs were helpful for a subpopulation of people who had high levels of suicidal ideation. Limitation On average, methodological quality was low so the evidence for benefits is not robust. The stability of treatment effects could not be determined as follow-up assessments are rare. Generalizability is limited due to homogeneous enrollments of mainly female, white, middle-aged individuals. Conclusions People bereaved by suicide are especially vulnerable to developing complicated grief. Therefore, grief therapies should be adapted to and evaluated in this population. Prevention of complicated grief may be successful in populations of high risk individuals.
```

### Paper 18/44 — `P-533E4237ED`
- **paper_id:** `P-533E4237ED`
- **Title:** Identifying highly influential nodes in the complicated grief network
- **Authors:** Robinaugh DJ, Millner AJ, McNally RJ (2016) · **Venue:** Journal of abnormal psychology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 1342 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The network approach to psychopathology conceptualizes mental disorders as networks of mutually reinforcing nodes (i.e., symptoms). Researchers adopting this approach have suggested that network topology can be used to identify influential nodes, with nodes central to the network having the greatest influence on the development and maintenance of the disorder. However, because commonly used centrality indices do not distinguish between positive and negative edges, they may not adequately assess the nature and strength of a node's influence within the network. To address this limitation, we developed 2 indices of a node's expected influence (EI) that account for the presence of negative edges. To evaluate centrality and EI indices, we simulated single-node interventions on randomly generated networks. In networks with exclusively positive edges, centrality and EI were both strongly associated with observed node influence. In networks with negative edges, EI was more strongly associated with observed influence than was centrality. We then used data from a longitudinal study of bereavement to examine the association between (a) a node's centrality and EI in the complicated grief (CG) network and (b) the strength of association between change in that node and change in the remainder of the CG network from 6- to 18-months postloss. Centrality and EI were both correlated with the strength of the association between node change and network change. Together, these findings suggest high-EI nodes, such as emotional pain and feelings of emptiness, may be especially important to the etiology and treatment of CG. (PsycINFO Database Record
```

### Paper 19/44 — `P-4F54E7B4EA`
- **paper_id:** `P-4F54E7B4EA`
- **Title:** Predictors of complicated grief: a systematic review of empirical studies
- **Authors:** Lobb EA, Kristjanson LJ, Aoun SM, Monterosso L et al. (2010) · **Venue:** Death studies
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 368 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A systematic review of the literature on predictors of complicated grief (CG) was undertaken with the aim of clarifying the current knowledge and to inform future planning and work in CG following bereavement. Predictors of CG prior to the death include previous loss, exposure to trauma, a previous psychiatric history, attachment style, and the relationship to the deceased. Factors associated with the death include violent death, the quality of the caregiving or dying experience, close kinship relationship to the deceased, marital closeness and dependency, and lack of preparation for the death. Perceived social support played a key role after death, along with cognitive appraisals and high distress at the time of the death. Inconsistent definitions of CG and measurement tools were noted in the earlier studies reviewed. Limitations identified in the studies included use of cross-sectional designs, heterogeneous samples, high attrition, demographic differences between cases and controls, differences in length of time since death, and differences in types of death experienced. Notwithstanding these limitations, some consistent findings have emerged. Further research into conceptualizations of CG in terms of attachment theory and constructivist and cognitive-behavioral concepts of finding purpose and meaning after bereavement is warranted.
```

### Paper 20/44 — `P-F28738AFBF`
- **paper_id:** `P-F28738AFBF`
- **Title:** An open trial of meaning-centered grief therapy: Rationale and preliminary evaluation
- **Authors:** Lichtenthal WG, Catarozoli C, Masterson M, Slivjak E et al. (2019) · **Venue:** Palliative & supportive care
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `phenomenology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 62 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To determine the preliminary feasibility, acceptability, and effects of Meaning-Centered Grief Therapy (MCGT) for parents who lost a child to cancer. Method Parents who lost a child to cancer and who were between six months and six years after loss and reporting elevated levels of prolonged grief were enrolled in open trials of MCGT, a manualized, one-on-one cognitive-behavioral-existential intervention that used psychoeducation, experiential exercises, and structured discussion to explore themes related to meaning, identity, purpose, and legacy. Parents completed 16 weekly sessions, 60-90 minutes in length, either in person or through videoconferencing. Parents were administered measures of prolonged grief disorder symptoms, meaning in life, and other assessments of psychological adjustment preintervention, mid-intervention, postintervention, and at three months postintervention. Descriptive data from both the in-person and videoconferencing open trial were pooled.ResultEight of 11 (72%) enrolled parents started the MCGT intervention, and six of eight (75%) participants completed all 16 sessions. Participants provided positive feedback about MCGT. Results showed postintervention longitudinal improvements in prolonged grief (d = 1.70), sense of meaning (d = 2.11), depression (d = 0.84), hopelessness (d = 1.01), continuing bonds with their child (d = 1.26), posttraumatic growth (ds = 0.29-1.33), positive affect (d = 0.99), and various health-related quality of life domains (d = 0.46-0.71). Most treatment gains were either maintained or increased at the three-month follow-up assessment.Significance of resultsOverall, preliminary data suggest that this 16-session, manualized cognitive-behavioral-existential intervention is feasible, acceptable, and associated with transdiagnostic improvements in psychological functioning among parents who have lost a child to cancer. Future research should examine MCGT with a larger sample in a randomized controlled trial.
```

### Paper 21/44 — `P-951AF49DE3`
- **paper_id:** `P-951AF49DE3`
- **Title:** Development of the international prolonged grief disorder scale for the ICD-11: Measurement of core symptoms and culture items adapted for chinese and german-speaking samples
- **Authors:** Killikelly C, Zhou N, Merzhvynska M, Stelzer EM et al. (2020) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 91 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Prolonged grief disorder (PGD) is a new mental health disorder included in the WHO ICD-11 however, the operationalization of the guidelines still needs to be empirically validated, particularly in different cultural contexts. Here we provide a preliminary validation study of the new International Prolonged Grief Disorder Scale (IPGDS) that serves to be the first self-report questionnaire directly based on the ICD-11 PGD and contains culturally adapted items. Methods In addition to core symptom items new culturally specific items were developed in two phases. Phase 1: key informant interviews with 10 German-speaking and 14 Chinese experts in grief and mental health, followed by a focus group with four bereaved German-speaking participants. Phase 2: 214 German-speaking and 325 Chinese bereaved participants completed self-report questionnaires. Results Phase 1 resulted in 19 potential culturally relevant items (e.g. feeling stuck in grief). Phase 2 exploratory factor analysis confirmed the one-dimensional nature of the IPGDS, additionally the 32-item scale revealed two factors (core grief and culturally specific symptoms). Psychometric analysis revealed strong internal consistency, concurrent validity and criterion validity. Limitations The German-speaking and Chinese samples significantly differed in terms of several demographic variables including age, gender and type of loss. Conclusions This preliminary validity study confirms that the IPGDS is a valid and reliable measure of the new ICD-11 PGD guidelines. This is the first scale of disordered grief to contain both core items and culturally specific supplementary items and aims to improve the clinical utility of the ICD-11 narrative approach.
```

### Paper 22/44 — `P-C3BE27F371`
- **paper_id:** `P-C3BE27F371`
- **Title:** Developmental Manifestations of Grief in Children and Adolescents: Caregivers as Key Grief Facilitators
- **Authors:** Alvis L, Zhang N, Sandler IN, Kaplow JB (2023) · **Venue:** Journal of child & adolescent trauma
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 46 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The death of a loved one represents one of the most distressing and potentially traumatic life events in childhood and adolescence. Grief reactions in youth are influenced by ongoing developmental processes and manifest differently depending on the child’s age and developmental stage. These grief-related processes unfold within youths’ caregiving context, as children and adolescents rely heavily on the adults in their environment to navigate and cope with the death of a loved one. Despite the field’s increasing recognition of the potential for maladaptive grief reactions to impede functioning over time, few longitudinal research studies on childhood grief currently exist. In this article, we will (a) provide a brief overview of the childhood bereavement literature; (b) review the new DSM-5 and ICD-11 Prolonged Grief Disorder diagnostic criteria through a developmentally-informed lens; (c) describe how grief reactions manifest in children and adolescents of different ages through the lenses of multidimensional grief theory and relational developmental systems theory; (d) highlight key moderating factors that may influence grief in youth, and (e) discuss a primary moderating factor, the caregiving environment, and the potential mechanisms through which caregivers influence children’s grief.

BEREAVEMENT IN CHILDHOOD AND ADOLESCENCE:
In 2015, the United Nations International Children’s Emergency Fund (UNICEF) estimated that worldwide nearly 140 million children under age 18 had experienced the death of one or both parents (UNICEF, 2017). In the US general population, 6.6% of children (4.5 million) will experience parental death and 1.5% will experience a sibling death before age 18, and these rates are elevated in times of natural disasters, pandemics, and war (Burns et al., 2020). For example, a recent study estimated that over 140,000 youth in the U.S. have lost a parent or caregiver due to the COVID-19 pandemic, and that number continues to rise, particularly among youth of color (Hillis et al., 2021). Both sudden loss and witnessing death, are among the most prevalent types of trauma exposure among adolescents. For example, experiencing the sudden death of someone close was the most prevalent type of potentially traumatic experience (30.2%), followed by witnessing the injury or death of someone (12.9%) in a nationally representative sample of adolescents aged 13 to 18 (McChesney et al., 2015).

GRIEF IN CHILDHOOD AND ADOLESCENCE:
A number of studies have examined links between childhood bereavement and problematic psychological and behavioral issues; however, very few have focused specifically on grief as an outcome. Although most bereaved children appear to grieve adaptively and maintain normal functioning across life domains (Kaplow et al., 2010; Keyes et al., 2014), research has shown that a subgroup of bereaved children experience “maladaptive grief” associated with impaired functioning, with estimates ranging from 10% in population-based studies (Melhem et al., 2011) to 18% in youth referred for therapeutic services (Kaplow et al., 2018). Many studies of childhood grief suffer from several methodological limitations, including (1) the use of adult grief measures that lack developmentally-appropriate language for youth and do not assess the full range of grief reactions most often exhibited by children and adolescents; (2) lack of diversity within samples, both with regard to race/ethnicity or cause of death; and (3) lack of longitudinal studies that have examined grief reactions over time (Kaplow et al., 2014; Kaplow et al., 2019; Nader & Layne, 2009).Current Diagnostic Criteria for Prolonged Grief DisorderThe dearth of research on childhood grief may be due, in part, to a lack of consensus in the field regarding the conceptualization and accurate measurement of childhood grief, particularly maladaptive grief. To that end, the inclusion of Prolonged Grief Disorder (PGD) in the most recent edition of the ICD-11 and DSM-5-TR provides some “common language” to describe grief reactions that may be unhealthy or debilitating over time. Criteria for PGD as per the ICD-11 includes “persistent and pervasive longing
```

### Paper 23/44 — `P-896EE9C34D`
- **paper_id:** `P-896EE9C34D`
- **Title:** The neurobiological reward system in Prolonged Grief Disorder (PGD): A systematic review
- **Authors:** Kakarala SE, Roberts KE, Rogers M, Coats T et al. (2020) · **Venue:** Psychiatry research. Neuroimaging
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 51 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Prolonged Grief Disorder (PGD) is a debilitating condition affecting between 7% and 10% of bereaved individuals. Past imaging and psychological studies have proposed links between PGD's characteristic symptoms - in particular, profound yearning - and the neural reward system. We conducted a systematic review to investigate this connection. On December 19, 2019, we searched six bibliographic databases for data on the neurobiology of grief and disordered grief. We excluded studies of the hypothalamic-pituitary-adrenal (HPA) axis, animal studies, and reviews. After abstract and full-text screening, twenty-four studies were included in the final review. We found diverse evidence for the activation of several reward-related regions of the brain in PGD. The data reviewed suggest that compared to normative grief, PGD involves a differential pattern of activity in the amygdala and orbitofrontal cortex (OFC); likely differential activity in the posterior cingulate cortex (PCC), rostral or subgenual anterior cingulate cortex (ACC), and basal ganglia overall, including the nucleus accumbens (NAc); and possible differential activity in the insula. It also appears that oxytocin signaling is altered in PGD, though the exact mechanism is unclear. Our findings appear to be consistent with, though not confirmative of, conceptualizing PGD as a disorder of reward, and identify directions for future research.
```

### Paper 24/44 — `P-858E41D275`
- **paper_id:** `P-858E41D275`
- **Title:** Grief and Bereavement in Fathers After the Death of a Child: A Systematic Review
- **Authors:** McNeil MJ, Baker JN, Snyder I, Rosenberg AR et al. (2021) · **Venue:** Pediatrics
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 50 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Context The death of a child is devastating, and complicated grief adversely impacts parental physical and psychosocial well-being. Most research currently is centered on bereaved mothers, and the experiences of fathers remains underexplored. Objective We systematically reviewed the literature to characterize the grief and bereavement experiences of fathers after the death of a child. Data sources We searched Medline, PsycInfo, Embase, and Cumulative Index to Nursing and Allied Health Literature using the Preferred Reporting Items for Systematic Reviews and Meta-Analyses guidelines. Study selection Inclusion criteria encompassed English language articles published between 2007 and 2019 that evaluated the grief and bereavement experiences of fathers after the death of their child. We excluded studies describing paternal bereavement after the death of a child aged older than 21 years, stillbirth, miscarriage, or studies that did not specify age of death. Data extraction Extracted domains included study design, demographics, findings, and quality assessment. Results We screened 1848 deduplicated titles and abstracts and 139 full articles, yielding 21 articles for inclusion in this analysis. Fathers often avoided discussing their grief with others, returned to work earlier, and used goal-oriented tasks as coping strategies. Intense grief reactions and posttraumatic psychological sequelae diminished over time in mothers yet persisted in fathers. Limitations Included studies were primarily descriptive in nature, without ability to ascertain causality. Limited paternal data exists in the literature compared with maternal data. Conclusions Despite evolving gender roles, many fathers navigate loss through stoicism, self-isolation, and hard work. For some fathers, these coping mechanisms may be inadequate for navigating grief.
```

### Paper 25/44 — `P-211D8A63CC`
- **paper_id:** `P-211D8A63CC`
- **Title:** Prevalence of prolonged grief disorder in adult bereavement: A systematic review and meta-analysis
- **Authors:** Lundorff M, Holmgren H, Zachariae R, Farver-Vestergaard I et al. (2017) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 582 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Prolonged grief disorder (PGD) is a bereavement-specific syndrome expected to be included in the forthcoming ICD-11. Defining the prevalence of PGD will have important nosological, clinical, and therapeutic implications. The present systematic review and meta-analysis aimed to estimate the prevalence rate of PGD in the adult bereaved population, identify possible moderators, and explore methodological quality of studies in this area. Methods A systematic literature search was conducted in PubMed, PsycINFO, Embase, Web of Science, and CINAHL. Studies with non-psychiatric, adult populations exposed to non-violent bereavement were included and subjected to meta-analytic evaluation. Results Fourteen eligible studies were identified. Meta-analysis revealed a pooled prevalence of PGD of 9.8% (95% CI 6.8-14.0). Moderation analyses showed higher mean age to be associated with higher prevalence of PGD. Study quality was characterized by low risk of internal validity bias but high risk of external validity bias. Limitations The available studies are methodologically heterogeneous. Among the limitations are that only half the studies used registry-based probability sampling methods (50.0%) and few studies analyzed non-responders (14.3%). Conclusions This first systematic review and meta-analysis of the prevalence of PGD suggests that one out of ten bereaved adults is at risk for PGD. To allocate economic and professional resources most effectively, this result underscores the importance of identifying and offer treatment to those bereaved individuals in greatest need. Due to heterogeneity and limited representativeness, the findings should be interpreted cautiously and additional high-quality epidemiological research using population-based designs is needed.
```

### Paper 26/44 — `P-5F2D39C7A8`
- **paper_id:** `P-5F2D39C7A8`
- **Title:** Prolonged grief disorder in later life: advancing our understanding of biopsychosocial mechanisms to guide future personalized interventions
- **Authors:** Goveas JS, Hwang G, Blair NP, Stein EA et al. (2026) · **Venue:** Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Grief is a near-universal yet profoundly traumatic human experience, symbolizing a testament to the depth of our emotional bonds while reminding us of life's fragility. Although most individuals adapt to loss over time, 3-10% develop Prolonged Grief Disorder (PGD), a chronic and debilitating condition recognized in both the DSM-5-TR and ICD-11. Older adults are particularly vulnerable: PGD in later life poses significant public health risks, including adverse physical health outcomes, cognitive decline, and increased premature mortality, underscoring the urgent need for early identification and effective interventions in this population. This narrative review examines psychological, social, and neurobiological perspectives on grief, highlighting distinctions between acute, integrated, and PGD trajectories. We trace the evolution of PGD as a diagnostic entity and review its risk factors, clinical presentation, comorbidities, assessment, and current treatment approaches. We then propose a neurobiological model of late-life PGD, grounded in cognitive neuroscience and emphasizing the roles of key intrinsic brain networks: the Salience Network, Default Mode Network, and Executive Control Network. Finally, we outline future directions for the field, calling for neuroimaging studies that integrate biological markers with psychosocial factors to refine diagnosis and inform targeted interventions. This review advocates for a biopsychosocial framework to advance understanding and treatment of PGD in older adults.
```

### Paper 27/44 — `P-D2538010E4`
- **paper_id:** `P-D2538010E4`
- **Title:** Bereavement issues and prolonged grief disorder: A global perspective
- **Authors:** Hilberdink CE, Ghainder K, Dubanchet A, Hinton D et al. (2023) · **Venue:** Global mental health (Cambridge, England)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `public_health` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 40 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The death of a loved one – bereavement – is a universal experience that marks the human mental health condition. Grief – the cognitive, emotional, and behavioral responses to bereavement – is thus experienced by virtually everyone at some point in life, while mourning is a process through which grievers come to terms with the loss envisioning life without the deceased. Although distress subsides over time among most bereaved individuals, a minority will develop a condition recently identified as prolonged grief disorder (PGD). The present review provides a global perspective on bereavement, grief reactions, and PGD. Although the loss of a loved one and grief reactions are in general experienced consistently across different cultures, differences and variations in their expression may exist across cultures. Especially within specific populations that may be more at risk for PGD, possibly due to risk factors associated with the mechanisms of loss (e.g., refugees, migrants, and conflict survivors). The diagnostic criteria for PGD are mostly based on Western grieving populations, and cultural adaptations of PGD treatments are limited. Therefore, cross-cultural development and validation of PGD screening/assessment is critical to support future research on grief reactions and PGD, especially in non-Western contexts, and concerning the potential future global changes and challenges that appear to have a major impact on PGD. More transcultural research on PGD is needed to contextualize and will lead to culture-bound symptom identification of PGD, and the adaptation of current treatment protocols, which may ultimately improve health at the individual level, and health-care systems.

IMPACT STATEMENT:
A minority of people who experience cognitive, emotional, and behavioral grief responses to bereavement will develop a mental health condition recently identified as prolonged grief disorder (PGD). In this review, we provided a global perspective on bereavement, grief reactions, and PGD, and we suggested that grief reactions seem to be consistent across different cultures, although differences and variations in the expression of symptoms may exist across cultures. Given the heterogeneity in PGD prevalence estimates across the globe, specific populations may be at more risk for PGD, possibly due to risk factors associated with the mechanisms of loss, such as population specificities (e.g., refugees, migrants, and conflict survivors).As evidence-based treatment for PGD has limited cultural adaptations, cross-cultural development and validation of PGD screening and assessment may be critical to support future research on grief reactions and PGD. We therefore suggested that more transcultural research is needed to contextualize PGD, which may lead to the identification of culture-bound symptoms of PGD and the adaptation of current treatment protocols. Thereby it could improve health at the individual level and health-care systems for people who suffer from PGD. In general, there is a lack of trained therapists worldwide and existing PGD therapy is costly in therapist time. We will therefore need more cost- and time-efficient health-care strategies if we want to be able to address this major public health problem, given the sheer number of individuals suffering from PGD worldwide. To be able to address PGD at the global level, we will thus need to develop a stepped-care model in which the most effective, yet least resource-taxing treatment is delivered first, only stepping up to more resource-using treatments as required, which could decrease the health burden at the individual’s level while controlling costs and improving health-care systems efficiency.

GRIEF REACTIONS ACROSS CULTURES:
From acute grief to integrated grief or prolonged griefThe death of a loved one is one of the most painful experiences in one’s life. Most bereaved individuals experience distressing grief reactions to such a loss, including intense longing for the deceased, emotional pain and/or pangs of grief, loss of interest in ongoing life, and social withdrawal (Bui, 2018). These ‘acute grief’ responses are normal reactions to the death of a loved one that
```

### Paper 28/44 — `P-104567A0EA`
- **paper_id:** `P-104567A0EA`
- **Title:** DSM-5-TR prolonged grief disorder and DSM-5 posttraumatic stress disorder are related, yet distinct: confirmatory factor analyses in traumatically bereaved people
- **Authors:** Lenferink LIM, van den Munckhof MJA, de Keijser J, Boelen PA (2021) · **Venue:** European journal of psychotraumatology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `philosophical_conceptual` | **Citations:** 31 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Prolonged grief disorder (PGD) is newly included in the text revision of the DSM-5 (DSM-5-TR). So far, it is unknown if DSM-5-TR PGD is distinguishable from bereavement-related posttraumatic stress disorder (PTSD). Prior research examining the distinctiveness of PTSD and pathological grief focused on non-traumatic loss samples, used outdated conceptualizations of grief disorders, and has provided mixed results. Objective In a large sample of traumatically bereaved people, we first evaluated the factor structure of PTSD and PGD separately and then evaluated the factor structure when combining PTSD and PGD symptoms to examine the distinctiveness between the two syndromes. Methods Self-reported data were used from 468 people bereaved due to the MH17 plane disaster ( N = 200) or a traffic accident ( N = 268). The 10 DSM-5-TR PGD symptoms were assessed with the Traumatic Grief Inventory-Self Report Plus (TGI-SR+). The 20-item Posttraumatic Stress Disorder Checklist for DSM-5 (PCL-5) was used to tap PTSD symptoms. Confirmatory factor analyses were conducted. Results For PTSD, a seven factor, so-called 'Hybrid' model yielded the best fit. For PGD, a univariate factor model fits the data well. A combined model with PGD items loading on one factor and PTSD items on seven factors (associations between PGD and PTSD subscales r ≥ .50 and ≤.71), plus a higher-order factor (i.e. PTSD factors on a higher-order PTSD factor) (association between higher-order PTSD factor and PGD factor r = .82) exhibited a better fit than a model with all PGD and PTSD symptom loading on a single factor or two factors (i.e. one for PGD and one for PTSD). Conclusions This is the first study examining the factor structure of DSM-5-TR PGD and DSM-5 PTSD in people confronted with a traumatic loss. The findings provide support that PGD constitutes a syndrome distinguishable from, yet related with, PTSD.
```

### Paper 29/44 — `P-6202A642F2`
- **paper_id:** `P-6202A642F2`
- **Title:** Emotion Regulatory Strategies in Complicated Grief: A Systematic Review
- **Authors:** Eisma MC, Stroebe MS (2021) · **Venue:** Behavior therapy
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 80 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Prolonged grief disorder, characterized by severe, persistent, and disabling grief, has recently been included in the International Classification of Diseases-11 (ICD-11). Emotional disturbances are central to such complicated grief responses. Accordingly, emotion regulation is assumed critical in the development, persistence, and treatment of complicated grief. Yet, a comprehensive review on this topic is lacking. We conducted a systematic review (PROSPERO: CRD42017076061) searching PsycInfo, Web of Science, and PubMed to identify quantitative research examining relationships between emotion regulation and complicated grief. Sixty-four studies on 7,715 bereaved people were identified, focusing on a variety of emotion regulation strategies (i.e., experiential avoidance, behavioral avoidance, expressive suppression, rumination, worry, problem solving, cognitive reappraisal, positive thought, and mindfulness). Our synthesis showed strong evidence that experiential avoidance and rumination play a role in the persistence of complicated grief. More generally, surveys support positive associations between putative maladaptive emotion regulation strategies and complicated grief, and negative associations between putative adaptive emotion regulation strategies and complicated grief. Laboratory research yielded mixed results. Emotion regulation is critical in complicated grief, and in particular experiential avoidance and rumination form important targets in complicated grief treatments. We advise expanding current knowledge, by employing more advanced, intensive data collection methods and experiments across diverse samples. Increasing knowledge in this domain will improve clinical practice.
```

### Paper 30/44 — `P-8157A2A416`
- **paper_id:** `P-8157A2A416`
- **Title:** Assessing prolonged grief disorder: A systematic review of assessment instruments
- **Authors:** Treml J, Kaiser J, Plexnies A, Kersting A (2020) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 52 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Grief reactions that become abnormally persistent and cause significant impairment in functioning have been introduced as new diagnostic entities within the classification systems DSM-5 and ICD-11 termed persistent complex bereavement disorder (PCBD DSM-5 ) and prolonged grief disorder (PGD ICD-11 ), respectively. In order to assess these conditions, reliable and valid assessment instruments are indispensable. This systematic review examines available assessment tools for disordered grief, reviews their psychometric properties and assesses the extent to which they reflect the diagnostic entities. Methods A systematic search of PubMed, PsycINFO and Web of Science databases was conducted. English language articles describing either the development of a measure for assessing PGD in adults or the validation of such a measure were included. Results Overall 2215 publications were screened, 29 of which met the eligibility criteria. Three of the eleven described assessment tools are structured clinical interviews, one tool is a carer-based assessment and the remaining tools are self-report questionnaires. Most instruments demonstrate excellent or good reliability and validity. No tool assesses the current diagnostic criteria for PGD ICD-11 fully. While three tools cover all diagnostic criteria for PCBD DSM-5 , only one (TGI-SR) provides an adequate, empirically tested diagnostic algorithm. Limitations The inclusion of only English-language publications may have led to omission of relevant measurement tools and/or validation studies in different languages. Conclusions The newly released ICD-11 criteria for PGD could serve as a gold standard for diagnosis and build a foundation for the development of more precise assessment tools. Recommendations for clinical practice and future research are provided.
```

### Paper 31/44 — `P-C82AF9B873`
- **paper_id:** `P-C82AF9B873`
- **Title:** Toward Centrality Evaluation of Yearning Symptoms for Prolonged Grief Disorder: A Cross-Cultural Approach
- **Authors:** Mazza A, Maercker A, Forstmeier S, Müller M et al. (2025) · **Venue:** Psychopathology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `anthropology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The new ICD-11 diagnosis of prolonged grief disorder (PGD) is characterized by the prominent role of yearning as hallmark symptom. A secondary analysis of eight international datasets on PGD was conducted to evaluate this assumption. Additionally, cross-cultural comparison explored whether the centrality of yearning differs across world regions. Methods Primary studies originated from German-speaking countries (n = 4 samples), other European countries and Israel (n = 3 samples), as well as China (n = 1 samples). Different PGD measures were used, including yearning and longing as symptoms. For the centrality assessment of yearning, PGD symptoms were ranked by their factor loadings from confirmatory factor analyses, followed by statistical testing to determine significant differences between yearning and other symptoms of PGD in their factor loading estimates. Subsequently, ranking positions of yearning in three world regions (German-speaking, other Europe-Israel, and China) were compared. Finally, proxy thresholds for individuals at high-risk states for PGD were defined for the different datasets, and sensitivity-specificity analyses of yearning were performed. Results Yearning was ranked high in five out of 12 models tested. In the German-speaking region, it was predominantly ranked among the most central symptoms; in the other Europe-Israel region as well as China, it tended to fall into the middle or lower rankings of symptom centrality. Sensitivity values were consistently high, while specificity values indicated moderate levels. Discussion In line with previous research on the general outcomes of grief, the present study showed that yearning may be subject to a culture-specific distribution. Other central symptoms such as feeling as if a part of oneself died have also been shown to potentially play a central role in PGD across world regions. On the other hand, the sensitivity-specificity analyses revealed that yearning can be considered a significant (diagnostically highly sensitive) symptom for individuals in high-risk states for PGD, although it has only moderate specificity (i.e., its absence does not necessarily indicate individuals experiencing normative grief). Nonetheless, a culture-sensitive approach to psychopathology should consider the cultural differences in the centrality of this symptom group. More research is needed to better understand the role of yearning and its determinants across world regions. Background The new ICD-11 diagnosis of prolonged grief disorder (PGD) is characterized by the prominent role of yearning as hallmark symptom. A secondary analysis of eight international datasets on PGD was conducted to evaluate this assumption. Additionally, cross-cultural comparison explored whether the centrality of yearning differs across world regions. Methods Primary studies originated from German-speaking countries (n = 4 samples), other European countries and Israel (n = 3 samples), as well as China (n = 1 samples). Different PGD measures were used, including yearning and longing as symptoms. For the centrality assessment of yearning, PGD symptoms were ranked by their factor loadings from confirmatory factor analyses, followed by statistical testing to determine significant differences between yearning and other symptoms of PGD in their factor loading estimates. Subsequently, ranking positions of yearning in three world regions (German-speaking, other Europe-Israel, and China) were compared. Finally, proxy thresholds for individuals at high-risk states for PGD were defined for the different datasets, and sensitivity-specificity analyses of yearning were performed. Results Yearning was ranked high in five out of 12 models tested. In the German-speaking region, it was predominantly ranked among the most central symptoms; in the other Europe-Israel region as well as China, it tended to fall into the middle or lower rankings of symptom centrality. Sensitivity values were consistently high, while specificity values indicated moderate levels. Discussion In line with previous research on the general outcomes of grief, the present study showed that yearning may be subject to a culture-specific distr
```

### Paper 32/44 — `P-BE775EE84C`
- **paper_id:** `P-BE775EE84C`
- **Title:** Neuropsychological correlates of complicated grief in older spousally bereaved adults
- **Authors:** O'Connor MF, Arizmendi BJ (2014) · **Venue:** The journals of gerontology. Series B, Psychological sciences and social sciences
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 22 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives Across many research domains, evidence for complicated grief as a distinct psychopathology continues to grow. Previous research from neuropsychology has shown an increased attentional bias to emotionally relevant stimuli in those suffering from complicated grief. This study furthers our understanding of the characteristics that distinguish complicated grief. We expand on previous research by (a) testing older adults, (b) excluding those with comorbid major depressive disorder, (c) using participant-chosen grief-related stimuli, and (d) using a married, nonbereaved control group. Methods We recruited 76 older adults in 3 groups: spousally bereaved with complicated grief, spousally bereaved with noncomplicated grief, and nonbereaved controls. Performance on the Wisconsin Card Sorting Task, Digit Span Backwards, and the emotional counting Stroop was examined. Results Results indicate longer reaction time across 3 blocks of grief-related words in the complicated grief group but no difference across 3 blocks of the neutral words. The 3 groups performed comparably on the other neurocognitive tasks, indicating no cognitive differences in working memory or set shifting between groups. Furthermore, these effects of complicated grief generalize to older adults and appear independent of major depression. Discussion Complicated grief has cognitive interference as a neuropsychological component highlighting it as distinct from noncomplicated grief.
```

### Paper 33/44 — `P-084B75EDD2`
- **paper_id:** `P-084B75EDD2`
- **Title:** Complicated grief after perinatal loss
- **Authors:** Kersting A, Wagner B (2012) · **Venue:** Dialogues in clinical neuroscience
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 200 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The loss of an infant through stillbirth, miscarriage, or neonatal death is recognized as a traumatic life event. Predictors of development of complicated grief after prenatal loss include lack of social support, pre-existing relationship difficulties, or absence of surviving children, as well as ambivalent attitudes or heightened perception of the reality of the pregnancy. Risk of complicated grief was found to be especially high after termination of a pregnancy due to fetal abnormality. Studies have revealed that men and women show different patterns of grief, potentially exacerbating decline in a relationship. Although it is clear that prenatal loss has a large psychological impact, it is concluded that there is a substantial lack of randomized controlled studies in this field of research.
```

### Paper 34/44 — `P-824E7E7C07`
- **paper_id:** `P-824E7E7C07`
- **Title:** Attachment, loss, and complicated grief
- **Authors:** Shear K, Shair H (2005) · **Venue:** Developmental psychobiology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 207 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Bereavement is a highly disruptive experience that is usually followed by a painful but time-limited period of acute grief. An unfortunate minority of individuals experience prolonged and impairing complicated grief, an identifiable syndrome that differs from usual grief, major depression, and other DSM IV diagnostic entities. Underlying processes guiding symptoms are not well understood for either usual or complicated grief. We propose a provisional model of bereavement, guided by Myron Hofer's question "What exactly is lost when a loved one dies?" We integrate insights about biobehavioral regulation from Hofer's animal studies of infant separation, research on adult human attachment, and new ideas from bereavement research. In this model, death of an attachment figure produces a state of traumatic loss and symptoms of acute grief. These symptoms usually resolve following revision of the internalized representation of the deceased to incorporate the reality of the death. Failure to accomplish this integration results in the syndrome of complicated grief.
```

### Paper 35/44 — `P-E67BCB312A`
- **paper_id:** `P-E67BCB312A`
- **Title:** The prevalence of prolonged grief disorder in bereaved individuals following unnatural losses: Systematic review and meta regression analysis
- **Authors:** Djelantik AAAMJ, Smid GE, Mroz A, Kleber RJ et al. (2020) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 236 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Previous research has indicated that one out of ten naturally bereaved individuals develops prolonged grief disorder (PGD). Less is known about the prevalence of PGD following unnatural deaths, such as accidents, disasters, suicides, or homicides. The aim of this study was to compute the pooled prevalence of PGD and to determine possible causes of its varied estimates. Methods A literature search was conducted in PsycINFO, Ovid Medline, PILOTS, Embase, Web of Science, and CINAHL. A meta-analysis using random effects models was performed to calculate the pooled prevalence rate of PGD. Multivariate meta-regression was used to explore heterogeneity among the studies. Results Twenty-five articles met eligibility criteria. The random-effects pooled prevalence was 49%, 95% CI [33.6, 65.4]. Death of only child, violent killings and non-western study location were associated with a higher PGD prevalence. A longer time since loss and a loss in a natural disaster were associated with a lower PGD prevalence. Limitations These findings should be interpreted with caution, because of the heterogeneity in study methodology. Conclusions This first meta-analysis of PGD following unnatural losses indicated that nearly half of the bereaved adults experienced PGD. This illustrates the importance of assessing PGD in individuals affected by loss and trauma.
```

### Paper 36/44 — `P-EAA7F3B508`
- **paper_id:** `P-EAA7F3B508`
- **Title:** Pharmacological approaches to the treatment of complicated grief: rationale and a brief review of the literature
- **Authors:** Bui E, Nadal-Vicens M, Simon NM (2012) · **Venue:** Dialogues in clinical neuroscience
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Complicated grief (CG) is a common and often under-acknowledged cause of profound impairment experienced after the loss of a loved one. Although both clinical and basic research suggests that pharmacological agents might be of use in the treatment of CG, research on pharmacological approaches to this condition is still scarce. Three open-label trials and one randomized trial on bereavement-related depression suggest that tricyclic antidepressants may be effective, although they may be more efficacious for depressive symptoms than for grief-specific symptoms. Four open-label trials (total number of participants, 50) of selective serotonin reuptake inhibitors (SSRIs) have yielded results, providing very preliminary support that they might be effective in the treatment of CG, both as a standalone treatment and in conjunction with psychotherapeutic interventions. These more recent studies have shown an effect on both depression and grief-specific scales. Furthermore, therapeutic interventions for CG may be more effective in conjunction with SSRI administration. Given the small number of pharmacological studies to date, there is a need for randomized trials to test the potential efficacy of pharmacological agents in the treatment of CG.
```

### Paper 37/44 — `P-07A7710CFF`
- **paper_id:** `P-07A7710CFF`
- **Title:** Responding to the new International Classification of Diseases-11 prolonged grief disorder during the COVID-19 pandemic: a new bereavement network and three-tiered model of care
- **Authors:** Killikelly C, Smid GE, Wagner B, Boelen PA (2021) · **Venue:** Public health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `public_health` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The field of bereavement research and care is at a tipping point. The introduction of prolonged grief disorder (PGD) in the International Classification of Diseases (ICD-11) has ignited clinical interest in this new disorder, along with debate over challenges in validating and implementing these new criteria. At the same time, the global COVID-19 pandemic has launched several local and international efforts to provide urgent support and comfort for individuals and communities suffering from grief. Recently, grief experts have called for a collective response to these complicated bereavements and possible increase in PGD due to COVID-19. Here we outline a new European network that aims to unite a community of grief researchers and clinicians to provide accessible, evidence-based support particularly during times of unprecedent crisis. The Bereavement Network Europe (BNE) has been developed with two main aims. Firstly, to develop expert agreed, internationally acceptable guidelines for bereavement care through a three-tiered approach. Secondly, to provide a platform for researchers and clinicians to share knowledge, collaborate, and develop consensus protocols to facilitate the introduction of PGD to diverse stakeholders. This article outlines the current status and aims of the BNE along with the plans for upcoming network initiatives and the three-tiered bereavement care guidelines in response to the COVID-19 pandemic.
```

### Paper 38/44 — `P-4CFF09DD4F`
- **paper_id:** `P-4CFF09DD4F`
- **Title:** Prolonged grief disorder
- **Authors:** Killikelly C, Smith KV, Zhou N, Prigerson HG et al. (2025) · **Venue:** Lancet (London, England)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 43 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Prolonged grief disorder is a mental health disorder recently included in diagnostic manuals worldwide. This Review presents published research evidence in strong support for the current conceptualisation of prolonged grief disorder: a diagnosable mental health condition with core symptoms of yearning, preoccupation, or both, which is associated with symptoms of emotional pain, identity disturbances, loss of meaning and purpose, and functional impairment. The public and academic discourse surrounding prolonged grief disorder has catalysed researchers to produce methodologically rigorous research evidence in support of this much-needed diagnosis. A coherent syndrome of prolonged grief disorder has a typical onset of 6 to 12 months after the death of a close person. Prolonged grief disorder is associated with various poor outcomes, including negative health outcomes (eg, high blood pressure), increased rates of suicidality, low life satisfaction, and increased service use. Psychotherapy is the main treatment for prolonged grief disorder. Theoretical models of the cause and maintenance of prolonged grief disorder are presently being refined through the rapidly increasing empirical literature. Awareness of prolonged grief disorder by general health practitioners, as well as mental health specialists, is key to appropriate early intervention.
```

### Paper 39/44 — `P-205CDE237D`
- **paper_id:** `P-205CDE237D`
- **Title:** Effectiveness and Feasibility of Internet-Based Interventions for Grief After Bereavement: Systematic Review and Meta-analysis
- **Authors:** Zuelke AE, Luppa M, Löbner M, Pabst A et al. (2021) · **Venue:** JMIR mental health
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `meta_analysis` | **Citations:** 54 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundAlthough grief and its symptoms constitute a normal reaction to experiences of loss, some of those affected still report elevated levels of distress after an extended period, often termed complicated grief. Beneficial treatment effects of face-to-face therapies, for example, grief counseling or cognitive behavioral therapy against complicated grief, have been reported. Evaluations of internet- and mobile-based interventions targeting symptoms of grief in bereaved individuals with regard to objective quality criteria are currently lacking.ObjectiveWe aim to conduct a systematic review and meta-analysis on the effectiveness and feasibility of internet- and mobile-based interventions against symptoms of grief after bereavement.MethodsWe conducted systematic literature searches of randomized controlled trials or feasibility studies published before January 9, 2020, following PRISMA (Preferred Reporting Items for Systematic Reviews and Meta-Analyses) guidelines, in PubMed, PsycINFO, Web of Science Core Collection, and the Cochrane Library. The quality of evidence was assessed using the Grading of Recommendations, Assessment, Development, and Evaluations system. We further assessed aspects of feasibility and rated quality of interventions using criteria suggested by an expert panel on mental health care (German Association for Psychiatry, Psychotherapy, and Psychosomatics). A random-effects meta-analysis was conducted to assess between-group effect sizes.ResultsIn total, 9 trials (N=1349) were included. Of these, 7 studies were analyzed meta-analytically. Significant effects were found for symptoms of grief (g=0.54, 95% CI 0.32-0.77), depression (g=0.44, 95% CI 0.20-0.68), and posttraumatic stress (g=0.82, 95% CI 0.63-1.01). Heterogeneity was moderate for grief and depression (I2=48.75% and 55.19%, respectively) and low for posttraumatic stress symptoms (I2=0%). The overall quality of evidence was graded low (grief and depression) to moderate (posttraumatic stress). User satisfaction with the interventions was high, as was the quality of the interventions assessed using objective quality criteria.ConclusionsInternet- or mobile-based interventions might constitute an effective treatment approach against symptoms of grief in bereaved adults. However, the small sample sizes and limited number of studies included in the review warrant further investigation.Trial RegistrationInternational Prospective Register of Systematic Reviews (PROSPERO) CRD42012002100; https://www.crd.york.ac.uk/prospero/display_record.php?RecordID=131428

INTRODUCTION:
BackgroundOwing to the increasing use of the internet, internet- and mobile-based interventions (IMIs) offer valuable treatment options for a broad range of mental health diagnoses and syndromes available to sections of the society [1]. The effectiveness of IMIs has already been proven for mild to moderate depression [2-4], anxiety [5,6], posttraumatic stress disorder [7-9], and other mental health diagnoses [10]. Reviews have reported effect sizes comparable with those observed in face-to-face therapies [11]. Compared with face-to-face contact and traditional therapies, IMIs offer several advantages, including low-threshold accessibility, flexible use independent of time and location, and high levels of anonymity and privacy, which might be especially useful for people with fear of stigmatization as a result of mental illness [12-15]. For these and other reasons, IMIs provide a feasible approach to reach underserved populations, such as older citizens or people living in rural areas with possibly difficult access to mental health care services.Grief and its symptoms have long been recognized as a normal reaction to the loss of a significant other [16,17]. Although most bereaved individuals are eventually able to accept the loss and cope with their grief after a certain amount of time, some still report elevated levels of distress, such as posttraumatic stress, depressive symptoms, and persistent symptoms of grief after an extended period (ie, ≥6 months after the loss or longer) [18,19]. It is estimated that these persisting symptoms of loss-related grief, often termed complic
```

### Paper 40/44 — `P-8DF7246A4B`
- **paper_id:** `P-8DF7246A4B`
- **Title:** Prolonged grief disorder: Psychometric validation of criteria proposed for DSM-V and ICD-11
- **Authors:** Prigerson HG, Horowitz MJ, Jacobs SC, Parkes CM et al. (2009) · **Venue:** PLoS medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 1114 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Bereavement is a universal experience, and its association with excess morbidity and mortality is well established. Nevertheless, grief becomes a serious health concern for a relative few. For such individuals, intense grief persists, is distressing and disabling, and may meet criteria as a distinct mental disorder. At present, grief is not recognized as a mental disorder in the DSM-IV or ICD-10. The goal of this study was to determine the psychometric validity of criteria for prolonged grief disorder (PGD) to enhance the detection and potential treatment of bereaved individuals at heightened risk of persistent distress and dysfunction. Methods and findings A total of 291 bereaved respondents were interviewed three times, grouped as 0-6, 6-12, and 12-24 mo post-loss. Item response theory (IRT) analyses derived the most informative, unbiased PGD symptoms. Combinatoric analyses identified the most sensitive and specific PGD algorithm that was then tested to evaluate its psychometric validity. Criteria require reactions to a significant loss that involve the experience of yearning (e.g., physical or emotional suffering as a result of the desired, but unfulfilled, reunion with the deceased) and at least five of the following nine symptoms experienced at least daily or to a disabling degree: feeling emotionally numb, stunned, or that life is meaningless; experiencing mistrust; bitterness over the loss; difficulty accepting the loss; identity confusion; avoidance of the reality of the loss; or difficulty moving on with life. Symptoms must be present at sufficiently high levels at least six mo from the death and be associated with functional impairment. Conclusions The criteria set for PGD appear able to identify bereaved persons at heightened risk for enduring distress and dysfunction. The results support the psychometric validity of the criteria for PGD that we propose for inclusion in DSM-V and ICD-11. Please see later in the article for Editors' Summary.
```

### Paper 41/44 — `P-21F997B39A`
- **paper_id:** `P-21F997B39A`
- **Title:** Assessment of Emotional Experience and Emotional Recognition in Complicated Grief
- **Authors:** Fernández-Alcántara M, Cruz-Quintana F, Pérez-Marfil MN, Catena-Martínez A et al. (2016) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There is substantial evidence of bias in the processing of emotion in people with complicated grief (CG). Previous studies have tended to assess the expression of emotion in CG, but other aspects of emotion (mainly emotion recognition, and the subjective aspects of emotion) have not been addressed, despite their importance for practicing clinicians. A quasi-experimental design with two matched groups (Complicated Grief, N = 24 and Non-Complicated Grief, N = 20) was carried out. The Facial Expression of Emotion Test (emotion recognition), a set of pictures from the International Affective Picture System (subjective experience of emotion) and the Symptom Checklist 90 Revised (psychopathology) were employed. The CG group showed lower scores on the dimension of valence for specific conditions on the IAPS, related to the subjective experience of emotion. In addition, they presented higher values of psychopathology. In contrast, statistically significant results were not found for the recognition of emotion. In conclusion, from a neuropsychological point of view, the subjective aspects of emotion and psychopathology seem central in explaining the experience of those with CG. These results are clinically significant for psychotherapists and psychoanalysts working in the field of grief and loss.
```

### Paper 42/44 — `P-D4859D16B3`
- **paper_id:** `P-D4859D16B3`
- **Title:** Grief and mourning gone awry: pathway and course of complicated grief
- **Authors:** Shear MK (2012) · **Venue:** Dialogues in clinical neuroscience
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 133 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Complicated grief is a recently recognized condition that occurs in about 7% of bereaved people. People with this condition are caught up in rumination about the circumstances of the death, worry about its consequences, or excessive avoidance of reminders of the loss. Unable to comprehend the finality and consequences of the loss, they resort to excessive avoidance of reminders of the loss as they are tossed helplessly on waves of intense emotion. People with complicated grief need help, and clinicians need to know how to recognize the symptoms and how to provide help. This paper provides a framework to help clinicans understand bereavement, grief, and mourning. Evidence-based diagnostic criteria are provided to help clinicians recognize complicated grief, and differentiate it from depression as well as anxiety disorder. We provide an overview of risk factors and basic assumptions and principles that can guide treatment.
```

### Paper 43/44 — `P-28E6A80D45`
- **paper_id:** `P-28E6A80D45`
- **Title:** Complicated Grief, Depression and Post-Traumatic Stress Symptoms Among Bereaved Parents following their Child's Death in the Pediatric Intensive Care Unit: A Follow-Up Study
- **Authors:** Suttle M, Hall MW, Pollack MM, Berg RA et al. (2022) · **Venue:** The American journal of hospice & palliative care
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Prolonged Grief)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 31 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Parents often suffer reduced mental health after their child's death; however, the trajectory and risk factors are not well described. Objective Describe the change in complicated grief, depression, and post-traumatic stress symptoms among parents between 6 and 13 months after their child's death in a pediatric intensive care unit (PICU), and factors associated with 13-month symptoms. Methods Parents whose children died in 1 of 8 PICUs affiliated with the Collaborative Pediatric Critical Care Research Network completed surveys 6 and 13 months after their child's death. Surveys included the Inventory of Complicated Grief (ICG), the Patient Health Questionnaire-8 (PHQ-8) for depression, and the Short Post-Traumatic Stress Disorder Rating Interview (SPRINT). Parents provided sociodemographics. Charts were reviewed for child characteristics. Results One-hundred and fifty seven parents of 104 deceased children completed surveys at both time points. Mental health symptoms declined over time (mean (SD)): ICG (33.8 (15.4) vs. 30.5 (15.2), p Conclusion Mental health symptoms improve among parents during the first 13 months after their child's death; however, symptoms persist for many. Black parents and those whose children die suddenly may be high risk for poor adjustment during bereavement.
```

### Paper 44/44 — `P-2DBF177970`
- **paper_id:** `P-2DBF177970`
- **Title:** Prevalence of prolonged grief disorder and its symptoms in Chinese parents who lost their only child: A systematic review and meta-analysis
- **Authors:** Yuan MD, Wang ZQ, Fei L, Zhong BL (2022) · **Venue:** Frontiers in public health
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Prolonged Grief (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 29 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Parents who lost their only child and cannot have a second child (" Shidu ") have been a large population in China. Prolonged grief disorder (PGD) in Shidu parents is of clinical and public health concern but the reported PGD prevalence varies widely. To facilitate the planning of grief counseling services, this meta-analysis estimated prevalence of PGD and its symptoms and identified subgroups at elevated risk for PGD. Methods We searched English and Chinese literature databases to identify cross-sectional surveys reporting prevalence of PGD or PGD symptoms in Chinese Shidu parents. The Joanna Briggs Institute Critical Appraisal Checklist for Studies Reporting Prevalence Data ("JBI") was used to assess risk of bias of included studies. Results Seven studies with a total of 2,794 Shidu parents were included and their JBI scores ranged from five to eight. The pooled prevalence of PGD and PGD symptoms was 20.9% and 75.0%, respectively. Greater risk of PGD was observed in mothers [vs. fathers, OR (odds ratio) = 1.89, P = 0.001] and in parents with religious beliefs (vs. without religious beliefs, OR = 1.65, P = 0.040). More severe PGD symptoms were presented in parents whose only child died from accidents [vs. illness, MD (mean difference) = 3.99, P P = 0.035) and PGD parents had a shorter duration since the loss than non-PGD parents (MD = -3.26, P = 0.013). Conclusions PGD is prevalent among Shidu parents. Grief counseling services for Shidu parents would be more effective if they target those who are mothers and have religious beliefs and those whose children died from accidents, lost children are older, and loss occurs more recently.
```
