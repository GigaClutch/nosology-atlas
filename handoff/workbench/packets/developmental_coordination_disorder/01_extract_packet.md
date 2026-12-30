# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`developmental_coordination_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/developmental_coordination_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 6 scouted landmarks) across 14 disciplines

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

# TARGET DIAGNOSIS: Developmental Coordination Disorder (`developmental_coordination_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `neurodevelopmental` | **Prevalence:** ~5–6% school-age children
- **DSM-5-TR:** F82 | **ICD-11:** 6A04 | **HiTOP:** Neurodevelopmental
- **Summary:** Marked impairment in acquisition and execution of coordinated motor skills; heavily comorbid with ADHD and autism yet chronically under-recognized.
- **Total Corpus Surveyed:** 288 works | **Core Packet:** 44 works across 14 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 4, core_primary: 39
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Clinical Psychology: 4, Cognitive Psychology & Science: 4, Developmental Psychology: 4, Epidemiology: 4, Genetics & Genomics: 3, History of Psychiatry: 1, Lived Experience & Mad Studies: 2, Neuroscience: 4, Phenomenology: 3, Philosophy of Psychiatry: 2, Psychiatry & Clinical Medicine: 5, Public Health & Policy: 4, Sociology: 2

Write ONLY the valid JSON array to: `outputs/developmental_coordination_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-384E52A012`
- **paper_id:** `P-384E52A012`
- **Title:** ‘The world is just so fast, and I’m not fast… it’s just really, really difficult to keep up’: A qualitative exploration of the lived experience of adults with Developmental Coordination Disorder
- **Authors:** Rebecca Murray, Cara E Staniforth, Lucy H. Eddy (2026) · **Venue:** PLoS ONE
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Ten adults discussed care, education, employment and relationships. They often felt isolated and misunderstood, and the authors call for a lifespan approach.
```

### Paper 2/44 — `P-A35FC49F7E`
- **paper_id:** `P-A35FC49F7E`
- **Title:** The Lived Experience of Adults with Dyspraxia/DCD
- **Authors:** McAllum, Leanne Maria (2023) · **Venue:** PhD thesis, Lincoln University
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Interviews 23 people with dyspraxia and 26 medical and education professionals. Sets lived experience against dominant biomedical conceptions and examines how institutions shape identity.
```

### Paper 3/44 — `P-DE0AA6E355`
- **paper_id:** `P-DE0AA6E355`
- **Title:** Children with developmental coordination disorders
- **Authors:** Amanda Kirby, David Sugden (2007) · **Venue:** Journal of the Royal Society of Medicine
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 150 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Presents DCD as a long-recognised condition under a newer name. Outlines its effects on academic work and daily living and the variation in terms.
```

### Paper 4/44 — `P-7C30615EAA`
- **paper_id:** `P-7C30615EAA`
- **Title:** Developmental Dyspraxia by Any Other Name: Are They All Just Clumsy Children?
- **Authors:** Missiuna, Cheryl, Polatajko, Helene (1995) · **Venue:** American Journal of Occupational Therapy
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Asks whether DCD, clumsiness, developmental dyspraxia and sensory integrative dysfunction are equivalent. Attributes confusion across fields to the introduction of the DCD category.
```

### Paper 5/44 — `P-90B089F56E`
- **paper_id:** `P-90B089F56E`
- **Title:** Children Suspected for Developmental Coordination Disorder in Hong Kong
- **Authors:** Eguia, K. F., Cheung, S. K., Chung, K. K. H., Capio, C. M. (2025) · **Venue:** Disabilities
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Surveyed parents of 656 children aged 5 to 12 across Hong Kong using the DCDQ. Adds East Asian evidence on motor, health, affective and cognitive outcomes.
```

### Paper 6/44 — `P-4D509656E9`
- **paper_id:** `P-4D509656E9`
- **Title:** Bridging the Awareness Gap and Resource Needs Related to Developmental Coordination Disorder: Perspectives of Teachers and Parents
- **Authors:** Unknown (2026) · **Venue:** Children (MDPI)
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `public_health` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Cross-sectional online survey of teachers and parents. Identifies teacher factors associated with DCD knowledge and with needs for support.
```

### Paper 7/44 — `P-9ACA0F51E7`
- **paper_id:** `P-9ACA0F51E7`
- **Title:** Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)
- **Authors:** Radden, Jennifer (2019) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `background_conceptual` (62.0/100 — Foundational SEP philosophy of psychiatric nosology reference)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
1. Terminology

The language here is highly contentious. There are exceptions, but in
a long history mental disorders or illnesses have been characterized
as “evil”, “sinful”, and “willful
error” or, at the very least, regarded as unwelcome
 misfortune. [ 1 ] 
 With some regularity, conditions listed in the “ Diagnostic
and Statistical Manual of Mental Disorders ” (DSM) of the
American Psychiatric Association (APA 2013) and the
“ International Classification of Disease ” (ICD)
of the World Health Organization (WHO 2020) have provided new
classificatory titles and terminology, such revisions often solely
aimed at reducing negative and stigmatizing associations. Authors
cited in what follows use “mental disorder”,
“psychiatric disability”, “psychiatric
disorder”, “mental illness”, “madness”,
“psychopathology”, and “neuro-atypicality”.
Controversy attaches to these terms, as it does to particular
diagnostic labels (such as “schizophrenia”). Because some
would question whether these mental differences are forms of illness
or disorder at all, the more neutral but rarely used, “mental
difference” perhaps better accommodates each side of this
controversy, so the choice of “disorder” here is for its
greater familiarity, and not intended to promote a disorder or illness
view.

Three changes of language require special attention. With increasing
frequency, the term “ illness ” in “mental
illness” has been replaced by “ disorder ”,
apparently without a consistent rationale beyond avoiding explicitly
medical associations. In a parallel recent trend “the
cognitive” and “cognition” are sometimes introduced
as equivalents or replacements for “the mental”. This new
language around “cognition” collapses the earlier faculty
psychology divisions of affection and cognition: as much as doxastic
states, emotions are
 “cognitive”. [ 2 ] 
 Finally, increasing use of “mental and
behavioral ”, sometimes shortened to
“behavioral” (as in “behavioral health”),
reflects substantive changes, such as the inclusion of addictions in
the class of disorders and a preference for precisely measurable
symptoms over subjective report.

Unless otherwise indicated, the expression “mental
disorder” replaces “mental illness” in what follows,
and refers not only to more “mental” conditions like
psychoses and affective disorders, but also to
“behavioral” conditions such as addictions and personality
disorders. Frequently, the shift from “mental” to
“cognitive” also indicates allegiance to substantive
theoretical tenets. Here, however, “cognitive” and
“cognition” are used only as terms of art within
particular theoretical analyses.

2. Folk Psychology, Conceptual Analysis, and Science

Concepts of mental disorder are understood differently in the
perspectives of folk psychology (which privilege common-sense
understandings) and medical psychiatry (which privilege scientific
understandings). Inconsistencies arising at the boundaries, where
mental disorders meet other kinds of disorder, add ambiguity. Rather
than traditionally mental symptoms, for example,
“hysterical” (“psychosomatic”,
“somatoform”, “functional” or
“conversion”) syndromes exhibit bodily maladies and
dysfunction (Scull 2009). Yet they remain mental disorders in common
understanding, and have long found a place in standard psychiatric
 classifications. [ 3 ] 
 

There are different views about the conceptual relationship between
everyday and more clinical language about mental disorder, and
philosophers and others have approached this matter according to
varying foundational assumptions. Both commonsense psychology and
conceptual analysis reflecting it, are part of what Rachel Cooper
calls a broadly “descriptive” project, which engages
linguistic intuitions (Cooper 2020). Opinions vary as to the value and
importance of the resulting characterizations. Some insist that the
concept of mental disorder employed in psychiatry’s conception
and classification of disorders is too closely allied to the parallel
concepts in folk psychology. Dominic Murphy (2006) argues that folk
psychology is inadequate to the scientific taxonomical task of
discovering the “hidden causal structure” of mental
disorders, since there i
```

### Paper 8/44 — `P-E5AADDA953`
- **paper_id:** `P-E5AADDA953`
- **Title:** Stigma and its management: a pilot study of parental perceptions of the experiences of children with developmental coordination disorder
- **Authors:** Segal R, Mandich A, Polatajko H, Cook JV (2002) · **Venue:** The American journal of occupational therapy : official publication of the American Occupational Therapy Association
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `philosophy_epistemology` | **Design Hint:** `qualitative` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The findings of a small qualitative interview study with 8 parents of 6 children with developmental coordination disorder are reported. The parents discussed the social consequences of their children's motor difficulties. The new International Classification of Functioning, Disability and Health was used as a framework for the analysis of the interview transcripts. The analysis revealed that the parents believed that their children's impairments restrict their participation in society. The interactions between impairment and participation are interpreted in the context of stigma and its management. The significance of occupational therapy interventions in the area of physical activity play to children's social life is discussed.
```

