# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`specific_learning_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/specific_learning_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 15 scouted landmarks) across 15 disciplines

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

# TARGET DIAGNOSIS: Specific Learning Disorder (`specific_learning_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `neurodevelopmental` | **Prevalence:** ~5–7% school-age & persistent
- **DSM-5-TR:** F81.x | **ICD-11:** 6A03 | **HiTOP:** Neurodevelopmental
- **Summary:** Persistent difficulties in reading, writing, or mathematical reasoning despite adequate instruction; illuminates how educational environments shape impairment.
- **Total Corpus Surveyed:** 297 works | **Core Packet:** 44 works across 15 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 3, core_primary: 40
- **Discipline Mix:** Clinical Psychology: 3, Cognitive Psychology & Science: 3, Critical Psychiatry: 2, Developmental Psychology: 3, Epidemiology: 2, Genetics & Genomics: 3, History of Psychiatry: 4, Lived Experience & Mad Studies: 4, Neuroscience: 3, Phenomenology: 2, Philosophy of Psychiatry: 3, Psychiatry & Clinical Medicine: 3, Psychopharmacology: 1, Public Health & Policy: 1, Sociology: 7

Write ONLY the valid JSON array to: `outputs/specific_learning_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-B543DF4BEF`
- **paper_id:** `P-B543DF4BEF`
- **Title:** Discovery of 42 genome-wide significant loci associated with dyslexia
- **Authors:** Catherine Doust, Pierre Fontanillas, Else Eising, Scott D. Gordon et al. (2022) · **Venue:** Nature Genetics
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `genetics_gwas` | **Citations:** 203 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Compared 51,800 adults self-reporting a dyslexia diagnosis with 1,087,070 controls and found 42 independent loci, 27 of them not previously tied to cognitive traits. Reported similar genetic aetiology across sexes; the self-reported phenotype is an important caveat.
```

### Paper 2/44 — `P-F5E15A6689`
- **paper_id:** `P-F5E15A6689`
- **Title:** The Dyslexia Experience: Difference, Disclosure, Labelling, Discrimination and Stigma
- **Authors:** Neil Alexander‐Passe (2015) · **Venue:** Asia Pacific Journal of Developmental Differences
- **Relevance (Agent 2.5):** `core_primary` (94.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 77 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Compares 22 dyslexic adults with current or past depressive disorder and 7 dyslexic controls using interpretative phenomenological analysis. Focuses on labelling, disclosure, discrimination and stigma.
```

### Paper 3/44 — `P-C63F3D6795`
- **paper_id:** `P-C63F3D6795`
- **Title:** “Telling It Like It Is: The Role of Race, Class, & Culture in the Perpetuation of Learning Disability as a Privileged Category for the White Middle Class”
- **Authors:** Wanda J. Blanchett (2010) · **Venue:** Disability Studies Quarterly
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 149 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that learning disability has operated as a privileged label for the White middle class while other mild disability categories marginalise students of colour. Calls attention to this construction as a neglected issue in disproportionality debates.
```

### Paper 4/44 — `P-8AAAE21981`
- **paper_id:** `P-8AAAE21981`
- **Title:** Dyslexia debated, then and now: a historical perspective on the dyslexia debate
- **Authors:** Philip Kirby (2020) · **Venue:** Oxford Review of Education
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 112 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Shows that doubts about the term's usefulness have accompanied dyslexia since its nineteenth-century identification. Argues that the present debate should be read within that longer history.
```

### Paper 5/44 — `P-C76887A4F6`
- **paper_id:** `P-C76887A4F6`
- **Title:** Ordinary language use and the social construction of dyslexia
- **Authors:** Craig Collinson (2019) · **Venue:** Disability & Society
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Uses ordinary language philosophy and a thought experiment ('Dyscomputia') to reject dyslexia as a useful concept while affirming that dyslexics exist as a socially constructed, Othered group. Proposes 'Lexism', normative beliefs and practices of literacy, as the better explanatory notion.
```

### Paper 6/44 — `P-153ECCA1A6`
- **paper_id:** `P-153ECCA1A6`
- **Title:** Dyslexia: a categorical falsehood without validity or utility
- **Authors:** Simon Gibbs, Julian H. Elliott (2010) · **Venue:** Advances in learning and behavioral disabilities
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 12 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Contends that dyslexia is a socially constructed category lacking scientific basis. On this view it fails both as an explanation of reading failure and as a starting point for intervention.
```

### Paper 7/44 — `P-47BD480655`
- **paper_id:** `P-47BD480655`
- **Title:** Promoting Science in Specific Learning Disabilities: Three Kinds of Challenges
- **Authors:** Anastasiou, D. (2024) · **Venue:** International Journal for Research in Learning Disabilities
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Defends a scientific approach to specific learning disabilities. Identifies social constructionism and cognitive relativism among the external philosophical challenges facing the field, so it serves as a realist counterweight to constructionist critiques.
```

### Paper 8/44 — `P-96B43C68DE`
- **paper_id:** `P-96B43C68DE`
- **Title:** ‘I Am a Person Before My Label’: Exploring People's Perceptions of Different Discourses Associated With Dyslexia
- **Authors:** Stephen J. MacDonald, Amy Pearson, Monique Botha, Jennifer S. Leigh et al. (2026) · **Venue:** Dyslexia
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds that label preferences are shaped by experiences of stigma and misrecognition. Cautions against deficit-based and overly general terminology.
```

### Paper 9/44 — `P-F84C85B21F`
- **paper_id:** `P-F84C85B21F`
- **Title:** Dyslexia: A History
- **Authors:** Kirby, Philip, Snowling, Margaret J. (2022) · **Venue:** McGill-Queen's University Press
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Follows dyslexia from Victorian 'word-blindness' to its present global recognition, foregrounding scientists, teachers and campaigners. Uses that history to explain current disputes over the diagnosis and the place of literacy in society.
```

### Paper 10/44 — `P-7B30F513A2`
- **paper_id:** `P-7B30F513A2`
- **Title:** 'What's wrong with you, are you stupid?' Listening to the biographical narratives of adults with dyslexia in an age of 'inclusivity' and 'anti-discriminatory' practice
- **Authors:** Deacon, Lesley, Macdonald, Stephen J., Donaghue, Jacqueline (2022) · **Venue:** Disability & Society
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Analyses the accounts of 15 adults against inclusion and anti-discrimination policy. Reports continuing workplace discrimination despite a legal duty to make reasonable adjustments.
```

### Paper 11/44 — `P-73DDF3DE2F`
- **paper_id:** `P-73DDF3DE2F`
- **Title:** Clarifying the Social Roots of the Disproportionate Classification of Racial Minorities and Males with Learning Disabilities
- **Authors:** Dara Shifrer (2018) · **Venue:** Sociological Quarterly
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 63 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Investigates whether the over-classification of racial minorities and males with learning disabilities reflects inaccurate or inequitable labelling. Frames the category through educational stratification and the sociology of diagnosis.
```

### Paper 12/44 — `P-758EB091C0`
- **paper_id:** `P-758EB091C0`
- **Title:** Literacy, Advocacy and Agency: The Campaign for Political Recognition of Dyslexia in Britain (1962–1997)
- **Authors:** Philip Kirby (2019) · **Venue:** Social History of Medicine
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Charts the British campaign for recognition from 1962 and the organisations that established dyslexia in public life. Reflects on power and agency in how the history of dyslexia has been told.
```

