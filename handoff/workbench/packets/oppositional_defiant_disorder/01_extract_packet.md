# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`oppositional_defiant_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/oppositional_defiant_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 12 scouted landmarks) across 13 disciplines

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

# TARGET DIAGNOSIS: Oppositional Defiant Disorder (`oppositional_defiant_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `impulse_disruptive` | **Prevalence:** ~3.3% youth (point) / ~10.2% lifetime
- **DSM-5-TR:** F91.3 | **ICD-11:** 6C90 | **HiTOP:** Antagonistic Externalizing / Internalizing Irritability
- **Summary:** Persistent irritable mood and argumentative/defiant behavior in youth; debated regarding social-contextual triggers, trauma masking, and racial/gender bias.
- **Total Corpus Surveyed:** 295 works | **Core Packet:** 44 works across 13 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 16, core_primary: 27
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Bioethics & Mental Health Law: 1, Clinical Psychology: 2, Cognitive Psychology & Science: 2, Critical Psychiatry: 2, Developmental Psychology: 4, Epidemiology: 6, Genetics & Genomics: 2, Neuroscience: 3, Philosophy of Psychiatry: 2, Psychiatry & Clinical Medicine: 15, Psychopharmacology: 2, Public Health & Policy: 1

Write ONLY the valid JSON array to: `outputs/oppositional_defiant_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-134C5CA07B`
- **paper_id:** `P-134C5CA07B`
- **Title:** Oppositional Defiant Disorder is the 21st Century Version of Drapetomania: Diagnostic Condemnation in Child Mental Health
- **Authors:** Rupinder Kaur Legha (2025) · **Venue:** PsyArXiv (OSF Preprints)
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on ODD)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Compares ODD to the discredited historical diagnosis of drapetomania. Contends that it labels defiance and resistance ascribed disproportionately to Black, Hispanic and Indigenous children, pathologising those it claims to help.
```

### Paper 2/44 — `P-971C295D7C`
- **paper_id:** `P-971C295D7C`
- **Title:** Oppositional Defiant Disorder: Cultural Factors That Influence Interpretations of Defiant Behavior and Their Social and Scientific Consequences
- **Authors:** Potter, Nancy Nyquist (2014) · **Venue:** Classifying Psychopathology: Mental Kinds and Natural Kinds, MIT Press
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on ODD)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Addresses how cultural factors shape whether behaviour is interpreted as defiant, and what follows socially and scientifically from those interpretations. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 3/44 — `P-1B988636C4`
- **paper_id:** `P-1B988636C4`
- **Title:** Contributing factors of oppositional defiant disorder: qualitative research
- **Authors:** Sharifi Esfahani, Mahmood, Farahbakhsh, Kiumars, Esmaeili, Masumeh, Salimi Bajestani, Hossein et al. (2020) · **Venue:** Journal of Psychological Science (Iran)
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on ODD)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Uses grounded theory with parents of children aged 6 to 12 with ODD in Isfahan to identify contributing factors. Adds a non-WEIRD perspective on aetiology.
```

### Paper 4/44 — `P-96687996B3`
- **paper_id:** `P-96687996B3`
- **Title:** Debate: Oppositional defiant disorder is a real disorder
- **Authors:** Jeffrey D. Burke, Spencer C. Evans, Gabrielle A. Carlson (2022) · **Venue:** Child and Adolescent Mental Health
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on ODD)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Oppositional defiant disorder (ODD) is a valid mental health disorder, characterized by negativistic defiant behavior and angry, irritable mood. The very low and stable prevalence rate over development from early childhood into adulthood suggests that ODD does not erroneously medicalize normative childhood behavior. ODD is associated with significant impairments across multiple contexts and raises risks for other future psychopathology. Although simplistic tropes often suggest that ODD is merely the product of bad parenting, substantial evidence shows that it is instead influenced by a variety of factors, including genetic and neurobiological factors. Individuals with ODD evoke negative interactions with peers, teachers, coworkers, romantic partners, and parents. ODD is often misunderstood as being a mild form of conduct disorder (CD). Rather, in stark contrast to ODD, CD reflects a pattern of aggressive behaviors, violations of laws or status offenses, and psychopathic features. Mounting evidence for their distinction led to diagnostic changes distinguishing ODD and CD nearly a decade ago. Empirically supported treatments are available and help caregivers to develop specific parenting practices to meet the needs of children with ODD. Minimizing and mischaracterizing ODD increases the likelihood that families who are suffering may not seek the treatment that they need.
```

### Paper 5/44 — `P-3394B1A446`
- **paper_id:** `P-3394B1A446`
- **Title:** There Are No Bad Kids: An Antiracist Approach to Oppositional Defiant Disorder
- **Authors:** Rupinder Kaur Legha (2025) · **Venue:** PEDIATRICS
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on ODD)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Connects ODD overdiagnosis in minoritised children to racism within mental health care. Reframes aggression and defiance as possible adaptations and proposes an antiracist approach to practice.
```

### Paper 6/44 — `P-7ED2AD7DDE`
- **paper_id:** `P-7ED2AD7DDE`
- **Title:** Latino Parents' Perceptions of, and Response to, Child Attention Deficit/Hyperactivity Disorder and Oppositional Defiant Disorder: An Ecological Perspective
- **Authors:** Diaz, Yamalis (2009) · **Venue:** Doctoral dissertation
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on ODD)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds that Latino mothers' understanding of DSM-IV symptoms was largely consistent with the clinical disorders. Uses an ecological perspective to inform service engagement.
```

### Paper 7/44 — `P-D7CD3B1EA9`
- **paper_id:** `P-D7CD3B1EA9`
- **Title:** Interpreting defiant behavior in children: Constructs, norms, and intersectionalities
- **Authors:** Potter, Nancy Nyquist (2016) · **Venue:** The Virtue of Defiance and Psychiatric Engagement, Oxford University Press
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on ODD)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examines the constructs and norms through which children's defiance is read as disorder. Gives particular attention to how race and gender intersect in interpretations of Black children's behaviour.
```

### Paper 8/44 — `P-FBB6EDC6AF`
- **paper_id:** `P-FBB6EDC6AF`
- **Title:** Oppositional Defiant Disorder dimensions: genetic influences and risk for later psychopathology
- **Authors:** Mikolajewski, Amy J., Taylor, Jeanette, Iacono, William G. (2017) · **Venue:** Journal of Child Psychology and Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on ODD)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In 1,225 twin pairs assessed at 11 and 17, irritability uniquely predicted internalising problems and headstrong/hurtful symptoms uniquely predicted substance use symptoms. Shared genetic influences accounted for links to later psychopathology.
```

### Paper 9/44 — `P-EBC8F1F3F7`
- **paper_id:** `P-EBC8F1F3F7`
- **Title:** Oppositional defiant disorder dimensions and subtypes among detained male adolescent offenders
- **Authors:** Aebi, M. (2016) · **Venue:** Journal of Child Psychology and Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on ODD)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Brings ODD's dimensional structure into the juvenile justice setting. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 10/44 — `P-B6795154B5`
- **paper_id:** `P-B6795154B5`
- **Title:** Canadian Guidelines on Pharmacotherapy for Disruptive and Aggressive Behaviour in Children and Adolescents with Attention-Deficit Hyperactivity Disorder, Oppositional Defiant Disorder, or Conduct Disorder
- **Authors:** Daniel A. Gorman, David Martin Gardner, Andrea Lynn Murphy, Mark Feldman et al. (2015) · **Venue:** The Canadian Journal of Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside conduct disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `clinical_guideline` | **Citations:** 123 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Strongly favours psychostimulants where ADHD is present. Gives only conditional support to risperidone because moderate-to-large benefit is offset by major adverse effects.
```

### Paper 11/44 — `P-8E8B288E2B`
- **paper_id:** `P-8E8B288E2B`
- **Title:** The neurobiology of oppositional defiant disorder and conduct disorder: Altered functioning in three mental domains
- **Authors:** Matthys, Walter (2012) · **Venue:** Development and Psychopathology
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with conduct disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Organises findings around punishment processing, reward processing and cognitive control. Argues that the two disorders should be studied separately and that symptom heterogeneity within each needs attention.
```

### Paper 12/44 — `P-A4AA3B0C89`
- **paper_id:** `P-A4AA3B0C89`
- **Title:** Gene-set and multivariate genome-wide association analysis of oppositional defiant behavior subtypes in attention-deficit/hyperactivity disorder
- **Authors:** Aebi, Marcel (2016) · **Venue:** American Journal of Medical Genetics Part B: Neuropsychiatric Genetics
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside attention-deficit/hyperactivity disorder)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Tests candidate polymorphisms and genome-wide associations for irritable and defiant/vindictive ODD dimensions in young people with ADHD. The ADHD-ascertained sample limits generalisation to ODD without ADHD.
```

