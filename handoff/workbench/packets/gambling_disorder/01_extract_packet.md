# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`gambling_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/gambling_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 16 scouted landmarks) across 17 disciplines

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

# TARGET DIAGNOSIS: Gambling Disorder (`gambling_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `substance_addictive` | **Prevalence:** ~0.5–1.0% (12-mo) / ~1.6% lifetime
- **DSM-5-TR:** F63.0 | **ICD-11:** 6C50 | **HiTOP:** Disinhibited Externalizing
- **Summary:** Persistent, recurrent problematic gambling; the first non-substance behavioral addiction incorporated into DSM-5's substance/addictive chapter.
- **Total Corpus Surveyed:** 297 works | **Core Packet:** 44 works across 17 disciplines
- **Relevance Mix:** comorbidity_interface: 2, core_primary: 42
- **Discipline Mix:** Anthropology & Cross-Cultural: 3, Bioethics & Mental Health Law: 1, Clinical Psychology: 3, Cognitive Psychology & Science: 3, Critical Psychiatry: 1, Developmental Psychology: 2, Epidemiology: 2, Genetics & Genomics: 4, History of Psychiatry: 1, Lived Experience & Mad Studies: 3, Neuroscience: 2, Phenomenology: 4, Philosophy of Psychiatry: 4, Psychiatry & Clinical Medicine: 3, Psychopharmacology: 2, Public Health & Policy: 2, Sociology: 4

Write ONLY the valid JSON array to: `outputs/gambling_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-170D5CF08C`
- **paper_id:** `P-170D5CF08C`
- **Title:** Perceived stigma and self-stigma of problem gambling: perspectives of people with gambling problems
- **Authors:** Nerilee Hing, Elaine Nuske, Sally Melissa Gainsbury, Alex Myles Thomas Russell (2015) · **Venue:** International Gambling Studies
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 143 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Analyses in-depth interviews with 44 people experiencing gambling problems using interpretive phenomenology. Covers the stigmatising beliefs they perceive, how these are internalised, how people cope and how stigma affects help-seeking.
```

### Paper 2/44 — `P-482FD49012`
- **paper_id:** `P-482FD49012`
- **Title:** The impact of responsible gambling framing on people with lived experience of gambling harm
- **Authors:** Marko S, Thomas SL, Pitt H, Daube M (2023) · **Venue:** Frontiers in sociology
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 36 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The framing of health issues influences how people think about and respond to these topics. Gambling has largely been framed as an issue of personal responsibility, with the gambling industry, governments and some researchers promoting responsible gambling strategies as a way to address gambling harm. While there is evidence that the internalization of personal responsibility can negatively impact gamblers, this study aimed to explore how people who have experienced gambling harm interpret and apply personal responsibility frames and 'gamble responsibly' messages in their lives. Methods In-depth semi-structured interviews were conducted via Zoom and telephone with 15 gamblers who had been harmed by their own gambling and six affected others who had been harmed by someone else's gambling. This study was informed by public health and critical qualitative approaches to inquiry. The data were analyzed using reflexive thematic analysis. Results Four themes were constructed from the data. First, gamblers and affected others generally conceptualized gambling and gambling harm as being the responsibility of the individual because it was perceived as the outcome of individual behavior. Second, they attempted to apply responsibility to their own experience either as gamblers who tried to stop or reduce their gambling, or affected others who felt responsible for helping the ga
```

### Paper 3/44 — `P-B35CDED4A1`
- **paper_id:** `P-B35CDED4A1`
- **Title:** “All you’ve got to do is stop”: A Qualitative Examination of Gambling Stigma and Discrimination from the Perspective of Lived Experience
- **Authors:** Elizabeth A. Killick, Clare Wyllie, Alexander Källman, Michelle Potiaumpai (2024) · **Venue:** Critical Gambling Studies
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Semi-structured interviews with 40 adults in Great Britain who had experienced gambling harm identify structural drivers of stigma and discrimination. Argues that change requires addressing the position the UK government allows commercial gambling to occupy.
```

### Paper 4/44 — `P-4DA38648E7`
- **paper_id:** `P-4DA38648E7`
- **Title:** Gambling and the Contradictions of Consumption: A Genealogy of the “Pathological” Subject
- **Authors:** Gerda Reith (2007) · **Venue:** American Behavioral Scientist
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 303 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that problem gambling emerged from a convergence of discourses and economic conditions that express contradictions in late-modern consumer societies. Deregulation of the industry, alongside the expectation that players govern themselves, created the conditions for the problem gambler as a historical type.
```

### Paper 5/44 — `P-6DF63CBE8F`
- **paper_id:** `P-6DF63CBE8F`
- **Title:** The End of 'Responsible Gambling': Reinvigorating Gambling Studies
- **Authors:** Charles Henry Livingstone (2024) · **Venue:** Critical Gambling Studies
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Argues that gambling research since legalisation has been dominated by a 'responsible gambling' discourse that makes individual pathology the focus of study. Contrasts this orthodoxy with a public health alternative and calls for a critical public health approach.
```

### Paper 6/44 — `P-1900866430`
- **paper_id:** `P-1900866430`
- **Title:** Inclusion of pathological gambling in DSM-III, its classification as a disorder of impulse control, and the role of Robert Custer
- **Authors:** Richard J. Rosenthal (2019) · **Venue:** International Gambling Studies
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Uses the archives of the American Psychiatric Association, Gamblers Anonymous and the National Council on Problem Gambling, plus an interview with Robert Spitzer. Concludes that impulse disorders were heir to the monomanias of Esquirol, and that Custer played no role in the decision to include pathological gambling.
```

### Paper 7/44 — `P-24A3A77068`
- **paper_id:** `P-24A3A77068`
- **Title:** Gambling in Two Regional Australian Aboriginal Communities: A Social Practice Analysis
- **Authors:** MacLean S, Maltzahn K, Thomas D, Atkinson A et al. (2019) · **Venue:** Journal of gambling studies
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 19 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Reflecting international patterns, Aboriginal people in Victoria are more likely to gamble and to experience gambling harm than non-Indigenous Victorians. This paper describes experiences of gambling reported by 50 Aboriginal people interviewed in regional Victoria in 2016 and 2017 as part of studies initiated by two Aboriginal community-controlled organisations. Data were analysed using social practice theory (SPT) and coded to the elements of 'meaning', 'material', 'competence', and 'temporality'. Across each element we identified highly contradictory experiences. Gambling held meaning as an opportunity for community gatherings but was also regarded as a cause of domestic violence, conflict, isolation and shame. Materially, the venues that offered gambling were experienced by many Aboriginal people as safe and welcoming, but at the same time gambling produced a damaging affective sense of addiction for some. Gambling was a competency that some people valued and taught to children, but it was also seen as undermining cultural practices. While Aboriginal people were historically denied access to licensed venues offering commercial gambling, many participants now found opportunities to gamble inescapable. The intermingling of benefits and harms described above supports the need for a multi-faceted response to gambling in Aboriginal communities, which includes harm reduction as w
```

### Paper 8/44 — `P-4C580CB0B3`
- **paper_id:** `P-4C580CB0B3`
- **Title:** Addiction and the Diagnostic Criteria for Pathological Gambling
- **Authors:** Neil A. Manson (2010) · **Venue:** The MIT Press eBooks
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Asks whether a disorder can count as an addiction without a physical basis common to every case, using pathological gambling as the test case. A published review reports that the chapter holds that diagnostic criteria must not refer to factors extrinsic to the subject, such as social relationships.
```

