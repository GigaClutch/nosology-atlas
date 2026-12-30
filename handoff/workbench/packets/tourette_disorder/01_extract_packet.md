# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`tourette_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/tourette_disorder/01_extractions.json`
- **Papers in Packet:** 43 (including 20 scouted landmarks) across 16 disciplines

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

# TARGET DIAGNOSIS: Tourette's Disorder (`tourette_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `neurodevelopmental` | **Prevalence:** ~0.5–0.8% children / ~0.1% adults
- **DSM-5-TR:** F95.2 | **ICD-11:** 8A05.00 | **HiTOP:** Neurodevelopmental
- **Summary:** Chronic childhood-onset motor and vocal tics; high genetic and clinical triad with OCD and ADHD, plus recent sociological interest in social-media-associated functional tics.
- **Total Corpus Surveyed:** 64 works | **Core Packet:** 43 works across 16 disciplines
- **Relevance Mix:** comorbidity_interface: 3, core_primary: 39, manifestation_subtopic: 1
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Bioethics & Mental Health Law: 2, Clinical Psychology: 4, Cognitive Psychology & Science: 1, Critical Psychiatry: 1, Developmental Psychology: 3, Epidemiology: 2, Genetics & Genomics: 4, History of Psychiatry: 3, Lived Experience & Mad Studies: 2, Neuroscience: 1, Phenomenology: 2, Philosophy of Psychiatry: 2, Psychiatry & Clinical Medicine: 10, Psychopharmacology: 2, Sociology: 2

Write ONLY the valid JSON array to: `outputs/tourette_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/43 — `P-EC48030214`
- **paper_id:** `P-EC48030214`
- **Title:** European clinical guidelines for Tourette syndrome and other tic disorders—version 2.0. Part I: assessment
- **Authors:** Natalia Szejko, Sally J. Robinson, Andreas Hartmann, Christos Ganos et al. (2021) · **Venue:** European Child & Adolescent Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 193 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
In 2011 a working group of the European Society for the Study of Tourette Syndrome (ESSTS) has developed the first European assessment guidelines for Tourette syndrome (TS). Now, we present an updated version 2.0 of these European clinical guidelines for Tourette syndrome and other tic disorders, part I: assessment. Therefore, the available literature has been thoroughly screened, supplemented with national guidelines across countries and discussions among ESSTS experts. Diagnostic changes between DSM-IV and DSM-5 classifications were taken into account and new information has been added regarding differential diagnoses, with an emphasis on functional movement disorders in both children and adults. Further, recommendations regarding rating scales to evaluate tics, comorbidities, and neuropsychological status are provided. Finally, results from a recently performed survey among ESSTS members on assessment in TS are described. We acknowledge that the Yale Global Tic Severity Scale (YGTSS) is still the gold standard for assessing tics. Recommendations are provided for scales for the assessment of tics and psychiatric comorbidities in patients with TS not only in routine clinical practice, but also in the context of clinical research. Furthermore, assessments supporting the differential diagnosis process are given as well as tests to analyse cognitive abilities, emotional functions and motor skills.

INTRODUCTION:
According to DSM-5, tics are defined as sudden, rapid, recurrent, non-rhythmic movements or vocalisations usually appearing in bouts while waxing and waning in frequency, intensity, number, complexity, and kind of tic [1]. Tic disorders including Tourette syndrome (TS) typically first appear in childhood, mostly between age 5 and 6 years [2]. TS encompasses the combination of chronic (more than 1 year) motor and vocal tics. Although the diagnosis of TS is in most cases straightforward, the condition is often under-recognised and many patients receive the correct diagnosis many years after the onset of symptoms. In these cases, delayed access to appropriate treatments both for tics and for commonly occurring neuropsychiatric comorbidities such as obsessive–compulsive disorder (OCD) and attention deficit/hyperactivity disorder (ADHD) may hamper psychosocial development and negatively impact quality of life. Therefore, both early recognition of tics and appropriate assessment of neuropsychiatric comorbidities, even those subclinical, are mandatory steps in the evaluation and treatment of patients with TS [3].In 2011, experts of the European Society for the Study of Tourette Syndrome (ESSTS) have developed the first European guidelines in four parts [4–7]. Here, we present a revised and updated version of the original 2011 European Guidelines part 1: assessment. With these guidelines, we offer practical aids for clinicians from the neighbouring fields of psychiatry, neurology, paediatrics and psychology on how to assess the various characteristics of patients with tic disorder.

METHODS:
For the new version of part I of the European clinical guidelines, we conducted a literature search, primarily aiming at detecting relevant research on the assessment of tics as well as co-existing comorbid conditions, and on quality of life, published after first guidelines between January 2011 and May 2021. Our systematic approach was based on the search in PubMed, Ovid, Web of Science, Embase, and APA Psych Info conducted on March 2020 and again on May 31, 2021. We searched for articles reporting about assessment of tics and TS using the search terms “tics” AND/OR “Tourette” AND/OR “assessment” AND/OR “scales” AND/OR “quality of life” AND/OR “OCD” AND/OR “ADHD” AND/OR “depression” AND/OR “anxiety”. Reviews and meta-analyses in the area were further searched for relevant citations. In addition, the reference lists of the articles identified were reviewed for additional studies. In addition to the studies identified through systematic review, to make the publication list as comprehensive as possible, studies still in press and not officially published were added by the authors (i.e. through precedent knowledge about relevant p
```

### Paper 2/43 — `P-F597C719BA`
- **paper_id:** `P-F597C719BA`
- **Title:** Tourette’s disorder in children and adolescents
- **Authors:** Donald E. Greydanus, Julia Tullio (2020) · **Venue:** Translational Pediatrics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `developmental_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 28 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Tourette’s disorder (TD) is one of the five American Psychiatric Association’s 2013 Diagnostic and Statistical Manual of Mental Disorders (DSM-5) classifications of tic disorders. Eponymously linked with the noted 19th century French physician, Gilles de la Tourette [1857–1904], this disorder is identified in 0.3% to 0.7% of the population. It is characterized as a familial neuropsychiatric condition with multiple motor tics and vocal tics (one or more) present for more than 1 year with varying severity. The underlying pathophysiology involves dysfunctional activity of the basal ganglia and circuitry of the frontal cortex as well as dorsolateral striatum deficits. Contributory factors include genetic features interacting with milieu influences. A number of comorbid disorders are seen including obsessive-compulsive disorder (OCD) and attention-deficit/hyperactivity disorder (ADHD). Concepts of management are considered including behavioral therapy and pharmacologic approaches with alpha-adrenoceptor agonists, atypical antipsychotics (AAs), haloperidol, pimozide and others. Other management includes botulinum injections and deep brain stimulation in adults.

INTRODUCTION:
Tic disorders are among the most common neurodevelopmental disorders (neuropsychiatric conditions) in the pediatric population (i.e., children, adolescents) (1-6). The American Psychiatric Association’s Diagnostic and Statistical Manual of Mental Disorders, 5th edition (DSM-5) lists five tic disorders: provisional tic disorder, persistent (chronic) motor or vocal tic disorder, Tourette’s disorder (TD), other specified tics disorders, and unspecified tic disorders (1). This discussion on TD presents basic definitions, epidemiology, etiologic considerations, co-morbidities, clinical features, and management concepts for TD. It begins with basic definitions of the three main tic disorders: provisional tic disorder, persistent (chronic) motor or vocal tic disorder, and TD.

DEFINITIONS:
Tics (habit spasms) are movements that are sudden, brief, purposeless and involuntary (1,2). The term, stereotypies, refers to movements that more prolonged than tics; they are purposeless, rhythmic, and repetitive. Stereotypies are impulsive, specific to each patient, and usually begin under age 3 years (7).Tics are typically classified in three types: motor tics, vocal tics and sensory tics. Tic disorders are placed by the American Psychiatric Association’s DSM-5 in the category of Motor Disorders within the Neurodevelopmental Disorders category (1). These tic disorders begin under age 18 years and are not due to other underlying disorders such as substance use disorders (cocaine substance use disorders, others), Huntington’s disease, or post-viral encephalitis (1). The DSM-5 taxonomy removed the term, stereotype, from definition of a tic and also added a new specifier, tic-related, to its obsessive-compulsive disorder (OCD) (1).Provisional tic disorder is defined in a person who develops single or multiple tics (motor and/or vocal) for less than 1 year before the age of 18 years (1). This condition is not due to substance use disorders or medial disorders as noted before. Also, the criteria for TD or persistent (chronic) motor or vocal tic disorder are not met (as discussed below). The tics can be worsened with stress and they can be voluntarily suppressed for periods of time ranging from minutes to hours. Disappearance of these tics within weeks of onset is the norm.Persistent (chronic) motor or vocal tic disorder refers to a condition in which there is single or multiple tics that are either motor or vocal but not both types (1,2,4,5). This condition is present for over 1 year and the tics can vary in intensity as well as frequency. The tics are not due to substance use disorder or other medical illness as noted. The DSM-5 criteria for TD are not met.TD is a neurodevelopmental (neuropsychiatric) disorderCharacterized as a familial condition with multiple motor tics as well as vocal tics (one or more) present for more than 1 year with of varying severity (1-6). As with the other tics, the condition is not due to substance use disorder or medical illnesses noted (i.
```