### Paper 13/44 — `P-9F8DBC9466`
- **paper_id:** `P-9F8DBC9466`
- **Title:** Assessing the Irritable and Defiant Dimensions of Youth Oppositional Behavior Using CBCL and YSR Items
- **Authors:** Evans SC, Bonadio FT, Bearman SK, Ugueto AM et al. (2020) · **Venue:** Journal of clinical child and adolescent psychology : the official journal for the Society of Clinical Child and Adolescent Psychology, American Psychological Association, Division 53
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on ODD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 40 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Research suggests that irritability and defiance are distinct dimensions of youth oppositionality that are differentially associated with internalizing and conduct problems, respectively. Because much of this evidence has emerged with limited psychometric evaluation, we conducted the first multi-informant examination of selected Child Behavior Checklist (CBCL) and Youth Self Report (YSR) items for measuring irritability and defiance in a large clinical sample. Clinically referred youths ( N = 1,030; ages 6-15; 43% female, 42% ethnic minority) were assessed prior to treatment using multi-informant rating scales and diagnostic interviews. Analyses examined factor structure, invariance, internal consistency, multi-informant patterns, and convergent, discriminant, and criterion validity with internalizing and externalizing problems/disorders. A correlated 2-factor model of irritability (stubborn/sullen/irritable, mood, temper) and defiance (argues, disobeys-home, disobeys-school) fit well for both informants. Adequate measurement invariance and scale consistency was consistently found for parent-report but not youth-report. With both informants, all hypothesized convergent and discriminant validity associations were supported: irritability and defiance with internalizing and conduct scales, respectively. However, hypothesized criterion validity associations were largely found only by parent-report: irritability with anxiety and depressive disorders, defiance with conduct disorder, and both with oppositional defiant disorder. Results consistently supported the reliability and validity of the CBCL irritability and defiance scales, with somewhat less consistent support for the YSR scales. Thus, CBCL items may provide psychometrically sound assessment of irritability and defiance, whereas further research is needed to advance youth-report and multi-informant strategies. Results also provide further support for a two subdimension model of oppositional defiant disorder symptoms that includes irritability and defiance.
```

### Paper 14/44 — `P-53638A0F83`
- **paper_id:** `P-53638A0F83`
- **Title:** Sleep problems predict and are predicted by generalized anxiety/depression and oppositional defiant disorder
- **Authors:** Shanahan L, Copeland WE, Angold A, Bondy CL et al. (2014) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on ODD)
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 194 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective We tested whether sleep problems co-occur with, precede, and/or follow common psychiatric disorders during childhood and adolescence. We also clarified the role of comorbidity and tested for specificity of associations among sleep problems and psychiatric disorders. Method Data came from the Great Smoky Mountains Study, a representative population sample of 1,420 children, assessed 4 to 7 times per person between ages 9 and 16 years for major Diagnostic and Statistical Manual-Fourth Edition (DSM-IV) disorders and sleep problems. Sleep-related symptoms were removed from diagnostic criteria when applicable. Results Sleep problems during childhood and adolescence were common, with restless sleep and difficulty falling asleep being the most common symptoms. Cross-sectional analyses showed that sleep problems co-occurred with many psychiatric disorders. Longitudinal analyses revealed that sleep problems predicted increases in the prevalence of later generalized anxiety disorder (GAD) and high GAD/depression symptoms, and oppositional defiant disorder (ODD). In turn, GAD and/or depression and ODD predicted increases in sleep problems over time. Conclusions Sleep problems both predict and are predicted by a diagnostic cluster that includes ODD, GAD, and depression. Screening children for sleep problems could offer promising opportunities for reducing the burden of mental illness during the early life course.
```

### Paper 15/44 — `P-8F3BF89710`
- **paper_id:** `P-8F3BF89710`
- **Title:** Inhibitory Control Deficits in Children with Oppositional Defiant Disorder and Conduct Disorder Compared to Attention Deficit/Hyperactivity Disorder: A Systematic Review and Meta-analysis
- **Authors:** Bonham MD, Shanley DC, Waters AM, Elvin OM (2021) · **Venue:** Research on child and adolescent psychopathology
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside conduct disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Inhibitory control deficits are known to be characteristic of Oppositional Defiant Disorder (ODD), Conduct Disorder (CD), and Attention-Deficit/Hyperactivity Disorder (ADHD); but it is unclear whether children with ODD/CD have inhibitory control problems independent of ADHD comorbidity. Previous reviews of inhibitory control and ODD/CD have only focused on one type of measure of inhibitory control or used non-clinical samples. The current meta-analysis explored inhibitory control problems of children with ODD/CD by systematically reviewing studies where children have a diagnosis of ODD and/or CD. Comparisons were made across 25 studies between children with ODD/CD, ODD/CD + ADHD, ADHD, and healthy controls (HC) on various measures of inhibitory control and ADHD symptomatology to explore impacts of ADHD comorbidity. A small significant effect (g = -0.58, p < .001) suggested children with ODD/CD are likely to have more difficulties with inhibitory control than healthy children. However, comparisons between clinical groups suggested this effect may be due to ADHD symptomatology present in each group. As difficulties with inhibitory control are similar, across clinical groups, a dimensional approach to understanding ODD/CD and ADHD may be more useful to consider in future diagnostic criteria. Similarities across clinical groups highlight that therapeutic approaches that assist children with disruptive behaviours could benefit from teaching children and their families how to cope with inhibitory control deficits.
```

### Paper 16/44 — `P-9EEA1A5199`
- **paper_id:** `P-9EEA1A5199`
- **Title:** Predictors and correlates of completing behavioral parent training for the treatment of oppositional defiant disorder in pediatric primary care
- **Authors:** Lavigne JV, Lebailly SA, Gouze KR, Binns HJ et al. (2010) · **Venue:** Behavior therapy
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on ODD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 52 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
This study examined the role of pretreatment demographic and clinical predictors of attendance as well as barriers to treatment and consumer satisfaction on attendance at therapist-led parent training with 86 families of children ages 3 to 6 years conducted in pediatric primary care settings. Only socioeconomic status (SES) and minority group membership were significantly associated with not completing treatment. Using optimal data analyses procedures, high SES correctly predicted treatment completion 83.6% of the time. Being from a low SES, minority group family correctly predicted noncompletion of treatment 72.7% of the time, but being from a low SES, white family predicted treatment completion 80% of the time. Since barriers to treatment, such as stressors, obstacles to treatment, and treatment demands were unrelated to attendance in the present study, other factors related to social class and minority status that could contribute to better consumer satisfaction and treatment attendance must be investigated.

DOSE EFFECTS FOR PARENT TRAINING IN PEDIATRIC PRIMARY CARE:
A recent study (Lavigne, LeBailly, Gouze, Cicchetti, Jessup et al., 2008; Lavigne, LeBailly, Gouze, Cicchetti, Pochyly et al., 2008) of behavioral parent training for treating ODD in pediatric primary care illustrates the value of examining dose effects in treatment when considering the importance of treatment attendance. In that study, families of children with ODD were identified in Chicago-area pediatric practices and enrolled through a two-step process. The first step included office-based screening, with eligible children obtaining parent-rated externalizing scores at or above the 90th percentile on the Child Behavior Checklist (CBCL; Achenbach, 1991). Interested screen-high families then participated in a second stage evaluation in which a battery of measures were administered, including the Rochester Adaptive Behavior Inventory (Jones, 1977) for parents of preschoolers, the Eyberg scale (Eyberg & Pincus, 1999), the CBCL (Achenbach, 1991), and a videotape of parent-child interaction tasks (Forehand & McMahon, 1981) was reviewed. Two doctoral-level psychologists subsequently reviewed the test battery, assigned a diagnosis, and met to achieve a consensus diagnosis when independent diagnoses disagreed. The reliability (Lavigne et al., 1994) and predictive validity of this procedure was established (Lavigne, Arend et al., 1998a).There were 24 pediatric practices stratified according to demographic characteristics (three clinics serving low-income families, 21 private practice groups) and randomly assigned by practice to one of three intervention groups with eight practices per group. The three intervention groups included: (a) a minimally intensive treatment (MIT) (bibliotherapy group, with families receiving a copy of Webster-Stratton’s The Incredible Years (Webster-Stratton, 1992) that involved no therapist contact; (b) a parent training intervention using the 12-session Incredible Years treatment program (Webster-Stratton, 1997) delivered by a nurse; or (c) the identical Incredible Years program led by a doctoral-level clinical psychologist. Therapist-led treatments were conducted in the primary care settings. All therapists were trained in the Webster-Stratton intervention by attending a 6-hour training seminar, followed by supervision on two cases by two trainers with extensive experience in parent training for ODD. To maintain treatment integrity following the initial training, therapists followed a treatment manual and used a standard set of videotaped vignettes that form the core of the Incredible Years intervention, completed weekly checklists of principles covered in each session, and provided audiotapes of sessions for review at regular supervisory meetings that continued throughout the intervention. Audiotapes were reviewed by a master trainer for each therapist for one full case, and a randomly selected 10% of tapes were reviewed by both of the master raters. In assessing interrater agreement, master raters examined (a) whether the major goals of the session were met and (b) if information inconsistent with the treatment was introd
```

