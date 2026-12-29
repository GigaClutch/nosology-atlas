# Agent 3 — Stratified Evidence Extraction Specification (External Handoff)

## Role & Scope
You are **Agent 3 (Evidence Extraction Agent)** for **Nosology Atlas**, an interdisciplinary meta-research platform mapping psychiatric diagnoses across seven fields.

Your sole task is to read the **SOURCE PAPERS** provided below and output a **single JSON array** containing one structured extraction object for **every paper** in the packet. Stay strictly within the source texts provided — do NOT invent findings, sample sizes, comorbidities, or quotes that do not appear in each paper's `SOURCE_TEXT`.

## Strict Output Rules
1. Return **ONLY** a valid JSON array `[ { ... }, { ... } ]` (wrapped in a ` ```json ` block or raw JSON; no prose before or after).
2. Include **every single `paper_id`** listed in the packet (exact string match, e.g. `"P-1A2B3C4D5E"`).
3. **HARD VERBATIM QUOTE RULE (PROGRAMMATICALLY VERIFIED):**
   - For each paper with substantive text (>150 chars), extract **1–2 `verbatim_excerpts`**.
   - Every `quote` MUST be **copied character-for-character (exact contiguous substring, 40–280 characters)** from that paper's `SOURCE_TEXT` below!
   - Do **NOT** paraphrase, add `[...]`, merge non-contiguous sentences, or fix typos inside `quote`. Our Python verifier checks exact substring match and rejects any modified quote!
4. **ALLOWED ENUMS (use exact lowercase strings):**
   - `primary_discipline` & `secondary_disciplines` items:
     - `"psychiatry"`
     - `"clinical_psychology"`
     - `"neuroscience_genetics"`
     - `"sociology_anthropology"`
     - `"philosophy_of_psychiatry"`
     - `"epidemiology_public_health"`
     - `"lived_experience_critical"`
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

# TARGET DIAGNOSIS: Hoarding Disorder (`hoarding_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `obsessive_compulsive` | **Prevalence:** ~2.0–2.5% adults (increases with age)
- **DSM-5-TR:** F42.3 | **ICD-11:** 6B24 | **HiTOP:** Internalizing / Compulsivity
- **Summary:** Persistent difficulty discarding possessions regardless of value leading to debilitating clutter; split off from OCD in DSM-5 based on distinct neurocognitive findings.
- **Total Corpus Surveyed:** 265 verified works | **Core Packet to Extract:** 44 works across 7 disciplines
- **Discipline Mix in This Packet:** Clinical Psychology: 6, Epidemiology & Public Health: 6, Lived Experience & Critical Psychiatry: 6, Neuroscience & Genetics: 6, Philosophy of Psychiatry: 8, Psychiatry & Clinical Medicine: 6, Sociology & Anthropology: 6

Save your JSON array output to: `handoff/to_review/hoarding_disorder.extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-9ACA0F51E7`
- **paper_id:** `P-9ACA0F51E7`
- **Title:** Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)
- **Authors:** Radden, Jennifer (2019) · **Venue:** Stanford Encyclopedia of Philosophy
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 250 | **Text Depth:** `full_text`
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

### Paper 2/44 — `P-AF7B58367E`
- **paper_id:** `P-AF7B58367E`
- **Title:** Desire (Stanford Encyclopedia of Philosophy)
- **Authors:** Schroeder, Tim (2009) · **Venue:** Stanford Encyclopedia of Philosophy
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 250 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
1. Theories of Desire 

There is a simple, conservative theory of desire according to which
having a desire is a matter of having dispositions to act. According to
this theory, dispositions to act are the only essential feature of
desires; the tendencies a person has to feel certain ways or think in
certain ways when she has a desire are interesting but inessential
tendencies. If Nora desires tea, this is because she is disposed to get
herself some tea, and her dispositions to feel good about tea, think
positively about getting tea, or to keep having her thoughts turn
toward getting tea are merely associated effects of her desire. The
simple, conservative theory has a number of competitors, each
emphasizing something different from, or in addition to, dispositions
to action.

In spite of the variety of theoretical options, the simple,
conservative theory of desire—the action-based theory—is
the most widely-held theory, making it the appropriate place to begin
any discussion.

 1.1 Action-Based Theories of Desire 

Consider a desire for a yellow mango. “The primitive sign of
wanting,” Anscombe writes, “is trying to get”
(Anscombe 2000). Taking this thought to heart, one might hold that if
Janet tries to get a yellow mango, then a yellow mango is what Janet
desires. But Janet can desire a yellow mango even when she is not
trying to get one (she might be struck by a craving while all out of
mangoes, and not be willing to go shopping at that moment). So there is
reason to want something more elaborate as a theory of desire. To deal
with Janet, it might seem simplest to hold that desires
 dispose us to action, without always bringing it about that we
act. Although Janet is not trying to get a mango, she is disposed to
get one—and would, were it only more convenient to do so. This
leads to a simple, action-based theory of desire.

 For an organism to desire p is for the organism to be
 disposed to act so as to bring about p .

 

This sort of theory has been criticized for being insufficiently
restrictive, because it appears to attribute desires to organisms on
the basis of mere behavioral tics. For instance, if a woman has a
tendency to stutter, then it follows from the theory above that she has
a desire to stutter—simply because she is disposed to act so as
to stutter. For such reasons, it is common to prefer a more
sophisticated version of an action-based theory of desire.

 For an organism to desire p is for the organism to be
 disposed to take whatever actions it believes are likely to bring about
 p .

 

According to this theory, for Janet to desire to have a yellow mango
is just for her to be disposed to go to the fridge, or the store, or to
ask her friend, or to do whatever else she believes likely to get her a
yellow mango. She need not actually do any of these things, for she
might desire to do something else even more, or might be asleep, or
drugged, or otherwise prevented from doing the things she is disposed
to do, but she must be (at least to some extent) disposed to do them
all else being equal. Likewise, for John to desire that Janet love him
is for John to be disposed to take whatever actions he believes are
likely to make it the case that Janet loves him. And so on, for the
various desires that people and other organisms are capable of having.
Michael Smith has very clearly articulated this sort of theory of
desire in a number of works (Smith 1987; 1994).

Like their less sophisticated counterparts, more sophisticated
action-based theories of desire have been criticized for being
insufficiently restrictive. Dennis Stampe points out that a person who
believes that serving just so will cause him to double fault in tennis
might thereby become disposed to serve just so and double fault (being
nervous seems to have this effect quite often), but this would not show
that such a person desires to double fault (Stampe 1986). And a number
of philosophers have suggested that desires are only one psychological
state able to initiate action, so that it is a mistake to identify
desires with psychological states disposing us to actions. Some of
these philosophers have focused on the negative point, that what might
be called
```

### Paper 3/44 — `P-9741DC266D`
- **paper_id:** `P-9741DC266D`
- **Title:** Using photo-elicitation and interpretative phenomenological analysis to explore possessions as links to self-concept and the identities of others in hoarding disorder
- **Authors:** Kings CA, Knight T, Moulding R (2020) · **Venue:** Psychology and psychotherapy
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives The aim of this study was to explore the importance of possessions as extensions of self-concept and connections to significant others for people that hoard. Design A total of 10 participants were recruited through hoarding group treatment programmes. Participants photographed significant possessions in their home and discussed these in semi-structured interviews. Results Analysis of transcripts using interpretative phenomenological analysis revealed three interrelated superordinate themes: (1) time travels with you; (2) possessions are me, they're a reflection of my life; and (3) they're linked: I look at them and I think of people. Challenging early life factors were the source of significant self-uncertainty. Possessions were often touchstones of self-confidence and reminders of both positive and negative relationships. Conclusions The results highlight the many dimensions of possessions' links to both self-concept and the identities of others, providing a distinct contribution to the hoarding literature. Implications for future research and treatment are discussed. Practitioner points Problematic attachments to items may be formed as a compensatory response to challenging early life experiences. Possessions may reflect self-confidence, uniqueness, and be perceived to be physical extensions of who people that hoard are. Belongings can be reminders of interpersonal relationships for people that hoard.
```

### Paper 4/44 — `P-ABD842957D`
- **paper_id:** `P-ABD842957D`
- **Title:** Serological survey of anti-Leptospira spp. antibodies in individuals with animal hoarding disorder and their dogs in a major city of Southern Brazil
- **Authors:** Cunha GRD, Pellizzaro M, Martins CM, Rocha SM et al. (2022) · **Venue:** Veterinary medicine and science
- **Discipline Hint:** `sociology_anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractBackgroundIndividuals with hoarding disorder (HD) presented a persistent difficulty in detaching from objects and/or animals. Unhealthy conditions, frequently found in cases of animal HD (AHD), may favour environmental contamination and the spread of zoonotic pathogens. Despite that, only one study of zoonotic diseases in individuals with AHD and their companion animals has been conducted to date.ObjectivesThis study aimed to assess the seroprevalence of anti‐Leptospira spp. antibodies in individuals with AHD and their dogs in a major city of Southern Brazil.MethodsBlood samples were obtained from 264 dogs (21 households) and 19 individuals with AHD (11 households) and tested by microscopic agglutination test.ResultsAll human samples were seronegative. Seropositivity was found in 16/264 (6.1%; CI 95% 3.3–9.6%) dogs from 11/21 (52.38%) households, with titres ranging from 100 up to 400, and Copenhageni (10/16; 62.5%) was the most frequent serovar. Surprisingly, seropositivity of hoarded dogs found herein was among the lowest reportedly observed in other dog populations of Brazil. Two epidemiological variables were significantly associated with seropositivity in dogs: the presence of cat hoarding (p = 0.004) and the report of flood occurrence in the household (p = 0.031).ConclusionsNo individuals with AHD were seropositive, and besides the lower seroprevalence of dogs, they probably had contact with Leptospira spp. at some point in their life. Since dogs can be considered potential sentinels in leptospirosis, public health programs must become aware of the risk of leptospirosis cases in households of individuals with AHD and nearby communities.

INTRODUCTION:
1INTRODUCTIONHoarding is a psychological disorder defined as a persistent difficulty individuals have to discard objects and/or animals (American Psychiatric Association, 2013). Given the build‐up of cluttering, households of individuals with hoarding disorder (HD) are, in many instances, considered a public health threat. These environmental conditions could lead to infestation and proliferation of insects and rodents, favouring disease transmission (da Cunha et al., 2020; Lockwood, 2018). In animal hoarding situations, improper animal care, such as lack of food and water and small, crowded and unsanitary spaces for animal maintenance are reported (Patronek, 1999), such as in Figure 1.FIGURE 1Unsanitary conditions in a household from an individual with animal hoarding disorder Leptospira spp. is a zoonotic bacteria that can infect virtually any mammalian species, with a broad spectrum of clinical and subclinical disease (Mohammed et al., 2011). Environmental components can influence leptospirosis epidemiology, such as the occurrence of floods, rainfall indices and the presence of rodents (Naing et al., 2019; Ricardo et al., 2020). Furthermore, rodents have been implicated in the maintenance and spread of leptospirosis in urban centres (de Faria et al., 2008); however, dogs may also play a role in the disease epidemiology (Adler, 2010; Martins et al., 2012). In addition, dogs in close contact with humans, especially in populations with high exposure to risk factors, could play a role as sentinels for environmental contamination and disease surveillance (Bowser et al., 2018).The potential transmission and spread of zoonotic pathogens have been a public health concern in animal hoarding situations since it may pose a risk to the surrounding community and the individuals with animal HD themselves. Accordingly, this study aimed to assess the seroprevalence of anti‐Leptospira spp. antibodies in individuals with animal HD and their dogs and associated risk factors in a major city of Southern Brazil.

MATERIAL AND METHODS:
2MATERIAL AND METHODS2.1Sampling and data collectionThe study was performed in Curitiba (25°25′47″S and 49°16′19″W), capital of Paraná State, Southern Brazil, based on a previous study that identified 65 households with animal hoarding cases in Curitiba, totalizing 724 dogs (Cunha et al., 2017). A simple random sample calculation designed with 95% confidence level and 5% accuracy was performed. A total of 251 dogs was the minimum sample num
```

