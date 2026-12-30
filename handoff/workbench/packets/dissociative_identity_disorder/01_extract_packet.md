# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`dissociative_identity_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/dissociative_identity_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 14 scouted landmarks) across 16 disciplines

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

# TARGET DIAGNOSIS: Dissociative Identity Disorder (`dissociative_identity_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `somatic_dissociative` | **Prevalence:** ~1.0–1.5% (contested range: 0.1–1.5%)
- **DSM-5-TR:** F44.81 | **ICD-11:** 6B64 | **HiTOP:** Internalizing / Trauma-Dissociative
- **Summary:** Disruption of identity characterized by two or more distinct personality states and amnesia; one of psychiatry's sharpest battlegrounds between the trauma model and sociocognitive/iatrogenic models.
- **Total Corpus Surveyed:** 286 works | **Core Packet:** 44 works across 16 disciplines
- **Relevance Mix:** comorbidity_interface: 2, core_primary: 42
- **Discipline Mix:** Anthropology & Cross-Cultural: 4, Bioethics & Mental Health Law: 1, Clinical Psychology: 3, Cognitive Psychology & Science: 2, Critical Psychiatry: 1, Developmental Psychology: 3, Epidemiology: 2, Genetics & Genomics: 2, Lived Experience & Mad Studies: 4, Neuroscience: 2, Phenomenology: 4, Philosophy of Psychiatry: 6, Psychiatry & Clinical Medicine: 3, Psychopharmacology: 3, Public Health & Policy: 1, Sociology: 3

Write ONLY the valid JSON array to: `outputs/dissociative_identity_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-63D74DE97E`
- **paper_id:** `P-63D74DE97E`
- **Title:** Rewriting the Soul: Multiple Personality and the Sciences of Memory
- **Authors:** Ian Hacking (1995) · **Venue:** Princeton University Press eBooks
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 1881 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Asks how defining an illness changes the people diagnosed with it, and links the rise of multiple personality to new sciences of memory. Hacking does not deny that the condition is real. Based on publisher and review summaries, not the full text.
```

### Paper 2/44 — `P-E6B46E819E`
- **paper_id:** `P-E6B46E819E`
- **Title:** Dialogues Between Philosophy and Psychiatry: The Case of Dissociative Identity Disorder
- **Authors:** Güell, Francisco (2017) · **Venue:** Springer (book chapter)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Traces disputes over the disorder to a Lockean idea of the person as consciousness and memory. The authors propose instead a view of the person as a mind-body unity with a dynamic identity.
```

### Paper 3/44 — `P-8CE6B3E84C`
- **paper_id:** `P-8CE6B3E84C`
- **Title:** The Prevalence of Dissociative Disorders and Spirit Possession in the General Population: A Systematic Review and Meta-Analysis With the Moderating Effect of Individualism–Collectivism on Prevalence Rates
- **Authors:** Carraturo, Fabio (2025) · **Venue:** Clinical Psychological Science
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): National individualism was positively associated with the prevalence of dissociative disorders. A reliable pooled prevalence could be computed only for depersonalization disorder, not for DID. Covers dissociative disorders as a group.
```

### Paper 4/44 — `P-7392BACD13`
- **paper_id:** `P-7392BACD13`
- **Title:** “Here’s Dissociative Identity Disorder, and we’re not that”: a constructivist grounded theory exploration of multiplicity experiences
- **Authors:** Eve, Zarah (2024) · **Venue:** Psychosis
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): The model centres on misunderstanding, media, language, and recognition and regulation. The authors hold that being multiple is distinct from clinical ideas of dissociation and can be compatible with living well.
```

### Paper 5/44 — `P-07AFB5B393`
- **paper_id:** `P-07AFB5B393`
- **Title:** ‘Who am I talking to now’?: Scaling identity in dissociative identity disorder
- **Authors:** Parish, Ayden (2026) · **Venue:** Language in Society
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Nine people in the United States show how selves are marked as separate speakers in conversation. Speakers move between multiplicity and singularity depending on the scale of the interaction.
```

### Paper 6/44 — `P-D9688E4115`
- **paper_id:** `P-D9688E4115`
- **Title:** Explanatory hypotheses of the ecology of new clinical presentations of Dissociative Identity Disorders in youth
- **Authors:** Gauld, Christophe (2022) · **Venue:** Frontiers in Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Offers eight explanations, from iatrogenic effects to transient illness. It concludes that young patients in real distress are reinterpreting medical discourse through popular culture.
```

### Paper 7/44 — `P-CB13093FB3`
- **paper_id:** `P-CB13093FB3`
- **Title:** Dissociative Identity Disorder, Ambivalence, and Responsibility
- **Authors:** Maiese, Michelle L. (2016) · **Venue:** European Journal of Philosophy
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that the subject is a single person with delusions of disownership caused by extreme ambivalence. Autonomous agency is eroded but not lost, so she is weakly responsible for wrongful acts.
```

### Paper 8/44 — `P-33AAAA68C0`
- **paper_id:** `P-33AAAA68C0`
- **Title:** Variations in identity alteration—a qualitative study of experiences of psychiatric patients with dissociative identity disorder
- **Authors:** Krüger, Christa (2016) · **Venue:** Routledge (book chapter)
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that the older model of distinct personality states does not fit everyone, as DSM-5's inclusion of possession experiences recognises. Only part of the abstract was read, so detailed results are not reported.
```

### Paper 9/44 — `P-C4A3FB70C8`
- **paper_id:** `P-C4A3FB70C8`
- **Title:** ‘And we are a human being’: Coproduced reflections on person-centred psychotherapy in plural and dissociative identity
- **Authors:** Blunden, Nicola (2021) · **Venue:** Psychotherapy and Politics International
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Challenges the medical story of moving from fragmentation to integration. It proposes 'plural identity' as a way of being human, with therapy that values every part.
```

### Paper 10/44 — `P-87BF9A2947`
- **paper_id:** `P-87BF9A2947`
- **Title:** Identity, control and responsibility: The case of Dissociative Identity Disorder
- **Authors:** Kennett, Jeanette (2002) · **Venue:** Philosophical Psychology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Rejects the view of Sinnott-Armstrong and Behnke that people with the disorder should be presumed responsible. It holds that a person with DID is one person with a grave mental disorder who cannot meet the ordinary conditions of responsibility.
```

### Paper 11/44 — `P-44B3007288`
- **paper_id:** `P-44B3007288`
- **Title:** Dissociative identity disorder: validity and use in the criminal justice system
- **Authors:** Paris, Joel (2019) · **Venue:** BJPsych Advances
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Says the disorder has doubtful validity and is easily malingered, yet is listed in standard manuals. Accepting it as valid would have problematic forensic consequences.
```

### Paper 12/44 — `P-7222504C1F`
- **paper_id:** `P-7222504C1F`
- **Title:** Fragmented Selves in Late Modernity: Making Sociological Sense of Multiple Personalities
- **Authors:** Scott, Sara (1999) · **Venue:** The Sociological Review
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that sociology must look beyond the production of the diagnosis to the lives of the people who take it up. A fragmented self is read as active engagement with silenced experience of abuse, with questions about autonomy for the mostly female diagnosed.
```