### Paper 9/44 — `P-833DE3C747`
- **paper_id:** `P-833DE3C747`
- **Title:** An Insider's Look into the Process of Recovering from Pathological Gambling Disorder: An Existential Phenomenological Inquiry
- **Authors:** Gary Nixon, Jason Solowoniuk (2006) · **Venue:** International Journal of Mental Health and Addiction
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Applies an existential phenomenological method to the recovery process of 11 pathological gamblers. Describes reaching stability by embracing the flow of life and a new identity, and later finding meaning in extending hope to other gamblers. (Year taken from the authors' repository record: volume 3, issue 2, 2005.)
```

### Paper 10/44 — `P-D0A377DF82`
- **paper_id:** `P-D0A377DF82`
- **Title:** Bingo: Winning and Losing in the Discourses of Problem Gambling
- **Authors:** Fiske, Jo-Anne (2015) · **Venue:** Anthropologica
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Uses critical discourse methods to study talk about bingo in central British Columbia against a colonial history of racialised power. Argues that labels such as 'bingo addicts' pathologise and stigmatise women and children and legitimate local power relations.
```

### Paper 11/44 — `P-BCB6CDCF2C`
- **paper_id:** `P-BCB6CDCF2C`
- **Title:** Genome-wide association study of a quantitative disordered gambling trait
- **Authors:** Lind PA, Zhu G, Montgomery GW, Madden PA et al. (2013) · **Venue:** Addiction biology
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 114 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Disordered gambling is a moderately heritable trait, but the underlying genetic basis is largely unknown. We performed a genome-wide association study (GWAS) for disordered gambling using a quantitative factor score in 1312 twins from 894 Australian families. Association was conducted for 2 381 914 single-nucleotide polymorphisms (SNPs) using the family-based association test in Merlin followed by gene and pathway enrichment analyses. Although no SNP reached genome-wide significance, six achieved P-values < 1 × 10(-5) with variants in three genes (MT1X, ATXN1 and VLDLR) implicated in disordered gambling. Secondary case-control analyses found two SNPs on chromosome 9 (rs1106076 and rs12305135 near VLDLR) and rs10812227 near FZD10 on chromosome 12 to be significantly associated with lifetime Diagnostic and Statistical Manual of Mental Disorders, fourth edition pathological gambling and South Oaks Gambling Screen classified probable pathological gambling status. Furthermore, several addiction-related pathways were enriched for SNPs associated with disordered gambling. Finally, gene-based analysis of 24 candidate genes for dopamine agonist-induced gambling in individuals with Parkinson's disease suggested an enrichment of SNPs associated with disordered gambling. We report the first GWAS of disordered gambling. While further replication is required, the identification of susceptibi
```

### Paper 12/44 — `P-EDC7C98234`
- **paper_id:** `P-EDC7C98234`
- **Title:** Embedded Addiction: The Social Production of Gambling Knowledge and the Development of Gambling Markets
- **Authors:** Cosgrave, James F. (2010) · **Venue:** Canadian Journal of Sociology / Cahiers canadiens de sociologie
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Looks at institutional developments around the figure of the problem gambler and how that figure has been productive for them. Suggests that the risks posed by problem gamblers must be managed so that gambling markets can develop.
```

### Paper 13/44 — `P-983FFC709C`
- **paper_id:** `P-983FFC709C`
- **Title:** Pathways of youth gambling problem severity
- **Authors:** Winters KC, Stinchfield RD, Botzet A, Slutske WS (2005) · **Venue:** Psychology of addictive behaviors : journal of the Society of Psychologists in Addictive Behaviors
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `developmental_psychology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 92 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Prospective studies are needed to advance knowledge of the developmental features of gambling involvement and associated problems. Developmental pathways of youth gambling problem severity (no problem gambling, at-risk gambling, and problem gambling) are described on the basis of a 3-wave data set that spans midadolescence to young adulthood (N=305). The most prevalent group was the resistors (no problem gambling at all data points); 60% of study participants were in this group. New incidence cases (no problem gambling followed by at-risk or problem gambling) and desistors (at-risk or problem gambling followed by no problem gambling) were found among 21% and 13% of participants, respectively. Only 4% of cases were persistors, that is, at-risk or problem gambling at all 3 data waves. Findings are discussed in light of extant research on adolescent gambling that heretofore has not benefited from a developmental pathway perspective.
```

### Paper 14/44 — `P-27AA0B4E75`
- **paper_id:** `P-27AA0B4E75`
- **Title:** Polygenic Risk Scores for Psychiatric Disorders Reveal Novel Clues About the Genetics of Disordered Gambling
- **Authors:** Piasecki TM, Gizer IR, Slutske WS (2019) · **Venue:** Twin research and human genetics : the official journal of the International Society for Twin Studies
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 22 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Disordered gambling (DG) is a rare but serious condition that results in considerable financial and interpersonal harms. Twin studies indicate that DG is heritable but are silent with respect to specific genes or pathways involved. Existing genomewide association studies (GWAS) of DG have been substantially underpowered. Larger GWAS of other psychiatric disorders now permit calculation of polygenic risk scores (PRSs) that reflect the aggregated effects of common genetic variants contributing risk for the target condition. The current study investigated whether gambling and DG are associated with PRSs for four psychiatric conditions found to be comorbid with DG in epidemiologic surveys: major depressive disorder (MDD), attention-deficit hyperactivity disorder (ADHD), bipolar disorder (BD) and schizophrenia (SCZ). Genotype data and survey responses were analyzed from the Wave IV assessment (conducted in 2008) of the National Longitudinal Study of Adolescent to Adult Health, a representative sample of adolescents recruited in 1994-1995 and followed into adulthood. Among participants classified as having European ancestry based on genetic analysis (N = 5215), 78.4% reported ever having gambled, and 1.3% reported lifetime DG. Polygenic risk for BD was associated with decreased odds of lifetime gambling, OR = 0.93 [0.87, 0.99], p = .045, pseudo-R2(%) = .12. The SCZ PRS was associated
```

### Paper 15/44 — `P-BCA34EFCE3`
- **paper_id:** `P-BCA34EFCE3`
- **Title:** Addiction by Design: Machine Gambling in Las Vegas
- **Authors:** Schüll, Natasha Dow (2012) · **Venue:** Princeton University Press
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Based on fifteen years of field research in Las Vegas (known here from publisher and review descriptions only). Describes the 'machine zone', in which gamblers play to keep playing and not to win, and links addiction to the design strategies of the gambling industry.
```

### Paper 16/44 — `P-1CC584D9E1`
- **paper_id:** `P-1CC584D9E1`
- **Title:** Pathological gambling as an insanity defense
- **Authors:** Alan J. Cunnien (1985) · **Venue:** Behavioral Sciences & the Law
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Scout summary (not the abstract): Reviews case law on pathological gambling as an insanity defence in the years after the diagnosis was recognised. Argues that it is not a serious mental illness for the purposes of criminal law and bears no causal relationship to criminal activity.
```

### Paper 17/44 — `P-D09AEC1B3D`
- **paper_id:** `P-D09AEC1B3D`
- **Title:** A pathways model of problem and pathological gambling
- **Authors:** Blaszczynski A, Nower L (2002) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 904 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
At the moment, there is no single conceptual theoretical model of gambling that adequately accounts for the multiple biological, psychological and ecological variables contributing to the development of pathological gambling. Advances in this area are hampered by imprecise definitions of pathological gambling, failure to distinguish between gambling problems and problem gamblers and a tendency to assume that pathological gamblers form one, homogeneous population with similar psychological principles applying equally to all members of the class. The purpose of this paper is to advance a pathways model that integrates the complex array of biological, personality, developmental, cognitive, learning theory and ecological determinants of problem and pathological gambling. It is proposed that three distinct subgroups of gamblers manifesting impaired control over their behaviour can be identified. These groups include (a) behaviourally conditioned problem gamblers, (b) emotionally vulnerable problem gamblers and (c) antisocial, impulsivist problem gamblers. The implications for clinical management are discussed.
```

### Paper 18/44 — `P-DF6C988584`
- **paper_id:** `P-DF6C988584`
- **Title:** Perceived social stigmatisation of gambling disorders and coping with stigma
- **Authors:** Dąbrowska K, Wieczorek Ł (2020) · **Venue:** Nordisk alkohol- & narkotikatidskrift : NAT
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 21 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Aim:This study concerns perceived social stigmatisation of gambling disorder and its determinants, the self-perceptions of people with gambling disorder (self-stigma) and how they cope with stigma.Design:In total, 30 interviews with persons with gambling disorder and 60 with professionals were conducted. Selective sampling procedures were employed in the recruitment phase. In the case of professionals, the inclusion criteria were employment in facilities where treatment of gambling disorder is offered, and profession. For people with gambling disorder, the criterion was a diagnosis confirmed by a psychiatrist.Results:Elements revealed in past research on stigma-creation processes were reflected in respondents’ statements. The type of gambling, the occurrence of negative consequences, the possibility of hiding, personal responsibility, social status and contact with stigmatised populations are perceived determinants of problem gamblers’ stigmatisation. Gambling disorder sufferers experience anxiety associated with the possibility of rejection and a fear related to their condition being revealed to others. Various manifestations of cognitive distancing and hiding were coping mechanisms identified in the study.Conclusions:People with gambling disorder experience anxiety associated with the possibility of rejection, and they often conceal their disorder, which may hinder their treatment. Therefore the issue of stigma should be addressed in therapy.

PUBLIC STIGMA:
Public stigma is the reaction of society to those with a stigmatising condition which manifests itself in negative attitudes towards the stigmatised group (Corrigan, 2004; Corrigan & Shapiro, 2010). Public stigma is created through defining people by their condition or problem using judgement and labelling. As a group, people with the same stigmatised condition are assigned a range of negative stereotypes and devalued (Link & Cullen, 1983; Link, Yang, Phelan, & Collins, 2004). Elements that make up the stigmatisation process, according to Corrigan (2000), include stereotyping, prejudice and discrimination. Link et al. (2004) distinguished five distinct elements in the public stigma-creation process: labelling, stereotyping, separating, emotional reactions, status loss and discrimination. Labelling and stereotyping are employed to differentiate a specific group from others and lead to social distancing (Rüsh, Angermeyer, & Corrigan, 2005). Other tools to emphasise difference are emotional reactions to stigmatised individuals such as anger, irritation, anxiety, pity or fear (Link et al., 2004). All these reactions can induce further reactions such as rejection, disapproval, devaluation, discrimination and loss of social acceptance (Corrigan, 1998; Link & Phelan, 2001; Link et al., 2004).According to a systematic literature review which covered 72 articles and reports, public stigma covers the prejudice and discrimination endorsed by the general population that may affect an individual with gambling disorder (Corrigan, Morris, Michaels, Rafach, & Rüsch, 2012). A number of studies found that people with gambling problems generally attract substantial negative stereotypes, social distancing, emotional reactions, status loss and discrimination (Dhillon, Horch, & Hodgins, 2011; Feldman & Crandall, 2007; Hing, Russell, & Gainsbury, 2016; Horch & Hodgins, 2008, 2013). However, only the study conducted by Hing, Russell, and Gainsbury (2016) covered a population of 2000 adults, while the other research covered much smaller populations, mostly of students. In the study conducted among Canadian university students (N = 790), problem gamblers were often perceived through the prism of stereotypes and considered compulsive, impulsive, desperate, irresponsible, risk-taking, irrational, antisocial, and aggressive (Horch & Hodgins, 2013).According to Jones et al. (1984), the degree of public stigma depends on several perceived dimensions of the stigmatised attribute or condition, the ease or difficulty of concealing it (concealability), the perceived extent of individual responsibility for the attribute (origin), whether it is possible to return to the previous state over tim
```

### Paper 19/44 — `P-A6CB5338BC`
- **paper_id:** `P-A6CB5338BC`
- **Title:** Association between gambling disorder and emotion (dys)regulation: A systematic review and meta-analysis
- **Authors:** Velotti P, Rogier G, Beomonte Zobel S, Billieux J (2021) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 60 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of this systematic review and meta-analysis was to provide a comprehensive evaluation of the role of emotion (dys)regulation in gambling disorder (GD). PsycINFO, PsycARTICLES, MEDLINE, Scopus, Web of Science, and PubMed were systematically searched for articles published until November 3, 2020. Forty-nine studies were considered for the systematic review; of these, 38 comprising 5242 participants met the inclusion criteria for the meta-analysis. Associations were found between GD and specific emotion regulation (ER) deficits, namely (1) nonacceptance of negative emotional states, (2) difficulties in maintaining goal-directed behaviors when faced with intense emotional contexts, (3) lack of clarity about emotional states (poor emotional awareness), (4) low impulse control in reaction to negative emotional states, and (5) difficulties in accessing adaptive ER strategies. We furthermore found that GD is associated with a tendency for emotional suppression, which is known as a maladaptive ER strategy and linked with reduced mindfulness abilities. Additional moderator analyses were conducted regarding age, gender, type of instrument used to measure GD, clinical status of the samples, and quality of the studies. Overall, the data demonstrated consistent and significant associations between GD and ER. This systematic review and meta-analysis mostly supports the conceptualization of GD as an addictive disorder characterized by ER deficits and stresses the need to develop interventions in ER deficits that are tailored to the specificities of GD.
```

### Paper 20/44 — `P-3131507BB7`
- **paper_id:** `P-3131507BB7`
- **Title:** The South Oaks Gambling Screen (SOGS): a new instrument for the identification of pathological gamblers
- **Authors:** Lesieur HR, Blume SB (1987) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `qualitative` | **Citations:** 1596 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The South Oaks Gambling Screen is a 20-item questionnaire based on DSM-III criteria for pathological gambling. It may be self-administered or administered by nonprofessional or professional interviewers. A total of 1,616 subjects were involved in its development: 867 patients with diagnoses of substance abuse and pathological gambling, 213 members of Gamblers Anonymous, 384 university students, and 152 hospital employees. Independent validation by family members and counselors was obtained for the calibration sample, and internal consistency and test-retest reliability were established. The instrument correlates well with the criteria of the revised version of DSM-III (DSM-III-R). It offers a convenient means to screen clinical populations of alcoholics and drug abusers, as well as general populations, for pathological gambling.
```

### Paper 21/44 — `P-8E99EA3EA1`
- **paper_id:** `P-8E99EA3EA1`
- **Title:** Where to put Compulsive Sexual Behavior Disorder (CSBD)? Phenomenology matters •
- **Authors:** Rumpf HJ, Montag C (2022) · **Venue:** Journal of behavioral addictions
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 21 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractIn this commentary paper, it is discussed if Compulsive Sexual Behavior Disorder (CSBD) is best categorized as an Impulse Control Disorder, an Obsessive-Compulsive Disorder or in light of the overlap of characteristics with both Gaming and Gambling Disorder as an addictive behavior. The overlapping features are: loss of control over the respective excessive behavior, giving increasing priority to the excessive behavior under investigation and upholding such a behavior despite negative consequences. Besides empirical evidence regarding underlying mechanisms, phenomenology also plays an important role to correctly classify CSBD. The phenomenological aspects of CSBD clearly speak in favor of classifying CSBD under the umbrella of addictive behaviors.

INTRODUCTION:
The investigation of behavioral addictions represents a timely and important research topic and got rising attention, in particular with the inclusion of Gaming Disorder as an addictive behavior in the recent International Classification of Diseases - 11th version (ICD-11) which has been appreciated by scholars and clinicians (Billieux, Stein, Castro-Calvo, Higushi, & King, 2021; Pontes et al., 2019; Rumpf et al., 2018; Saunders et al., 2017). Beyond Gaming Disorder, other behavioral conditions are currently discussed to perhaps be included as a behavioral addiction in the next revision of the International Classification of Diseases (Montag, Wegmann, Sariyska, Demetrovics, & Brand, 2021). Among these are behaviors related to excessive buying or excessive social media use (Brand, Rumpf, Demetrovics, et al., 2022). In this realm, also another disorder has been the focus of debate, namely Compulsive Sexual Behavior Disorder (CSBD). CSBD is officially recognized in the recent ICD-11, but interestingly not as an addictive disorder, but as an Impulse Control Disorder. 1 Not all researchers agree upon the correctness of this classification. For instance, Gola et al. (2022) made the observation that “data suggest similarities between CSBD and addiction” and they are of the opinion that with additional empirical evidence CSBD might be reclassified as an addictive behavior (p. 4). Such a reclassification would not happen for the first time. For instance, whereas Pathological Gambling was categorized as an Impulse Disorder in ICD-10 (Habit and Impulse Disorders), it now is categorized as Gambling Disorder among the category of Disorders due to Addictive Behaviours. According to ICD-10, habit and impulse disorders “are characterized by repeated acts that have no clear rational motivation, cannot be controlled, and generally harm the patient's own interests and those of other people.” Moreover, the afflicted patients report “that the behaviour is associated with impulses to action.” 2 Although loss of control and significant impairment due to excessive gambling still play an important role in the diagnosis of Gambling Disorder in ICD-11, the “impulses to action” are not included as a clinical description anymore.Is it likely that CSBD will also go the way from belonging to the category of an Impulse Control Disorder to a Disorder Due to Addictive Behaviours in the near future? Sassover and Weinstein (2022) come to the conclusion that an answer to this question cannot be provided at the moment, because current evidence regarding this question is “anecdotal” and “insufficient” (p. 1). Although we do not agree with this view, the authors have to be commended for critically summarizing the evidence and for the reminder to be cautious in making premature assignments. But what kind of evidence would be needed to be observed to speak of an addictive behavior (and not of a compulsive or impulsive behavior)? In short, Brand, Rumpf, Demetrovics et al. (2022) mention three areas to be scrutinized. First, the observed addictive behavior needs to be clinically relevant going along with significant impairments in the life of the afflicted person. Second, the investigated excessive behavior can be best explained by an addiction framework and third empirical evidence from psychology, psychiatry and the neurosciences should back up such a theoretical fit.

COMPARISON OF THE D
```

### Paper 22/44 — `P-E1F74014C5`
- **paper_id:** `P-E1F74014C5`
- **Title:** Decision making in pathological gambling: a comparison between pathological gamblers, alcohol dependents, persons with Tourette syndrome, and normal controls
- **Authors:** Goudriaan AE, Oosterlaan J, de Beurs E, van den Brink W (2005) · **Venue:** Brain research. Cognitive brain research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 300 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Decision making deficits play an important role in the definition of pathological gambling (PG). However, only few empirical studies are available regarding decision making processes in PG. This study therefore compares decision making processes in PG and normal controls in detail using three decision making tasks examining general performance levels on these tasks as well as feedback processing using reaction time analyses. To investigate the specificity of decision making deficits in PG, a substance dependence group (alcohol dependence; AD) and an impulse control disordered group (Tourette syndrome; TS) were included. The PG group (n = 48), AD group (n = 46), TS group (n = 47), and a normal control (NC) group (n = 49) were administered (1) the Iowa Gambling Task (IGT), an ecologically valid gambling task; (2) the Card Playing Task, a task measuring perseveration for reward; and (3) a Go/No-Go discrimination task, a task measuring reward and response cost sensitivity. The PG group showed a diminished performance on all tasks and deficient feedback processing as compared to the NC group on the IGT and the Card Playing Task. In general, performance measures were not associated with levels of comorbidity or with self-reported motivational measures. For the larger part, deficiencies in decision making processes in the PG group were also present in the AD group, but not in the TS group. Subgroup analyses revealed larger decision making deficits in pathological slot machine gamblers than in pathological casino gamblers. Deficits in decision making and feedback processing in PG should be addressed in treatment and incorporated more explicitly in theoretical models of PG.
```

### Paper 23/44 — `P-77773DBA6B`
- **paper_id:** `P-77773DBA6B`
- **Title:** Reward deficiency syndrome: a biogenetic model for the diagnosis and treatment of impulsive, addictive, and compulsive behaviors
- **Authors:** Blum K, Braverman ER, Holder JM, Lubar JF et al. (2000) · **Venue:** Journal of psychoactive drugs
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 546 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The dopaminergic system, and in particular the dopamine D2 receptor, has been implicated in reward mechanisms. The net effect of neurotransmitter interaction at the mesolimbic brain region induces "reward" when dopamine (DA) is released from the neuron at the nucleus accumbens and interacts with a dopamine D2 receptor. "The reward cascade" involves the release of serotonin, which in turn at the hypothalmus stimulates enkephalin, which in turn inhibits GABA at the substania nigra, which in turn fine tunes the amount of DA released at the nucleus accumbens or "reward site." It is well known that under normal conditions in the reward site DA works to maintain our normal drives. In fact, DA has become to be known as the "pleasure molecule" and/or the "antistress molecule." When DA is released into the synapse, it stimulates a number a DA receptors (D1-D5) which results in increased feelings of well-being and stress reduction. A consensus of the literature suggests that when there is a dysfunction in the brain reward cascade, which could be caused by certain genetic variants (polygenic), especially in the DA system causing a hypodopaminergic trait, the brain of that person requires a DA fix to feel good. This trait leads to multiple drug-seeking behavior. This is so because alcohol, cocaine, heroin, marijuana, nicotine, and glucose all cause activation and neuronal release of brain DA, which could heal the abnormal cravings. Certainly after ten years of study we could say with confidence that carriers of the DAD2 receptor A1 allele have compromised D2 receptors. Therefore lack of D2 receptors causes individuals to have a high risk for multiple addictive, impulsive and compulsive behavioral propensities, such as severe alcoholism, cocaine, heroin, marijuana and nicotine use, glucose bingeing, pathological gambling, sex addiction, ADHD, Tourette's Syndrome, autism, chronic violence, posttraumatic stress disorder, schizoid/avoidant cluster, conduct disorder and antisocial behavior. In order to explain the breakdown of the reward cascade due to both multiple genes and environmental stimuli (pleiotropism) and resultant aberrant behaviors, Blum united this hypodopaminergic trait under the rubric of a reward deficiency syndrome.
```

### Paper 24/44 — `P-1438C3FCD5`
- **paper_id:** `P-1438C3FCD5`
- **Title:** Gambling Disorder and comorbid PTSD: A systematic review of empirical research
- **Authors:** Moore LH 3rd, Grubbs JB (2021) · **Venue:** Addictive behaviors
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with ptsd)
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background and aims Gambling Disorder (GD) and Posttraumatic Stress Disorder (PTSD) are frequently comorbid and often associated with a more severe clinical profile compared to those with either diagnosis alone. Despite recent growing interest in this comorbidity, there has been little effort to synthesize this domain of research and define areas of need for future research. Design The present work details a systematic review of empirical studies examining the relationship between PTSD and GD-related factors. This review encompassed 74 studies each examining the overlap between GD and the following domains: PTSD, Trauma, Adverse Childhood Experiences, and Stressful Life Events. Findings The included studies yielded 91 independent samples each providing associations between the above-mentioned constructs. The present work found that stress, trauma, and symptom severity of PTSD each influence the severity of both GD and subclinical levels of GD. The severity, type, and time at which trauma occurs in the lifespan all appear to influence the predictive strength of trauma on GD severity. However, PTSD symptoms appear to have a greater impact on GD severity compared to trauma alone. Conclusion PTSD symptoms result in increased severity of GD, and pathological dissociation plays a particularly important role in exacerbating this relationship. Clinical and etiological implications, as well as direction for future research from these findings, are revealed and discussed.
```

### Paper 25/44 — `P-2B692BC791`
- **paper_id:** `P-2B692BC791`
- **Title:** Studies of the 48 bp repeat polymorphism of the DRD4 gene in impulsive, compulsive, addictive behaviors: Tourette syndrome, ADHD, pathological gambling, and substance abuse
- **Authors:** Comings DE, Gonzalez N, Wu S, Gade R et al. (1999) · **Venue:** American journal of medical genetics
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 149 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Prior studies have reported an association between the presence of the 7 repeat allele of the 48 bp repeat polymorphism of the third cytoplasmic loop of the dopamine D4 receptor gene (DRD4) and novelty seeking behaviors, attention deficit hyperactivity disorder (ADHD), Tourette syndrome (TS), pathological gambling, and substance abuse. However, other studies have failed to replicate some of these observations. To determine whether we could replicate these associations we genotyped 737 individuals from four different groups of control subjects, and 707 index subjects from four different groups of impulsive, compulsive addictive behaviors including substance abuse, pathological gambling, TS, and ADHD. Chi-square analysis of those carrying the 7 allele versus non-7 allele carriers was not significant for any of the groups using a Bonferroni corrected alpha of.0125. However, chi-square analysis of those carrying any 5 to 8 allele versus noncarriers was significant for pathological gambling (p <.0001), ADHD (p </=.01) and the total index group (p </=.0004). When the comparison included all 7 alleles the results were significant for gamblers (p <.0001), TS (p </=.003), ADHD (p </=.003), and the total group (p </=.0002). There was a significant increase in the frequency of heterozygosity versus homozygosity for all alleles for pathological gamblers (p </=.0031) and the total index group (p </=.0015), suggesting that heterosis played a role. In the substance abuse subjects a quantitative summary variable for the severity of drug dependence, based on the Addiction Severity Index, showed that the scores varied by increasing severity across the following genotypes: 44 </= heterozygotes </= 77 </= 22. Studies of other quantitative traits indicated an important role for the 2 allele and the 22, 24, and 27 genotypes. All studies indicated that the role of the DRD4 gene in impulsive, compulsive, addictive behaviors is more complex than a sole focus on the 7 versus non-7 alleles.
```