### Paper 13/44 — `P-012CDF17F7`
- **paper_id:** `P-012CDF17F7`
- **Title:** Disproportionality and Learning Disabilities: Parsing Apart Race, Socioeconomic Status, and Language
- **Authors:** Dara Shifrer, Chandra L. Muller, Rebecca M. Callahan (2011) · **Venue:** Journal of Learning Disabilities
- **Relevance (Agent 2.5):** `core_primary` (74.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 328 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Finds that socioeconomic differences entirely account for African American and Hispanic disproportionality in identification. Males and language minorities remain more likely to be identified.
```

### Paper 14/44 — `P-AB3BA814A7`
- **paper_id:** `P-AB3BA814A7`
- **Title:** Masking the social in educational knowledge: The case of learning disability theory
- **Authors:** Carrier, J. G. (1983) · **Venue:** American Journal of Sociology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Examines how learning disability theory obscures social factors in educational knowledge. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 15/44 — `P-EE61767C5A`
- **paper_id:** `P-EE61767C5A`
- **Title:** The social construction of learning disabilities
- **Authors:** Dudley-Marling, C. (2004) · **Venue:** Journal of Learning Disabilities
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Presents a social constructionist account of learning disabilities. (Verified at citation level only; abstract not read during scouting.)
```

### Paper 16/44 — `P-5BCD9B1972`
- **paper_id:** `P-5BCD9B1972`
- **Title:** Naturalistic Approaches to Social Construction (Stanford Encyclopedia of Philosophy)
- **Authors:** Mallon, Ron (2008) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `background_conceptual` (62.0/100 — Foundational SEP philosophy of psychiatric nosology reference)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
1. What is Social Construction? 

While constructionist claims often take the passive form of a
declaration that “ Y is socially constructed,” it
is more useful to think of social constructionist claims as having the
form of a two-part relation:

 X socially constructs Y .

We can then think of different accounts of social construction as
differing in their accounts either of the relation itself, or of one
or both relata.

 1.1 What Constructs? 

While philosophers have carefully engaged various constructionist
claims over the last several decades, much of the attention has been
paid to various objects of construction (e.g., ideas? knowledge?
facts? human nature?). In contrast, comparatively little attention has
been paid to distinguishing different sorts of agents of construction.
Many of the agents in social constructionist claims can be neatly
divided into two groups: those that view the agents as primarily
 impersonal agents, and those that view the agents as
 personal agents (i.e., persons or groups).

Work in the first group emphasizes a causal role for impersonal causes
like conventions, cultures, institutions, or social structures in
producing some phenomenon. For example, the claim that what we
perceive is determined by our background theories emphasizes an
impersonal causal agent—culture—in determining some
phenomena. Perhaps the most influential version of this claim came in
Thomas Kuhn’s suggestion that, “what a man sees depends
both upon what he looks at and also upon what his previous
visual-conceptual experience has taught him to see” (1962/1970,
113), a suggestion with some foundation in “New Look”
psychology (e.g. Briner, Postman, and Rodrigues 1951). This view was
subsequently taken up by a range of other authors across disciplines.
For example, the historian Thomas Laqueur writes that, “powerful
prior notions of difference or sameness determine what one sees and
reports about the body” (1990,
 21). [ 1 ] 
 Provocative claims like Kuhn’s and Laqueur’s suggest that
perception is so dependent upon the background theories that the
observational data becomes compromised as an independent constraint on
empirical inquiry. Impersonal cultural accounts of construction are
also found in explanations of nonrepresentational phenomena, for
example, of sex-differentiated behavior. Here a core claim might admit
that there is sex difference, but claim that the cause of difference
is rooted in different conceptions of sex (and the practices caused by
those conceptions) rather than biological facts (see the entry on
 feminist perspectives on sex and gender ).

 

A second group of constructionist claims emphasizes personal 
social agents that construct through their choices. For example,
Andrew Pickering’s (1984) influential work Constructing
Quarks emphasizes the role of scientists’ judgments in a
variety of roles in scientific process including, e.g., theory
selection, experiment evaluation, assessments of research fecundity,
and so forth, and such an emphasis on apparently highly contingent
choices by researchers and scientific institutions is a mainstay of
the social studies of knowledge literature. In emphasizing personal
choices, some constructionist work (including some of
Pickering’s) seems primarily aimed at emphasizing the
contingency of the scientific theory that we come to accept (cf.
Hacking
 1999). [ 2 ] 
 Other constructionists—those we might call critical 
constructionists—emphasize personal choices not just to
establish the contingency of the acceptance of some representation as
to emphasize the role of an agent’s interests or power relations
in determining the content of an accepted representation. For example,
Charles Mills suggests that the borders of American racial categories
were determined in such a way as to “establish and maintain the
privileges of different groups. So, for example, the motivation for
using the one-drop rule to determine black racial membership is to
maintain the subordination of the products of
‘miscegenation’” (1998, 48). And a range of
constructionist research, especially research on human classifications
like “race” and “gender,” documents shifts in
human classification in re
```

### Paper 17/44 — `P-B1E390C7CD`
- **paper_id:** `P-B1E390C7CD`
- **Title:** A Systematic Review of the Consequences of Stigma and Stereotype Threat for Individuals With Specific Learning Disabilities
- **Authors:** Stephanie L. Haft, Caroline G. Richter, Fumiko Hoeft (2022) · **Venue:** Journal of Learning Disabilities
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `sociology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 140 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Exposure to stigma and stereotype threat is detrimental for numerous marginalized groups. Research has demonstrated that individuals with specific learning disabilities (SLDs) are vulnerable to stigmatization. The purpose of this systematic review was to summarize the studies investigating associations between SLD-related stigma and stereotype threat and psychological and academic outcomes in individuals with SLDs, as well as examine the overall effect size of these associations across studies. A total of 16 studies met inclusion criteria—12 studies (52 effect sizes) examined SLD stigma with psychological adjustment or academic outcomes, and six studies (eight effect sizes) examined SLD stereotype threat. Greater SLD stigma scores had a medium-sized and significant correlation with less self-esteem across nine effect sizes (r = −.39, p = .002). Other outcomes were not powered enough for meta-analyses, although studies generally showed that greater SLD stigma and stereotype threat was related to less optimal psychological adjustment. These results suggest that these negative experiences should be a target of intervention and support efforts for individuals with SLDs. The associations between SLD stigma and stereotype threat and academic performance outcomes were comparatively more heterogeneous and less robust. These findings highlight the need for more research on SLD-related stigma and stereotype threat.

STIGMA AND SPECIFIC LEARNING DISABILITIES:
Stigma refers to the devaluation of an attribute based on negative attitudes, stereotypes, or beliefs (Crocker & Major, 1989). The stigmatized characteristic may be visible or invisible and is typically linked to membership in a particular social group. One key element of stigma is separation, or a marker of an individual as “different” (Link & Phelan, 2001). According to Labeling Theory, assigning individuals with a certain label influences others’ perceptions and legitimizes differential treatment based on that label (Mehan et al., 1986). For individuals with SLDs, the SLD diagnosis can function as such a label. In particular, the use of the term “disorder” or “disability” when referring to individuals with SLDs can imply some level of inherent weakness (Fleming & Wated, 2016). In addition, students with SLDs may be physically separated from classmates during the school day for special education or tutoring instruction, demarcating them as different. Research has shown that the SLD label can stigmatize individuals—for example, leading teachers and parents to have lower educational expectations of individuals with LDs in comparison to their similarly achieving peers (Shifrer, 2013). Peers without SLDs may also stigmatize their classmates with SLDs, leading to bullying and peer victimization within the classroom (Baumeister et al., 2008).Over time, individuals with SLDs may become alert to negative societal attitudes regarding SLDs and may expect to be treated differently because of that stigma—a phenomenon termed stigma consciousness (Pinel, 1999). Despite holding similar identities, members of stigmatized groups may vary in their stigma consciousness (Link & Phelan, 2001). Recently, a stigma consciousness measure was developed and validated specifically for youth with SLDs (Stigma Consciousness Questionnaire—Learning Disabilities; Daley & Rappolt-Schlichtmann, 2018). Within this measure, stigma consciousness among youth with SLDs consists of items such as worry over judgment because of the SLD, belief of differential treatment based on the SLD, and expectations that others think there is something “wrong” with them because of the SLD. Thus, stigma consciousness encompasses an individual’s perception of societal views of their identity, and self-stigma refers to the extent to which individuals internalize those stigmatized views (Pryor et al., 2004). Research shows that individuals with SLDs are susceptible to self-stigma and may use stigmatizing terms to describe themselves such as “stupid” or “not intelligent” (Evans, 2014; May & Stone, 2010). In summary, in a context of societal stigma, individuals with SLDs may be hyperaware of the stigma of the SLD label, and may
```

### Paper 18/44 — `P-12E396712A`
- **paper_id:** `P-12E396712A`
- **Title:** Generalist Genes and Learning Disabilities.
- **Authors:** Robert J. Plomin, Yulia V. Kovas (2005) · **Venue:** Psychological Bulletin
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 604 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The authors reviewed recent quantitative genetic research on learning disabilities that led to the conclusion that genetic diagnoses differ from traditional diagnoses in that the effects of relevant genes are largely general rather than specific. This research suggests that most genes associated with common learning disabilities--language impairment, reading disability, and mathematics disability--are generalists in 3 ways. First, genes that affect common learning disabilities are largely the same genes responsible for normal variation in learning abilities. Second, genes that affect any aspect of a learning disability affect other aspects of the disability. Third, genes that affect one learning disability are also likely to affect other learning disabilities. These quantitative genetic findings have far-reaching implications for molecular genetics and neuroscience as well as psychology.
```

### Paper 19/44 — `P-6FA4481860`
- **paper_id:** `P-6FA4481860`
- **Title:** Social Skill Deficits and Learning Disabilities: A Meta-Analysis
- **Authors:** Kenneth A. Kavale, Steven R. Forness (1996) · **Venue:** Journal of Learning Disabilities
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 884 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Over the past 15 years, increased attention has been directed at social skills and their relationship to learning disabilities. Using the methods of meta-analysis, this investigation explores the nature of social skill deficits among students with learning disabilities. Across 152 studies, quantitative synthesis shows that, on average, about 75% of students with learning disabilities manifest social skill deficits that distinguish them from comparison samples. Approximately the same level of group differentiation is found across different raters (teachers, peers, self) and across most dimensions of social competence. Although social skill deficits appear to be an integral part of the learning disability experience, a number of questions about the relationship between learning disability and social skill deficits remain unanswered. Until these questions are answered, social skill deficits are best viewed as one among many elements of the learning disability constellation, and no significant definitional changes related to social skill deficits appear warranted.
```

### Paper 20/44 — `P-42BB3BACE1`
- **paper_id:** `P-42BB3BACE1`
- **Title:** The Challenges of Providing Culturally Competent Care Within a Disability Focused Team: A Phenomenological Exploration of Staff Experiences
- **Authors:** Kuljit Heer, John Rose, Michael Larkin (2016) · **Venue:** Journal of transcultural nursing : official journal of the Transcultural Nursing Society
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
PURPOSE: The study explored how service providers address the challenges of providing culturally competent care within disability services in the United Kingdom. DESIGN/METHOD: Focus groups and interpretative phenomenological analysis were used to explore the experiences of 20 service providers from a range of professions, working with South Asian families. RESULTS/FINDINGS: Two superordinate themes emerged. The first concentrated on difficulties with language and communication and the challenges posed by the use of interpreters. The second included five subthemes that broadly described a five-stage process of dealing with barriers and engagement to service delivery, followed by reflections on the effort made to provide culturally competent care in the face of limited resources and training. DISCUSSION/CONCLUSION: The study makes recommendations for cultural competency within health and social care services.
```

### Paper 21/44 — `P-58C73A4460`
- **paper_id:** `P-58C73A4460`
- **Title:** Understanding, educating, and supporting children with specific learning disabilities: 50 years of science and practice.
- **Authors:** Elena L. Grigorenko, Donald L. Compton, Lynn S. Fuchs, Richard K. Wagner et al. (2020) · **Venue:** American Psychologist
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `historical` | **Citations:** 641 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Specific learning disabilities (SLD) are highly relevant to the science and practice of psychology, both historically and currently, exemplifying the integration of interdisciplinary approaches to human conditions. They can be manifested as primary conditions—as difficulties in acquiring specific academic skills—or as secondary conditions, comorbid to other developmental disorders such as Attention Deficit Hyperactivity Disorder. In this synthesis of historical and contemporary trends in research and practice, we mark the 50th anniversary of the recognition of SLD as a disability in the US. Specifically, we address the manifestations, occurrence, identification, comorbidity, etiology, and treatment of SLD, emphasizing the integration of information from the interdisciplinary fields of psychology, education, psychiatry, genetics, and cognitive neuroscience. SLD, exemplified here by Specific Word Reading, Reading Comprehension, Mathematics, and Written Expression Disabilities, represent spectrum disorders each occurring in approximately 5–15% of the school-aged population. In addition to risk for academic deficiencies and related functional social, emotional, and behavioral difficulties, those with SLD often have poorer long-term social and vocational outcomes. Given the high rate of occurrence of SLD and their lifelong negative impact on functioning if not treated, it is important to establish and maintain effective prevention, surveillance, and treatment systems involving professionals from various disciplines trained to minimize the risk and maximize the protective factors for SLD.

THREE HISTORICAL STRANDS OF INQUIRY THAT SHAPED THE CURRENT FIELD OF SLD:
Three strands of phenomenological inquiry culminated in the 1968 definition and have continued to shape current terminology and conventions in the field of SLD (Figure 2). The first, a medical strand, originated in 1676, when Johannes Schmidt described an adult who had lost his ability to read (but with preserved ability to write and spell) because of a stroke. Interest in this strand reemerged in the 1870s with the publication of a string of adult cases who had lived through a stroke or traumatic brain injury. Subsequent cases involved children who were unable to learn to read despite success in mathematics and an absence of brain injury, which was termed “word blindness” (W. P. Morgan, 1896). These case studies laid the foundation for targeted investigations into the presentation of specific unexpected difficulties related to reading printed words despite typical intelligence, motivation, and opportunity to learn.The second strand is directly related to the formalization of the American Psychiatric Association’s Diagnostic and Statistical Manual (DSM). Rooted in the work of biologically oriented physicians, the 1952 first edition (DSM-I) referenced a category of chronic brain syndromes of unknown cause that focused largely on behavioral presentations we now recognize as hyperkinesis and Attention Deficit Hyperactivity Disorder (ADHD). The 1968 DSM-II defined “mild brain damage” in children as a chronic brain syndrome manifested by hyperactive and impulsive behavior with reference to a new category, “hyperkinetic reaction of childhood” if the origin is not considered “organic.” As these categories evolved, they expanded to encompass the academic difficulties experienced by many of these children.After almost 30 years of research into this general category of “minimal brain dysfunction,” representing “... children of near average, average, or above average general intelligence with certain learning or behavioral disabilities ... associated with deviations of function of the central nervous system.” (Clements, 1966, pp. 9–10), the field acknowledged the heterogeneity of these children and the failure of general “one size fits all” interventions. As a result, the 1980 DSM-III formally separated academic skill disorders from ADHD. The 1994 DSM-IV differentiated reading, mathematics, and written expression SLD. The DSM-5 reversed that, merging these categories into one overarching category of SLD (nosologically distinct from although comorbid with ADHD), keeping th
```

### Paper 22/44 — `P-7C40EB746B`
- **paper_id:** `P-7C40EB746B`
- **Title:** Simulation-Based Learning in Higher Education: A Meta-Analysis
- **Authors:** Olga Chernikova, Nicole Heitzmann, Matthias J. Stadler, Doris Holzberger et al. (2020) · **Venue:** Review of Educational Research
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 1739 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Simulation-based learning offers a wide range of opportunities to practice complex skills in higher education and to implement different types of scaffolding to facilitate effective learning. This meta-analysis includes 145 empirical studies and investigates the effectiveness of different scaffolding types and technology in simulation-based learning environments to facilitate complex skills. The simulations had a large positive overall effect: g = 0.85, SE = 0.08; CIs [0.69, 1.02]. Technology use and scaffolding had positive effects on learning. Learners with high prior knowledge benefited more from reflection phases; learners with low prior knowledge learned better when supported by examples. Findings were robust across different higher education domains (e.g., medical and teacher education, management). We conclude that (1) simulations are among the most effective means to facilitate learning of complex skills across domains and (2) different scaffolding types can facilitate simulation-based learning during different phases of the development of knowledge and skills.
```

### Paper 23/44 — `P-7E12444382`
- **paper_id:** `P-7E12444382`
- **Title:** Types of Specific Learning Disability
- **Authors:** Vinutha U. Muktamath, Priya R. Hegde, Samreen Chand (2022) · **Venue:** IntechOpen eBooks
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `historical` | **Citations:** 63 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The chapter “Specific Learning Disability and its Types” is an effort to educate the readers, specially the educators about a developmental disorder that begins by school age, although it may not be recognized until later. It involves on-going problems learning key academic skills, including reading, writing, and math. The chapter makes an attempt to bring about understanding of SLD, brief historical perspective and its classification. The chapter elaborately discusses the seven types of specific learning disability according to Learning Disabilities Association of America. The chapter centers around seven learning disabilities namely, dyslexia, dysgraphia, dyscalculia, auditory processing disorder, language processing disorder, non-verbal learning disabilities, visual perceptual deficit; their causes and symptoms to give a holistic understanding about the disability for the teachers and parents to understand the individual differences.
```

### Paper 24/44 — `P-8E1BC408CE`
- **paper_id:** `P-8E1BC408CE`
- **Title:** Disorder of written expression and dysgraphia: definition, diagnosis, and management
- **Authors:** Peter Jinwu Chung, Dilip R. Patel, Iman Nizami (2020) · **Venue:** Translational Pediatrics
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 298 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Writing is a complex task that is vital to learning and is usually acquired in the early years of life. ‘Dysgraphia’ and ‘specific learning disorder in written expression’ are terms used to describe those individuals who, despite exposure to adequate instruction, demonstrate writing ability discordant with their cognitive level and age. Dysgraphia can present with different symptoms at different ages. Different theories have been proposed regarding the mechanisms of dysgraphia. Dysgraphia is poorly understood and is often undiagnosed. It has a high rate of co-morbidity with other learning and psychiatric disorders. The diagnosis and treatment of dysgraphia and specific learning disorders typically centers around the educational system; however, the pediatrician can play an important role in surveillance and evaluation of co-morbidity as well as provision of guidance and support.

INTRODUCTION: DEFINITIONS AND DISAGREEMENT:
At its broadest definition, dysgraphia is a disorder of writing ability at any stage, including problems with letter formation/legibility, letter spacing, spelling, fine motor coordination, rate of writing, grammar, and composition. Acquired dysgraphia occurs when existing brain pathways are disrupted by an event (e.g., brain injury, neurologic disease, or degenerative conditions), resulting in the loss of previously acquired skills. In contrast, this review will concentrate on developmental dysgraphia, i.e., the difficulty in acquiring writing skills despite sufficient learning opportunity and cognitive potential. This article will use the terms dysgraphia and specific learning disorder with impairment of written expression in their broadest terms, to encompass any difficulty an individual may have in written communication.Much controversy exists regarding the precise definition of and deficits seen in dysgraphia, depending on the theoretical mechanisms attributed to the disorder (1). Historically, dysgraphia was most often defined as an impairment in the production of written text, usually due to a lack of muscle coordination. Specific testing in affected children highlighted minor differences in performance of fine motor tasks (e.g., repeated finger tapping) or abnormal measures of hand strength and endurance (2). These deficits stemmed from hindrance in fine motor coordination, visual perception, and proprioception and manifested an illegible or slowly formed written product. Oral spelling was usually preserved. This conceptualization of dysgraphia has been categorized as “motor” or “peripheral” dysgraphia (3).Secondly, Deuel (4) proposed a second subtype of dysgraphia termed “spatial dysgraphia”. The primary impairment in this sub-type of dysgraphia was thought to be related to problems of spatial perception, which impaired spacing of letters and greatly impacted drawing ability. In such cases, oral spelling and finger tapping were preserved but drawing, spontaneous writing, and copying text were impaired.However, others have placed much more focus on the language processing deficits related to written expression, with less emphasis on any motor issues. Qualifying terms for this type of dysgraphia include “dysorthography”, “linguistic dysgraphia”, or “dyslexic dysgraphia” (5). The primary mechanism of this dysgraphia is related to inefficiency of the “graphomotor loop”, in which the phonologic memory (regarding sounds associated to phonemes) communicates with the orthographic memory (regarding written letters). Impaired verbal executive functioning, including storage and working memory, have also been related to this disorder (5). Oral spelling, drawing, copying, and finger tapping are usually preserved in this type of dysgraphia. In contrast but related to dysgraphia, dyslexia is theorized to result from two-way dysfunction of the “phonologic loop”, which is the communication between orthographic and phonologic processes.The Diagnostic and Statistical Manual of Mental Disorders 5th edition (DSM-5) (6) includes dysgraphia under the specific learning disorder category, but does not define it as a separate disorder. According to the criteria, a set of symptoms (Table 1) should be persistent
```

### Paper 25/44 — `P-550F506EC2`
- **paper_id:** `P-550F506EC2`
- **Title:** Dyslexia
- **Authors:** Sally E. Shaywitz (1998) · **Venue:** New England Journal of Medicine
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 1026 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Developmental dyslexia is characterized by an unexpected difficulty in reading in children and adults who otherwise possess the intelligence, motivation, and schooling considered necessary for accurate and fluent reading. Dyslexia (or specific reading disability) is the most common and most carefully studied of the learning disabilities, affecting 80 percent of all those identified as learning-disabled.1 Although the diagnosis and implications of dyslexia were once quite uncertain, recent advances in our knowledge of its epidemiology, neurobiology, and genetics, as well as of the cognitive influences on this disorder, now allow physicians to approach dyslexia within the framework of a traditional medical . . .
```

### Paper 26/44 — `P-4FAEACB043`
- **paper_id:** `P-4FAEACB043`
- **Title:** In search of care strategies for distressed people with communication difficulties and a learning disability in palliative care settings: the lived experiences of registered learning disability nurses and palliative care professionals
- **Authors:** Sally K Arrey, Marilynne N Kirshbaum, Vincent Finn (2019) · **Venue:** Journal of research in nursing : JRN
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `philosophy_epistemology` | **Design Hint:** `qualitative` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
AIMS: The aim of this study was to gain an in-depth phenomenological understanding of the care strategies used by registered learning disability nurses (RNLDs) and palliative care professionals (PCPs) to identify and respond to the distress of people with communication difficulties and a learning disability (PCDLD) in palliative care settings. The objective was to critically explore the lived experiences of RNLDs and PCPs who care for distressed PCDLD in palliative care settings. METHODS: A single-phase hermeneutic phenomenological study following Van Manen provided the framework for the synthesis and structuring of the hermeneutic phenomenological text. Participants were drawn from learning disability nursing homes, community learning disabilities teams and hospices. Purposive sampling was used, and 13 participants comprising eight RNLDs and five PCPs were interviewed. Data were collected by semi-structured, audio-recorded interviews, field notes and a demographic questionnaire. Hermeneutic data analysis was used. Ethical approval was gained from the University Research Ethics Panel and from individual research locations. RESULTS: The primary strategies used by the participants to identify and respond to the distress of PCDLD were encapsulated by seven main themes: knowing by building relationships; positivity in successful caring outcomes; humane care; moral duty of care; time to care; comfortable care environment; and future perspectives. CONCLUSIONS: Effective care strategies based on the above-mentioned findings can reduce the dilemma professionals encounter in addressing the distress of PCDLD and enhance their confidence to care.
```

### Paper 27/44 — `P-FCABD43310`
- **paper_id:** `P-FCABD43310`
- **Title:** Prevalence of Developmental Dyslexia in Primary School Children: A Systematic Review and Meta-Analysis
- **Authors:** Liping Yang, Chunbo Li, Xiumei Li, Manman Zhai et al. (2022) · **Venue:** Brain Sciences
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 344 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Developmental dyslexia (DD) is a specific learning disorder concerning reading acquisition that may has a lifelong negative impact on individuals. A reliable estimate of the prevalence of DD serves as the basis for diagnosis, intervention, and evidence-based health resource allocation and policy-making. Hence, the present meta-analysis aims to generate a reliable prevalence estimate of DD worldwide in primary school children and explore the potential variables related to that prevalence. METHODS: Studies from the 1950s to June 2021 were collated using a combination of search terms related to DD and prevalence. Study quality was assessed using the STROBE guidelines according to the study design, with study heterogeneity assessed using the I2 statistic, and random-effects meta-analyses were conducted. Variations in the prevalence of DD in different subgroups were assessed via subgroup meta-analysis and meta-regression. RESULTS: The pooled prevalence of DD was 7.10% (95% CI: 6.27-7.97%). The prevalence in boys was significantly higher than that in girls (boys: 9.22%, 95%CI, 8.07-10.44%; girls: 4.66%, 95% CI, 3.84-5.54%; p < 0.001), but no significant difference was found in the prevalence across different writing systems (alphabetic scripts: 7.26%, 95%CI, 5.94-8.71%; logographic scripts: 6.97%, 95%CI, 5.86-8.16%; p > 0.05) or across different orthographic depths (shallow: 7.13%, 95% CI, 5.23-9.30%; deep: 7.55%, 95% CI, 4.66-11.04%; p > 0.05). It is worth noting that most articles had small sample sizes with diverse operational definitions, making comparisons challenging. CONCLUSIONS: This study provides an estimation of worldwide DD prevalence in primary school children. The prevalence was higher in boys than in girls but was not significantly different across different writing systems.
```

### Paper 28/44 — `P-582D1D27E8`
- **paper_id:** `P-582D1D27E8`
- **Title:** Dysgraphia disorder forecasting and classification technique using intelligent deep learning approaches
- **Authors:** Ammaiappan Sandhya Devi, G. Kavya (2022) · **Venue:** Progress in Neuro-Psychopharmacology and Biological Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `psychopharmacology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 90 | **Text Depth:** `metadata_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Dysgraphia disorder forecasting and classification technique using intelligent deep learning approaches
```

### Paper 29/44 — `P-BA48F36D04`
- **paper_id:** `P-BA48F36D04`
- **Title:** Crime and victimization among people with intellectual disability with and without comorbid mental illness
- **Authors:** Stuart D M Thomas, Margaret Nixon, James R P Ogloff, Michael Daffern (2019) · **Venue:** Journal of applied research in intellectual disabilities : JARID
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with intellectual disability)
- **Discipline Hint:** `public_health` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Accumulating evidence internationally points to an increased risk of crime perpetration and victimization among people with an intellectual disability (ID). This study aimed to examine the impact that comorbid mental illness had on the association between intellectual disability, crime perpetration and criminal victimization. METHOD: A case linkage methodology involving 2,220 individuals with an intellectual disability from an Australian State. RESULTS: One in four (27%) had contacts with public mental health services; 8.2% had a comorbid mental illness. This "dual disability" group was between 2.97 and 3.22 times more likely than those with intellectual disability alone to have a history of criminal charges, and between 2.76 and 2.97 times more likely to have been a victim of crime. CONCLUSIONS: The extent of criminality and victimization found among people with dual disability indicates a potentially multiply stigmatized group for whom the need for a coordinated cross-agency service response remains paramount.
```

### Paper 30/44 — `P-DF316286B7`
- **paper_id:** `P-DF316286B7`
- **Title:** Outcomes for Students with Learning Disabilities in Inclusive and Pullout Programs
- **Authors:** Patricia Jordan Rea, Virginia Laycock McLaughlin, Chriss Walther-Thomas (2002) · **Venue:** Exceptional Children
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `sociology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 618 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study investigated the relationship between placement in inclusive and pullout special education programs and academic and behavior outcomes for students with learning disabilities (LD). Demographic data such as age, gender, ethnicity, socioeconomic status, and IQ established comparabililty of two groups. Qualitative and quantitative methods described two schools and their special education models, one inclusive and the other pullout. Individualized Education Plan (IEP) goals and objectives, classroom accommodations, and teacher collaboration were examined to provide functional definitions. Results indicated that the two programs differed significantly. Further, students served in inclusive classrooms earned higher grades, achieved higher or comparable scores on standardized tests, committed no more behavioral infractions, and attended more days of school than students served in the pullout program.
```

### Paper 31/44 — `P-EBD43F35EC`
- **paper_id:** `P-EBD43F35EC`
- **Title:** Learning disability care staff's emotional reactions to aggressive challenging behaviours: development of a measurement tool
- **Authors:** G Mitchell, R P Hastings (1998) · **Venue:** The British journal of clinical psychology
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `clinical_psychology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 31 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVES: To describe the development of a rating scale measure of caregivers' emotional reactions to aggressive challenging behaviour, and to report preliminary psychometric data for the scale. DESIGN: Using previous research on staff working with people with learning disabilities, a range of likely emotional reactions to challenging behaviours were selected for possible inclusion in a rating scale measure. METHODS: A total of 83 care staff from 23 community residences for people with learning disabilities rated their recent emotional reactions to aggressive challenging behaviour using 18 emotion items. A further sample of 18 care staff participated in a test-retest study after the initial stages of scale development. RESULTS: A rating scale was developed on the basis of a factor analysis and further item analysis. The measure has two subscales: feelings of depression/anger (10 items), and feelings of fear/anxiety (5 items). The subscales have a high internal consistency, good test-retest reliability and are relatively unaffected by social desirability biases. CONCLUSIONS: The emotional reactions to aggressive challenging behaviour scale has excellent face and construct validity, and other preliminary psychometric data are promising. The scale has a number of potential research and clinical applications.
```

### Paper 32/44 — `P-C87D04E6B5`
- **paper_id:** `P-C87D04E6B5`
- **Title:** Mathematics Instruction for Students With Learning Disabilities: A Meta-Analysis of Instructional Components
- **Authors:** Russell M. Gersten, David J. Chard, Madhavi Jayanthi, Scott K. Baker et al. (2009) · **Venue:** Review of Educational Research
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 1001 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The purpose of this meta-analysis was to synthesize findings from 42 interventions (randomized control trials and quasi-experimental studies) on instructional approaches that enhance the mathematics proficiency of students with learning disabilities. We examined the impact of four categories of instructional components: (a) approaches to instruction and/or curriculum design, (b) formative assessment data and feedback to teachers on students' mathematics performance, (c) formative data and feedback to students with LD on their performance, and (d) peer-assisted mathematics instruction. All instructional components except for student feedback with goal-setting and peer-assisted learning within a class resulted in significant mean effects ranging from 0.21 to 1.56. We also examined the effectiveness of these components conditionally, using hierarchical multiple regressions. Two instructional components provided practically and statistically important increases in effect size–teaching students to use heuristics and explicit instruction. Limitations of the study, suggestions for future research, and applications for improvement of current practice are discussed.
```

