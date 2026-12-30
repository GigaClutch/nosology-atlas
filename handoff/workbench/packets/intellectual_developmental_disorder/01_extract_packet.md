# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`intellectual_developmental_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/intellectual_developmental_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 19 scouted landmarks) across 17 disciplines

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

# TARGET DIAGNOSIS: Intellectual Developmental Disorder (`intellectual_developmental_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `neurodevelopmental` | **Prevalence:** ~1.0% global population
- **DSM-5-TR:** F70–F79 | **ICD-11:** 6A00 | **HiTOP:** Neurodevelopmental
- **Summary:** Developmental deficits in intellectual and adaptive functioning; central to disability studies, inclusive social models, and diagnostic overshadowing critiques.
- **Total Corpus Surveyed:** 249 works | **Core Packet:** 44 works across 17 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 4, core_primary: 39
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Bioethics & Mental Health Law: 2, Clinical Psychology: 4, Cognitive Psychology & Science: 1, Critical Psychiatry: 1, Developmental Psychology: 4, Epidemiology: 3, Genetics & Genomics: 4, History of Psychiatry: 3, Lived Experience & Mad Studies: 2, Neuroscience: 3, Phenomenology: 2, Philosophy of Psychiatry: 2, Psychiatry & Clinical Medicine: 4, Psychopharmacology: 3, Public Health & Policy: 3, Sociology: 2

Write ONLY the valid JSON array to: `outputs/intellectual_developmental_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-73AAD24924`
- **paper_id:** `P-73AAD24924`
- **Title:** A meta‐analysis of the executive function components inhibition, shifting, and attention in intellectual disabilities
- **Authors:** Malin Spaniol, Henrik Danielsson (2021) · **Venue:** Journal of Intellectual Disability Research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 159 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Across 26 studies and 1,395 participants, people with intellectual disability scored lower than mental-age-matched controls (g = -0.34, 95% CI -0.53 to -0.16). Heterogeneity was large and mostly unexplained, and 69 different tests were used.
```

### Paper 2/44 — `P-D2F55A7D31`
- **paper_id:** `P-D2F55A7D31`
- **Title:** Psychological therapies for people with intellectual disabilities: A systematic review and meta-analysis
- **Authors:** Leen Vereenooghe, Peter E. Langdon (2013) · **Venue:** Research in Developmental Disabilities
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 290 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Fourteen trials gave a moderate overall between-group effect (g = .682), with smaller effects for group than for individual therapy. Without CBT studies the evidence for other therapies was insufficient, and the authors call for larger, better-reported trials.
```

### Paper 3/44 — `P-732A42A859`
- **paper_id:** `P-732A42A859`
- **Title:** Narrowed Lives: Meaning, Moral Value, and Profound Intellectual Disability
- **Authors:** Simo Vehmas, Reetta Mietola (2021) · **Venue:** Stockholm University Press
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 77 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Documents how care workers try to protect individuality and dignity amid scarce resources and misguided policy. Argues that these lives are narrowed mainly by practice and policy rather than by impairment alone.
```

### Paper 4/44 — `P-3DC1440B22`
- **paper_id:** `P-3DC1440B22`
- **Title:** How do people with intellectual disabilities construct their social identity? A review
- **Authors:** Sophini Logeswaran, Megan Hollett, Sonia Zala, Lisa Richardson et al. (2019) · **Venue:** Journal of Applied Research in Intellectual Disabilities
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 67 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A rapid review of whether people with intellectual disabilities apply the ascribed label to themselves and recognise it as socially devalued. Updates a 2005 review and draws implications for positive identity and stigma resistance.
```

### Paper 5/44 — `P-BE16F65DE4`
- **paper_id:** `P-BE16F65DE4`
- **Title:** Self-Determination: What can we Learn from Persons with Profound Intellectual and Multiple Disabilities?
- **Authors:** Synne Nese Skarsaune, Halvor Melbye Hanisch, Anita Gjermestad (2021) · **Venue:** Scandinavian Journal of Disability Research
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 102 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Uses ethnography informed by a phenomenology of embodiment to show how self-determination unfolds in lives marked by dependency and non-verbal being. Challenges definitions of self-determination that rest on independence.
```

### Paper 6/44 — `P-1E2E0A10A4`
- **paper_id:** `P-1E2E0A10A4`
- **Title:** Inventing the Feeble Mind: A History of Intellectual Disability in the United States
- **Authors:** James W. Trent (2016) · **Venue:** Oxford University Press (2nd edition; first published 1995)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 92 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Traces the category from idiocy and feeblemindedness to intellectual disability using institutional records, letters and photographs. Argues that economic vulnerability, more than claimed intellectual or social limitations, has shaped its meaning, services and policies.
```

### Paper 7/44 — `P-3042B872B5`
- **paper_id:** `P-3042B872B5`
- **Title:** The Confidential Inquiry into premature deaths of people with intellectual disabilities in the UK: a population-based study
- **Authors:** Pauline Heslop, Peter S Blair, Peter Fleming, Matthew Hoghton et al. (2013) · **Venue:** The Lancet
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 703 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviewed the deaths of people with intellectual disabilities registered in five areas of southwest England. The linked report gives median ages at death of 65 years for men and 63 for women, against 78 and 83 in the UK population, and identifies contributory factors in care.
```

### Paper 8/44 — `P-44E8ADC866`
- **paper_id:** `P-44E8ADC866`
- **Title:** Mental illness, challenging behaviour, and psychotropic drug prescribing in people with intellectual disability: UK population based cohort study
- **Authors:** Rory Sheehan, Angela A Hassiotis, Kate R Walters, David Osborn et al. (2015) · **Venue:** BMJ
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 488 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In 33,016 UK adults, 21% had a record of mental illness and 25% of challenging behaviour at entry, and 49% had a record of psychotropic prescribing. New antipsychotic prescribing was higher with challenging behaviour, including in people without recorded severe mental illness.
```

### Paper 9/44 — `P-DFCABB27E5`
- **paper_id:** `P-DFCABB27E5`
- **Title:** Intellectual disability: dendritic anomalies and emerging genetic perspectives
- **Authors:** Tam Quach, Harrison J. Stratton, Rajesh Khanna, Pappachan E. Kolattukudy et al. (2020) · **Venue:** Acta Neuropathologica
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 55 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviews dendrite and dendritic spine abnormalities in Down, Rett, DiGeorge and fragile X syndromes and links them mostly to genetic factors. Proposes CRMP3/DPYSL4 as a new candidate gene and possible therapeutic target.
```

### Paper 10/44 — `P-37AA214F8F`
- **paper_id:** `P-37AA214F8F`
- **Title:** Intellectual Disability: A Conceptual History, 1200-1900
- **Authors:** McDonagh, Patrick, Goodey, C. F., Stainton, Tim (2018) · **Venue:** Manchester University Press (Disability History series)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examines how precursor concepts such as idiocy were shaped by their social, cultural and intellectual settings. Presents the concept as changeable over time and as eventually giving rise to contemporary ideas.
```