### Paper 26/44 — `P-18490B1DDF`
- **paper_id:** `P-18490B1DDF`
- **Title:** Prevalence of comorbid disorders in problem and pathological gambling: systematic review and meta-analysis of population surveys
- **Authors:** Lorains FK, Cowlishaw S, Thomas SA (2011) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 609 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aims This paper reviews evidence pertaining to the prevalence of common comorbid disorders, including alcohol use disorder, depression, substance use disorders, nicotine dependence, anxiety disorders and antisocial personality disorder, in population-representative samples of problem and pathological gamblers. Methods A systematic search was conducted for peer-reviewed and unpublished articles reported between 1 January 1998 and 20 September 2010. Only studies which examined the prevalence of comorbid conditions in problem and/or pathological gamblers from a general population sample using randomized sampling methods and standardized measurement tools were included. Meta-analysis techniques were then performed to synthesize the included studies and estimate the weighted mean effect size and heterogeneity across studies. Results Eleven eligible studies were identified from the literature. Results from across the studies indicated that problem and pathological gamblers had high rates of other comorbid disorders. The highest mean prevalence was for nicotine dependence (60.1%), followed by a substance use disorder (57.5%), any type of mood disorder (37.9%) and any type of anxiety disorder (37.4%). However, there was evidence of moderate heterogeneity across studies, suggesting that rate estimates do not necessarily converge around a single population figure, and that weighted means should be interpreted with caution. Conclusions Problem and pathological gamblers experience high levels of other comorbid mental health disorders and screening for comorbid disorders upon entering treatment for gambling problems is recommended. Further research is required to explore the underlying causes of variability observed in the prevalence estimates.
```

### Paper 27/44 — `P-406EF90845`
- **paper_id:** `P-406EF90845`
- **Title:** Impulsivity in Gambling Disorder and problem gambling: a meta-analysis
- **Authors:** Ioannidis K, Hook R, Wickham K, Grant JE et al. (2019) · **Venue:** Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 199 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Gambling Disorder is a prevalent psychiatric condition often linked to dysfunction of cognitive domains regulating impulsive behavior. Despite the centrality of impulsivity to neurobiological models of Gambling Disorder, a comprehensive meta-analysis of all impulsive cognitive domains has yet to be conducted. It is also not clear whether cognitive deficits in Gambling Disorder extend to those with problem (at-risk) gambling. A systematic review was undertaken of case-control studies examining the following cognitive domains in Gambling Disorder or in at-risk (problem) gambling: attentional inhibition, motor inhibition, discounting, decision-making, and reflection impulsivity. Case-control differences in cognition were identified using meta-analysis (random-effects modeling). Moderation analysis explored potential influences of age, gender, presence/absence of comorbidities in cases, geographical region, and study quality on cognitive performance. Gambling Disorder was associated with significant impairments in motor (g = 0.39-0.48) and attentional (g = 0.55) inhibition, discounting (g = 0.66), and decision-making (g = 0.63) tasks. For problem gambling, only decision-making had sufficient data for meta-analysis, yielding significant impairment versus controls (g = 0.66); however, study quality was relatively low. Insufficient data were available for meta-analysis of reflection impulsivity. There was evidence for significant publication bias only for the discounting domain, after an outlier study was excluded. Study quality overall was reasonable (mean score 71.9% of maximum), but most studies (~85%) did not screen for comorbid impulse control and related disorders. This meta-analysis indicates heightened impulsivity across a range of cognitive domains in Gambling Disorder. Decision-making impulsivity may extend to problem (at-risk) gambling, but further studies are needed to confirm such candidate cognitive vulnerability markers.
```