### Paper 9/44 — `P-3A18716C65`
- **paper_id:** `P-3A18716C65`
- **Title:** Quality of life domains affected in children with developmental coordination disorder: a systematic review
- **Authors:** Zwicker JG, Harris SR, Klassen AF (2013) · **Venue:** Child: care, health and development
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `systematic_review` | **Citations:** 196 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The quality of life (QOL) of children with developmental coordination disorder (DCD) is largely unknown, but evidence suggests that multiple QOL domains are affected by the disorder. While DCD is primarily considered a motor disorder, multiple studies have reported psychological and social concerns in children with this condition. Our primary aim was to present the current state of the evidence regarding the physical, psychological, and social QOL domains that can be affected in children with DCD. Systematic review of articles from seven databases through November 2010 (MEDLINE, EMBASE, CINAHL, PsycINFO, ERIC, CDSR, DARE) was conducted. Search terms included developmental coordination disorder, dyspraxia, quality of life, life satisfaction, well-being, activities of daily living, and participation. Two independent reviewers screened titles, abstracts, and full-text articles. Studies meeting the following criteria were selected: (1) sample comprised solely of individuals with coordination difficulties consistent with DCD; (2) outcome measures related to physical, psychological, or socials domains of QOL; and (3) articles published in English. Data were extracted by one author and verified by a second. Outcomes were categorized according to physical, psychological and social domains of QOL and study quality was rated by case definitions of DCD based on diagnostic criteria as per the Diagnostic and Statistical Manual - 4th edition. Forty-one articles were included. Most studies reported significantly poorer results in physical, psychological and social functioning in children with DCD compared with peers. Despite the impact of DCD on multiple domains, only one study used a QOL measure as an outcome. Although DCD impacts several QOL domains, the QOL of children with this disorder remains largely unknown. The next critical step is for clinicians and researchers to use QOL measures to gather information on how DCD may affect the QOL of children with this disorder.
```

### Paper 10/44 — `P-2FDCDCE5BD`
- **paper_id:** `P-2FDCDCE5BD`
- **Title:** Symptoms of anxiety and depression in children with developmental coordination disorder: a systematic review
- **Authors:** Draghi TTG, Cavalcante Neto JL, Rohr LA, Jelsma LD et al. (2020) · **Venue:** Jornal de pediatria
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `systematic_review` | **Citations:** 29 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectiveTo find evidence of the symptoms of anxiety/depression in children with developmental coordination disorder as compared to their typically developing peers at both the group and individual level, and to identify how many different tools are used to measure anxiety and/or depression.MethodsElectronic searches in eight databases (PubMed/MEDLINE, Scopus, Web of Science, ERIC, PsycINFO, Embase, SciELO and LILACS), using the following keywords: ‘Developmental Coordination Disorder,’ ‘Behavioral Problems,’ ‘Child,’ ‘Anxiety,’ ‘Depression,’ ‘Mental Health,’ and ‘Mental Disorders.’ The methodological quality was assessed by Newcastle-Ottawa Scale adapted for cross-sectional studies and the NOS for cohort studies. The studies were classified as low, moderate, or high quality. To provide clinical evidence, the effect size of the symptoms of anxiety and depression was calculated for each study.ResultsThe initial database searches identified 581 studies, and after the eligibility criteria were applied, six studies were included in the review. All studies were classified as being of moderate to high quality, and the effect sizes for both anxiety and depression outcomes were medium. The evidence indicated that all of the assessed studies presented more symptoms of anxiety and depression in children with developmental coordination disorder than in their typically developing peers. On the individual level, this review found children with clinical symptoms of anxiety in 17–34% (developmental coordination disorder) and 0–23% (typically developing), and of depression in 9–15% (developmental coordination disorder) and 2–5% (typically developing) of the children.ConclusionsChildren with developmental coordination disorder are at higher risk of developing symptoms of anxiety and depression than their typically developing peers.

INTRODUCTION:
Developmental coordination disorder (DCD) is a specific motor delay characterized by significant difficulties with motor skills; it is typically associated with poor balance, coordination, and handwriting.1 According to the Diagnostic and Statistical Manual of Mental Disorders – 5th edition (DSM-5), the identification of DCD is composed of four criteria. These criteria are subsequently: (A) motor skills performance is substantially below the level which can be expected considering the chronological age of the child; (B) motor skills interfere with activities of daily living at home and at school; (C) the symptoms were present at an early age; (D) the motor problems are not explained by intellectual, medical, or neurological conditions.1 DCD is one of the most prevalent motor disorders, affecting about 6% of school-age children2, 3, 4 and persisting to adulthood.5Significantly lower motor skills have been found to interfere with the individual activities of daily living,6 making the execution of movements significantly challenging.7, 8 The gaps in motor skills possessed by children with DCD decrease their participation in sports and regular physical activities.9 In addition, children with DCD report more difficulties with self-care, which can interfere with their participation at school, on the playground, and at home,10 which in turn can cause social isolation that decreases their sense of self-worth.11Low self-esteem is only one of the factors that can lead to increased symptoms of anxiety and depression.12 Anxiety is defined as “an emotion characterized by feelings of tension, worried thoughts, and physical changes like increased blood pressure”,1 while stressful life events predict periods of depression,13, 14 of which – amongst others – symptoms of reduced interest or pleasure in activities previously enjoyed, and delayed psychomotor skills are presented. Considered a multifactorial disorder, the etiology is affected by the genetic and environmental context, which can influence the normal cycle of development in children.15 The present study aimed at analyzing data regarding symptoms of anxiety and depression from screening tests, which signal the presence of more anxious or depressed feelings that meet the clinical criteria of a disorder.16Missiuna et al.12 studied children who had
```

### Paper 11/44 — `P-7DFF9A642D`
- **paper_id:** `P-7DFF9A642D`
- **Title:** "It feels as though I need to exert more effort than others": the experience of daily participation of young adults with developmental coordination disorder (DCD) - a qualitative study
- **Authors:** Zaguri-Vittenberg S, Weintraub N, Tal-Saban M (2024) · **Venue:** Disability and rehabilitation
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose Participation difficulties among adults with developmental coordination disorder (DCD) have been documented. However, little attention has been given to the subjective aspects of participation, also called occupational experience, including feeling during engagement in activities and their meaning. This study aimed to explore the occupational experience of young adults with DCD. Materials and methods Informed by the phenomenological approach, we conducted semi-structured interviews with 10 young adults with DCD. Findings Three themes emerged: (1) Complexity of occupational experience; describes the motives for participation, with variations in experience across activities and individuals. Participants engage in activities that provide them with pleasure and fulfillment, while other activities require constant effort and cause stress and shame; (2) The role of internal factors; illustrates the influence of poor motor and organizational/planning skills, self-acceptance; and utilizing strategies on the participants' occupational experience; and (3) The role of the social environment; reveals the participants' dual perception of their environment - as a source of criticism as well as a source of support. Conclusions Individuals with DCD may benefit from intervention during young adulthood to enhance their well-being. The interventions should target their subjective occupational experiences in addition to their objective performance difficulties, by enhancing their psycho-social resources.
```

### Paper 12/44 — `P-E0B3A3AE26`
- **paper_id:** `P-E0B3A3AE26`
- **Title:** Children and young people's experiences of living with developmental coordination disorder/dyspraxia: A systematic review and meta-ethnography of qualitative research
- **Authors:** O'Dea Á, Stanley M, Coote S, Robinson K (2021) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background To date services for children with Developmental Coordination Disorder (DCD) have not been informed by the perspective of children with DCD. This study aimed to synthesise the findings of discrete qualitative studies reporting the lived experiences views and preferences of children and young with DCD using a meta-ethnographic approach to develop new conceptual understandings. Methods A systematic search of ten databases; Academic Search Complete, AMED, CINAHL, ERIC, MEDLINE, PsychArticles, PsychInfo, EMBASE, SPORTDiscus, and Web of Science, was conducted between March and April 2019, and updated in early June 2020. Meta-ethnography, following the method described by Noblit and Hare was used to synthesise included studies. The Joanna Briggs Institute Checklist was used to appraise all included papers. PROSPERO registration number CRD42019129178. Results Fifteen studies met the inclusion criteria. Meta-ethnographic synthesis produced three themes; a) 'It's harder than it should be': Navigating daily activities b) Fitting in, and c) 'So what? I drop things': Strategies and supports to mitigate challenges. Children with DCD describe a mismatch between their abilities and performance norms for daily activities that led to a cascade of negative consequences including negative self-appraisal, bullying and exclusion. In the face of these difficulties children described creative and successful strategies they enacted and supports they accessed including; assistance from others (parents, friends and teachers), focusing on their strengths and talents, accepting and embracing their difference, adopting a "just do it" attitude, setting personal goals, self-exclusion from some social activities, using humour or sarcasm, viewing performance expectations as a social construct, and enjoying friendships as a forum for fun, acceptance and protection against exclusion. Conclusion Service provision for children and young people with DCD should address the social and attitudinal environments, focus on friendship and social inclusion and address stigma-based bullying particularly within the school environment. Furthermore, practitioners should identify and foster children's own strategies for navigating daily life activities with DCD. The identified themes resonate with contemporary disability theory and the International Classification of Functioning. The social and attitudinal environmental context of children and young people with DCD profoundly influences their experiences. Future intervention development and service provision for children and young people with DCD should consider opportunities to address social and attitudinal environmental factors.
```