### Paper 13/44 — `P-C408FD98F2`
- **paper_id:** `P-C408FD98F2`
- **Title:** Psychopharmacological treatment in dissociative identity disorder (DID)
- **Authors:** Pinilla, R. (2021) · **Venue:** European Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): States that there is no standard drug treatment. It describes one patient who stabilised on desvenlafaxine and haloperidol, which cannot establish efficacy.
```

### Paper 14/44 — `P-6F68290514`
- **paper_id:** `P-6F68290514`
- **Title:** The Molecular Genetics of Dissociative Symptomatology: A Transdiagnostic Literature Review
- **Authors:** Rajkumar, Ravi Philip (2022) · **Venue:** Genes
- **Relevance (Agent 2.5):** `comorbidity_interface` (66.0/100 — Multi-disorder / transdiagnostic framing including target)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Reports inconsistent links with genes for serotonin, dopamine, peptide and cortisol systems, especially after childhood trauma. Weak power and loose definitions limit the findings.
```

### Paper 15/44 — `P-E0969CE33B`
- **paper_id:** `P-E0969CE33B`
- **Title:** Separating Fact from Fiction: An Empirical Examination of Six Myths About Dissociative Identity Disorder
- **Authors:** Brand BL, Sar V, Stavropoulos P, Krüger C et al. (2016) · **Venue:** Harvard review of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `philosophical_conceptual` | **Citations:** 48 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractDissociative identity disorder (DID) is a complex, posttraumatic, developmental disorder for which we now, after four decades of research, have an authoritative research base, but a number of misconceptualizations and myths about the disorder remain, compromising both patient care and research. This article examines the empirical literature pertaining to recurrently expressed beliefs regarding DID: (1) belief that DID is a fad, (2) belief that DID is primarily diagnosed in North America by DID experts who overdiagnose the disorder, (3) belief that DID is rare, (4) belief that DID is an iatrogenic, rather than trauma-based, disorder, (5) belief that DID is the same entity as borderline personality disorder, and (6) belief that DID treatment is harmful to patients. The absence of research to substantiate these beliefs, as well as the existence of a body of research that refutes them, confirms their mythical status. Clinicians who accept these myths as facts are unlikely to carefully assess for dissociation. Accurate diagnoses are critical for appropriate treatment planning. If DID is not targeted in treatment, it does not appear to resolve. The myths we have highlighted may also impede research about DID. The cost of ignorance about DID is high not only for individual patients but for the whole support system in which they reside. Empirically derived knowledge about DID has replaced outdated myths. Vigorous dissemination of the knowledge base about this complex disorder is warranted.

MYTH 1: DID IS A FAD:
Some authors opine that DID is a “fad that has died.”50–52 A “fad” is widely understood to describe “something (such as an interest or fashion) that is very popular for a short time.”53 As we noted above, DID cases have been described in the literature for hundreds of years. Since the 1980 publication of DSM-III,30 DID has been described, accepted, and included in four different editions of the DSM. Formal recognition as a disorder for over three decades contradicts the notion of DID as a fad.To determine whether research about DID has declined (which would possibly support the suggestion that the diagnosis is a dying fad), we searched PsycInfo and MEDLINE using the terms “multiple personality disorder” or “dissociative identity disorder” in the title for the period 2000–14. Our search yielded 1339 hits for the 15-year period. This high number of publications speaks to the level of professional interest that DID continues to attract.Recent reviews attest that a solid and growing evidence base for DID exists across a range of research areas:DID patients can be reliably and validly diagnosed with structured and semistructured interviews, including the Structured Clinical Interview for Dissociative Disorders–Revised (SCID-D-R)54 and Dissociative Disorders Interview Schedule (DDIS)55,56 (reviewed in Dorahy et al. [2014]).14 DID can also be diagnosed in clinical settings, where structured interviews may not be available or practical to use.57DID patients are consistently identified in outpatient, inpatient, and community samples around the world.12,37–45DID patients can be differentiated from other psychiatric patients, healthy controls, and DID simulators in neurophysiological and psychological research.58–63DID patients usually benefit from psychotherapy that addresses trauma and dissociation in accordance with expert consensus guidelines.64–66An expanding body of research examines the neurobiology, phenomenology, prevalence, assessment, personality structure, cognitive patterns, and treatment of DID. This research provides evidence of DID’s content, criterion, and construct validity.14,55 The claim that DID is a “fad that has died” is not supported by an examination of the body of research about this disorder.

MYTH 2: DID IS PRIMARILY DIAGNOSED IN NORTH AMERICA BY DID EXPERTS WHO OVERDIAGNOSE THE DISORDER:
Some authors contend that DID is primarily a North American phenomenon, that it is diagnosed almost entirely by DID experts, and that it is overdiagnosed.50,67–69 Paris50(p 1076) opines that “most clinical and research reports about this clinical picture [i.e., DID] have come from a small number of cente
```

### Paper 16/44 — `P-489492B8C8`
- **paper_id:** `P-489492B8C8`
- **Title:** Fighting the Whole System: Dissociative Identity Disorder, Labeling Theory, and Iatrogenic Doubting
- **Authors:** Floris J, McPherson S (2015) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `sociology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This research examines how individuals diagnosed with dissociative identity disorder construe their experiences of being labeled with a contested diagnosis. Semistructured interviews were conducted in the United Kingdom with 5 women and 2 men diagnosed with dissociative identity disorder. A framework analysis was conducted. The analysis identified 2 overarching themes: diagnosis cross-examined and navigating care systems. The diagnosis appeared to be continually assessed by participants for its fit with symptoms, and the doubt among professionals seemed to be unhelpfully reflected in participants' attempts to understand and come to terms with their experiences. The findings are considered in light of labeling theory, the iatrogenic effects of professional doubt, and current debates concerning the reliability and validity of psychiatric diagnostic systems that have been reinvigorated by the publication of the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition.
```

### Paper 17/44 — `P-D8FB0E2A28`
- **paper_id:** `P-D8FB0E2A28`
- **Title:** Inter-identity amnesia and memory transfer in dissociative identity disorder: A systematic review with a meta-analysis
- **Authors:** Beker JC, Dorahy MJ, Moir J, Cording J (2024) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Individuals with dissociative identity disorder (DID) often report an inability to retrieve memories associated with other identities, termed inter-identity amnesia (IIA). Research investigating IIA has amassed, and interest surrounds whether objective deficits in retrieval mechanisms necessarily underlie the experience of IIA. This study conducted a systematic literature review with meta-analyses to examine current findings on IIA in DID. In particular, we explored whether DID patients' clinical reports of retrieval failure across identities were substantiated by controlled measures of memory. Nineteen empirical and four case studies informed the systematic review. The meta-analyses comprised twelve of the included studies. The systematic review findings suggested a degree of inter-identity memory transfer, a conclusion which was supported by two of the four meta-analyses. The remaining two meta-analyses evidenced patterns closer to IIA. Closer examination drew attention to methodological considerations that may limit definitive conclusions drawn from present studies. These include substantial heterogeneity between participants' scores which is masked by group statistics, a small and homogenous cumulative sample, limited research teams, and minimal domains of memory assessed. The paper urges a nuanced understanding of the phenomenon of IIA in light of current findings.
```