### Paper 28/44 — `P-28B3C1C568`
- **paper_id:** `P-28B3C1C568`
- **Title:** Understanding gambling related harm: a proposed definition, conceptual framework, and taxonomy of harms
- **Authors:** Langham E, Thorne H, Browne M, Donaldson P et al. (2016) · **Venue:** BMC public health
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `mainstream_clinical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 406 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Harm from gambling is known to impact individuals, families, and communities; and these harms are not restricted to people with a gambling disorder. Currently, there is no robust and inclusive internationally agreed upon definition of gambling harm. In addition, the current landscape of gambling policy and research uses inadequate proxy measures of harm, such as problem gambling symptomology, that contribute to a limited understanding of gambling harms. These issues impede efforts to address gambling from a public health perspective. Methods Data regarding harms from gambling was gathered using four separate methodologies, a literature review, focus groups and interviews with professionals involved in the support and treatment of gambling problems, interviews with people who gamble and their affected others, and an analysis of public forum posts for people experiencing problems with gambling and their affected others. The experience of harm related to gambling was examined to generate a conceptual framework. The catalogue of harms experienced were organised as a taxonomy. Results The current paper proposes a definition and conceptual framework of gambling related harm that captures the full breadth of harms that gambling can contribute to; as well as a taxonomy of harms to facilitate the development of more appropriate measures of harm. Conclusions Our aim is to create a dialogue that will lead to a more coherent interpretation of gambling harm across treatment providers, policy makers and researchers.
```