### Paper 33/44 — `P-F29BC803D5`
- **paper_id:** `P-F29BC803D5`
- **Title:** The phenomenology of depressive illness in people with a learning disability and autism
- **Authors:** D W Perry, G M Marston, S A Hinder, A C Munden et al. (2001) · **Venue:** Autism : the international journal of research and practice
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Secondary manifestation / interaction inside autism)
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 27 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
People with autism may develop new behaviours in adolescence or early adult life, in addition to those associated with the primary disorder. Some of these behaviours have been postulated to be symptoms of depressive disorder. This article notes the methodological problems of investigating depression in people with autism. The authors also attempt to clarify the symptoms that may be significant in diagnosing depression in this group, by using treatment response methods.
```

### Paper 34/44 — `P-372A2EBB83`
- **paper_id:** `P-372A2EBB83`
- **Title:** The importance of working memory in children with Dyscalculia and Ageometria
- **Authors:** Viktoriya Galitskaya, Athanasios S. Drigas (2021) · **Venue:** Scientific Electronic Archives
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 300 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This article is a literature review about Dyscalculia and Ageometria which are part of specific learning disabilities (LD) in Mathematics. Initially, some possible causes of LD are presented. Types of dyscalculia are then listed and the article goes on focusing on Working Memory (WM) and Mathematical Anxiety which play an important role in students’ performance in Mathematics.
```