### Paper 18/44 — `P-BF04252D53`
- **paper_id:** `P-BF04252D53`
- **Title:** Prevalence of dissociative disorders among women in the general population
- **Authors:** Sar V, Akyüz G, Doğan O (2007) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 119 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study sought to determine the prevalence of dissociative disorders among women in the general population, as assessed in a representative sample of a city in central Turkey. The Dissociative Disorders Interview Schedule (DDIS), the Borderline Personality Disorder section of the Structured Clinical Interview for DSM-III-R Personality Disorders (SCID-II), and the PTSD-Module of the Structured Clinical Interview for DSM-III-R (SCID) were administered to 628 women in 500 homes. The mean age of participants was 34.8 (S.D.=11.5, range: 18-65); 18.3% of participants (n=115) had a lifetime diagnosis of a dissociative disorder. Dissociative disorder not otherwise specified (DDNOS) was the most prevalent diagnosis (8.3%); 1.1% of the population was diagnosed as having dissociative identity disorder (DID). Participants with a dissociative disorder had borderline personality disorder, somatization disorder, major depression, PTSD, and history of suicide attempt more frequently than did participants without a dissociative disorder. Childhood sexual abuse, physical neglect, and emotional abuse were significant predictors of a dissociative disorder diagnosis. Only 28.7% of the dissociative participants had received psychiatric treatment previously. Because dissociative disorders are trauma-related, significant part of the adult clinical consequences of childhood trauma remains obscure in the minds of mental health professionals and of the overall community. Revisions in diagnostic criteria of dissociative disorders in the DSM-IV are recommended.
```

### Paper 19/44 — `P-06D1094B14`
- **paper_id:** `P-06D1094B14`
- **Title:** Inner worlds in dissociative identity disorder: An interpretative phenomenological analysis of spatial, relational and agentic organisation
- **Authors:** Ergun AF, Yanık M (2026) · **Venue:** Psychology and psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives This study examined how adults diagnosed with Dissociative Identity Disorder (DID) experience and make sense of "inner worlds": recurrent, internally experienced spatial settings associated with dissociative parts, events and relationships. Design A qualitative study was conducted using Interpretative Phenomenological Analysis (IPA). Methods Five adults who reported pre-existing DID diagnoses made by adult psychiatry specialists participated in in-depth semi-structured interviews. Interviews examined the sensory, embodied, spatial, temporal, relational and agentic qualities of inner-world experience. Transcripts were analysed idiographically before patterns of convergence and divergence were examined across cases. Results Four superordinate themes were generated: (1) inner worlds as lived, multisensory and embodied environments; (2) architectures of containment and passage; (3) awareness without authorship, distributed agency and internal governance; and (4) the internal community, comprising roles, relations and forms of selfhood. Across themes, places, boundaries and relationships regulated containment, access, communication and possibilities for action. Participants could be aware of internal events without experiencing themselves as able to initiate, stop or alter them. Conclusions Inner worlds were experienced as embodied, spatially and relationally organised environments rather than as uniformly voluntary constructions. The separation of awareness from authorship identifies the distribution of perceived agency within one whole person as an important phenomenological dimension. Clinically, these experiences warrant collaborative and non-leading exploration; their comparative and diagnostic significance requires direct investigation rather than inference from vividness or reduced control alone.
```

### Paper 20/44 — `P-AE53F5A401`
- **paper_id:** `P-AE53F5A401`
- **Title:** Multiple identity enactments and multiple personality disorder: a sociocognitive perspective
- **Authors:** Spanos NP (1994) · **Venue:** Psychological bulletin
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `anthropology` | **Track:** `psychology_therapy` | **Design Hint:** `historical` | **Citations:** 71 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
People who enact multiple identities behave as if they possess 2 or more selves, each with its own characteristic moods, memories, and behavioral repertoire. Under different names, this phenomenon occurs in many cultures; in North American culture, it is frequently labeled multiple personality disorder (MPD). This article reviews experimental, cross-cultural, historical, and clinical findings concerning multiplicity and examines the implications of these findings for an understanding of MPD. Multiplicity is viewed from a sociocognitive perspective, and it is concluded that MPD, like other forms of multiplicity, is socially constructed. It is context bounded, goal-directed, social behavior geared to the expectations of significant others, and its characteristics have changed over time to meet changing expectations.
```

### Paper 21/44 — `P-F427C98811`
- **paper_id:** `P-F427C98811`
- **Title:** Dissociative identity state-dependent working memory in dissociative identity disorder: a controlled functional magnetic resonance imaging study
- **Authors:** Vissia EM, Lawrence AJ, Chalavi S, Giesen ME et al. (2022) · **Venue:** BJPsych open
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Memory function is at the core of the psychopathology of dissociative identity disorder (DID), but little is known about its psychobiological correlates. Aims This study aims to investigate whether memory function in DID differs between dissociative identity states. Method Behavioural data and neural activation patterns were assessed in 92 sessions during an n-back working memory task. Participants were people with genuine diagnosed DID (n = 14), DID-simulating controls (n = 16) and a paired control group (post-traumatic stress disorder (n = 16), healthy controls (n = 16)). Both DID groups participated as authentic or simulated neutral and trauma-related identity states. Reaction times and errors of omission were analysed with repeated measures ANOVA. Working memory neural activation (main working memory and linear load) was investigated for effects of identity state, participant group and their interaction. Results Identity state-dependent behavioural performance and neural activation was found. DID simulators made fewer errors of omission than those with genuine DID. Regarding the prefrontal parietal network, main working memory in the left frontal pole and ventrolateral prefrontal cortex (Brodmann area 44) was activated in all three simulated neutral states, and in trauma-related identity states of DID simulators, but not those with genuine DID or post-traumatic stress disorder; for linear load, trauma-related identity states of those with genuine DID did not engage the parietal regions. Conclusions Behavioural performance and neural activation patterns related to working memory in DID are dependent on the dissociative identities involved. The narrowed consciousness of trauma-related identity states, with a proneness to re-experiencing traumatising events, may relate to poorer working memory functioning.
```