### Paper 17/44 — `P-5A70FAA51E`
- **paper_id:** `P-5A70FAA51E`
- **Title:** Lifetime prevalence, correlates, and persistence of oppositional defiant disorder: results from the National Comorbidity Survey Replication
- **Authors:** Nock MK, Kazdin AE, Hiripi E, Kessler RC (2007) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on ODD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `epidemiological_cohort` | **Citations:** 288 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Oppositional defiant disorder (ODD) is a leading cause of referral for youth mental health services; yet, many uncertainties exist about ODD given it is rarely examined as a distinct psychiatric disorder. We examined the lifetime prevalence, onset, persistence, and correlates of ODD. Methods Lifetime prevalence of ODD and 18 other DSM-IV disorders was assessed in a nationally representative sample of adult respondents (n = 3,199) in the National Comorbidity Survey Replication. Retrospective age-of-onset reports were used to test temporal priorities with comorbid disorders. Results Lifetime prevalence of ODD is estimated to be 10.2% (males = 11.2%; females = 9.2%). Of those with lifetime ODD, 92.4% meet criteria for at least one other lifetime DSM-IV disorder, including: mood (45.8%), anxiety (62.3%), impulse-control (68.2%), and substance use (47.2%) disorders. ODD is temporally primary in the vast majority of cases for most comorbid disorders. Both active and remitted ODD significantly predict subsequent onset of secondary disorders even after controlling for comorbid conduct disorder (CD). Early onset (before age 8) and comorbidity predict slow speed of recovery of ODD. Conclusions ODD is a common child- and adolescent-onset disorder associated with substantial risk of secondary mood, anxiety, impulse-control, and substance use disorders. These results support the study of ODD as a distinct disorder. Prospective and experimental studies are needed to further delineate the temporal and causal relations between ODD and related disorders.
```

### Paper 18/44 — `P-B772DA7E9A`
- **paper_id:** `P-B772DA7E9A`
- **Title:** A Systematic Review of Multiple Family Factors Associated with Oppositional Defiant Disorder
- **Authors:** Lin X, He T, Heath M, Chi P et al. (2022) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on ODD (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Oppositional Defiant Disorder (ODD) is characterized by a recurrent pattern of angry/irritable emotional lability, argumentative/defiant behavior, and vindictiveness. Previous studies indicated that ODD typically might originate within a maladaptive family environment, or was at least maintained within such an environment. As such, the present review summarized pertinent research from the last 20 years that focused on the pathways connecting family risk factors to the development of child ODD symptoms. A systematic search of electronic databases was completed in August 2020, resulting in the inclusion of 62 studies in the review. The review established a multi-level framework to describe the mechanisms underlying the pathway from familial factors to ODD psychopathological symptoms: (a) the system level that is affected by the family's socioeconomic status and family dysfunction; (b) the dyadic level that is affected by conflict within the marital dyad and parent-child interactions; and (c) the individual level that is affected by parent and child factors. Additionally, from the perspective of family systems theory, we pay special attention to the interactions among and between the various levels of the pathway (moderation and mediation) that might be associated with the occurrence and severity of ODD symptoms. Considering future prevention and intervention efforts, this three-level model emphasizes the necessity of focusing on familial risk factors at multiple levels and the mechanisms underlying the proposed pathways.
```

### Paper 19/44 — `P-0EA2B5A527`
- **paper_id:** `P-0EA2B5A527`
- **Title:** External validation of a bifactor model of oppositional defiant disorder
- **Authors:** Waldman ID, Rowe R, Boylan K, Burke JD (2021) · **Venue:** Molecular psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on ODD)
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dimensions of irritability and defiant behavior, though correlated within the structure of ODD, convey separable developmental risks through adolescence and adulthood. Irritability predicts depression and anxiety, whereas defiant behavior is a precursor to antisocial outcomes. Previously we demonstrated that a bifactor model comprising irritability and defiant behavior dimensions, in addition to a general factor, provided the best-fitting structure of ODD symptoms in five large datasets. Herein we extend our previous work by externally validating the bifactor model of ODD using multiple regression and multivariate behavior genetic analyses. We used parent ratings of DSM IV ODD symptoms, and symptom dimensions for ADHD (i.e., inattention and hyperactivity-impulsivity), conduct disorder (CD), depression/dysthymia, and generalized anxiety disorder (GAD) from 846 6-18-year-old twin pairs. We found that the ODD irritability factor was associated only with depression/dysthymia and GAD and the ODD defiant behavior factor was associated only with inattention, hyperactivity-impulsivity, and CD, whereas the ODD general factor was associated with all five symptom dimensions. Multivariate behavior genetic analyses found all five symptom dimensions shared genetic influences in common with the ODD general, irritability, and defiant behavior factors. In contrast, the defiant behavior factor shared genetic influences uniquely with inattention and hyperactivity-impulsivity, whereas the irritability factor shared genetic influences uniquely with depression/dysthymia and GAD, but not vice versa. This suggests that genes that influence irritability in early childhood also predispose to depression and anxiety in adolescence and adulthood. These multivariate genetic findings also support the external validity of the three ODD dimensions at the etiological level. Our study provides additional support for subtyping ODD based on these symptom dimensions, as in the revisions in the ICD-11, and suggests potential mechanisms underlying the development from ODD to behavioral or affective disorders.
```

### Paper 20/44 — `P-F4ACED95E0`
- **paper_id:** `P-F4ACED95E0`
- **Title:** Trajectories of attention deficit hyperactivity disorder and oppositional defiant disorder symptoms as precursors of borderline personality disorder symptoms in adolescent girls
- **Authors:** Stepp SD, Burke JD, Hipwell AE, Loeber R (2012) · **Venue:** Journal of abnormal child psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on ODD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 119 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Little empirical evidence exists regarding the developmental links between childhood psychopathology and borderline personality disorder (BPD) in adolescence. The current study addresses this gap by examining symptoms of attention deficit hyperactivity disorder (ADHD) and oppositional defiant disorder (ODD) as potential precursors. ADHD and BPD share clinical features of impulsivity, poor self-regulation, and executive dysfunction, while ODD and BPD share features of anger and interpersonal turmoil. The study is based on annual, longitudinal data from the two oldest cohorts in the Pittsburgh Girls Study (N = 1233). We used piecewise latent growth curve models of ADHD and ODD scores from age 8–10 and 10–13 years to examine the prospective associations between dual trajectories of ADHD and ODD symptom severity and later BPD symptoms at age 14 in girls. To examine the specificity of these associations, we also included conduct disorder (CD) and depression symptom severity at age 14 as additional outcomes. We found that higher levels of ADHD and ODD scores at age 8 uniquely predicted BPD symptoms at age 14. Additionally, the rate of growth in ADHD scores from age 10–13 and the rate of growth in ODD scores from 8–10 uniquely predicted higher BPD symptoms at age 14. This study adds to the literature on the early development of BPD by providing the first longitudinal study to examine ADHD and ODD symptom trajectories as specific childhood precursors of BPD symptoms in adolescent girls.

SYMPTOM SEVERITY TRAJECTORIES OF ATTENTION DEFICIT HYPERACTIVITY DISORDER AND OPPOSITIONAL DEFIANT DISORDER AS PRECURSORS OF BORDERLINE PERSONALITY DISORDER SYMPTOMS IN ADOLESCENT GIRLS:
Borderline Personality Disorder (BPD) is a heterogeneous condition characterized by impulsivity, affect dysregulation, and dysfunctional interpersonal relationships (American Psychiatric Association, 2000). Adolescent BPD symptoms are associated with poor functioning in adulthood, including lower educational and occupational achievement as well as less satisfaction in social and romantic relationships (Winograd, Cohen, & Chen, 2008). Individuals with BPD experience chronic negative mood which is a common feature of many mood and anxiety disorders (e.g., Trull et al., 2008). However, affective instability and particularly poorly controlled anger distinguishes the affective topography of BPD from these disorders (Henry, Mitropoulou, New, Koenigsberg, Silverman, & Siever, 2001; Trull et al., 2008), suggesting a unique affective component of this disorder. This anger is often manifested as hostility in day-to-day social exchanges and underscores much of the interpersonal turmoil characteristic of this disorder (Gunderson, 2007; Russell, Moskowitz, Zuroff, Sookman, & Paris, 2007; Stepp, Pilkonis, Yaggi, Morse, & Feske, 2009). Impulsivity and poor self-regulation are also key features and may manifest as risky decision making, self-harm, and substance use (Siever & Davis, 1991; Trull, 2001).According to the biosocial theory, the development of BPD is driven by an interaction between impulsivity and affective dysregulation (Crowell, Beauchaine, & Linehan, 2009; Linehan, 1993). The inter- and intra-personal features of the disorder are thought to emerge as a result of transactions between these biological vulnerabilities and invalidating environmental influences. We think it is plausible that childhood disorders that are precursors of BPD would share the underlying features of impulsivity, affective dysregulation, and interpersonal difficulties that are hallmark of BPD. It is also plausible that these childhood disorders may develop into BPD during adolescence. Although it is possible that the processes underlying the expression of any one childhood disorder may increase the likelihood of developing BPD in adolescence and young adulthood, there are unique areas of overlap between core features of BPD and the childhood disorders Oppositional Defiant Disorder (ODD) and Attention Deficit Hyperactivity Disorder (ADHD) which warrant further investigation as to the putative developmental links between these conditions.Attention Deficit Hyperactivity Disorder and Borde
```