### Paper 35/44 — `P-A38231CA4D`
- **paper_id:** `P-A38231CA4D`
- **Title:** The Neurobiology of Learning and Memory
- **Authors:** Richard Frederick Thompson (1986) · **Venue:** Science
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 1094 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Study of the neurobiology of learning and memory is in a most exciting phase. Behavioral studies in animals are characterizing the categories and properties of learning and memory; essential memory trace circuits in the brain are being defined and localized in mammalian models; work on human memory and the brain is identifying neuronal systems involved in memory; the neuronal, neurochemical, molecular, and biophysical substrates of memory are beginning to be understood in both invertebrate and vertebrate systems; and theoretical and mathematical analysis of basic associative learning and of neuronal networks in proceeding apace. Likely applications of this new understanding of the neural bases of learning and memory range from education to the treatment of learning disabilities to the design of new artificial intelligence systems.
```

### Paper 36/44 — `P-57A549598D`
- **paper_id:** `P-57A549598D`
- **Title:** Impaired Acuity of the Approximate Number System Underlies Mathematical Learning Disability (Dyscalculia)
- **Authors:** Michèle M. M. Mazzocco, Lisa Feigenson, Justin Halberda (2011) · **Venue:** Child Development
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 712 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Many children have significant mathematical learning disabilities (MLD, or dyscalculia) despite adequate schooling. We hypothesize that MLD partly results from a deficiency in the Approximate Number System (ANS) that supports nonverbal numerical representations across species and throughout development. Here we show that ninth grade students with MLD have significantly poorer ANS precision than students in all other mathematics achievement groups (low-, typically-, and high-achieving), as measured by psychophysical assessments of ANS acuity (w) and of the mappings between ANS representations and number words (cv). This relationship persists even when controlling for domain-general abilities. Furthermore, this ANS precision does not differentiate low- from typically-achieving students, suggesting an ANS deficit that is specific to MLD.

METHOD:
ParticipantsParticipants were drawn from a prospective longitudinal study of mathematics achievement (Mazzocco & Myers, 2003). The initial sample was recruited from the Baltimore County Public School district, excluding those schools whose high rates of student mobility or eligibility for free and reduced price meal programs implicated high poverty conditions. During the first year of the longitudinal study, all kindergartners attending one of seven participating schools were invited to participate. A total of 57% enrolled (n=249; 120 boys), and 161 participated through Grade 8.At Grade 9, when participants were 14 to 15 years old, we evaluated a subset of this group representative of a wide range of mathematics achievement levels, to obtain ANS behavioral data for the present study. Four children were excluded for inconsistent performance on the w (n=3) or cv (n=1) measures. For these, either the model implementing Levenberg-Marquardt least squares fit failed to settle on a value for w within the allotted 50 iterations, or the standard deviation of responses on the cv assessment was > 3 SDs above the mean. Five additional children were excluded for having inconsistent mathematics achievement scores over time. Mathematics achievement scores were considered consistent if a child's scores fell within one of the ranges specified below during at least half of the years during which such scores were obtained, and fell within the 95th percentile confidence interval for that range during all years. Ten children (five boys) met criteria for MLD because their mathematics achievement scores were in the bottom 10th percentile; nine children (five boys) met criteria for low mathematics achievement (LA) by scoring in the 11th to 25th percentile; 37 children (20 boys) with typical mathematics achievement (TA) scored in the 25th to 95th percentiles, and 15 children (eight boys) with high achievement (HA) scored > 95th percentile. The 95th percentile was selected because it is a commonly used criterion for school placement in gifted and talented programs, and has been used in earlier studies of high achieving students (e.g., Hoard, Geary, Byrd-Craven, & Nugent, 2008). The final sample of 71 children (Mage = 14 years, 10 months; age range: 14 years 2 months to 15 years 11 months) included European American (n=62), Black (n=6), Hispanic (n=2) and Asian (n=1) children.ProcedureDuring all years of the longitudinal study, participants were tested individually during a one- to three-session assessment. The administered tests varied across years, but always included a combination of mathematics and domain-general assessments. Here we describe the assessments that were included in the present study and the rationale for their inclusion.MeasuresAssessing the acuity of the Approximate Number SystemTwo ANS-related tests were administered during only the tenth year of the study. First, Weber fraction (w) was measured with a Number Discrimination task similar to tasks used with animals and pre-verbal infants (Feigenson et al., 2004). Participants saw spatially intermixed arrays of blue and yellow dots on a computer screen for 200 ms, too quickly for verbal counting to occur (Kaufman, Lord, Reese, & Volkmann, 1949), and indicated which array was more numerous by pressing a color-coded key (Figure 2). Bo
```