### Paper 3/43 — `P-4E38512DA1`
- **paper_id:** `P-4E38512DA1`
- **Title:** Current understanding of the genetics of Tourette syndrome
- **Authors:** Wei‐De Lin, Fuu‐Jen Tsai, I‐Ching Chou (2022) · **Venue:** Biomedical Journal
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 70 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Gilles de la Tourette syndrome (TS) is a common, childhood-onset psychiatric disorder characterized by persistent motor and vocal tics. It is a heterogeneous disorder in which the phenotypic expression may be affected by environmental factors, such as immune responses. Furthermore, several studies have shown that genetic factors play a vital role in the etiology of TS, as well as its comorbidity with other disorders, including attention deficit hyperactivity disorder, obsessive-compulsive disorder, and autism spectrum disorder. TS has a complex inheritance pattern and, according to various genetic studies, several genes and loci have been correlated with TS. Genome-wide linkage studies have identified Slit and Trk-like 1 (SLITRK1) and histidine decarboxylase (HDC) genes, and candidate gene association studies have extensively investigated the dopamine and serotonin system genes, but there have been no consistent results. Moreover, genome-wide association studies have implicated several genetic loci; however, larger study cohorts are needed to confirm this. Copy number variations, which are polymorphisms in the number of gene copies due to chromosomal deletions or duplications, are considered another significant source of mutations in TS. In the last decade, whole genome/exome sequencing has identified several novel genetic mutations in patients with TS. In conclusion, more studies are needed to reveal the exact mechanisms of underlying TS, which may help to provide more information on the prognosis and therapeutic plans for TS.

HERITABILITY AND RISK FACTORS:
Decades of research have established that genetic factors have a significant impact on TS [1]. Several studies have shown that TS is familial [3,4]. However, a twin study found that the concordance rate was 53% and 8% for monozygotic and dizygotic twins, respectively. This clearly demonstrates that TS is not entirely determined by genes [3]. Therefore, it is thought to be a complex disease caused by multiple factors, including genetic predispositions and environmental triggers. OCD is a common comorbidity in patients with TS, and familial studies have shown that these two diseases seem to have some common genetic susceptibilities [[5], [6], [7], [8]]. Studies using segregation analysis in affected families showed that TS manifested in an autosomal dominant pattern with variable phenotypes, including chronic tic disorders, and OCD [7,9]. However, more recent studies support polygenic or oligogentic inheritance models [3].Some studies have suggested that environmental factors that lead to immune activation can influence a subgroup of patients with TS and OCD. Part of this association may be due to the similarity between TS and Sydenham's Chorea, which is caused by group A β-hemolytic streptococcus (GABHS) infection [10,11]. Specifically, some immune studies have shown that infections, such as pediatric autoimmune neuropsychiatric diseases associated with streptococcal infections (PANDAS), may induce or increase the susceptibility of individual to tics and related characteristics via abnormal humoral immune responses directed against self-tissue antigens. Cross-sectional [[11], [12], [13]] and longitudinal research [14] support an association between GABHS infection and the onset or exacerbation of pediatric OCD, TS, and tic disorders. However, other prospective longitudinal study results suggest no obvious relationship between new GABHS infections and symptom exacerbations in groups of patients with TS and/or OCD [15]. Since its first definition in 1998, PANDAS has been considered controversial. Another PANDAS-related disorder, pediatric acute-onset neuropsychiatric syndrome (PANS), has been proposed. PANS is characterized by sudden onset of OCD and/or severe dietary restrictions, and at least one other accompanying cognitive, motor, behavioral, or emotional symptoms, but no streptococcal infection. Better definition of clinical manifestations, precise biological markers, neuroimaging tests, and systematic data collection are needed to determine which of the available diagnostic tests are most discriminating for a PANDAS/PANS diagnosis; this will also help to
```

### Paper 4/43 — `P-5219F02F58`
- **paper_id:** `P-5219F02F58`
- **Title:** Candidate Genes and Pathways Associated with Gilles de la Tourette Syndrome—Where Are We?
- **Authors:** Amanda M. Levy, Peristera Paschou, Zeynep Tümer (2021) · **Venue:** Genes
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 19 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Gilles de la Tourette syndrome (GTS) is a childhood-onset neurodevelopmental and -psychiatric tic-disorder of complex etiology which is often comorbid with obsessive-compulsive disorder (OCD) and/or attention deficit hyperactivity disorder (ADHD). Twin and family studies of GTS individuals have shown a high level of heritability suggesting, that genetic risk factors play an important role in disease etiology. However, the identification of major GTS susceptibility genes has been challenging, presumably due to the complex interplay between several genetic factors and environmental influences, low penetrance of each individual factor, genetic diversity in populations, and the presence of comorbid disorders. To understand the genetic components of GTS etiopathology, we conducted an extensive review of the literature, compiling the candidate susceptibility genes identified through various genetic approaches. Even though several strong candidate genes have hitherto been identified, none of these have turned out to be major susceptibility genes yet.

1. INTRODUCTION:
Gilles de la Tourette syndrome (GTS) is a complex early-onset neurodevelopmental/-psychiatric disorder with a prevalence between 0.52% and 0.77% in children [1,2]. GTS is one of the four tic disorders included in the fifth edition of the American Diagnostic and Statistical Manual of Mental Disorders (DSM-5): GTS, persistent (chronic) tic disorder (CTD), provisional tic disorder, and other specified and unspecified tic disorders. Diagnostic criteria for GTS are the presence of multiple motor tics and at least one vocal tic persisting for at least one year with onset of the first tic before age 18 [3]. Diagnostic criteria for CTD includes all of these criteria that exception that an individual has either motor or vocal tics, but not both. Provisional tic disorder meets all of the criteria for GTS except for the fact that tics do not last longer than 12 months. Finally, it is categorized as other specified and unspecified tic disorder when none of the above criteria are met [3]. Recently, the term “tic spectrum disorders” was suggested to replace the GTS and CTD diagnoses [4]. In addition to tics, most GTS individuals present a variety of symptoms due to comorbidities, the most common of which are obsessive-compulsive disorder (OCD) and/or attention deficit hyperactivity disorder (ADHD), and to a lesser extent autism spectrum disorder (ASD), migraine, anxiety, depression, sleep disorders, and rage attacks, implying an overlapping etiology [5,6,7,8,9,10]. Several neurotransmitter systems have been implicated in disease pathogenesis and amongst these, the dopaminergic and the serotonergic pathways are the most widely studied.GTS is a complex disorder, where several environmental factors (such as streptococcus infections, birth complications and maternal smoking) are thought to interact with multiple genes in yet undiscovered ways [11]. Altered immune regulation is also suggested to predispose to inflammation and infection, thereby triggering GTS [11], and there is growing evidence for dysregulation of the brain’s resident immune cells, the microglia [12]. Several lines of evidence suggest that GTS has a strong genetic component [13], and it has been suggested as one of the non-Mendelian neuropsychiatric disorders with the highest heritability [9]. However, the identification of susceptibility genes has been challenging, which is likely due to the complex and heterogeneous genetic architecture of GTS, wherein common and rare variants in several different genes and biological pathways are involved. Even though neurophysiology and neuroimaging studies suggest that GTS is associated with altered synaptic neurotransmission, the pathophysiology is far from understood, which also hampers the identification of possible associated genetic factors. The overall results of the hitherto genetic studies suggest that in lieu of one or more major susceptibility loci, several rare and low-penetrance variants account for the genetic risk factors in GTS etiology.We have performed an extensive review of the literature to compile the candidate GTS susceptibility genes identified th
```