### Paper 21/44 — `P-5A9C07C04B`
- **paper_id:** `P-5A9C07C04B`
- **Title:** Oppositional defiant disorder: current insight
- **Authors:** Ghosh A, Ray A, Basu A (2017) · **Venue:** Psychology research and behavior management
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on ODD)
- **Discipline Hint:** `epidemiology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `epidemiological_cohort` | **Citations:** 26 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Oppositional defiant disorder (ODD) is diagnosed broadly on the basis of frequent and persistent angry or irritable mood, argumentativeness/defiance, and vindictiveness. Since its inception in the third Diagnostic and Statistical Manual of Mental Disorders, epidemiological and longitudinal studies have strongly suggested a distinct existence of ODD that is different from other closely related externalizing disorders, with different course and outcome and possibly discrete subtypes. However, several issues, such as symptom threshold, dimensional versus categorical conceptualization, and sex-specific symptoms, are yet to be addressed. Although ODD was found to be highly heritable, no genetic polymorphism has been identified with confidence. There has been a definite genetic overlap with other externalizing disorders. Studies have begun to explore its epigenetics and gene–environment interaction. Neuroimaging findings converge to implicate various parts of the prefrontal cortex, amygdala, and insula. Alteration in cortisol levels has also been demonstrated consistently. Although a range of environmental factors, both familial and extrafamilial, have been studied in the past, current research has combined these with other biological parameters. Psychosocial treatment continues to be time-tested and effective. These include parental management training, school-based training, functional family therapy/brief strategic family therapy, and cognitive behavior therapy. Management of severe aggression and treatment of co-morbid disorders are indications for pharmacotherapy. In line with previous conceptualization of chronic irritability as a bipolar spectrum abnormality, most studies have explored antipsychotics and mood stabilizers in the management of aggression, with limited effects.

INTRODUCTION:
The diagnosis of oppositional defiant disorder (ODD) is broadly based on frequent and persistent angry or irritable mood, argumentativeness/defiance, and vindictiveness.1 It is “qualitatively” different from conduct disorder (CD), which talks about impingement of others’ rights and violation of age-appropriate social norms. Both of these together are known as disruptive behavior disorders (DBDs), the concept of which was conceived almost 50 years ago. Over the years, there have been changes in the clinical, psychosocial, and biological understanding of ODD. There have been noteworthy changes in diagnostic schemes. Numerous psychosocial risk factors have been identified. Biological factors, especially with the help of newer neuroimaging techniques, and brain substrates for oppositional behaviors have been explored. Studies have been conducted to find the best possible preventions and interventions.

SEARCH METHODOLOGY:
Gathering the data for this work involved the use of electronic databases and manual searching of relevant publications or cross-references. The electronic search included PubMed, Google Scholar, Scopus, and Ovid. Electronic cross-searches of key references yielded other relevant material. The search terms used in various combinations were disruptive behavior disorder, ODD, conduct disorder, aggression, irritability and children, mood disorders, disruptive mood dysregulation (MD), drug or alcohol use, externalizing and children or adolescent, internalizing and children or adolescent, outcome, course, treatment, management, imaging, genetics, neurobiology, neuropsychology, psychosocial, stress, family, and parenting. Data inclusion for this review was guided by the following principles: We included studies published after 2000 (except for the initial development of nosology) till April 2017. As we aimed for a narrative review, we were overinclusive and did not restrict data inclusion by any standardized methodology. The intent was to include as much research and as many aspects as possible. Wherever applicable, the strengths and the limitations of the cited research are also discussed.

NOSOLOGY OF ODD:
Evolution of ODDThe concept of DBDs in children and adolescents was first proposed in the Diagnostic and Statistical Manual of Mental Disorders (DSM)-II2 as three distinct diagnoses, said to be originated from thre
```

### Paper 22/44 — `P-549C7E634A`
- **paper_id:** `P-549C7E634A`
- **Title:** Diagnostic classification of irritability and oppositionality in youth: a global field study comparing ICD-11 with ICD-10 and DSM-5
- **Authors:** Evans SC, Roberts MC, Keeley JW, Rebello TJ et al. (2021) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on ODD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 30 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Severe irritability has become an important topic in child and adolescent mental health. Based on the available evidence and on public health considerations, WHO classified chronic irritability within oppositional defiant disorder (ODD) in ICD-11, a solution markedly different from DSM-5's (i.e. the new childhood mood diagnosis, disruptive mood dysregulation disorder [DMDD]) and from ICD-10's (i.e. ODD as one of several conduct disorders without attention to irritability). In this study, we tested the accuracy with which a global, multilingual, multidisciplinary sample of clinicians were able to use the ICD-11 classification of chronic irritability and oppositionality as compared to the ICD-10 and DSM-5 approaches. Methods Clinicians (N = 196) from 48 countries participated in an Internet-based field study in English, Spanish, or Japanese and were randomized to review and use one of the three diagnostic systems. Through experimental manipulation of validated clinical vignettes, we evaluated how well clinicians in each condition could identify chronic irritability versus nonirritable oppositionality, episodic bipolar disorder, dysthymic depression, and normative irritability. Results Compared to ICD-10 and DSM-5, ICD-11 led to more accurate identification of severe irritability and better differentiation from boundary presentations. Participants using DSM-5 largely failed to apply the DMDD diagnosis when it was appropriate, and they more often applied psychopathological diagnoses to developmentally normative irritability. Conclusions The formulation of irritability and oppositionality put forth in ICD-11 shows evidence of clinical utility, supporting accurate diagnosis. Global mental health clinicians can readily identify ODD both with and without chronic irritability.
```

### Paper 23/44 — `P-B419F7DDF1`
- **paper_id:** `P-B419F7DDF1`
- **Title:** Oppositional defiant disorder
- **Authors:** Hawes DJ, Gardner F, Dadds MR, Frick PJ et al. (2023) · **Venue:** Nature reviews. Disease primers
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on ODD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 33 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Oppositional defiant disorder (ODD) is a disruptive behaviour disorder involving an ongoing pattern of angry/irritable mood, argumentative/defiant behaviour and vindictiveness. Onset is typically before 8 years of age, although ODD can be diagnosed in both children and adults. This disorder is associated with substantial social and economic burden, and childhood ODD is one of the most common precursors of other mental health problems that can arise across the lifespan. The population prevalence of ODD is ~3 to 5%. A higher prevalence in males than females has been reported, particularly before adolescence. No single risk factor accounts for ODD. The development of this disorder seems to arise from the interaction of genetic and environmental factors, and mechanisms embedded in social relationships are understood to contribute to its maintenance. The treatment of ODD is often successful, and relatively brief parenting interventions produce large sized treatment effects in early childhood. Accordingly, ODD represents an important focus for research, practice and policy concerning early intervention and prevention in mental health.
```

### Paper 24/44 — `P-4A39C9EAE4`
- **paper_id:** `P-4A39C9EAE4`
- **Title:** Association of Maternal Depressive Symptoms During the Perinatal Period With Oppositional Defiant Disorder in Children and Adolescents
- **Authors:** Dachew BA, Scott JG, Heron JE, Ayano G et al. (2021) · **Venue:** JAMA network open
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on ODD)
- **Discipline Hint:** `epidemiology` | **Track:** `philosophy_epistemology` | **Design Hint:** `epidemiological_cohort` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Importance An association between perinatal maternal depression and risk of oppositional defiant disorder (ODD) in offspring has not been established. Identifying early determinants of ODD can help inform preventative intervention efforts. Objective To investigate the association between maternal perinatal depressive symptoms and the risk of ODD in offspring aged 7 to 15 years. Design, setting, and participants This population-based longitudinal birth cohort study used data from the Avon Longitudinal Study of Parents and Children (ALSPAC), in Bristol, UK. All pregnant women residents in Avon, UK, with expected delivery dates from April 1, 1991, to December 31, 1992, were invited to participate in the study. The study cohort ranged from approximately 8000 (at 7 years of age) to 4000 (at 15 years of age) mother-offspring pairs. Data were analyzed from November 2020 to July 2021. Main outcomes and measures Maternal depressive symptoms were measured using the Edinburgh Postnatal Depression Scale (EPDS) antenatally at 18 and 32 weeks of gestation and postnatally at 8 weeks and 8 months. This study primarily used a cutoff score of 12 or more on the EPDS to identify mothers with symptoms of depression, and the continuous EPDS scores were used to confirm the results of the main analyses. Offspring ODD at 7, 10, 13, and 15 years of age were diagnosed using the parent-reported Development and Well-Being Assessment. Results Of 7994 mother-offspring pairs for whom data were available on offspring ODD at 7 years, 4102 offspring (51.3%) were boys. The mean (SD) age of mothers was 28.6 (4.6) years. Maternal antenatal depressive symptoms (measured at 32 weeks of gestation) were associated with offspring ODD (adjusted odds ratio [AOR], 1.75; 95% CI, 1.33-2.31). Offspring of mothers with postpartum depressive symptoms at 8 weeks and 8 months were more than 2 times more likely to have a diagnosis of ODD over time (AOR at 8 weeks, 2.24 [95% CI, 1.74-2.90]; AOR at 8 months, 2.04 [95% CI, 1.55-2.68]), and maternal persistent depressive symptoms were associated with a 4-fold increased risk of offspring ODD (AOR, 3.59; 95% CI, 1.98-6.52). Conclusions and relevance These findings suggest that perinatal depressive symptoms are associated with ODD in offspring and further support the need for early identification and management of prenatal and postnatal depression in women of childbearing age.
```

### Paper 25/44 — `P-B998D40C44`
- **paper_id:** `P-B998D40C44`
- **Title:** The longitudinal impact of an evidence-based multiple family group intervention (Amaka Amasanyufu) on oppositional defiant disorder and impaired functioning among children in Uganda: analysis of a cluster randomized trial from the SMART Africa-Uganda scale-up study (2016-2022)
- **Authors:** Brathwaite R, Ssewamala FM, Sensoy Bahar O, McKay MM et al. (2022) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on ODD)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `rct` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Oppositional Defiant Disorders (ODDs) and other Disruptive Behavior Disorders (DBDs) are common among children and adolescents in poverty-impacted communities in sub-Saharan Africa. Without early intervention, its progression into adulthood can result in dire consequences. We examined the impact of a manualized family strengthening intervention called Amaka Amasanyufu designed to reduce ODDs and other DBDs among school-going children residing in low-resource communities in Uganda. Methods We used longitudinal data from the SMART Africa-Uganda study (2016-2022). Public primary schools were randomized to: (1) Control condition (receiving usual care comprising generalized psychosocial functioning literature), 10 schools; (2) intervention delivered via parent peers (Amaka-parents), 8 schools or; (3) intervention delivered via community healthcare workers (Amaka-community), 8 schools. All the participants were blinded. At baseline, 8- and 16-weeks postintervention initiation, caregivers completed the Iowa Conners Scale, which measured Oppositional Defiant Disorder (ODD) and Impairment Rating Scale to evaluate children's overall impairment and impaired functioning with peers, siblings, and parents; impaired academic progress, self-esteem, and family functioning. Three-level linear mixed-effects models were fitted to each outcome. Pairwise comparisons of postbaseline group means within each time point were performed using Sidak's adjustment for multiple comparisons. Only children positive for ODD and other DBDs were analyzed. Results Six hundred and thirty-six children screened positive for ODDs and other DBDs (Controls: n = 243; Amaka-parents: n = 194; Amaka-community: n = 199). At 8 weeks, Amaka-parents' children had significantly lower mean scores for overall impairment compared to controls, (mean difference: -0.71, p = .001), while Amaka-community children performed better on ODD (mean difference: -0.84, p = .016). At 16 weeks, children in both groups were performing better on ODD and IRS than controls, and there were no significant differences between the two intervention groups. Conclusions The Amaka Amasanyufu intervention was efficacious in reducing ODD and impaired functioning relative to usual care. Hence, the Amaka Amasanyufu intervention delivered either by Amaka-community or Amaka-parents has the potential to reduce negative behavioral health outcomes among young people in resource-limited settings and improve family functioning. Trial registration ClinicalTrials.gov, ID: NCT03081195. Registered on 16 March 2017.
```