### Paper 22/44 — `P-4FB48763BE`
- **paper_id:** `P-4FB48763BE`
- **Title:** A Meta-Analysis of Hippocampal and Amygdala Volumes in Patients Diagnosed With Dissociative Identity Disorder
- **Authors:** Blihar D, Crisafio A, Delgado E, Buryak M et al. (2021) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dissociative Identity Disorder (DID), an illness characterized by multiple personality states, has long been a controversial diagnosis within the psychiatric community. Demonstrating a neuroanatomical basis for the disorder may help to resolve the controversy. Current literature on the neuroanatomy associated with DID has focused on the hippocampus and amygdala and are inconclusive. This meta-analysis pools the results from n = 3 studies to compare the mean size of these two structures between DID patients, non-DID patients, and healthy controls. Patients diagnosed with both DID & PTSD were found to have smaller hippocampi bilaterally ( p p .001), with a trend for a smaller right hippocampus ( p = .06). A comparison of the amygdala was not possible due to a lack of data. These findings suggest that a smaller hippocampus is seen in DID patients beyond what is seen for PTSD, provides neuroanatomical evidence for the memory impairment often seen in DID patients (i.e., amnesia experienced by the host and alters), and presents a potentially novel means to understand this disorder.
```

### Paper 23/44 — `P-20DAF96A87`
- **paper_id:** `P-20DAF96A87`
- **Title:** Effectiveness of phase-oriented treatment for trauma-related dissociative disorders: a systematic review
- **Authors:** Griffiths TA, Dimitrova LI, Linington M, Terhune DB et al. (2025) · **Venue:** European journal of psychotraumatology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: Dissociative disorders (DDs) are a group of mental health conditions characterised by disconnection from thoughts, feelings, memories, or sense of identity. It is believed that DDs, particularly dissociative identity disorder (DID) result from severe and chronic childhood trauma. Guidance from the International Society for the Study of Trauma & Dissociation (ISSTD) recommends trauma-informed phase-oriented treatment (PoT) to treat DDs. To date, there has been no systematic evaluation of treatment effectiveness of PoT in DDs. Objective: This review aimed to systematically assess published studies and evaluate the evidence and effectiveness of PoT for DDs relative to other treatments. Method: The search included four databases from 1980-2025 and reference lists of core papers. Studies were included if (1) participants have a primary diagnosis of DID or other specified dissociative disorder (OSDD), (2) it examined PoT and/or other treatments in these populations, and (3) it used at least one outcome measure pre- and post-treatment. Study quality was assessed using the Effective Public Health Practice Project (EPHPP) tool. Results: 6088 articles were screened and 19 articles met the inclusion criteria. All treatment types were associated with improvements in symptoms of dissociation, general mental health symptoms, psychopathology, and general functioning. When compared to one another, each treatment type has its strengths depending on the outcome of interest. Conclusions: This review demonstrates an emerging evidence base for using psychological interventions to treat DDs. High-powered controlled trials are needed to build upon these results to inform clinical practice.
```

### Paper 24/44 — `P-11D2A8FAE8`
- **paper_id:** `P-11D2A8FAE8`
- **Title:** The Double Face of miR-708: A Pan-Cancer Player with Dissociative Identity Disorder
- **Authors:** Carvalho de Oliveira J, Mathias C, Oliveira VC, Pezuk JA et al. (2022) · **Venue:** Genes
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Over the last decades, accumulating evidence has shown tumor-dependent profiles of miR-708, being either up- or downregulated, and thus, acting as a "Janus" regulator of oncogenic pathways. Herein, its functional duality was assessed through a thorough review of the literature and further validation in silico using The Cancer Genome Atlas (TCGA) and Gene Expression Omnibus (GEO) databases. In the literature, miR-708 was found with an oncogenic role in eight tumor types, while a suppressor tumor role was described in seven cancers. This double profile was also found in TCGA and GEO databases, with some tumor types having a high expression of miR-708 and others with low expression compared with non-tumor counterparts. The investigation of validated targets using miRBase, miRTarBase, and miRecords platforms, identified a total of 572 genes that appeared enriched for PI3K-Akt signaling, followed by cell cycle control, p53, Apellin and Hippo signaling, endocrine resistance, focal adhesion, and cell senescence regulations, which are all recognized contributors of tumoral phenotypes. Among these targets, a set of 15 genes shared by at least two platforms was identified, most of which have important roles in cancer cells that influence either tumor suppression or progression. In a clinical scenario, miR-708 has shown to be a good diagnostic and prognosis marker. However, its multitarget nature and opposing roles in diverse human tumors, aligned with insufficient experimental data and the lack of proper delivery strategies, hamper its potential as a sequence-directed therapeutic.
```

### Paper 25/44 — `P-B01269B5A8`
- **paper_id:** `P-B01269B5A8`
- **Title:** Advancing Research on and Treatment of Dissociative Identity Disorder With People With Lived Experience
- **Authors:** Robinson MA, Purcell JB, Ward L, Winternitz S et al. (2024) · **Venue:** American journal of psychotherapy
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `philosophy_epistemology` | **Design Hint:** `qualitative` | **Citations:** 3 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Dissociative identity disorder is a posttraumatic, psychobiological syndrome that develops over time during childhood. Despite empirical evidence supporting the validity of this diagnosis and its relation to trauma, the disorder remains a misunderstood and stigmatized condition. This article highlights expert consensus guidelines and current empirical research on the treatment of dissociative identity disorder. In addition, the authors describe the Lived Experience Advisory Panel (LEAP), which was designed to leverage the expertise of individuals with dissociative identity disorder to combat stigma and improve research, clinical programming, professional education, and public outreach related to the disorder. This article also describes how LEAP members have partnered with other researchers to create new knowledge through participatory action research in order to advance equitable service provision and effect positive change.

UNDERSTANDING THE DISORDER AND ITS TREATMENT:
Dissociative Identity DisorderA wealth of empirical evidence (e.g., epidemiological, experimental, case histories, and neurobiological) consistently supports the validity of the dissociative identity disorder diagnosis and its relation to trauma (3, 4). Historical misunderstanding about the disorder is rooted in a reluctance to acknowledge the prevalence of childhood abuse and its psychological impact—at both individual and societal levels (2, 5).Dissociative identity disorder is a posttraumatic, psychobiological syndrome that develops over time during childhood (6). As with other psychiatric conditions, dissociative identity disorder emerges from an interaction between one’s genetic profile (e.g., the innate capacity to dissociate) and environmental experience. Paradoxically, dissociative identity disorder is both a disorder and an effective adaptation to childhood maltreatment—helping a child to survive, learn, and grow into adulthood despite traumatic experiences and confounding attachment dilemmas (6).The core subjective experience of individuals with dissociative identity disorder is a loss of agency and ownership over trauma-related thoughts, emotions, actions, and body image (7). This experience manifests over time as a disruption in one’s sense of self-cohesion (7). People with the disorder experience shifts in their sense of agency—particularly when stressed or highly conflicted—such that they can feel as though they are observing an aspect of self, or another “self-state,” that is taking control of the “wheel” and driving (R. Oxnam, personal communication, February 2016).Developmentally, children who possess high capacity to dissociate may cope with ongoing trauma by generating multiple “not-me” self-states. This dissociative process is theorized to occur through pseudo-externalized displacement and personification (8). Each self-state serves to distance a child from painful, and often frightening, life experiences and highly conflicted feelings. For example, for young children being abused by a caregiver, it may be too overwhelming to feel such fear (e.g., “That’s not me, that is someone else”), too dangerous to feel such anger toward the caregiver, and too overwhelming to know what is happening to their body. This coping mechanism allows the child to maintain attachment to their abusive caregiver by compartmentalizing awareness of conflict (8, 9). As a predominant mode of coping during long-standing maltreatment, the dissociative defense continues to operate into adulthood, even after the original traumatic circumstances have ended.People with dissociative identity disorder also experience amnesia and detachment from their sense of self and surroundings (i.e., depersonalization, derealization) (7). In addition, despite having intact reality testing (in contrast to those with psychosis), people with dissociative identity disorder are often painfully puzzled by their symptoms (10). Furthermore, individuals with the disorder universally experience co-occurring symptoms of posttraumatic stress disorder (PTSD) and often experience depression, anxiety, disordered eating, problematic substance use, suicidal ideation, self-harm, and shame (7
```