### Paper 5/43 — `P-432FD480B4`
- **paper_id:** `P-432FD480B4`
- **Title:** Enhancing neuroimaging genetics through meta-analysis for Tourette syndrome (ENIGMA-TS): A worldwide platform for collaboration
- **Authors:** Peristera Paschou, Yin Hua Jin, Kirsten Müller‐Vahl, Harald E. Möller et al. (2022) · **Venue:** Frontiers in Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Tourette Syndrome (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Tourette syndrome (TS) is characterized by multiple motor and vocal tics, and high-comorbidity rates with other neuropsychiatric disorders. Obsessive compulsive disorder (OCD), attention deficit hyperactivity disorder (ADHD), autism spectrum disorders (ASDs), major depressive disorder (MDD), and anxiety disorders (AXDs) are among the most prevalent TS comorbidities. To date, studies on TS brain structure and function have been limited in size with efforts mostly fragmented. This leads to low-statistical power, discordant results due to differences in approaches, and hinders the ability to stratify patients according to clinical parameters and investigate comorbidity patterns. Here, we present the scientific premise, perspectives, and key goals that have motivated the establishment of the Enhancing Neuroimaging Genetics through Meta-Analysis for TS (ENIGMA-TS) working group. The ENIGMA-TS working group is an international collaborative effort bringing together a large network of investigators who aim to understand brain structure and function in TS and dissect the underlying neurobiology that leads to observed comorbidity patterns and clinical heterogeneity. Previously collected TS neuroimaging data will be analyzed jointly and integrated with TS genomic data, as well as equivalently large and already existing studies of highly comorbid OCD, ADHD, ASD, MDD, and AXD. Our work highlights the power of collaborative efforts and transdiagnostic approaches, and points to the existence of different TS subtypes. ENIGMA-TS will offer large-scale, high-powered studies that will lead to important insights toward understanding brain structure and function and genetic effects in TS and related disorders, and the identification of biomarkers that could help inform improved clinical practice.
```

### Paper 6/43 — `P-49FF0E7D49`
- **paper_id:** `P-49FF0E7D49`
- **Title:** European clinical guidelines for Tourette syndrome and other tic disorders: summary statement
- **Authors:** Kirsten R Müller-Vahl, Natalia Szejko, Cara Verdellen, Veit Roessner et al. (2022) · **Venue:** European child & adolescent psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 87 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In 2011 a working group of the European Society for the Study of Tourette syndrome (ESSTS) developed the first European Guidelines for Tourette syndrome (TS) published in the ECAP journal. After a decade ESSTS now presents updated guidelines, divided into four sections: Part I: assessment, Part II: psychological interventions, Part III: pharmacological treatment and Part IV: deep brain stimulation (DBS). In this paper, we summarise new developments described in the guidelines with respect to assessment and treatment of tics. Further, summary findings from a recent survey conducted amongst TS experts on these same topics are presented, as well as the first European patient representative statement on research. Finally, an updated decision tree is introduced providing a practical algorithm for the treatment of patients with TS. Interestingly, in the last decade there has been a significant shift in assessment and treatment of tics, with more emphasis on non-pharmacological treatments.
```

### Paper 7/43 — `P-D3977243A6`
- **paper_id:** `P-D3977243A6`
- **Title:** European clinical guidelines for Tourette syndrome and other tic disorders-version 2.0. Part II: psychological interventions
- **Authors:** Per Andrén, Ewgeni Jakubovski, Tara L Murphy, Katrin Woitecki et al. (2022) · **Venue:** European child & adolescent psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 113 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Part II of the European clinical guidelines for Tourette syndrome and other tic disorders (ECAP journal, 2011) provides updated information and recommendations for psychological interventions for individuals with tic disorders, created by a working group of the European Society for the Study of Tourette Syndrome (ESSTS). A systematic literature search was conducted to obtain original studies of psychological interventions for tic disorders, published since the initial European clinical guidelines were issued. Relevant studies were identified using computerized searches of the MEDLINE and PsycINFO databases for the years 2011-2019 and a manual search for the years 2019-2021. Based on clinical consensus, psychoeducation is recommended as an initial intervention regardless of symptom severity. According to a systematic literature search, most evidence was found for Habit Reversal Training (HRT), primarily the expanded package Comprehensive Behavioral Intervention for Tics (CBIT). Evidence was also found for Exposure and Response Prevention (ERP), but to a lesser degree of certainty than HRT/CBIT due to fewer studies. Currently, cognitive interventions and third-wave interventions are not recommended as stand-alone treatments for tic disorders. Several novel treatment delivery formats are currently being evaluated, of which videoconference delivery of HRT/CBIT has the most evidence to date. To summarize, when psychoeducation alone is insufficient, both HRT/CBIT and ERP are recommended as first-line interventions for tic disorders. As part of the development of the clinical guidelines, a survey is reported from ESSTS members and other tic disorder experts on preference, use and availability of psychological interventions for tic disorders.
```

### Paper 8/43 — `P-6CC4F420A7`
- **paper_id:** `P-6CC4F420A7`
- **Title:** The mysteries of hysteria: a historical perspective
- **Authors:** Julien Bogousslavsky (2020) · **Venue:** International review of psychiatry (Abingdon, England)
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (hysteria) with secondary mention)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `historical` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Jean-Martin Charcot started his main work on hysteria around 1870, until his death in 1893. Désiré Bourneville had triggered Charcot's interest in hysteria during his stay as an interne in his department, while Charles Richet's 1875 article on somnambulism was the trigger for Charcot to develop hypnotism. Charcot's collaborators Paul Richer, Georges Gilles de la Tourette, Paul Sollier, Joseph Babinski, Sigmund Freud and Pierre Janet subsequently became most famous in hysteria. In 1908, a "quarrel of hysteria" opposed several of Charcot's pupils, from which Babinski, who had developed the concept of "pithiatism", was considered victorious against Charcot's first successor Fulgence Raymond. There was a surge of interest in hysteria associated with war psycho-neuroses in 1914-1918, and Babinski's pupil Clovis Vincent developed a treatment called torpillage (torpedoing) against war hysteria, associating painful galvanic current discharges with "persuasion". After World War I, the neurological and psychiatric interest in hysteria again faded away, before a renewed interest at the turn of the last century. Contrary to a common view, the modernity of several of Charcot's concepts in hysteria is remarkable, still today, mainly for: (1) his traumatic theory, which encompassed psychological and certain sexual factors several years before Freud; (2) his personal evolution towards the role of emotional factors, which opened the way to Janet and Freud; (3) his claim of specific differences vs. similarities in mental states such as hypnotism, hysteria, and simulation, which has recently been confirmed by functional imaging; and (4) his "dynamic lesion" theory, which now correlates well with recently established neurophysiological mechanisms.
```

### Paper 9/43 — `P-72D9E5DD92`
- **paper_id:** `P-72D9E5DD92`
- **Title:** Autism Spectrum Disorder: Classification, diagnosis and therapy
- **Authors:** Samata R Sharma, Xenia Gonda, Frank I Tarazi (2018) · **Venue:** Pharmacology & therapeutics
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (autism spectrum disorder) with secondary mention)
- **Discipline Hint:** `psychopharmacology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 361 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Autism Spectrum Disorder (ASD) refers to a group of neurodevelopmental disorders including autism, Asperger's syndrome (AS) and pervasive developmental disorder-not otherwise specified (PDD-NOS). The new diagnostic criteria of ASD focuses on two core domains: social communication impairment and restricted interests/repetitive behaviors. The prevalence of ASD has been steadily increasing over the past two decades, with current estimates reaching up to 1 in 36 children. Hereditary factors, parental history of psychiatric disorders, pre-term births, and fetal exposure to psychotropic drugs or insecticides have all been linked to higher risk of ASD. Several scales such as the Childhood Autism Rating Scale (CARS), The Autism Spectrum Disorder-Observation for Children (ASD-OC), The Developmental, Dimensional, and Diagnostic Interview (3di), are available to aid in better assessing the behaviors and symptoms associated with ASD. Nearly 75% of ASD patients suffer from comorbid psychiatric illnesses or conditions, which may include attention-deficit hyperactivity disorder (ADHD), anxiety, bipolar disorder, depression, Tourette syndrome, and others. Both pharmacological and non-pharmacological interventions are available for ASD. Pharmacological treatments include psychostimulants, atypical antipsychotics, antidepressants, and alpha-2 adrenergic receptor agonists. These medications provide partial symptomatic relief of core symptoms of ASD or manage the symptoms of comorbid conditions. Non-pharmacological interventions, which show promising evidence in improving social interaction and verbal communication of ASD patients, include music therapy, cognitive behavioral therapy and social behavioral therapy. Hormonal therapies with oxytocyin or vasopressin receptor antagonists have also shown some promise in improving core ASD symptoms. The use of vitamins, herbal remedies and nutritional supplements in conjunction with pharmacological and behavioral treatment appear to have some effect in symptomatic improvement in ASD, though additional studies are needed to confirm these benefits. Developing novel disease-modifying therapies may prove to be the ultimate intervention for sustained improvement of symptoms in ASD.
```

### Paper 10/43 — `P-7EE9C131C7`
- **paper_id:** `P-7EE9C131C7`
- **Title:** Tics and Tourette syndrome
- **Authors:** Daryl Efron, Russell C Dale (2018) · **Venue:** Journal of paediatrics and child health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 41 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Tourette syndrome is a heterogeneous disorder. The genetic basis is complex, and both in utero and ex utero environmental factors may modify the phenotypic expression of the disorder. Inflammation related to aberrations in immune activation appears to play a pathogenic role in some cases. Multiple neurochemical pathways are involved. Rather than being a pure movement problem, tics are now understood to also have a sensory component. This has resulted in new psychological therapeutic strategies and other potential treatments. Furthermore, comorbidities are common, particularly attention-deficit hyperactivity disorder, anxiety and obsessive-compulsive disorder, and often cause more difficulties than the tics. The approach to treatment is dependent on the degree and types of impairment. For many patients, education, acceptance and understanding are all that is needed. In more severe cases, psychological and/or pharmacological interventions may be indicated. In this article, the clinical features and pathophysiology of Tourette syndrome are reviewed, and a pragmatic management approach is discussed.
```

### Paper 11/43 — `P-10D558519F`
- **paper_id:** `P-10D558519F`
- **Title:** The psychology of Tourette disorder: Revisiting the past and moving toward a cognitively-oriented future
- **Authors:** Jean-Philippe Gagné (2019) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Tourette syndrome is a neurodevelopmental disorder characterized by chronic tics (i.e., repetitive and stereotyped movements and vocalizations) and premonitory urges (i.e., aversive sensations preceding tics that are alleviated once a tic is performed). Research supports that dysfunctional neurobiological and psychological processes interact and contribute to the development and maintenance of tics. However, psychological theories of Tourette syndrome and accompanying research have mainly focused on the emotional states (e.g., anxiety and frustration) and behavioural principles (i.e., operant conditioning) that play a role in tic exacerbation. This selective review summarizes key discoveries pertaining to the emotional and behavioural aspects of Tourette syndrome but also proposes a more comprehensive, cognitively-oriented conceptualization of the disorder. Specifically, it is proposed that maladaptive beliefs about discomfort and about one's ability to cope with discomfort underlie negative appraisals of unpleasant sensory experiences in individuals with Tourette syndrome. It is further suggested that these beliefs lead individuals to perceive premonitory urges in a catastrophic manner and thereby enhance tic frequency. Concrete research avenues to empirically examine these hypotheses are outlined and clinical implications for the field of cognitive-behaviour therapy are discussed.
```