### Paper 11/44 — `P-E3A6B6252A`
- **paper_id:** `P-E3A6B6252A`
- **Title:** Intellectual Disability
- **Authors:** Patrick McKearney, Tyler Zoanni (2023) · **Venue:** Open Encyclopedia of Anthropology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that intellectual disability is produced by differing social expectations of normal mental development and by responses to adults who do not meet them. Shows how ethnography can bring out the agency and self-understanding of people so categorised.
```

### Paper 12/44 — `P-A29AD4617E`
- **paper_id:** `P-A29AD4617E`
- **Title:** The Faces of Intellectual Disability: Philosophical Reflections
- **Authors:** Carlson, Licia (2009) · **Venue:** Indiana University Press
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reassesses philosophical treatments of intellectual disability alongside the history of the category and its institutions. Rejects comparisons with nonhuman animals and argues for confronting the fears and discomforts that shape moral thinking about intellectually disabled people.
```

### Paper 13/44 — `P-8E84AF3627`
- **paper_id:** `P-8E84AF3627`
- **Title:** The Social Construction of Intellectual Disability
- **Authors:** Rapley, Mark (2004) · **Venue:** Cambridge University Press
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Applies discursive psychology and conversation analysis to naturally occurring talk between people with the label and care staff. Argues that intellectual disability is an interactional product, both a professionally ascribed diagnosis and a contested social identity.
```

### Paper 14/44 — `P-B5DA2E3175`
- **paper_id:** `P-B5DA2E3175`
- **Title:** A History of Intelligence and 'Intellectual Disability': The Shaping of Psychology in Early Modern Europe
- **Authors:** Goodey, C. F. (2011) · **Venue:** Ashgate
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
As described in reviews, argues that intelligence has a history rather than a nature, and that intellectual disability arose as its generalised negative. Gives John Locke a central role in turning a politically formed out-group into a supposed fact of nature.
```

### Paper 15/44 — `P-27ACE60F76`
- **paper_id:** `P-27ACE60F76`
- **Title:** Risperidone, haloperidol, and placebo in the treatment of aggressive challenging behaviour in patients with intellectual disability: a randomised controlled trial
- **Authors:** Tyrer, Peter, Oliver-Africano, Patricia C., Ahmed, Zed, Deb, Shoumitro et al. (2008) · **Venue:** The Lancet
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `rct` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In 86 non-psychotic adults, aggression fell substantially in all three arms by 4 weeks, including placebo. Concludes that antipsychotics should no longer be regarded as acceptable routine treatment for aggressive challenging behaviour in this group.
```

### Paper 16/44 — `P-3454773811`
- **paper_id:** `P-3454773811`
- **Title:** Evaluating Intellectual Disability: Clinical Assessments in Atkins Cases
- **Authors:** Ellis, James W., Everington, Caroline, Delpha, Ann M. (2018) · **Venue:** Hofstra Law Review
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviews Atkins, Hall and Moore and then works through each part of the clinical definition, including IQ testing and adaptive behaviour. Aims to help judges weigh reports and testimony against the clinical literature and professional practice.
```

### Paper 17/44 — `P-D872DA65C9`
- **paper_id:** `P-D872DA65C9`
- **Title:** Evaluating Intellectual Disability after the Moore v. Texas Redux
- **Authors:** Updegrove, Alexander H., Vaughn, Michael S. (2019) · **Venue:** Journal of the American Academy of Psychiatry and the Law
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reviews US Supreme Court rulings from Penry to Moore v. Texas II and the difficulty states have had in producing a constitutional definition. Ends with best-practice recommendations for forensic evaluators.
```

### Paper 18/44 — `P-3F7BE02197`
- **paper_id:** `P-3F7BE02197`
- **Title:** Emotional disturbance and mental retardation: Diagnostic overshadowing
- **Authors:** Reiss, Steven, Levitan, Grant W., Szyszko, Joseph (1982) · **Venue:** American Journal of Mental Deficiency
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `clinical_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In two experiments, psychologists were less likely to see the same debilitating phobia as an emotional disturbance when the person was also described as mentally retarded. The effect extended to cases involving schizophrenia and personality disorder. (These are experimental vignette studies; no allowed study_type_hint fits them.)
```

### Paper 19/44 — `P-C51631D3C6`
- **paper_id:** `P-C51631D3C6`
- **Title:** Disability: Definitions and Models (Stanford Encyclopedia of Philosophy)
- **Authors:** Wasserman, David (2011) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — SEP philosophy entry directly discussing Intellectual Disability)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
1. Models of Disability

Many different characteristics have been considered disabilities.
Paraplegia, deafness, blindness, diabetes, autism, epilepsy,
depression, and HIV have all been classified as
“disabilities”. The term covers such diverse conditions as
the congenital absence or adventitious loss of a limb or a sensory
function; progressive neurological conditions like multiple sclerosis;
chronic diseases like arteriosclerosis; the inability or limited
ability to perform such cognitive functions as remembering faces or
calculating sums; and psychiatric disorders like schizophrenia and
bipolar disorder.

Disabilities like these have been objects of study in sociology,
medicine, and policy debates for much longer than they have been
subjects of sustained interest in philosophy. These discourses do not
tend to define “disability” by way of the sort of rigorous
necessary and sufficient conditions philosophers often prefer. But
they have been centrally concerned with broadly definitional issues,
often discussed under the heading of “models” of
disability—that is, general theoretical perspectives concerned
to say what in the world social scientists are investigating when they
investigate disability. These models generally pick out, both (1) a
set of phenomena as what needs explaining, when we explain
disability, phenomena typically but not necessarily characterized as
 disadvantages ; and (2) an explanation of these
phenomena—again, typically, but not solely, an explanation of
why disabled people experience the disadvantages they do.

1.1 Medical and Social Models

In their extreme forms, the medical and social 
models serve to chart the space of possible relationships between
bodily difference and functional limitation more than to reflect the
actual views of individuals or institutions. (A variety of more formal
models, described in Altman 2001, graphically represent the causal
complexity of disability.)

The medical model explains disability disadvantage in terms
of pathological states of the body and mind themselves. It regards the
limitations faced by people with disabilities as resulting primarily
from their bodily differences. The medical model is rarely defended
explicitly, but aspects of it are often adopted unreflectively, when
health care professionals, bioethicists, and philosophers ignore or
underestimate the contribution of social and other environmental
factors to the limitations faced by people with disabilities.

In contrast, the social model explains the characteristic
features of disability in terms of a relation between an individual
and her social environment: the exclusion of people with certain
physical and mental characteristics, or “impairments”,
from major domains of social life. Their exclusion is manifested not
only in deliberate segregation, but in a built environment and
organized social activity that preclude or restrict the participation
of people seen or labeled as having disabilities. A variety of social
models are embraced by disability scholars and activists in and
outside of philosophy. The “British social model”
associated with the Union of the Physically Impaired against
Segregation (UPIAS 1976) appears to deny any causal role to impairment
in disability:

 In our view, it is society which disables physically impaired
people. Disability is something imposed on top of our impairments
by the way we are unnecessarily isolated and excluded from full
participation in society. Disabled people are therefore an oppressed
group in society. Disability [is] the disadvantage or restriction of
activity caused by a contemporary social organization which takes no
or little account of people who have physical impairments and thus
excludes them from participation in the mainstream of social
activities.

Two features of this influential statement are worth noting, although
we will only discuss the second at length. First, it limits itself to
 physical impairments; second, it contrasts
 impairments , individual characteristics or conditions, with
 disabilities , disadvantages imposed by society on those with
impairments. The first feature inaugurates a long tradition in
disability activism and scholarshi
```

