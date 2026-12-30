# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`dissociative_amnesia`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/dissociative_amnesia/01_extractions.json`
- **Papers in Packet:** 44 (including 8 scouted landmarks) across 14 disciplines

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

# TARGET DIAGNOSIS: Dissociative Amnesia (`dissociative_amnesia`)
- **Status:** `core_dsm_icd` | **Cluster:** `somatic_dissociative` | **Prevalence:** ~0.8–1.8% (strongly contested)
- **DSM-5-TR:** F44.0 / F44.1 | **ICD-11:** 6B61 | **HiTOP:** Internalizing / Trauma-Dissociative
- **Summary:** Inability to recall important autobiographical information, typically traumatic; sits at the heart of the 'repressed memory' debate between trauma clinicians and cognitive memory scientists.
- **Total Corpus Surveyed:** 235 works | **Core Packet:** 44 works across 14 disciplines
- **Relevance Mix:** comorbidity_interface: 4, core_primary: 39, manifestation_subtopic: 1
- **Discipline Mix:** Anthropology & Cross-Cultural: 3, Bioethics & Mental Health Law: 2, Clinical Psychology: 4, Cognitive Psychology & Science: 4, Critical Psychiatry: 2, Developmental Psychology: 3, Epidemiology: 4, History of Psychiatry: 1, Neuroscience: 5, Phenomenology: 3, Philosophy of Psychiatry: 1, Psychiatry & Clinical Medicine: 7, Psychopharmacology: 4, Public Health & Policy: 1

Write ONLY the valid JSON array to: `outputs/dissociative_amnesia/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-DAB7C5387A`
- **paper_id:** `P-DAB7C5387A`
- **Title:** Episodic Autobiographical Memory Impairment and Differences in Pronoun Use: Study of Self-Awareness in Functional Amnesia and Transient Global Amnesia
- **Authors:** Céline Becquet, Julien Cogez, Jacques Dayan, Pierrick Lebain et al. (2021) · **Venue:** Frontiers in Psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 22 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Patients with functional amnesia used more general pronouns than controls or transient global amnesia patients and scored higher on dissociation. The sample was very small, with five patients per group.
```

### Paper 2/44 — `P-B4BEB6E2F6`
- **paper_id:** `P-B4BEB6E2F6`
- **Title:** A Critical Review of Case Studies on Dissociative Amnesia
- **Authors:** Ivan Mangiulli, Henry Otgaar, Marko Jelícic, Harald L. G. J. Merckelbach (2021) · **Venue:** Clinical Psychological Science
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 86 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviewed 128 cases from 60 articles published 2000-2020. Most failed to rule out alternatives such as ordinary forgetting and malingering, and the authors propose criteria for a convincing case.
```

### Paper 3/44 — `P-92DBCCD579`
- **paper_id:** `P-92DBCCD579`
- **Title:** “Big chunks of blank memory”: complex trauma and dissociative body memory
- **Authors:** Jake Dorothy (2025) · **Venue:** Medicine, Health Care and Philosophy
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that memory blanks can be troubling even when the missing events cannot be recounted. Describes a 'dissociative body memory' marked by habitual dissociation and protentive salience, which prevents narrative integration.
```

### Paper 4/44 — `P-6B5E11E3C8`
- **paper_id:** `P-6B5E11E3C8`
- **Title:** The neuroscience of dissociative amnesia and repressed memory: Premature conclusions and unanswered questions
- **Authors:** Henry Otgaar, Mark L. Howe, Lawrence Patihis, Ivan Mangiulli et al. (2025) · **Venue:** Legal and Criminological Psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds no reliable biological markers and heterogeneous brain areas across studies. Argues that many patients studied did not meet DSM-5 criteria and that malingering and organic amnesia were often not excluded.
```

### Paper 5/44 — `P-D3C0F77305`
- **paper_id:** `P-D3C0F77305`
- **Title:** Repressed Memory and Dissociative Amnesia in Court: Legal Professionals’ Experience with Traumatic Memory Loss Claims
- **Authors:** Mangiulli, Ivan, Battista, Fabiana, Curci, Antonietta, Otgaar, Henry (2026) · **Venue:** The European Journal of Psychology Applied to Legal Context
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Surveyed 77 legal professionals on their beliefs and practical experience with repressed memory and dissociative amnesia. The authors call for better education on traumatic memory loss. Only part of the abstract was seen, so detailed results are not summarised.
```

### Paper 6/44 — `P-540000EEB4`
- **paper_id:** `P-540000EEB4`
- **Title:** Dissociative amnesia – A valid construct for repressed memories
- **Authors:** Markowitsch, Hans J., Staniloiu, Angelica (2025) · **Venue:** Legal and Criminological Psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Defends dissociative amnesia as an established psychiatric disease whose existence is doubted mainly by experimental psychologists. Part of the defence points to its centuries-long presence. Seen as a partial catalogue abstract.
```

### Paper 7/44 — `P-8B71EC2DB6`
- **paper_id:** `P-8B71EC2DB6`
- **Title:** Use of Lorazepam in Drug-Assisted Interviews: Two Cases of Dissociative Amnesia
- **Authors:** Sang-Shin Lee, Sin-Hyung Park, Si-Sung Park (2011) · **Venue:** Psychiatry Investigation
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reports two cases treated with lorazepam-assisted interviews as an alternative to amobarbital, which carries a risk of respiratory depression. The authors call the method effective and safe, but two uncontrolled cases cannot establish that.
```

### Paper 8/44 — `P-896C9804F2`
- **paper_id:** `P-896C9804F2`
- **Title:** Amnesia and Crime
- **Authors:** Bourget, Dominique, Whitehurst, Laurie (2007) · **Venue:** Journal of the American Academy of Psychiatry and the Law
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Sets out the theoretical, clinical and legal issues with case examples. Notes the difficulty of separating dissociative amnesia from organic disease, psychosis and malingering, and its bearing on competency and criminal responsibility.
```

### Paper 9/44 — `P-F6CF8CAA01`
- **paper_id:** `P-F6CF8CAA01`
- **Title:** Trauma-Focused Cognitive Behaviour Therapy in an Adolescent with Mixed-Dissociative Disorder: A Case Study
- **Authors:** Hussain E (2023) · **Venue:** Case reports in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dissociation is a psychopathological condition with a range of alterations or changes in the normally integrated mental functions such as identity, consciousness, or memory and can manifest in various types such as depersonalization, trance states, derealisation, dissociative amnesia, and dissociative identity disorder (Waller et al., 1996). From an etiological perspective, past experience of trauma plays a major role as a precipitating factor in dissociation, wherein dissociation is conceptualized as a reaction to trauma as a way to distance oneself from the traumatic situation and events related to it (Lanius et al., 2015). Initially understood as a coping mechanism, the persistent manifestation of dissociation hinders the overall psychological functioning and interferes with the daily activities of the individual. Therefore, the focus of the various treatment modalities of dissociative disorders is mostly focused on enhancing the coping skills of the patient. The current case study demonstrates the manifestation of dissociation in a 16 years old adolescent with a history of trauma. Furthermore, it documents the efficacy of Trauma-Focused Cognitive Statistical Manual of Mental (Cohen et al., 2017).
```

### Paper 10/44 — `P-D78EE8B0FB`
- **paper_id:** `P-D78EE8B0FB`
- **Title:** The Autobiographical Memory Interview (AMI) in organic and psychogenic amnesia
- **Authors:** Kopelman MD (1994) · **Venue:** Memory (Hove, England)
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 61 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The Autobiographical Memory Interview (AMI) is a semi-structured interview, sampling a subject's recollections across three broad time-periods. In patients with organic amnesia or dementia, there is an impairment in recalling both autobiographical facts and incidents, and there is a temporal gradient such that early memories are relatively spared. Correlations with measures of anterograde memory are relatively low, and lesions affecting the frontal lobes, anterior temporal poles, the posterior-medial temporal lobes, or even projections from the occipital lobes, can impair retrieval of autobiographical memories. In schizophrenia, an impairment in retrieving autobiographical incidents, comparable with organic amnesia, has been reported in some patients. However a patient with delusional memories secondary to schizophrenia is cited, in whom AMI performance was normal. Finally, patients with psychogenic amnesia show a variable pattern of performance, but, in general, there is a disproportionate impairment of autobiographical memory, and often an anomalous temporal gradient, which can recover subsequently.
```