### Paper 37/44 — `P-F999483550`
- **paper_id:** `P-F999483550`
- **Title:** Microarray based comparative genomic hybridisation (array-CGH) detects submicroscopic chromosomal deletions and duplications in patients with learning disability/mental retardation and dysmorphic features
- **Authors:** Charles J Shaw-Smith, Richard Redon, Lisa Rickman, Marlène Rio et al. (2004) · **Venue:** Journal of Medical Genetics
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `genetics` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 594 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The underlying causes of learning disability and dysmorphic features in many patients remain unidentified despite extensive investigation. Routine karyotype analysis is not sensitive enough to detect subtle chromosome rearrangements (less than 5 Mb). The presence of subtle DNA copy number changes was investigated by array-CGH in 50 patients with learning disability and dysmorphism, employing a DNA microarray constructed from large insert clones spaced at approximately 1 Mb intervals across the genome. Twelve copy number abnormalities were identified in 12 patients (24% of the total): seven deletions (six apparently de novo and one inherited from a phenotypically normal parent) and five duplications (one de novo and four inherited from phenotypically normal parents). Altered segments ranged in size from those involving a single clone to regions as large as 14 Mb. No recurrent deletion or duplication was identified within this cohort of patients. On the basis of these results, we anticipate that array-CGH will become a routine method of genome-wide screening for imbalanced rearrangements in children with learning disability.
```

### Paper 38/44 — `P-DC14132EC7`
- **paper_id:** `P-DC14132EC7`
- **Title:** Specific Learning Disorder: Prevalence and Gender Differences
- **Authors:** Kristina Moll, Sarah Kunze, Nina Neuhoff, Jennifer Bruder et al. (2014) · **Venue:** PLoS ONE
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 555 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Comprehensive models of learning disorders have to consider both isolated learning disorders that affect one learning domain only, as well as comorbidity between learning disorders. However, empirical evidence on comorbidity rates including all three learning disorders as defined by DSM-5 (deficits in reading, writing, and mathematics) is scarce. The current study assessed prevalence rates and gender ratios for isolated as well as comorbid learning disorders in a representative sample of 1633 German speaking children in 3rd and 4th Grade. Prevalence rates were analysed for isolated as well as combined learning disorders and for different deficit criteria, including a criterion for normal performance. Comorbid learning disorders occurred as frequently as isolated learning disorders, even when stricter cutoff criteria were applied. The relative proportion of isolated and combined disorders did not change when including a criterion for normal performance. Reading and spelling deficits differed with respect to their association with arithmetic problems: Deficits in arithmetic co-occurred more often with deficits in spelling than with deficits in reading. In addition, comorbidity rates for arithmetic and reading decreased when applying stricter deficit criteria, but stayed high for arithmetic and spelling irrespective of the chosen deficit criterion. These findings suggest that the processes underlying the relationship between arithmetic and reading might differ from those underlying the relationship between arithmetic and spelling. With respect to gender ratios, more boys than girls showed spelling deficits, while more girls were impaired in arithmetic. No gender differences were observed for isolated reading problems and for the combination of all three learning disorders. Implications of these findings for assessment and intervention of learning disorders are discussed.
```