### Paper 12/43 — `P-21B1415239`
- **paper_id:** `P-21B1415239`
- **Title:** Genetic and phenotypic overlap of specific obsessive-compulsive and attention-deficit/hyperactive subtypes with Tourette syndrome
- **Authors:** M E Hirschtritt, S M Darrow, C Illmann, L Osiecki et al. (2018) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `clinical_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: The unique phenotypic and genetic aspects of obsessive-compulsive (OCD) and attention-deficit/hyperactivity disorder (ADHD) among individuals with Tourette syndrome (TS) are not well characterized. Here, we examine symptom patterns and heritability of OCD and ADHD in TS families. METHOD: OCD and ADHD symptom patterns were examined in TS patients and their family members (N = 3494) using exploratory factor analyses (EFA) for OCD and ADHD symptoms separately, followed by latent class analyses (LCA) of the resulting OCD and ADHD factor sum scores jointly; heritability and clinical relevance of the resulting factors and classes were assessed. RESULTS: EFA yielded a 2-factor model for ADHD and an 8-factor model for OCD. Both ADHD factors (inattentive and hyperactive/impulsive symptoms) were genetically related to TS, ADHD, and OCD. The doubts, contamination, need for sameness, and superstitions factors were genetically related to OCD, but not ADHD or TS; symmetry/exactness and fear-of-harm were associated with TS and OCD while hoarding was associated with ADHD and OCD. In contrast, aggressive urges were genetically associated with TS, OCD, and ADHD. LCA revealed a three-class solution: few OCD/ADHD symptoms (LC1), OCD & ADHD symptoms (LC2), and symmetry/exactness, hoarding, and ADHD symptoms (LC3). LC2 had the highest psychiatric comorbidity rates (⩾50% for all disorders). CONCLUSIONS: Symmetry/exactness, aggressive urges, fear-of-harm, and hoarding show complex genetic relationships with TS, OCD, and ADHD, and, rather than being specific subtypes of OCD, transcend traditional diagnostic boundaries, perhaps representing an underlying vulnerability (e.g. failure of top-down cognitive control) common to all three disorders.
```

### Paper 13/43 — `P-128AF00222`
- **paper_id:** `P-128AF00222`
- **Title:** Impact of Tourette Syndrome on School Measures in a Nationally Representative Sample
- **Authors:** Angelika H Claussen, Rebecca H Bitsko, Joseph R Holbrook, Jeanette Bloomfield et al. (2018) · **Venue:** Journal of developmental and behavioral pediatrics : JDBP
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 30 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVE: Children with Tourette syndrome (TS) are at risk for a variety of co-occurring conditions and learning and school problems. The purpose of this study was to determine the impact of TS and co-occurring conditions on school measures. METHODS: Parent-reported data from the 2007-2008 and 2011-2012 National Survey of Children's Health were combined (n = 129,353 children aged 6-17 yrs). Parent report of health care provider diagnosis of TS; co-occurring mental, emotional, and behavioral conditions; learning and language conditions; and school measures were assessed. School measures included type of school, individual education plan (IEP), number of school days missed, school problems, doing well in school, doing homework, and repeating a grade. Children with TS were compared with those who never had TS on school measures accounting for co-occurring conditions. RESULTS: After adjusting for demographics, compared with children without TS, children currently with TS were more likely to have an IEP, have a parent contacted about school problems, and not complete homework. After further adjusting for co-occurring conditions, only IEP status remained statistically significant. Compared with children with mild TS, children with moderate or severe TS were more likely to have an IEP, repeat a grade, encounter school problems, and not care about doing well in school. CONCLUSION: Tourette syndrome severity and co-occurring conditions are associated with school challenges and educational service needs. Awareness among health care providers, teachers and parents of the potential challenges related to both TS and co-occurring conditions would help to best support the child's education.
```

### Paper 14/43 — `P-F108E07D60`
- **paper_id:** `P-F108E07D60`
- **Title:** Tourette syndrome and dopaminergic genes: a family-based association study in the French Canadian founder population
- **Authors:** A Díaz-Anzaldúa, R Joober, J-B Rivière, Y Dion et al. (2004) · **Venue:** Molecular psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `psychiatry` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 54 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Tourette syndrome (TS) is a genetically complex disorder for which no causative genes have been unequivocally identified. Nevertheless, a number of molecular genetic studies have investigated several candidate genes, particularly those implicated in dopamine modulation. The results of these studies were inconclusive, which may be due, at least in part, to the variable ethnicity of the patients included in different studies and the chosen research design. In this study, we used a family-based association approach to investigate the implication of dopamine-related candidate genes, which had been previously reported as possibly associated with TS [genes that encode for the dopamine receptors DRD2, DRD3 and DRD4, the dopamine transporter 1 (SLC6A3) and the monoamine oxidase-A (MAO-A). The studied group was composed of 110 TS patients. These patients were selected from the French Canadian population, which displays a founder effect. Excess transmission of the 7-repeat allele of the DRD4 exon-3 VNTR polymorphism (chi(2) TDT =4.93, 1 df, P=0.026) and the putative 'high-activity' alleles of the MAO-A promoter VNTR polymorphism (chi(2) TDT =7.124, 1 df P=0.0076) were observed. These results were confirmed in a subgroup of patients with no attention deficit/hyperactivity or obsessive compulsive comorbid disorders. Haplotype analysis using one or two supplemental polymorphism in each of these genes confirmed these associations and allowed one to identify risk haplotypes. No associations were found for DRD2, DRD3 or SLC6A3. These data support the notion that DRD4 and MOA-A genes may confer an increased risk for developing TS in the French Canadian population.
```

### Paper 15/43 — `P-F17E9C7C6F`
- **paper_id:** `P-F17E9C7C6F`
- **Title:** Tourette disorder and sleep
- **Authors:** Justin L. Blaty, Lourdes M. DelRosso (2022) · **Venue:** Biomedical Journal
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 25 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Healthy sleep is of utmost importance for growth, development, and overall health. Strong evidence shows that sleep is affected negatively in patients and particularly children with Tourette Disorder (TD). There is also a frequent association of TD with Attention Deficit Hyperactivity Disorder (ADHD) which alone has negative effects on sleep and cumulatively worsens the associated sleep findings. The most consistent polysomnographic findings in patients with TD is decreased total sleep time, lower sleep efficiency and an elevated arousal index. Polysomnography studies have confirmed the presence of movements and persistence of tics during both Rapid Eye Movement (REM) and NREM sleep [1]. In general Patients with TD are found to have an increased incidence of sleep onset and sleep maintenance insomnia. Some studies have shown increased incidence of parasomnias (including sleepwalking, sleep talking and night terrors), but this may be confounded by the increased underlying sleep disruptions seen in TD. The hypersomnolence found in patients with TD is also suggested to be secondary to the underlying TD sleep disruption. There is not a significant association with sleep disordered breathing or circadian rhythm disorders and TD. Treatment of underlying TD is important for the improvement of sleep related TD manifestations and is outlined in this review.