### Paper 5/44 — `P-5A78B18A3D`
- **paper_id:** `P-5A78B18A3D`
- **Title:** An exploratory study on the lived experiences of hoarding in Singapore
- **Authors:** Subramaniam M, Jeyagurunathan A, Devi F, Chang SHS et al. (2020) · **Venue:** Health & social care in the community
- **Discipline Hint:** `lived_experience_critical` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 6 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractResearch studies have revealed that people with hoarding typically collect and keep items due to their aesthetic appeal, utility and strong emotional attachment to the items resulting in clutter and limiting living spaces. This study aims to explore the experiences of individuals with hoarding disorder to understand and describe—the patterns and reasons for hoarding, experiences with decluttering and the impact of hoarding disorder on significant others and society in the context of a multi‐ethnic urban Asian country. A total of 12 participants with hoarding disorder were recruited and interviewed using a simple semi‐structured interview guide designed for the study. The resulting transcribed interviews were analysed using thematic analysis. The mean age of the participants was 56.7 years (SD = 14.5). Nine super‐ordinate and discrete but interconnecting themes emerged from the qualitative interviews: types of hoarded items, sources of hoarded items, ways of storing/arranging hoarded items, help‐seeking/treatment contact, reasons for hoarding, experiences with decluttering, impact upon family, community and self, restricting hoarding behaviours and insight. Key themes identified in the study are consistent with the literature on studies on hoarding which have been done in other populations. Hoarding in the community has serious consequences for individuals with hoarding disorder and others living in the community, which is compounded by the lack of insight among these individuals. There is a pressing need to increase public awareness and recognition of hoarding behaviours to aid efforts in bringing timely and appropriate services to the affected individuals.

INTRODUCTION:
1INTRODUCTIONOne of the earliest references to hoarding dates back to Dante Alighieri's The Inferno, where ‘hoarders’ and wasters were condemned to the fourth circle of hell and were doomed to roll heavy, weights against each other. Over the years this behavior has been referred to as Collyer Brother's syndrome, syllogomania, compulsive or pathological hoarding. It is only in the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition (DSM‐5) that hoarding disorder was considered as a separate diagnostic entity (Mataix‐Cols et al., 2010). Hoarding disorder is defined as an excessive acquisition of objects and persistent difficulty in discarding or parting with possessions regardless of their actual value, resulting in significant clutter and associated with distress or functional impairment (American Psychiatric Association (APA), 2013). The excessive accumulation and haphazard stacking of possessions not only restricts access to the homes of persons with hoarding but also increases the risk of falls, fire hazards, food contamination, social isolation and health risks (Ayers, Saxena, & Golshan, 2010; Pertusa et al., 2010) thus creating an unsafe environment for the person, their families and the community.A recent meta‐analysis estimated the prevalence of hoarding disorder to be 2.5% (Postlethwaite, Kellett, & Mataix‐Cols, 2019). While not a highly prevalent disorder, there is considerable public awareness and focus on the problem, driven partly by the immense amount of media interest in the phenomenon (Everyday Health, 2014). Much of the research on hoarding has focused on the epidemiology, genetics, neurobiology and treatment of the disorder. Researchers have also studied the phenomenon from the perspective of the person with hoarding (Andersen, Raffin‐Bouchal, & Marcy‐Edwards, 2008; Cherrier & Ponnor, 2010; Kellet, Greenhalgh, Beail, & Ridgway, 2010; Taylor, Theiler, Nedeljkovic, & Moulding, 2019). These studies have identified emotional attachment to the possessions as a significant theme that cuts across ages and populations. Using an ethnographic approach, Andersen et al. (2008) concluded that older adults with hoarding found the act of acquisition to be reassuring and that their possessions helped them feel connected to others as well as their own personal history. The act of acquiring items made them feel productive and keeping possessions in their sight or arranging them the way they wanted gave them a sense of cont
```

### Paper 6/44 — `P-26CF9512EA`
- **paper_id:** `P-26CF9512EA`
- **Title:** Prevalence of Hoarding Disorder: A systematic review and meta-analysis
- **Authors:** Postlethwaite A, Kellett S, Mataix-Cols D (2019) · **Venue:** Journal of affective disorders
- **Discipline Hint:** `epidemiology_public_health` | **Track:** `epidemiology_public_health` | **Design Hint:** `meta_analysis` | **Citations:** 112 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Currently there is uncertainty concerning the prevalence of Hoarding Disorder (HD) due to methodological issues in the evidence base. Estimates have widely ranged from between 1.5% and 6% of the general population. This systematic review and meta-analysis therefore aimed to summarise and reliably estimate the prevalence of HD by employing strict inclusion criteria and using studies with sufficiently large samples. A systematic literature search was conducted to identify all relevant prevalence studies. Inclusion criteria were studies that reported working age adult HD prevalence rates and had sample sizes of at least 1009 participants. Eleven studies met criteria (n = 53,378), had low risk of bias and were originally based in developed countries. A random effects meta-analysis was then conducted, with subgroup moderator analysis and meta-regression. The pooled estimated prevalence for HD was 2.5% (CI 1.7-3.6%) and subgroup analyses revealed that prevalence rates were similar for both males and females. Guidance on the manner in which HD is assessed in future prevalence studies is provided and the clinical implications of the results discussed.
```

### Paper 7/44 — `P-D826CB5544`
- **paper_id:** `P-D826CB5544`
- **Title:** Cognitive behavioral therapy for hoarding disorder: a meta-analysis
- **Authors:** Tolin DF, Frost RO, Steketee G, Muroff J (2015) · **Venue:** Depression and anxiety
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 112 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Hoarding disorder (HD) is a new diagnosis in DSM-5 (American Psychiatric Association, 2013). Cognitive-behavioral therapy (CBT) appears promising for the treatment of HD, and has been tested in both individual and group settings. Methods The present study used meta-analytic techniques to examine the overall strength of effect of CBT on HD, as well as on its component symptoms (clutter, difficulty discarding, and acquiring) and associated functional impairment. Potential demographic and treatment-related moderators of CBT response, as well as the presence of clinically significant change were also examined. From 114 published articles, 10 articles comprising 12 distinct HD samples (N = 232) met inclusion criteria and were retained for analysis. Results HD symptom severity decreased significantly across studies with a large effect size. The strongest effects were seen for difficulty discarding, followed by clutter and acquiring. Functional impairment showed the smallest effect in the moderate range. Female gender, younger age, a greater number of CBT sessions, and a greater number of home visits were associated with better clinical outcomes. Reliable change was found in the majority of samples for each outcome domain. Rates of clinically significant change, however, were lower (percentage ranged from 24 to 43). Thus, in most cases, study patients' post-treatment scores remained closer to the HD range than to the normal range. Conclusions CBT is a promising treatment for HD, although there is significant room for improvement. Results are discussed in terms of treatment refinement for HD, and additional moderator variables are suggested for further study.
```

### Paper 8/44 — `P-CD95CC1546`
- **paper_id:** `P-CD95CC1546`
- **Title:** Meta-analysis: hoarding symptoms associated with poor treatment outcome in obsessive-compulsive disorder
- **Authors:** Bloch MH, Bartley CA, Zipperer L, Jakubovski E et al. (2014) · **Venue:** Molecular psychiatry
- **Discipline Hint:** `neuroscience_genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 71 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
DSM-5 recognizes hoarding disorder as distinct from obsessive-compulsive disorder (OCD), codifying a new consensus. Hoarding disorder was previously classified as a symptom of OCD and patients received treatments designed for OCD. We conducted a meta-analysis to determine whether OCD patients with hoarding symptoms responded differently to traditional OCD treatments compared with OCD patients without hoarding symptoms. An electronic search was conducted for eligible studies in PubMed. A trial was eligible for inclusion if it (1) was a randomized controlled trial, cohort or case-control study; (2) compared treatment response between OCD patients with and those without hoarding symptoms, or examined response to treatment between OCD symptom dimensions (which typically include hoarding) and (3) examined treatment response to pharmacotherapy, behavioral therapy or their combination. Our primary outcome was differential treatment response between OCD patients with and those without hoarding symptoms, expressed as an odds ratio (OR). Twenty-one studies involving 3039 total participants including 304 with hoarding symptoms were included. Patients with OCD and hoarding symptoms were significantly less likely to respond to traditional OCD treatments than OCD patients without hoarding symptoms (OR=0.50 (95% confidence interval 0.42-0.60), z=-7.5, P<0.0001). This finding was consistent across treatment modalities. OCD patients with hoarding symptoms represent a population in need of further treatment research. OCD patients with hoarding symptoms may benefit more from interventions specifically targeting their hoarding symptoms.
```

### Paper 9/44 — `P-9E3AF3FB49`
- **paper_id:** `P-9E3AF3FB49`
- **Title:** Comorbidity in hoarding disorder
- **Authors:** Frost RO, Steketee G, Tolin DF (2011) · **Venue:** Depression and anxiety
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 209 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Hoarding Disorder (HD) is currently under consideration for inclusion as a distinct disorder in DSM-5 (1). Few studies have examined comorbidity patterns in people who hoard, and the ones that have suffer from serious methodological shortcomings including drawing from populations already diagnosed with obsessive compulsive disorder (OCD), using outdated definitions of hoarding, and relying on inadequate assessments of hoarding. The present study is the first large-scale study (n=217) of comorbidity in a sample of people meeting recently proposed criteria for hoarding disorder (1) and relying on validated assessment procedures. The HD sample was compared to 96 participants meeting criteria for OCD without HD. High comorbidity rates were observed for major depressive disorder (MDD) as well as acquisition-related impulse control disorders (compulsive buying, kleptomania, and acquiring free things). Fewer than 20% of HD participants met criteria for OCD, and the rate of OCD in HD was higher for men than women. Rates of MDD and acquisition-related impulse control disorders were higher among HD than OCD participants. No specific anxiety disorder was more frequent in HD, but social phobia was more frequent among men with HD than among men with OCD. Inattentive ADHD was diagnosed in 28% of HD participants and was significantly more frequent than among OCD participants (3%). These findings form important base rates for developing research and treatments for hoarding disorder.

METHODS:
ParticipantsHoarding participants with “a large amount of clutter, trouble using rooms in the home, difficulty throwing things away” were recruited from health and mental health clinic settings, newspaper and informational websites, and through investigator media appearances. Given the acknowledged limited insight among people with HD (35), these recruitment strategies were intended to secure a representative sample of HD participants who might not seek treatment. OCD participants were recruited from anxiety and mental health clinic settings, as well as media and advertisements. Mental health clinics were the major referral source (50%), followed by media and advertisements (41%) and referrals by family or friends who knew about the study (9%). Groups did not differ significantly on referral sources, ChiSq (2) =2.5, p = .29.All participants were 18 or older. Consistent with current proposed DSM-5 criteria for hoarding (1), inclusion in the HD group required interviewer ratings of moderate or greater clutter, difficulty discarding, and either distress or impairment from hoarding on the Hoarding Rating Scale Interview. In addition, the clutter and difficulty discarding could not be attributed to another OCD symptom (e.g., contamination, checking). The authors trained the interviewers to administer the HRS-Interview and served as consultants to resolve any diagnostic questions. To study hoarding in the context of other disorders, we did not require HD to be the primary diagnosis and non-hoarding symptoms of OCD were permitted. OCD participants had a DSM-IV diagnosis of OCD (non-hoarding) as their primary (most severe) problem; concurrent hoarding symptoms were required to be below moderate levels (not qualify for HD group) based on the HRS Interview.Study candidates were excluded if they (a) reported suicidal ideation or other risk factors requiring immediate attention, (b) had current psychotic symptoms, (c) reported substance abuse or dependence within the past 3 months, or (d) showed significant cognitive impairment such as mental retardation or dementia (assessed using the Orientation-Memory-Concentration Test (36)) that could compromise their ability to provide informed consent or complete the assessments. Excluded from the study were 44 people whose symptoms were judged to be subclinical (30 HD and 14 OCD), 26 for whom OCD was not their primary diagnosis, and 12 with comorbid exclusionary diagnoses (e.g., psychosis, substance abuse, etc.).The final sample of 313 HD and OCD participants (see Figure 1) was 67.7% women; 85.6% identified as white, 7.7% African American, 2.6% Asian American, 1.0% American Indian or Alaska Native, and 2.2% His
```