### Paper 39/44 — `P-01517CD437`
- **paper_id:** `P-01517CD437`
- **Title:** Opportunity in Crisis: The Role of Universal Design for Learning in Educational Redesign
- **Authors:** James D. Basham, José Blackorby, Matthew T. Marino (2020) · **Venue:** Learning disabilities
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `sociology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 175 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The COVID-19 pandemic initiated an unprecedented shift in special education practice from brick-and-mortar instruction to online learning. This manuscript explores factors related to the shift and argues the COVID-19 disruption creates an opportunity for systemic educational reform. The Universal Design for Learning framework is presented as a means to proactively anticipate learner variability while redesigning an education system to meet the diverse needs of students with learning disabilities. Issues surrounding FAPE in online instruction, digital inequity, and socioeconomic status are addressed. The article concludes with an example of how an online course, developed using the framework and supported with multiple technologies, can benefit students with learning disabilities.
```

### Paper 40/44 — `P-53B18EDA06`
- **paper_id:** `P-53B18EDA06`
- **Title:** Impact of Executive Function Deficits and Attention-Deficit/Hyperactivity Disorder (ADHD) on Academic Outcomes in Children.
- **Authors:** Joseph Biederman, Michael Carl Monuteaux, Alysa E. Doyle, Larry J. Seidman et al. (2004) · **Venue:** Journal of Consulting and Clinical Psychology
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (attention-deficit/hyperactivity disorder) with secondary mention)
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 1209 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The association between executive function deficits (EFDs) and functional outcomes were examined among children and adolescents with attention-deficit/hyperactivity disorder (ADHD). Participants were children and adolescents with (n = 259) and without (n = 222) ADHD, as ascertained from pediatric and psychiatric clinics. The authors defined EFD as at least 2 executive function measures impaired. Significantly more children and adolescents with ADHD had EFDs than did control participants. ADHD with EFDs was associated with an increased risk for grade retention and a decrease in academic achievement relative to (a) ADHD alone, (b) controlled socioeconomic status, (c) learning disabilities, and (d) IQ. No differences were noted in social functioning or psychiatric comorbidity. Children and adolescents with ADHD and EFDs were found to be at high risk for significant impairments in academic functioning. These results support screening children with ADHD for EFDs to prevent academic failure.
```

### Paper 41/44 — `P-B84EC22EA0`
- **paper_id:** `P-B84EC22EA0`
- **Title:** Research Review: Language and specific learning disorders in children and their co‐occurrence with internalizing and externalizing problems: a systematic review and meta‐analysis
- **Authors:** Enrica Donolato, Ramona Cardillo, Irene Cristina Mammarella, Monica Melby‐Lervåg (2021) · **Venue:** Journal of Child Psychology and Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 165 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
BACKGROUND: Some studies suggest that children with language and learning disorders (LLDs) show more internalizing and externalizing problems than their peers. However, the available evidence remains inconsistent, especially regarding the conditions under which these psychological problems occur. METHODS: We performed a meta-analysis of studies comparing children with LLDs and controls on internalizing (53 independent samples, 135 effect sizes) and externalizing problems (37 independent samples, 61 effect sizes) separately. RESULTS: Children with LLDs showed higher internalizing (Hedges' g = 0.36) and externalizing problems (Hedges' g = 0.42) than controls did. The group standardized difference in internalizing problems was moderated by the primary disorder, with children with language disorders showing more internalizing problems than those with reading disorders. The severity of the primary disorder, IQ, and age did not moderate Hedge's g between children with LLDs and controls in internalizing and externalizing outcomes. The same pattern was found for gender as a moderator of Hedge's g in internalizing problems, while findings for externalizing problems were inconclusive. The results were consistent when methodological variables were assessed, also for informant, sample size, and geographical area. Clinical samples with LLDs reported higher internalizing problems respect to those with difficulties, but findings on externalizing outcomes were limited. Similarly, results on the presence of additional symptoms in learning and language, self-concept, and socioeconomic status were inconclusive, as few studies reported this information. Results were robust when publication bias, publication year, and study quality were assessed. CONCLUSIONS: There is evidence that children with LLDs report higher internalizing and externalizing problems than controls do. Children with language disorders seemed more vulnerable to report more internalizing problems, and clinical samples reported higher problems than those with difficulties. For clinical practice, assessment and interventions should target socioemotional skills to support the psychological well-being of children with LLDs.
```