### Paper 20/44 — `P-A4098741B7`
- **paper_id:** `P-A4098741B7`
- **Title:** Self stigma in people with intellectual disabilities and courtesy stigma in family carers: a systematic review
- **Authors:** Ali A, Hassiotis A, Strydom A, King M (2012) · **Venue:** Research in developmental disabilities
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 147 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
People with intellectual disability are one of the most stigmatised groups in society. Despite this, research in this area has been limited. This paper provides a review of studies examining self stigma in people with intellectual disability, and courtesy and affiliate stigma in family carers. An electronic search of studies published between 1990 and February 2012, using four databases and hand searching of journals was conducted. Thirty-seven papers were included in the review: 17 studies examined self stigma and 20 studies examined courtesy or affiliate stigma. The findings indicate that both individuals and family carers experience stigma and that it may have a negative impact on psychological wellbeing. Awareness of stigma in people with intellectual disability appears to be related to the extent to which individuals accept and internalise the label of intellectual disability. Most of the studies were qualitative studies or small descriptive studies. There is a lack of large prevalence studies and longitudinal studies examining the impact of stigma, in both individuals with intellectual disability and their carers.
```

### Paper 21/44 — `P-1C42B8D0CA`
- **paper_id:** `P-1C42B8D0CA`
- **Title:** COVID-19 and people with intellectual disability: impacts of a pandemic
- **Authors:** Courtenay K, Perera B (2020) · **Venue:** Irish journal of psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 213 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The impacts of the COVID-19 pandemic affect all groups in society. People with intellectual disability (ID) are especially vulnerable to the physical, mental and social effects of the pandemic. Cognitive impairments can limit understanding of information to protect them relying on carers to be vigilant on their behalf during quarantine. Restrictions on usual activities are likely to induce mental stress especially among those who are autistic leading to an escalation in challenging behaviours, risk of placement breakdown and increased the use of psychotropic medication. People with ID are vulnerable to exploitation by others where the usual community supports no longer function to protect them. In future pandemics, it is important that lessons are learned from the impacts COVID-19 have on people with ID. Collecting the evidence through a rigorous approach should help to empower people with ID and their carers to face future outbreaks of infectious diseases.
```

### Paper 22/44 — `P-3B2B575566`
- **paper_id:** `P-3B2B575566`
- **Title:** Prevalence of co-occurring psychiatric disorders in adults and adolescents with intellectual disability: A systematic review and meta-analysis
- **Authors:** Mazza MG, Rossetti A, Crespi G, Clerici M (2020) · **Venue:** Journal of applied research in intellectual disabilities : JARID
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 151 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Subjects with intellectual disability (ID) are vulnerable to experience psychiatric disorders. The present authors performed a systematic review and meta-analysis to estimate the prevalence of co-occurring psychiatric disorders, excluding co-occurring autism spectrum disorders, in subjects with intellectual disability. Method The present authors performed a random-effects meta-analysis of the prevalence of psychiatric disorders in adults and adolescents with intellectual disability. Results Twenty-two studies were included. The pooled prevalence of any co-occurring psychiatric disorders in intellectual disability was 33.6% (95% CI: 25.2%-43.1%) with high heterogeneity but no publication bias. Prevalence was lower in population-based studies, in studies that used ICD criteria for the psychopathology and in studies with low risk of bias. The prevalence was higher in mild, moderate and severe intellectual disability than in profound intellectual disability. Conclusions Psychiatric disorders are common in subjects with intellectual disability, and the present authors found that clinical and methodological moderators affect the pooled prevalence.
```

### Paper 23/44 — `P-4A1AD8C3FD`
- **paper_id:** `P-4A1AD8C3FD`
- **Title:** Autism spectrum disorders in genetic syndromes: implications for diagnosis, intervention and understanding the wider autism spectrum disorder population
- **Authors:** Moss J, Howlin P (2009) · **Venue:** Journal of intellectual disability research : JIDR
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (autism spectrum disorder) with secondary mention)
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 178 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background An emerging literature on behavioural phenotypes has highlighted apparent associations between autism spectrum disorders (ASDs) or ASD-related phenomenology and a number of different genetically determined syndromes. Method A systematic review of the current literature regarding the association with ASD and ASD characteristics was conducted in the following syndrome groups: Fragile X, Rett, Tuberous Sclerosis Complex, Down, Angelman, CHARGE and Phenylketonuria. Specific consideration was given to the role of intellectual disability in assessing the association between ASD and these syndrome groups. Results The review highlights that while formal diagnostic assessments may indicate an association between ASD and specific syndrome groups, detailed investigation has revealed subtle but qualitative differences in the presentation of ASD-like phenomenology in particular syndrome groups. The degree of ID of the individual clearly has a role to play with regard to the development and presentation of ASD-like characteristics, and caution should be taken when assessing ASD symptomatology in genetically determined syndromes associated with severe ID. However, degree of ID cannot solely account for the heightened prevalence of ASD characteristics in some specific syndrome groups. Conclusions There is a need for caution in interpreting the significance of superficial similarities between ASD and the behavioural phenotypes of certain genetically determined syndromes. However, recognition of ASD-like characteristics (even where a true diagnosis of ASD may not be relevant) in individuals with genetic syndromes is crucial in ensuring that individuals receive appropriate behavioural management and educational placement. Further research in this field requires fine-grained investigation of behavioural phenomenology within individual syndrome groups.
```