### Paper 26/44 — `P-97269C6EC9`
- **paper_id:** `P-97269C6EC9`
- **Title:** Comparison of brazilian spiritist mediumship and dissociative identity disorder
- **Authors:** Moreira-Almeida A, Neto FL, Cardeña E (2008) · **Venue:** The Journal of nervous and mental disease
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
We studied the similarities and differences between Brazilian Spiritistic mediums and North American dissociative identity disorder (DID) patients. Twenty-four mediums selected among different Spiritistic organizations in São Paulo, Brazil, were interviewed using the Dissociative Disorder Interview Schedule, and their responses were compared with those of DID patients described in the literature. The results from Spiritistic mediums were similar to published data on DID patients only with respect to female prevalence and high frequency of Schneiderian first-rank symptoms. As compared with individuals with DID, the mediums differed in having better social adjustment, lower prevalence of mental disorders, lower use of mental health services, no use of antipsychotics, and lower prevalence of histories of physical or sexual childhood abuse, sleepwalking, secondary features of DID, and symptoms of borderline personality. Thus, mediumship differed from DID in having better mental health and social adjustment, and a different clinical profile.
```

### Paper 27/44 — `P-E07F7F0F3F`
- **paper_id:** `P-E07F7F0F3F`
- **Title:** Psychotherapy and pharmacotherapy for patients with dissociative identity disorder
- **Authors:** Gentile JP, Dillon KS, Gillig PM (2013) · **Venue:** Innovations in clinical neuroscience
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 19 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There is a wide variety of what have been called "dissociative disorders," including dissociative amnesia, dissociative fugue, depersonalization disorder, dissociative identity disorder, and forms of dissociative disorder not otherwise specified. Some of these diagnoses, particularly dissociative identity disorder, are controversial and have been questioned by many clinicians over the years. The disorders may be under-diagnosed or misdiagnosed, but many persons who have experienced trauma report "dissociative" symptoms. Prevalence of dissociative disorders is unknown, but current estimates are higher than previously thought. This paper reviews clinical, phenomenological, and epidemiological data regarding diagnosis in general, and illustrates possible treatment interventions for dissociative identity disorder, with a focus on psychotherapy interventions and a review of current psychopharmacology recommendations as part of a comprehensive multidisciplinary treatment plan.
```

### Paper 28/44 — `P-D4858D960D`
- **paper_id:** `P-D4858D960D`
- **Title:** Women With Dissociative Identity Disorder Who Experience Intimate Partner Violence
- **Authors:** Snyder BL (2018) · **Venue:** Journal of psychosocial nursing and mental health services
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `public_health` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Women with dissociative identity disorder (DID) are significantly more likely than other women to experience intimate partner violence (IPV). The purpose of this qualitative investigation was to explicate the experiences of women with DID who experience IPV and describe how they cope. Grounded theory was used to conduct this investigation. Purposive sampling was used to recruit participants (N = 5) for face-to-face, semi-structured interviews. Verbatim transcripts were coded and categorized, and reflective memos were developed to explicate substantive categories. Women with DID used coping strategies that were consistent with their diagnoses, such as switching and dissociating. These coping mechanisms reflect past self-preservation strategies that were developed in association with severe childhood maltreatment. Women with DID who experienced IPV sought to mitigate and safeguard themselves from danger using strategies they developed as maltreated children. Nurses can use these findings to better recognize and understand the motivations and behaviors of women with DID who experience IPV. [Journal of Psychosocial Nursing and Mental Health Services, 56(5), 26-32.].
```

### Paper 29/44 — `P-36E17850D2`
- **paper_id:** `P-36E17850D2`
- **Title:** Self-Diagnosed Cases of Dissociative Identity Disorder on Social Media: Conceptualization, Assessment, and Treatment
- **Authors:** Salter M, Brand BL, Robinson M, Loewenstein R et al. (2025) · **Venue:** Harvard review of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Abstract Recent global popularity of social media content about dissociative identity disorder (DID) has coincided with increased self-diagnosis among children and young people who have formed large online communities and presented in clinical settings seeking to affirm their self-diagnoses. We situate this phenomenon within a broader trend toward self-diagnosis due to the widespread visibility and accessibility of mental health content on social media. Social media propelled self-diagnosis raises particular questions for the study and treatment of DID due to long-standing debates over whether the condition is traumagenic, sociogenic, or iatrogenic. This paper draws from the current state of knowledge about psychiatric self-diagnosis, the influence of social media on youth mental health, and the authors' clinical experience to present preliminary conceptualizations of DID self-diagnosis and its significance for clinical practice. Established etiological models for DID acknowledge the role of sociocultural and contextual factors in shaping and reinforcing the elaboration of DID self-states. We hypothesize that multiple forms of online sociality and interaction encourage such elaborations. Social media content regarding DID, however, is routinely unreliable and low quality, often mischaracterizing the condition's symptoms and minimizing associated suffering and disability. This paper considers the likelihood that the self-diagnosing DID cohort includes genuine, genuine but exaggerated, imitative, and malingering cases, and underscores the importance of careful and personalized assessment and diagnosis.
```