### Paper 29/44 — `P-CBBA82636B`
- **paper_id:** `P-CBBA82636B`
- **Title:** Review. The neurobiology of pathological gambling and drug addiction: an overview and new findings
- **Authors:** Potenza MN (2008) · **Venue:** Philosophical transactions of the Royal Society of London. Series B, Biological sciences
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 281 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Gambling is a prevalent recreational behaviour. Approximately 5% of adults have been estimated to experience problems with gambling. The most severe form of gambling, pathological gambling (PG), is recognized as a mental health condition. Two alternate non-mutually exclusive conceptualizations of PG have considered it as an obsessive-compulsive spectrum disorder and a 'behavioural' addiction. The most appropriate conceptualization of PG has important theoretical and practical implications. Data suggest a closer relationship between PG and substance use disorders than exists between PG and obsessive-compulsive disorder. This paper will review data on the neurobiology of PG, consider its conceptualization as a behavioural addiction, discuss impulsivity as an underlying construct, and present new brain imaging findings investigating the neural correlates of craving states in PG as compared to those in cocaine dependence. Implications for prevention and treatment strategies will be discussed.
```

### Paper 30/44 — `P-8D885FD037`
- **paper_id:** `P-8D885FD037`
- **Title:** Gambling Disorder and Stigma: Opportunities for Treatment and Prevention
- **Authors:** Quigley L (2022) · **Venue:** Current addiction reports
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 36 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Purpose of ReviewGambling disorder is among the most stigmatized mental health problems. More research is needed to understand the mechanisms that underlie this stigma and the effects of stigma-reduction interventions. This paper reviews extant literature on the stigma of gambling disorder and highlights evidence from this research and the broader mental illness stigma literature to help advance research on the prevention and reduction of gambling-related stigma.Recent FindingThe public stigma of gambling disorder includes stereotypes of affected individuals as “greedy” and “irresponsible,” beliefs that affected individuals are to blame for their problems, and desire to avoid social contact with affected individuals. Stigmatizing attitudes held by the public are often internalized by individuals with gambling disorder, which leads to problem concealment, reduced treatment-seeking, and decreased self-esteem. Women with gambling disorder, as well as those with more severe gambling problems and who perceive greater stigma by the public, are most vulnerable to self-stigma. There is evidence that certain beliefs may underlie the stigmatization of gambling disorder, including beliefs about its causes. Contact- and education-based interventions show efficacy for the reduction of mental illness-related stigma more broadly; additional research is needed to determine the efficacy of various stigma reduction strategies for gambling disorder specifically.SummaryGambling disorder is highly stigmatized relative to other mental health problems, in part because it is viewed as more likely to be caused by controllable factors. Interventions that emphasize the biopsychosocial etiology of gambling disorder may help to prevent and reduce the blame and stigmatization of affected individuals. Structural stigma within domains such as legislation, healthcare, and the gambling industry, interventions to reduce self-stigma, stigma among mental health professionals, and the influence of culture on stigma and its reduction are critical issues for future research.

INTRODUCTION:
Gambling disorder is defined in the fifth edition of the Diagnostic and Statistical Manual (DSM-5; [2]) as a persistent and recurrent pattern of gambling that causes functional problems or distress for the affected individual. Gambling disorder is classified as an addictive disorder in the DSM-5, along with alcohol and other substance use disorders, which is a change from prior editions of the DSM that classified gambling disorder as a disorder of impulse control. The lifetime prevalence of gambling disorder is estimated to be about 0.5% in the USA and between 0.5 and 2% in other countries such as the UK, Australia, Hong Kong, and Canada [50, 63]. There is evidence that rates of both problematic and recreational gambling may be declining in Western countries, which is thought to be due to the public’s increased knowledge of gambling-related harms and the decreased novelty of legal gambling [1, 63]. However, this trend may not apply to other parts of the world, where legal gambling is less accessible and established [65]. Overall gambling frequency and rates of gambling disorder have further decreased along with the closure of casinos and other in-person gambling venues due to the COVID-19 pandemic [29]. However, a subset of people, who tended to have more severe gambling problems and were younger in age, reported that they increased their gambling during the pandemic [29].Individuals with gambling disorder often suffer serious consequences, including financial loss, damage to relationships, mental and physical health problems, and impairment at work [36]. Despite its harms to those affected, gambling disorder is associated with a low rate of help-seeking [50]. Only about one in 10 people with gambling problems seeks treatment, and by that time, they have typically suffered from symptoms for 7 to 10 years. Effective psychological treatments for gambling disorder exist, including cognitive-behavioral therapy (CBT) and motivational interviewing [55, 66]. However, individuals with gambling problems report significant barriers to help-seeking, with a desire to manage the
```