### Paper 24/44 — `P-228F136320`
- **paper_id:** `P-228F136320`
- **Title:** Clinical sequencing yield in epilepsy, autism spectrum disorder, and intellectual disability: A systematic review and meta-analysis
- **Authors:** Stefanski A, Calle-López Y, Leu C, Pérez-Palma E et al. (2021) · **Venue:** Epilepsia
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside autism spectrum disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 142 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Clinical genetic sequencing is frequently utilized to diagnose individuals with neurodevelopmental disorders (NDDs). Here we perform a meta-analysis and systematic review of the success rate (diagnostic yield) of clinical sequencing through next-generation sequencing (NGS) across NDDs. We compare the genetic testing yield across NDD subtypes and sequencing technology. Methods We performed a systematic review of the PubMed literature until May 2020. We included clinical sequencing studies that utilized NGS in individuals with epilepsy, autism spectrum disorder (ASD), or intellectual disability (ID). Data were extracted, reviewed, and categorized according to the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) guidelines. Two investigators performed clinical evaluation and grouping following the International League Against Epilepsy (ILAE) guidelines. Pooled rates of the diagnostic yield and 95% confidence intervals were estimated with a random-effects model. Results We identified 103 studies (epilepsy, N = 72; ASD, N = 14; ID, N = 21) across 32,331 individuals. Targeted gene panel sequencing was used in 73, and exome sequencing in 36 cohorts. Given highly selected patient cohorts, the diagnostic yield was 17.1% for ASD, 24% for epilepsy, and 28.2% for ID (23.7% overall). The highest diagnostic yield for epilepsy subtypes was observed in individuals with ID (27.9%) and early onset seizures (36.8%). The diagnostic yield for exome sequencing was higher than for panel sequencing, even though not statistically significant (27.2% vs 22.6%, P = .071). We observed that clinical sequencing studies are performed predominantly in countries with a high Inequality-adjusted Human Development Index (IHDI) (countries with sequencing studies: IHDI median = 0.84, interquartile range [IQR] = 0.09 vs countries without sequencing studies: IHDI median = 0.56, IQR = 0.3). No studies from Africa, India, or Latin America were identified, indicating potential barriers to genetic testing. Significance This meta-analysis and systematic review provides a comprehensive overview of clinical sequencing studies of NDDs and will help guide policymaking and steer decision-making in patient management.
```

### Paper 25/44 — `P-AF15F82B60`
- **paper_id:** `P-AF15F82B60`
- **Title:** Trends in the prevalence of developmental disabilities in US children, 1997-2008
- **Authors:** Boyle CA, Boulet S, Schieve LA, Cohen RA et al. (2011) · **Venue:** Pediatrics
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `epidemiology_public_health` | **Design Hint:** `qualitative` | **Citations:** 1023 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To fill gaps in crucial data needed for health and educational planning, we determined the prevalence of developmental disabilities in US children and in selected populations for a recent 12-year period. Participants and methods We used data on children aged 3 to 17 years from the 1997-2008 National Health Interview Surveys, which are ongoing nationally representative samples of US households. Parent-reported diagnoses of the following were included: attention deficit hyperactivity disorder; intellectual disability; cerebral palsy; autism; seizures; stuttering or stammering; moderate to profound hearing loss; blindness; learning disorders; and/or other developmental delays. Results Boys had a higher prevalence overall and for a number of select disabilities compared with girls. Hispanic children had the lowest prevalence for a number of disabilities compared with non-Hispanic white and black children. Low income and public health insurance were associated with a higher prevalence of many disabilities. Prevalence of any developmental disability increased from 12.84% to 15.04% over 12 years. Autism, attention deficit hyperactivity disorder, and other developmental delays increased, whereas hearing loss showed a significant decline. These trends were found in all of the sociodemographic subgroups, except for autism in non-Hispanic black children. Conclusions Developmental disabilities are common and were reported in ~1 in 6 children in the United States in 2006-2008. The number of children with select developmental disabilities (autism, attention deficit hyperactivity disorder, and other developmental delays) has increased, requiring more health and education services. Additional study of the influence of risk-factor shifts, changes in acceptance, and benefits of early services is needed.
```

### Paper 26/44 — `P-5B86ECFEE6`
- **paper_id:** `P-5B86ECFEE6`
- **Title:** Meta-analysis of 2,104 trios provides support for 10 new genes for intellectual disability
- **Authors:** Lelieveld SH, Reijnders MR, Pfundt R, Yntema HG et al. (2016) · **Venue:** Nature neuroscience
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 415 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
To identify candidate genes for intellectual disability, we performed a meta-analysis on 2,637 de novo mutations, identified from the exomes of 2,104 patient-parent trios. Statistical analyses identified 10 new candidate ID genes: DLG4, PPM1D, RAC1, SMAD6, SON, SOX5, SYNCRIP, TCF20, TLK2 and TRIP12. In addition, we show that these genes are intolerant to nonsynonymous variation and that mutations in these genes are associated with specific clinical ID phenotypes.
```

### Paper 27/44 — `P-20CF508BC1`
- **paper_id:** `P-20CF508BC1`
- **Title:** Creating Accessible Survey Instruments for Use with Autistic Adults and People with Intellectual Disability: Lessons Learned and Recommendations
- **Authors:** Nicolaidis C, Raymaker DM, McDonald KE, Lund EM et al. (2020) · **Venue:** Autism in adulthood
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `lived_experience` | **Track:** `broad_landscape` | **Design Hint:** `qualitative` | **Citations:** 126 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Despite growing appreciation of the need for research on autism in adulthood, few survey instruments have been validated for use with autistic adults. We conducted an institutional ethnography of two related partnerships that used participatory approaches to conduct research in collaboration with autistic people and people with intellectual disability. In this article, we focus on lessons learned from adapting survey instruments for use in six separate studies. Community partners identified several common problems that made original instruments inaccessible. Examples included: (1) the use of difficult vocabulary, confusing terms, or figures of speech; (2) complex sentence structure, confusing grammar, or incomplete phrases; (3) imprecise response options; (4) variation in item response based on different contexts; (5) anxiety related to not being able to answer with full accuracy; (6) lack of items to fully capture the autism-specific aspects of a construct; and (7) ableist language or concepts. Common adaptations included: (1) adding prefaces to increase precision or explain context; (2) modifying items to simplify sentence structure; (3) substituting difficult vocabulary words, confusing terms, or figures of speech with more straightforward terms; (4) adding hotlinks that define problematic terms or offer examples or clarifications; (5) adding graphics to increase clarity of response options; and (6) adding new items related to autism-specific aspects of the construct. We caution against using instruments developed for other populations unless instruments are carefully tested with autistic adults, and we describe one possible approach to ensure that instruments are accessible to a wide range of autistic participants. Lay summary Why is this topic important?: To understand what can improve the lives of autistic adults, researchers need to collect survey data directly from autistic adults. However, most survey instruments were made for the general population and may or may not work well for autistic adults. What is the purpose of this article?: To use lessons learned from our experience adapting surveys-in partnership with autistic adults-to create a set of recommendations for how researchers may adapt instruments to be accessible to autistic adults. What did the authors do?: Between 2006 and 2019, the Academic Autism Spectrum Partnership in Research and Education (AASPIRE) and the Partnering with People with Developmental Disabilities to Address Violence Consortium used a participatory research approach to adapt many survey instruments for use in six separate studies. We reviewed records from these partnerships and identified important lessons. What is this recommended adaptation process like?: The adaptation process includes the following: (1) Co-creating collaboration guidelines and providing community partners with necessary background about terminology and processes used in survey research; (2) Collaboratively selecting which constructs to measure; (3) Discussing each construct so that we can have a shared understanding of what it means; (4) Identifying existing instruments for each construct; (5) Selecting among available instruments (or deciding that none are acceptable and that we need to create a new measure); (6) Assessing the necessary adaptations for each instrument; (7) Collaboratively modifying prefaces, items, or response options, as needed; (8) Adding "hotlink" definitions where necessary to clarify or provide examples of terms and constructs; (9) Creating new measures, when needed, in partnership with autistic adults;(10)Considering the appropriateness of creating proxy report versions of each adapted measure; and(11)Assessing the adapted instruments' psychometric properties. What were common concerns about existing instruments?: Partners often said that, if taking a survey that used the original instruments, they would experience confusion, frustration, anxiety, or anger. They repeatedly stated that, faced with such measures, they would offer unreliable answers, leave items blank, or just stop participating in the study. Common concerns included the use of difficult vocabulary, confusing terms, complex se
```