### Paper 13/44 — `P-A533F37BB1`
- **paper_id:** `P-A533F37BB1`
- **Title:** Attentional and executive functions in children and adolescents with developmental coordination disorder and the influence of comorbid disorders: A systematic review of the literature
- **Authors:** Lachambre C, Proteau-Lemieux M, Lepage JF, Bussières EL et al. (2021) · **Venue:** PloS one
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 33 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Developmental coordination disorder (DCD) is a neurodevelopmental disorder affecting primarily motor skills, but attentional and executive impairments are common in affected individuals. Moreover, the presence of neurodevelopmental comorbidities is frequent in this population, which certainly influences the cognitive profile of the children concerned. Previous studies have reported deficits in visuospatial/nonverbal and planning tasks. This systematic review of the literature aims to determine if impairments can be found in other attentional and executive functions as well. The type of cognitive tasks, the tasks' modality (verbal/nonverbal), and the influence of comorbid disorders on attentional and executive profiles are systematically considered. Forty-one studies were identified through the PubMed/Medline and PsycINFO databases according to pre-established eligibility criteria. The results reveal weaknesses in inhibitory control, working memory, planning, nonverbal fluency, and general executive functioning in children with DCD. The presence of comorbid disorders seemingly contributes to the verbal working memory difficulties findings. This review contributes to a better understanding of the cognitive impairments in DCD and of the needs of children with this disorder, allowing to optimize practitioners' therapeutic interventions.
```

### Paper 14/44 — `P-36ABBDC5BD`
- **paper_id:** `P-36ABBDC5BD`
- **Title:** Cognitive and neuroimaging findings in developmental coordination disorder: new insights from a systematic review of recent research
- **Authors:** Wilson PH, Smits-Engelsman B, Caeyenberghs K, Steenbergen B et al. (2017) · **Venue:** Developmental medicine and child neurology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 148 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aim To better understand the neural and performance factors that may underlie developmental coordination disorder (DCD), and implications for a multi-component account. Method A systematic review of the experimental literature published between June 2011 and September 2016 was conducted using a modified PICOS (population, intervention, comparison, outcomes, and study type) framework. A total of 106 studies were included. Results Behavioural data from 91 studies showed a broad cluster of deficits in the anticipatory control of movement, basic processes of motor learning, and cognitive control. Importantly, however, performance issues in DCD were often shown to be moderated by task type and difficulty. As well, we saw new evidence of compensatory processes and strategies in several studies. Neuroimaging data (15 studies, including electroencephalography) showed reduced cortical thickness in the right medial orbitofrontal cortex and altered brain activation patterns across functional networks involving prefrontal, parietal, and cerebellar regions in children with DCD than those in comparison groups. Data from diffusion-weighted magnetic resonance imaging suggested reduced white matter organization involving sensorimotor structures and altered structural connectivity across the whole brain network. Interpretation Taken together, results support the hypothesis that children with DCD show differences in brain structure and function compared with typically developing children. Behaviourally, these differences may affect anticipatory planning and reduce automatization of movement skill, prompting greater reliance on slower feedback-based control and compensatory strategies. Implications for future research, theory development, and clinical practice are discussed.
```

### Paper 15/44 — `P-A1DFF66892`
- **paper_id:** `P-A1DFF66892`
- **Title:** Automated human-level diagnosis of dysgraphia using a consumer tablet
- **Authors:** Asselborn T, Gargot T, Kidziński Ł, Johal W et al. (2018) · **Venue:** NPJ digital medicine
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (dysgraphia) with secondary mention)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 40 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The academic and behavioral progress of children is associated with the timely development of reading and writing skills. Dysgraphia, characterized as a handwriting learning disability, is usually associated with dyslexia, developmental coordination disorder (dyspraxia), or attention deficit disorder, which are all neuro-developmental disorders. Dysgraphia can seriously impair children in their everyday life and require therapeutic care. Early detection of handwriting difficulties is, therefore, of great importance in pediatrics. Since the beginning of the 20th century, numerous handwriting scales have been developed to assess the quality of handwriting. However, these tests usually involve an expert investigating visually sentences written by a subject on paper, and, therefore, they are subjective, expensive, and scale poorly. Moreover, they ignore potentially important characteristics of motor control such as writing dynamics, pen pressure, or pen tilt. However, with the increasing availability of digital tablets, features to measure these ignored characteristics are now potentially available at scale and very low cost. In this work, we developed a diagnostic tool requiring only a commodity tablet. To this end, we modeled data of 298 children, including 56 with dysgraphia. Children performed the BHK test on a digital tablet covered with a sheet of paper. We extracted 53 handwriting features describing various aspects of handwriting, and used the Random Forest classifier to diagnose dysgraphia. Our method achieved 96.6% sensibility and 99.2% specificity. Given the intra-rater and inter-rater levels of agreement in the BHK test, our technique has comparable accuracy for experts and can be deployed directly as a diagnostics tool.

INTRODUCTION:
Despite a broad use of laptops and tablets in schools, handwriting remains an important skill to be acquired during childhood education as it is the basis of core educational activities, such as taking notes, composition, and self-expression.1–3 Handwriting is a complex task as it involves attentional, perceptual, linguistic, and fine motor skills.4–6 That is why, even in normally developing children, learning handwriting spans a period of 10 years, between the ages of 5 (preschool) and 15.7,8 During this time, handwriting evolves initially on a qualitative level (legibility) and then on a quantitative level (speed).9–11Even with correct training, between 5 and 34% of children never master handwriting.11,12 With the rising cognitive demand of school work as they progress through school, these children quickly face more general difficulties. As they encounter trouble automatizing their handwriting, they cannot handle simultaneous tasks, such as grammar, spelling, and composition. This leads to an increase in fatigue and decreases in cognitive performance and self-esteem.13–16 Hence, it is of prime importance to detect and remediate any handwriting difficulties as early as possible.5,17The most established and adopted classification of dysgraphia was proposed by Deuel.18 Deuel distinguishes three sub-types of this disorder: (1) dyslexic dysgraphia, which appears when spontaneously written text is illegible while the copy of a written text is relatively preserved; (2) spatial dysgraphia, which is due to a defect in the understanding of space and characterized by illegible writing, whether spontaneously produced or copied, while handwriting velocity remains normal; and (3) motor dysgraphia, which appears when both spontaneously written and copied text may be illegible, reflecting motor impairments. In this type of dysgraphia, the handwriting velocity as well as the drawing are abnormal.Many quantitative tests have been proposed to evaluate penmanship. Most quantitative methods assess handwriting according to several predefined, specific criteria. Experts then grade these criteria and add up the sub-scores. A number of tests using this principle have been developed for different alphabets. Most of the tests which assess dysgraphia are based on a copying task (see Table 1), meaning that dyslexic dysgraphia cannot be detected using these tests.Table 1Overview of the different test
```

### Paper 16/44 — `P-B57EBF6107`
- **paper_id:** `P-B57EBF6107`
- **Title:** Do video game interventions improve motor outcomes in children with developmental coordination disorder? A systematic review using the ICF framework
- **Authors:** Mentiplay BF, FitzGerald TL, Clark RA, Bower KJ et al. (2019) · **Venue:** BMC pediatrics
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `systematic_review` | **Citations:** 30 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundChildren with developmental coordination disorder (DCD) experience a range of difficulties that can potentially limit their academic, social and physical ability. Recent research has developed interventions that aim to improve motor outcomes in a variety of paediatric cohorts using video gaming equipment. Therefore, we aimed to systematically review the literature on virtual reality or video game interventions that aim to improve motor outcomes in children with DCD.MethodsSeven databases were searched for studies using the following criteria: a) virtual reality or video game based intervention; b) children with DCD; and c) motor outcomes relating to body structure and function, activity or participation. Data were extracted relating to study design, participant characteristics, details of the intervention, outcome measures, results, and feasibility/adherence.ResultsFifteen articles were included for review, including eight randomised controlled trials. No studies used virtual reality equipment, with all interventions using video games (Nintendo Wii in 12/15 articles). Mixed effects of video game intervention on outcome were found, with conflicting evidence across studies. Studies that reported on feasibility found most children enjoyed and adhered to the video game interventions.ConclusionsThis review found limited evidence for the effectiveness of video game interventions for children with DCD to improve motor outcomes due to limitations in the research including low sample sizes and low to moderate methodological quality. Further research is needed to determine the effect of video game or virtual reality interventions on motor outcomes in children with DCD.Protocol registrationThe protocol for this systematic review can be found on PROSPERO (CRD42017064427).Electronic supplementary materialThe online version of this article (10.1186/s12887-018-1381-7) contains supplementary material, which is available to authorized users.

BACKGROUND:
Developmental coordination disorder (DCD) is commonly reported to affect approximately 5 to 6% of the general school-aged population [1]. According to the Diagnostic and Statistical Manual for Mental Disorders, fifth edition (DSM-5) [2], DCD may be classified as a child meeting four criteria: a) motor coordination is below that expected for the child’s chronological age and intelligence level; b) the motor disorder interferes with academic achievement or activities of daily living; c) symptoms occur in the early developmental period; and d) the motor coordination is not due to a general medical condition (e.g. cerebral palsy). Children with DCD experience a range of difficulties in various domains (e.g. executive function, sensoriperceptual function, motor control of gait and posture) that can potentially limit their academic, social and physical ability [3, 4], as well as impacting upon their quality of life [5]. Previously it was thought that children with DCD would outgrow such difficulties, however evidence indicates that these impairments can continue later in life [6–9]. As such, importance is often placed on early interventions to improve motor difficulties in children with DCD.A wide range of interventions have been used to improve motor impairment in children with DCD [10–14]. Emerging technology such as virtual reality and video game equipment has been the focus of recent research. The use of virtual reality or video game based interventions can provide a unique environment for children to improve, with potential benefits over more traditional methods including increased engagement, motivation, practice and repetition of movement as well as more challenging and varied activities and instantaneous visual and auditory feedback. Recent intervention studies have examined the effect of virtual reality or video game based interventions in a range of paediatric populations [15–22]. Due to the increasing volume of research, recent reviews have been performed to determine the effect of such interventions, however, the focus has primarily been on upper limb outcomes [16, 21] or on other paediatric populations such as cerebral palsy [15, 23, 24]. One recent review has ex
```