### Paper 11/44 — `P-30BFCD0F37`
- **paper_id:** `P-30BFCD0F37`
- **Title:** What are the neural correlates of dissociative amnesia? A systematic review of the functional neuroimaging literature
- **Authors:** Taïb S, Yrondi A, Lemesle B, Péran P et al. (2023) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dissociative Amnesia (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aim Dissociative amnesia is an emblematic psychiatric condition in which patients experience massive memory loss ranging from focal to global amnesia. This condition remains poorly understood and this review aims to investigate the neuroanatomical feature of this disease. Methods We conducted a systematic review of the scientific literature available on PubMed, up to December 1, 2022, using a combination of keywords referring to dissociative amnesia. We included every scientific report involving patients undergoing a functional imaging procedure. Results Twenty-two studies met our inclusion criteria (gathering 49 patients). Only one was a controlled study with a large sample. The other 21 were case reports and case series. In resting state, neuroimaging studies mostly showed a hypo-activated right inferolateral prefrontal cortex, associated with limbic hypoactivity and lesser activation of the hippocampal and para-hippocampal structures. The patients also presented abnormal patterns of cerebral activation when performing memory tasks. When testing recognition of memories from the amnestic period, patients showed increased activation across temporal areas (hippocampal and para-hippocampal gyri) and the limbic network. When trying to recollect memories from an amnestic period compared to a non-amnestic period, patients failed to activate these structures efficiently. Most of these patterns tended to return to normal when symptoms resolved. Conclusion This review identified a paucity of controlled studies in the field of dissociative amnesia neuroimaging, which restricts the extrapolation of results. Patients with dissociative amnesia present a broad prefronto-temporo-limbic network dysfunction. Some of the brain areas implicated in this network might represent potential targets for innovative treatments.
```

### Paper 12/44 — `P-512A4C2567`
- **paper_id:** `P-512A4C2567`
- **Title:** [Dissociative disorders and affective disorders]
- **Authors:** Montant J, Adida M, Belzeaux R, Cermolacce M et al. (2014) · **Venue:** L'Encephale
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The phenomenology of dissociative disorders may be complex and sometimes confusing. We describe here two cases who were initially misdiagnosed. The first case concerned a 61 year-old woman, who was initially diagnosed as an isolated dissociative fugue and was actually suffering from severe major depressive episode. The second case concerned a 55 year-old man, who was suffering from type I bipolar disorder and polyvascular disease, and was initially diagnosed as dissociative fugue in a mooddestabilization context, while it was finally a stroke. Yet dissociative disorders as affective disorder comorbidity are relatively unknown. We made a review on this topic. Dissociative disorders are often studied through psycho-trauma issues. Litterature is rare on affective illness comorbid with dissociative disorders, but highlight the link between bipolar and dissociative disorders. The later comorbidity often refers to an early onset subtype with also comorbid panic and depersonalization-derealization disorder. Besides, unipolar patients suffering from dissociative symptoms have more often cyclothymic affective temperament. Despite the limits of such studies dissociative symptoms-BD association seems to correspond to a clinical reality and further works on this topic may be warranted.
```

### Paper 13/44 — `P-CBD1286102`
- **paper_id:** `P-CBD1286102`
- **Title:** Is dissociative amnesia a culture-bound syndrome? Findings from a survey of historical literature
- **Authors:** Pope HG Jr, Poliakoff MB, Parker MP, Boynes M et al. (2007) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Dissociative Amnesia (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `psychology_therapy` | **Design Hint:** `historical` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Natural human psychological phenomena, such as depression, anxiety, delusions, hallucinations and dementia, are documented across the ages in both fictional and non-fictional works. We asked whether 'dissociative amnesia' was similarly documented throughout history. Method We advertised in three languages on more than 30 Internet web sites and discussion groups, and also in print, offering US$1000 to the first individual who could find a case of dissociative amnesia for a traumatic event in any fictional or non-fictional work before 1800. Results Our search generated more than 100 replies; it produced numerous examples of ordinary forgetfulness, infantile amnesia and biological amnesia throughout works in English, other European languages, Latin, Greek, Arabic, Sanskrit and Chinese before 1800, but no descriptions of individuals showing dissociative amnesia for a traumatic event. Conclusions If dissociative amnesia for traumatic events were a natural psychological phenomenon, an innate capacity of the brain, then throughout the millennia before 1800, individuals would presumably have witnessed such cases and portrayed them in non-fictional works or in fictional characters. The absence of cases before 1800 cannot reasonably be explained by arguing that our ancestors understood or described psychological phenomena so differently as to make them unrecognizable to modern readers because spontaneous complete amnesia for a major traumatic event, in an otherwise lucid individual, is so graphic that it would be recognizable even through a dense veil of cultural interpretation. Therefore, it appears that dissociative amnesia is not a natural neuropsychological phenomenon, but instead a culture-bound syndrome, dating from the nineteenth century.
```

### Paper 14/44 — `P-543629CDD8`
- **paper_id:** `P-543629CDD8`
- **Title:** Did Dissociative Amnesia Evolve?
- **Authors:** Patihis L (2024) · **Venue:** Topics in cognitive science
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dissociative amnesia is a diagnosis category that implies a proposed mechanism (often called dissociation) by which amnesia is caused by psychogenic means, such as trauma, and that amnesia is reversible later. Dissociative amnesia is listed in some of the most influential diagnostic manuals. Authors have noted the similarities in definition to repressed memories. Dissociative amnesia is a disputed category and phenomenon, and here I discuss the plausibility that this cognitive mechanism evolved. I discuss some general conditions by which cognitive functions will evolve, that is, the relatively continuous adaptive pressure by which a cognitive ability would clearly be adaptive if variation produced it. I discuss how adaptive gene mutations typically spread from one individual to the whole species. The article also discusses a few hypothetical scenarios and several types of trauma, to examine the likely adaptive benefits of blocking out memories of trauma, or not. I conclude that it is unlikely that dissociative amnesia evolved, and invite further development of these ideas and scenarios by others.
```

### Paper 15/44 — `P-DBE239856D`
- **paper_id:** `P-DBE239856D`
- **Title:** Functional Neuroimaging in Dissociative Disorders: A Systematic Review
- **Authors:** Modesti MN, Rapisarda L, Capriotti G, Del Casale A (2022) · **Venue:** Journal of personalized medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dissociative Amnesia (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 11 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Dissociative disorders encompass loss of integration in essential functions such as memory, consciousness, perception, motor control, and identity. Nevertheless, neuroimaging studies, albeit scarce, have suggested the existence of particular brain activation patterns in patients belonging to this diagnostic category. The aim of this review is to identify the main functional neuroimaging correlates of dissociative disorders. Methods we searched the PubMed database to identify functional neuroimaging studies conducted on subjects with a diagnosis of a dissociative disorder, following the PRISMA guidelines. In the end, we included 13 studies in this systematic review, conducted on 51 patients with dissociative identity disorder (DID), 28 subjects affected by depersonalization disorder, 24 with dissociative amnesia, and 6 with other or not specified dissociative disorders. Results Prefrontal cortex dysfunction seems prominent. In addition, changes in the functional neural network of the caudate are related to alterations of identity state and maintenance of an altered mental status in DID. Another role in DID seems to be played by a dysfunction of the anterior cingulate gyrus. Other regions, including parietal, temporal, and insular cortices, and subcortical areas were reported to be dysfunctional in dissociative disorders. Conclusions Prefrontal dysfunction is frequently reported in dissociative disorders. Functional changes in other cortical and subcortical areas can be correlated with these diagnoses. Further studies are needed to clarify the neurofunctional correlations of each dissociative disorder in affected patients, in order to identify better tailored treatments.
```

### Paper 16/44 — `P-A781D31D1C`
- **paper_id:** `P-A781D31D1C`
- **Title:** Les Aliénés voyageurs: how fugue became a medical entity
- **Authors:** Hacking I (1996) · **Venue:** History of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `historical` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dissociative fugue was first treated as a distinct psychiatric illness in Bordeaux in 1887, and was taken up by Charcot as automatisme ambulatoire in 1888. Charcot held that fugue episodes were caused by latent epilepsy; his opponents maintained an hysterical origin. The diagnosis flourished in France for more than a decade but, like the superordinate diagnosis of hysteria, had faded by 1910, although it was exported to Italy, Germany and Russia (but not the anglophone world). It was closely associated with vagrancy as a social problem, and military doctors tried to define the illness in order to protect deserters from punishment. Fugue was a companion to multiple personality, especially in respect of gender - most multiples were women, most fugueurs were men. Dissociative fugue provides a cameo illustration of how a psychiatric entity comes into being and then disappears.
```

### Paper 17/44 — `P-22631554E0`
- **paper_id:** `P-22631554E0`
- **Title:** Childhood Traumatic Experiences, Dissociative Symptoms, and Dissociative Disorder Comorbidity Among Patients With Panic Disorder: A Preliminary Study
- **Authors:** Ural C, Belli H, Akbudak M, Tabo A (2015) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with panic disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study assessed childhood trauma history, dissociative symptoms, and dissociative disorder comorbidity in patients with panic disorder (PD). A total of 92 psychotropic drug-naive patients with PD, recruited from outpatient clinics in the psychiatry department of a Turkish hospital, were involved in the study. Participants were assessed using the Structured Clinical Interview for DSM-IV Dissociative Disorders (SCID-D), Dissociation Questionnaire, Panic and Agoraphobia Scale, Panic Disorder Severity Scale, and Childhood Trauma Questionnaire. Of the patients with PD, 18 (19%) had a comorbid dissociative disorder diagnosis on screening with the SCID-D. The most prevalent disorders were dissociative disorder not otherwise specified, dissociative amnesia, and depersonalization disorders. Patients with a high degree of dissociation symptoms and dissociative disorder comorbidity had more severe PD than those without (p < .05). All of the childhood trauma subscales used were correlated with the severity of symptoms of dissociation and PD. Among all of the subscales, the strongest relationship was with childhood emotional abuse. Logistic regression analysis showed that emotional abuse and severity of PD were independently associated with dissociative disorder. In our study, a significant proportion of the patients with PD had concurrent diagnoses of dissociative disorder. We conclude that the predominance of PD symptoms at admission should not lead the clinician to overlook the underlying dissociative process and associated traumatic experiences among these patients.
```

### Paper 18/44 — `P-DB231BFCBF`
- **paper_id:** `P-DB231BFCBF`
- **Title:** Dissociative disorders in DSM-5
- **Authors:** Spiegel D, Loewenstein RJ, Lewis-Fernández R, Sar V et al. (2011) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 122 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background We present recommendations for revision of the diagnostic criteria for the Dissociative Disorders (DDs) for DSM-5. The periodic revision of the DSM provides an opportunity to revisit the assumptions underlying specific diagnoses and the empirical support, or lack of it, for the defining diagnostic criteria. Methods This paper reviews clinical, phenomenological, epidemiological, cultural, and neurobiological data related to the DDs in order to generate an up-to-date, evidence-based set of DD diagnoses and diagnostic criteria for DSM-5. First, we review the definitions of dissociation and the differences between the definitions of dissociation and conceptualization of DDs in the DSM-IV-TR and the ICD-10, respectively. Also, we review more general conceptual issues in defining dissociation and dissociative disorders. Based on this review, we propose a revised definition of dissociation for DSM-5 and discuss the implications of this definition for understanding dissociative symptoms and disorders. Results We make the following recommendations for DSM-5: 1. Depersonalization Disorder (DPD) should derealization symptoms as well. 2. Dissociative Fugue should become a subtype of Dissociative Amnesia (DA). 3. The diagnostic criteria for DID should be changed to emphasize the disruptive nature of the dissociation and amnesia for everyday as well as traumatic events. The experience of possession should be included in the definition of identity disruption. 4. Should Dissociative Trance Disorder should be included in the Unspecified Dissociative Disorder (UDD) category. Conclusions There is a growing body of evidence linking the dissociative disorders to a trauma history, and to specific neural mechanisms.
```

### Paper 19/44 — `P-71A1BC9C67`
- **paper_id:** `P-71A1BC9C67`
- **Title:** Natural recovery from long-lasting generalised dissociative amnesia and of cerebral blood flow
- **Authors:** Mitsui N, Oyanagi Y, Kako Y, Kusumi I (2019) · **Venue:** BMJ case reports
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A 40-year-old man presented with generalised dissociative amnesia. At 2 weeks after onset, N-isopropyl-[ 123 I] p -iodoamphetamine-single-photon emission CT imaging of the brain revealed hypoperfusion in the right medial temporal area. Organic brain damage was ruled out. His inability to recall information was attributed to psychological stress related to his employment. Consistent with this diagnosis, his generalised dissociative amnesia lasted 6 years and 10 months; however, he recovered from amnesia naturally on starting a new job. Perfusion of his right medial temporal area also returned to normal levels. Longitudinal reports for generalised dissociative amnesia with natural recovery are exceedingly rare. It is important to confirm whether dissociative amnesia and cerebral blood flow recover in parallel, even in cases where dissociative amnesia is long-lasting.
```

### Paper 20/44 — `P-7D8D39F381`
- **paper_id:** `P-7D8D39F381`
- **Title:** Hyperglycemia associated dissociative fugue (organic dissociative disorder) in an elderly
- **Authors:** Ram D, Ashoka HG, Gowdappa B (2015) · **Venue:** Journal of family medicine and primary care
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `public_health` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Inadequate glycemic control in patients with diabetes is known to be associated with psychiatric disorders such as depression, anxiety disorder, and cognitive impairment. However, dissociative syndrome has not been reported so far. Here we are reporting a case of repeated dissociative fugue associated with hyperglycemia, in an elderly with type II diabetes. Possible neurobiological mechanism has been discussed.

INTRODUCTION:
Inadequate glycemic control has been associated with depression, anxiety disorder and cognitive impairment in patients with long-standing diabetes and both psychological and neurobiological mechanisms are involved in the development of such symptoms.[1] So far, there is no report of dissociative syndrome associated with hyperglycemia in patient with diabetes. Here we are reporting a case of hyperglycemia associated dissociative fugue in an elderly patient with type II diabetes mellitus. Informed consent was obtained from the patient in non-dissociative state, and from his guardian.

CASE REPORT:
A 73-year-old married illiterate male of urban background, was referred from the Department of Medicine for psychiatric evaluation and management for repeatedly traveling away from home without any apparent reason. During the episode, he would interact normally with others, did not reveal his identity, and had self-care intact. Except for the failure to recognize familiar people and behaving like a stranger, no abnormalities in his behavior were observed during traveling. The episode would last for many hours; thereafter he would realize to have traveled far away from home. He could not ascertain the reason and details of travel, though he could tell all details preceding the episode. Due to safety concern related to episode, the family members stopped allowing him to go alone out of home.Physical examination revealed thin build, blood pressure 126/86 mmHg; pulse 80/min. Systemic examination, including fundoscopy did not reveal any abnormality. Detailed physical and neurological examination were within normal range. Random blood sugar was 364 mg/dl, and hemoglobin A1c (HbA1c) was 5%. Other investigations such as total and differential blood count, serum electrolytes, blood urea, serum creatinine, liver function test, lipid profile, urine drug screening, and computed tomography scan and electroencephalogram (EEG) (standard and sleep deprived) were within normal range. Patient underwent detailed psychiatric evaluation. Detailed mental status examination and psychological evaluation of memory, executive function and intellectual function did not reveal any abnormality except for inability to give detailed account of those traveling episodes. There was no history suggestive of epilepsy, other physical illness, severe traumatic life event or abuse, memory loss apart from that for the episodes, transient global amnesia, dementia, delirium use of medication other than anti-diabetic agents, malingering, factitious disorder, substance abuse or any other psychiatric disorder at the time of presentation or in the past.On further clarification on antecedent, the family members and patient reported that such episode occurred only when rice dosa (carbohydrate-rich food) was served in breakfast and patient missed the dose of anti-diabetic medication. After each episode, he was brought to the physician and random blood sugar level would be between 300 and 375 mg/dl and other reports (TC, DC, Hb, HbA1c, serum electrolyte, urine drug screening, and EEG) were within normal range. He was detected to have type II diabetes 3 years back and started on tablet metformin 500 mg before breakfast and except on the day of a dissociative episode, his blood sugar level were found to be in normal range. Initial 2 years of his illness, the compliance was good, but later he would miss the dose of anti-diabetic. As per the International Classification of Mental and Behavioral Disorders, 10th version,[2] a diagnosis of organic dissociative disorder was made (all episodes occurred during the peak of hyperglycemic state that has temporal relation in terms of onset of dissociative fugue symptoms and no alternative causation of the mental
```

### Paper 21/44 — `P-DBEBC809B0`
- **paper_id:** `P-DBEBC809B0`
- **Title:** Retrograde and semantic amnesia in a case of post-treatment Lyme disease syndrome: did something lead to a psychogenic memory loss? A single-case study
- **Authors:** Redolfi A, Rota V, Tirloni C, Buraschi R et al. (2024) · **Venue:** Neurocase
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `clinical_psychology` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To describe a case of Post-Treatment Lyme Disease Syndrome (PTLDS) with an atypical cognitive profile. Method A 41-year-old PTLDS patient underwent comprehensive neuropsychological testing and psychological assessment. Results The patient exhibited impaired intensive attention but preserved selective attention. Executive functions were normal. Short-term and anterograde memory were intact, while retrograde and semantic memory were significantly impaired. The patient also experienced identity loss, specific phobias, dissociative symptoms, and depressed mood. Conclusions Severe episodic-autobiographical and retrograde semantic amnesia was consistent with some reports of dissociative amnesia. Loss of identity and phobias were also highly suggestive of a psychogenic mechanism underlying amnesia.
```

### Paper 22/44 — `P-64F862BC97`
- **paper_id:** `P-64F862BC97`
- **Title:** Prevalence of dissociative symptoms and disorders in an adult psychiatric inpatient population in Canada
- **Authors:** Horen SA, Leichner PP, Lawson JS (1995) · **Venue:** Canadian journal of psychiatry. Revue canadienne de psychiatrie
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dissociative Amnesia (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `epidemiology_public_health` | **Design Hint:** `qualitative` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective This study attempted to estimate the prevalence of dissociative symptoms and disorders in a Canadian adult psychiatric inpatient population and also attempted to determine the extent to which dissociative disorders were recognized by the attending clinical staff. Method All appropriate and consenting adult psychiatric inpatients at the Kingston Psychiatric Hospital in Kingston, Ontario, were given the Dissociative Experiences Scale. Patients scoring 25 or greater were interviewed with the Dissociative Disorders Interview Schedule and the Structured Clinical Interview for DSM-IV Dissociative Disorders. Admission or discharge diagnoses data were used to determine whether or not dissociative disorders were being recognized. Results A total of 48 patients completed the Dissociative Experiences Scale and 14 (29%) scored 25 or greater. The prevalence of dissociative disorders in this hospital population was estimated to be 17%. Dissociative identity disorder was found in six percent, dissociative amnesia in eight percent and dissociative disorder not otherwise specified in two percent of the population. These disorders tended to be under-recognized. Conclusion Research on more extensive populations is required to establish the true prevalence of dissociative symptoms and disorders in psychiatric inpatients.
```

### Paper 23/44 — `P-4CBACF5D40`
- **paper_id:** `P-4CBACF5D40`
- **Title:** A Cross-Cultural Investigation of the Association between Betrayal Trauma and Dissociative Features
- **Authors:** Fung HW, Chien WT, Chan C, Ross CA (2023) · **Venue:** Journal of interpersonal violence
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `anthropology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Betrayal trauma theory proposes that betrayal and non-betrayal traumas are different in terms of their nature and impacts. The theory predicts that dissociation is more strongly related to betrayal than to non-betrayal trauma, however there is a lack of cross-cultural evaluation of the theory. One competing theory is the socio-cognitive model, which proposes that dissociative amnesia (DA) and identity dissociation (ID) are the results of social influence and are not trauma-related conditions. This study aimed to test the hypotheses based on betrayal trauma theory and investigated the relationship between trauma, dissociation and other mental health problems in two culturally different convenience samples of people seeking web-based educational interventions for dissociation ( N = 83 English speakers and N = 82 Chinese speakers). Compared with childhood non-betrayal trauma, childhood betrayal trauma had a statistically stronger relationship with dissociation and borderline personality disorder (BPD) symptoms in both samples. DA and ID symptoms were cross-culturally associated with childhood betrayal trauma after controlling for other variables (including sample membership, age, depression levels, medication treatment and non-betrayal trauma). Participants with DA/ID symptoms reported significantly more trauma-related symptoms in both samples. The findings supported the cross-cultural application of the betrayal trauma theory for dissociative features and BPD symptoms. Implications for research and practice (e.g., child protection, assessment for survivors of childhood betrayal trauma) are highlighted.
```

### Paper 24/44 — `P-EB111A8A08`
- **paper_id:** `P-EB111A8A08`
- **Title:** Dissociative Amnesia? It Might be Organic Memory Loss!
- **Authors:** Jelicic M (2024) · **Venue:** Topics in cognitive science
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This article discusses the possibility of practitioners who mistake organic memory loss for dissociative amnesia. It starts with the case of a young man with complete retrograde amnesia due to a traumatic head injury. Because he did not show any gross neurological abnormalities, a neurologist thought his amnesia had a psychological origin. An extensive neuropsychological examination revealed that the man did have an organic reason for his amnesia. Next, the existence of dissociative memory loss as well as isolated organic retrograde amnesia is considered. While cases of organic memory loss are well-documented, there is hardly any evidence for dissociative amnesia. It is argued that organic memory loss might be mistakenly taken for dissociative amnesia. In line with the fifth edition of the Diagnostic and Statistical Manual of Mental Disorders, practitioners are advised to rule out the possibility of organic memory loss, before diagnosing a patient with dissociative amnesia.
```

### Paper 25/44 — `P-47BB1B688A`
- **paper_id:** `P-47BB1B688A`
- **Title:** [Systematic revision of the neural bases of dissociative amnesia]
- **Authors:** Cuesta C, Cossini FC, Politis DG (2021) · **Venue:** Vertex (Buenos Aires, Argentina)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dissociative Amnesia (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
INTRODUCTION: Dissociative amnesia (DA) is a retrograde amnesia characterized by an alteration in episodic memory. AIM: Establish the neural bases which underlie the development of dissociative amnesia. METHODS: Systematic and evaluative bibliographic review of qualitative type. RESULTS: The bibliography found suggested functional inhibition in the hippocampus, amygdala, temporal lobes, prefrontal cortex and thalamus. Also, hypoglycemia was observed in right cerebral cortex, at the fronto-temporal junction. An inhibition in the potential action P300 was also stated. CONCLUSIONS: There is enough evidence to say that dissociative amnesia is an objectifiable biologically based pathology. There is a need to review the current conceptualization of this syndrome and to establish new criteria that would allow us to distinguish DA from organic amnesias.
```

### Paper 26/44 — `P-6DC55306A1`
- **paper_id:** `P-6DC55306A1`
- **Title:** Depersonalization and derealization in self-report and clinical interview: The spectrum of borderline personality disorder, dissociative disorders, and healthy controls
- **Authors:** Sar V, Alioğlu F, Akyuz G (2017) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with borderline personality disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Depersonalization (DEP) and derealization (DER) were examined among college students with and without borderline personality disorder (BPD) and/or dissociative disorders (DDs) by self-report and clinician assessment. The Steinberg Depersonalization Questionnaire (SDEPQ), the Steinberg Derealization Questionnaire (SDERQ), the Childhood Trauma Questionnaire, and the screening tool of the BPD section of the Structured Clinical Interview for DSM-IV (SCID-BPD) were administered to 1,301 students. Those with BPD (n = 80) according to the SCID-BPD and 111 non-BPD controls were evaluated using the Structured Clinical Interview for DSM-IV Dissociative Disorders by a psychiatrist blind to the diagnosis. Of the participants, 19.7% reported SDEPQ (17.8%) and/or SDERQ (11.0%) scores above cutoff levels and impairment from these experiences. Principal component analysis of 26 items of both scales yielded 4 factors: cognitive-emotional self-detachment, perceptual detachment, bodily self-detachment, and detachment from reality. Participants with concurrent DD and BPD had the highest scores for DEP and DER in the clinical interview and self-report. The total number of BPD criteria was associated with the severity of childhood trauma and dissociation. Both BPD and DD were associated with clinician-assessed and self-reported DER, self-reported DEP, and the cognitive-emotional self-detachment factor. Unlike BPD, DD was associated with clinician-assessed DEP, and BPD was related to the self-reported detachment from reality factor. Although the latter was correlated with the total childhood trauma score, possibly because of dissociative amnesia, clinician-assessed DER was not. Being the closest factor to BPD, the factor of detachment from reality warrants further study.
```

### Paper 27/44 — `P-88F94C7227`
- **paper_id:** `P-88F94C7227`
- **Title:** Dissociative Disorder in the Iranian Culture: The Lawless Utopia
- **Authors:** Seddigh R (2021) · **Venue:** Iranian journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Epidemiologic and etiological studies of dissociative disorders are a challenging area in psychiatry. These challenges become more complex when noting that the existing theories cannot explain the differences observed in certain cases; for example, studies in Iran have reported the prevalence of dissociative disorders (dissociative amnesia, dissociative fugue, and depersonalization disorder) as less than 0.6%, and there has been no reported case of dissociative identity disorder (DID) in this country; meanwhile, the prevalence of all dissociative disorders in the general population of the US has been reported as 18.3%, and the prevalence of DID as about 1.1%. Although several studies indicate the high prevalence of dissociative symptoms in many Iranian psychiatric illnesses, dissociative disorders as a stand-alone disorder have a very low prevalence in Iran. The present article attempts to propose a possible hypothesis for the answer to the above questions through a different cultural conceptualization and seeks to be of some help to future studies in this area. Certainly, this hypothesis requires a careful study to be validated.
```

### Paper 28/44 — `P-70734EB62C`
- **paper_id:** `P-70734EB62C`
- **Title:** The pattern of dissociative symptoms differs between post-traumatic stress disorder and first esketamine administration for treatment-resistant depression
- **Authors:** Williamson D, Williamson L, Vaccarino V, Bremner JD (2025) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with post-traumatic stress disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Dissociative symptoms are commonly observed in a substantial minority of patients with Post-Traumatic Stress Disorder (PTSD) and during the first administration of esketamine for the treatment of Treatment-Resistant Depression (TRD). We examine differences in the number and pattern of dissociative symptoms (depersonalization, derealization, dissociative amnesia, identity fragmentation) reported by these two groups. Methods Data for patients diagnosed with PTSD (N = 134) were drawn from studies of individuals with exposure to civilian traumas, childhood abuse or combat trauma. Data for patients with TRD undergoing their first treatment session with ESK (N = 759) were derived from published results detailing the presentation of dissociative symptoms during FDA registration trials. Results Dissociative symptoms in general were more prevalent in the ESK group (p Limitations Groups differed in terms of demographics and duration of experienced dissociative symptoms; inability to examine potential impact of different esketamine doses. Conclusions The pattern of dissociative symptoms endorsed by patients with PTSD differs from that reported by patients with TRD receiving esketamine for the first time, suggesting the possibility that the etiology of "dissociative symptoms" may vary across therapeutic conditions.
```

### Paper 29/44 — `P-0D8107762C`
- **paper_id:** `P-0D8107762C`
- **Title:** Alexithymia and problematic sexual behaviour: the mediation of dissociative patterns
- **Authors:** Topino E, Fioravanti G, Fabiani D, Musetti A et al. (2025) · **Venue:** Health psychology report
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `clinical_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BACKGROUNDSex addiction is a behavioural addiction that has received increasing scientific attention in recent years. Indeed, problematic sexual behaviours represent a growing clinical concern, often associated with significant emotional distress and interpersonal difficulties. In light of this, the present study aimed to investigate its psychological antecedents by exploring the role of alexithymia and dissociation, and by examining the effect of gender as a covariate.PARTICIPANTS AND PROCEDUREA sample of 326 participants completed validated self-report measures assessing alexithymia, dissociative experiences, and problematic sexual behaviour. Data analysis included ANOVAs, regression models, and a path analysis.RESULTSThe results showed that two subdimensions of alexithymia (difficulty in identifying feelings and difficulty in describing feelings) were significantly associated with higher levels of sex addiction. Moreover, the dissociation subdimension of absorption significantly mediated both relationships, while dissociative amnesia and depersonalization/derealization did not show significant mediation effects. Gender also played a role, with male participants reporting higher levels of problematic sexual behaviour.CONCLUSIONSThese findings offer novel insight into the emotional and dissociative processes underlying sex addiction. The results emphasize the central role of absorption (a form of dissociation involving deep immersion in internal experience) as a potential emotional avoidance strategy that may sustain compulsive sexual behaviours. Understanding these mechanisms can guide future research and inform the development of targeted clinical interventions. Additionally, the relevance of gender differences suggests the importance of considering sex-specific pathways in assessment and treatment planning.

BACKGROUND:
Problematic sexual behaviour (Aaron, 2012) has been described in the scientific and clinical literature using a variety of terms, including sex addiction (Rosenberg et al., 2014), hypersexuality (Elrafei & Jamali, 2022), and compulsive sexual behaviour (Derbyshire & Grant, 2015). Although these labels originate from different theoretical perspectives, they all refer to persistent and repetitive patterns of sexual impulses and behaviours that the individual finds difficult to control, leading to distress and significant impairment in daily functioning (see Pistre et al., 2023; Sahithya & Kashyap, 2022 for reviews). Among the first to introduce the term sex addiction was Orford (1978), who conceptualised it as a behavioural disorder characterised by compulsive sexual activity pursued despite negative consequences. Since then, interest in this phenomenon has increased, and growing efforts have been made to define its clinical boundaries and underlying psychological mechanisms. A relevant step in this direction occurred during the development of the latest edition of the Diagnostic and Statistical Manual of Mental Disorders, where the condition referred to as hypersexual disorder was proposed for inclusion. This construct described a pattern involving repetitive intrusive sexual fantasies and thoughts, excessive sexual behaviours, and an inability to control one’s sexual activity, resulting in psychological distress and impairment in relational and social life. Despite the scientific debate it generated, the proposal was not accepted, and the disorder was ultimately excluded from the DSM-5 (Kafka, 2010; American Psychiatric Association, 2013). On the other hand, the World Health Organization took a more decisive position. In the latest revision of the International Classification of Diseases (ICD-11), compulsive sexual behaviour disorder (CSBD) was formally included and categorised as an impulse control disorder (World Health Organization, 2022). According to the ICD-11, CSBD is defined as a persistent pattern of failure to control intense, repetitive sexual impulses or urges, resulting in repetitive sexual behaviour over an extended period of time, typically six months or more. The behaviour must lead to marked distress or significant impairment in personal, social, educational, or occupational f
```

### Paper 30/44 — `P-752FC8525A`
- **paper_id:** `P-752FC8525A`
- **Title:** Dissociative disorders in the psychiatric emergency ward
- **Authors:** Sar V, Koyuncu A, Ozturk E, Yargic LI et al. (2007) · **Venue:** General hospital psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 41 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The aim of this study was to determine the prevalence of dissociative disorders among emergency psychiatric admissions. Method Forty-three of the 97 consecutive outpatients admitted to the psychiatric emergency unit of a university hospital were screened using the Dissociative Experiences Scale (DES). Seventeen (39.5% of the 43 evaluated) patients with a DES score above 25.0 were then interviewed with the Dissociative Disorders Interview Schedule and the Structured Clinical Interview for Dissociative Disorders. Results Fifteen emergency unit patients (34.9% of the 43 evaluated participants) were diagnosed as having a dissociative disorder. Six (14.0%) patients had dissociative identity disorder, 6 (14.0%) had dissociative disorder not otherwise specified, and 3 (7.0%) had dissociative amnesia. The average DES score of dissociative patients was 43.7. A majority of them had comorbid major depression, somatization disorder, and borderline personality disorder. Most of the patients with dissociative disorder reported auditory hallucinations, symptoms associated with psychogenic amnesia, flashback experiences, and childhood abuse and/or neglect. Conclusions Dissociative disorders constitute one of the diagnostic groups with high relevance in emergency psychiatry.
```

### Paper 31/44 — `P-CFF716D87C`
- **paper_id:** `P-CFF716D87C`
- **Title:** The validity of DSM-IV dissociative disorders categories in south-west Uganda
- **Authors:** Van Duijl M, Cardeña E, De Jong JT (2005) · **Venue:** Transcultural psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 34 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There is little systematic research on the cross-cultural validity of the dissociative disorders, especially in non-western countries. This study evaluates the fit of the DSM-IV classification and concepts of these disorders with local concepts, experiences and local presentations in south-west Uganda. We conducted focus group discussions with medical students, traditional healers, religious leaders, counselors, community members and other health workers (n=48). They were supplemented by key informant interviews with religious people, traditional healers and leaders (n=11). The responses were subjected to thematic analysis. Dissociative amnesia and depersonalization were generally recognized and seen as the result of traumatic experiences and were useful categories in Uganda. However, dissociative fugue did not match local concepts and was confused with spirit possession and other conditions such as alcoholic fugues and dementia. The description of dissociative identity disorder was always interpreted as a possession trance disorder by the local healers. We found only partial support for the validity of the DSM-IV classification of dissociative disorders in Uganda.
```

### Paper 32/44 — `P-24C9C5DF39`
- **paper_id:** `P-24C9C5DF39`
- **Title:** Dissociative Amnesia: Remembrances Under Cover
- **Authors:** Staniloiu A, Markowitsch HJ (2024) · **Venue:** Topics in cognitive science
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The existence or questionability of "repressed memories" can be discussed as being a matter of definition. It seems, however, far-fetched to consider all "lost" memories as caused by encoding problems, brain damage, forgetfulness, failure to disclose events, and so on. We argue that dissociative amnesia (DA) (or "psychogenic amnesia," or "functional amnesia," or, as we favor to call it, "mnestic block syndrome") is caused by psychic alterations, but ultimately they can be traced to changes in the physiology of the brain, as we are of the opinion that all memory processes-positive or negative-alter brain functions, sometimes more permanently, sometimes transiently. We have proven this idea using functional imaging techniques, in particular fluoro-deoxy-d-glucose positron emission tomography. Having investigated dozens of patients with severe and long-lasting DA conditions, we believe it to be disrespectful to many (but not to all) of the affected patients to question their disease condition, which can be proven to be not caused by feigning, malingering, or direct brain damage.
```

### Paper 33/44 — `P-97EE780FEB`
- **paper_id:** `P-97EE780FEB`
- **Title:** Dissociative amnesia
- **Authors:** Staniloiu A, Markowitsch HJ (2014) · **Venue:** The lancet. Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 68 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dissociative amnesia is one of the most enigmatic and controversial psychiatric disorders. In the past two decades, interest in the understanding of its pathophysiology has surged. In this report, we review new data about the epidemiology, neurobiology, and neuroimaging of dissociative amnesia and show how advances in memory research and neurobiology of dissociation inform proposed pathogenetic models of the disorder. Dissociative amnesia is characterised by functional impairment. Additionally, preliminary data suggest that affected people have an increased and possibly underestimated suicide risk. The prevalence of dissociative amnesia differs substantially across countries and populations. Symptoms and disease course also vary, indicating a possibly heterogeneous disorder. The accompanying clinical features differ across cultural groups. Most dissociative amnesias are retrograde, with memory impairments mainly involving the episodic-autobiographical memory domain. Anterograde dissociative amnesia occurring without significant retrograde memory impairments is rare. Functional neuroimaging studies of dissociative amnesia with prevailing retrograde memory impairments show changes in the network that subserves autobiographical memory. At present, no evidence-based treatments are available for dissociative amnesia and no broad framework exists for its rehabilitation. Further research is needed into its neurobiology, course, treatment options, and strategies to improve differential diagnoses.
```

### Paper 34/44 — `P-BD7EB9B360`
- **paper_id:** `P-BD7EB9B360`
- **Title:** Dissociative amnesia in dissociative disorders and borderline personality disorder: self-rating assessment in a college population
- **Authors:** Sar V, Alioğlu F, Akyuz G, Karabulut S (2014) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside borderline personality disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 23 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dissociative amnesia (DA) among subjects with a dissociative disorder and/or borderline personality disorder (BPD) recruited from a nonclinical population was examined. The Steinberg Dissociative Amnesia Questionnaire (SDAQ), the Childhood Trauma Questionnaire, and the self-report screening tool of the BPD section of the Structured Clinical Interview for DSM-IV(SCID-BPD) were administered to 1,301 college students. A total of 80 participants who were diagnosed with BPD according to the clinician-administered SCID-BPD and 111 nonborderline controls were evaluated using the Structured Clinical Interview for DSM-IV Dissociative Disorders (SCID-D) by a psychiatrist blind to diagnosis and scale scores. Internal consistency analyses and test-retest evaluations suggested that the SDAQ is a reliable instrument for the population studied. Of the participants, 20.6% reported an SDAQ score of 20 or above and impairment by DA. Those who had both dissociative disorder and BPD (n = 78) had the highest SDAQ scores. Both disorders had significant effects on the SCID-D total and amnesia scores in the variance analysis. On SDAQ scores, however, only BPD had this effect. There was a significant interaction between the 2 disorders for the SCID-D total but not for the SDAQ or SCID-D amnesia scores. BPD represented the severity of dissociation and childhood trauma in this study group. However, in contrast to the dissociative disorders, BPD was characterized by better awareness of DA in self-report. The discrepancies between self-report and clinical interview associated with BPD and dissociative disorders are discussed in the context of betrayal theory (J. J. Freyd, 1994) of BPD and perceptual theory (D. B. Beere, 2009) of dissociative disorders.
```

### Paper 35/44 — `P-EC6A0A14DC`
- **paper_id:** `P-EC6A0A14DC`
- **Title:** Dissociative disorders among adults in the community, impaired functioning, and axis I and II comorbidity
- **Authors:** Johnson JG, Cohen P, Kasen S, Brook JS (2006) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `epidemiological_cohort` | **Citations:** 76 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To investigate the association of dissociative disorder (DD) with impaired functioning and co-occurring Axis I and personality disorders among adults in the community. Method Psychiatric interviews were administered to a sample of 658 adult participants in the Children in the Community Study, a community-based longitudinal study. Results Depersonalization disorder (prevalence: 0.8%), dissociative amnesia (prevalence: 1.8%), dissociative identity disorder (prevalence: 1.5%), and dissociative disorder not otherwise specified (prevalence: 4.4%), evident within the past year, were each associated with impaired functioning, as assessed by the clinician-administered Global Assessment of Functioning Scale. These associations remained significant after controlling for age, sex, and co-occurring disorders. Individuals with anxiety, mood, and personality disorders were significantly more likely than individuals without these disorders were to have DD, after the covariates were controlled. Individuals with Cluster A (DD prevalence: 58%), B (DD prevalence: 68%), and C (DD prevalence: 37%) personality disorders were substantially more likely than those without personality disorders were to have DD. Conclusions DD is associated with clinically significant impairment among adults in the community. DD may be particularly prevalent among individuals with personality disorders.
```

### Paper 36/44 — `P-86078C032F`
- **paper_id:** `P-86078C032F`
- **Title:** Man of Mystery: A Case Report of Dissociative Amnesia in Schizophrenia
- **Authors:** Li K, Yang WT, Perez AG (2021) · **Venue:** Cureus
- **Relevance (Agent 2.5):** `manifestation_subtopic` (48.0/100 — Single-patient case report)
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
This case report is unique in its rare presentation of dissociative amnesia with schizophrenia and CT presentation of involutionary prefrontal cortex change. In this case, the patient lost all autobiographical information and memories of his past. He mysteriously appeared in the public health system six months ago without a previous public record and with an alias. In addition, he presented with disorganized behavior, dissociative amnesia, and was internally preoccupied. We diagnosed the patient with schizophrenia and started pharmacological intervention. Unfortunately, the patient had no improvement of insight, and his memory problem persisted despite the treatment. Thus, this case brings attention to dissociative amnesia with comorbid schizophrenia. Moreover, the patient had improvement in mood, but his dissociative amnesia persisted despite medication.

INTRODUCTION:
In the Diagnostic and Statistical Manual of Mental Disorders, 5th Edition (DSM-V), dissociative amnesia is the inability to recall important autobiographical information that one should store in memory and would readily remember. It was depicted in popular culture as early as during the Shakespeare era. In this case, we identified generalized amnesia in the patient due to the complete loss of personal identity that’s not pertinent to a specific period [1]. Dissociative amnesia is often related to extreme emotional stress or conflict and is more common among combat veterans and sexual assault victims.Dissociative amnesia is a rare presentation with a prevalence of 0.2% [2], and very few case reports have been written about it [3-4]. Moreover, the demographics of the disease are more commonly seen among restrictive cultures and females [1]. Very rarely is dissociative amnesia seen presented along with comorbid schizophrenia [5]. Nevertheless, this case demonstrates that dissociative amnesia can co-present with schizophrenia.

CASE PRESENTATION:
We present a 28-year-old homeless Caucasian man brought in involuntarily by the police for being naked and acting disoriented in public. The medicine ward first admitted the patient for an altered mental status workup and then medically cleared and transferred him to the inpatient psychiatry unit. Later on, the patient was sent to mental health court and was granted six months of inpatient treatment at the state hospital due to self negligence. The patient presented with dissociative amnesia with medical clearance from the ER during this psychiatric hospitalization episode. He was later assessed by inpatient psychiatrists determining that he could not recall any autobiographical information before his first visit to the Jackson health system six months ago despite being oriented to the current person, place, time, and event. The patient first appeared in the Jackson health system in April 2021, for which he presented for treatment of cellulitis of his right hand. A few months later, the patient was hospitalized and admitted to the psych ward for altered mental status one time before his current psychiatric hospitalization episode. In this episode, he had acute kidney injury secondary to rhabdomyolysis with a CPK of 1439. In addition, the patient was found to have diabetes mellitus type II and had glucose in the 140 - 200 mg/dL range. The patient was a poor historian and unable to provide any pertinent social history through his past admissions and during this current admission. When asked about his family, the patient repeatedly answered, “I don’t think I have a family.” When we further questioned the question about his childhood and schooling, he replied, “who remembers things in the past? I only live in the moment.” He could not recall any information about his childhood, family, or living area. Later on, he denied having any biological family and stated that “Virgin Mary and Jesus Christ are my mother and father.” The patient admitted to being homeless. Based on our assessment, he did not have any insight into his psychiatric or medical conditions. Interestingly, he tended to get more guarded and agitated whenever examiners questioned about his past. In addition, despite staff explaining to him multiple ti
```

### Paper 37/44 — `P-D49121E25A`
- **paper_id:** `P-D49121E25A`
- **Title:** Psychogenic or dissociative fugue: a clinical investigation of five cases
- **Authors:** Coons PM (1999) · **Venue:** Psychological reports
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dissociative Amnesia (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dissociative fugue (formerly psychogenic fugue) is a rare and little understood dissociative disorder. Following a review of the pertinent literature, five cases of dissociative fugue are described. These cases were systematically studied with a comprehensive history, mental status examination, physical and neurological evaluation, review of previous medical and psychiatric records, and psychological testing including MMPI, WAIS-R, electroencephalogram, and Dissociative Experiences Scale. An unexpected finding was that, in some cases, associated criminal activity may allow the person with dissociative fugue to continue to function in spite of their loss of memory and original identity.
```

### Paper 38/44 — `P-2F79B95184`
- **paper_id:** `P-2F79B95184`
- **Title:** Global functioning and disability in dissociative disorders
- **Authors:** Mueller-Pfeiffer C, Rufibach K, Perron N, Wyss D et al. (2012) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dissociative disorders are frequent comorbid conditions of other mental disorders. Yet, there is controversy about their clinical relevance, and little systematic research has been done on how they influence global functioning. Outpatients and day care patients (N=160) of several psychiatric units in Switzerland were assessed with the Structured Clinical Interview for Diagnostic and Statistical Manual of Mental Disorders (DSM)-IV Axis I Disorders, Structured Clinical Interview for DSM-IV Dissociative Disorders, Global Assessment of Functioning Scale, and World Health Organization Disability Assessment Schedule-II. The association between subjects with a dissociative disorder (N=30) and functional impairment after accounting for non-dissociative axis I disorders was evaluated by linear regression models. We found a proportion of 18.8% dissociative disorders (dissociative amnesia=0%, dissociative fugue=0.6%, depersonalization disorder=4.4%, dissociative identity disorder=7.5%, dissociative disorder-not-otherwise-specified=6.3%) across treatment settings. Adjusted for other axis I disorders, subjects with a comorbid dissociative identity disorder or dissociative disorder-not-otherwise-specified had a median global assessment of functioning score that was 0.86 and 0.88 times, respectively, the score of subjects without a comorbid dissociative disorder. These findings support the hypothesis that complex dissociative disorders, i.e., dissociative identity disorder and dissociative disorder-not-otherwise-specified, contribute to functional impairment above and beyond the impact of co-existing non-dissociative axis I disorders, and that they qualify as "serious mental illness".
```

### Paper 39/44 — `P-193C33E395`
- **paper_id:** `P-193C33E395`
- **Title:** Deeper into dissociative Amnesia: A perspective from Higher-Order theories of consciousness
- **Authors:** Tytgat EM, Panagiotou M (2026) · **Venue:** Consciousness and cognition
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Memory is a fundamental brain function relying on complex neurological mechanisms that involve the processes of experiencing, encoding, consolidating and retrieving. A disorder primarily characterized by the loss of (autobiographical) memory owing to stressful or traumatic events is dissociative amnesia, the underlying mechanisms of which are poorly understood and further research is warranted. In this review, we first outline the memory systems and associated brain areas, then introduce the neural suppression pathways of memory retrieval and discuss the neural correlates and influential theoretical models of dissociative amnesia. After reviewing notable consciousness theories, we finally examine dissociative amnesia through the lens of higher-order theories of consciousness. We propose a theoretical model, the metarepresentational system of memory suppression which learns, through self-organizing processes, to downregulate or block access to a negatively colored autobiographical content. More specifically, we hypothesize that dissociative amnesia, primarily addressing some of its selective forms, may emerge from a functional disconnect between first-order representations, located in the neocortex and hippocampus and higher-order representations, the metarepresentations, located in the dorsal anterior cingulate cortex (dACC) and dorsolateral prefrontal cortex (DLPFC) which evaluate and regulate conscious access. Additionally, we discuss that the inhibitory mechanisms in the metarepresentational system are flexible and dynamic and can reverse the suppression given the appropriate conditions, as seen in actual dissociative amnesia cases. Although empirical evidence is needed to support our theory, we suggest that disruptions in conscious access, such as those seen in dissociative amnesia, offer a powerful window into the broader mechanisms of consciousness.
```

### Paper 40/44 — `P-3C5A76E109`
- **paper_id:** `P-3C5A76E109`
- **Title:** An "Engram-Centric" Approach to Transient Global Amnesia (TGA) and Other Acute-Onset Amnesias
- **Authors:** Larner AJ (2025) · **Venue:** Neurology international
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `neuroscience` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractThe differential diagnosis of acute-onset amnesia includes transient global amnesia (TGA), transient epileptic amnesia (TEA), and functional (or psychogenic) amnesia. The most common of these, TGA, is a rare but well-described condition characterised by a self-limited episode of dense anterograde amnesia with variable retrograde amnesia. Although the clinical phenomenology of TGA is well described, its pathogenesis is not currently understood, thus preventing the development of evidence-based therapeutic recommendations. Here, TGA, TEA, and functional amnesia are considered in light of the historical engram conception of memory, now informed by recent experimental research, as disturbances in distributed ensembles of engram neurones active during memory formation and recall. This analysis affords therapeutic implications for these conditions, should interventions to reactivate latent or silent engrams become available.Keywords: amnesia, ecphory, engram, functional amnesia, TEA, TGA

1. INTRODUCTION: TRANSIENT GLOBAL AMNESIA (TGA):
Towards the end of November 1957, a 55-year-old school teacher, Mr. H., and his wife travelled from their home in Brooklyn to meet their daughter in a department store. During their meeting, he excused himself and about 35 min later was found apparently confused and bewildered, asking where he was and where he was going. His daughter, a physician, observed that her father was repeatedly asking the same questions and had a loss of memory for recent events; despite this, his neurological examination was normal. About five hours after the onset of symptoms, an electroencephalograph (EEG) was performed, which was normal. By the evening his memory was starting to return, and on the following day it was normal aside from a memory gap relating to the hours when he was confused.The case of Mr. H. was subsequently presented to the New York Neurological Society at the New York Academy of Medicine on 9 October 1958 by Dr. Morris B. Bender (1905–1983) [1]. Bender, Neurologist to the Mount Sinai Hospital in New York City, titled his presentation “Single episode of confusion with amnesia”, as for similar cases he had previously reported [2]. However, by the time of Bender’s presentation to the New York Neurological Society, C. Miller Fisher (1913–2012) and Raymond D. Adams (1911–2008) in Boston had described similar cases using the term “transient global amnesia” (TGA) [3]. The latter terminology has persisted [4], in part because Bender erred in thinking such cases consisted of single, isolated, episodes (even though the amnesia is not “global” in the context of the current understanding of memory function). Bender’s 1960 publication described 26 patients, none of whom had had a second event recorded in up to ten years of follow-up. However, patients with recurrent episodes of TGA were later described, although this was initially thought unusual [5,6].TGA has intrigued clinicians over the subsequent decades since these descriptions. Large amounts of empirical data have been collected regarding clinical features, investigation findings, prognosis, and epidemiology, including predisposing and precipitating factors [7,8]. Whilst certain factors appear to increase the likelihood of having TGA, including demographic (e.g., age), environmental (e.g., water contact, temperature change), or lifestyle (e.g., sexual activity) factors, these are neither necessary nor sufficient for TGA to occur. Furthermore, the pathogenesis of such relatively stereotyped and apparently self-limiting episodes remains unknown. Aetiological speculations, including a type of epileptic seizure [4], a cerebrovascular event [9], and a form of migraine, tell us little, if anything, about the pathophysiology of TGA. Hence, no evidence-based therapeutic or prophylactic recommendations can currently be made [8]. Nevertheless, it is recognised that TGA may tell us something about the cognitive architecture of the brain and the mechanisms of human memory.

2. DIFFERENTIAL DIAGNOSIS OF ACUTE-ONSET AMNESIA:
The differential diagnosis of acute-onset amnesia is potentially broad, including certain focal cerebrovascular accidents (“str
```

### Paper 41/44 — `P-1001A4F3CB`
- **paper_id:** `P-1001A4F3CB`
- **Title:** The Frequency of Dissociative Disorders Among Women Who Experienced Physical Domestic Violence and Were Referred to the Mashhad Department of Forensic Medicine In 2024
- **Authors:** Bahrami Z, Naghsh A, Saghebi A (2025) · **Venue:** Journal of family & reproductive health
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Dissociative disorders are a range of conditions characterized by a sudden, temporary disruption in a person's consciousness, memory, identity, or perception. This study aimed to determine the prevalence of dissociative disorders among women who had experienced physical domestic violence and were referred to the Department of Forensic Medicine. Materials and methods This cross-sectional study was conducted at the Mashhad Department of Forensic Medicine in 2024. The primary objectives were to determine the prevalence of dissociative amnesia, dissociative fugue, dissociative identity disorder, and depersonalization/derealization disorder in this population. Data were collected using two instruments: the Dissociative Experiences Scale (DES) and the Structured Clinical Interview for DSM Dissociative Disorders (SCID-D). Results Among the participants, 22.6% were diagnosed with a dissociative disorder. The prevalence rates for specific disorders were 21.7% for dissociative amnesia, 5.7% for dissociative fugue, 9.9% for dissociative identity disorder, and 12.7% for depersonalization/derealization disorder. A lower level of education (non-university) was significantly associated with a higher prevalence of overall dissociative experiences, dissociative amnesia, and depersonalization/derealization. Conclusion The findings indicate a relatively high frequency of dissociative disorders among women who experienced physical domestic violence and were referred to the Mashhad Department of Forensic Medicine in 2024.
```

### Paper 42/44 — `P-1D52403D89`
- **paper_id:** `P-1D52403D89`
- **Title:** In a UK sample, EMDR and other trauma therapists indicate beliefs in unconscious repression and dissociative amnesia
- **Authors:** Radcliffe PJ, Patihis L (2025) · **Venue:** Memory (Hove, England)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ABSTRACTThis study explored UK mental health professionals’ beliefs (N = 178) for autobiographical memory function for trauma in the context of adverse therapeutic outcomes, e.g., false memories. It captures novel data on controversial memory beliefs for unconscious repression, dissociative amnesia and dissociative identity disorder (DID). Study participants were mental health professionals and included non-trauma-focused, (n = 92), trauma-focused EMDR practitioners (n = 62) and (non-EMDR) trauma-focused practitioners (n = 24). Most study participants indicated some degree of belief in repression (>78%) and dissociative amnesia (>84%). EMDR and other trauma-focused practitioners showed elevated agreement for controversial memory notions. The EMDR practitioner group also showed more belief in the diagnostic validity of DID. New data on mental health professionals’ beliefs about the aetiology of psychogenic non-epileptic seizures (PNES) was also captured. Most study participants “Somewhat agreed” or “Agreed” that “blocked out” trauma memories are causally related to dissociation and physical symptoms, e.g., PNES (>78%); EMDR practitioners showed the highest degree of agreement (91%). The impact of memory beliefs alongside EMDR theory and practice is considered in the context of adverse therapeutic outcomes, e.g., false or non-experienced memories. Recommendations are made for future research to mitigate against adverse health outcomes.

WHY BELIEVING IN UNCONSCIOUS REPRESSION AND DISSOCIATIVE AMNESIA IS CONTROVERSIAL:
Unconscious repression is a psychoanalytical idea that memory for traumatic experiences can be involuntarily banished from conscious awareness because it is too painful to consciously retain (for its Freudian roots see, Crews, 1995; Ellenberger, 1970; McNally, 2003, pp. 159–168). The notion flourished in the United States in the 1980s–1990s. Proponents of repression theorised that memory for traumatic childhood abuse, e.g., incest, worked differently (e.g., Bass & Davis, 1988; Brown et al., 1998; Fredrickson, 1992; Freyd, 1994 (betrayal theory); Gleaves, 1996; Spiegel, 1997; Terr, 1994; Van der Kolk, 1994 (body memories)). The notion was inextricably linked with the therapeutic belief that such repressed memories could be accurately therapeutically retrieved.A type of “search and rescue” therapy evolved (Yapko, 1994b, p. 45). Therapists (from varying professional backgrounds) conducted “memory work” (Lindsay & Read, 1995, p. 850) to recover suspected, repressed, trauma memories – despite patients’ absence of recall for trauma. Techniques utilised to recover such memories included drug abreaction, dream analysis, extensive rumination, instructions to remember, feelings work, guided imagery and hypnotic regression. These techniques were criticised by some scholars and clinicians (Lindsay & Read, 1995; Pope & Hudson, 1995). Many of these purported recovered memories were extraordinary e.g., satanic abuse, torture, and murder (see Loftus & Ketcham, 1996; Ofshe & Watters, 1996; Pendergrast, 1995) and mostly false (see Lanning, 1992; La Fontaine, 1998; Mair, 2013; for retractor studies see Lief & Fetkewicz, 1995; De Rivera, 1997) – the iatrogenic product of risky therapeutic techniques (Lambert & Lilienfeld, 2007; Lilienfeld, 2007).The notion of repression and associated memory recovery work was discredited during the Memory Wars (Crews, 1995; see Lynn et al., 2023 for a historical overview). The scientific validity of repression was questionable (e.g., Brainerd, 2005; Holmes, 1990; McGaugh, 2003; McHugh, 2008; McNally, 2007; McNally, 2003; Pope & Hudson, 1995; Shobe & Kihlstrom, 1997). Some clinicians at that time also questioned the scientific validity of dissociative amnesia, which closely resembled repression (e.g., Pope et al., 1998). Yet despite concerns, the concept of dissociative amnesia gained (and has retained) official clinical recognition (Diagnostic and Statistical Manual of Mental Disorders Fourth edition(DSM-IV); American Psychiatric Association, 1994; Diagnostic and Statistical Manual of Mental Disorders Fifth Edition, Text Revision (DSM-5-TR); American Psychiatric Association, 2022 (p.337)
```

### Paper 43/44 — `P-D2E2E146E8`
- **paper_id:** `P-D2E2E146E8`
- **Title:** Believing in dissociative amnesia relates to claiming it: a survey of people's experiences and beliefs about dissociative amnesia
- **Authors:** Mangiulli I, Jelicic M, Patihis L, Otgaar H (2021) · **Venue:** Memory (Hove, England)
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dissociative amnesia is one of the most controversial categories in the field of psychiatry and clinical psychology. Self-reports of dissociative amnesia in the general population, and beliefs about this topic, have so far not been subjected to empirical scrutiny. Here, we surveyed a sample from the general population ( N = 1017), revealing that about a tenth ( n = 102) claimed to have experienced dissociative amnesia. Some claims pertained to amnesia for traumatic autobiographical experiences (e.g., sexual assault), while other claims reflected memory loss for experiences that can be regarded as non-traumatic or non-stressful (e.g., dissociative amnesia for an anniversary). Importantly, many participants believed in the existence of dissociative amnesia, and those who claimed dissociative amnesia indicated even more belief in this phenomenon than the rest of the sample. Finally, many participants indicated to have at least once claimed to have feigned memory loss in their life, and that they experienced some form of forgetting when trying to retrieve events for which they lied upon. Overall, our findings suggest that claiming dissociative amnesia goes hand in hand with believing in dissociative amnesia.
```

### Paper 44/44 — `P-BB463D42B7`
- **paper_id:** `P-BB463D42B7`
- **Title:** Psychogenic amnesia: syndromes, outcome, and patterns of retrograde amnesia
- **Authors:** Harrison NA, Johnston K, Corno F, Casey SJ et al. (2017) · **Venue:** Brain : a journal of neurology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Amnesia)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There are very few case series of patients with acute psychogenic memory loss (also known as dissociative/functional amnesia), and still fewer studies of outcome, or comparisons with neurological memory-disordered patients. Consequently, the literature on psychogenic amnesia is somewhat fragmented and offers little prognostic value for individual patients. In the present study, we reviewed the case records and neuropsychological findings in 53 psychogenic amnesia cases (ratio of 3:1, males:females), in comparison with 21 consecutively recruited neurological memory-disordered patients and 14 healthy control subjects. In particular, we examined the pattern of retrograde amnesia on an assessment of autobiographical memory (the Autobiographical Memory Interview). We found that our patients with psychogenic memory loss fell into four distinct groups, which we categorized as: (i) fugue state; (ii) fugue-to-focal retrograde amnesia; (iii) psychogenic focal retrograde amnesia following a minor neurological episode; and (iv) patients with gaps in their memories. While neurological cases were characterized by relevant neurological symptoms, a history of a past head injury was actually more common in our psychogenic cases (P = 0.012), perhaps reflecting a 'learning episode' predisposing to later psychological amnesia. As anticipated, loss of the sense of personal identity was confined to the psychogenic group. However, clinical depression, family/relationship problems, financial/employment problems, and failure to recognize the family were also statistically more common in that group. The pattern of autobiographical memory loss differed between the psychogenic groups: fugue cases showed a severe and uniform loss of memories for both facts and events across all time periods, whereas the two focal retrograde amnesia groups showed a 'reversed' temporal gradient with relative sparing of recent memories. After 3-6 months, the fugue patients had improved to normal scores for facts and near-normal scores for events. By contrast, the two focal retrograde amnesia groups showed less improvement and continued to show a reversed temporal gradient. In conclusion, the outcome in psychogenic amnesia, particularly those characterized by fugue, is better than generally supposed. Findings are interpreted in terms of Markowitsch's and Kopelman's models of psychogenic amnesia, and with respect to Anderson's neuroimaging findings in memory inhibition.
```