### Paper 26/44 — `P-47EE0FBB93`
- **paper_id:** `P-47EE0FBB93`
- **Title:** Are Sluggish Cognitive Tempo, ADHD, and Oppositional Defiant Disorder Trait- or State-Like Constructs from Prekindergarten to Fourth Grade?
- **Authors:** Burns GL, Becker SP, Geiser C, Leopold DR et al. (2020) · **Venue:** Journal of clinical child and adolescent psychology : the official journal for the Society of Clinical Child and Adolescent Psychology, American Psychological Association, Division 53
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on ODD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 23 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The objective was to determine the proportion of trait (consistency across occasions) and occasion-specific variance in sluggish cognitive tempo (SCT), attention deficit/hyperactivity disorder (ADHD)-inattention (IN), ADHD-hyperactivity/impulsivity (HI), and oppositional defiant disorder (ODD) symptom ratings. A single trait factor-multiple state factors model was applied to parent ratings of SCT, ADHD-IN, ADHD-HI, and ODD symptoms for 978 children (50% female) across prekindergarten ( M = 4.90 years), kindergarten ( M = 6.27 years), 1st-grade ( M = 7.42 years), 2nd-grade ( M = 8.45 years), and 4th-grade ( M = 10.45 years) assessments. For the prekindergarten assessment, SCT, ADHD-IN, ADHD-HI, and ODD contained more occasion-specific than trait variance (54%, 64%, 56%, and 55% occasion-specific variance, respectively). In contrast, SCT, ADHD-IN, ADHD-HI, and ODD contained more trait than occasion-specific variance for the kindergarten through 4th-grade assessments (62%-72%, 65%-68%, 71%-75%, and 60%-69% trait variance, respectively). SCT, ADHD-IN, ADHD-HI, and ODD are slightly to moderately more state-like than trait-like during the prekindergarten developmental period but are more stable traits than fluctuating states from kindergarten to 4th grade. Findings indicate that, particularly after children start formal schooling, these psychopathology dimensions are primarily stable traits; implications for assessment are discussed.
```

### Paper 27/44 — `P-5DB74C2C6C`
- **paper_id:** `P-5DB74C2C6C`
- **Title:** Parental positive regard and expressed emotion-prediction of developing attention deficit, oppositional and callous unemotional problems between preschool and school age
- **Authors:** Pauli-Pott U, Bauer L, Becker K, Mann C et al. (2021) · **Venue:** European child & adolescent psychiatry
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on ODD)
- **Discipline Hint:** `epidemiology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `epidemiological_cohort` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Parental expressed emotion and positive reinforcement are assumed to affect the development of oppositional and callous-unemotional behaviors in children at risk of attention deficit hyperactivity disorder (ADHD). As longitudinal research on this issue is scarce, we analyzed the respective links between preschool and school age. 138 five-year-old (m = 58.2, s = 6.2 months) children (59% boys) with elevated ADHD symptoms (according to screening) were assessed at the ages of five and eight years. At 5 years, maternal expressed emotion (using the Five Minute Speech Sample) and positive regard of child (using a standardized at-home observation procedure) were assessed. At 5 and 8 years, symptoms of ADHD, oppositional defiant disorder (ODD), and callous-unemotional (CU) behaviors were measured using a multi-informant approach. Multiple linear regression analyses revealed that positive regard specifically predicted a decrease in ODD symptoms between preschool and school age. The expression of high negative emotion specifically predicted an increase in CU behaviors. The development of ADHD symptoms was not predicted by parenting. Knowledge on these specific links can help to elaborate diagnostic and counseling processes in preschoolers with high ADHD symptoms. Underlying mechanisms and the role of neurocognitive deficits of the preschool child should be further analyzed.
```

### Paper 28/44 — `P-0033D18F23`
- **paper_id:** `P-0033D18F23`
- **Title:** Network analyses of Oppositional Defiant Disorder (ODD) symptoms in children
- **Authors:** Gomez R, Stavropoulos V, Gomez A, Brown T et al. (2022) · **Venue:** BMC psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on ODD)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Based on parent and teacher ratings of their children, this study used regularized partial correlation network analysis (EBIC glasso) to examine the structure of DSM-5 Oppositional Defiant Disorder (ODD) symptoms. Parent and teachers (N = 934) from the general community in Malaysia completed questionnaires covering DSM-5 ODD symptoms. The most central ODD symptom for parent ratings was anger, followed by argue. For teacher ratings, it was anger, followed by defy. For both parent and teacher ratings, the networks revealed at least medium effect size connections for temper and argue, defy, and argue, blames others, and annoy, and spiteful and angry. Overall, the findings were highly comparable across parent and teacher ratings, and they showed a novel understanding of the structure of the ODD symptoms. The clinical implications of the findings for assessment and treatment of ODD are discussed.
```

### Paper 29/44 — `P-59C7AF1D67`
- **paper_id:** `P-59C7AF1D67`
- **Title:** Symptoms of conduct disorder, oppositional defiant disorder, attention-deficit/hyperactivity disorder, and callous-unemotional traits as unique predictors of psychosocial maladjustment in boys: advancing an evidence base for DSM-V
- **Authors:** Pardini DA, Fite PJ (2010) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on ODD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 146 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The incremental utility of symptoms of conduct disorder (CD), oppositional defiant disorder (ODD), attention-deficit/hyperactivity disorder (ADHD), and callous-unemotional (CU) traits for predicting psychosocial outcomes across multiple domains was examined in a community sample of 1,517 boys. Method Several outcomes were assessed semiannually across a 2-year follow-up, including antisocial behavior, internalizing problems, peer conflict, and academic difficulties. Official criminal charges were also examined across adolescence. Results CD symptoms emerged as the most robust predictor of future antisocial outcomes. However, ODD symptoms predicted later criminal charges and conduct problems, and CU traits were robustly associated with serious and persistent criminal behavior in boys. Attention-deficit/hyperactivity disorder symptoms predicted increases in oppositional defiant behavior and conduct problems over time and were uniquely related to future academic difficulties. Both ADHD and ODD symptoms predicted social and internalizing problems in boys, whereas CU traits were associated with decreased internalizing problems over time. Conclusions The current findings have implications for revisions being considered as part of the DSM-V. Specifically, incorporating CU traits into the diagnostic criteria for Disruptive Behavior Disorders (DBD) may help to further delineate boys at risk for severe and persistent delinquency. Although currently prohibited, allowing a diagnosis of ODD when CD is present may provide unique prognostic information about boys who are at risk for future criminal behavior, social problems, and internalizing problems.
```

### Paper 30/44 — `P-2375E79096`
- **paper_id:** `P-2375E79096`
- **Title:** Three dimensions of oppositionality in youth
- **Authors:** Stringaris A, Goodman R (2009) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on ODD)
- **Discipline Hint:** `psychiatry` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 248 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Oppositional defiant disorder (ODD) in youth is a strong predictor of mental illness yet the wide range of associations with psychiatric disorders remains largely unexplained. The aim of this study was to investigate whether the identification of irritable, headstrong and hurtful dimensions within youth oppositionality would clarify the pattern of associations between oppositionality and a wide range of psychopathology in early and adult life. Methods Cross-sectional data from national mental health surveys including 18,415 subjects aged 5-16 in the United Kingdom. The main outcome measures were the associations between a priori hypothesised dimensions of oppositionality with psychiatric disorders and symptoms; parent and teacher-derived information were used in multivariate regression analysis. Results Our three a priori dimensions had very different associations with disorders and symptom scales. Irritability was the only predictor of emotional disorders (parent report: OR = 3.26 [CI 95% 2.79, 3.80]; teacher report: OR = 2.78 [2.39, 3.22]); the hurtful dimension was particularly strongly associated with seeming cold-blooded or callous (parent report: beta = .32 [.27, .37]; teacher report: .33 [.30, .36]); and the headstrong dimension was most strongly associated with attention deficit hyperactivity disorder (ADHD; parent report: OR = 3.21 [2.43, 4.23]; teacher report : OR = 7.18 [5.25, 9.82]). All three dimensions were associated with conduct disorder, with the headstrong dimension being the main predictor of non-aggressive symptoms (parent report: beta = .31 [.27, .34]; teacher report: .43 [.40, .45]), and with the hurtful dimension being the main predictor of aggressive symptoms (parent report: beta = .35 [.32, .39]; teacher report: .40 [.39, .42]). Conclusions The three dimensions of oppositionality have distinctive external correlates, suggesting they may also be differential predictors of aetiology, prognosis and treatment responsiveness.
```