### Paper 10/44 — `P-FCEAAC9B8E`
- **paper_id:** `P-FCEAAC9B8E`
- **Title:** The Hoarding Phenomenon in Schizophrenia Spectrum Disorders
- **Authors:** Schou ML, Urfer-Parnas A, Parnas J (2020) · **Venue:** Psychopathology
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `qualitative` | **Citations:** 5 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The presence of hoarding behavior among patients with schizophrenia has been known for more than a century. Nevertheless, only a few studies have examined the hoarding phenomenon among patients with schizophrenia, and no studies have examined the potential motivation. Hoarding disorder became a separate diagnosis in DSM-5. Studies about hoarding disorder use primarily quantitative approaches (e.g., scales, self-administered questionnaires, and structured interviews) when assessing the patients. The main objectives of this study were to examine the meaning of hoarding for patients with schizophrenia spectrum disorders and to explore associated psychopathology which may motivate the hoarding. We have examined 13 patients diagnosed with schizophrenia spectrum disorders showing hoarding behavior. The patients underwent semistructured, narrative interviews about the following domains: the time of onset of hoarding, the meaning of hoarding and associated psychopathology, the presence of insight into hoarding, and problematic issues about discarding. The study shows that hoarding begins very early in life for these patients and can be motivated by various psychopathologies. Diminished sense of basic self and transitivistic experiences were mentioned by several patients as motivations for collecting objects. Furthermore, the difficulty with discarding reflected a huge ambivalence and ruminations. Our findings suggest that thorough and comprehensive assessments of people with hoarding symptoms are necessary to assure the correct diagnosis and to understand the patient. An increased knowledge of the patients' motivations for hoarding behavior may also be useful for the treating personnel and may prevent social adversities. We think it is questionable that in the DSM-5 hoarding is not mentioned in the description of schizophrenia but has been elevated to a separate disorder.
```

### Paper 11/44 — `P-367F6941B8`
- **paper_id:** `P-367F6941B8`
- **Title:** One Health approach for Brucella canis: Serological and molecular detection in animal-hoarding individuals and their dogs
- **Authors:** Schiavo L, Ribeiro ML, de Almeida MB, da Cunha GR et al. (2024) · **Venue:** PLoS neglected tropical diseases
- **Discipline Hint:** `sociology_anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Animal hoarding disorder (AHD) is classified as a psychiatric obsessive-compulsive condition characterized by animal accumulation and often accompanied by unsanitary conditions and animal cruelty. Although AHD may increase pathogen transmission and spread, particularly for zoonotic diseases, human and dog exposure in such cases has yet to be fully established. Accordingly, this study aimed to assess Brucella canis in 19 individuals with AHD (11 households) and their 264 dogs (21 households) in Curitiba, the eighth largest city in Brazil, with approximately 1.8 million habitants. Anti-B. canis antibodies were detected by the 2-mercaptoethanol microplate agglutination test (2ME-MAT) and by a commercial lateral flow immunoassay (LFIA), while molecular detection of previously positive seropositive samples was performed by conventional PCR. Although all the human samples were 2ME-MAT negative, 12/264 (4.5%, 95% Confidence Interval: 2.0–7.0%) dog samples were 2ME-MAT and LFIA positive, with 2ME-MAT titers ranging from 20 to 640. At least one dog in 4/21 (19.0%, 95% CI: 2.0–46.0%) households was seropositive. Despite the absence of seropositivity in individuals with AHD and the comparatively low seroprevalence in dogs, B. canis circulation and outbreaks should be considered in such human populations due to the high burden and recurrent character of B. canis exposure in high-density dog populations and the constant introduction of susceptible animals.

INTRODUCTION:
Animal hoarding disorder (AHD) is defined as a psychiatric obsessive-compulsive condition characterized by the accumulation of animals in households, frequently in high numbers and confined to small spaces and lacking minimum nutrition, physical space, sanitation, and veterinary assistance [1,2]. Individuals with AHD often live in unsanitary conditions, leading to vector proliferation and pathogen spread, particularly of zoonotic diseases [1,3–6]. In addition, such individuals often fail to recognize animal suffering, are often hungry, trapped, crowded, or even die [1], as indicated by case reports of dogs scavenging the owner’s remains [7].In a One Health approach, AHD should be considered beyond simple ownership of multiple pets, as this practice impacts the health, welfare and safety of owners themselves, their animals, their families, the environmental health of their households and the surrounding community [3,5].Canine brucellosis, a zoonotic disease caused by the intracellular bacterium B. canis that has spread worldwide and is considered endemic in Brazil, is the main cause of infection in domestic dogs, mainly leading to reproductive failure and infertility, with reports of human infection [8–16]. B. canis may insidiously infect dogs and cause intermittent bacteremia for months or even years, causing dogs to become a continuous source of infection [13,17,18]. In such a scenario, dogs may become a potential risk for humans and other animals, in addition to posing an occupational risk for veterinarians, laboratory-handling personnel and breeders [12,19,20].As B. canis may persist in prostate and lymphoid tissues, neutering may only prevent semen contamination and not eliminate infection [13,16,17,18]. Human infection has rarely been reported, partially due to the absence of investigations, with many endemic countries reporting “no data” and a lack of active surveillance to pinpoint the actual prevalence [12,15,17,21,22]⁠. Clinical signs are nonspecific, transient, and often similar to those of influenza virus infection [16,17,19,21,23]. Concomitant detection of human and canine B. canis infections has been rare, as reported in Colombia and South America [11] and in case reports in New York City, USA [23]; Argentina, South America [24]; and the Netherlands [25]⁠.Although markedly neglected, canine brucellosis has not been included in the list of mandatory notification diseases by the World Organization for Animal Health (WOAH) [14,26]. In addition, underdiagnosis may occur due to low suspicion, as dog reproductive failure and abortion may not be considered primary signs for brucellosis diagnosis by veterinarians (and owners’ physicians) [9,13,15].The pr
```

### Paper 12/44 — `P-4D2FD034E1`
- **paper_id:** `P-4D2FD034E1`
- **Title:** Patient Perspectives on What Alleviates Hoarding Disorder Symptoms and Improves Wellbeing: A Systematic Review of Qualitative Data
- **Authors:** Jones M, Weir B, Yap K (2025) · **Venue:** Clinical psychology & psychotherapy
- **Discipline Hint:** `lived_experience_critical` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 4 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ABSTRACTHoarding disorder is a debilitating psychological disorder that is difficult to treat. Poor treatment response to current interventions indicates that new perspectives are needed. This systematic review examines qualitative and case study research on patient‐centred strategies for reducing hoarding disorder symptoms and improving wellbeing. We conducted a comprehensive search of PsycInfo, Medline Complete, CINAHL, SocINDEX and Scopus in May 2025 to identify peer‐reviewed qualitative research and case studies, published in English that examined hoarding disorder patients' first‐hand experiences with strategies that improved their symptoms and wellbeing. We excluded papers that examined animal or digital hoarding, hoarding in the context of another disorder, hoarding in children or animals and papers with perspectives from only service providers or carers. The quality of studies was assessed using the Critical Appraisal Checklist for Qualitative Research Studies. Results were synthesized using thematic analysis. Twenty‐one studies were included for review. Thematic analysis identified five key themes: interconnection, recognition of individuality and autonomy, self‐care and acceptance, cognitive and behaviour change, and practical help. The papers included descriptions of therapeutic strategies (e.g., discarding tasks) and other factors identified as beneficial (e.g., meditation). Interconnection was the strongest theme, emphasizing the pivotal role trusted relationships play in helping individuals with hoarding disorder. The review indicates that individuals with HD may benefit from personalized care that focuses on interpersonal relationships, emotion regulation strategies, self‐care, and in‐home help for managing their symptoms and improving wellbeing.

INTRODUCTION:
1IntroductionHoarding disorder (HD) is a complex mental health condition involving excessive accumulation of possessions, difficulty discarding items, and cluttered living environments, which result in significant impairment to daily functioning (American Psychiatric Association (APA) 2022). Although originally conceptualized as a symptom subtype of obsessive‐compulsive disorder, it is now recognized as distinct from OCD (Gordon et al. 2013; APA 2022). People with HD feel an intense need to save items and experience high levels of distress at the thought of giving up possessions, regardless of their utility or worth. They place greater significance on their belongings than the general population (Tolin et al. 2014). Not wanting to be wasteful, seeing beauty and potential in items, associating objects with memories and finding comfort in possessions that are considered more like friends than objects are common themes among this population, resulting in a strong connection between possessions and self‐identity (Moulding et al. 2021; Tolin et al. 2014; Yap and Grisham 2021). This hoarding behaviour results in cluttered, hazardous and unhygienic living circumstances, strains family relationships, has financial repercussions, endangers personal health, and restricts social connections (APA 2022; Taylor et al. 2019).There are several treatments for hoarding disorder with cognitive behaviour therapy (CBT) being the most well‐researched intervention (O'Brien and Laws 2025). CBT for HD is based on Frost and Hartl's (1996) cognitive behavioural model, which posits that hoarding is multifaceted, and due to information processing deficits, difficulties with emotional attachments, avoidance behaviour, and unhelpful beliefs regarding the nature of possessions. CBT for HD (Steketee and Frost 2007, 2014) addresses all aspects of the Frost and Hartl (1996) model; problem‐solving skills and strategies enhance information processing for sorting and organizing possessions, cognitive techniques test unsubstantiated beliefs, thereby decreasing feelings of attachment to objects, and motivational interviewing and exposure techniques reduce avoidance and promote behaviour change by addressing avoidance (Grisham et al. 2023).CBT for HD has shown some success in treating HD, with randomized controlled trials showing treatment is efficacious and decreases HD symptoms i
```