### Paper 28/44 — `P-545DBCC9F4`
- **paper_id:** `P-545DBCC9F4`
- **Title:** Prevalence of intellectual disability: a meta-analysis of population-based studies
- **Authors:** Maulik PK, Mascarenhas MN, Mathers CD, Dua T et al. (2011) · **Venue:** Research in developmental disabilities
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 1021 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Intellectual disability is an extremely stigmatizing condition and involves utilization of large public health resources, but most data about its burden is based on studies conducted in developed countries. The aim of this meta-analysis was to collate data from published literature and estimate the prevalence of intellectual disability across all such studies. The review includes studies published between 1980 and 2009, and includes data from populations that provided an overall estimate of the prevalence of intellectual disability. Meta-analysis was done using random effects to account for heterogeneity. Sub-group analyses were also done. The prevalence of intellectual disability across all 52 studies included in the meta-analysis was 10.37/1000 population. The estimates varied according to income group of the country of origin, the age-group of the study population, and study design. The highest rates were seen in countries from low- and middle income countries. Studies based on identification of cases by using psychological assessments or scales showed higher prevalence compared to those using standard diagnostic systems and disability instruments. Prevalence was higher among studies based on children/adolescents, compared to those on adults. Higher prevalence in low and middle income group countries is of concern given the limitations in available resources in such countries to manage intellectual disability. The importance of using standardized diagnostic systems to correctly estimate the burden is underlined. The public health and research implications of this meta-analysis have been discussed.
```

### Paper 29/44 — `P-21BF2406B4`
- **paper_id:** `P-21BF2406B4`
- **Title:** Parental depression, maternal antidepressant use during pregnancy, and risk of autism spectrum disorders: population based case-control study
- **Authors:** Rai D, Lee BK, Dalman C, Golding J et al. (2013) · **Venue:** BMJ (Clinical research ed.)
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (autism spectrum disorder) with secondary mention)
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 234 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To study the association between parental depression and maternal antidepressant use during pregnancy with autism spectrum disorders in offspring. Design Population based nested case-control study. Setting Stockholm County, Sweden, 2001-07. Participants 4429 cases of autism spectrum disorder (1828 with and 2601 without intellectual disability) and 43,277 age and sex matched controls in the full sample (1679 cases of autism spectrum disorder and 16,845 controls with data on maternal antidepressant use nested within a cohort (n=589,114) of young people aged 0-17 years. Main outcome measure A diagnosis of autism spectrum disorder, with or without intellectual disability. Exposures Parental depression and other characteristics prospectively recorded in administrative registers before the birth of the child. Maternal antidepressant use, recorded at the first antenatal interview, was available for children born from 1995 onwards. Results A history of maternal (adjusted odds ratio 1.49, 95% confidence interval 1.08 to 2.08) but not paternal depression was associated with an increased risk of autism spectrum disorders in offspring. In the subsample with available data on drugs, this association was confined to women reporting antidepressant use during pregnancy (3.34, 1.50 to 7.47, P=0.003), irrespective of whether selective serotonin reuptake inhibitors (SSRIs) or non-selective monoamine reuptake inhibitors were reported. All associations were higher in cases of autism without intellectual disability, there being no evidence of an increased risk of autism with intellectual disability. Assuming an unconfounded, causal association, antidepressant use during pregnancy explained 0.6% of the cases of autism spectrum disorder. Conclusions In utero exposure to both SSRIs and non-selective monoamine reuptake inhibitors (tricyclic antidepressants) was associated with an increased risk of autism spectrum disorders, particularly without intellectual disability. Whether this association is causal or reflects the risk of autism with severe depression during pregnancy requires further research. However, assuming causality, antidepressant use during pregnancy is unlikely to have contributed significantly towards the dramatic increase in observed prevalence of autism spectrum disorders as it explained less than 1% of cases.
```

### Paper 30/44 — `P-A07767B033`
- **paper_id:** `P-A07767B033`
- **Title:** A systematic review of hospital experiences of people with intellectual disability
- **Authors:** Iacono T, Bigby C, Unsworth C, Douglas J et al. (2014) · **Venue:** BMC health services research
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 124 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundPeople with intellectual disability are at risk of poor hospital experiences and outcomes. The aims were to conduct a content and quality review of research into the acute hospital experiences of both people with intellectual disabilities and their carers, and to identify research gaps.MethodA systematic search was conducted of primary research between 2009 and 2013 that addressed the experiences of the target group in general acute care hospitals. Quality appraisal tools yielded scores for quantitative and qualitative studies, and overarching themes across studies were sought.ResultsSixteen studies met inclusion criteria. Quality scores were 6/8 for a survey, and 2/11-9/11 (mean =5.25) for qualitative studies/components. Content analysis revealed seven over-arching themes covering individuals’ fear of hospital encounters, carer responsibilities, and problems with delivery of care in hospitals including staff knowledge, skills and attitudes.ConclusionsOur review of eligible papers revealed that despite 20 years of research and government initiatives, people with intellectual disability continue to have poor hospital experiences. The need for research to identify and investigate care at specific points of encounter across a hospital journey (such as admission, diagnostic testing, placement on a ward, and discharge) as well as to include people with a diversity of disabilities is discussed in terms of potential to influence policy and practice across health and disability sectors.Electronic supplementary materialThe online version of this article (doi:10.1186/s12913-014-0505-5) contains supplementary material, which is available to authorized users.

BACKGROUND:
Internationally, hospital and primary health care systems have come under increasing strain as a result of ageing populations and a rise in chronic disease [1]. Australia sits around the middle of OECD countries in terms of the number of hospital episodes per 1,000 population [2]. Initiatives to reduce primary health and hospital inefficiencies have led to the identification of large health inequalities, in particular for Aboriginal and Torres Strait Islanders, people with mental illness and those living in remote areas of Australia [2]. Missing from these health care initiatives are people with intellectual disability - another group who similarly experience large health and health care inequities [3]. Intellectual disability has its onset before the age of 18 years, is characterised by lifelong limitations in IQ (70 or less) and adaptive functioning and accounts for 1% to 3% of the world’s population [3]. In developed countries, people with intellectual disability (a) have higher mortality rates and shorter life expectancy than the general population, (b) have greater health care needs, (c) engage in fewer preventative health screenings, and (d) have conditions that often go undiagnosed or are mismanaged [4-7]. They are also high users of hospital services. Recent international data demonstrate that people with intellectual disability use hospital services, particularly emergency departments (ED), more often than other people, especially for conditions more appropriately treated elsewhere (such as out-patient or primary care clinics), and their stays are longer [8-10].In Australia, there have been few attempts to compare the experiences and outcomes of hospitalisations among people with intellectual disability to those of the general population. There has, however, been some acknowledgement of their experience of health inequalities in the National Disability Strategy that is driving large scale reform of the interface between mainstream and specialist disability services and support, and has resulted in a National Disability Insurance Scheme to provide a sustainable individualised funding model to deliver disability services [11]. This strategy was the impetus for a recent state government commissioned report, which provides the most detailed analysis of hospital usage for people with intellectual disability in Australia [12]. Linking disability services and health department data, hospital separationsa were determined for disability clients, p
```

### Paper 31/44 — `P-E1045CC6DA`
- **paper_id:** `P-E1045CC6DA`
- **Title:** Anxiety and depression in adults with autism spectrum disorder: a systematic review and meta-analysis
- **Authors:** Hollocks MJ, Lerh JW, Magiati I, Meiser-Stedman R et al. (2019) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (autism spectrum disorder) with secondary mention)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 649 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Adults with autism spectrum disorder (ASD) are thought to be at disproportionate risk of developing mental health comorbidities, with anxiety and depression being considered most prominent amongst these. Yet, no systematic review has been carried out to date to examine rates of both anxiety and depression focusing specifically on adults with ASD. This systematic review and meta-analysis examined the rates of anxiety and depression in adults with ASD and the impact of factors such as assessment methods and presence of comorbid intellectual disability (ID) diagnosis on estimated prevalence rates. Electronic database searches for studies published between January 2000 and September 2017 identified a total of 35 studies, including 30 studies measuring anxiety (n = 26 070; mean age = 30.9, s.d. = 6.2 years) and 29 studies measuring depression (n = 26 117; mean age = 31.1, s.d. = 6.8 years). The pooled estimation of current and lifetime prevalence for adults with ASD were 27% and 42% for any anxiety disorder, and 23% and 37% for depressive disorder. Further analyses revealed that the use of questionnaire measures and the presence of ID may significantly influence estimates of prevalence. The current literature suffers from a high degree of heterogeneity in study method and an overreliance on clinical samples. These results highlight the importance of community-based studies and the identification and inclusion of well-characterized samples to reduce heterogeneity and bias in estimates of prevalence for comorbidity in adults with ASD and other populations with complex psychiatric presentations.
```