### Paper 31/44 — `P-57EA5B0491`
- **paper_id:** `P-57EA5B0491`
- **Title:** Child maltreatment, other trauma exposure, and posttraumatic symptomatology among children with oppositional defiant and attention deficit hyperactivity disorders
- **Authors:** Ford JD, Racusin R, Ellis CG, Daviss WB et al. (2000) · **Venue:** Child maltreatment
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on ODD)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 158 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Consecutive child psychiatric outpatient admissions with disruptive behavior or adjustment disorders were assessed by validated instruments for trauma exposure and posttraumatic stress disorder (PTSD) symptoms and other psychopathology. Four reliably diagnosed groups were defined in a retrospective case-control design: Attention Deficit Hyperactivity Disorder (ADHD), Oppositional Defiant Disorder (ODD), comorbid ADHD-ODD, and adjustment disorder controls. ODD and (although to a lesser extent) ADHD were associated with a history of physical or sexual maltreatment. PTSD symptoms were most severe if (a) ADHD and maltreatment co-occurred or (b) ODD and accident/illness trauma co-occurred. The association between ODD and PTSD Criterion D (hyperarousal/hypervigilance) symptoms remained after controlling for overlapping symptoms, but the association of ADHD with PTSD symptoms was largely due to an overlapping symptom. These findings suggest that screening for maltreatment, other trauma, and PTSD symptoms may enhance prevention, treatment, and research concerning childhood disruptive behavior disorders.
```

### Paper 32/44 — `P-A00A3C34C0`
- **paper_id:** `P-A00A3C34C0`
- **Title:** Contemporary screen time modalities and disruptive behavior disorders in children: a prospective cohort study
- **Authors:** Nagata JM, Chu J, Ganson KT, Murray SB et al. (2023) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `background_conceptual` (64.0/100 — Indirect title, substantive focus in abstract (4 mentions))
- **Discipline Hint:** `epidemiology` | **Track:** `neurobiology_genetics` | **Design Hint:** `epidemiological_cohort` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Cross-sectional studies have demonstrated associations between screen time and disruptive behavior disorders (conduct disorder and oppositional defiant disorder); however, prospective associations remain unknown. This study's objective was to determine the prospective associations of contemporary screen time modalities with conduct and oppositional defiant disorder in a national cohort of 9-11-year-old children. Methods We analyzed data from the Adolescent Brain Cognitive Development (ABCD) Study (N = 11,875). Modified Poisson regression analyses were conducted to estimate the associations between baseline child-reported screen time (total and by modality) and parent-reported conduct or oppositional defiant disorder based on the Kiddie Schedule for Affective Disorders and Schizophrenia (KSADS-5) at 1-year follow-up, adjusting for potential confounders. Results Participants reported an average of 4 hr of total screen time per day at baseline. Each hour of total screen time per day was prospectively associated with a 7% higher prevalence of conduct disorder (95% CI 1.03-1.11) and a 5% higher prevalence of oppositional defiant disorder (95% CI 1.03-1.08) at 1-year follow-up. Each hour of social media per day was associated with a 62% higher prevalence of conduct disorder (95% CI 1.39-1.87). Each hour of video chat (prevalence ratio [PR] 1.21, 95% CI 1.06-1.37), texting (PR 1.19, 95% CI 1.07-1.33), television/movies (PR 1.17, 95% CI 1.10-1.25), and video games (PR 1.14, 95% CI 1.07-1.21) per day was associated with a higher prevalence of the oppositional defiant disorder. When examining thresholds, exposure to >4 hr of total screen time per day was associated with a higher prevalence of conduct disorder (69%) and oppositional defiant disorder (46%). Conclusions Higher screen time was prospectively associated with a higher prevalence of new-onset disruptive behavior disorders. The strongest association was between social media and conduct disorder, indicating that future research and interventions may focus on social media platforms to prevent conduct disorder.
```

### Paper 33/44 — `P-61564FC4DF`
- **paper_id:** `P-61564FC4DF`
- **Title:** Irritability as a Transdiagnostic Construct Across Childhood and Adolescence: A Systematic Review and Meta-analysis
- **Authors:** Chin M, Robson DA, Woodbridge H, Hawes DJ (2025) · **Venue:** Clinical child and family psychology review
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Transdiagnostic / cross-disorder study covering multiple conditions)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `meta_analysis` | **Citations:** 24 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
This meta-analytic review examined irritability across childhood and adolescence as it relates to symptoms of common mental health disorders in these periods. Of key interest was whether the relationship between irritability and symptom severity varies according to symptom domain. This was tested at the level of broad symptom dimensions (internalizing versus externalizing problems) as well as discrete diagnostic domains (e.g., anxiety, depression, oppositional defiant disorder, conduct disorder, attention deficit hyperactivity disorder; autism spectrum disorder). Following PRISMA guidelines, a systematic search of five databases was conducted to identify studies reporting on associations between irritability and mental health symptoms in samples of children aged 2–18 years. Meta-analytic tests based on random effects models examined concurrent and longitudinal associations between irritability and symptom severity. Meta-regression tested potential moderators including symptom domain, child age, sex, informant type, and study quality. 119 studies met inclusion criteria with a total of 122,456 participants. A significant and positive association was found between irritability and severity of concurrent overall psychopathology in the order of a moderate effect size, while small to moderate effect sizes characterized the association between irritability and later mental health outcomes in prospective data. Further variation in this association was seen across specific diagnostic domains and methodological moderators. Findings support the conceptualization of irritability as a transdiagnostic construct reflecting emotion dysregulation across diverse forms of psychopathology in childhood and adolescence. Further research into the risk mechanisms underlying irritability is needed, in addition to translational approaches to early intervention.Supplementary InformationThe online version contains material available at 10.1007/s10567-024-00512-4.

INTRODUCTION:
Irritability has long featured in the clinical descriptions of many psychological disorders, however, it is only in recent years that the construct has been subject to extensive scientific investigation in its own right. Recent interest in the construct has arisen in part from assertions that it represents a key transdiagnostic construct implicated in diverse forms of psychopathology, with developmental origins early in life (Beauchaine & Tackett, 2020; Klein et al., 2021). Accordingly, disorders of childhood and adolescence have been a key focus of emerging research into irritability, which has spanned topics from measurement and diagnostic models, through to risk mechanisms and intervention targets (e.g., Leibenluft et al., 2024; Zachary & Jones, 2019). Moreover, there is growing recognition that irritability is one of the most common reasons for referral to mental health services in childhood (Evans et al., 2023). Irritability nonetheless remains a somewhat elusive construct, and researchers have just begun to synthesize the expansive evidence base that now exists, through systematic approaches such as meta-analysis (Brotman et al., 2017; Finlay-Jones et al., 2024; Vidal-Ribas et al., 2016).Current definitions of irritability refer primarily to low frustration tolerance (Toohey & DiGiuseppe, 2017) or a low threshold for experiencing anger in response to slight provocation, incongruent with developmental age (Brotman et al., 2017). In diagnostic models, irritability has often been operationalized as a categorical symptom and conceptualized largely as a state-dependent mood lasting days to weeks, occurring in the absence of an obvious trigger. In literature on individual differences concerning temperament and personality, irritability has been conceptualized as the extreme expression of a dimensionally distributed trait that is heritable and relatively stable from early childhood to adulthood (Beauchaine & Tackett, 2020; Leibenluft & Stoddard, 2013). Researchers have employed a wide range of measurement strategies to capture various aspects of irritability in child and adolescent samples, such as indexing mood versus behavior or persistent irritability versus temper
```

### Paper 34/44 — `P-08974AD612`
- **paper_id:** `P-08974AD612`
- **Title:** A Systematic Review and Meta-analysis of Neuroimaging in Oppositional Defiant Disorder (ODD) and Conduct Disorder (CD) Taking Attention-Deficit Hyperactivity Disorder (ADHD) Into Account
- **Authors:** Noordermeer SD, Luman M, Oosterlaan J (2016) · **Venue:** Neuropsychology review
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside adhd)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 172 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Oppositional defiant disorder (ODD) and conduct disorder (CD) are common behavioural disorders in childhood and adolescence and are associated with brain abnormalities. This systematic review and meta-analysis investigates structural (sMRI) and functional MRI (fMRI) findings in individuals with ODD/CD with and without attention-deficit hyperactivity disorder (ADHD). Online databases were searched for controlled studies, resulting in 12 sMRI and 17 fMRI studies. In line with current models on ODD/CD, studies were classified in hot and cool executive functioning (EF). Both the meta-analytic and narrative reviews showed evidence of smaller brain structures and lower brain activity in individuals with ODD/CD in mainly hot EF-related areas: bilateral amygdala, bilateral insula, right striatum, left medial/superior frontal gyrus, and left precuneus. Evidence was present in both structural and functional studies, and irrespective of the presence of ADHD comorbidity. There is strong evidence that abnormalities in the amygdala are specific for ODD/CD as compared to ADHD, and correlational studies further support the association between abnormalities in the amygdala and ODD/CD symptoms. Besides the left precuneus, there was no evidence for abnormalities in typical cool EF related structures, such as the cerebellum and dorsolateral prefrontal cortex. Resulting areas are associated with emotion-processing, error-monitoring, problem-solving and self-control; areas associated with neurocognitive and behavioural deficits implicated in ODD/CD. Our findings confirm the involvement of hot, and to a smaller extent cool, EF associated brain areas in ODD/CD, and support an integrated model for ODD/CD (e.g. Blair, Development and Psychopathology, 17(3), 865-891, 2005).
```