SLEEP AND TOURETTE DISORDER (TD):
Healthy sleep is of utmost importance for growth, development, and overall health. Healthy sleep includes obtaining the right amount of sleep for age, with good quality of sleep, appropriate consolidation, continuity, and absence of a sleep disorder. Adequate sleep is important for brain development, learning, memory consolidation, emotion regulation, executive function, among other important functions [10]. Lack of sleep, sleep disruption or sleep disorders have been associated with cognitive deficits, executive dysfunction, emotional dysregulation, increased sympathetic activation, hormone dysregulation, decreased seizure threshold among other consequences [11].The American Academy of Sleep Medicine (AASM) has published an expert consensus on sleep requirements for adults and children [Table 1] [12,13]. The AASM also has published the international classification of sleep disorders that divides sleep disorders into 6 main group categories: insomnia, parasomnias, hypersomnias, sleep related movement disorders, sleep related breathing disorders (SRBD) and circadian rhythm disorders [14]. Polysomnography is the gold standard for evaluation of sleep disorders. Polysomnography assesses sleep latency, sleep continuity, arousal index, among other parameters that help identify disturbances in sleep quality or quantity [15]. These parameters are calculated from a total sleep time which is the time (in minutes) from lights off to lights on in the sleep lab during which the patient is asleep. Sleep latency is the time from lights off to the start of the first epoch of any stage of sleep, and the sleep efficiency index is the total time spent sleeping divided by the total recorded time in bed (from lights out to lights on). The time spent awake during the night after initially falling asleep detracts from the sleep efficiency index. People who are tired or have a significant sleep debt may spend more time in bed in an attempt to increase their total sleep time, but oftentimes if there is a comorbid sleep disorder or medication effect, they may not be able to fall asleep quickly despite sleepiness, or may wake up through the night, resulting in prolonged sleep latency, lower sleep efficiency and lack of resolution of daytime sleepiness symptoms. Polysomnography can identify sleep disorders such as obstructive sleep apnea (OSA) and periodic leg movement disorders and the addition of video can help in the recognition of movements and tics which may be disrupting sleep. Other methods to assess sleep include objective actigraphy which estimates total sleep time and sleep disruption, and subjective sleep diaries and questionnaires.Table 1Recommended Amount of Sleep for Pediatric & Adult Populations to promote optimal health AASM Consensus Recommendat
```

### Paper 16/43 — `P-186C40C0AE`
- **paper_id:** `P-186C40C0AE`
- **Title:** Tonic Tics in Gilles de la Tourette Syndrome
- **Authors:** Justyna Kaczyńska, Piotr Janik (2021) · **Venue:** Neuropediatrics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `epidemiology` | **Track:** `philosophy_epistemology` | **Design Hint:** `epidemiological_cohort` | **Citations:** 14 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Aim Tonic tics (TTs) are a part of a clinical picture of Gilles de la Tourette syndrome (GTS) and manifest themselves as sustained and isometric contraction of a muscle group devoid of the movement effect or accompanied by only slight visible motion. The aim of this study was to evaluate the prevalence and phenomenology of TTs, and to assess the clinical associations of TTs with tic severity and comorbidities in patients with GTS. Methods We performed a one-time registration study in a cohort of 241 consecutive outpatients with GTS aged 5 to 50 years (188 males, 153 patients under the age of 18 years). All patients were personally interviewed and examined. Results TTs occurred in 85.2% of adults and 63.9% of children and adolescents. Most frequently reported types of TTs were tensing of the abdomen (58.7%), neck (52.7%), and upper limbs (50.3%). Multivariate statistical analysis showed a significant correlation between TTs and the total number of simple tics, total number of complex tics, and age at evaluation. In the group of children and adolescents, an additional significant variable was the duration of GTS. In the group of adults, significant parameters were total number of simple tics, total number of complex tics, peak tic severity ever experienced, premonitory urges, and the presence of dystonic tics. Conclusion TTs belong to the tic spectrum, common and early symptoms of GTS, are associated with overall a greater number of tics which are more severe, and with more comorbidities.

INTRODUCTION:
Gilles de la Tourette syndrome (GTS) is a complex neuropsychiatric condition. The most significant symptoms of the disease are multiple motor and vocal tics. The disease begins in childhood and affects children, adolescents, and adults worldwide. 1 The diagnostic criteria according to Diagnostic and Statistical Manual of Mental Disorders-5 include the presence of at least two motor and one vocal tics at some time during the illness, although not necessarily concurrently, onset before age of 18, the tics may wax and wane in frequency but have persisted for more than 1 year since first tic onset; tics that are neither substance-induced nor due to a general medical condition. 2 Tics are defined as sudden, rapid, recurrent, nonrhythmic motor movements (motor tics), or vocalizations (vocal tics). 3 Even though this description corresponds well with motor clonic tics, there are some tics which do not fulfill the above criteria and therefore should be distinguished. Longer and slower movement is typical for dystonic tics (DTs); 4 blocking tics are a presentation of a rapid cessation of muscle activity and voluntary action, for example, walking or speech; 5 6 cognitive tics are mental acts that have the equivalent among complex vocal tics such as coprolalia, echolalia, or palilalia and are neither visible nor audible; 7 and finally tonic tics (TTs), which manifest themselves as sustained, isometric contraction of a muscle group devoid of the movement effect or accompanied by only slight visible motion. We observed that TTs occur in different parts of the body and are often associated with features characteristic for typical tics such as premonitory urges (PU), which are momentarily alleviated by performance of a tic giving the feeling of relief. 8 We therefore hypothesized that TTs have the same characteristics as classic tics and they are a part of the tic spectrum. Blinking and other clonic tics usually start as a presenting symptom of GTS at the age of 5 to 7 years. 8 As the disease progresses, various types of tics may appear at different times. The prevalence of different tics may also vary depending on patients' age. 9 We suspected that TTs may appear only in some patients and wanted to assess whether they are presenting, early or rather late symptom of GTS. The most commonly used clinician-rated measure of tic severity is the Yale Global Tic Severity Scale (YGTSS), which include the presence of TTs as well. 10 11 We hypothesized that TTs add significantly to greater tic severity and overall impairment caused by tics. Some psychiatric disorders are more common in patients with GTS, this applies especially to Attention
```

### Paper 17/43 — `P-25721CE8AD`
- **paper_id:** `P-25721CE8AD`
- **Title:** Gilles de La Tourette syndrome: the contribution of Guinon
- **Authors:** Hélio A.G. Teive, Francisco Manoel Branco Germiniani, Marcus Vinícius Della Coletta, Carlos Henrique Ferreira Camargo et al. (2025) · **Venue:** Arquivos de Neuro-Psiquiatria
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
We review the contributions of Georges Guinon, an eminent pupil of Professor Jean-Martin Charcot, to the clinical description of Gilles de La Tourette syndrome, including phenomenological definitions and the occurrence of psychiatric findings such as obsessive-compulsive behavior.
```

### Paper 18/43 — `P-C743477F91`
- **paper_id:** `P-C743477F91`
- **Title:** Tourette disorder: A case report
- **Authors:** Nishtha Gupta, Tahoora Ali, Pratishtha Singh, Bhushan Chaudhari (2021) · **Venue:** Industrial Psychiatry Journal
- **Relevance (Agent 2.5):** `manifestation_subtopic` (48.0/100 — Single-patient case report)
- **Discipline Hint:** `psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `historical` | **Citations:** 1 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Tics are nonrhythmic movements or vocalizations, stereotyped, and involuntary in nature. They can be either simple or complex, motor or vocal, with an average age of onset being 4–6 years and peak between 10 and 12 years. Georges Gilles de la Tourette first described a patient with a syndrome, which became known as Tourette disorder in 1885, while he was studying with Jean-Martin Charcot in France.[1] Tic disorders are diagnosed clinically after detailed history, psychiatric evaluation, and neurological examination. An 18-year-old boy who was training to be a dikshit in an ashram presented to the psychiatry outpatient department with complaints of repetitive involuntary blinking, shoulder shrugging, sniffing, vocalization, and whistling. The symptoms started when he was 8 years old, waxed, and waned, but there had been no completely symptom-free period. The symptoms had increased in the past 6 months, and it was the first time they were seeking medical help, as he started having involuntary whistling and shoulder shrugging which made him nervous and embarrassed and caused decreased overall performance at work. He could only voluntarily suppress the tics for a few minutes at a time, but this was associated with severe restlessness. The symptoms were more during morning hours. The involuntary movement had appeared first in the form of sideways glancing and shoulder shrugging when he was in grade 4 and was often scolded in school and by his parents for the same. Those symptoms subsided in 6 months, but the sideways glancing remained persistent. Later, in grade 8, before he left school, he had excessive blinking and pouting for another period of 6 months and that subsided by itself. He dropped out of school when he was in 8th grade and joined an ashram with his family with mutual consent and aspired to be devoted to his religion. He excelled in reciting "shlokas" and deciphering their meaning; however, because of the distress and embarrassment caused by the involuntary movements, his performance had mildly declined in the previous 2 months. There was no history of psychotic symptoms, hyperactivity, obsessions, compulsiveness, or substance abuse. Past and family history was noncontributory. Birth and developmental history were normal. He was an average student in school. General physical examination was within normal limits. Central nervous system examination revealed excessive eye blinking, neck jerks, nasal sniffing, grunting, throat clearing, shoulder shrugging, grimacing, production of abnormal sounds, whistling and wrinkling the nose, grimacing, jerking the head, coughing, sniffing, and whistling. Higher function tests were normal. Sensory and motor examinations were within normal limits. Cerebellar functions were normal. Mental status examination showed a young kempt adult male. Rapport was established with ease. Mood was distressed. No perceptual or cognitive defects were noted. Insight and judgment were intact. Investigations including complete blood count, erythrocyte sedimentation rate, liver function tests, kidney function tests, thyroid function tests, urine analysis, serological test for syphilis, and magnetic resonance imaging scan of the brain were within normal limits. Yale Brown Obsessive Compulsive Scale score was 25 in total with high score for both motor and vocal tics. With a diagnosis of Tourette disorder, he was started on tablet risperidone 1 mg and increased to 3 mg along with Jacobson's progressive muscle relaxation along with habit reversal. Psychoeducation was done for the family with emphasis on the need for compliance. After 4 weeks, his symptoms had completely disappeared. Subsequently, his self-confidence improved and he was able to perform all previous activities. The patient described in this report had a history of multiple simple and complex motor and vocal tics that started at an early age of 8. The pattern of symptoms clearly met the diagnostic criteria for Tourette syndrome (TS),[2] a condition that is more prevalent in males.[234] Risperidone was given in this case because of its proven effectiveness.[5] The use of antipsychotic was life-changing for the patient; it relieved his symptoms
```

### Paper 19/43 — `P-06509DAD6B`
- **paper_id:** `P-06509DAD6B`
- **Title:** Using Online Support Communities for Tourette Syndrome and Tic Disorders: Online Survey of Users' Experiences
- **Authors:** Victoria Perkins, Neil S Coulson, E Bethan Davies (2020) · **Venue:** Journal of medical Internet research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: People living with a tic disorder (TD)-such as Tourette syndrome (TS)-experience many negative psychological and social challenges arising from chronic tics, such as stigmatization from peers and poorer quality of life, and these can impact upon their families too. It can be difficult for this population to access face-to-face support for tics, and so online support communities offer one avenue for support from peers facing similar experiences. However, little is known about how online support communities may be used by people with TS and other TDs, and by others (eg, parents, caregivers) supporting a person with TS/TD. OBJECTIVE: This study aimed to explore users' experiences of participation in online support communities for TS and TDs. METHODS: In total, 90 respondents (aged 13-62 years; 62% [56/90] female) from 13 countries completed an online survey exploring their experiences of using online support communities for TS and TDs. Respondents were people living with TS/TD themselves (n=68) or supportive others of someone with TS/TD (eg, parent, sibling, spouse; n=14), or both (n=8). The online survey contained open-ended questions eliciting their self-reported motivations for using online communities, their benefits and drawbacks of participation, and whether online support communities affected offline management of tics. Responses were analyzed using thematic analysis. RESULTS: Seven overarching themes captured experiences of using online support communities for TS/TDs. The overwhelming reason for their use was to find accessible support due to a lack of offline face-to-face support. Online support communities were valued sources of informational and emotional support, and also had a positive impact upon helping users' psychological well-being. Online communities helped provide a space where people with TS/TDs could feel accepted and reduce the social isolation they felt offline. The suggestible nature of tics and being reminded of the challenging nature of TDs were main disadvantages arising from using online support communities, alongside conflict arising within online communities. CONCLUSIONS: The findings suggest that online support communities appear to offer valuable informational and emotional support to those living with TS/TD and their families too, especially given the lack of locally available support. This facilitates a sense of community online, which can help users in overcoming long-standing social isolation and aid self-reported improvements in psychosocial well-being. Users reported some drawbacks in engaging with online support communities, such as conflict between different types of users and triggering content, which negatively affected experiences of community participation.
```