### Paper 17/44 — `P-587DC76DD6`
- **paper_id:** `P-587DC76DD6`
- **Title:** Genome-Wide Association Study of Motor Coordination
- **Authors:** Mountford HS, Hill A, Barnett AL, Newbury DF (2021) · **Venue:** Frontiers in human neuroscience
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `genetics` | **Track:** `broad_landscape` | **Design Hint:** `genetics_gwas` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The ability to finely control our movement is key to achieving many of the educational milestones and life-skills we develop throughout our lives. Despite the centrality of coordination to early development, there is a vast gap in our understanding of the underlying biology. Like most complex traits, both genetics and environment influence motor coordination, however, the specific genes, early environmental risk factors and molecular pathways are unknown. Previous studies have shown that about 5% of school-age children experience unexplained difficulties with motor coordination. These children are said to have Developmental Coordination Disorder (DCD). For children with DCD, these motor coordination difficulties significantly impact their everyday life and learning. DCD is associated with poorer academic achievement, reduced quality of life, it can constrain career opportunities and increase the risk of mental health issues in adulthood. Despite the high prevalence of coordination difficulties, many children remain undiagnosed by healthcare professionals. Compounding under-diagnosis in the clinic, research into the etiology of DCD is severely underrepresented in the literature. Here we present the first genome-wide association study to examine the genetic basis of early motor coordination in the context of motor difficulties. Using data from the Avon Longitudinal Study of Parents and Children we generate a derived measure of motor coordination from four components of the Movement Assessment Battery for Children, providing an overall measure of coordination across the full range of ability. We perform the first genome-wide association analysis focused on motor coordination ( N = 4542). No single nucleotide polymorphisms (SNPs) met the threshold for genome-wide significance, however, 59 SNPs showed suggestive associations. Three regions contained multiple suggestively associated SNPs, within five preliminary candidate genes: IQSEC1 , LRCC1 , SYNJ2B2 , ADAM20 , and ADAM21 . Association to the gene IQSEC1 suggests a potential link to axon guidance and dendritic projection processes as a potential underlying mechanism of motor coordination difficulties. This represents an interesting potential mechanism, and whilst further validation is essential, it generates a direct window into the biology of motor coordination difficulties. This research has identified potential biological drivers of DCD, a first step towards understanding this common, yet neglected neurodevelopmental disorder.
```

### Paper 18/44 — `P-525C9584B5`
- **paper_id:** `P-525C9584B5`
- **Title:** A transdiagnostic approach to neurodiversity in a representative population sample: The N+ 4 model
- **Authors:** Apperly IA, Lee R, van der Kleij SW, Devine RT (2024) · **Venue:** JCPP advances
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Transdiagnostic / cross-disorder study covering multiple conditions)
- **Discipline Hint:** `lived_experience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 22 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The concept of neurodiversity draws upon scientific research, and lessons from practice and lived experience to suggest new ways of thinking about neurodevelopmental conditions. Among the formative observations are that characteristics associated with neurodevelopmental conditions are part of a "broader phenotype" of variation across the whole population, and that there appear to be "transdiagnostic" similarities as well as differences in these characteristics. These observations raise important questions that have implications for understanding diversity in neurodevelopmental conditions and in neurocognitive phenotypes across the whole population. Method The present work examines broader phenotypes using seven widely used self-report assessments of traits associated with autism, ADHD, dyslexia, Developmental Coordination Disorder/dyspraxia, tic disorders/Tourette's, cortical hyperexcitability associated with subclinical epilepsy, and sensory sensitivities. A representative sample of 995 adults (aged 17-77) in the UK completed self-report measures of neurodiversity, wellbeing, generalized anxiety, and depression, and cognitive abilities (nonverbal intelligence and executive functioning). Results We used confirmatory factor analysis to test whether variation and covariation was better characterized (1) by traditional diagnostic labels, or (2) transdiagnostically according to similarities in functions, behaviours, or phenomena. Results indicated that neurodiversity characteristics were best explained using a bifactor model with one general "N" factor and four condition-specific factors. Conclusion This was the largest examination to date of the factor structure of broader phenotypes relevant to neurodevelopmental conditions. It provides critical benchmark data, and a framework approach for asking systematic questions about the structure of neurocognitive diversities seen in the whole population and in people with one or more diagnoses.
```

### Paper 19/44 — `P-30BAFC5741`
- **paper_id:** `P-30BAFC5741`
- **Title:** Prevalence of developmental coordination disorder using the DSM-IV at 7 years of age: a UK population-based study
- **Authors:** Lingam R, Hunt L, Golding J, Jongmans M et al. (2009) · **Venue:** Pediatrics
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 251 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To calculate the prevalence of developmental coordination disorder at 7 years of age by using Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition criteria in a large UK birth cohort. Methods Cases of developmental coordination disorder were defined by using data from the Avon Longitudinal Study of Parents and Children, a UK birth cohort. The motor coordination of >7000 children was assessed by using tests that measured manual dexterity, ball skills, and balance. The 5th percentile of the derived Avon Longitudinal Study of Parents and Children coordination impairment score was used to define severe motor coordination difficulties. Data from national handwriting tests and an activities-of-daily-living scale quantified the impact of poor coordination on daily life. Children with known neurologic conditions or an IQ of Results Complete data were available from 6990 children aged 7 to 8 years who attended the coordination session and completed the writing test or activities-of-daily-living scale. One hundred nineteen children met criteria for developmental coordination disorder, resulting in a prevalence of 17 of 1000 children at a mean age of 7.5 years (SD: 2.9 months). An additional 222 children were considered as having "probable developmental coordination disorder" by using broader cut-offs for coordination testing and activities of daily living. There was an increased risk of developmental coordination disorder in families from lower socioeconomic backgrounds, in children with a birth weight of Conclusions This is the first study to use strict criteria to define the prevalence of developmental coordination disorder in a representative cohort of UK children. A prevalence of 1.7% is lower than studies that have not taken into account the impact of poor motor coordination on daily living but indicates that poor coordination is an important, and often hidden, cause of disability in childhood.
```

### Paper 20/44 — `P-BD5CE36208`
- **paper_id:** `P-BD5CE36208`
- **Title:** Awareness and knowledge of developmental coordination disorder: A survey of caregivers, teachers, allied health professionals and medical professionals in Australia
- **Authors:** Hunt J, Zwicker JG, Godecke E, Raynor A (2021) · **Venue:** Child: care, health and development
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `public_health` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background To allow for accurate and timely diagnosis of developmental coordination disorder (DCD) key stakeholders must be familiar with and be able to identify features of this disorder. No studies to date have investigated the awareness of DCD among key stakeholders in Australia. Methods An online survey was complete by 494 Australian participants: primary caregivers (n = 153), teachers (n = 149), allied health professionals (n = 165) and medical professionals (n = 27). Results DCD and related terms were among the least known childhood disorders. Approximately half of the sample were familiar with the term DCD but every stakeholder group were more familiar with the term dyspraxia. Allied health professionals demonstrated greater knowledge of the features of DCD, particularly motor features. Every stakeholder group showed poor recognition of the social and psychological effects of DCD. A relatively low percentage of allied health (53%) and medical (33%) professionals reported they had identified or diagnosed DCD and less than 20% of these felt that the DSM-5 contained adequate information to make a DCD diagnosis. Most teachers (82%) believed they should play a role in identifying early warning signs of this disorder, and 80% believed there are children in the school system who were labelled as lazy or defiant when they have motor skills impairments. Primary caregivers were supportive of a diagnosis of DCD being provided; however, only 16% were confident that a physician would provide an accurate and timely diagnosis. Conclusion Key stakeholders play a unique and important role in the identification of children with DCD. Though most participants acknowledge the role that they play, all stakeholder groups demonstrated poor familiarity with the term DCD and low levels of knowledge about the features of this disorder. Improved familiarity and knowledge of the disorder is needed for access to appropriate services and improved long-term outcomes for this condition.
```

### Paper 21/44 — `P-55DDD2022C`
- **paper_id:** `P-55DDD2022C`
- **Title:** Motor Skill Interventions in Children With Developmental Coordination Disorder: A Systematic Review and Meta-Analysis
- **Authors:** Yu JJ, Burnett AF, Sit CH (2018) · **Venue:** Archives of physical medicine and rehabilitation
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 93 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives To determine the characteristics and effectiveness of motor skill interventions in children with developmental coordination disorder (DCD) and to identify potential moderators of training effects using meta-analysis. Data sources A search was conducted in 6 databases (CINAHL Plus, Cochrane Library, Embase, ERIC, PsycINFO, and PubMed) for articles published between 1995 and August 2017 using search items which were grouped into 3 components (motor skill interventions, DCD, and age group of interest). Study selection Studies were included if they recruited children 3 to 17 years of age with DCD, reported performance of motor-related skills as outcomes, were published in peer-reviewed journals, and were written in English. Qualitative synthesis was conducted for all included studies. Quantitative synthesis (meta-analysis) was only conducted for studies using a (quasi) randomized controlled trial design. Data extraction Methodology, participant characteristics, intervention components, outcomes, and statistically significant training effects of each included study were extracted. Data synthesis Sixty-six studies met the inclusion criteria with 18 of the studies eligible for meta-analysis. Motor performance and cognitive, emotional, and other psychological factors were the most common outcomes. Other 3 outcome categories included perceptions and/or satisfaction regarding the children's improvement from significant others, physical fitness, and physical activity and participation. Immediate and moderate training effects were found for motor performance (Hedges g=.63; 95% confidence interval [CI], .31-.94; P Conclusions Motor skill interventions are effective in improving motor competence and performance on cognitive, emotional, and other psychological aspects in children with DCD in the short term. These effects are more robust in interventions using a large training dose and a practicing schedule of high frequency.
```