### Paper 31/44 — `P-2A9A4E5041`
- **paper_id:** `P-2A9A4E5041`
- **Title:** Dropout from face-to-face, multi-session psychological treatments for problem and disordered gambling: A systematic review and meta-analysis
- **Authors:** Pfund RA, Peter SC, McAfee NW, Ginley MK et al. (2021) · **Venue:** Psychology of addictive behaviors : journal of the Society of Psychologists in Addictive Behaviors
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective The aims of this systematic review and meta-analysis were to examine the overall prevalence of dropout from psychological treatments for problem gambling and gambling disorder and to examine how study, client, and treatment variables influenced dropout rates. Method A systematic search was conducted to identify studies of cognitive and/or behavioral therapies and motivational interventions for problem gambling and gambling disorder. Meta-analysis was used to calculate an overall weighted dropout rate. Random effect meta-regressions were used to examine covariates of dropout rates. Mixed-effect subgroup analyses were used to examine moderators of dropout rates. Results The systematic search identified 24 studies (31 dropout rates) comprising 2,791 participants. Using a random-effects model, the overall weighted dropout rate was 39.1%, 95% CI [33.0%, 45.6%]. Increases in the percentage of married participants were significantly associated with lower dropout rates. Dropout rates were significantly higher when dropout was defined as attending all sessions of a treatment protocol compared to when defined as attending a prespecified number of sessions different from the total in the protocol and when defined as study therapists judging participants to be dropouts. Insufficient reporting of some gambling-related variables and other psychological symptom variables prevented a thorough examination of covariates and moderators. Conclusions A large proportion of individuals drop out of treatment for problem gambling and gambling disorder. Future research should examine the reasons for dropout across marital statuses and should adopt dropout definitions that consider session-by-session symptom change. (PsycInfo Database Record (c) 2021 APA, all rights reserved).
```

### Paper 32/44 — `P-993C1467AC`
- **paper_id:** `P-993C1467AC`
- **Title:** Risk Factors for Gambling Disorder: A Systematic Review
- **Authors:** Moreira D, Azeredo A, Dias P (2023) · **Venue:** Journal of gambling studies
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 79 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Gambling disorder is a common and problematic behavioral disorder associated with depression, substance abuse, domestic violence, bankruptcy, and high suicide rates. In the fifth edition of the Diagnostic and Statistical Manual of Mental Disorders (DSM-5), pathological gambling was renamed "gambling disorder" and moved to the Substance-Related and Addiction Disorders chapter to acknowledge that research suggests that pathological gambling and alcohol and drug addiction are related. Therefore, this paper provides a systematic review of risk factors for gambling disorder. Systematic searches of EBSCO, PubMed, and Web of Science identified 33 records that met study inclusion criteria. A revised study acknowledges as risk factors for developing/maintaining a gambling disorder being a single young male, or married for less than 5 years, living alone, having a poor education, and struggling financially.
```

### Paper 33/44 — `P-6F97B80165`
- **paper_id:** `P-6F97B80165`
- **Title:** Neurodevelopment, impulsivity, and adolescent gambling
- **Authors:** Chambers RA, Potenza MN (2003) · **Venue:** Journal of gambling studies
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `phenomenology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 175 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The prevalence of problem and pathological gambling in adolescence and young adulthood has been found to be two- to fourfold higher than in adulthood. Given that these high rates might predict future increases across all age groups, it is important to explore the causes of the elevated rates of problem and pathological gambling among youths. This article reviews evidence for a neurobiological basis for adolescent vulnerability to problem and pathological gambling behaviors. We propose that a common trait motif of impulsivity might underlie phenomenology of pathological gambling, commonly comorbid psychiatric disorders, and related aspects of adolescent behavior. Recent advances in understanding the brain mechanisms involved in motivation, reward, and decision-making allow a discussion of neural circuitry underlying impulsivity. Emerging data indicate that important neurodevelopmental events during adolescence occur in brain regions associated with motivation and impulsive behavior. We hypothesize that immaturity of frontal cortical and subcortical monoaminergic systems during normal neurodevelopment underlies adolescent impulsivity as a transitional trait-behavior. While these neurodevelopmental processes may confer advantage by promoting a learning drive for optimal adaptation to adult roles, they may also confer an increased vulnerability to addictive behaviors such as problem and pathological gambling. An exploration of the developmental changes in neural circuitry involved in impulse control has significant implications for understanding adolescent behaviors and treating problem and pathological gambling among youths.
```

### Paper 34/44 — `P-BC5AD1F7C7`
- **paper_id:** `P-BC5AD1F7C7`
- **Title:** Neurocognitive functions in pathological gambling: a comparison with alcohol dependence, Tourette syndrome and normal controls
- **Authors:** Goudriaan AE, Oosterlaan J, de Beurs E, van den Brink W (2006) · **Venue:** Addiction (Abingdon, England)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 307 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Aims Neurocognitive functions in pathological gambling have relevance for the aetiology and treatment of this disorder, yet are poorly understood. This study therefore investigated neurocognitive impairments of executive functions in a group of carefully screened Diagnostic and Statistical Manual version IV (DSM-IV-TR) pathological gamblers. Performance was compared to a group of normal control participants. To study the specificity of these neurocognitive deficits, a substance dependence group (alcohol dependence) and an impulse control disorder group (Tourette syndrome) were included. Design Cross-sectional study. Setting Addiction and general mental health treatment centres. Participants Forty-nine pathological gamblers, 48 abstinent alcohol-dependent patients, 46 participants with Tourette syndrome and 49 normal control participants. Measurements A comprehensive neuropsychological battery measuring executive functions as well as basic cognitive functions. Findings Both the pathological gambling and the alcohol dependent groups were characterized by diminished performance on inhibition, time estimation, cognitive flexibility and planning tasks. The Tourette syndrome group showed deficits only on inhibition tasks. Basic cognitive functions were intact in all clinical groups. Comorbid attention deficit hyperactivity disorder, antisocial personality disorder and nicotine dependence influenced the impaired functions of the clinical groups only minimally. Conclusions Carefully screened groups of pathological gamblers and alcohol dependents were characterized by diminished executive functioning, suggesting a dysfunction of frontal lobe circuitry in these disorders. The resemblance between the pathological gambling group and the alcohol dependence group suggests a common neurocognitive aetiology for these disorders. Psychosocial treatment of these disorders could benefit from assessing and targeting deficits in executive functions, as they probably influence the course of these disorders negatively.
```

### Paper 35/44 — `P-AECA5E23DD`
- **paper_id:** `P-AECA5E23DD`
- **Title:** Exploring dopaminergic transmission in gambling addiction: A systematic translational review
- **Authors:** Pettorruso M, Zoratto F, Miuli A, De Risio L et al. (2020) · **Venue:** Neuroscience and biobehavioral reviews
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dopamine has a crucial and well-documented role in the development and maintenance of Gambling Disorder (GD). This systematic review adopts a translational approach aimed at providing a comprehensive synthesis of current clinical and preclinical knowledge on dopaminergic function in GD at a neurobiological level. To this end, we present and discuss converging dopaminergic alterations and phenotypes. Preclinical and clinical review protocols were registered on the PROSPERO database (CRD42019124404, CRD42019124405). The literature search was conducted in accordance with PRISMA guidelines using three databases (PubMed, Web of Science, Scopus). We identified 67 preclinical studies using pharmacological and non-pharmacological manipulations of the gambling-like phenotype and 33 human studies investigating either genetic polymorphisms or functional brain imaging data. Dopamine transporter and D2, D3, D4 receptor alterations showed strongest translational concordance. Though no postsynaptic dopaminergic alterations were observed, several studies point at dysfunctions in presynaptic dopamine trafficking in GD, suggestive of hyperdopaminergic states. Developing meaningful translational models is essential to working towards the development of an integrated conceptual framework for GD and neurobiologically-based treatment interventions.
```

### Paper 36/44 — `P-B9F64E17DD`
- **paper_id:** `P-B9F64E17DD`
- **Title:** A study of the dopamine D2 receptor gene in pathological gambling
- **Authors:** Comings DE, Rosenthal RJ, Lesieur HR, Rugle LJ et al. (1996) · **Venue:** Pharmacogenetics
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `genetics` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 191 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Pathological gambling has been termed both the 'pure' and the 'hidden' addiction. 'Pure' because it is not associated with the intake of any addicting substance, and 'hidden' because it is an extension of a common, socially accepted behaviour. The Taq A1 variant of the human DRD2 gene has been associated with drug addiction, some forms of severe alcoholism, and other impulsive, addictive behaviours. We have sought to determine if there is a similar association with pathological gambling. A total of 222 non-Hispanic Caucasian pathological gamblers from multiple sites across the US participated in the study. Of these 171 donated a sample of blood, 127 filled out several questionnaires, and 102 did both. Of the 171 pathological gamblers 50.9% carried the D2A1 allele versus 25.9% of the 714 known non-Hispanic Caucasian controls screened to exclude drug and alcohol abuse, p < 0.00000001, odds ratio (OR) = 2.96. For the 102 gamblers who filled out the questionnaires, 63.8% of those in the upper half of the Pathological Gambling Score (more severe) carried the D2A1 allele (OR versus controls = 5.03), compared to 40.9% in the lower half (less severe). Of those who had no comorbid substance abuse, 44.1% carried the D2A1 allele, compared to 60.5% of those who had comorbid substance abuse. Forty-eight controls and 102 gamblers completed a shorter version of the Pathological Gambling Score. Of the 45 controls with a score of zero, 17.8% carried the D2A1 allele. Of the 99 gamblers with a score of 5 or more, 52.5% carried the D2A1 allele (chi 2 = 15.36, p = 0.00009). These results suggest that genetic variants at the DRD2 gene play a role in pathological gambling, and support the concept that variants of this gene are a risk factor for impulsive and addictive behaviours.
```

### Paper 37/44 — `P-2C5A9F9364`
- **paper_id:** `P-2C5A9F9364`
- **Title:** Prevalence of Problem Gambling: A Meta-analysis of Recent Empirical Research (2016-2022)
- **Authors:** Gabellini E, Lucchini F, Gattoni ME (2023) · **Venue:** Journal of gambling studies
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `meta_analysis` | **Citations:** 79 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Gambling is widely considered a socially acceptable form of recreation. However, for a small minority of individuals, it can become both addictive and problematic with severe adverse consequences. The aim of this systematic review and meta-analysis is to provide an overview of prevalence studies published between 2016 and the first quarter of 2022 and an updated estimate of problem gambling in the general adult population. A systematic review and a meta-analysis were carried out using academic databases, Internet, and governmental websites. Following this search and utilizing exclusion criteria, 23 studies on adult gambling prevalence were identified, distinguishing between moderate risk/at risk gambling and problem/pathological gambling. This study found a prevalence of moderate risk/at risk gambling to be 2.43% and of problem/pathological gambling to be 1.29% in the adult population. As difficult as it may be to compare studies due to different methodological procedures, cutoffs, and time frames, the present meta-analysis highlights the variations of prevalence across different countries, giving due consideration to the differences between levels of risk and severity. This work intends to provide a starting point for policymakers and academics to fill the gaps on gambling research-more specifically in some countries where the lack of research in this field is evident-and to study the effectiveness of policies implemented to mitigate gambling harm.
```