### Paper 20/43 — `P-307FCF354C`
- **paper_id:** `P-307FCF354C`
- **Title:** Feasibility and acceptability of an online mindfulness-based group intervention for adults with tic disorders
- **Authors:** Hannah E Reese, W Alan Brown, Berta J Summers, Jin Shin et al. (2021) · **Venue:** Pilot and feasibility studies
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `clinical_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `rct` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Preliminary research suggests that a mindfulness-based treatment approach may be beneficial for adults with tic disorders. In the present study, we report on the feasibility, acceptability, safety, and symptomatic effect of a novel online mindfulness-based group intervention for adults with Tourette syndrome or persistent tic disorder. Data from this study will directly inform the conduct of a funded randomized controlled trial comparing the efficacy of this intervention to another active psychological intervention. METHODS: One cohort of adults with Tourette syndrome participated in an 8-week online mindfulness-based group intervention. Measures of feasibility, acceptability, and safety were administered throughout and at posttreatment. Self-reported measures of mindfulness and clinician-rated measures of tic severity and impairment were administered at baseline and posttreatment. RESULTS: Data on refusal, dropout rate, attendance, participant satisfaction, and safety suggest that this is a feasible and acceptable intervention. However, participant adherence to home practice was lower than anticipated. Mindfulness, tic severity, and tic-related impairment only modestly improved from baseline to posttreatment. Qualitative analysis of participant feedback revealed aspects of the intervention that were most helpful and also areas for improvement. CONCLUSIONS: Data suggest that although this is a feasible and acceptable intervention, it should be modified to enhance participant adherence, more successfully engage the target mechanism, and optimize outcomes. TRIAL REGISTRATION: Clinicaltrials.gov registration # NCT03525626 . Registered on 24 April 2018.
```

### Paper 21/43 — `P-ED4810E3EB`
- **paper_id:** `P-ED4810E3EB`
- **Title:** Tic Detection in Tourette Syndrome Patients Based on Unsupervised Visual Feature Learning
- **Authors:** Junya Wu, Tianshu Zhou, Yufan Guo, Yu Tian et al. (2021) · **Venue:** Journal of healthcare engineering
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A clinical diagnosis of tic disorder involves several complex processes, among which observation and evaluation of patient behavior usually require considerable time and effective cooperation between the doctor and the patient. The existing assessment scale has been simplified into qualitative and quantitative assessments of movements and sound twitches over a certain period, but it must still be completed manually. Therefore, we attempt to find an automatic method for detecting tic movement to assist in diagnosis and evaluation. Based on real clinical data, we propose a deep learning architecture that combines both unsupervised and supervised learning methods and learns features from videos for tic motion detection. The model is trained using leave-one-subject-out cross-validation for both binary and multiclass classification tasks. For these tasks, the model reaches average recognition precisions of 86.33% and 86.26% and recalls of 77.07% and 78.78%, respectively. The visualization of features learned from the unsupervised stage indicates the distinguishability of the two types of tics and the nontic. Further evaluation results suggest its potential clinical application for auxiliary diagnoses and evaluations of treatment effects.
```

### Paper 22/43 — `P-3B0952C5D2`
- **paper_id:** `P-3B0952C5D2`
- **Title:** A Qualitative Exploration of the Experiences of Children and Adolescents with Tourette Syndrome
- **Authors:** Kim R Edwards, Sandra Mendlowitz, Elana Jackson, Claire Champigny et al. (2017) · **Venue:** Journal of the Canadian Academy of Child and Adolescent Psychiatry = Journal de l'Academie canadienne de psychiatrie de l'enfant et de l'adolescent
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVE: The purpose of this qualitative study was to explore the experiences of youth with Tourette Syndrome (TS). METHOD: Thirteen participants with TS were recruited from a large tertiary care hospital to complete semi-structured interviews and two questionnaires pertaining to demographic information and tic severity. Thematic analysis was utilized to systematically analyze the data. RESULTS: Three main themes were identified: 1) beliefs about TS; 2) TS related distress and impairment; and, 3) coping with TS. CONCLUSION: The findings from this study suggest that most participants were aware of their tics but unaware of the cause of tics/TS. The interviews also highlighted that, for most participants, TS caused emotional, social, physical, and/or occupational impairment. Despite their distress, participants provided several suggestions for coping with TS and for supporting those who are diagnosed with this condition.
```

### Paper 23/43 — `P-07F5379A81`
- **paper_id:** `P-07F5379A81`
- **Title:** Exome sequencing of extended families with autism reveals genes shared across neurodevelopmental and neuropsychiatric disorders
- **Authors:** Holly N Cukier, Nicole D Dueker, Susan H Slifer, Joycelyn M Lee et al. (2014) · **Venue:** Molecular autism
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (autism) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 167 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Autism spectrum disorders (ASDs) comprise a range of neurodevelopmental conditions of varying severity, characterized by marked qualitative difficulties in social relatedness, communication, and behavior. Despite overwhelming evidence of high heritability, results from genetic studies to date show that ASD etiology is extremely heterogeneous and only a fraction of autism genes have been discovered. METHODS: To help unravel this genetic complexity, we performed whole exome sequencing on 100 ASD individuals from 40 families with multiple distantly related affected individuals. All families contained a minimum of one pair of ASD cousins. Each individual was captured with the Agilent SureSelect Human All Exon kit, sequenced on the Illumina Hiseq 2000, and the resulting data processed and annotated with Burrows-Wheeler Aligner (BWA), Genome Analysis Toolkit (GATK), and SeattleSeq. Genotyping information on each family was utilized in order to determine genomic regions that were identical by descent (IBD). Variants identified by exome sequencing which occurred in IBD regions and present in all affected individuals within each family were then evaluated to determine which may potentially be disease related. Nucleotide alterations that were novel and rare (minor allele frequency, MAF, less than 0.05) and predicted to be detrimental, either by altering amino acids or splicing patterns, were prioritized. RESULTS: We identified numerous potentially damaging, ASD associated risk variants in genes previously unrelated to autism. A subset of these genes has been implicated in other neurobehavioral disorders including depression (SLIT3), epilepsy (CLCN2, PRICKLE1), intellectual disability (AP4M1), schizophrenia (WDR60), and Tourette syndrome (OFCC1). Additional alterations were found in previously reported autism candidate genes, including three genes with alterations in multiple families (CEP290, CSMD1, FAT1, and STXBP5). Compiling a list of ASD candidate genes from the literature, we determined that variants occurred in ASD candidate genes 1.65 times more frequently than in random genes captured by exome sequencing (P = 8.55 × 10-5). CONCLUSIONS: By studying these unique pedigrees, we have identified novel DNA variations related to ASD, demonstrated that exome sequencing in extended families is a powerful tool for ASD candidate gene discovery, and provided further evidence of an underlying genetic component to a wide range of neurodevelopmental and neuropsychiatric diseases.
```

### Paper 24/43 — `P-90F64AFD04`
- **paper_id:** `P-90F64AFD04`
- **Title:** Why Tourette syndrome research needs philosophical phenomenology
- **Authors:** Lisa Curtis‐Wendlandt, Jack Reynolds (2020) · **Venue:** Phenomenology and the Cognitive Sciences
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that research still lacks insight into what it is like to live with Tourette syndrome. Proposes using philosophical phenomenology to connect discrete symptoms to the self, the body and modes of experience.
```

### Paper 25/43 — `P-4D732ECEE6`
- **paper_id:** `P-4D732ECEE6`
- **Title:** “Ticced off”: An interpretative phenomenological analysis of the experience of Tourette's syndrome
- **Authors:** Trubody, Ben (2014) · **Venue:** Existential Analysis
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Published in Existential Analysis 25(2), 269-283. Only the citation was seen, so findings are not summarised.
```

### Paper 26/43 — `P-739548A4A4`
- **paper_id:** `P-739548A4A4`
- **Title:** Moral Responsibility and Tourette Syndrome
- **Authors:** Schroeder, Timothy (2005) · **Venue:** Philosophy and Phenomenological Research
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Notes that people with Tourette syndrome often experience tics as freely chosen and reason-responsive, although it still seems wrong to judge tics like other people's actions. Argues that this has consequences for motivation-based theories of desire.
```