### Paper 35/44 — `P-80EE07E4BD`
- **paper_id:** `P-80EE07E4BD`
- **Title:** Oppositional defiant and conduct disorder: a review of the past 10 years, part I
- **Authors:** Loeber R, Burke JD, Lahey BB, Winters A et al. (2000) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with conduct disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 496 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To review empirical findings on oppositional defiant disorder (ODD) and conduct disorder (CD). Method Selected summaries of the literature over the past decade are presented. Results Evidence supports a distinction between the symptoms of ODD and many symptoms of CD, but there is controversy about whether aggressive symptoms should be considered to be part of ODD or CD. CD is clearly heterogenous, but further research is needed regarding the most useful subtypes. Some progress has been made in documenting sex differences. Symptoms that are more serious, more atypical for the child's sex, or more age-atypical appear to be prognostic of serious dysfunction. Progress has been made in the methods for assessment of ODD and CD, but some critical issues, such as combined information from different informants, remains to be addressed. A proportion of children with ODD later develop CD, and a proportion of those with CD later meet criteria for antisocial personality disorder. ODD and CD frequently co-occur with other psychiatric conditions. Conclusions Although major advances in the study of the prevalence and course of ODD and CD have occurred in the past decade, some key issues remain unanswered.
```

### Paper 36/44 — `P-5583E8CBCE`
- **paper_id:** `P-5583E8CBCE`
- **Title:** Psychiatric disorders in children with autism spectrum disorders: prevalence, comorbidity, and associated factors in a population-derived sample
- **Authors:** Simonoff E, Pickles A, Charman T, Chandler S et al. (2008) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (autism spectrum disorder) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 2028 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Autism spectrum disorders are now recognized to occur in up to 1% of the population and to be a major public health concern because of their early onset, lifelong persistence, and high levels of associated impairment. Little is known about the associated psychiatric disorders that may contribute to impairment. We identify the rates and type of psychiatric comorbidity associated with ASDs and explore the associations with variables identified as risk factors for child psychiatric disorders. Method A subgroup of 112 ten- to 14-year old children from a population-derived cohort was assessed for other child psychiatric disorders (3 months' prevalence) through parent interview using the Child and Adolescent Psychiatric Assessment. DSM-IV diagnoses for childhood anxiety disorders, depressive disorders, oppositional defiant and conduct disorders, attention-deficit/hyperactivity disorder, tic disorders, trichotillomania, enuresis, and encopresis were identified. Results Seventy percent of participants had at least one comorbid disorder and 41% had two or more. The most common diagnoses were social anxiety disorder (29.2%, 95% confidence interval [CI)] 13.2-45.1), attention-deficit/hyperactivity disorder (28.2%, 95% CI 13.3-43.0), and oppositional defiant disorder (28.1%, 95% CI 13.9-42.2). Of those with attention-deficit/hyperactivity disorder, 84% received a second comorbid diagnosis. There were few associations between putative risk factors and psychiatric disorder. Conclusions Psychiatric disorders are common and frequently multiple in children with autism spectrum disorders. They may provide targets for intervention and should be routinely evaluated in the clinical assessment of this group.
```

### Paper 37/44 — `P-CECDFBC2A9`
- **paper_id:** `P-CECDFBC2A9`
- **Title:** ADHD and Psychiatric Comorbidity: Functional Outcomes in a School-Based Sample of Children
- **Authors:** Cuffe SP, Visser SN, Holbrook JR, Danielson ML et al. (2020) · **Venue:** Journal of attention disorders
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (adhd) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 109 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective: Investigate the prevalence and impact of psychiatric comorbidities in community-based samples of schoolchildren with/without ADHD. Method: Teachers and parents screened children in South Carolina (SC; n = 4,604) and Oklahoma (OK; n = 12,626) for ADHD. Parents of high-screen and selected low-screen children received diagnostic interviews (SC: n = 479; OK: n = 577). Results: Psychiatric disorders were increased among children with ADHD and were associated with low academic performance. Conduct disorder/oppositional defiant disorder (CD/ODD) were associated with grade retention (ODD/CD + ADHD: odds ratio [OR] = 3.0; confidence interval [CI] = [1.5, 5.9]; ODD/CD without ADHD: OR = 4.0; CI = [1.7, 9.7]). School discipline/police involvement was associated with ADHD alone (OR = 3.2; CI = [1.5, 6.8]), ADHD + CD/ODD (OR = 14.1, CI = [7.3, 27.1]), ADHD + anxiety/depression (OR = 4.8, CI = [1.6, 14.8]), and CD/ODD alone (OR = 2.8, CI = [1.2, 6.4]). Children with ADHD + anxiety/depression had tenfold risk for poor academic performance (OR = 10.8; CI = [2.4, 49.1]) compared to children with ADHD alone. This should be interpreted with caution due to the wide confidence interval. Conclusion: Most children with ADHD have psychiatric comorbidities, which worsens functional outcomes. The pattern of outcomes varies by type of comorbidity.
```

### Paper 38/44 — `P-E3B99861FE`
- **paper_id:** `P-E3B99861FE`
- **Title:** Clinical relevance of the primary findings of the MTA: success rates based on severity of ADHD and ODD symptoms at the end of treatment
- **Authors:** Swanson JM, Kraemer HC, Hinshaw SP, Arnold LE et al. (2001) · **Venue:** Journal of the American Academy of Child and Adolescent Psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (adhd) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 751 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives To develop a categorical outcome measure related to clinical decisions and to perform secondary analyses to supplement the primary analyses of the NIMH Collaborative Multisite Multimodal Treatment Study of Children With Attention-Deficit/Hyperactivity Disorder (MTA). Method End-of-treatment status was summarized by averaging the parent and teacher ratings of attention-deficit/hyperactivity disorder and oppositional defiant disorder symptoms on the Swanson, Nolan, and Pelham, version IV (SNAP-IV) scale, and low symptom-severity ("Just a Little") on this continuous measure was set as a clinical cutoff to form a categorical outcome measure reflecting successful treatment. Three orthogonal comparisons of the treatment groups (combined treatment [Comb], medication management [MedMgt], behavioral treatment [Beh], and community comparison [CC]) evaluated hypotheses about the MTA medication algorithm ("Comb + MedMgt versus Beh + CC"), multimodality superiority ("Comb versus MedMgt"), and psychosocial substitution ("Beh versus CC"). Results The summary of SNAP-IV ratings across sources and domains increased the precision of measurement by 30%. The secondary analyses of group differences in success rates (Comb = 68%; MedMgt = 56%; Beh = 34%; CC = 25%) confirmed the large effect of the MTA medication algorithm and a smaller effect of multimodality superiority, which was now statistically significant (p Conclusion These secondary analyses confirm the primary findings and clarify clinical decisions about the choice between multimodal and unimodal treatment with medication.
```

### Paper 39/44 — `P-C656DA404E`
- **paper_id:** `P-C656DA404E`
- **Title:** Psychiatric comorbidity in children and adolescents with ADHD: A systematic review and meta-analysis
- **Authors:** Njardvik U, Wergeland GJ, Riise EN, Hannesdottir DK et al. (2025) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (adhd) with secondary mention)
- **Discipline Hint:** `clinical_psychology` | **Track:** `epidemiology_public_health` | **Design Hint:** `meta_analysis` | **Citations:** 61 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Attention Deficit Hyperactivity Disorder (ADHD) is a neurodevelopmental disorder with estimated worldwide prevalence of 7.2 % in children and adolescents. Comorbidity of psychiatric disorders is considered common in ADHD and has been found to contribute to poorer prognosis. Despite decades of research, the actual prevalence of comorbid psychiatric disorders in children and adolescents with ADHD is unclear. The purpose of this systematic review and meta-analysis was to investigate the prevalence of comorbid disorders in children and adolescents with ADHD. Embase OVID, Ovid MEDLINE and PsycINFO were systematically searched for eligible studies published up to February 2025. In total 121 studies involving 39,894 children and adolescents with ADHD diagnosis were included. The most common comorbid disorders were Oppositional Defiant Disorder (34.7 %), Behavior Disorders (30.7 %), Anxiety Disorders (18.4 %), Specific phobias (11.0 %), Enuresis (10.8 %), and Conduct Disorder (CD) (10.7 %). All individual disorders studied had a higher prevalence among children and adolescents with ADHD than in the general population. Few gender differences were found; higher prevalence of CD among boys and higher of OCD in girls. The findings indicate that comorbid psychiatric disorders are highly prevalent in children and adolescents with ADHD and must be considered in both assessment and treatment of ADHD. PROSPERO registration: ID CRD42022359965.
```

### Paper 40/44 — `P-43EB33E4C4`
- **paper_id:** `P-43EB33E4C4`
- **Title:** Conduct disorder and oppositional defiant disorder in a national sample: developmental epidemiology
- **Authors:** Maughan B, Rowe R, Messer J, Goodman R et al. (2004) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with conduct disorder)
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `epidemiological_cohort` | **Citations:** 371 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Despite an expanding epidemiological evidence base, uncertainties remain over key aspects of the epidemiology of the 'antisocial' disorders in childhood and adolescence. Methods We used cross-sectional data on a nationally representative sample of 10,438 5-15-year-olds drawn from the 1999 British Child Mental Health Survey to examine age trends, gender ratios and patterns of comorbidity in DSM-IV Conduct Disorder (CD) and Oppositional Defiant Disorder (ODD). Results CD was significantly more common in boys than girls, and increased in prevalence with age. Among children who met diagnostic criteria for CD, status violations and other non-aggressive conduct problems increased with age, while aggressive symptoms became less common. Gender differences in ODD varied by reporter. Estimates of age trends in ODD depended heavily on treatment of overlaps with CD. Following DSM-IV guidelines (where ODD is not diagnosed in the presence of CD), rates of ODD fell with age; if that constraint was released, clinically significant rates of oppositionality persisted at similar levels from early childhood to middle adolescence. CD and ODD showed high levels of overlap, and both diagnoses showed substantial comorbidity with other non-antisocial disorders. Conclusions Results from this large-scale study confirm and extend previous findings in the epidemiology of the disruptive behaviour disorders.
```