### Paper 30/44 — `P-5B9BD159D0`
- **paper_id:** `P-5B9BD159D0`
- **Title:** Comparing Social Stigma of Dissociative Identity Disorder, Schizophrenia, and Depressive Disorders
- **Authors:** Reisinger BAA, Gleaves DH (2023) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `social_cultural_historical` | **Design Hint:** `rct` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of the current study was to explore how the social stigmatization of dissociative identity disorder (DID) compared to that of schizophrenia and depressive disorders. Using a between-subjects experimental design, a total of 139 participants (126 usable data [39 men, 84 women, 3 other]) from the general population were randomly assigned to either a DID, schizophrenia, or depressive disorders experimental condition and responded to an adapted version of the Prejudice Toward People With Mental Illness (PPMI) Scale. Results suggested that, overall, depressive disorders were stigmatized against the least, schizophrenia was stigmatized against the most, and DID was intermediate, with its PPMI score being closer to schizophrenia than that of depressive disorders. We also found the same pattern for most of the subscales of the PPMI. At least relative to other well-known disorders, there is negative stigma associated with having DID.
```

### Paper 31/44 — `P-3FA0912205`
- **paper_id:** `P-3FA0912205`
- **Title:** A Systematic Review and Narrative Analysis of the Evidence for Individual Psychodynamically Informed Psychotherapy in the Treatment of Dissociative Identity Disorder in Adults
- **Authors:** Yeates S, Korner A, McLean L (2024) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dissociative Identity Disorder (DID) is a highly disabling diagnosis, characterized by the presence of two or more personality states which impacts global functioning, with a substantial risk of suicide. The International Society for the Study of Trauma and Dissociation (ISSTD) published guidelines for treating DID in 2011 that noted individual Psychodynamically Informed Psychotherapy (PDIP) was a cornerstone of treatment. This paper systematically reviews the evidence base for PDIP in the treatment of adults with DID according to the 2009 Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) guidelines. Thirty-five articles were located and reviewed: seven prospective longitudinal publications, 13 case series and 15 case studies. Results suggested that PDIP has been widely deployed in DID to reported good effect with a range of treatment protocols and using multiple theoretical models. Despite the positive findings observed, the evidence base remains at the level of observational-descriptive design. Creative approaches in recent years have been developed, which add empirical weight to the use of PDIP as an effective treatment. The elevation to observational-analytic designs in the Evidence-Based Medicine hierarchy has yet to take place. Bearing in mind the challenges of research in PDIP, suggestions are offered for how the evidence base might develop.
```

### Paper 32/44 — `P-56356E727C`
- **paper_id:** `P-56356E727C`
- **Title:** How do Patients Diagnosed with Dissociative Identity Disorder Experience Conflict? A Qualitative Study
- **Authors:** Marais L, Bezuidenhout M, Krüger C (2023) · **Venue:** Journal of trauma & dissociation : the official journal of the International Society for the Study of Dissociation (ISSD)
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 4 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The role and nature of conflict in the development and manifestation of dissociative identity disorder (DID) remains underexplored beyond theoretical deduction. In this qualitative instrumental case study, we explored the subjective experience and nature of conflict in a group of adult psychiatric patients diagnosed with DID. We purposively selected typed transcriptions of 28 previously recorded in-depth individual interviews with 15 patients, their audio recordings and associated field notes. The data were thematically analyzed and constant comparison was applied. Two main themes emerged from the transcriptions, namely, participants' experiences of having one or more incompatible and conflicting worldviews about their DID, and the type and nature of conflict that arises between dissociative identities, i.e., conflict of information in awareness, conflicting actions or behaviors, conflicting emotions, conflicting goals, conflicting values, and a battle of wills. Patients with DID have contextually and culturally variable comprehension of the origin of their DID. Conflict between dissociative identities was pervasive, multifaceted, and exacerbated by a lack of awareness between identities. The study provides insight into the complexities of conflict between dissociative identities, as well as highlights the role of inter-identity awareness in conflict.
```

### Paper 33/44 — `P-5421F9F6DB`
- **paper_id:** `P-5421F9F6DB`
- **Title:** The clinical phenomenology of multiple personality disorder: review of 100 recent cases
- **Authors:** Putnam FW, Guroff JJ, Silberman EK, Barban L et al. (1986) · **Venue:** The Journal of clinical psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `phenomenology` | **Track:** `psychology_therapy` | **Design Hint:** `historical` | **Citations:** 209 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The clinical syndrome of multiple personality disorder (MPD) is an unusual dissociative condition that has been poorly characterized. In an attempt to better delineate the clinical phenomenology of MPD, 100 recent cases were collected on a 386-item questionnaire completed by clinicians involved in the treatment of MPD patients. This study documents the existence of a clinical syndrome characterized by a core of depressive and dissociative symptoms and a childhood history of significant trauma, primarily child abuse.
```

### Paper 34/44 — `P-CFF716D87C`
- **paper_id:** `P-CFF716D87C`
- **Title:** The validity of DSM-IV dissociative disorders categories in south-west Uganda
- **Authors:** Van Duijl M, Cardeña E, De Jong JT (2005) · **Venue:** Transcultural psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 34 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There is little systematic research on the cross-cultural validity of the dissociative disorders, especially in non-western countries. This study evaluates the fit of the DSM-IV classification and concepts of these disorders with local concepts, experiences and local presentations in south-west Uganda. We conducted focus group discussions with medical students, traditional healers, religious leaders, counselors, community members and other health workers (n=48). They were supplemented by key informant interviews with religious people, traditional healers and leaders (n=11). The responses were subjected to thematic analysis. Dissociative amnesia and depersonalization were generally recognized and seen as the result of traumatic experiences and were useful categories in Uganda. However, dissociative fugue did not match local concepts and was confused with spirit possession and other conditions such as alcoholic fugues and dementia. The description of dissociative identity disorder was always interpreted as a possession trance disorder by the local healers. We found only partial support for the validity of the DSM-IV classification of dissociative disorders in Uganda.
```

### Paper 35/44 — `P-C3EBA13177`
- **paper_id:** `P-C3EBA13177`
- **Title:** Inter-identity autobiographical amnesia in patients with dissociative identity disorder
- **Authors:** Huntjens RJ, Verschuere B, McNally RJ (2012) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 31 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background A major symptom of Dissociative Identity Disorder (DID; formerly Multiple Personality Disorder) is dissociative amnesia, the inability to recall important personal information. Only two case studies have directly addressed autobiographical memory in DID. Both provided evidence suggestive of dissociative amnesia. The aim of the current study was to objectively assess transfer of autobiographical information between identities in a larger sample of DID patients. Methods Using a concealed information task, we assessed recognition of autobiographical details in an amnesic identity. Eleven DID patients, 27 normal controls, and 23 controls simulating DID participated. Controls and simulators were matched to patients on age, education level, and type of autobiographical memory tested. Findings Although patients subjectively reported amnesia for the autobiographical details included in the task, the results indicated transfer of information between identities. Conclusion The results call for a revision of the DID definition. The amnesia criterion should be modified to emphasize its subjective nature.
```