### Paper 27/43 — `P-58B5C38C76`
- **paper_id:** `P-58B5C38C76`
- **Title:** Time and the Tic Disorder Triad
- **Authors:** Lisa Curtis‐Wendlandt (2020) · **Venue:** Philosophy, psychiatry & psychology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 2 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Published in Philosophy, Psychiatry, & Psychology 27(2), 183-199. Only the citation was seen, so findings are not summarised.
```

### Paper 28/43 — `P-45891C4310`
- **paper_id:** `P-45891C4310`
- **Title:** Exculpation and Stigma in Tourette Syndrome: An Experimental Philosophy Study
- **Authors:** Jo Bervoets, Jarl K. Kampen, Kristien Hens (2022) · **Venue:** Neuroethics
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
An experimental philosophy study of whether biological explanations reduce blame and stigma, discussed against the 'mixed blessings' account and Schroeder's argument on tics. Detailed results were not seen.
```

### Paper 29/43 — `P-6439B536D6`
- **paper_id:** `P-6439B536D6`
- **Title:** Ethics of Deep Brain Stimulation in Adolescent Patients with Refractory Tourette Syndrome: a Systematic Review and Two Case Discussions
- **Authors:** Smeets AYJM, Duits AA, Horstkötter D, Verdellen C et al. (2018) · **Venue:** Neuroethics
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Tourette Syndrome (landmark/synthesis design))
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `systematic_review` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Tourette Syndrome (TS) is a childhood onset disorder characterized by vocal and motor tics and often remits spontaneously during adolescence. For treatment refractory patients, Deep Brain Stimulation (DBS) may be considered. Methods and results We discuss ethical problems encountered in two adolescent TS patients treated with DBS and systematically review the literature on the topic. Following surgery one patient experienced side effects without sufficient therapeutic effects and the stimulator was turned off. After a second series of behavioural treatment, he experienced a tic reduction of more than 50%. The second patient went through a period of behavioural disturbances that interfered with optimal programming, but eventually experienced a 70% tic reduction. Sixteen DBS surgeries in adolescent TS patients have been reported, none of which pays attention to ethical aspects. Discussion Specific ethical issues arise in adolescent TS patients undergoing DBS relating both to clinical practice as well as to research. Attention should be paid to selecting patients fairly, thorough examination and weighing of risks and benefits, protecting the health of children and adolescents receiving DBS, special issues concerning patient's autonomy, and the normative impact of quality of life. In research, registration of all TS cases in a central database covering a range of stan
```

### Paper 30/43 — `P-3989E9D6CB`
- **paper_id:** `P-3989E9D6CB`
- **Title:** Letting Tourette's be: The importance of understanding lived experience in research and the clinic
- **Authors:** Bervoets J, Beljaars D, De Jaegher H (2023) · **Venue:** Developmental medicine and child neurology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Tourette Syndrome (landmark/synthesis design))
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 32 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The most common clinical research question regarding Tourette syndrome focuses on tic reduction, which follows from classical 'lack of inhibition' models. Rooted in views about brain deficits, this model suggests that with higher severity and frequency, tics are necessarily disruptive and should therefore be inhibited. However, emerging calls from people with lived experience of Tourette syndrome suggest that this is too narrow a definition. This narrative literature review analyses issues with brain deficit views and qualitative research on tic context and feelings of compulsion. The results suggest the need for a more positive and encompassing theoretical and ethical position on Tourette's. The article puts forward an enactive analytical approach of 'letting be', that is, approaching a phenomenon without forcing preconceived reference structures onto it. We suggest using the identity-first term 'Tourettic'. Prioritizing the perspective of the 'Tourettic patient', it urges attentiveness to the everyday issues diagnosed people encounter and how these are embedded in further life. This approach highlights the strong relationship between the Tourettic persons' felt impairment, their adoption of an outsider's perspective, and feeling under constant scrutiny. It suggests that this felt impairment of tics can be reduced by creating a physical and social environment in which the pers
```

### Paper 31/43 — `P-D6B1B98FBE`
- **paper_id:** `P-D6B1B98FBE`
- **Title:** Geographies of Impulse: Tourette Syndrome and the embodied experience(s) of public spaces
- **Authors:** Jones, Daniel P. (2024) · **Venue:** PhD thesis, Newcastle University
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Uses a crip approach to disability to describe how Tourettic adults manage encounters in physical and digital public spaces and how they are othered there. Argues that adults need more attention in support services and research.
```

### Paper 32/43 — `P-A639BAB604`
- **paper_id:** `P-A639BAB604`
- **Title:** “Tourette’s Is a Lonely Place”: an Interpretative Phenomenological Analysis of the Personal Experience and Identity of Adults with Tourette’s Syndrome
- **Authors:** Melina Aikaterini Malli, Rachel Forrester‐Jones, Paraskevi Triantafyllopoulou (2019) · **Venue:** Journal of Developmental and Physical Disabilities
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 64 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds two divergent ways of merging the condition into the self, along with negative and supportive social ties and marked loneliness. The authors relate the experience to threatened identity, social withdrawal and self-stigma.
```