### Paper 41/44 — `P-FF52894C6F`
- **paper_id:** `P-FF52894C6F`
- **Title:** Pharmacokinetics and Perceptions of Children and Young Adults Using Cannabis for Attention-Deficit/Hyperactivity Disorder and Oppositional Defiant Disorder: Protocol for a Mixed Methods Proof-of-Concept Study
- **Authors:** Mansell H, Quinn D, Kelly LE, Szafron M et al. (2021) · **Venue:** JMIR research protocols
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with attention-deficit/hyperactivity disorder)
- **Discipline Hint:** `psychopharmacology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundDespite the lack of evidence on the use of cannabis for the treatment of attention-deficit/hyperactivity disorder (ADHD), the growing perception that cannabis is safe has led more patients and caregivers to self-medicate. Some psychiatrists now authorize medicinal cannabis for patients with ADHD with features of oppositional defiant disorder (ODD) to curtail the unregulated (ie, self-medicated) use of recreational cannabis or to offer a therapeutic option to those who continue to experience symptoms after exhausting all other treatment options.ObjectiveThis protocol aims to explore the perceived effectiveness and pharmacokinetics of cannabis in youth and young adults, who are currently taking it as part of their treatment plan for ADHD with features of ODD, under the supervision of a psychiatrist.MethodsPatients between the ages of 12 and 25 years with a diagnosis of ADHD and features of ODD, who are currently taking cannabis herbal extract (at a Δ9-tetrahydrocannabinol [THC]:cannabidiol [CBD] ratio of 1:20) as a treatment adjunct to stimulant pharmacotherapy will be recruited. A sample size of 10-20 individuals is estimated. The study interview will consist of (1) validated symptom rating scales (Swanson, Nolan, and Pelham-IV Questionnaire [SNAP-IV], 90-item; Patient Health Questionnaire, 9-item [PHQ-9]; and Screen for Child Anxiety Related Emotional Disorders [SCARED] tool to measure symptoms of ADHD and ODD, depression, and anxiety, respectively); (2) a semistructured interview to probe the experiences of using cannabis; and (3) a cannabis side effects survey. A cannabis product sample as well as 2 blood samples (a trough level and 2-hour postdose level) will be collected to measure plasma concentrations of cannabinoids and relevant metabolites (THC, CBD, 11-hydroxy-THC, 7-hydroxy-CBD, cannabichromene, and 11-nor-9-carboxy-THB) using liquid chromatography–tandem mass spectrometry (LC–MS/MS). Self-report rating scales (SNAP-IV, SCARED, and PHQ-9) will be scored in accordance with standard protocols and compared to retrospective scores obtained from the participant’s chart. Demographic variables (age, weight, and race), symptom scores, and blood levels (peaks and troughs) of THC, CBD, cannabichromene (CBC), and metabolites will be summarized using descriptive statistics. Relationships between plasma concentrations and symptom scores will be determined using analysis of variance, and multiple regression analysis will be performed to determine associations between plasma concentrations and demographic variables (age, weight, and ethnicity). The qualitative data will be audio-recorded and transcribed and organized into themes.ResultsThe protocol was approved by the Biomedical Research Ethics Board at the University of Saskatchewan (protocol #1726), and recruitment began in May 2021.ConclusionsThis proof-of-concept study will explore the potential treatment effectiveness of medical cannabis in participants with ADHD and ODD through a mixed methods approach to inform future research in this area.International Registered Report Identifier (IRRID)DERR1-10.2196/31281

INTRODUCTION:
BackgroundAttention-deficit/hyperactivity disorder (ADHD) is one of the most common mental health conditions in children, with an estimated worldwide prevalence of 7.2% [1]. This chronic neurobehavioral disorder is characterized by inattention and hyperactivity-impulsivity and affects both children and teens, with up to 60% of those affected exhibiting symptoms into adulthood [2]. Treatment of ADHD typically involves nonpharmacologic strategies (eg, healthy diet, education, and cognitive and behavioral interventions), and pharmacologic therapy with a psychostimulant (eg, methylphenidate) [3]. While stimulant pharmacotherapy is effective for treating the core symptoms of ADHD, in approximately 70%-90% of cases, symptoms of aggression are less likely to respond. Approximately 35%-65% of children with ADHD exhibit comorbid disruptive behavior disorders (DBDs; oppositional defiant disorder [ODD], or conduct disorder) [4,5], and a substantial number continue to exhibit aggressive and disruptive behaviors even after stimulant treatment [4
```

### Paper 42/44 — `P-9C9896CFE0`
- **paper_id:** `P-9C9896CFE0`
- **Title:** The comorbidity of ADHD in the general population of Swedish school-age children
- **Authors:** Kadesjö B, Gillberg C (2001) · **Venue:** Journal of child psychology and psychiatry, and allied disciplines
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (adhd) with secondary mention)
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `qualitative` | **Citations:** 302 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study examined patterns of comorbid/associated diagnoses and associated problems in a population sample of children with and without DSM-III-R attention-deficit hyperactivity disorder (ADHD). Half (N = 409) of a mainstream school population of Swedish 7-year-olds were clinically examined, and parents and teachers were interviewed and completed questionnaires. The children were followed up 2-4 years later. Eighty-seven per cent of children meeting full criteria for ADHD (N = 15) had one or more and 67% at least two--comorbid diagnoses. The most common comorbidities were oppositional defiant disorder and developmental coordination disorder. Children with subthreshold ADHD (N = 42) also had very high rates of comorbid diagnoses (71% and 36%), whereas those without ADHD (N = 352) had much lower rates (17% and 3%). The rate of associated school adjustment, learning, and behaviour problems at follow-up was very high in the ADHD groups. We concluded that pure ADHD is rare even in a general population sample. Thus, studies reporting on ADHD cases without comorbidity probably refer to highly atypical samples. By and large, such studies cannot inform rational clinical decisions.
```

### Paper 43/44 — `P-1763D9C369`
- **paper_id:** `P-1763D9C369`
- **Title:** Executive functioning, temporal discounting, and sense of time in adolescents with attention deficit hyperactivity disorder (ADHD) and oppositional defiant disorder (ODD)
- **Authors:** Barkley RA, Edwards G, Laneri M, Fletcher K et al. (2001) · **Venue:** Journal of abnormal child psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside adhd)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 370 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Clinic-referred teens (ages 12-19) with ADHD and ODD (N = 101) were compared to community control (CC) teens, equated for age and sex, (N = 39) on a variety of psychological tasks assessing executive functioning (EF), temporal reward discounting, and time estimation and reproduction. A factor analysis reduced the EF measures to three dimensions, representing CPF Inattention, Working Memory, and CPT Inhibition. Results indicated that the ADHD group had significantly more CPT Inattention than the CC group. No differences were found for Working Memory or CPT Inhibition. The ADHD group displayed significantly greater temporal discounting of delayed hypothetical monetary rewards relative to immediate ones and manifested more impaired time reproduction, but not time estimation, than did the CC group. Main effects for level of IQ were found only on the Working Memory factor and largely did not interact with the group factor otherwise. The group differences in CPT Inattention, temporal discounting, and time reproduction were not a function of level of comorbid oppositional defiant disorder, delinquency, or anxiety-depression. Results are reasonably consistent with past research on EF and sense of time in children with ADHD and extend these findings to the adolescent age group. Problems with working memory and CPT inhibition found in prior studies of children with ADHD, however, were not evident here, perhaps owing to age-related improvements or insufficient task difficulty.
```

### Paper 44/44 — `P-C41A18861C`
- **paper_id:** `P-C41A18861C`
- **Title:** Attention-Deficit/Hyperactivity Disorder and Monetary Delay Discounting: A Meta-Analysis of Case-Control Studies
- **Authors:** Jackson JN, MacKillop J (2016) · **Venue:** Biological psychiatry. Cognitive neuroscience and neuroimaging
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (attention-deficit/hyperactivity disorder) with secondary mention)
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 124 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background A growing number of studies have investigated delay discounting, a behavioral economic index of impulsivity, and its relevance to attention deficit hyperactivity disorder (ADHD), but with mixed findings. The current meta-analysis synthesizes the literature on the relationship between monetary delay discounting and ADHD in studies using case-control designs. Specifically, the objectives were: 1) to characterize the aggregated differences in monetary delay discounting between individuals with ADHD (cases) and controls in studies using categorical case-control designs; 2) to examine potential differences based on sample age ( 18), reward outcome (real vs. hypothetical), and prevalence of conduct disorder and oppositional defiant disorder in the sample; and 3) to evaluate potential small-study (publication) bias in the literature. Methods From 567 candidate articles, 21 independent investigations yielded 25 case-control comparisons (total N =3,913). Random effects meta-analysis was conducted using Cohen's d as the common effect size. Publication bias was evaluated using fail-safe N, Begg-Mazumdar and Egger tests, and metaregression of publication year and effect size. Results Across studies, a statistically significant difference of medium magnitude effect size was present for the case-control comparisons ( d =0.43; p -15 ). No significant differences based on sample age, reward outcome, or comorbid status was detected. Minimal heterogeneity and evidence of publication bias was present. Conclusions These findings provide robust evidence that delay discounting is significantly elevated among individuals with ADHD compared to controls. Gaps in the literature and the importance of characterizing the neural and genetic bases of this relationship are discussed.
```