### Paper 36/44 — `P-565BEC9C0B`
- **paper_id:** `P-565BEC9C0B`
- **Title:** Structural and functional brain alterations in psychiatric patients with dissociative experiences: A systematic review of magnetic resonance imaging studies
- **Authors:** Lotfinia S, Soorgi Z, Mertens Y, Daniels J (2020) · **Venue:** Journal of psychiatric research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction There is currently no general agreement on how to best conceptualize dissociative symptoms and whether they share similar neural underpinnings across dissociative disorders. Neuroimaging data could help elucidate these questions. Objectives The objective of this review is to summarize empirical evidence for neural aberrations observed in patients suffering from dissociative symptoms. Methods A systematic literature review was conducted including patient cohorts diagnosed with primary dissociative disorders, post-traumatic stress disorder (PTSD), or borderline personality disorder. Results Results from MRI studies reporting structural (gray matter and white matter) and functional (during resting-state and task-related activation) brain aberrations were extracted and integrated. In total, 33 articles were included of which 10 pertained to voxel-based morphology, 2 to diffusion tensor imaging, 10 to resting-state fMRI, and 11 to task-related fMRI. Overall findings indicated aberrations spread across diverse brain regions, especially in the temporal and frontal cortices. Patients with dissociative identity disorder and with dissociative PTSD showed more overlap in brain activation than each group showed with depersonalization/derealization disorder. Conclusion In conjunction, the results indicate that dissociative processing cannot be localized to a few distinctive brain regions but rather corresponds to differential neural signatures depending on the symptom constellation.
```

### Paper 37/44 — `P-5BB2E319C0`
- **paper_id:** `P-5BB2E319C0`
- **Title:** Adolescent multiple personality disorder: a preliminary study of eleven cases
- **Authors:** Dell PF, Eisenhower JW (1990) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 40 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The diagnostic features and treatment histories of 11 adolescents with multiple personality disorder (MPD) are presented. Clinical evaluation revealed that the majority of these adolescents manifested extremely variable school performance, disruptive behavior, trances, amnesias, mood swings, sharp changes in personality, apparent lying, voices heard in the head, and depression. All had a history of childhood trauma: Sexual abuse (73%), physical abuse (73%), and emotional abuse (82%). Seventy-three percent had a parent with a diagnosable dissociative disorder; 36% of the mothers had MPD. These adolescents had a mean number of 24.1 alter personalities and appear to have become multiple at a mean age of 3 years, 1 month. All patients had angry protector alters, depressed alters, scared alters, and child alters. Fifty-four percent of these cases have integrated during treatment or are progressing toward integration. The remaining cases dropped out of therapy.
```

### Paper 38/44 — `P-6DC4CE48F8`
- **paper_id:** `P-6DC4CE48F8`
- **Title:** Experiences of living with a controversial diagnosis : a qualitative study of dissociative identity disorder
- **Authors:** Floris JC (2012) · **Venue:** Scholarly source
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Rationale: Research into patient's lived experiences of diagnosis is an important and emerging area of research. There are no studies on the diagnosis of Dissociative Identity Disorder in this regard which represents a significant gap in the research. This research examines how individuals diagnosed with Dissociative Identity Disorder (DID) construe their experiences of being given what remains to be, a controversial diagnosis. Method: A qualitative approach was adopted for this study. Semi-structured interviews were conducted with five women and two men diagnosed with DID. A Framework Analysis of the data was conducted. Findings: Analysis identified two overarching themes: ~Diagnosis cross-examined~ and ~Navigating care systems~. These were comprised of further themes which reflected the positive and negative aspects of living with the diagnosis, as well as the challenges encountered before, during and after diagnosis whilst seeking help for their distress. Discussion: The findings indicated that individuals diagnosed with DID had similar experiences of being stigmatised and issues accessing care, to the experiences reported by research into other contentious diagnoses. Furthermore, participants diagnosed ... (continues)
```

### Paper 39/44 — `P-B2C9315681`
- **paper_id:** `P-B2C9315681`
- **Title:** The treatment of dissociative identity disorder in an eating disorder residential treatment setting
- **Authors:** Brewerton TD, Perlman MM, Gavidia I, Suro G (2024) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Child maltreatment, dissociation and dissociative disorders have been noted in relationship to eating disorders (EDs) for decades, and their co-occurrence generally is associated with greater morbidity, self-harm and mortality. The concomitant presentation of dissociative identity disorder (DID) with an ED (ED + DID) is especially challenging, and there is limited information on approaches to and the effects of integrated treatment for this serious comorbidity, especially in higher levels of care. There are also limited treatment resources for such patients, since they are often turned away from specialty units due to lack of expertise with or bias toward one or the other disorder. Method We report our experience with a case series of 18 patients with DSM-5 defined ED + DID (mean age (SD) = 32.6 (11.8) years) admitted to residential treatment (RT) and assessed using validated measures for symptoms of ED, major depression (MD), PTSD, state-trait anxiety, quality of life (QOL), age of ED onset, and family involvement during treatment. All patients received integrated, multimodal, trauma-focused approaches including those based on DID practice guidelines, principles of cognitive processing therapy (CPT), and other evidence-based approaches. Fifteen of 18 patients also completed discharge reassessments, which were compared to admission values using paired t-tests. Results Following integrated, trauma-focused RT, patients with ED + DID demonstrated statistically significant improvements in all measures, with medium (anxiety) to high (ED, PTSD, MD, QOL) effect sizes. Discussion These results provide positive proof of concept that patients with ED + DID can be effectively treated in a specialty, trauma-focused ED program at higher levels of care. Public significance EDs and dissociative identity disorder (DID) are related conditions, but little is known about treating patients with both conditions. We describe the clinical features and integrated treatment of 18 such patients, 15 of whom completed discharge assessments. Significant clinical improvements were found in multiple domains (ED, PTSD, mood, anxiety, quality of life), which demonstrate positive proof of concept that ED + DID can be effectively treated in a specialty, trauma-focused ED program.
```