### Paper 33/43 — `P-1C15F81B85`
- **paper_id:** `P-1C15F81B85`
- **Title:** In motion, out of place: the public space(s) of Tourette Syndrome
- **Authors:** Davis KK, Davis JS, Dowler L (2004) · **Venue:** Social science & medicine (1982)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Tourette Syndrome (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 57 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
According to Doris Humphrey, "Nothing so clearly or inevitably reveals the inner man [sic] than movement and gesture...the moment you move you stand revealed, for good or ill, for what you are" (The dance notebook, 1984). Tourette Syndrome, characterized by motor and vocal tics, elicits stigma for just this reason: the tics and movements it causes have revealed Touretters as something beyond the 'normal.' This paper examines the ways Touretters are perceived and received in public spaces, using published illness narratives and film documentaries to address the question of why the reactions TS invokes are so severe. We will demonstrate how the stigma surrounding the disorder stems from the perception of Touretters as disruptive to the order and health of public spaces. To describe the production of stigma and the violent reactions to TS individuals, we draw upon theories of bodies and performativity from feminist studies, Catherine Waldby's work with the imaginary anatomy, and geographical perspectives on the social construction of space. The geographic studies of space are used to illuminate discussions of people's life experiences by showing how body movements associated with illness produce stigma by transgressing the unwritten codes that govern particular public spaces. Our intention in this paper is not to introduce new empirical data, but rather to analyze the mechanisms o
```

### Paper 34/43 — `P-DCF236823C`
- **paper_id:** `P-DCF236823C`
- **Title:** "Sorry, I Didn't Mean to Kiss at You": A Descriptive Analysis of Tourette Syndrome in Interpersonal Interactions
- **Authors:** Stofleth D, Parks ES (2022) · **Venue:** Journal of developmental and physical disabilities
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Recent research has begun to explore the specific social challenges experienced by persons with Tourette syndrome (TS); however, it does not specifically address the challenges that often arise interpersonally as part of people's communicative interactions and these interactions socially construct the individual and collective well-being of all involved. This study conducted semi-structured interviews with 18 adults who identified as having TS in order to investigate the ways in which others respond behaviorally to TS behaviors and the ways TS behaviors are misinterpreted within interpersonal interactions. Thematic analysis was used to identify themes common within participant responses. All participants reported receiving unwanted attention from others in response to their TS symptoms. Unwanted attention was further divided into six emergent subthemes, including verbal harassment, physical abuse, staring, general bullying, getting into trouble, and being kicked out. Three types of misunderstandings were also reported in interpersonal interactions: misunderstanding communicative intention, misunderstanding TS, and misunderstanding the cause of TS behaviors. Applying attribution theory, it is determined that it is ultimately the misattribution of communicative intent to TS behaviors that causes many misunderstandings reported by adults with TS and leads to a plethora of interper
```

### Paper 35/43 — `P-D285B826E6`
- **paper_id:** `P-D285B826E6`
- **Title:** The Empty Gesture: Tourette Syndrome and the Semantic Dimension of Illness
- **Authors:** Buckser, Andrew (2006) · **Venue:** Ethnology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Explores how cultural classification shapes the experience, treatment and social meaning of tics, which seem to stand between the psychological and the neurological. Argues that attention to meaning can improve understanding of illness and the well-being of those affected.
```

### Paper 36/43 — `P-BD6D10D819`
- **paper_id:** `P-BD6D10D819`
- **Title:** Before your very eyes: illness, agency, and the management of Tourette Syndrome
- **Authors:** Buckser A (2008) · **Venue:** Medical anthropology quarterly
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In this article, I examine the ways that people with Tourette Syndrome (TS) manage the motor and vocal tics characteristic of this neurological disorder. To mitigate the powerful stigmas associated with TS, individuals must either remove tics from public view or strive to recast the way that they are perceived. Drawing on ethnographic research with TS sufferers in Indiana, I elaborate three strategies by which this is done, strategies referred to here as displacement, misattribution, and contextualization. These processes strongly affect both the symptoms themselves and the subjective experience of the illness. They also affect the perception of TS in the larger culture, associating the disease with florid symptoms like cursing--symptoms that, although not at all typical of TS, are the ones most resistant to these kinds of management. These patterns highlight how individual agency may actively shape the cultural construction of illness.
```

### Paper 37/43 — `P-3969705067`
- **paper_id:** `P-3969705067`
- **Title:** A cursing brain? The histories of Tourette syndrome
- **Authors:** Kushner, Howard I. (2000) · **Venue:** Medical history
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Traces the contested classification of Tourette syndrome through medical claims, patients' experiences and cultural assumptions. Covers psychoanalytic accounts, the arrival of haloperidol and French resistance to the neurological view. Known from the contents list, publisher blurb and reviews.
```

### Paper 38/43 — `P-88F2C5643F`
- **paper_id:** `P-88F2C5643F`
- **Title:** Stop that! It's not Tourette's but a new type of mass sociogenic illness
- **Authors:** Müller-Vahl KR, Pisarenko A, Jakubovski E, Fremer C (2022) · **Venue:** Brain : a journal of neurology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 147 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
We report the first outbreak of a new type of mass sociogenic illness that in contrast to all previously reported episodes is spread solely via social media. Accordingly, we suggest the more specific term 'mass social media-induced illness'. In Germany, the current outbreak of mass social media-induced illness is initiated by a 'virtual' index case, who is the second most successful YouTube creator in Germany and enjoys enormous popularity among young people. Affected teenagers present with similar or identical functional 'Tourette-like' behaviours, which can be clearly differentiated from tics in Tourette syndrome. Functional 'Tourette-like' symptoms can be regarded as the 'modern' form of the well-known motor variant of mass sociogenic illness. Moreover, they can be viewed as the 21st century expression of a culture-bound stress reaction of our post-modern society emphasizing the uniqueness of individuals and valuing their alleged exceptionality, thus promoting attention-seeking behaviours and aggravating the permanent identity crisis of modern man. We wish to raise awareness of the current global Tourette-like mass social media-induced illness outbreak. A large number of young people across different countries are affected, with considerable impact on health care systems and society as a whole, since spread via social media is no longer restricted to specific locations such
```

### Paper 39/43 — `P-180D752DA7`
- **paper_id:** `P-180D752DA7`
- **Title:** Interrogating the Genetic Determinants of Tourette's Syndrome and Other Tic Disorders Through Genome-Wide Association Studies
- **Authors:** Yu D, Sul JH, Tsetsos F, Nawaz MS et al. (2019) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Tourette Syndrome (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 420 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Tourette's syndrome is polygenic and highly heritable. Genome-wide association study (GWAS) approaches are useful for interrogating the genetic architecture and determinants of Tourette's syndrome and other tic disorders. The authors conducted a GWAS meta-analysis and probed aggregated Tourette's syndrome polygenic risk to test whether Tourette's and related tic disorders have an underlying shared genetic etiology and whether Tourette's polygenic risk scores correlate with worst-ever tic severity and may represent a potential predictor of disease severity. Methods GWAS meta-analysis, gene-based association, and genetic enrichment analyses were conducted in 4,819 Tourette's syndrome case subjects and 9,488 control subjects. Replication of top loci was conducted in an independent population-based sample (706 case subjects, 6,068 control subjects). Relationships between Tourette's polygenic risk scores (PRSs), other tic disorders, ascertainment, and tic severity were examined. Results GWAS and gene-based analyses identified one genome-wide significant locus within FLT3 on chromosome 13, rs2504235, although this association was not replicated in the population-based sample. Genetic variants spanning evolutionarily conserved regions significantly explained 92.4% of Tourette's syndrome heritability. Tourette's-associated genes were significantly preferentially expressed in
```

### Paper 40/43 — `P-48A3EFC526`
- **paper_id:** `P-48A3EFC526`
- **Title:** Brain structure in pediatric Tourette syndrome
- **Authors:** Greene DJ, Williams Iii AC, Koller JM, Schlaggar BL et al. (2017) · **Venue:** Molecular psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `neuroimaging` | **Citations:** 99 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Previous studies of brain structure in Tourette syndrome (TS) have produced mixed results, and most had modest sample sizes. In the present multicenter study, we used structural magnetic resonance imaging (MRI) to compare 103 children and adolescents with TS to a well-matched group of 103 children without tics. We applied voxel-based morphometry methods to test gray matter (GM) and white matter (WM) volume differences between diagnostic groups, accounting for MRI scanner and sequence, age, sex and total GM+WM volume. The TS group demonstrated lower WM volume bilaterally in orbital and medial prefrontal cortex, and greater GM volume in posterior thalamus, hypothalamus and midbrain. These results demonstrate evidence for abnormal brain structure in children and youth with TS, consistent with and extending previous findings, and they point to new target regions and avenues of study in TS. For example, as orbital cortex is reciprocally connected with hypothalamus, structural abnormalities in these regions may relate to abnormal decision making, reinforcement learning or somatic processing in TS.
```

### Paper 41/43 — `P-A7131E00CB`
- **paper_id:** `P-A7131E00CB`
- **Title:** Gilles de la Tourette Syndrome-A Disorder of Action-Perception Integration
- **Authors:** Kleimaker A, Kleimaker M, Bäumer T, Beste C et al. (2020) · **Venue:** Frontiers in neurology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Tourette Syndrome)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 34 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Gilles de la Tourette syndrome is a multifaceted and complex neuropsychiatric disorder. Given that tics as motor phenomena are the defining and cardinal feature of Tourette syndrome, it has long been conceptualized as a motor/movement disorder. However, considering premonitory urges preceding tics, hypersensitivity to external stimuli and abnormalities in sensorimotor integration perceptual processes also seem to be relevant in the pathophysiology of Tourette syndrome. In addition, tic expression depends on attention and tics can, at least partly and transiently, be controlled, so that cognitive processes need to be considered as well. Against this background, explanatory concepts should encompass not only the motor phenomenon tic but also perceptual and cognitive processes. Representing a comprehensive theory of the processing of perceptions and actions paying particular attention to their interdependency and the role of cognitive control, the Theory of Event Coding seems to be a suitable conceptual framework for the understanding of Tourette syndrome. In fact, recent data suggests that addressing the relation between actions (i.e., tics) and perceptions (i.e., sensory phenomena like premonitory urges) in the context of event coding allows to gaining relevant insights into perception-action coding in Tourette syndrome indicating that perception action binding is abnormally str
```

### Paper 42/43 — `P-8B915D6289`
- **paper_id:** `P-8B915D6289`
- **Title:** Comparative efficacy, tolerability, and acceptability of pharmacological interventions for the treatment of children, adolescents, and young adults with Tourette's syndrome: a systematic review and network meta-analysis
- **Authors:** Farhat LC, Behling E, Landeros-Weisenberger A, Levine JLS et al. (2023) · **Venue:** The Lancet. Child & adolescent health
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Tourette Syndrome (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 95 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background In clinical practice guidelines there is no consensus about the medications that should be initially offered to children and young people with Tourette's syndrome. To provide a rigorous evidence base that could help guide decision making and guideline development, we aimed to compare the efficacy, tolerability, and acceptability of pharmacological interventions for Tourette's syndrome. Methods For this systematic review and network meta-analysis, we searched the Cochrane Central Register of Controlled Trials, Embase, PsycINFO, PubMed, Web of Science, the WHO International Clinical Trials Registry Platform, and ClinicalTrials.gov, for published and unpublished studies from database inception to Nov 19, 2021. We included double-blind randomised controlled trials of any medication administered as a monotherapy for at least 1 week against another medication or placebo in children and adolescents (aged ≥4 years and ≤18 years), adults (>18 years), or both, diagnosed with Tourette's syndrome according to standardised criteria. We excluded studies that exclusively recruited participants with comorbid attention-deficit hyperactivity disorder or obsessive-compulsive disorder. The primary outcome was change in severity of tic symptoms (efficacy). Secondary outcomes were treatment discontinuations due to adverse events (tolerability) and for any reason (acceptability). Pharmaco
```

### Paper 43/43 — `P-4A666ED1A5`
- **paper_id:** `P-4A666ED1A5`
- **Title:** Prevalence of tic disorders: a systematic review and meta-analysis
- **Authors:** Knight T, Steeves T, Day L, Lowerison M et al. (2012) · **Venue:** Pediatric neurology
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Tourette Syndrome (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `external_research_scout` | **Design Hint:** `meta_analysis` | **Citations:** 609 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study evaluated the prevalence of tic disorders. MEDLINE and EMBASE databases were searched, using terms specific to Tourette syndrome and tic disorders, for studies of incidence, prevalence, and epidemiology. Thirty-five studies reporting data from 1985-2011 on the incidence or prevalence of tic disorders in a defined population were included. One reported incidence, and 34 reported prevalence. Meta-analysis of 13 studies of children yielded a prevalence of Tourette syndrome at 0.77% (95% confidence interval, 0.39-1.51%). Prevalence is higher in boys: 1.06% of boys were affected (95% confidence interval, 0.54-2.09%) vs 0.25% of girls (95% confidence interval, 0.05-1.20%). Transient tic disorder comprised the most common tic disorder in children, affecting 2.99% (95% confidence interval, 1.60-5.61%). Meta-analysis of two studies assessing adults for Tourette syndrome revealed a prevalence of 0.05% (95% confidence interval, 0.03-0.08%). The prevalence of tic disorders was higher in all studies performed in special education populations. Tic disorders are more common in children than adults, in boys than girls, and in special education populations. Parents, educators, healthcare professionals, and administrators should be aware of the frequency with which tic disorders occur, and ensure proper access to appropriate care.
```