### Paper 32/44 — `P-6BA369FC52`
- **paper_id:** `P-6BA369FC52`
- **Title:** Prevalence estimates of mental health problems in children and adolescents with intellectual disability: A systematic review and meta-analysis
- **Authors:** Buckley N, Glasson EJ, Chen W, Epstein A et al. (2020) · **Venue:** The Australian and New Zealand journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 132 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Children and adolescents with intellectual disability are at risk of developing psychiatric symptoms and disorders; yet, the estimates reported in the literature have been inconsistent, presenting a potential barrier for service planning and delivery. Sources of variability could arise from differences in measurement instruments as well as subgroup membership by severity of intellectual disability, gender and age. This systematic review aimed to address these gaps. Method MEDLINE and PsycINFO databases were searched from inception to 2018 and selected studies were reviewed. Studies were included if they reported point prevalence estimates of mental health symptomology or diagnoses in a general population of 6- to 21-year-old individuals with intellectual disability. The Joanna Briggs Institute Prevalence Critical Appraisal Checklist was applied to eligible papers to appraise their scientific strength. Pooled prevalence for mental health symptomology was determined using a random-effects meta-analysis. Results A total of 19 studies were included, including 6151 children and adolescents. The pooled prevalence estimate captured by the Developmental Behaviour Checklist was 38% (95% confidence interval = [31, 46]), contrasting with 49% (95% confidence interval = [46, 51]) captured by the Child Behaviour Checklist; both rates were higher than a non-intellectual disability population. Severity of intellectual disability did not significantly influence the Developmental Behaviour Checklist risks. Insufficient data were available to conduct statistical analyses on the effects of age, gender and socioeconomic status. Of diagnosed psychiatric disorders, attention deficit/hyperactivity disorder (30%), conduct disorder (3-21%) and anxiety disorders (7-34%) were the most prevalent conditions. Conclusion This review consists of the largest sample hitherto evaluated. In the intellectual disability population, mental health comorbidities could be better detected by a symptom phenotype than a psychiatric diagnostic phenotype. Crucially, future research needs to address the effect of measurement validity in the intellectual disability population. Estimated prevalence rates were high compared to the general population, indicating the importance of systematic screening, case detection and appropriate management.
```

### Paper 33/44 — `P-792C92D87B`
- **paper_id:** `P-792C92D87B`
- **Title:** Genotype-phenotype correlations in SCN8A-related disorders reveal prognostic and therapeutic implications
- **Authors:** Johannesen KM, Liu Y, Koko M, Gjerulfsen CE et al. (2022) · **Venue:** Brain : a journal of neurology
- **Relevance (Agent 2.5):** `background_conceptual` (64.0/100 — Indirect title, substantive focus in abstract (4 mentions))
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 133 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
We report detailed functional analyses and genotype-phenotype correlations in 392 individuals carrying disease-causing variants in SCN8A, encoding the voltage-gated Na+ channel Nav1.6, with the aim of describing clinical phenotypes related to functional effects. Six different clinical subgroups were identified: Group 1, benign familial infantile epilepsy (n = 15, normal cognition, treatable seizures); Group 2, intermediate epilepsy (n = 33, mild intellectual disability, partially pharmaco-responsive); Group 3, developmental and epileptic encephalopathy (n = 177, severe intellectual disability, majority pharmaco-resistant); Group 4, generalized epilepsy (n = 20, mild to moderate intellectual disability, frequently with absence seizures); Group 5, unclassifiable epilepsy (n = 127); and Group 6, neurodevelopmental disorder without epilepsy (n = 20, mild to moderate intellectual disability). Those in Groups 1-3 presented with focal or multifocal seizures (median age of onset: 4 months) and focal epileptiform discharges, whereas the onset of seizures in patients with generalized epilepsy was later (median: 42 months) with generalized epileptiform discharges. We performed functional studies expressing missense variants in ND7/23 neuroblastoma cells and primary neuronal cultures using recombinant tetrodotoxin-insensitive human Nav1.6 channels and whole-cell patch-clamping. Two variants causing developmental and epileptic encephalopathy showed a strong gain-of-function (hyperpolarizing shift of steady-state activation, strongly increased neuronal firing rate) and one variant causing benign familial infantile epilepsy or intermediate epilepsy showed a mild gain-of-function (defective fast inactivation, less increased firing). In contrast, all three variants causing generalized epilepsy induced a loss-of-function (reduced current amplitudes, depolarizing shift of steady-state activation, reduced neuronal firing). Functional effects were known for 170 individuals. All 136 individuals carrying a functionally tested gain-of-function variant had either focal (n = 97, Groups 1-3) or unclassifiable (n = 39) epilepsy, whereas 34 individuals with a loss-of-function variant had either generalized (n = 14), no (n = 11) or unclassifiable (n = 6) epilepsy; only three had developmental and epileptic encephalopathy. Computational modelling in the gain-of-function group revealed a significant correlation between the severity of the electrophysiological and clinical phenotypes. Gain-of-function variant carriers responded significantly better to sodium channel blockers than to other anti-seizure medications, and the same applied for all individuals in Groups 1-3. In conclusion, our data reveal clear genotype-phenotype correlations between age at seizure onset, type of epilepsy and gain- or loss-of-function effects of SCN8A variants. Generalized epilepsy with absence seizures is the main epilepsy phenotype of loss-of-function variant carriers and the extent of the electrophysiological dysfunction of the gain-of-function variants is a main determinant of the severity of the clinical phenotype in focal epilepsies. Our pharmacological data indicate that sodium channel blockers present a treatment option in SCN8A-related focal epilepsy with onset in the first year of life.
```