### Paper 38/44 — `P-E3E9EE188C`
- **paper_id:** `P-E3E9EE188C`
- **Title:** Current pharmacotherapy for gambling disorder: a systematic review
- **Authors:** Kraus SW, Etuk R, Potenza MN (2020) · **Venue:** Expert opinion on pharmacotherapy
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction : Gambling disorder is classified as an addictive disorder and is associated with significant distress and impairment in personal, social, occupational or other important areas of functioning. Although no pharmacotherapy has a formal indication for gambling disorder, data suggest potential benefits of specific medications. Area covered : This systematic review evaluated findings from 19 randomized controlled trials testing pharmacotherapies for the treatment of gambling disorder. Expert opinion : Few randomized controlled trials have studied pharmacotherapies for gambling disorder. Though results are limited, opioid antagonists like naltrexone showed promise in the pharmacological treatment of gambling disorder. Pharmacotherapy combined with psychotherapy treatments for gambling disorder may provide better rates of patient retention in comparison to pharmacology-only treatments, though further research is needed in this area. Future studies should address gaps relating to considerations of racial, ethnic, gender and other individual differences in clinical studies. Because gambling disorder often co-occurs with other psychiatric disorders, additional research is needed to test treatments for dually diagnosed patients.
```

### Paper 39/44 — `P-EAC958C311`
- **paper_id:** `P-EAC958C311`
- **Title:** Is there a health inequality in gambling related harms? A systematic review
- **Authors:** Raybould JN, Larkin M, Tunney RJ (2021) · **Venue:** BMC public health
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `public_health` | **Track:** `social_cultural_historical` | **Design Hint:** `systematic_review` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Here we present a systematic review of the existing research into gambling harms, in order to determine whether there are differences in the presentation of these across demographic groups such as age, gender, culture, and socioeconomic status, or gambling behaviour categories such as risk severity and participation frequency. Primary and secondary outcome measures Inclusion criteria were: 1) focus on gambling harms; 2) focus on harms to the gambler rather than affected others; 3) discussion of specific listed harms and not just harms in general terms. Exclusion criteria were: 1) research of non-human subjects; 2) not written in English; 3) not an empirical study; 4) not available as a full article. Methods We conducted a systematic search using the Web of Science and Scopus databases in August 2020. Assessment of quality took place using Standard Quality Assessment Criteria. Results A total of 59 studies published between 1994 and 2020 met the inclusion criteria. These were categorised into thematic groups for comparison and discussion. There were replicated differences found in groups defined by age, socioeconomic status, education level, ethnicity and culture, risk severity, and gambling behaviours. Conclusion Harms appear to be dependent on specific social, demographic and environmental conditions that suggests there is a health inequality in gambling related harms. Further investigation is required to develop standardised measurement tools and to understand confounding variables and co-morbidities. With a robust understanding of harms distribution in the population, Primary Care Workers will be better equipped to identify those who are at risk, or who are showing signs of Gambling Disorder, and to target prevention and intervention programmes appropriately.
```

### Paper 40/44 — `P-2B5E3B1F9C`
- **paper_id:** `P-2B5E3B1F9C`
- **Title:** Agency (Stanford Encyclopedia of Philosophy)
- **Authors:** Schlosser, Markus (2015) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — SEP philosophy entry directly discussing Gambling Disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
1. Introduction 

In a very broad sense, agency is virtually everywhere. Whenever
entities enter into causal relationships, they can be said to act on
each other and interact with each other, bringing about changes in
each other. In this very broad sense, it is possible to identify
agents and agency, and patients and patiency, virtually 
everywhere. [ 1 ] 
Usually, though, the term ‘agency’ is used in a much narrower sense to denote the performance of intentional actions. This
way of thinking about agency has a long history in philosophy and it
can be traced back to Hume and Aristotle, among other historical
figures. In contemporary analytic philosophy, it is most commonly
associated with the influential work of Anscombe (1957) and Davidson
(1963). Anscombe’s and Davidson’s views differ
significantly in many respects, but they share the central doctrine
that action is to be explained in terms of the intentionality of intentional action. In the debates that followed, the philosophy of
action revolved largely around the notion of intentional action. For
some time, the term ‘agency’ was rarely used, and if it was, it was usually taken to refer to the exercise of the capacity to perform intentional actions. [ 2 ] This has changed in the more recent
debate, where talk about agency has become more and more common in
many areas of philosophy (and in other areas of
research). [ 3 ] To
some extent, this focus on the notion of agency has been fuelled by a
resistance to the assimilation of agency to intentional action. As we
will see in the following section, this resistance amounts in some
cases to the rejection of the standard conception of action,
in some cases it amounts to the rejection of the
standard theory of action, and in some it amounts to the
more modest claim that there are different kinds of
agency.

 2. Conceptions, theories, and kinds of agency 

The contributions of Anscombe and Davidson have established a
standard conception of action, and Davidson’s work has provided
the groundwork for a standard theory of action. At the core of the
standard conception are the following two claims. First, the notion of
intentional action is more fundamental than the notion of action. In
particular, action is to be explained in terms of the intentionality
of intentional action. Second, there is a close connection between
intentional action and acting for a reason.

There are two ways of spelling out the first claim (which
correspond to two different views on the individuation of actions; see
 section 3.4 ). According to the first, one
and the same event can be more than one action under different
descriptions , and an event is an action just in case it is an
intentional action under some description. An action, that
is, may be intentional under some description and unintentional under
others (Anscombe 1957; Davidson 1963). Suppose that you alert the
burglar by turning on the light, and suppose that this is one event
that is intentional under the description ‘turning on the
light’, but not under ‘alerting the burglar’. On this view, alerting the burglar is nevertheless something that you do,
given that the event is an intentional action under some description.
According to a second way of spelling out the first claim, something
is an action either if it is identical with or “generated
by” an intentional action (Goldman 1970; see also Ginet
1990). [ 4 ] On this view, alerting the burglar is an action of yours either if it
is an intentional action or if it is generated by an intentional
action (your turning on the light, in this case). If it is merely
generated by an intentional action, it is an unintentional action of
yours. On both views, intentional action is more fundamental than
action itself: action derives from and is dependent on intentional
action. [ 5 ] 