### Paper 40/44 — `P-505964DC0E`
- **paper_id:** `P-505964DC0E`
- **Title:** STRESS AND TRAUMA: Psychotherapy and Pharmacotherapy for Depersonalization/Derealization Disorder
- **Authors:** Gentile JP, Snyder M, Marie Gillig P (2014) · **Venue:** Innovations in clinical neuroscience
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (depersonalization/derealization disorder) with secondary mention)
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Depersonalization/derealization disorder is characterized by depersonalization often co-occurring with derealization in the absence of significant psychosis, memory, or identity disturbance. Depersonalization/derealization is categorized as one of the dissociative disorders, which also includes dissociative amnesia, dissociative fugue, dissociative identity disorder, and forms of dissociative disorder not otherwise specified. Although these disorders may be under-diagnosed or misdiagnosed, many persons with psychiatric illness who have experienced trauma report symptoms consistent with dissociative disorders. There are limited scientific data on prevalence of depersonalization/derealization disorder specifically. This paper reviews clinical, phenomenological and epidemiological information regarding diagnosis and treatment of dissociative disorders in general, and illustrates common presenting histories of persons with derealization/depersonalization disorder utilizing composite cases. The clinical vignettes focus on recommended psychotherapy and pharmacotherapy interventions as part of a comprehensive multidisciplinary treatment plan for these individuals.
```

### Paper 41/44 — `P-5CF3298DD6`
- **paper_id:** `P-5CF3298DD6`
- **Title:** Inter-identity amnesia for neutral episodic self-referential and autobiographical memory in Dissociative Identity Disorder: An assessment of recall and recognition
- **Authors:** Marsh RJ, Dorahy MJ, Butler C, Middleton W et al. (2021) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Amnesia is a core diagnostic criterion for Dissociative Identity Disorder (DID), however previous research has indicated memory transfer. As DID has been conceptualised as being a disorder of distinct identities, in this experiment, behavioral tasks were used to assess the nature of amnesia for episodic 1) self-referential and 2) autobiographical memories across identities. Nineteen DID participants, 16 DID simulators, 21 partial information, and 20 full information comparison participants from the general population were recruited. In the first study, participants were presented with two vignettes (DID and simulator participants received one in each of two identities) and asked to imagine themselves in the situations outlined. The second study used a similar methodology but with tasks assessing autobiographical experience. Subjectively, all DID participants reported amnesia for events that occurred in the other identity. On free recall and recognition tasks they presented a memory profile of amnesia similar to simulators instructed to feign amnesia and partial information comparisons. Yet, on tests of recognition, DID participants recognized significantly more of the event that occurred in another identity than simulator and partial information comparisons. As such, results indicate that the DID performance profile was not accounted for by true or feigned amnesia, lending support to the idea that reported amnesia may be more of a perceived than actual memory impairment.
```

### Paper 42/44 — `P-CDD007F063`
- **paper_id:** `P-CDD007F063`
- **Title:** Treatment progress in 20 patients with multiple personality disorder
- **Authors:** Coons PM (1986) · **Venue:** The Journal of nervous and mental disease
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Attempts to follow the treatment progress of patients with multiple personality have been limited to a few single case studies and, in the only large series, to those most successfully treated. This study followed the treatment progress of 20 patients for a mean of 39 months after intake. The study included a detailed history, neurological examination, and psychological testing on each patient. At follow-up each patient was interviewed and a questionnaire was completed by his or her therapist to assess treatment response. Although nine patients achieved partial or full integration, complete integration was maintained by only five. During therapy the unintegrated patients experienced emotional trauma at approximately twice the rate as did the patients who eventually became integrated. Psychodynamic psychotherapy and hypnosis were the most widely prescribed therapies. The improvement in multiple personality appeared to proceed in a stepwise fashion from acceptance of the diagnosis to integration. The progress of therapy was hindered most commonly by the overuse of the mental mechanisms of repression and denial, the continued utilization of secrecy, which began during child abuse, and the production of numerous crises. The most common countertransferences included anger, exasperation, and emotional exhaustion. Although the psychotherapy of patients with multiple personality is tedious and time consuming, it can be eminently successful if the patient and therapist persevere.
```

### Paper 43/44 — `P-387C310D09`
- **paper_id:** `P-387C310D09`
- **Title:** Revisiting False-Positive and Imitated Dissociative Identity Disorder
- **Authors:** Pietkiewicz IJ, Bańbura-Nowak A, Tomalski R, Boon S (2021) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dissociative Identity (DID) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ICD-10 and DSM-5 do not provide clear diagnosing guidelines for DID, making it difficult to distinguish 'genuine' DID from imitated or false-positive cases. This study explores meaning which patients with false-positive or imitated DID attributed to their diagnosis. 85 people who reported elevated levels of dissociative symptoms in SDQ-20 participated in clinical assessment using the Trauma and Dissociation Symptoms Interview, followed by a psychiatric interview. The recordings of six women, whose earlier DID diagnosis was disconfirmed, were transcribed and subjected to interpretative phenomenological analysis. Five main themes were identified: (1) endorsement and identification with the diagnosis. (2) The notion of dissociative parts justifies identity confusion and conflicting ego-states. (3) Gaining knowledge about DID affects the clinical presentation. (4) Fragmented personality becomes an important discussion topic with others. (5) Ruling out DID leads to disappointment or anger. To avoid misdiagnoses, clinicians should receive more systematic training in the assessment of dissociative disorders, enabling them to better understand subtle differences in the quality of symptoms and how dissociative and non-dissociative patients report them. This would lead to a better understanding of how patients with and without a dissociative disorder report core dissociative symptoms. Some guidelines for a differential diagnosis are provided.
```

### Paper 44/44 — `P-B3402F5B46`
- **paper_id:** `P-B3402F5B46`
- **Title:** Dissociative phenomenology of dissociative identity disorder
- **Authors:** Dell PF (2002) · **Venue:** The Journal of nervous and mental disease
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dissociative Identity (DID))
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 29 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The goal of this study was to investigate the dissociative phenomenology of dissociative identity disorder (DID). The Multidimensional Inventory of Dissociation (MID) was administered to 34 patients with DID, 23 patients with dissociative disorder not otherwise specified (DDNOS), 52 patients with mixed psychiatric disorders, and 58 normal individuals. DID patients obtained significantly higher scores than the other three groups on 27 dissociation-related variables. DDNOS patients had significantly higher scores than normals and mixed psychiatric patients on 17 and 15 dissociation-related variables, respectively. The findings of the present study are virtually identical to a large body of replicated findings about the dissociative phenomenology of DID. This broad range of dissociation-related phenomena, which routinely occurs in individuals with DID, is largely absent from the DSM-IV-TR account of DID. Factor analysis of the 11 dimensions of dissociation that are measured by the MID extracted only one factor that accounted for 85% of the variance. It was concluded that dissociation is a unifactorial taxon or natural type that has different aspects or epiphenomena (i.e., amnesia, depersonalization, voices, trance, etc.).
```