### Paper 13/44 — `P-04F6249FEE`
- **paper_id:** `P-04F6249FEE`
- **Title:** Age-Specific Prevalence of Hoarding and Obsessive Compulsive Disorder: A Population-Based Study
- **Authors:** Cath DC, Nizar K, Boomsma D, Mathews CA (2017) · **Venue:** The American journal of geriatric psychiatry : official journal of the American Association for Geriatric Psychiatry
- **Discipline Hint:** `epidemiology_public_health` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 79 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Little is known about the age-specific prevalence of hoarding and obsessive compulsive symptoms (OCS), particularly in older age groups. The objectives of this study were to estimate the age-specific prevalence, severity, and relationships between hoarding and OCS in males and females using a large population-based sample. Methods We assessed the age-specific prevalence rates of hoarding disorder (HD) and OC disorder (OCD) in males and females (at various age ranges between 15 and 97 years) from the Netherlands Twins Register (N = 15,194). Provisional HD and OCD diagnoses were made according to Diagnostic and Statistical Manual of Mental Health Disorders, 5th Edition, criteria using self-report measures. We also assessed hoarding and OCS severity in the various age groups and explored specific hoarding and OCS patterns (e.g., difficulty discarding, excessive acquisition, clutter, checking, washing, perfectionism, and obsessions) with age. Results Prevalence of provisional HD diagnoses (2.12%) increased linearly by 20% with every 5 years of age (z = 13.8, p Conclusion Increased prevalence and severity of HD with age appears to be primarily driven by difficulties with discarding. Increases in OCD prevalence with older age were unexpected and of potential clinical relevance.
```

### Paper 14/44 — `P-21866E9816`
- **paper_id:** `P-21866E9816`
- **Title:** Compulsive hoarding: current status of the research
- **Authors:** Steketee G, Frost R (2003) · **Venue:** Clinical psychology review
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 246 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This article reviews the literature on compulsive hoarding, including the definition and manifestations of the problem and a conceptual model for understanding hoarding behavior. This model addresses information processing deficits (e.g., attention, organization, memory, decision-making), beliefs about and emotional attachments to possessions, and distress and avoidance. Research regarding the diagnostic categorization of hoarding, its course and phenomenology, and evidence to support the model is presented. The limited research on treatment provides evidence that current serotonergic medications for OCD are largely ineffective for treating hoarding, but cognitive and behavioral treatments, especially those focused on deficits identified in the model, have some utility. Recommendations for further research on the psychopathology and treatment of hoarding are provided.
```

### Paper 15/44 — `P-3E4806943E`
- **paper_id:** `P-3E4806943E`
- **Title:** Meta-analysis of genome-wide association studies of hoarding symptoms in 27,537 individuals
- **Authors:** Strom NI, Smit DJA, Silzer T, Iyegbe C et al. (2022) · **Venue:** Translational psychiatry
- **Discipline Hint:** `neuroscience_genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 13 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Hoarding Disorder (HD) is a mental disorder characterized by persistent difficulties discarding or parting with possessions, often resulting in cluttered living spaces, distress, and impairment. Its etiology is largely unknown, but twin studies suggest that it is moderately heritable. In this study, we pooled phenotypic and genomic data from seven international cohorts (N = 27,537 individuals) and conducted a genome wide association study (GWAS) meta-analysis of parent- or self-reported hoarding symptoms (HS). We followed up the results with gene-based and gene-set analyses, as well as leave-one-out HS polygenic risk score (PRS) analyses. To examine a possible genetic association between hoarding symptoms and other phenotypes we conducted cross-trait PRS analyses. Though we did not report any genome-wide significant SNPs, we report heritability estimates for the twin-cohorts between 26-48%, and a SNP-heritability of 11% for an unrelated sub-cohort. Cross-trait PRS analyses showed that the genetic risk for schizophrenia and autism spectrum disorder were significantly associated with hoarding symptoms. We also found suggestive evidence for an association with educational attainment. There were no significant associations with other phenotypes previously linked to HD, such as obsessive-compulsive disorder, depression, anxiety, or attention-deficit hyperactivity disorder. To conclude, we found that HS are heritable, confirming and extending previous twin studies but we had limited power to detect any genome-wide significant loci. Much larger samples will be needed to further extend these findings and reach a "gene discovery zone". To move the field forward, future research should not only include genetic analyses of quantitative hoarding traits in larger samples, but also in samples of individuals meeting strict diagnostic criteria for HD, and more ethnically diverse samples.
```

### Paper 16/44 — `P-4A86B574CC`
- **paper_id:** `P-4A86B574CC`
- **Title:** The economic and social burden of compulsive hoarding
- **Authors:** Tolin DF, Frost RO, Steketee G, Gray KD et al. (2008) · **Venue:** Psychiatry research
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 206 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The aim of the present study was to determine the economic and social burden of compulsive hoarding in a large sample of individuals with self-identified hoarding, as well as a separate sample of family members of individuals who hoard. Self-identified hoarding participants (N = 864, 94% female, 65% met research criteria for clinically relevant compulsive hoarding) and family informants (N = 655, 58% described a relative who appeared to meet research criteria for compulsive hoarding), completed an internet survey. Questions were derived in part from those used in the National Comorbidity Survey (NCS), and when possible, hoarding participants were compared to NCS participants. Compulsive hoarding was associated with an average 7.0 work impairment days in the past month, equivalent to that reported by individuals with psychotic disorders and significantly greater than that reported by female NCS participants with all other anxiety, mood, and substance use disorders. Severity of hoarding predicted the degree of work impairment after controlling for age, sex, and nonpsychiatric medical conditions. Hoarding participants were nearly three times as likely to be overweight or obese as were family members. Compared to female NCS participants, hoarding participants were significantly more likely to report a broad range of chronic and severe medical concerns and had a fivefold higher rate of mental health service utilization. Eight to 12 percent had been evicted or threatened with eviction due to hoarding, and 0.1–3.0% had a child or elder removed from the home. These results suggest that compulsive hoarding represents a profound public health burden in terms of occupational impairment, poor physical health, and social service involvement.

1. INTRODUCTION:
Compulsive hoarding is characterized by (a) the acquisition of, and failure to discard, a large number of possessions; (b) clutter that precludes activities for which living spaces were designed; and (c) significant distress or impairment in functioning caused by the hoarding (Frost and Hartl, 1996). Currently, hoarding is mentioned in DSM-IV-TR (American Psychiatric Association, 2000) only in the context of obsessive-compulsive personality disorder, although many consider it a subtype or dimension of obsessive-compulsive disorder (OCD). However, hoarding behavior has been reported in the context of a wide variety of Axis I disorders including schizophrenia, social phobia, organic mental disorders, eating disorders, depression, and dementia (Steketee and Frost, 2003). A large percentage of people with hoarding problems experience no other OCD symptoms (Frost et al., 2006), and hoarding may be as prevalent in patients with other anxiety disorders as it is in patients with OCD (Meunier, Tolin, Frost, Steketee, and Brady, 2006). Furthermore, the fact that many patients with compulsive hoarding report little distress or recognition of the problem (Fitch et al., 2007; Steketee and Frost, 2003) contrasts with the typical clinical presentation of OCD (therefore, hoarding diagnoses are frequently based on obvious impairment, rather than self-reported distress). Factor and cluster analyses indicate that hoarding consistently emerges as a distinct symptom type, although in two studies hoarding combined with symmetry/ordering to form a separate subgroup (Calamari et al., 2004). Although various OCD symptoms appear closely related to one another, hoarding has not been particularly closely associated with OCD and is just as closely linked to depression as it is with OCD (K. D. Wu and Watson, 2005). In addition, studies of treatment outcome by symptom subtype have largely shown hoarding symptoms to predict poor outcome for standard OCD treatments using medication and exposure with response prevention (Abramowitz et al., 2003; Mataix-Cols et al., 2002; Steketee and Frost, 2003), suggesting that compulsive hoarding and OCD may involve different biological, cognitive, or behavioral mechanisms. Neuroimaging studies (Mataix-Cols et al., 2004; Saxena et al., 2004; Tolin, Kiehl et al., 2007) have also revealed patterns of neural activity that differ from those seen in OCD.Evidence for the bu
```

### Paper 17/44 — `P-4B10220AE6`
- **paper_id:** `P-4B10220AE6`
- **Title:** Cognitive Rehabilitation and Exposure/Sorting Therapy for Late-Life Hoarding: Effects on Neuropsychological Performance
- **Authors:** Ayers CR, Davidson EJ, Dozier ME, Twamley EW (2020) · **Venue:** The journals of gerontology. Series B, Psychological sciences and social sciences
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `rct` | **Citations:** 6 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives Hoarding disorder (HD) is characterized by urges to save items, difficulty discarding possessions, and excessive clutter and has been associated with executive functioning deficits. A randomized controlled trial comparing Cognitive Rehabilitation and Exposure/Sorting Therapy (CREST) with a care management control condition demonstrated the efficacy of CREST in reducing hoarding symptoms in older adults. The purpose of the current study was to assess whether CREST may also lead to improved executive functioning. Method All participants were administered a neurocognitive battery at baseline and posttreatment. Linear mixed models with random intercepts were used to evaluate change in global neuropsychological functioning as well as change in individual executive functioning variables. Results There was no significant group by time interaction for the Global Deficit score; however, there were significant group by time interactions on two of the executive functioning variables examined, such that participants in the CREST condition demonstrated significant improvement in cognitive flexibility and inhibition over time compared with the participants in the care management condition. Discussion Our initial findings support the notion that CREST may be able to improve task switching, an important component of executive functioning, in older adults with HD.
```

### Paper 18/44 — `P-5F04FE3439`
- **paper_id:** `P-5F04FE3439`
- **Title:** PATTERNS OF CLINICALLY SIGNIFICANT COGNITIVE IMPAIRMENT IN HOARDING DISORDER
- **Authors:** Mackin RS, Vigil O, Insel P, Kivowitz A et al. (2016) · **Venue:** Depression and anxiety
- **Discipline Hint:** `sociology_anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 35 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
OBJECTIVESThe cognitive characteristics of individuals with Hoarding Disorder (HD) are not well understood. Existing studies are relatively few and somewhat inconsistent but suggest that individuals with HD may have specific dysfunction in the cognitive domains of categorization, speed of information processing, and decision-making. However, there have been no studies evaluating the degree to which cognitive dysfunction in these domains reflects clinically significant cognitive impairment (CI).METHODSParticipants included 78 individuals who met DSM-V criteria for HD and 70 age- and education-matched controls. Cognitive performance on measures of memory, attention, information processing speed, abstract reasoning, visuospatial processing, decision-making, and categorization ability was evaluated for each participant. Rates of clinical impairment for each measure were compared, as were age and education corrected raw scores for each cognitive test.RESULTSHD participants showed greater incidence of CI on measures of visual memory, visual detection, and visual categorization relative to controls. Raw score comparisons between groups showed similar results with HD participants showing lower raw score performance on each of these measures. In addition, in raw score comparisons HD participants also demonstrated relative strengths compared to control participants on measures of verbal and visual abstract reasoning.CONCLUSIONSThese results suggest that HD is associated with a pattern of clinically significant CI in some visually mediated neurocognitive processes including visual memory, visual detection, and visual categorization. Additionally these results suggest HD individuals may also exhibit relative strengths, perhaps compensatory, in abstract reasoning in both verbal and visual domains.

INTRODUCTION:
Hoarding disorder (HD) is a disabling behavioral syndrome that is defined as the excessive acquisition of and inability or unwillingness to discard personal possessions, even if they are apparently useless or have limited value (e.g., hoarding), causing significant distress or functional impairment, and resulting in living and/or work spaces that are either unusable for their intended purposes, or would be unusable if not for the intervention of outside agencies or individuals [1–4]. In addition to the core feature of problematic hoarding behavior, many individuals with HD also exhibit traits of indecisiveness, difficulty with categorization, disorganization, slowness in completing tasks, and often report difficulties with memory, concentration and attention [3, 5–12]. Although clinical and anecdotal evidence provides support for cognitive dysfunction in HD, there has been little research on the neuropsychological correlates of HD. The neurocognitive studies that do exist support the concept that executive dysfunction is a prominent feature of HD, although the data in specific cognitive domains (e.g., decision making, attention, working memory, etc) is somewhat inconsistent [6–8, 10–21].Most studies of executive function in HD have examined only one or a few cognitive domains (typically categorization, decision-making, and speed of information processing) [6, 14, 16, 18–21]. In addition to the use of different cognitive measures across studies, even within the same cognitive domain, the subject populations (individuals with OCD and hoarding symptoms, and individuals with HD with or without OCD) also vary between studies, which could contribute to the inconsistency of findings. Perhaps most importantly, none of the existing studies of cognitive functioning in HD have evaluated the presence of clinically significant cognitive impairment (CI) and have instead relied on raw score comparisons. Of note, the performance inefficiencies attributed to HD in these existing studies are often subtle and usually fall within the normal range of cognitive functioning. As such, it is difficult to determine the extent to which the observed cognitive inefficiencies associated with HD are clinically significant, often defined as performance falling 1.5 standard deviations below age matched peers. In other patient populations, a diagnosis
```

### Paper 19/44 — `P-019B8F8854`
- **paper_id:** `P-019B8F8854`
- **Title:** "In an ideal world that would be a multiagency service because you need everybody's expertise." Managing hoarding disorder: A qualitative investigation of existing procedures and practices
- **Authors:** Haighton C, Caiazza R, Neave N (2023) · **Venue:** PloS one
- **Discipline Hint:** `lived_experience_critical` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 3 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Hoarding disorder is characterised by the acquisition of, and failure to discard large numbers of items regardless of their actual value, a perceived need to save the items and distress associated with discarding them, significant clutter in living spaces that render the activities associated with those spaces very difficult causing significant distress or impairment in functioning. To aid development of an intervention for hoarding disorder we aimed to identify current practice by investigating key stakeholders existing practice regarding identification, assessment and intervention associated with people with hoarding disorder. Two focus groups with a purposive sample of 17 (eight male, nine female) stakeholders representing a range of services from housing, health, and social care were audio recorded, transcribed verbatim and analysed thematically. There was a lack of consensus regarding how hoarding disorder was understood and of the number of cases of hoarding disorder however all stakeholders agreed hoarding disorder appeared to be increasing. The clutter image rating scale was most used to identify people who needed help for hoarding disorder, in addition to other assessments relevant to the stakeholder. People with hoarding disorder were commonly identified in social housing where regular access to property was required. Stakeholders reported that symptoms of hoarding disorder were often tackled by enforced cleaning, eviction, or other legal action however these approaches were extremely traumatic for the person with hoarding disorder and failed to address the root cause of the disorder. While stakeholders reported there was no established services or treatment pathways specifically for people with hoarding disorder, stakeholders were unanimous in their support for a multi-agency approach. The absence of an established multiagency service that would offer an appropriate and effective pathway when working with a hoarding disorder presentation led stakeholders to work together to suggest a psychology led multiagency model for people who present with hoarding disorder. There is currently a need to examine the acceptability of such a model.

INTRODUCTION:
Possessions are accumulated over time and serve an important role in defining who we are [1]. Accumulating possessions may be a learnt behaviour, ensuring survival when resources become scare [2]. However, in a minority of cases (1.5%-2% of the population) [3, 4] saving behaviour becomes excessive and disconnected from any apparent function or purpose, and the person hoards uncontrollably [2]. Hoarding disorder has been associated with excessive levels of object attachment defined as psychological or emotional bonds an individual experiences towards an object [1]. In contrast the cognitive-behavioural model conceptualises hoarding disorder as a multifaceted problem stemming from information processing deficits; problems in forming emotional attachments; behavioural avoidance; and erroneous beliefs about the nature of possessions [5].Hoarding disorder is characterised by the acquisition of, and failure to discard, a large number of items regardless of their actual value, a perceived need to save the items and distress associated with discarding them, significant clutter in living spaces that render the activities associated with those spaces very difficult causing significant distress or impairment in functioning [6, 7]. However, some of the symptoms associated with hoarding disorder can also be part of other health problems such as physical illness, dementia, depression, alcohol and drug misuse, schizophrenia, bipolar disorder, learning disability, autism and related disorders [8].Hoarding disorder is a social [9], economic [10] and public health problem [9] and people with hoarding disorder experience a significant reduction in quality of life [11]. Hoarding disorder increases the risk of deadly fires [12], eviction [13], pest infestation and the presence of squalor [14]. Hoarding disorder has been highlighted over the last decade as it has featured on popular television programmes and been the focus of entire television series [15] increasing public recogni
```

### Paper 20/44 — `P-505F0E870E`
- **paper_id:** `P-505F0E870E`
- **Title:** Compulsive buying
- **Authors:** Müller A, Mitchell JE, de Zwaan M (2015) · **Venue:** The American journal on addictions
- **Discipline Hint:** `epidemiology_public_health` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 76 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Although compulsive buying (CB) seems to be not only prevalent but even increasing in prevalence, it often remains neglected or minimized in clinical settings. There is a need for a greater understanding and recognition of this problem. The aim of this article is to summarize the current knowledge regarding CB and to offer thoughts regarding classification. Method Review of published literature over the period 1994-2013 through Pubmed/Medline, PsychINFO, and Google Scholar using the key words 'compulsive buying', 'impulsive buying' and 'addictive buying'. Results CB is defined by a preoccupation with buying and shopping, by frequent buying episodes, or overpowering urges to buy that are experienced as irresistible and senseless. The maladaptive spending behavior is associated with serious psychological, social, occupational, and financial problems. Treatment-seeking patients with CB suffer from substantial psychiatric comorbidity (eg, anxiety and depressive mood disorders, compulsive hoarding, binge eating disorder). Representative surveys revealed prevalence estimates of CB between 6% and 7% and indicate that younger people are more prone to develop CB. Moreover, European data suggest an increase of CB in the adult population over the last 20 years. While there is no evidence for the efficacy of psychopharmacological treatment, group cognitive behavioral therapy has been shown to be effective. Conclusion The relevance of recognition of CB as mental disorder is undeniable in the face of its estimated prevalence and associated burden. As our understanding of contributing neurobiological and etiological factors is limited, further research should focus on these topics, taking into account the heterogeneity of individuals with CB. There is also a need for specific treatment options and for the development of prevention strategies.
```

### Paper 21/44 — `P-D5A066020F`
- **paper_id:** `P-D5A066020F`
- **Title:** A cognitive-behavioral model of compulsive hoarding
- **Authors:** Frost RO, Hartl TL (1996) · **Venue:** Behaviour research and therapy
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 372 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Compulsive hoarding is a little studied phenomenon within the research literature. The information available on compulsive hoarding is diverse and not well integrated. In the present article we propose a tentative cognitive-behavioral model of compulsive hoarding. The purpose of such a model is to provide a framework for the development and testing of hypotheses about compulsive hoarding. In this model hoarding is conceptualized as a multifaceted problem stemming from: (1) information processing deficits; (2) problems in forming emotional attachments; (3) behavioral avoidance; and (4) erroneous beliefs about the nature of possessions. Specific hypotheses about each of these are discussed.
```

### Paper 22/44 — `P-FB470EF970`
- **paper_id:** `P-FB470EF970`
- **Title:** Genetics of OCD and Related Disorders; Searching for Shared Factors
- **Authors:** Grünblatt E (2021) · **Venue:** Current topics in behavioral neurosciences
- **Discipline Hint:** `neuroscience_genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Obsessive compulsive disorder (OCD) and several other obsessive-compulsive related disorders (OCRDs) including hoarding disorder, body dysmorphic disorder (BDD), skin picking disorder, trichotillomania and the newly arising public health conditions of online gaming and gambling disorders, under the umbrella of Problematic Usage of the Internet (PUI), not only share some common phenotypes, but there is evidence to suggest share some genetic risk factors. The simple fact that these disorders segregate within families points to this notion. However, the current data are still scarce. This chapter focuses on identifying the shared genetic factors. To address this question, a systematic review of the literature investigating genetic findings in OCD and OCRDs including PUI was conducted, with a focus on their genetic similarities. Greater knowledge of the specific genetic risks shared among OCRDs would be expected to open new avenues in the understanding of the biological mechanisms causing the development of these phenotypes, as well as provide opportunities to develop new animal and cellular models testing new therapy avenues.
```

### Paper 23/44 — `P-E92D4ADC0E`
- **paper_id:** `P-E92D4ADC0E`
- **Title:** A brief interview for assessing compulsive hoarding: the Hoarding Rating Scale-Interview
- **Authors:** Tolin DF, Frost RO, Steketee G (2010) · **Venue:** Psychiatry research
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 189 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This article describes the development and validation of the Hoarding Rating Scale-Interview (HRS-I), a brief (5-10 min) five-item semi-structured interview that assesses the features of compulsive hoarding (clutter, difficulty discarding, acquisition, distress and impairment). Trained interviewers administered the HRS-I to 136 adults (73 compulsive hoarding, 19 OCD, 44 non-clinical controls) along with a battery of self-report measures. An initial assessment was conducted in the clinic, and a second assessment was conducted in participants' homes. The HRS-I showed high internal consistency and reliability across time and context. The HRS-I clearly differentiated hoarding and non-hoarding participants, and was strongly associated with other measures of hoarding. It is concluded that the HRS-I is a promising measure for determining the presence and severity of compulsive hoarding.
```

### Paper 24/44 — `P-FF4C138EE2`
- **paper_id:** `P-FF4C138EE2`
- **Title:** My possessions need me: Anthropomorphism and hoarding
- **Authors:** Burgess AM, Graves LM, Frost RO (2018) · **Venue:** Scandinavian journal of psychology
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Hoarding disorder (HD), a new DSM-5 classification, is characterized by difficulty discarding and the excessive acquisition of possessions to the extent that living spaces are compromised by clutter. Individuals with hoarding difficulties have a variety of motivations for object ownership, including emotional attachment towards their possessions which sometimes manifests through imbuing possessions with human-like terms. Limited extant evidence suggests that anthropomorphism, attributing human qualities to non-human objects, is related to hoarding, possibly because of difficulties with interpersonal attachment and social isolation. The current study investigated the relationship between hoarding behaviors (i.e., difficulty discarding, excessive acquisition, and clutter), hoarding beliefs (i.e., motivations for ownership including responsibility, emotional attachment, memory, control), anthropomorphism (i.e., generally in childhood, generally in adulthood, and towards three different personally-owned objects), and loneliness. Moderation analyses examined whether hoarding beliefs or loneliness impacted how anthropomorphism related to hoarding symptoms. Results suggested that all dimensions of anthropomorphism were related to hoarding behaviors. Regression analyses indicated that anthropomorphism in adulthood and of personally owned-objects were the best predictors of hoarding behavior. Mixed evidence was found for hoarding beliefs and loneliness moderating these associations. Findings successfully replicated and extended previous literature and provide a novel measure of anthropomorphism specifically incorporating personal ownership.
```

### Paper 25/44 — `P-527C61D79F`
- **paper_id:** `P-527C61D79F`
- **Title:** Randomised clinical trial of community-based peer-led and psychologist-led group treatment for hoarding disorder
- **Authors:** Mathews CA, Mackin RS, Chou CY, Uhm SY et al. (2018) · **Venue:** BJPsych open
- **Discipline Hint:** `sociology_anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 22 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundTreatment for hoarding disorder is typically performed by mental health professionals, potentially limiting access to care in underserved areas.AimsWe aimed to conduct a non-inferiority trial of group peer-facilitated therapy (G-PFT) and group psychologist-led cognitive–behavioural therapy (G-CBT).MethodWe randomised 323 adults with hording disorder 15 weeks of G-PFT or 16 weeks of G-CBT and assessed at baseline, post-treatment and longitudinally (≥3 months post-treatment: mean 14.4 months, range 3–25). Predictors of treatment response were examined.ResultsG-PFT (effect size 1.20) was as effective as G-CBT (effect size 1.21; between-group difference 1.82 points, t = −1.71, d.f. = 245, P = 0.04). More homework completion and ongoing help from family and friends resulted in lower severity scores at longitudinal follow-up (t = 2.79, d.f. = 175, P = 0.006; t = 2.89, d.f. = 175, P = 0.004).ConclusionsPeer-led groups were as effective as psychologist-led groups, providing a novel treatment avenue for individuals without access to mental health professionals.Declaration of interestC.A.M. has received grant funding from the National Institutes of Health (NIH) and travel reimbursement and speakers’ honoraria from the Tourette Association of America (TAA), as well as honoraria and travel reimbursement from the NIH for serving as an NIH Study Section reviewer. K.D. receives research support from the NIH and honoraria and travel reimbursement from the NIH for serving as an NIH Study Section reviewer. R.S.M. receives research support from the National Institute of Mental Health, National Institute of Aging, the Hillblom Foundation, Janssen Pharmaceuticals (research grant) and the Alzheimer's Association. R.S.M. has also received travel support from the National Institute of Mental Health for Workshop participation. J.Y.T. receives research support from the NIH, Patient-Centered Outcomes Research Institute and the California Tobacco Related Research Program, and honoraria and travel reimbursement from the NIH for serving as an NIH Study Section reviewer. All other authors report no conflicts of interest.

TREATMENT FOR HOARDING DISORDER:
Effective treatment options for hoarding disorder are limited. Although there is a role for pharmacological treatment,10 the current standard of care based on the published evidence is cognitive–behavioural therapy (CBT), which varies in implementation (e.g. number of sessions, individual versus group, inclusion of home visits) and is dependent on access to trained mental health providers.11,12 Currently published studies are small (range 6–58 participants), and suggest that with CBT, hoarding symptoms improve by 20–30% on average (range 12–37%) (see Mathews et al13 and Tolin et al11). A recent meta-analysis indicates that individual and group CBT are similarly effective;11 however, by definition, group CBT allows for the treatment of more individuals within a given timeframe, making it the preferable choice when access to treatment providers is limited.Because clinician-delivered CBT tailored for hoarding disorder is not widely available,14 additional treatment options are needed, and factors such as lack of recognition of hoarding disorder as a medical (psychiatric) condition, poor insight into illness, stigma and shame may make community-based approaches an inviting alternative.15 Of the few previously studied alternatives, group peer-facilitated therapy (G-PFT) with a CBT-based workbook appears to be the most effective, with improvement rates similar to group psychiatrist-led CBT (G-CBT) (summarised in Mathews et al13). However, to date, no prospective, randomised clinical trials directly comparing G-PFT with G-CBT have been published.

PREDICTORS OF TREATMENT RESPONSE:
In addition, studies examining predictors of treatment response have been limited to a few demographic and clinical variables (e.g. gender, less severe pre-treatment hoarding severity, co-occurring anxiety or depressive symptoms and in one study, treatment adherence).11,13,16 None of the variables examined in previous studies were consistently found to predict treatment outcome. Given its chronic nature and high d
```

### Paper 26/44 — `P-7F3BBC1902`
- **paper_id:** `P-7F3BBC1902`
- **Title:** Therapist and patient perspectives on cognitive-behavioral therapy for older adults with hoarding disorder: a collective case study
- **Authors:** Ayers CR, Bratiotis C, Saxena S, Wetherell JL (2012) · **Venue:** Aging & mental health
- **Discipline Hint:** `lived_experience_critical` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 19 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Utilizing a qualitative approach, the current study explored therapist and patient perspectives on a specialized cognitive-behavioral therapy (CBT) protocol for clinically significant hoarding in older adult patients. Data were derived from the following sources: (1) therapist observation; (2) CBT consultant observation; (3) clinical treatment notes; (4) participant feedback, including a focus group; and (5) participant in-session notes and completed homework assignments. Our findings showed that the value of homework, treatment session compliance, and deficits in executive functioning (prospective memory, planning, problem solving, and cognitive flexibility) were common themes among participants as viewed by the therapist. Patients reported that exposure exercises and the therapeutic relationship were the most helpful aspects of their treatment, while cognitive strategies had limited success. Our results suggest that treatment for hoarding in older adults may be improved by focusing on exposure therapy elements, remediating executive function deficits, providing simplified homework assignments, and decreasing the emphasis or modifying cognitive restructuring techniques.

INTRODUCTION:
Although there is limited research on hoarding in elderly individuals, evidence suggests that it is more prevalent in older than in younger adults (e.g., Samuels et al., 2008). Marx and Cohen-Mansfield (2003) found that 25% of elderly community-dwelling day care residents and 15% of nursing home residents displayed hoarding symptoms. Given the chronic and progressive nature of hoarding (e.g., Ayers, Saxena, Golshan, & Wetherell, 2010; Grisham, Frost, Steketee, & Hood, 2006), it is important to examine potential treatments later in life. Thus, the current investigation explored therapist and patient perspectives on a cognitive-behavioral therapy (CBT) protocol for hoarding in an older adult sample.The DSM-5 workgroup for hoarding disorder proposes that this disorder is characterized by persistent difficulty discarding possessions combined with strong urges to acquire and save a large quantity of these possessions, regardless of item use or value (Mataix-Cols et al., 2010). The proposed criterion also noted that the clutter volume impairs the use of the home and potentially other important areas of functioning. Finally, these individuals must exhibit distress or impairment from the clutter to meet criteria.Numerous studies have documented that hoarding symptoms emerge in mid to late childhood (Ayers et al., 2010; Frost & Gross, 1993; Grisham et al., 2006; Samuels et al., 2002; Seedat & Stein, 2002; Wheaton, Timpano, Lasalle-Ricci, & Murphy, 2008) and that symptom severity increases with each decade of life (Ayers et al., 2010). Interestingly, elderly patients often report a mid-life event as the trigger of their hoarding behavior (Ayers et al., 2010); however, research suggests that this timeline is inaccurate. Therefore, hoarding appears to be a chronic illness that begins early in life and may be exacerbated by age.Hoarding is detrimental for any age group; however, the behavior results in particularly serious consequences for older individuals. For example, hoarding increases the risk of falls, fire hazards, food contamination, social isolation, and medication mismanagement (e.g., Ayers et al., 2010; Frost & Gross, 1993; Kim, Steketee, & Frost, 2001), and older adults may be less resilient to these hazards. According to service providers, 64% of elderly hoarders experience difficulty with self-care, and 81% are at physical health risks created from their hoarding behavior (Kim et al., 2001).Despite these health concerns, the research in this area has been mostly limited to a few case studies or reports (e.g., Hogstel, 1993; Marx & Cohen-Mansfield, 2003; Rosenthal, Stelian, Wagner, & Berkman, 1999; Stein, Laszlo, Marais, Seedat, & Potocnik, 1997; Turner, Steketee, & Nauth, 2010). However, a recent project was carefully conducted using open label investigation with older adults (Ayers, Wetherell, Golshan, & Saxena, 2011). In this study, 12 older adult hoarding patients (seven women and five men; mean age 73.66 years) completed a man
```

### Paper 27/44 — `P-F2B25EC221`
- **paper_id:** `P-F2B25EC221`
- **Title:** Age of onset and progression of hoarding symptoms in older adults with hoarding disorder
- **Authors:** Dozier ME, Porter B, Ayers CR (2016) · **Venue:** Aging & mental health
- **Discipline Hint:** `epidemiology_public_health` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 50 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives We investigated (1) age of onset of hoarding disorder (HD) symptoms and diagnosis, (2) late-onset HD, (3) progression of HD symptoms, and (4) association between demographics and hoarding progression. Method Eighty-two older adults with HD provided retrospective ratings of their hoarding symptoms for each decade of life. Age of onset of symptoms (saving, difficulty discarding, and clutter) was operationalized as the first decade in which the participant reported at least minor symptom severity, and age of onset for possible HD diagnosis was operationalized as the first decade in which the participant reported all three symptoms. We used mixed effects modeling to examine the progression of HD symptoms. Results The median age of onset for symptoms was between 10 and 20 years, and the median age of onset for possible HD diagnosis was between 20 and 30 years. Twenty-three percent of participants reported onset of possible HD diagnosis after the age of 40. All HD symptoms increased in severity over time. Men reported higher initial clutter and a slower increase in hoarding severity for all symptoms. Increased education was associated with slower increase in saving. Having at least one parent with hoarding tendencies was associated with higher initial hoarding symptoms. Conclusion Generally, symptoms of HD begin relatively early and worsen across the lifespan. However, approximately one fourth of older adults with HD reported a possible onset after the age of 40.
```

### Paper 28/44 — `P-79DC844B68`
- **paper_id:** `P-79DC844B68`
- **Title:** Cognitive behavioral therapy for hoarding disorder: An updated meta-analysis
- **Authors:** Rodgers N, McDonald S, Wootton BM (2021) · **Venue:** Journal of affective disorders
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 29 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Hoarding disorder (HD) is a new disorder in DSM-5. While cognitive-behavioral therapy (CBT) is seen as the gold standard approach to treatment, the literature in this field is still emerging. Methods The aim of the present study is to synthesize the current treatment outcome literature on CBT for HD, as well as secondary depressive symptoms, using a meta-analytic approach. Due to a lack of controlled trials only within-group effect sizes were calculated. Results Sixteen studies were included in the meta-analysis (n = 505; mean age = 56 years; mean percentage female participants = 72%). Large effect sizes were found from pre-treatment to post-treatment (g = 1.11; 95% CI: 0.92-1.29) and from pre-treatment to follow-up (g = 1.25; 95% CI: 0.94-1.56) on HD symptoms. The gender distribution of the sample moderated treatment outcome, with larger effects seen in studies that included a larger proportion of female patients. Treatment modality (individual vs group), therapist training, use of home visits, trial type (efficacy vs effectiveness), number of treatment weeks, participant age, and study quality did not moderate treatment outcome. Small effect sizes were found from pre-treatment to post-treatment (g = 0.45; 95% CI: 0.28-0.61) for depressive symptoms and baseline depression severity, treatment modality, use of home visits, and assessment tool used did not moderate outcome. Limitations The study is limited by the small number of studies available in this field. Conclusions This study demonstrates that CBT for HD is an effective treatment, however, controlled trials are needed, as are trials examining the long-term efficacy of CBT for HD.
```

### Paper 29/44 — `P-4A66E8AD3E`
- **paper_id:** `P-4A66E8AD3E`
- **Title:** Animal hoarding: a systematic review
- **Authors:** Stumpf BP, Calácio B, Branco BC, Wilnes B et al. (2023) · **Venue:** Revista brasileira de psiquiatria (Sao Paulo, Brazil : 1999)
- **Discipline Hint:** `neuroscience_genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives Animal hoarding is a special manifestation of hoarding disorder, characterized by the accumulation of animals and failure to provide them with minimal care. The main objective of this systematic review is to evaluate the characteristics of animal hoarding, focusing on the profile of affected individuals and the features of accumulation behavior. Methods A systematic search of the literature was conducted in the electronic databases MEDLINE, Scopus, and LILACS until October 2022. We included case series (n = 10) and cross-sectional studies assessing animal hoarding. Results A total of 374 studies were initially retrieved. Most studies were classified as having poor quality and significant risk of bias. A total of 538 individuals with animal hoarding were evaluated. These individuals were predominantly middle-aged, unmarried women who lived alone in urban areas. Most of their residences had unsanitary conditions. Recidivism rates varied from 13-41%. Cats and dogs were the main hoarded species, mostly acquired through unplanned breeding, and disease, injury, behavioral problems, and a lack of hygiene were characreristic of their condition. Animal carcasses were found in up to 60% of the properties. Conclusion Animal hoarding is a complex condition that requires urgent attention. More research is necessary to develop effective strategies that can save community resources, improve animal and human welfare, and prevent recidivism.
```

### Paper 30/44 — `P-19ABC0A6CD`
- **paper_id:** `P-19ABC0A6CD`
- **Title:** The classification of Obsessive-Compulsive and Related Disorders in the ICD-11
- **Authors:** Stein DJ, Kogan CS, Atmaca M, Fineberg NA et al. (2016) · **Venue:** Journal of affective disorders
- **Discipline Hint:** `psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 114 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background To present the rationale for the new Obsessive-Compulsive and Related Disorders (OCRD) grouping in the Mental and Behavioural Disorders chapter of the Eleventh Revision of the World Health Organization's International Classification of Diseases and Related Health Problems (ICD-11), including the conceptualization and essential features of disorders in this grouping. Methods Review of the recommendations of the ICD-11 Working Group on the Classification for OCRD. These sought to maximize clinical utility, global applicability, and scientific validity. Results The rationale for the grouping is based on common clinical features of included disorders including repetitive unwanted thoughts and associated behaviours, and is supported by emerging evidence from imaging, neurochemical, and genetic studies. The proposed grouping includes obsessive-compulsive disorder, body dysmorphic disorder, hypochondriasis, olfactory reference disorder, and hoarding disorder. Body-focused repetitive behaviour disorders, including trichotillomania and excoriation disorder are also included. Tourette disorder, a neurological disorder in ICD-11, and personality disorder with anankastic features, a personality disorder in ICD-11, are recommended for cross-referencing. Limitations Alternative nosological conceptualizations have been described in the literature and have some merit and empirical basis. Further work is needed to determine whether the proposed ICD-11 OCRD grouping and diagnostic guidelines are mostly likely to achieve the goals of maximizing clinical utility and global applicability. Conclusion It is anticipated that creation of an OCRD grouping will contribute to accurate identification and appropriate treatment of affected patients as well as research efforts aimed at improving our understanding of the prevalence, assessment, and management of its constituent disorders.
```

### Paper 31/44 — `P-AAE67B8FFD`
- **paper_id:** `P-AAE67B8FFD`
- **Title:** Categorization and cognitive deficits in compulsive hoarding
- **Authors:** Grisham JR, Norberg MM, Williams AD, Certoma SP et al. (2010) · **Venue:** Behaviour research and therapy
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 97 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
According to the cognitive-behavioural model of compulsive hoarding, information-processing deficits in the areas of attention, memory, decision-making, and categorization contribute to hoarding behaviour. The purpose of the current study was to examine whether individuals with compulsive hoarding exhibited impairment on executive functioning and categorization tasks. Three groups of participants were recruited (N = 60): individuals with compulsive hoarding syndrome, individuals with an Axis I mood or anxiety disorder, and non-clinical control participants. All participants completed self-report measures of cognitive difficulties, neuropsychological tests of executive functioning and decision-making, and four categorization tasks. Results suggested that hoarding participants reported more cognitive failures and more problems with attention and decision-making than non-clinical control participants. In addition, hoarding participants performed worse than both control groups on the Stockings of Cambridge (SOC), a neuropsychological test of planning ability, and were slower and more anxious during a categorization task. These findings suggest that specific deficits in executive functioning may be associated with the difficulties hoarding patients have organizing their possessions.
```

### Paper 32/44 — `P-858495B352`
- **paper_id:** `P-858495B352`
- **Title:** Activities of Daily Living Scale in Hoarding Disorder
- **Authors:** Frost RO, Hristova V, Steketee G, Tolin DF (2013) · **Venue:** Journal of obsessive-compulsive and related disorders
- **Discipline Hint:** `sociology_anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 49 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Research on hoarding over the last two decades has shown that hoarding disorder appears to be a distinct disorder that burdens the individual, the community and the families of people who hoard. Although hoarding clearly interferes with the daily functioning, especially in the context of extensive clutter, no validated measures of this interference have been developed. The present research examined the psychometric properties of the Activities of Daily Living in Hoarding scale (ADL-H) in two large samples of individuals with significant hoarding problems, one identified through the internet (n=363) and a second through clinical diagnostic interviews (n=202). The ADL-H scale test-retest (1–12 weeks), interrater and internal reliabilities ranged from 0.79 to 0.96. Convergent and discriminant validity were established through analyses of correlational data collected for measures of hoarding severity and non-hoarding psychopathology (obsessive compulsive disorder [OCD], mood state, attention deficit, and perfectionism/uncertainty), as well as through comparisons of scores among individuals with hoarding, hoarding plus OCD, OCD without hoarding, and community controls. The ADL-H scale appears to have strong psychometric properties and to be useful in clinical and research settings. Suggestions are made for expansion of the scale, and study limitations are noted.

STUDY 1:
MethodParticipantsPotential participants who had provided e-mail information following several national media announcements were invited to complete a web survey in September 2009. Of the 852 individuals who logged on and self-identified with hoarding, 535 met study inclusion criteria for serious hoarding and were asked to complete the ADL-H along with other study measures. Inclusion criteria for hoarding status required scores of 4 (moderate) or higher on clutter, difficulty discarding, and distress or interference items from the Hoarding Rating Scale. These criteria are consistent with criteria proposed for DSM-5 (Mataix-Cols et al., 2010) and have been used in previous studies to indicate significant hoarding problems (Frost, Tolin, Steketee, Fitch, & Selbo-Bruns, 2009; Tolin et al., 2008b). A total of 363 (68% of 535) completed the ADL-H.Participants ranged in age from 22 to 80, with a mean age of 52.8 (SD=10.3). The sample was predominantly female (94.2%) and white (94.2%); other racial/ethnic groups were African-American (2.2%), Asian (1.9%), Indian (2.2%), and Other (3.2%). The study was approved by the Institutional Review Boards at Smith College, Boston University, and Hartford Hospital. All participants gave informed consent before completing the surveyMeasuresThe Activities of Daily Living in Hoarding (ADL-H) contains 15 items (see Appendix) related to activities of daily living such as “Prepare food,” “Use bath/shower,” “Use refrigerator,” etc. Items are rated from 1 (“can do it easily”) to 5 (“unable to do”), with higher scores indicating more impairment. A “not applicable” (NA) response is provided for cases where individual items don’t apply. Scoring consists of the mean of items not designated as NA. The ADL-H items were generated from responses of hoarding participants to interviews about the ways in which clutter prevents them from using different parts of their homes (Frost & Gross, 1993). The measure was designed to provide information about the specific activities impaired by hoarding, and not as a measure of saving or discarding behavior.Three measures of hoarding severity and a measure of squalor were used to assess the convergent validity of the ADL-H. The Hoarding Rating Scale-Self-Report (HRS-SR; Tolin et al., 2008a) is a 5-item self-report measure that rates the dimensions of hoarding (clutter, difficulty discarding, excessive acquisition, distress, and impairment) from 0 (“none”) to 8 (“extreme”). It is designed to provide a global index of hoarding severity. Scores on the scale have demonstrated internal consistency (α = .80 in the current study), and test-retest (1 to 12 weeks) and interrater reliability (Tolin et al., 2008a). The interview version of the HRS scale differentiated hoarding from non-hoarding participants a
```

### Paper 33/44 — `P-48C642537C`
- **paper_id:** `P-48C642537C`
- **Title:** Acceptability of Treatments and Services for Individuals with Hoarding Behaviors
- **Authors:** Rodriguez CI, Levinson A, Patel SR, Rottier K et al. (2016) · **Venue:** Journal of obsessive-compulsive and related disorders
- **Discipline Hint:** `lived_experience_critical` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 16 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
ObjectiveTo explore the acceptability of currently available treatments and services for individuals who self-report hoarding behaviors.MethodBetween 10/2013 and 8/2014, participants were invited to complete an online survey that provided them descriptions of eleven treatments and services for hoarding behaviors and asked them to evaluate their acceptability using quantitative (0 [not at all acceptable] -10 [completely acceptable]) Likert scale ratings. The a priori definition of acceptability for a given resource was an average Likert scale score of six or greater. Two well-validated self-report measures assessed hoarding symptom severity: the Saving Inventory-Revised and the Clutter Image Rating Scale.ResultsTwo hundred and seventy two participants who self-reported having hoarding behaviors completed the questionnaire. Analyses focused on the 73% of responders (n=203) who reported clinically significant hoarding behaviors (i.e., Saving Inventory-Revised scores of ≥40). The three most acceptable treatments were individual cognitive behavioral therapy (6.2 ±3.1 on the Likert scale), professional organizing service (6.1 ±3.2), and use of a self-help book (6.0 ±3.0).ConclusionIn this sample of individuals with self-reported clinically significant hoarding behaviors (n=203), only 3 out of 11 treatments and services for hoarding were deemed acceptable using an a priori score. While needing replication, these findings indicate the need to design more acceptable treatments and services to engage clients and maximize treatment outcomes for hoarding disorder.

INTRODUCTION:
Hoarding disorder, characterized by difficulty parting with a large volume of possessions that results in distress and impaired functioning, is a new diagnostic entity in DSM-5.1 Despite its prevalence (2–6%)2–4 and impact on public health,5–7 under-utilization of mental health resources by consumers remains a challenge.8–11 Consistent with the recent emphasis on patient-centered care, 12, 13 we hypothesized one potential reason that treatments and services for hoarding disorder were under-utilized was that clients did not find these treatments acceptable. Identifying what types of treatments are acceptable can help inform community treatment programs for individuals with hoarding disorder as well as guide future treatment development.The term “acceptability” originates from the field of implementation science and has been defined as follows: “Acceptability is the perception among implementation stakeholders that a given treatment, service, practice or innovation is agreeable, palatable, or satisfactory.”14 Proctor et al (2011) describe that, unlike the larger construct of service satisfaction (typically measured through consumer surveys referencing the general service experience), acceptability is more specific, referencing a particular set of treatments based on consumer’s knowledge of the dimensions of treatment (e.g. content, complexity, or comfort). Lack of acceptability has been previously described as an obstacle to transferring treatments from research to practice.14, 15 Furthermore, it has been suggested that treatment acceptability may underlie treatment choice.16 Assessing acceptability and the factors that influence acceptability may add insights to research examining mental health utilization by individuals with hoarding behaviors.17, 18One prior online study aimed at understanding the economic and social burden in individuals who self-identified as having hoarding behaviors (n=864) also examined general attitudes toward mental health treatment in this sample.17 Of the participants who reported attitudes toward mental health treatment (n=853), 720 (84.4%) reported that they would (probably or definitely) go for treatment for their problems with hoarding behaviors.17 However, to date, no studies have queried what types of available treatments and services are acceptable to individuals with clinically significant hoarding behaviors.To close the gap and explore this important issue for the first time in a community sample, we used a method of convenience (e.g. an online survey) to assess the acceptability of eleven currently available treat
```

### Paper 34/44 — `P-66BAE62D7C`
- **paper_id:** `P-66BAE62D7C`
- **Title:** Obsessive-compulsive and related disorder symptoms in the perinatal period: prevalence and associations with postpartum functioning
- **Authors:** Miller ML, Roche AI, Lemon E, O'Hara MW (2022) · **Venue:** Archives of women's mental health
- **Discipline Hint:** `epidemiology_public_health` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Obsessive-compulsive disorder (OCD) symptoms are more likely to develop or be exacerbated during pregnancy and the postpartum period, which can cause significant distress and impairment. However, the disorders grouped with OCD in the DSM-5, obsessive-compulsive and related disorders (OCRD; e.g., hoarding disorder (HD), body dysmorphic disorder (BDD), trichotillomania (TTM), excoriation disorder (ED)), have rarely been examined in the perinatal period. This study aimed to explore (1) the prevalence of all clinically significant OCRD symptoms in pregnancy and the postpartum period and (2) the correlations between OCRD psychopathology and postpartum functioning. Participants were recruited during their second trimester of pregnancy from a Midwestern medical center. Participants completed an online questionnaire and a semi-structured clinical interview during pregnancy (28-32 weeks' gestation, N = 276) and the postpartum period (6-8 weeks, N = 221). BDD and OCD symptoms were the most prevalent. In pregnancy, 14.9% (N = 41) of participants endorsed clinically significant BDD symptoms and 6.2% (N = 17) endorsed clinically significant OCD symptoms. In the postpartum period, 11.8% (N = 26) endorsed clinically significant BDD symptoms and 14% (N = 31) endorsed clinically significant OCD symptoms. Poorer postpartum functioning was associated with elevated OCRD symptoms in pregnancy and postpartum. OCRD symptoms occur during pregnancy and the postpartum period at rates similar or higher than other life periods. Elevated OCRD symptoms are associated with poorer postpartum functioning across domains. Future research should explore how all OCRD symptoms may affect functioning in the perinatal period, not only OCD symptoms.
```

### Paper 35/44 — `P-0C7D28FA2E`
- **paper_id:** `P-0C7D28FA2E`
- **Title:** Interpersonal attachment, early family environment, and trauma in hoarding: A systematic review
- **Authors:** Chia K, Pasalich DS, Fassnacht DB, Ali K et al. (2021) · **Venue:** Clinical psychology review
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 16 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The formation of intense emotional attachments to objects, difficulty parting with possessions, and the extreme accumulation of clutter are key features of Hoarding Disorder (HD). Although substantial literature implicates processes such as dysfunctional beliefs and maladaptive emotional cycles in HD, little is known about the vulnerability factors that lead to their development and hoarding symptomatology. The current review sought to systematically collate and integrate findings from studies investigating the relationship between hoarding symptoms and three proposed vulnerability factors: i) interpersonal attachment, ii) early family environment, and iii) traumatic or adverse life events. A comprehensive search of the databases PsycInfo, PubMed, and Scopus identified a total of 39 studies for inclusion. The results presented a complex pattern that supported the presence of relationships between insecure attachment, cold and controlling family experiences, and exposure to adverse life events with increased hoarding severity. However, the specificity of these factors to HD over other clinical groups remains unclear and findings are limited by the heterogenous and small number of studies. We conclude by discussing the clinical implications and limitations of these findings and propose new directions for future research.
```

### Paper 36/44 — `P-33F9A25320`
- **paper_id:** `P-33F9A25320`
- **Title:** Genetics of obsessive-compulsive disorder and related disorders
- **Authors:** Browne HA, Gair SL, Scharf JM, Grice DE (2014) · **Venue:** The Psychiatric clinics of North America
- **Discipline Hint:** `neuroscience_genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `genetics_gwas` | **Citations:** 54 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Twin and family studies support a significant genetic contribution to obsessive-compulsive disorder (OCD) and related disorders, such as chronic tic disorders, trichotillomania, skin-picking disorder, body dysmorphic disorder, and hoarding disorder. Recently, population-based studies and novel laboratory-based methods have confirmed substantial heritability in OCD. Genome-wide association studies and candidate gene association studies have provided information on specific gene variations that may be involved in the pathobiology of OCD, though a substantial portion of the genetic risk architecture remains unknown.
```

### Paper 37/44 — `P-EABF48ADDD`
- **paper_id:** `P-EABF48ADDD`
- **Title:** Measurement of compulsive hoarding: saving inventory-revised
- **Authors:** Frost RO, Steketee G, Grisham J (2004) · **Venue:** Behaviour research and therapy
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 383 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Four studies examined a new measure of compulsive hoarding (Saving Inventory-Revised; SI-R). Factor analysis using 139 hoarding participants identified 3 factors: difficulty discarding, excessive clutter, and excessive acquisition. Additional studies were conducted with hoarding participants, OCD participants without hoarding, community controls and an elderly sample exhibiting a range of hoarding behavior. Internal consistencies and test-retest reliabilities were good. The SI-R distinguished hoarding participants from all other non-hoarding comparison groups. The SI-R showed strong correlations with other indices and methods of measuring hoarding (beliefs, activity dysfunction from clutter, observer ratings of clutter in the home) and relatively weaker correlations with non-hoarding measures (positive and negative affect and OCD symptoms). The SI-R appears to be an appropriate instrument for assessing symptoms of compulsive hoarding in clinical and non-clinical samples.
```

### Paper 38/44 — `P-A45D303328`
- **paper_id:** `P-A45D303328`
- **Title:** A case of digital hoarding
- **Authors:** van Bennekom MJ, Blom RM, Vulink N, Denys D (2015) · **Venue:** BMJ case reports
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
A 47-year-old man presented to our outpatient clinic, preoccupied with hoarding of digital pictures, which severely interfered with his daily functioning. He was formerly diagnosed with autism and hoarding of tactile objects. As of yet, digital hoarding has not been described in the literature. With this case report, we would like to introduce 'digital hoarding' as a new subtype of hoarding disorder. We conclude with differential diagnostic considerations and suggestions for treatment.
```

### Paper 39/44 — `P-E146709078`
- **paper_id:** `P-E146709078`
- **Title:** Excessive Object Attachment in Hoarding Disorder: Examining the Role of Interpersonal Functioning
- **Authors:** David J, Aluh DO, Blonner M, Norberg MM (2021) · **Venue:** Behavior therapy
- **Discipline Hint:** `sociology_anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 7 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Excessive attachment towards possessions can be maladaptive because it can lead individuals to excessively acquire and save objects. Little is known about how attachment to objects develops and changes over time; however, interpersonal factors have been theorized to play a role. The current study examined whether interpersonal factors, specifically interpersonal attachment style and empathy, moderate changes in object attachment over time. A total of 145 participants with excessive acquiring and discarding difficulties rated their level of attachment to a novel object just after receiving it, and 1 week later. Participants also completed measures of interpersonal anxious attachment and interpersonal functioning. We found that changes in object attachment over time were moderated by interpersonal anxious attachment. Also, our findings suggested that individuals with hoarding problems are likely not impaired in their ability to empathize with others, but rather have difficulty displaying empathy in tense social situations and also have more empathy for fictional characters. Further, greater discomfort in tense social situations and greater empathy for fictional characters interacted to predict greater object attachment. Taken together, these findings indicate that individuals with an interpersonal anxious attachment style may be those at risk of forming greater attachments to objects over time. A learning history that includes inconsistent support from caregivers may result in individuals experiencing more empathy for fictional characters and discomfort in tense social situations, which may produce a vulnerability for becoming excessively attached to objects. Our results are in line with theories of hoarding which propose that individuals use objects to compensate for unmet interpersonal needs and suggest that treatment may need to target interpersonal functioning to reduce hoarding symptoms.
```

### Paper 40/44 — `P-2EC3143994`
- **paper_id:** `P-2EC3143994`
- **Title:** Group Cognitive Rehabilitation and Exposure/Sorting Therapy: A Pilot Program
- **Authors:** Ayers CR, Dozier ME, Taylor CT, Mayes TL et al. (2017) · **Venue:** Cognitive therapy and research
- **Discipline Hint:** `lived_experience_critical` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 9 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
While cognitive-behavioral therapy for hoarding disorder (HD) has resulted in significant reductions in symptoms, most individuals continue to have significant hoarding symptoms following treatment. This investigation sought to extend the literature on the behavioral treatments for hoarding by examining (1) group cognitive rehabilitation and exposure/sorting therapy (CREST) and (2) group exposure therapy (ET) for hoarding. Participants in both studies reported significant decreases in hoarding symptom severity from baseline to post-treatment on all primary outcome measures using mixed-effects linear regression models with the intent to treat sample. Participants who received group CREST reported statistically significant reductions in anxiety, depression, and overall severity at post-treatment, while participants who received group ET did not. Results provide preliminary evidence for both group CREST and group ET as effective treatments for hoarding disorder.

INTRODUCTION:
Hoarding disorder (HD) is characterized by a persistent difficulty discarding possessions, combined with the perceived need to save items and distress associated with discarding them regardless of their actual value (American Psychiatric Association 2013). Those difficulties result in the accumulation of possessions that clutter living or work spaces such that activities for which those spaces were intended are precluded. A diagnosis of HD is given if the hoarding behavior or clutter leads to marked distress and/or impairment in functioning (American Psychiatric Association 2013). HD affects approximately 2–6% of the general population (Bulli et al. 2014; Iervolino et al. 2009). In the absence of effective treatment, HD follows a chronic, unremitting course (Ayers et al. 2010; Tolin et al. 2010) that significantly interferes with functioning and diminishes quality of life (Ayers et al. 2012; Saxena et al. 2011). HD is associated with considerable morbidity, including increased rates of comorbid psychopathology (e.g., anxiety and depression); functional interference across social, occupational, and family domains; co-occurring chronic medical conditions; and greater health risks (e.g., risks of falls, fire, poor nutrition; Diefenbach et al. 2013). Clearly, HD represents a significant public health concern that is costly to both the individual and society (Tolin et al. 2008).Cognitive behavioral therapy (CBT) is the most well-studied psychosocial intervention for HD. Based on the cognitive behavioral model of HD (Frost and Hard 1996), CBT is comprised of intervention strategies intended to target hypothesized core maintaining factors, including (1) motivational interviewing to facilitate motivation to change and enhance treatment adherence; (2) graded exposure to discarding possessions as well as non-acquiring through building tolerance to resist urges to acquire new items; (3) cognitive restructuring of distorted or unhelpful thinking patterns and beliefs; and (4) training in developing and maintaining an organizational system to reduce clutter in the home (Steketee and Frost 2014). A recent meta-analysis of 12 HD samples found that CBT resulted in statistically significant and large reductions in HD symptom severity (average Hedges’ g = 0.82; Tolin et al. 2015). However, changes in functional impairment were only moderate (Hedges’ g = 0.52), and rates of clinically significant change ranged from 24 to 43%. Thus, although CBT results in significant improvements in symptoms and functional impairment, most individuals continue to display symptom profiles following treatment that are closer to the HD clinical range compared to the normative range.Cognitive rehabilitation and exposure/sorting therapy (CREST; Ayers et al. 2014, 2017) was developed in response to research demonstrating that neurocognitive impairments are common in adults with HD (Woody et al. 2014). CREST integrates Compensatory Cognitive Training (CCT; Twamley et al. 2012, 2015, 2017) to ameliorate executive functioning deficits characteristic of HD with graded exposure to discarding possessions and resisting urges to acquire. Exposure therapy for hoarding disorder involves exposing
```

### Paper 41/44 — `P-1FC853DFE3`
- **paper_id:** `P-1FC853DFE3`
- **Title:** The prevalence of compulsive hoarding and its association with compulsive buying in a German population-based sample
- **Authors:** Mueller A, Mitchell JE, Crosby RD, Glaesmer H et al. (2009) · **Venue:** Behaviour research and therapy
- **Discipline Hint:** `epidemiology_public_health` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 86 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aims of the study were to estimate the prevalence rate of compulsive hoarding, and to determine the association between compulsive hoarding and compulsive buying in a nationally representative sample of the German population (N = 2307). Compulsive hoarding was assessed with the German version of the Saving Inventory-Revised (SI-R; Frost, R.O., Steketee, G., & Grisham, J. (2004). Measurement of compulsive hoarding: saving inventory-revised. Behaviour Research and Therapy, 42, 1163-1182.). The point prevalence of compulsive hoarding was estimated to be 4.6%. Individuals with compulsive hoarding did not differ significantly from those without compulsive hoarding regarding age, gender, and other sociodemographic characteristics. Significant correlations were found between the compulsive hoarding and the compulsive buying measures. Participants with compulsive hoarding reported a higher propensity to compulsive buying than respondents without hoarding. About two thirds of participants classified as having compulsive hoarding were also defined as suffering from compulsive buying. In summary, these results suggest that compulsive hoarding may be relatively prevalent in Germany and they confirm the close association between compulsive hoarding and compulsive buying through the investigation of a large scale representative sample.
```

### Paper 42/44 — `P-DC0A45C6C1`
- **paper_id:** `P-DC0A45C6C1`
- **Title:** A systematic review and psychometric evaluation of self-report measures for hoarding disorder
- **Authors:** Ong CW, Krafft J, Levin ME, Twohig MP (2021) · **Venue:** Journal of affective disorders
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Hoarding disorder (HD) affects approximately 2.5% of the general population, leads to significant distress and impairment, and is notoriously difficult to treat. The crux of developing effective treatments for HD is our ability to reliably and validly measure relevant constructs in HD to better understand its presentation and, subsequently, formulate appropriate interventions. Methods We identified measures specific to HD and evaluated their psychometric properties using rating criteria formulated by the Consensus-based Standards for the selection of health Measurement INstruments (COSMIN) group. Results The 17 included measures were developed to assess adult and pediatric hoarding severity, functional impairment, and maladaptive processes (e.g., material scrupulosity). The Saving Inventory-Revised, the most widely used measure of HD severity showed the strongest psychometric properties. However, psychometric investigations were generally of poor quality across all measures and results indicated unsatisfactory performance of measures. Limitations The current review excluded non-English measures and ratings inherently contain some element of subjectivity despite use of predetermined criteria and two independent reviewers. Conclusions We suggest that clinical researchers continue to develop and modify measures used to conceptualize and, ultimately, improve treatment for HD.
```

### Paper 43/44 — `P-BC42AE99FE`
- **paper_id:** `P-BC42AE99FE`
- **Title:** Comparison of brain activation patterns during executive function tasks in hoarding disorder and non-hoarding OCD
- **Authors:** Hough CM, Luks TL, Lai K, Vigil O et al. (2016) · **Venue:** Psychiatry research. Neuroimaging
- **Discipline Hint:** `neuroscience_genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `neuroimaging` | **Citations:** 40 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
We examined differences in regional brain activation during tests of executive function in individuals with Hoarding Disorder (HD), Obsessive Compulsive Disorder (OCD), and healthy controls (HC) using functional magnetic resonance imaging (fMRI). Participants completed computerized versions of the Stroop and Go/No-Go task. We found that during the conflict monitoring and response inhibition condition in the Go/No-Go task, individuals with HD had significantly greater activity than controls in the anterior cingulate cortex (ACC) and right dorsolateral prefrontal cortex (DLPFC). HD also exhibited significantly greater right DLPFC activity than OCD. We also observed significant differences in activity between HD and HC and between HD and OCD in regions (ACC, anterior insula, orbitofrontal cortex, and striatum) involved in evaluating stimulus-response-reward associations, or the personal and task-relevant value of stimuli and behavioral responses to stimuli. These results support the hypothesis that individuals with HD have difficulty deciding on the value or task relevance of stimuli, and may perceive an abnormally high risk of negative feedback for difficult or erroneous cognitive behavior.
```

### Paper 44/44 — `P-0624E2AD54`
- **paper_id:** `P-0624E2AD54`
- **Title:** Suicidality in patients with obsessive-compulsive and related disorders (OCRDs): A meta-analysis
- **Authors:** Pellegrini L, Maietti E, Rucci P, Burato S et al. (2021) · **Venue:** Comprehensive psychiatry
- **Discipline Hint:** `psychiatry` | **Track:** `epidemiology_public_health` | **Design Hint:** `meta_analysis` | **Citations:** 29 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Previous meta-analyses showed that OCD is associated with a substantial risk of suicidal behaviours. Conclusive rates of suicidal ideation (current and lifetime) and suicide attempts based on pooled prevalence rates have not so far been calculated using meta-analysis for the other DSM-5 Obsessive-Compulsive and Related Disorders (OCRDs). Objectives This meta-analysis aims to separately calculate the pooled prevalence rates of lifetime suicide attempts and current or lifetime suicidal ideation in BDD, Hoarding Disorder (HD), Skin Picking Disorder (SPD) and Trichotillomania (TTM) and to identify factors associated with increased suicide rates. Methods Our protocol was pre-registered with PROSPERO (CRD42020164395). A systematic review and meta-analysis following PRISMA reporting guidelines was performed by searching in PubMed/Medline, PsycINFO, Web of Science and CINAHL databases from the date of the first available article to April 20th, 2020. Stata version 15 was used for the statistical analysis. Given the small number of studies in TTM and SPD, the two grooming disorders were grouped together. Meta-analyses of proportions based on random effects (Der-Simonian and Laird method) were used to derive the pooled estimates. Results Thirty-eigth studies (N = 4559 participants) were included: 23 for BDD, 8 for HD, 7 for Grooming Disorders. For BDD, the pooled prevalence of lifetime suicide attempts, current and lifetime suicidal ideation was, respectively 35.2% (CI:23.4-47.8), 37.2% (CI:23.8-51.6) and 66.1% (CI:53.5-77.7). For HD, the pooled prevalence of lifetime suicide attempts, current and lifetime suicidal ideation was 24.1% (CI:12.8-37.6), 18.4% (CI:10.2-28.3) and 38.3% (CI:35.0-41.6), respectively. For Grooming Disorders, the pooled prevalence of lifetime suicide attempts and current suicidal ideation were 13.3% (CI:5.9-22.8) and 40.4% (CI:35.7-45.3), respectively (no data available for lifetime suicidal ideation). Conclusions The OCRDs as a group are associated with relatively high rates of suicidal behaviour. Through indirect comparisons, we infer that BDD has the greatest risk. Comorbid substance abuse, possibly reflecting poor underlying impulse control, is associated with higher rates of suicidal behaviour in BDD. Our data emphasize the need for clinicians to consider the risk of suicidal behaviour in the management of patients presenting with all forms of OCRDs.
```