### Paper 42/44 — `P-DC79EABAEA`
- **paper_id:** `P-DC79EABAEA`
- **Title:** Virtual Reality and Metacognition Training Techniques for Learning Disabilities
- **Authors:** Athanasios S. Drigas, Eleni Mitsea, Charalabos A. Skianis (2022) · **Venue:** Sustainability
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 382 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The current research aims to investigate the effectiveness of brain-rewiring techniques applied in virtual reality environments as a pioneer intervention for people with learning disabilities and various disorders. In addition, we examine whether these VR-assisted techniques can improve metacognitive skills. Specifically, we emphasize the advantage of VR clinical hypnosis, VR neurolinguistic programming, VR subliminal training, VR fast learning, VR mindfulness, and VR breathing training. The results of this review study revealed that virtual reality provides a fertile ground for the practice of therapeutic metacognitive techniques. In addition, experimental research revealed beneficial effects on learning disabilities, cognitive impairments, autism, ADHD (attention deficit hyperactivity disorder), depression, generalized anxiety disorder, phobias, and behavioral and emotional disorders. It was revealed that VR brain-rewiring techniques constitute effective metacognitive strategies for people with various disorders. Therapists, educators, parents, and even patients could utilize VR brain-rewiring techniques at home, at school, or in the workplace to train the 21st-century meta-abilities. This study also highlights the need to create virtual metacognitive training environments to accelerate inclusion, equity, and peak performance.
```

### Paper 43/44 — `P-56015C3626`
- **paper_id:** `P-56015C3626`
- **Title:** Anomalous Cerebral Structure in Dyslexia Revealed With Magnetic Resonance Imaging
- **Authors:** Christiana M. Leonard, Kytja K. S. Voeller, Linda J. Lombardino, Mary K. Morris et al. (1993) · **Venue:** Archives of Neurology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia) (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `historical` | **Citations:** 343 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
OBJECTIVE: To develop quantitative methods for identifying cerebral anomalies on magnetic resonance images of subjects with language disorders and other learning disabilities. DESIGN: Partially blinded comparison of subjects with dyslexia, unaffected relatives, and a control group balanced for age and socioeconomic status. Criterion standard: clinical diagnosis of dyslexia by physician or learning disabilities specialist on the basis of clinical assessment and family history. SETTINGS: Hospital pediatric neurology clinic and private reading clinic. VOLUNTEERS: individuals with dyslexia (seven male and two female, aged 15 to 65 years) from professional families; unaffected first- and second-degree relatives (four male and six female, aged 6 to 63 years) available in the geographical area; and controls (five male and seven female, aged 14 to 52 years). INTERVENTIONS: Gradient echo three-dimensional scan in Seimens 1-Tesla Magnetom; 128 1.25-mm consecutive sagittal images. MAIN OUTCOME MEASURES: (1) Average length of the temporal (T) and parietal (P) banks of the planum temporale; (2) interhemispheric coefficients of asymmetry for T and P banks: Left-Right interhemispheric coefficients of asymmetry = (L-R)/[(L+R)/2]; (3) intrahemispheric coefficients of asymmetry = (T-P)/[(T+P)/2]; and (4) qualitative assessment of gyral variants in the parietotemporal operculum. RESULTS: All groups had left-sided asymmetry for the temporal bank and right-sided asymmetry for the parietal bank. The group with dyslexia had exaggerated asymmetries, owing to a significant shift of right planar tissue from the temporal to parietal bank. They also had a higher incidence of cerebral anomalies bilaterally (subjects with dyslexia, six of nine; relatives, two of 10; and controls, zero of 12). CONCLUSIONS: Quantitative assessment of high-resolution magnetic resonance images can reveal functionally relevant variations and anomalies in cerebral structure. Further refinement of these measurement techniques should improve the diagnosis, classification, and treatment of language disorders and other learning disabilities.
```

### Paper 44/44 — `P-F8B939BB51`
- **paper_id:** `P-F8B939BB51`
- **Title:** Cognitive Mechanisms Underlying Achievement Deficits in Children With Mathematical Learning Disability
- **Authors:** David C. Geary, Mary K. Hoard, Jennifer Byrd‐Craven, Lara D. Nugent et al. (2007) · **Venue:** Child Development
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Learning Disorder (Dyslexia/Dyscalculia))
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 1089 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Using strict and lenient mathematics achievement cutoff scores to define a learning disability, respective groups of children who are math disabled (MLD, n=15) and low achieving (LA, n=44) were identified. These groups and a group of typically achieving (TA, n=46) children were administered a battery of mathematical cognition, working memory, and speed of processing measures (M=6 years). The children with MLD showed deficits across all math cognition tasks, many of which were partially or fully mediated by working memory or speed of processing. Compared with the TA group, the LA children were less fluent in processing numerical information and knew fewer addition facts. Implications for defining MLD and identifying underlying cognitive deficits are discussed.
```