### Paper 34/44 — `P-7248C33FA7`
- **paper_id:** `P-7248C33FA7`
- **Title:** Prevalence and Trends of Developmental Disabilities among Children in the United States: 2009-2017
- **Authors:** Zablotsky B, Black LI, Maenner MJ, Schieve LA et al. (2019) · **Venue:** Pediatrics
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 651 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives To study the national prevalence of 10 developmental disabilities in US children aged 3 to 17 years and explore changes over time by associated demographic and socioeconomic characteristics, using the National Health Interview Survey. Methods Data come from the 2009 to 2017 National Health Interview Survey, a nationally representative survey of the civilian noninstitutionalized population. Parents reported physician or other health care professional diagnoses of attention-deficit/hyperactivity disorder; autism spectrum disorder; blindness; cerebral palsy; moderate to profound hearing loss; learning disability; intellectual disability; seizures; stuttering or stammering; and other developmental delays. Weighted percentages for each of the selected developmental disabilities and any developmental disability were calculated and stratified by demographic and socioeconomic characteristics. Results From 2009 to 2011 and 2015 to 2017, there were overall significant increases in the prevalence of any developmental disability (16.2%-17.8%, P P P P P Conclusions The prevalence of developmental disability among US children aged 3 to 17 years increased between 2009 and 2017. Changes by demographic and socioeconomic subgroups may be related to improvements in awareness and access to health care.
```

### Paper 35/44 — `P-930FA6FAFD`
- **paper_id:** `P-930FA6FAFD`
- **Title:** Comprehensive evaluation of the child with intellectual disability or global developmental delays
- **Authors:** Moeschler JB, Shevell M, Committee on Genetics (2014) · **Venue:** Pediatrics
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `genetics` | **Track:** `social_cultural_historical` | **Design Hint:** `systematic_review` | **Citations:** 396 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Global developmental delay and intellectual disability are relatively common pediatric conditions. This report describes the recommended clinical genetics diagnostic approach. The report is based on a review of published reports, most consisting of medium to large case series of diagnostic tests used, and the proportion of those that led to a diagnosis in such patients. Chromosome microarray is designated as a first-line test and replaces the standard karyotype and fluorescent in situ hybridization subtelomere tests for the child with intellectual disability of unknown etiology. Fragile X testing remains an important first-line test. The importance of considering testing for inborn errors of metabolism in this population is supported by a recent systematic review of the literature and several case series recently published. The role of brain MRI remains important in certain patients. There is also a discussion of the emerging literature on the use of whole-exome sequencing as a diagnostic test in this population. Finally, the importance of intentional comanagement among families, the medical home, and the clinical genetics specialty clinic is discussed.
```

### Paper 36/44 — `P-E9C97B218B`
- **paper_id:** `P-E9C97B218B`
- **Title:** Prevalence and incidence of physical health conditions in people with intellectual disability - a systematic review
- **Authors:** Liao P, Vajdic C, Trollor J, Reppermund S (2021) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 125 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To synthesize evidence on the prevalence and incidence of physical health conditions in people with intellectual disability (ID). Methods We searched Medline, PsycInfo, and Embase for eligible studies and extracted the prevalence, incidence, and risk of physical health conditions in people with ID. Results Of 131 eligible studies, we synthesized results from 77 moderate- to high-quality studies, which was mainly limited to high-income countries. The highest prevalence estimates were observed for epilepsy, ear and eye disorders, cerebral palsy, obesity, osteoporosis, congenital heart defects, and thyroid disorders. Some conditions were more common in people with a genetic syndrome. Compared with the general population, many health conditions occur more frequently among people with ID, including asthma and diabetes, while some conditions such as non-congenital circulatory diseases and solid cancers occur at the same or lower rate. The latter associations may reflect under-detection. Conclusions People with ID have a health profile more complex than previously known. There is a pressing need for targeted, evidence-informed population health initiatives including preventative programs for this population.
```

### Paper 37/44 — `P-A2971641B4`
- **paper_id:** `P-A2971641B4`
- **Title:** Communicating with Patients with Disability: Perspectives of Practicing Physicians
- **Authors:** Agaronnik N, Campbell EG, Ressalam J, Iezzoni LI (2019) · **Venue:** Journal of general internal medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `public_health` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 85 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Patient-centered care for people with disability requires effective communication and compliance with the Americans with Disabilities Act (ADA). Objective To understand physicians' perspectives on communication experiences with people with disability. Design Twenty semi-structured individual interviews. Interview recordings were transcribed verbatim for analysis. Setting Massachusetts, October 2017-January 2018. Participants Twenty physicians ranging from 8 to 51 years in practice in primary care or 4 other specialties. Measurements Commonly expressed themes around communication with people with disability. Results Concerns coalesced around 4 broad categories: communication experiences with people who are deaf or hard of hearing, communication with people who are blind or have vision impairment, communication with people who have intellectual disability, and recommendations for improving communication. Although participants in this study reported various efforts to communicate effectively with patients with hearing or vision loss or intellectual disability, many gaps appear to remain, as well as instances where physicians' preferences run counter to patients' wishes and the ADA. Examples include physicians' preferences for remote, online sign language interpreters despite patients desiring in-person interpreters and suggesting that patients arrange for their own interpreters. Few educational materials are available in braille, and electronic medical records may not allow documents to be printed in large font for persons with low vision. Communicating with patients with intellectual disability raised particular concerns, with participants often preferring to interact with caregivers and minimal efforts to involve patients. Conclusions Effective communication is necessary for ensuring the quality of health care for people with disability, and it is legally required under the ADA. Our results suggest that important gaps may remain in ensuring effective communication, and some practicing physicians could benefit from formal training in effective methods for communicating with patients with disability.
```

### Paper 38/44 — `P-7D111BF8EF`
- **paper_id:** `P-7D111BF8EF`
- **Title:** Intellectual developmental disorders: towards a new name, definition and framework for "mental retardation/intellectual disability" in ICD-11
- **Authors:** Salvador-Carulla L, Reed GM, Vaez-Azizi LM, Cooper SA et al. (2011) · **Venue:** World psychiatry : official journal of the World Psychiatric Association (WPA)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `philosophical_conceptual` | **Citations:** 173 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although "intellectual disability" has widely replaced the term "mental retardation", the debate as to whether this entity should be conceptualized as a health condition or as a disability has intensified as the revision of the World Health Organization (WHO)'s International Classification of Diseases (ICD) advances. Defining intellectual disability as a health condition is central to retaining it in ICD, with significant implications for health policy and access to health services. This paper presents the consensus reached to date by the WHO ICD Working Group on the Classification of Intellectual Disabilities. Literature reviews were conducted and a mixed qualitative approach was followed in a series of meetings to produce consensus-based recommendations combining prior expert knowledge and available evidence. The Working Group proposes replacing mental retardation with intellectual developmental disorders, defined as "a group of developmental conditions characterized by significant impairment of cognitive functions, which are associated with limitations of learning, adaptive behaviour and skills". The Working Group further advises that intellectual developmental disorders be incorporated in the larger grouping (parent category) of neurodevelopmental disorders, that current subcategories based on clinical severity (i.e., mild, moderate, severe, profound) be continued, and that problem behaviours be removed from the core classification structure of intellectual developmental disorders and instead described as associated features.
```

### Paper 39/44 — `P-F17149E2E1`
- **paper_id:** `P-F17149E2E1`
- **Title:** A clinical primer on intellectual disability
- **Authors:** Patel DR, Cabral MD, Ho A, Merrick J (2020) · **Venue:** Translational pediatrics
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `historical` | **Citations:** 121 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Between 1% and 3% of persons in general population are estimated to have some degree of intellectual disability. A diagnosis of intellectual disability is based on clinical history, level of intellectual ability and level of adaptive function. Both, the intellectual and adaptive functioning are measured using individually administered standardized tests. More than 75% of persons who have intellectual disability have mild intellectual disability and an underlying specific etiology is less likely to be identified; whereas, in a small percentage of persons with severe intellectual disability, an underlying specific biologic cause is highly likely to be identified. Genetic abnormalities, inborn errors of metabolism and brain malformations are major categories of causes identified in severe to profound intellectual disability. The initial clinical presentation and recognition depends on the severity and underlying cause of intellectual disability. The etiology, severity, cognitive abilities, and adaptive function, vary among persons with intellectual disability and need consideration in developing a treatment plan. The physician plays an essential role in the evaluation, treatment of associated medical conditions and preventive care, and in facilitating and coordinating consultative services and community based care.
```

### Paper 40/44 — `P-83338885D3`
- **paper_id:** `P-83338885D3`
- **Title:** Consensus statement: chromosomal microarray is a first-tier clinical diagnostic test for individuals with developmental disabilities or congenital anomalies
- **Authors:** Miller DT, Adam MP, Aradhya S, Biesecker LG et al. (2010) · **Venue:** American journal of human genetics
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 1964 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Chromosomal microarray (CMA) is increasingly utilized for genetic testing of individuals with unexplained developmental delay/intellectual disability (DD/ID), autism spectrum disorders (ASD), or multiple congenital anomalies (MCA). Performing CMA and G-banded karyotyping on every patient substantially increases the total cost of genetic testing. The International Standard Cytogenomic Array (ISCA) Consortium held two international workshops and conducted a literature review of 33 studies, including 21,698 patients tested by CMA. We provide an evidence-based summary of clinical cytogenetic testing comparing CMA to G-banded karyotyping with respect to technical advantages and limitations, diagnostic yield for various types of chromosomal aberrations, and issues that affect test interpretation. CMA offers a much higher diagnostic yield (15%-20%) for genetic testing of individuals with unexplained DD/ID, ASD, or MCA than a G-banded karyotype ( approximately 3%, excluding Down syndrome and other recognizable chromosomal syndromes), primarily because of its higher sensitivity for submicroscopic deletions and duplications. Truly balanced rearrangements and low-level mosaicism are generally not detectable by arrays, but these are relatively infrequent causes of abnormal phenotypes in this population (<1%). Available evidence strongly supports the use of CMA in place of G-banded karyotyping as the first-tier cytogenetic diagnostic test for patients with DD/ID, ASD, or MCA. G-banded karyotype analysis should be reserved for patients with obvious chromosomal syndromes (e.g., Down syndrome), a family history of chromosomal rearrangement, or a history of multiple miscarriages.
```

### Paper 41/44 — `P-98A727620E`
- **paper_id:** `P-98A727620E`
- **Title:** Prevalence of Sexual Abuse in Adults with Intellectual Disability: Systematic Review and Meta-Analysis
- **Authors:** Tomsa R, Gutu S, Cojocaru D, Gutiérrez-Bermejo B et al. (2021) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Intellectual Disability (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `meta_analysis` | **Citations:** 76 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study presents the results of a systematic review on the prevalence of sexual abuse experienced in adulthood by individuals with intellectual disability. An electronic and manual search of academic journals was performed on four databases via EBSCO Host: Academic Search Complete, PsycINFO, Medline, CINAHL Full-Text. In addition, PubMed, ProQuest, and Web of Science (core collection) were searched. After an initial selection of 1037 documents, 25 articles remained for quantitative synthesis. The combined prevalence of sexual abuse in adults with intellectual disability was 32.9% (95% CI: 22.7-43.0) and sensitivity analysis revealed that the prevalence was not outweighed by a single study. Overall, the United Kingdom had the highest prevalence (r = 34.1%), and the USA had the lowest (r = 15.2%). The overall prevalence in females was lower (r = 31.8%) than that in males (r = 39.9%). Subgroup analyses revealed that prevalence of sexual abuse was higher in institutionalized individuals. The most prevalent profile of abuser is of a peer with intellectual disability. Prevalence increases from mild to severe levels of intellectual disability and decreases in profound levels. It is also more prevalent when the informant is the individual with intellectual disability than when someone else reports abuse. In sum, one in three adults with intellectual disability suffers sexual abuse in adulthood. Special attention should be paid for early detection and intervention in high risk situations.
```

### Paper 42/44 — `P-6124D3167E`
- **paper_id:** `P-6124D3167E`
- **Title:** Effect of the COVID-19 pandemic on the mental health of carers of people with intellectual disabilities
- **Authors:** Willner P, Rose J, Stenfert Kroese B, Murphy GH et al. (2020) · **Venue:** Journal of applied research in intellectual disabilities : JARID
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 135 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction The measures implemented to manage the COVID-19 pandemic have been shown to impair mental health. This problem is likely to be exacerbated for carers. Method Informal carers (mainly parents) of children and adults with intellectual disabilities, and a comparison group of parents of children without disabilities, completed an online questionnaire. Almost all the data were collected while strict lockdown conditions were in place. Results Relative to carers of children without intellectual disability, carers of both children and adults with intellectual disability had significantly greater levels of a wish fulfilment coping style, defeat/entrapment, anxiety, and depression. Differences were 2-3 times greater than reported in earlier pre-pandemic studies. Positive correlations were found between objective stress scores and all mental health outcomes. Despite their greater mental health needs, carers of those with intellectual disability received less social support from a variety of sources. Conclusions The greater mental health needs of carers in the context of lesser social support raises serious concerns. We consider the policy implications of these findings.
```

### Paper 43/44 — `P-311EBB4C77`
- **paper_id:** `P-311EBB4C77`
- **Title:** Ed Zigler's developmental approach to intellectual disabilities: Past, present, and future contributions
- **Authors:** Hodapp, Robert M. (2021) · **Venue:** Development and Psychopathology
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Describes Zigler's division between an organic group and a cultural-familial group, the latter mostly with IQs of 50-70 and often from lower-status families. Reports support for the two groups, with the organic group since differentiated by genetic aetiology.
```

### Paper 44/44 — `P-348C7E15BA`
- **paper_id:** `P-348C7E15BA`
- **Title:** Diagnostic exome sequencing in persons with severe intellectual disability
- **Authors:** de Ligt J, Willemsen MH, van Bon BW, Kleefstra T et al. (2012) · **Venue:** The New England journal of medicine
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Intellectual Disability)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 1301 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The causes of intellectual disability remain largely unknown because of extensive clinical and genetic heterogeneity. Methods We evaluated patients with intellectual disability to exclude known causes of the disorder. We then sequenced the coding regions of more than 21,000 genes obtained from 100 patients with an IQ below 50 and their unaffected parents. A data-analysis procedure was developed to identify and classify de novo, autosomal recessive, and X-linked mutations. In addition, we used high-throughput resequencing to confirm new candidate genes in 765 persons with intellectual disability (a confirmation series). All mutations were evaluated by molecular geneticists and clinicians in the context of the patients' clinical presentation. Results We identified 79 de novo mutations in 53 of 100 patients. A total of 10 de novo mutations and 3 X-linked (maternally inherited) mutations that had been previously predicted to compromise the function of known intellectual-disability genes were found in 13 patients. Potentially causative de novo mutations in novel candidate genes were detected in 22 patients. Additional de novo mutations in 3 of these candidate genes were identified in patients with similar phenotypes in the confirmation series, providing support for mutations in these genes as the cause of intellectual disability. We detected no causative autosomal recessive inherited mutations in the discovery series. Thus, the total diagnostic yield was 16%, mostly involving de novo mutations. Conclusions De novo mutations represent an important cause of intellectual disability; exome sequencing was used as an effective diagnostic strategy for their detection. (Funded by the European Union and others.).
```