### Paper 22/44 — `P-09946C900C`
- **paper_id:** `P-09946C900C`
- **Title:** Balance control in individuals with developmental coordination disorder: A systematic review and meta-analysis
- **Authors:** Verbecque E, Johnson C, Rameckers E, Thijs A et al. (2021) · **Venue:** Gait & posture
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 45 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Although it is recognized that the majority of children with developmental coordination disorder (DCD) have balance deficits, comprehensive insights into which balance domains are affected, are still lacking in literature. Research question To what extent is balance control deficient in individuals with DCD compared to controls? Methods Pubmed, Scopus and Web of Science were systematically searched. Risk of bias was assessed with the Scottish Intercollegiate Guidelines Network checklist for case-control studies. Mean and standard deviations characterizing balance control were extracted to calculate standardized mean differences (SMD) and pooled, if possible, using Review Manager. Results The results of 31 studies (1152 individuals with DCD, 1103 typically developing (TD) peers, mean age 10.4 years old) were extracted of which 17 were used for meta-analysis. The mean SMD for the balance subscale of the Movement Assessment Battery for Children was 1.63 (pooled 95 %CI =[1.30;1.97]), indicating children with DCD to perform significantly poorer than their TD peers. Force plate studies also revealed that children with DCD present with a larger sway path during bipedal stance with eyes closed (pooled mean SMD = 0.55; 95 %CI=[0.32;0.78]). Children with DCD tend to have direction-specific limited stability limits and task-independent delayed onset of anticipatory postural adjustments. Interpretation Children with DCD perform poorer on different domains of balance compared to TD peers. Future research should focus on comprehensive balance assessment in these children, preferably using a longitudinal design.
```

### Paper 23/44 — `P-6F6B40F68F`
- **paper_id:** `P-6F6B40F68F`
- **Title:** Mysteries and mazes: parents' experiences of children with developmental coordination disorder
- **Authors:** Missiuna C, Moll S, Law M, King S et al. (2006) · **Venue:** Canadian journal of occupational therapy. Revue canadienne d'ergotherapie
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 75 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Children with Developmental Coordination Disorder (DCD) represent 5 to 6% of the school-aged population and are often seen by occupational therapists in the school system. Although a family-centred approach has been identified as best practice in pediatric care, the perspective of parents is often overlooked both in research and in practice. Purpose and method In this study, a qualitative, phenomenological approach was adopted to explore the insights and experiences of 13 parents of children with DCD. Each parent participated in two in-depth interviews and completed a set of questionnaires. Results Analysis of the study findings led to three primary themes that captured the experience of parents as they attempted to understand and get help for their child. The theme of unravelling the mystery highlights parents' impressions of their child's difficulties. The second theme of negotiating the maze refers to the many pathways followed by families as they sought to affirm their perceptions and obtain services for their child and the final theme of parenting dilemmas underscores some of the common challenges faced by parents in trying to deal with their child's limitations. Practice implications For occupational therapists, the study findings illustrate the importance of focusing on occupational performance issues for children with DCD, facilitating the understanding of parents, and the need for early intervention.
```

### Paper 24/44 — `P-86E70E5A55`
- **paper_id:** `P-86E70E5A55`
- **Title:** Relationships between motor skills and executive functions in developmental coordination disorder (DCD): A systematic review
- **Authors:** Fogel Y, Stuart N, Joyce T, Barnett AL (2023) · **Venue:** Scandinavian journal of occupational therapy
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Individuals with developmental coordination disorder (DCD) experience motor skill and executive function (EF) difficulties that challenge their daily activities. Aim/objective This systematic review aims to provide an in-depth analysis of the relationships between motor skills and EFs in studies among individuals with DCD. Material and methods We conducted a systematic search of eight electronic databases for articles (published 1994-2021) reporting on quantitative studies that estimated relationships between motor skills and EFs when assessing children, adolescents and adults with DCD. Motor skills and EFs were assessed via reliable and validated assessment tools. Two reviewers independently screened the articles. We evaluated the quality of the selected articles according to EPHPP guidelines and the methodological quality of the assessments from these studies using the COSMIN checklist and reported results following the PRISMA-P checklist. This systematic review was registered in PROSPERO (CRD42019124578). Results A total of 30,808 articles were screened. Eleven articles met the inclusion criteria and were reviewed. Findings from nine studies demonstrated weak to strong correlations between aspects of motor skills and EFs. Conclusions and significance Limited evidence supports the relationships between motor skills and EFs among individuals with DCD. Occupational therapists should consider the possibility of this relationship and give more consideration to these components when planning intervention for individuals with DCD.
```

### Paper 25/44 — `P-CAEAED9C85`
- **paper_id:** `P-CAEAED9C85`
- **Title:** Efficacy of interventions to improve motor performance in children with developmental coordination disorder: a combined systematic review and meta-analysis
- **Authors:** Smits-Engelsman BC, Blank R, van der Kaay AC, Mosterd-van der Meijs R et al. (2013) · **Venue:** Developmental medicine and child neurology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 208 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aim The aim of this study was to review systematically evidence about the efficacy of motor interventions for children with developmental coordination disorder (DCD), and to quantify treatment effects using meta-analysis. Method Included were all studies published between 1995 and 2011 that described a systematic review, (randomized) clinical trial, or crossover design about the effect of motor intervention in children with DCD. Studies were compared on four components: design, methodological quality, intervention components, and efficacy. Twenty-six studies met the inclusion criteria for the review. Interventions were coded under four types: (1) task-oriented intervention, (2) traditional physical therapy and occupational therapy, (3) process-oriented therapies, and (4) chemical supplements. For the meta-analysis, effect sizes were available for 20 studies and their magnitude (weighted Cohen's d [d(w) ]) was compared across training types. Results The overall effect size across all intervention studies was d(w) =0.56. A comparison between classes of intervention showed strong effects for task-oriented intervention (d(w) =0.89) and physical and occupational therapies (d(w) =0.83), whereas that for process-oriented intervention was weak (d(w) =0.12). Of the chemical supplements, treatment with methylphenidate was researched in three studies (d(w) =0.79) and supplementation of fatty acids plus vitamin E in one study (no effect). The post hoc comparison between treatment types showed that the effect size of the task-oriented approach was significantly higher than the process-oriented intervention (p=0.01) and comparison (p=0.006). No significant difference in the magnitude of effect size between traditional physical and occupational therapy approaches and any of the other interventions emerged. Interpretation In general, intervention is shown to produce benefit for the motor performance of children with DCD, over and above no intervention. However, approaches from a task-oriented perspective yield stronger effects. Process-oriented approaches are not recommended for improving motor performance in DCD, whereas the evidence for chemical supplements for children with DCD is currently insufficient for a recommendation.
```