According to the second claim of the standard conception, there is
a close connection between acting intentionally and acting for a
reason. According to Anscombe and Davidson’s early view, this
close connection is identity. Following Aristotle, they both held the
view that to act intentionally is to act for a reason, and that to
act for a reason is to act in a way that can b
```

### Paper 41/44 — `P-40A164244E`
- **paper_id:** `P-40A164244E`
- **Title:** Psychological therapies for pathological and problem gambling
- **Authors:** Cowlishaw S, Merkouris S, Dowling N, Anderson C et al. (2012) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `clinical_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 163 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Various psychological therapies for pathological and problem gambling have been evaluated in randomised trials. A synthesis of best-quality evidence is required. Objectives The objective was to synthesise evidence from randomised trials of psychological therapies for pathological and problem gambling (cognitive-behaviour therapy (CBT), motivational interviewing therapy, integrative therapy, other psychological therapy), in order to indicate the efficacy of therapies and durability of therapy effects, relative to control conditions. Search methods We conducted a search of the Cochrane Depression, Anxiety and Neurosis Review Group's Specialised Register (CCDANCTR), which includes relevant randomised controlled trials from the following bibliographic databases: CENTRAL (The Cochrane Central Register of Controlled Trials) (all years), EMBASE (1974 -), MEDLINE (1950 -) and PsycINFO (1967 -). We also carried out complementary searches of MEDLINE, EMBASE, PsycINFO, LILACS and CENTRAL for studies published between January 1980 and October 2011. We examined the WHO International Clinical Trials Registry Platform and ClinicalTrials.gov and also conducted manual searches of selected journals and reference lists of included studies. Selection criteria Included studies were clinical trials using random allocation to groups, considering pathological or problem gamblers, and evaluating a psychological therapy for pathological or problem gambling. Control conditions included 'no treatment' controls, referral to Gamblers Anonymous and non-specific treatment component controls. Data collection and analysis We systematically extracted data on the characteristics and results of studies. Primary outcomes were measures of gambling symptom severity, financial loss from gambling and frequency of gambling. Secondary outcomes were occurrence of pathological gambling diagnoses and depression and anxiety symptoms. Treatment effects were defined by comparisons between therapy and control conditions at post-treatment assessments (conducted from 0 to 3 months following completion of treatment) and follow-up assessments (conducted from 9 to 12 months following completion of treatment), respectively, using the standardised mean difference (SMD) or risk ratio (RR). We synthesised results through random-effects meta-analysis. Main results Fourteen studies (n = 1245) met the inclusion criteria. Eleven studies compared CBT with control and comparisons at 0 to 3 months post-treatment showed beneficial effects of therapy that ranged from medium (when defined by financial loss from gambling: SMD -0.52; 95% confidence interval (CI) -0.71 to -0.33, n = 505) to very large (for gambling symptom severity: SMD -1.82; 95% CI -2.61 to -1.02, n = 402). Only one study (n = 147) compared groups at 9 to 12 months follow-up and produced smaller effects that were not significant. Four studies of motivational interviewing therapy were identified and mainly considered samples demonstrating less severe gambling (relative to studies of pathological gamblers). Data suggested reduced financial loss from gambling following motivational interviewing therapy at 0 to 3 months post-treatment (SMD -0.41; 95% CI -0.75 to -0.07, n = 244), although comparisons on other outcomes were not significant. The effect approached zero when defined by gambling symptom severity (SMD -0.03; 95% CI -0.55 to 0.50, n = 163). Studies compared groups at 9 to 12 months follow-up and found a significant effect of motivational interviewing therapy in terms of frequency of gambling (SMD -0.53; 95% CI -1.04 to -0.02, n = 62), with comparisons on other outcomes that were not significant. Two studies of integrative therapies also considered samples demonstrating overall low gambling severity, and found no significant effects of therapy at 0 to 3 months post-treatment. Comparisons at 9 to 12 months follow-up suggested a medium effect from therapy in terms of gambling symptom severity, with no significant differences for other outcomes. One study (n = 18) considered another psychological therapy (i.e.Twelve-Step Facilitated Group Therapy) and suggested beneficial effects in terms of most outcomes at 0 to
```

### Paper 42/44 — `P-0F3B72A0DC`
- **paper_id:** `P-0F3B72A0DC`
- **Title:** Latent class analysis of gambling subtypes and impulsive/compulsive associations: Time to rethink diagnostic boundaries for gambling disorder?
- **Authors:** Chamberlain SR, Stochl J, Redden SA, Odlaug BL et al. (2017) · **Venue:** Addictive behaviors
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Gambling Disorder (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 53 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundGambling disorder has been associated with cognitive dysfunction and impaired quality of life. The current definition of non-pathological, problem, and pathological types of gambling is based on total symptom scores, which may overlook nuanced underlying presentations of gambling symptoms. The aims of the current study were (i) to identify subtypes of gambling in young adults, using latent class analysis, based on individual responses from the Structured Clinical Interview for Gambling Disorder (SCI-GD); and (ii) to explore relationships between these gambling subtypes, and clinical/cognitive measures.MethodsTotal 582 non-treatment seeking young adults were recruited from two US cities, on the basis of gambling five or more times per year. Participants undertook clinical and neurocognitive assessment, including stop-signal, decision-making, and set-shifting tasks. Data from individual items of the Structured Clinical Interview for Gambling Disorder (SCI-GD) were entered into latent class analysis. Optimal number of classes representing gambling subtypes was identified using Bayesian Information Criterion and differences between them were explored using multivariate analysis of variance.ResultsThree subtypes of gambling were identified, termed recreational gamblers (60.2% of the sample; reference group), problem gamblers (29.2%), and pathological gamblers (10.5%). Common quality of life impairment, elevated Barratt Impulsivity scores, occurrence of mainstream mental disorders, having a first degree relative with an addiction, and impaired decision-making were evident in both problem and pathological gambling groups. The diagnostic item ‘chasing losses’ most discriminated recreational from problem gamblers, while endorsement of ‘social, financial, or occupational losses due to gambling’ most discriminated pathological gambling from both other groups. Significantly higher rates of impulse control disorders occurred in the pathological group, versus the problem group, who in turn showed significantly higher rates than the reference group. The pathological group also had higher set-shifting errors and nicotine consumption.ConclusionsEven problem gamblers who had a relatively low total SCI-PG scores (mean endorsement of two items) exhibited impaired quality of life, objective cognitive impairment on decision-making, and occurrence of other mental disorders that did not differ significantly from those seen in the pathological gamblers. Furthermore, problem/pathological gambling was associated with other impulse control disorders, but not increased alcohol use. Groups differed on quality of life when classified using the data-driven approach, but not when classified using DSM cut-offs. Thus, the current DSM-5 approach will fail to discriminate a significant fraction of patients with biologically plausible, functionally impairing illness, and may not be ideal in terms of diagnostic classification. Cognitive distortions related to ‘chasing losses’ represent a particularly important candidate treatment target for early intervention.

INTRODUCTION:
1IntroductionGambling is a commonplace activity across cultures, and in extreme forms, can evolve into gambling disorder, a behavioral problem characterized by persistent, recurrent maladaptive patterns of gambling behavior and functional impairment. Lower levels of gambling pathology, however, have remained largely unexamined. For years, researchers and clinicians noted an intermediate level of gambling, termed “problem gambling”, which did not meet full diagnostic criteria but was associated with significant financial and personal difficulties (Currie et al., 2012). This lower level of gambling symptomatology, however, was never codified as a formal diagnosis.Currently, the DSM-5 categorizes gambling disorder severity based on total symptom scores. For a diagnosis of gambling disorder, endorsement of four or more, out of nine criteria, is required (American Psychiatric Association, 2013). The DSM-5 definitions of disease severity are 4–5 criteria for mild, 6–7 for moderate, and 8–9 for severe gambling disorder. Problem gambling is not formally listed in DSM-5, but has
```

### Paper 43/44 — `P-AAD4641A2D`
- **paper_id:** `P-AAD4641A2D`
- **Title:** Impulsive and compulsive behaviors in Parkinson's disease
- **Authors:** Evans AH, Strafella AP, Weintraub D, Stacy M (2009) · **Venue:** Movement disorders : official journal of the Movement Disorder Society
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside parkinson's disease)
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 158 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Antiparkinson therapy can be the primary cause of a range of nonmotor symptoms that include a set of complex disinhibitory psychomotor pathologies and are linked by their repetitive, reward or incentive-based natures. These behaviors relate to aberrant or excessive dopamine receptor stimulation and encompass impulse control disorders (ICDs), punding, and the dopamine dysregulation syndrome (DDS). Common ICDs include pathological gambling, hypersexuality, compulsive eating, and compulsive buying. This review focuses on the phenomenology, epidemiology, and methods to identify and rate these disorders. The management of dopaminergic drug-related compulsive behaviors is discussed in the light of the current understanding of the neurobiological substrate of these disorders.
```

### Paper 44/44 — `P-ECF4F0854A`
- **paper_id:** `P-ECF4F0854A`
- **Title:** Decision-making (in)flexibility in gambling disorder
- **Authors:** Perandrés-Gómez A, Navas JF, van Timmeren T, Perales JC (2021) · **Venue:** Addictive behaviors
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Gambling Disorder)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 30 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Behavioral flexibility -the ability to dynamically readjust our behavior in response to reward contingency changes- is often investigated using probabilistic reversal learning tasks (PRLT). Poor PRLT performance has been proposed as a proxy for compulsivity, and theorized to be related to perseverative gambling. Previous attempts to measure inflexibility with the PRLT in patients with gambling disorder have, however, used a variety of indices that may conflate inflexibility with more general aspects of performance in the task. Methods Trial-by-trial PRLT acquisition and reacquisition curves in 84 treatment-seeking patients with gambling disorder and 64 controls (non-gamblers and non-problem recreational gamblers) were analyzed to distinguish between (a) variability in acquisition learning, and (b) reacquisition learning in reversed contingency phases. Complementarily, stay/switch responses throughout the task were analyzed to identify (c) premature switching, and (d) sensitivity to accumulated negative feedback. Results and interpretation Even after controlling for differences in acquisition learning, patients were slower to readjust their behavior in reversed contingency phases, and were more prone to maintain their decisions despite accumulated negative feedback. Inflexibility in patients with gambling disorder is thus a robust phenomenon that could predate gambling escalation, or result from massive exposure to gambling activities.
```