### Paper 26/44 — `P-ECDB382404`
- **paper_id:** `P-ECDB382404`
- **Title:** The prevalence of developmental coordination disorder in children: a systematic review and meta-analysis
- **Authors:** Li H, Ke X, Huang D, Xu X et al. (2024) · **Venue:** Frontiers in pediatrics
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `meta_analysis` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose The aim of the study was to synthesize previous evidence and clarify the prevalence of developmental coordination disorder (DCD) in children by meta-analysis. Methods A comprehensive computerized search of databases, including PubMed, Embase, Web of Science, The Cochrane Library, CINAHL, and PsycINFO databases, was conducted to identify relevant national and international articles published before 18 December 2023 on DCD prevalence in children. The meta-analysis of prevalence was conducted using Stata 18.0. Results A total of 18 papers involving 31,203 patients were included. The prevalence of children with DCD was found to be 5%. A subgroup analysis showed that prevalence was 7% [95% confidence interval (CI) 4%-10%] and 4% (95% CI 3%-7%) for boys and girls, respectively; 4% (95% CI 2%-8%), 2% (95% CI 2%-2%), and 6% (95% CI 3%-10%) in Asia, Europe, and North America, respectively; and 18% (95% CI 8%-31%) and 6% (95% CI 4%-7%) for preterm ( Conclusion In this study, we found that the prevalence of children with DCD in the general population was 5% and that preterm infants ( Systematic review registration https://www.crd.york.ac.uk/, Identifier (CRD42024503320).
```

### Paper 27/44 — `P-14E00247C7`
- **paper_id:** `P-14E00247C7`
- **Title:** The genetics of autism spectrum disorders and related neuropsychiatric disorders in childhood
- **Authors:** Lichtenstein P, Carlström E, Råstam M, Gillberg C et al. (2010) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (autism spectrum disorder) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 465 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Autism spectrum disorders are considered to be among the most heritable mental disorders, a notion based on surprisingly sparse data from small clinical studies. Population-based studies of the heritability of other neuropsychiatric disorders and comorbidities among them have also been sparse. The authors sought to address both of these issues. Method Parents of all Swedish 9- and 12-year-old twin pairs born between 1992 and 2000 (N=10,895) were interviewed regarding autism spectrum disorders and associated conditions (response rate, 80%). Concordance rates and structural equation modeling were used for evaluating causes for familial aggregation and overlap between conditions. Results Monozygotic twins had higher concordance rates than dizygotic twins for autism spectrum disorders, attention deficit hyperactivity disorder (ADHD), developmental coordination disorder, and tic disorder. Genetic effects accounted for 80% (95% CI=29-91) of the variation in liability for autism spectrum disorders, 79% (95% CI=61-88) for ADHD, 70% (95% CI=35-83) for developmental coordination disorder, and 56% (95% CI=37-68) for tic disorder. Among monozygotic co-twins of children with autism spectrum disorders, the probability of having a diagnosis of ADHD was 44%, compared with 15% for dizygotic co-twins. Differences in cross-disorder effects between monozygotic and dizygotic twins were observed for most other comorbidities, and substantial proportions of the genetic variance for autism spectrum disorders was shared with each of the other disorders. Conclusions Different neuropsychiatric disorders seem to have a common genetic etiology, suggesting caution in the use of diagnostic entities and proband status in efforts to uncover genes predisposing to autism spectrum disorders.
```

### Paper 28/44 — `P-BAD222A1D8`
- **paper_id:** `P-BAD222A1D8`
- **Title:** Natural outcome of ADHD with developmental coordination disorder at age 22 years: a controlled, longitudinal, community-based study
- **Authors:** Rasmussen P, Gillberg C (2000) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 398 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective There is a need for controlled longitudinal studies in the field of attention disorders in the general population. Method In a community-based follow-up study, 55 of 61 subjects aged 22 years, who had attention-deficit/hyperactivity disorder (ADHD) with and without comorbid developmental coordination disorder (DCD) at initial workup at age 7 years, were compared, on a multitude of outcome variables, with 46 of 51 age-matched subjects without such diagnoses. None of the subjects had received stimulant treatment. Psychiatrists performing the follow-up study were blind to original diagnostic group status. Results In the ADHD/DCD group 58% had a poor outcome compared with 13% in the comparison group (p Conclusions Childhood ADHD and DCD appears to be a most important predictor of poor psychosocial functioning in early adulthood. It would seem appropriate to screen for such disorders in schools and clinics so that therapies may be started early.
```

### Paper 29/44 — `P-6701E400C8`
- **paper_id:** `P-6701E400C8`
- **Title:** Awareness about developmental coordination disorder
- **Authors:** Steenbergen B, Valtr L, Dunford C, Prunty M et al. (2024) · **Venue:** Frontiers in public health
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `public_health` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 19 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The present paper is designed to promote awareness of DCD outside the academic world. With a prevalence of 5-6% it is one of the most common disorders of child development. It is therefore surprising that so little is known about it among professionals in child healthcare and education. Parents have expressed frustration about this lack of awareness, including the general public. The general aim of this paper was to describe those critical aspects of DCD that will promote awareness.
```

### Paper 30/44 — `P-FAF18FF9B2`
- **paper_id:** `P-FAF18FF9B2`
- **Title:** A pilot trial of a cognitive treatment for children with developmental coordination disorder
- **Authors:** Miller LT, Polatajko HJ, Missiuna C, Mandich AD et al. (2001) · **Venue:** Human movement science
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 104 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This pilot study compared a new treatment approach, the Cognitive Orientation to daily Occupational Performance (CO-OP) to the Contemporary Treatment Approach (CTA) to treating children with Developmental Coordination Disorder (DCD). CO-OP emphasises problem-solving strategies and guided discovery of child and task specific strategies. CTA encompasses a variety of approaches, such as neuromuscular, multi-sensory, and biomechanical, focusing on motor aspects of skill acquisition. Twenty children with a mean age of 9.05 years (S.D. = 1.23) participated in the study. All children had normal intelligence, scored below the 15th percentile on a standardised test of motor ability, and demonstrated motor difficulties significant enough to warrant referral for treatment. Pre- and post-measures included the Canadian Occupational Performance Measure (COPM), the Vineland Adaptive Behavior Scales (VABS), the Bruininks-Oseretsky Test of Motor Proficiency (BOTMP), the Developmental Test of Visual-Motor Integration-Revised (VMI), the motor items of the Self-Perception Profile for Children (SPPC), and the Performance Quality Rating Scale (PQRS). In both groups, treatment goals were child-chosen. Both treatments lead to improved COPM self-ratings of performance and satisfaction; however, improvements in the CO-OP group were greater than those in the CTA group. These results were paralleled by PQRS scores, and the Motor scores on the VABS, but not on the BOTMP measures. This outcome still needs replication as no control group was involved and because of the occurrence of pre-treatment differences between the CO-OP and CTA groups on relevant measures. Follow-up data indicated that children who received CO-OP tended to experience greater long-term maintenance of their motor goals and acquired strategies; follow-up parent-report rated CO-OP treatment as more useful than CTA treatment. Self-report, observer report, standardised assessment, and follow-up all demonstrated the effectiveness of the CO-OP approach, supporting the use of CO-OP and suggesting further investigation of this new cognitive intervention.
```

### Paper 31/44 — `P-23946AECC6`
- **paper_id:** `P-23946AECC6`
- **Title:** Evaluating the evidence for motor-based interventions in developmental coordination disorder: A systematic review and meta-analysis
- **Authors:** Smits-Engelsman B, Vinçon S, Blank R, Quadrado VH et al. (2018) · **Venue:** Research in developmental disabilities
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 133 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background As part of the process of creating an update of the clinical practice guidelines for developmental coordination disorder (DCD) (Blank, Smits-Engelsman, Polatajko, & Wilson, 2012), a systematic review of intervention studies, published since the last guidelines statement was conducted. Aim The aim of this study was to 1) systematically review the evidence published from January 2012 to February 2017 regarding the effectiveness of motor based interventions in individuals with DCD, 2) quantify treatment effects using a meta-analysis, 3) examine the available information on different aspects of delivery including use of group intervention, duration and frequency of therapy, and 4) identify gaps in the literature and make recommendations for future intervention research. Method An electronic search of 5 databases (PubMed, Embase, Pedro, Scopus and Cochrane) was conducted for studies that evaluated motor-based interventions to improve performance for individuals with DCD. Results Thirty studies covering 25 datasets were included, 19 of which provided outcomes on standardized measures of motor performance. The overall effect size (Cohen's d) across intervention studies was large (1.06), but the range was wide: for 11 interventions, the observed effect was large (>0.80), in eight studies moderate (>0.50), and in five it was small or negligible ( Conclusion Results showed that activity-oriented and body function oriented interventions can have a positive effect on motor function and skills. However, given the varied methodological quality and the large confidence intervals of some studies, the results should be interpreted with caution.
```

### Paper 32/44 — `P-7F7790A63C`
- **paper_id:** `P-7F7790A63C`
- **Title:** The experiences of foundation doctors with dyspraxia: a phenomenological study
- **Authors:** Walker E, Shaw SCK, Reed M, Anderson JL (2021) · **Venue:** Advances in health sciences education : theory and practice
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dyspraxia, otherwise known as Developmental Coordination Disorder (DCD), is a specific learning difficulty (SpLD). Its main difficulties manifest as problems with motor coordination, organisation, academic and social difficulties. There are now more students arriving at university with SpLDs, and, therefore, a similar rise may be expected within medical education. There has been no previous research focusing on dyspraxia in doctors. An interpretive phenomenological approach was used. Six UK foundation schools disseminated the announcements. Three participants took part in loosely structured telephone interviews regarding their experiences of undertaking medical school and foundation school with dyspraxia. These were transcribed verbatim and then thematically analysed. The themes could be split into two main categories: "Weakness and Coping Strategies" and "Perspectives of Dyspraxia". "Weakness" included: clumsiness, organisation and needing extra time. The participants focused on their "Coping Strategies" that included: Ensuring safety, adapted learning preferences and external support. "Perspectives of Dyspraxia" included: diagnosis, career choice, stigma, "normalisation" and the "difference view" or "medical deficit" view of dyspraxia. Doctors with dyspraxia often mask their difficulties through sophisticated coping strategies. These were determined and hardworking individuals who believe that their dyspraxia was a positive aspect of their identity, adopting a "difference view". They felt further education is needed about dyspraxia to change the perceived stigma. There is now a need for further research in this area.
```

### Paper 33/44 — `P-FBFF9B56AE`
- **paper_id:** `P-FBFF9B56AE`
- **Title:** Developmental coordination disorder: core sensori-motor deficits, neurobiology and etiology
- **Authors:** Gomez A, Sirigu A (2015) · **Venue:** Neuropsychologia
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 80 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Among developmental disorders, DCD is one of the least studied and less understood one (Bishop, 2010). This review summarizes the current understanding of developmental coordination disorder in neuropsychology with a focus mainly on high level sensorimotor impairments, its etiology and its neural bases. We summarize these core deficits in the framework of an influent motor control model (Blakemore et al., 2002). DCD has several environmental risk factors which probably interplay with genetic factors but those have not been sufficiently identified. High-level sensori-motor deficits are probably multifactorial in DCD and involve predictive coding deficits as well as weaknesses in perceptual and sensory integration. At the brain level, DCD is associated with impaired structure and functions within the motor network. Throughout the review we highlight exciting new findings as well as potential future lines of research to provide a more comprehensive understanding of this disorder.
```

### Paper 34/44 — `P-2B1F1456F3`
- **paper_id:** `P-2B1F1456F3`
- **Title:** Behavioral and Neuroimaging Research on Developmental Coordination Disorder (DCD): A Combined Systematic Review and Meta-Analysis of Recent Findings
- **Authors:** Subara-Zukic E, Cole MH, McGuckian TB, Steenbergen B et al. (2022) · **Venue:** Frontiers in psychology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 62 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aim The neurocognitive basis of Developmental Coordination Disorder (DCD; or motor clumsiness) remains an issue of continued debate. This combined systematic review and meta-analysis provides a synthesis of recent experimental studies on the motor control, cognitive, and neural underpinnings of DCD. Methods The review included all published work conducted since September 2016 and up to April 2021. One-hundred papers with a DCD-Control comparison were included, with 1,374 effect sizes entered into a multi-level meta-analysis. Results The most profound deficits were shown in: voluntary gaze control during movement; cognitive-motor integration; practice-/context-dependent motor learning; internal modeling; more variable movement kinematics/kinetics; larger safety margins when locomoting, and atypical neural structure and function across sensori-motor and prefrontal regions. Interpretation Taken together, these results on DCD suggest fundamental deficits in visual-motor mapping and cognitive-motor integration, and abnormal maturation of motor networks, but also areas of pragmatic compensation for motor control deficits. Implications for current theory, future research, and evidence-based practice are discussed. Systematic review registration PROSPERO, identifier: CRD42020185444.
```

### Paper 35/44 — `P-DED390B36F`
- **paper_id:** `P-DED390B36F`
- **Title:** Developmental coordination disorder in school-aged children born very preterm and/or at very low birth weight: a systematic review
- **Authors:** Edwards J, Berube M, Erlandson K, Haug S et al. (2011) · **Venue:** Journal of developmental and behavioral pediatrics : JDBP
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 155 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective : To systematically review and synthesize the literature to document the association between infants born very preterm and/or very low birth weight (VLBW) and the presence of developmental coordination disorder (DCD) at school age. Methods : Seven databases were systematically searched. Studies were included if they examined very preterm ( Results : Sixteen articles were included, with 7 studies incorporated into 2 meta-analyses using cutoff scores of either Conclusions : Consistent across studies, DCD is more prevalent in the VLBW/very preterm population than full-term/normal birth weight control children and the general school-age population, with significantly greater odds of developing the disorder. Clinical practice should focus on early identification of and intervention for children with DCD, while research should focus on determining the mechanisms underlying DCD in the preterm population.
```

### Paper 36/44 — `P-16CA829EAB`
- **paper_id:** `P-16CA829EAB`
- **Title:** Centrotemporal sharp wave EEG trait in rolandic epilepsy maps to Elongator Protein Complex 4 (ELP4)
- **Authors:** Strug LJ, Clarke T, Chiang T, Chien M et al. (2009) · **Venue:** European journal of human genetics : EJHG
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (epilepsy) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 146 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Rolandic epilepsy (RE) is the most common human epilepsy, affecting children between 3 and 12 years of age, boys more often than girls (3:2). Focal sharp waves in the centrotemporal area define the electroencephalographic (EEG) trait for the syndrome, are a feature of several related childhood epilepsies and are frequently observed in common developmental disorders (eg, speech dyspraxia, attention deficit hyperactivity disorder and developmental coordination disorder). Here we report the first genome-wide linkage scan in RE for the EEG trait, centrotemporal sharp waves (CTS), with genome-wide linkage of CTS to 11p13 (HLOD 4.30). Pure likelihood statistical analysis refined our linkage peak by fine mapping CTS to variants in Elongator Protein Complex 4 (ELP4) in two independent data sets; the strongest evidence was with rs986527 in intron 9 of ELP4, providing a likelihood ratio of 629:1 (P=0.0002) in favor of an association. Resequencing of ELP4 coding, flanking and promoter regions revealed no significant exonic polymorphisms. This is the first report of a gene implicated in a common focal epilepsy and the first human disease association of ELP4. ELP4 is a component of the Elongator complex, involved in transcription and tRNA modification. Elongator depletion results in the brain-specific downregulation of genes implicated in cell motility and migration. We hypothesize that a non-coding mutation in ELP4 impairs brain-specific Elongator-mediated interaction of genes implicated in brain development, resulting in susceptibility to seizures and neurodevelopmental disorders.
```

### Paper 37/44 — `P-DAF4B34839`
- **paper_id:** `P-DAF4B34839`
- **Title:** Cognitive and motor function in developmental coordination disorder
- **Authors:** Wilson P, Ruddock S, Rahimi-Golkhandan S, Piek J et al. (2020) · **Venue:** Developmental medicine and child neurology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `epidemiological_cohort` | **Citations:** 44 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aim To analyse the development of motor skill and executive function in school-aged children with and without developmental coordination disorder (DCD). Method Using a longitudinal design, 186 children (86 males, 100 females) aged 6 to 11 years at Time 1 were tested over a 2-year period, 52 of whom were diagnosed with DCD at Time 1 (27 males, 25 females; mean age 8y 5mo, SD 1y 6mo) using DSM-5 criteria. The McCarron Assessment of Neuromuscular Development assessed motor status at Time 1 and at 2-year follow-up (Time 2). Executive function was assessed using a well-validated measure, the Groton Maze Learning Test. Results The DCD cohort at Time 1 had moderate incidence of executive function deficit (41%). Most importantly, at a group level, children with persisting DCD (across Times 1 and 2) also showed significantly lower levels of executive function than children with typical motor development at both time points. At an individual level, around 26% of children in this group had persisting executive function deficits relative to normal ranges of performance. Interpretation Children with persisting DCD are at significant risk of executive function issues. The combination of motor and cognitive issues as a potential risk factor in the longer-term development of children is discussed. What this paper adds Around half of children initially diagnosed with developmental coordination disorder (DCD) had the same diagnosis at 2-year follow-up. 41% of children with DCD have impaired executive function. Children with persisting DCD show poorer executive function than those with typical motor development or remitting DCD.
```

### Paper 38/44 — `P-868175B4C7`
- **paper_id:** `P-868175B4C7`
- **Title:** Rationale, design and methods for a randomised and controlled trial of the impact of virtual reality games on motor competence, physical activity, and mental health in children with developmental coordination disorder
- **Authors:** Straker LM, Campbell AC, Jensen LM, Metcalf DR et al. (2011) · **Venue:** BMC public health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `public_health` | **Track:** `critical_lived_heterodox` | **Design Hint:** `rct` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background A healthy start to life requires adequate motor development and physical activity participation. Currently 5-15% of children have impaired motor development without any obvious disorder. These children are at greater risk of obesity, musculoskeletal disorders, low social confidence and poor mental health. Traditional electronic game use may impact on motor development and physical activity creating a vicious cycle. However new virtual reality (VR) game interfaces may provide motor experiences that enhance motor development and lead to an increase in motor coordination and better physical activity and mental health outcomes. VR games are beginning to be used for rehabilitation, however there is no reported trial of the impact of these games on motor coordination in children with developmental coordination disorder. Methods This cross-over randomised and controlled trial will examine whether motor coordination is enhanced by access to active electronic games and whether daily activity, attitudes to physical activity and mental health are also enhanced. Thirty children aged 10-12 years with poor motor coordination (≤ 15th percentile) will be recruited and randomised to a balanced ordering of 'no active electronic games' and 'active electronic games'. Each child will participate in both conditions for 16 weeks, and be assessed prior to participation and at the end of each condition. The primary outcome is motor coordination, assessed by kinematic and kinetic motion analysis laboratory measures. Physical activity and sedentary behaviour will be assessed by accelerometry, coordination in daily life by parent report questionnaire and attitudes to physical activity, self-confidence, anxiety and depressed mood will be assessed by self report questionnaire. A sample of 30 will provide a power of > 0.9 for detecting a 5 point difference in motor coordination on the MABC-2 TIS scale (mean 17, sd = 5). Discussion This is the first trial to examine the impact of new virtual reality games on motor coordination in children with developmental coordination disorder. The findings will provide critical information to understand whether these electronic games can be used to have a positive impact on the physical and mental health of these children. Given the importance of adequate motor coordination, physical activity and mental health in childhood, this project can inform interventions which could have a profound impact on the long term health of this group of children. Trial registration Australia and New Zealand Clinical Trials Register (ANZCTR): ACTRN12611000400965.
```

### Paper 39/44 — `P-9432F0AC3C`
- **paper_id:** `P-9432F0AC3C`
- **Title:** Translation and Adaptation of the Adult Developmental Coordination Disorder/Dyspraxia Checklist (ADC) into Asian Uzbekistan
- **Authors:** Orifjon S, Jammatov J, Sousa C, Barros R et al. (2023) · **Venue:** Sports (Basel, Switzerland)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Developmental Coordination Disorder (DCD) is a neurodevelopmental condition that emerges in childhood and its symptoms continue through adulthood. The Adult Developmental Coordination Disorders/Dyspraxia Checklist was the first instrument used to screen adults with possible DCD. The psychometric characteristics of the Uzbek version of the scale were explored. An independent translation of the questionnaire from the original version into the Uzbek language was made. The sample comprised 301 Uzbekistan adults, aged between 17 and 42 years old (M = 20.66; SD = 2.26). Analyses were performed using R software (4.1.0). Descriptive analysis, exploratory factor analysis, and evidence of reliability in terms of internal consistency were assessed using the psych package (2.1.6), intraclass correlation coefficients were assessed using the irr package (0.84.1), and weighted Kappa were assessed using vcd package (1.4-10). To analyse the factor structure of the ADC scale, when applied to an Uzbekistan sample, exploratory factor analysis (EFA) was performed. In the Uzbek version, a one-factor structure was identified, and moderated psychometric properties were found, which makes it a possible alternative to the original scale when applied to adults. This Uzbek version reduces respondents' fatigue since it is smaller than the original one. More studies are needed to confirm the cut-off scores of this new version.
```

### Paper 40/44 — `P-66D8DF00EB`
- **paper_id:** `P-66D8DF00EB`
- **Title:** Motor-Based Interventions in Children with Developmental Coordination Disorder: A Systematic Review and Meta-analysis of Randomised Controlled Trials
- **Authors:** Gao J, Yang Y, Xu X, Huang D et al. (2025) · **Venue:** Sports medicine - open
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `meta_analysis` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Developmental coordination disorder (DCD) is a neuromotor disorder in children that is characterized by significant difficulties in fine and gross motor skills. The main interventions for children with DCD are motor-based interventions (MBI), and a large number of relevant randomized controlled trials (RCTs) have emerged in recent years, but the efficacy of different types of MBI on different outcome parameters is unclear. Therefore, the aim of this study was to assess the effectiveness of MBI on standardized motor tests, body functions, activity and participation performance, and psychosocial factors in children with DCD, and to explore the differential effects of different types of interventions (including process-oriented, task-oriented, or combined task- and process-oriented) on the above outcome parameters. Methods We conducted a systematic literature search of all studies published in PubMed, Web of Science, Embase, and the Cochrane Library up to January 31, 2024 to compile all RCTs on MBI for children with DCD. Participants in this study were children with DCD between the ages of 3 and 17, using standardised motor skills tests, body function, activity and participation performance, or psychosocial factors as study outcomes. We assessed the risk of bias for each study and the overall risk of bias using Cochrane's 'risk of bias' tool. Quantitative syntheses (meta-analyses) were conducted with effect sizes expressed as Hedges' g. Results A total of 32 studies were included in the meta-analysis. The results showed that MBI significantly improved the overall motor skills (g = 1.00, 95%CI [0.48,1.52], p Conclusions MBI demonstrates significant positive effects on enhancing standardized motor test scores, body functions, and levels of activity performance in children with DCD. However, no improvements were observed in children's participation levels, and no statistically significant effects were observed on psychosocial outcomes. Our findings further highlight the comparative effectiveness of intervention strategies. Task-oriented approaches significantly improved overall motor skills, balance, cognitive function, and activity performance, while combined task- and process-oriented strategies also enhanced overall motor skills. In contrast, given the limited number of included studies, the effects of process-oriented strategies on motor skills and activity performance, as well as the impact of combined strategies on activity performance, remain inconclusive. In conclusion, our comprehensive study suggests the preference for employing task-oriented strategies or training underlying processes within task-oriented training for children with DCD. Registration The protocol of the investigation was registered in PROSPERO (ID: CRD42024499574). Key points Motor-based interventions significantly improved standardized motor test scores, body functions, and activity performance levels in children with DCD, but no improvements were observed in participation levels or psychosocial outcomes. Task-oriented strategies were highly effective in improving motor skills, balance, cognitive function, and activity performance, while combined task- and process-oriented approaches also enhanced overall motor skills. The effects of process-oriented approaches on motor skills and activity performance, as well as the impact of combined strategies on activity performance, remain inconclusive due to the limited number of studies, emphasizing the need for further research.
```

### Paper 41/44 — `P-35C4276D32`
- **paper_id:** `P-35C4276D32`
- **Title:** Developmental coordination impairments in adulthood
- **Authors:** Cousins M, Smyth MM (2003) · **Venue:** Human movement science
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 142 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of this study was to extend the understanding of Developmental Coordination Disorder (DCD) into adulthood. We recruited 19 adults aged between 18 and 65 who had received diagnoses of DCD or dyspraxia or who self-reported as having motor impairments consistent with a history of DCD, together with age- and gender-matched controls. Participants were given tests of manual dexterity, handwriting, construction, obstacle avoidance, dynamic balance, static balance, dual task performance, ball skills, reaction time, movement time and sequencing. As a group, adults with DCD performed more poorly than controls across all tasks. Slowness and variability of movement was a pervasive feature of their performance and many individuals had considerable problems with sequencing and with dual task performance. A discriminant function analysis conducted using six performance measures correctly classified participants as car drivers or non-drivers. Adults do retain motor difficulties and these can exclude them from important activities of daily living.
```

### Paper 42/44 — `P-0DE0A6B52D`
- **paper_id:** `P-0DE0A6B52D`
- **Title:** Understanding performance deficits in developmental coordination disorder: a meta-analysis of recent research
- **Authors:** Wilson PH, Ruddock S, Smits-Engelsman B, Polatajko H et al. (2013) · **Venue:** Developmental medicine and child neurology
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Dyspraxia (DCD) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 311 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aim Developmental coordination disorder (DCD) is a significant disorder of childhood, characterized by core difficulties in learning fine and/or gross motor skills, and the attendant psychosocial problems. The aim of the meta-analysis presented here (the first on DCD since 1998) was to summarize trends in the literature over the past 14 years and to identify and describe the main motor control and cognitive deficits that best discriminate children with DCD from those without. Method A systematic review of the literature published between January 1997 and August 2011 was conducted. All available journal papers reporting a comparison between a group of children with DCD and a group of typically developing children on behavioural measures were included. Results One hundred and twenty-nine studies yielded 1785 effect sizes based on a total of 2797 children with DCD and 3407 typically developing children. Across all outcome measures, a moderate to large effect size was found, suggesting a generalized performance deficit in children with DCD. The pattern of deficits suggested several areas of pronounced difficulty, including internal (forward) modelling, rhythmic coordination, executive function, gait and postural control, catching and interceptive action, and aspects of sensoriperceptual function. Interpretation The results suggest that the predictive control of action may be a fundamental disruption in DCD, along with the ability to develop stable coordination patterns. Implications for theory development and intervention are discussed.
```

### Paper 43/44 — `P-DD6826B917`
- **paper_id:** `P-DD6826B917`
- **Title:** A trajectory of troubles: parents' impressions of the impact of developmental coordination disorder
- **Authors:** Missiuna C, Moll S, King S, King G et al. (2007) · **Venue:** Physical & occupational therapy in pediatrics
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `qualitative` | **Citations:** 135 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To explore parent perspectives regarding the early experiences of their children with Developmental Coordination Disorder (DCD). Methods A phenomenological approach was used to explore the meaning of developmental experiences for children with DCD and their families. Parents of 13 children with DCD, aged 6-14, were recruited through purposeful sampling. Parents completed two in-depth interviews, and a set of questionnaires. Transcripts and questionnaires were systematically coded to identify emergent themes. Results There was an evolution over time in the differences that parents noticed and the concerns that they had for their child. There seemed to be a progression from motor and play concerns in the early years, to self-care, academic and peer problems in middle childhood, to significant challenges with self-esteem and emotional health in later childhood. Conclusions Defining the developmental trajectory of children with DCD highlights the importance of understanding the impact of this disorder as it relates to developmental age and environmental expectations. Implications for early screening and increased awareness of health care professionals are discussed.
```

### Paper 44/44 — `P-958AB6634D`
- **paper_id:** `P-958AB6634D`
- **Title:** Developmental Coordination Disorder and Its Association With Developmental Comorbidities at 6.5 Years in Apparently Healthy Children Born Extremely Preterm
- **Authors:** Bolk J, Farooqi A, Hafström M, Åden U et al. (2018) · **Venue:** JAMA pediatrics
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Dyspraxia (DCD))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `epidemiological_cohort` | **Citations:** 87 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance There are concerns that apparently healthy extremely preterm children face a risk of developing motor impairments, such as developmental coordination disorder. Objective To evaluate the prevalence of developmental coordination disorder and associated comorbidities in a national cohort of apparently healthy children born at 22 to 26 gestational weeks, compared alongside term-born peers. Design, setting, and participants This prospective, population-based cohort study included all children who were consecutively born at 22 to 26 gestational weeks in Sweden from April 1, 2004, through March 31, 2007. At 6.5 years, 441 preterm children were evaluated alongside 371 controls. A total of 275 preterm children (62.4%) and 359 term-born children (96.8%) did not have neurodevelopmental disabilities. Motor assessments were completed for 229 of 275 preterm children (83.3%) and 344 of 359 (95.8%) term-born children, who composed the final study sample. Main outcomes and measures Developmental coordination disorder was defined as a score of the fifth percentile or lower on the Movement Assessment Battery for Children-Second Edition scale, using control group scores. Assessment tools included the Wechsler Intelligence Scale for Children-Fourth Edition, the Brown Attention-Deficit Disorder Scales, the Five to Fifteen questionnaire, and the Strengths and Difficulties questionnaire. Results Of the 229 extremely preterm children and 344 term-born controls who underwent motor assessments, 115 (50.2%) and 194 (56.4%) were boys, respectively. Developmental coordination disorder was present in 85 of 229 (37.1%) preterm children and in 19 of 344 controls (5.5%) (adjusted odds ratio [OR], 7.92; 99% CI, 3.69-17.20). When preterm children with developmental coordination disorder were compared with term-born peers, the risk was increased for total behavioral problems, internalizing, externalizing, attentional problems, hyperactivity, perceptual problems, executive dysfunction, and poor social skills, with adjusted ORs varying from 2.66 (99% CI, 1.09-6.48) for time concepts to 9.06 (99% CI, 3.60-22.8) for attentional problems (all P Conclusions and relevance Children who were born extremely preterm faced a high risk for developmental coordination disorder with associated comorbidities. Our findings support the importance of a structured follow-up of motor function, behavior, and cognition.
```
