# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`premenstrual_dysphoric_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/premenstrual_dysphoric_disorder/01_extractions.json`
- **Papers in Packet:** 44 (including 8 scouted landmarks) across 17 disciplines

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

# TARGET DIAGNOSIS: Premenstrual Dysphoric Disorder (`premenstrual_dysphoric_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `mood` | **Prevalence:** ~1.8–5% of menstruating individuals
- **DSM-5-TR:** N94.3 | **ICD-11:** GA34.41 | **HiTOP:** Internalizing (Distress)
- **Summary:** Severe cyclical mood and somatic disturbance during the luteal phase tied to neurosteroid sensitivity; debated across feminist sociology, gynecology, and psychiatry.
- **Total Corpus Surveyed:** 268 works | **Core Packet:** 44 works across 17 disciplines
- **Relevance Mix:** background_conceptual: 1, comorbidity_interface: 2, core_primary: 41
- **Discipline Mix:** Anthropology & Cross-Cultural: 1, Bioethics & Mental Health Law: 1, Clinical Psychology: 4, Cognitive Psychology & Science: 2, Critical Psychiatry: 2, Developmental Psychology: 3, Epidemiology: 4, Genetics & Genomics: 3, History of Psychiatry: 2, Lived Experience & Mad Studies: 1, Neuroscience: 4, Phenomenology: 1, Philosophy of Psychiatry: 1, Psychiatry & Clinical Medicine: 5, Psychopharmacology: 4, Public Health & Policy: 4, Sociology: 2

Write ONLY the valid JSON array to: `outputs/premenstrual_dysphoric_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-DA638D0D4F`
- **paper_id:** `P-DA638D0D4F`
- **Title:** Premenstrual syndrome as a Western culture-specific disorder
- **Authors:** Thomas M. Johnson (1987) · **Venue:** Culture Medicine and Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `anthropology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 169 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Interprets PMS as a standardised cultural idiom expressing conflicting expectations that women be both productive and reproductive. Biopsychological determinants are acknowledged but the condition is said to be best understood socioculturally. Concerns PMS, before the PMDD label.
```

### Paper 2/44 — `P-6CDB8C6EFF`
- **paper_id:** `P-6CDB8C6EFF`
- **Title:** “That Time of Month:” Premenstrual Dysphoric Disorder in the Criminal Law-Another Look
- **Authors:** Langer, Rosanna (2012) · **Venue:** International Journal of Criminology and Sociology
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that women with PMDD should have access to a range of defences that accurately reflect culpability. Compares PMDD with other disordered states affecting capacity and weighs feminist concerns about both invisibility and labelling.
```

### Paper 3/44 — `P-4662BBA1BE`
- **paper_id:** `P-4662BBA1BE`
- **Title:** Medicalising menstruation: the case of Premenstrual Dysphoric Disorder and DSM 5
- **Authors:** Khamlichi, Shimu (2013) · **Venue:** University of East London (DClinPsych thesis)
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `critical_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Explores how premenstrual changes evolved from a normal biological fact into a psychiatric disorder. Argues the literature neglected relational, social, economic, cultural and structural contributors. Unpublished thesis.
```

### Paper 4/44 — `P-A705186EEC`
- **paper_id:** `P-A705186EEC`
- **Title:** Women’s experiences of living with premenstrual dysphoric disorder (PMDD)
- **Authors:** Grant, S. (2026) · **Venue:** City St George's, University of London (doctoral thesis)
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Citation seen only (title page and contents), so findings are not summarised. Unpublished thesis.
```

### Paper 5/44 — `P-55CEF6552C`
- **paper_id:** `P-55CEF6552C`
- **Title:** Suicidality should be considered for inclusion in the diagnostic criteria for PMDD
- **Authors:** Ross, Jaclyn, Schmalenberger, Katja, Eisenlohr-Moul, Tory (2025) · **Venue:** The Lancet Psychiatry
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Argues that suicidality is common enough in PMDD to be investigated for possible inclusion in its criteria, citing patient-survey and meta-analytic evidence.
```

### Paper 6/44 — `P-10D2D38192`
- **paper_id:** `P-10D2D38192`
- **Title:** The biomedical standardization of premenstrual syndrome
- **Authors:** Knaapen, Loes, Weisz, George (2008) · **Venue:** Studies in History and Philosophy of Biological and Biomedical Sciences
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Traces PMS in French, British and American medical literature from 1950 to 2004. Finds that criteria including PMDD became widely accepted for research but transferred poorly to practice, leaving PMDD a contested disease construct.
```

### Paper 7/44 — `P-4D7D162403`
- **paper_id:** `P-4D7D162403`
- **Title:** A Sociological Analysis of Premenstrual Syndrome
- **Authors:** Kreyenbuhl-Gardner, Kathryn M. (2003) · **Venue:** East Tennessee State University (Electronic Theses and Dissertations)
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `sociology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Treats PMS and PMDD alongside hysteria, menopause and culture-bound syndrome in an analysis of medicalisation. Unpublished thesis; only the title page, keywords and contents were seen.
```

### Paper 8/44 — `P-34AB6A83D0`
- **paper_id:** `P-34AB6A83D0`
- **Title:** The Genesis of Premenstrual Syndrome
- **Authors:** Zietal, Bianca (2016) · **Venue:** Arizona State University (master's thesis)
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `history_of_psychiatry` | **Track:** `external_research_scout` | **Design Hint:** `historical` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Follows PMS from its medical 'discovery' (Robert Frank, Katharina Dalton) to official codification, at both scientific and sociocultural levels. Unpublished thesis.
```

### Paper 9/44 — `P-FD9B0498AB`
- **paper_id:** `P-FD9B0498AB`
- **Title:** Concepts of Disease and Health (Stanford Encyclopedia of Philosophy)
- **Authors:** Murphy, Dominic (2008) · **Venue:** Stanford Encyclopedia of Philosophy
- **Relevance (Agent 2.5):** `background_conceptual` (62.0/100 — Foundational SEP philosophy of psychiatric nosology reference)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `philosophy_epistemology` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
1. Introduction

Doctors are called on to deal with many states of affairs. Not all of
them, on any theory, are diseases. A doctor who prescribes
contraceptives or performs an abortion, for example, is not treating a
disease. Some women cannot risk pregnancy for health reasons, and
historically both pregnancy and childbirth have been major killers.
Nevertheless,they are not disease states, and modern women typically
use contraception or abortion in the service of autonomy and control
over their lives. In addition, it is very difficult to find a
philosophically or scientifically interesting cleavage between
diseases and other complaints (Reznek 1987, 71–73).

One dominant strand in modern medicine sees a disease as essentially a
process that recurs across individuals in slightly different forms: a
disease is an abstract kind that is realized in different ways (Carter
2003: Whitbeck 1977). But since a disease is a biological insult,
distinguishing it from injury is very difficult. Perhaps injuries are
not processes in the relevant sense but events. This essay assumes
that the conceptual issues raised by illnesses, injuries and other
medical conditions are similar enough to let us put this demarcation
problem aside. Disability is another important and neglected topic in
health and well-being. It will be addressed here only slightly, since
the contemporary debates on disease and disability tend to go on in
isolation from each other. Only rarely do authors such as Glackin
(2010) tackle both. It is worth noting, though, that the disability
debate is typically framed in a way that closely resembles the debate
over disease. Medical model adherents judge disability to be the
product of a functional impairment or failure in human physiology.
This resembles what will be called below the naturalistic model of
disease, at least as regards assessment of bodily impairment. It
contends that people with disabilities, like people with diseases, are
rendered worse off in virtue of these functional impairments, and the
explanatory burden of their disadvantage is borne chiefly by the
failure of their physiology or psychology to perform a natural
function. A concept of disability as dysfunction has been resisted by
rival pictures of disability that have made headway in recent
decades.

According to the rival “social model”, disability is not a
departure from normal or healthy human functioning which makes an
atypical condition a “bad difference” from the norm;
rather it is a “mere difference” (Barnes 2016). Although
disabilities may make people worse off in general, this is due to the
way society is set up, rather than any physical impairment. Disability
in itself is just variation, analogous to features like sexuality,
gender and race. The social model was pushed by disability activists
who defined disability as “the disadvantage or restriction of
activity caused by a contemporary social organisation which takes
little or no account of people who have physical impairments and thus
excludes them from participation in the mainstream of social
activities” (UPIAS 1975, quoted in Shakespeare 2010). The
scientific basis for this position appeals to the idea that “the
partitioning of human variation into the normal versus the abnormal
has no firmer footing than the partitioning into races. Diversity of
function is a fact of biology” (Amundson 2000, p. 34). The
resulting partition, it is held, is a reflection of social norms
rather than underlying physical impairments. This position resembles
what will here be termed the constructivist position with regard to
health.

Health has received less philosophical attention than disease, and
this essay will correspondingly have less to say about it. The
conceptual terrain in the case of health is a little more complex than
that of disease; one way of thinking about health says that it is just
the absence of disease, so if disease is biological malfunction or
abnormality, it follows that a healthy person is someone whose
biological systems are all in order. But another way of looking at
health insists that it is not just the absence of disease but the
presence of something more; a positive state. The constitut
```

### Paper 10/44 — `P-62637CD20E`
- **paper_id:** `P-62637CD20E`
- **Title:** Diagnosing and treating premenstrual syndrome in five western nations
- **Authors:** Weisz G, Knaapen L (2009) · **Venue:** Social science & medicine (1982)
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `sociology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Premenstrual syndrome (PMS) and its derivative Premenstrual Dysphoric Disorder (PMDD) are controversial medical diagnoses. On one hand they are ubiquitous in English-language cultures; on the other they are for many emblematic of unnecessary medicalization of natural physiological processes. In this paper, we use data produced by IMS, a health care information and research firm, to analyze office-based medical practice related to PMS/PMDD in five countries. We come to several conclusions: 1. Relatively few doctors in any country diagnose women as suffering from PMS/PMDD, despite significant national variations in frequency of diagnosis; 2. Women diagnosed with this condition are usually prescribed a medication no matter what kind of specialist they see; and 3. In North America and the UK, practitioners generally follow USA practice guidelines which favour use of anti-depressive drugs like SSRIs but this is not the case in France and Germany which exhibit unique prescription patterns. In France hormonal treatment and analgesics dominate; in Germany the plant extract Vitex agnus-castus, considered an alternative therapy in much of the English-speaking world, is most common. We go on to discuss the relevance of these conclusions to discussions of variations in medical practices, to the existing PMS literature that claims high rates of prevalence for this condition, and to recent studies of "demedicalization" in certain domains.
```

### Paper 11/44 — `P-5B7A7D0E24`
- **paper_id:** `P-5B7A7D0E24`
- **Title:** Women's experiences of receiving a diagnosis of premenstrual dysphoric disorder: a qualitative investigation
- **Authors:** Osborn E, Wittkowski A, Brooks J, Briggs PE et al. (2020) · **Venue:** BMC women's health
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 51 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Premenstrual dysphoric disorder (PMDD) is a complex and disabling condition that affects women of reproductive age, characterised by severe physical and psychological symptoms that occur cyclically and remit following the onset of menses. As the psychological nature and consequences of PMDD often seem indistinguishable from symptoms of other mental health difficulties, this condition presents distinct diagnostic challenges for healthcare professionals. Therefore, this study aimed to explore women's experiences of both having PMDD and of receiving this diagnosis. Methods Participant recruitment took place in the United Kingdom during 2018. Seventeen women who had been diagnosed with PMDD by a medical specialist and met the clinical criteria for PMDD on the premenstrual symptoms screening tool were interviewed. The data from these semi-structured interviews were audio-recorded, transcribed and inductively analysed using reflexive thematic analysis. Results Twelve subthemes were identified and organised around four main themes: (1) A broken woman, (2) Misdiagnosis and the lost decades, (3) A life transformed and (4) Negotiating the aftermath. Conclusions The findings of this study highlight the critical importance of the accurate and timely detection of PMDD, with the aim of preventing women from experiencing severe and prolonged psychological distress. In order to achieve this, there needs to be a greater understanding and awareness of PMDD within both the medical and lay communities, alongside training for healthcare practitioners in PMDD assessment.
```

### Paper 12/44 — `P-DF030C6BE9`
- **paper_id:** `P-DF030C6BE9`
- **Title:** Suicidal Risk in Women with Premenstrual Syndrome and Premenstrual Dysphoric Disorder: A Systematic Review and Meta-Analysis
- **Authors:** Prasad D, Wollenhaupt-Aguiar B, Kidd KN, de Azevedo Cardoso T et al. (2021) · **Venue:** Journal of women's health (2002)
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 71 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose: Women with premenstrual dysphoric disorder (PMDD) and premenstrual syndrome (PMS) experience substantial functional impairment and decreased quality of life. While previous research has highlighted a relationship between premenstrual disturbances and suicide risk, no meta-analysis has been conducted to quantitatively assess the findings. Methods: A systematic review and meta-analysis was conducted by searching the literature in three databases (Pubmed, PsycINFO, and EMBASE) on July 15, 2020. Studies that assessed the relationship between suicidality (attempt, ideation, and/or plan) and premenstrual disturbance (PMDD, PMS, and/or premenstrual symptoms) were included. Results: Thirteen studies were included in the qualitative review ( n = 10 included in meta-analysis). Results revealed that women with PMDD are almost seven times at higher risk of suicide attempt (OR: 6.97; 95% CI: 2.98-16.29, p p p = 0.03), but not for suicide attempt (OR: 1.85; 95% CI: 0.77 to -4.46, p = 0.17). Conclusions: Women with PMDD and PMS are at higher risk of suicidality compared with women without premenstrual disturbances. These findings support routine suicidal risk assessments for women who suffer from moderate-to-severe premenstrual disturbance. Furthermore, psychosocial treatments for women diagnosed with PMS/PMDD should consider and target suicidality to minimize risk and improve well-being.
```

### Paper 13/44 — `P-BD9FAAC1B5`
- **paper_id:** `P-BD9FAAC1B5`
- **Title:** Prevalence, phenomenology and personality characteristics of premenstrual dysphoric disorder among female students at Zagazig University, Egypt
- **Authors:** Eldeeb SM, Eladl AM, Elshabrawy A, Youssef AM et al. (2021) · **Venue:** African journal of primary health care & family medicine
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 14 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
BackgroundPremenstrual dysphoric disorder (PMDD) is a female psychiatric disorder affecting the behaviour, cognitive abilities, mental health status and academic performance of female students. It includes: mood symptoms, behaviour symptoms and physical symptoms.AimTo assess phenomenology, measure the prevalence of PMDD among university students and assess the relationship between PMDD and socio-demographic and personality characteristics.SettingThis study was conducted at Zagazig University, Sharqia Governorate, Egypt.MethodsA cross-sectional study was conducted from September 2020 to December 2020. It included 755 university students. They filled several questionnaires covering Diagnostic and Statistical Manual of Disorders (DSM-5) criteria to diagnose PMDD, socio-demographic, menstrual factors, physical activity and personality traits.ResultsPremenstrual dysphoric disorder was found in 159 out of 755 students (21.1%). Overall, the most frequently reported premenstrual symptoms were overeating/food cravings (84.2%), fatigue/lack of energy (83.6%), depressed mood/hopelessness (82.0%) and hypersomnia (78.9%). Binary logistic regression model revealed that significantly related PMDD risk factors include: being a medical student, having a duration of menstrual bleeding ≥ 7 days, the average length of one cycle ˂ 28 days, high menstrual blood loss, presence of dysmenorrhea and positive family history of premenstrual syndrome (sister/mother). Regarding personality traits, low extroversion and agreeableness, and high neuroticism were also significant PMDD risk factors.ConclusionPrevalence of PMDD was high among university students, especially medical students, and it can have a detrimental effect on both academic life and educational accomplishments, quality of life and daily living activities.

INTRODUCTION:
Premenstrual dysphoric disorder (PMDD) is also referred to as late luteal phase dysphoric disorder. Mood symptoms, behaviour symptoms and physical symptoms are involved in the syndrome. This pattern of symptoms is seen during the menstrual cycle at a particular moment, and for a while, between menstrual cycles, the symptoms resolve. In female students in higher education institutions, it is one of the most common problems that has negatively affected academic performance and professional and interpersonal relationships.1Mental health problems that result from or are associated with menstruation are critical gender-related mental health disorders in women. Especially in the luteal phase, menstrual changes are linked to various cognitive, behavioural and psychological symptoms called premenstrual symptoms.2While premenstrual syndrome (PMS) generally refers to any somatic or psychological symptoms that affect functioning, PMDD is a newly recognised psychiatric disorder that affects 1%–8% of women, often conceptually placed at the extreme end of premenstrual symptom severity.3 Premenstrual dysphoric disorder has strict diagnostic criteria implemented in the Diagnostic and Statistical Manual (DSM-5) of the American Psychiatric Association in 2013.4While the etiology remains unknown, some studies have suggested that premenstrual problems are bio-psycho-social.5 There is general agreement that premenstrual symptoms may occur because of increased sensitivity of the central nervous system to menstrual cycle related hormonal fluctuations.6Concerning psychological factors, some studies have suggested that PMDD is associated with personality characteristics. Elevations of specific personality dimensions, such as harm-avoidance and novelty-seeking, neuroticism and perfectionism, have been reported to harm existing severe premenstrual changes.7University students are at an age when there is a lack of psychological and social capacity to manage their daily stressors. They strive for higher academic achievement to secure better jobs and satisfy their own needs for realisation. At the same time, they lack resources and are burdened by psychological and social demands for example self-esteem and social support (friends and family).8 However, university students do not seek psychological or social assistance for fear of stigma. Per
```

### Paper 14/44 — `P-495B6148AD`
- **paper_id:** `P-495B6148AD`
- **Title:** Cognition, The Menstrual Cycle, and Premenstrual Disorders: A Review
- **Authors:** Le J, Thomas N, Gurvich C (2020) · **Venue:** Brain sciences
- **Relevance (Agent 2.5):** `core_primary` (76.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 95 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Sex hormones, such as estrogens, progesterone, and testosterone, have a significant influence on brain, behavior, and cognitive functioning. The menstrual cycle has been a convenient model to examine how subtle fluctuations of these hormones can relate to emotional and cognitive functioning. The aim of the current paper is to provide a narrative review of studies investigating cognitive functioning in association with the menstrual cycle in biological females, with a focus on studies that have investigated cognitive functioning across the menstrual cycle in females with premenstrual mood disorders, such as premenstrual syndrome (PMS) and premenstrual dysphoric disorder (PMDD). In line with previous reviews, the current review concluded that there is a lack of consistent findings regarding cognitive functioning across the menstrual cycle. Most studies focused on changes in levels of blood estrogen, and neglected to explore the role of other hormones, such as progesterone, on cognitive functioning. Cognitive research involving premenstrual disorders is in its infancy, and it remains unclear whether any cognitive disturbances that are identified may be attributed to negative experience of mood and psychological symptoms or be a more direct effect of hormonal dysregulation or sensitivity. Suggestions for future research are provided.
```

### Paper 15/44 — `P-2DABBEEAFD`
- **paper_id:** `P-2DABBEEAFD`
- **Title:** Allopregnanolone in premenstrual dysphoric disorder (PMDD): Evidence for dysregulated sensitivity to GABA-A receptor modulating neuroactive steroids across the menstrual cycle
- **Authors:** Hantsoo L, Epperson CN (2020) · **Venue:** Neurobiology of stress
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `philosophical_conceptual` | **Citations:** 119 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Premenstrual dysphoric disorder (PMDD) is a severe mood disorder with core symptoms (affective lability, irritability, depressed mood, anxiety) and increased sensitivity to stress occurring in the luteal phase of the menstrual cycle. PMDD can be conceptualized as a disorder of suboptimal sensitivity to neuroactive steroid hormones (NASs). In this review, we describe the role of the NAS allopregnanolone (ALLO), a positive allosteric modulator of the GABA A receptor (GABA A -R), in PMDD's pathophysiology. We review evidence of impaired interaction between ALLO and GABA A -Rs in terms of affective symptom expression, with evidence from rodent and human studies. We discuss evidence of increased luteal phase stress sensitivity as a result of poor ALLO-GABA control of the HPA axis. Finally, we describe how treatments such as selective serotonin reuptake inhibitors (SSRIs) and new drugs targeting GABA A -Rs provide evidence for impaired ALLO-GABA function in PMDD. In sum, the literature supports the hypothesis that PMDD pathophysiology is rooted in impaired GABA A -R response to dynamic ALLO fluctuations across the menstrual cycle, manifesting in affective symptoms and poor regulation of physiologic stress response.
```

### Paper 16/44 — `P-FDDF23BBA0`
- **paper_id:** `P-FDDF23BBA0`
- **Title:** The Influence of Depression on Biased Diagnosis of Premenstrual Syndrome and Premenstrual Dysphoric Disorder by the PSST Inventory
- **Authors:** Śliwerski A, Koszałkowska K (2021) · **Venue:** Life (Basel, Switzerland)
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `critical_psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 6 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
The diagnosis of premenstrual syndrome (PMS) and premenstrual dysphoric disorder (PMDD) poses a challenge for clinicians due to the overdiagnosis of retrospective methods and overlapping symptoms with depression. The present study utilized an Item Response Theory analysis to examine the predictive utility of the Premenstrual Symptom Screening Tool (PSST) in women with and without depression. Two hundred and fifteen women aged 20–35 completed the PSST, a daily symptom calendar, SCID-I, and CES-D for two consecutive menstrual cycles. PSST items: fatigue, depressed mood, feeling overwhelmed, anxiety/tension, and decreased interest in everyday activities were the best predictors of PMS. Unlike the daily symptom ratings, the PSST over-diagnosed PMS/PMDD in the depressed group but not in the group of women without PMS/PMDD. While diagnosing premenstrual disorders, clinicians should be aware that a retrospective diagnosis with PSST can be more sensitive to mood disorders and cycle phases than a prospective diagnosis with a daily symptoms calendar.

1. INTRODUCTION:
The term premenstrual syndrome (PMS) refers to a group of recurrent physical and psychological symptoms that occur during the luteal phase of the menstrual cycle and subside at the beginning of or during the menstrual period, affecting between 30% and 80% of reproductive-aged women [1,2]. The core symptoms of PMS identified in prospective daily ratings in a large sample of women included anxiety/tension, mood swings, aches, food cravings, cramps, and decreased interest in activities [3]. The presence of emotional symptoms is not crucial for the diagnosis of PMS, which can be solely based on physical symptomatology if it is burdensome enough to cause functional impairment [4]. Although many common physical, behavioral, and emotional symptoms have been recognized through empirical observations made from women’s daily rating of symptoms, there is still no unified and standardized list of criteria for PMS [1].Premenstrual Dysphoric Disorder (PMDD) is often described as a severe form of PMS in which affective symptomatology is pronounced, leading to a significant interference with women’s quality of life [5]. PMDD is recognized as a separate category of affective disorders in the 5th edition of the Diagnostic and Statistical Manual of Mental Disorders [6] and, thus, has become much more standardized and precisely defined than PMS [7]. PMDD is characterized by marked affective, cognitive, and physical symptoms that occur repeatedly before menstruation and remit at the onset of, or shortly after, menses. PMDD is differentiated from PMS by the severity of the symptoms, as well as the requirement that they cause significant distress or impairment, interfering with one’s activity at work, school, or social/family life [6]. It is estimated that PMDD affects around 3–5% of women of reproductive age [8], but a diagnosis made by strict application of the DSM criteria decreases that number to 1 to 2% [6,9].Many different assessment tools can be used to determine the extent to which women suffer from premenstrual symptoms, including both prospective, self-administered calendars and retrospective screening tools used by clinicians [5]. Among the most commonly used are the Calendar of Premenstrual Experiences [10], Daily Record of Severity of Problems [11], and Premenstrual Symptoms Screening Tool [12].Despite the fact that both PMS and PMDD have long been recognized in the medical and psychological literature, their diagnosis poses a challenge for clinicians and health professionals for various reasons. Notably, many women who experience clinically significant premenstrual symptoms do not meet the full diagnostic criteria of PMDD and end up underrecognized [13,14]. Moreover, issues with the under- and overestimation of premenstrual disorders may also depend on the diagnostic tools used in the diagnostic process. Comparisons between a prospective, self-administered questionnaire (DRSP) and a retrospective screening tool (PSST) revealed that the PSST overestimated the diagnosis of PMDD, while the diagnosis of PMS was underreported. Moreover, the diagnosis of PMS was higher in t
```

### Paper 17/44 — `P-7D64557BED`
- **paper_id:** `P-7D64557BED`
- **Title:** Premenstrual syndrome and premenstrual dysphoric disorder in adolescents
- **Authors:** Itriyeva K (2022) · **Venue:** Current problems in pediatric and adolescent health care
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `review_or_commentary` | **Citations:** 44 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Premenstrual syndrome (PMS) and premenstrual dysphoric disorder (PMDD) represent two premenstrual disorders characterized by physical and psychological symptoms that occur in the luteal phase of the menstrual cycle, prior to the onset of menses, and have a negative impact on the psychosocial functioning of affected individuals. PMS, more common than PMDD, affects 20-40% of menstruating women, with common symptoms including fatigue, irritability, mood swings, depression, abdominal bloating, breast tenderness, acne, changes in appetite and food cravings. PMDD, affecting a smaller percentage of women, is characterized by more severe symptoms and is listed as a depressive disorder in the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition (DSM-5). While the pathophysiology of these premenstrual disorders remains unclear, it has been hypothesized that sensitivity to hormonal fluctuations during the luteal phase of the menstrual cycle, abnormal serotonergic activity, and aberrations in progesterone and the neurotransmitter gamma aminobutyric acid (GABA) may all play a role in these disorders. Treatment of PMS and PMDD is focused on alleviation of symptoms and improvement of functioning and quality of life for affected individuals. The treatment of severe PMS and PMDD typically requires pharmacologic therapy with selective serotonin reuptake inhibitors (SSRIs), oral contraceptive pills (OCPs), gonadotropin-releasing hormone (GnRH) agonists, and non-contraceptive estrogen formulations. Non-pharmacologic treatment with diet, exercise, cognitive behavioral therapy (CBT), certain vitamin and herbal supplements, and acupuncture may additionally be effective for some individuals.
```

### Paper 18/44 — `P-1069C12D57`
- **paper_id:** `P-1069C12D57`
- **Title:** Epigenetic intersection of BDNF Val66Met genotype with premenstrual dysphoric disorder transcriptome in a cross-species model of estradiol add-back
- **Authors:** Marrocco J, Einhorn NR, Petty GH, Li H et al. (2020) · **Venue:** Molecular psychiatry
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Premenstrual dysphoric disorder (PMDD) affects over 5% of women, with symptoms similar to anxiety and major depression, and is associated with differential sensitivity to circulating ovarian hormones. Little is known about the genetic and epigenetic factors that increase the risk to develop PMDD. We report that 17β-estradiol (E2) affects the behavior and the epigenome in a mouse model carrying a single-nucleotide polymorphism of the brain-derived neurotrophic factor gene (BDNF Val66Met), in a way that recapitulates the hallmarks of PMDD. Ovariectomized mice heterozygous for the BDNF Met allele (Het-Met) and their matched wild-type (WT) mice were administered estradiol or vehicle in drinking water for 6 weeks. Using the open field and the splash test, we show that E2 add-back induces anxiety-like and depression-like behavior in Het-Met mice, but not in WT mice. RNA-seq of the ventral hippocampus (vHpc) highlights that E2-dependent gene expression is markedly different between WT mice and Het-Met mice. Through a comparative whole-genome RNA-seq analysis between mouse vHpc and lymphoblastoid cell line cultures from control women and women with PMDD, we discovered common epigenetic biomarkers that transcend species and cell types. Those genes include epigenetic modifiers of the ESC/E(Z) complex, an effector of response to ovarian steroids. Although the BDNF Met genotype intersects the behavioral and transcriptional traits of women with PMDD, we suggest that these similarities speak to the epigenetic factors by which ovarian steroids produce negative behavioral effects.
```

### Paper 19/44 — `P-4F98789D19`
- **paper_id:** `P-4F98789D19`
- **Title:** The prevalence of premenstrual dysphoric disorder: Systematic review and meta-analysis
- **Authors:** Reilly TJ, Patel S, Unachukwu IC, Knox CL et al. (2024) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 100 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Premenstrual dysphoric disorder is characterised by symptoms confined to the premenstrual phase of the menstrual cycle. Confirmed diagnosis requires prospective monitoring of symptoms over two cycles, otherwise the diagnosis is provisional. We aimed to measure the point prevalence of premenstrual dysphoric disorder. Methods We searched for studies of prevalence using MEDLINE, EMBASE, PsycINFO and PubMed. For each study, the total sample size and number of cases were extracted. The prevalence across studies was calculated using random effects meta-analysis with a generalised linear mixed model. Potential sources of heterogeneity were explored by meta-regression and subgroup analyses. Pre-registration was with PROSPERO (CRD42021249249). Results 44 studies with 48 independent samples met inclusion criteria, consisting of 50,659 participants. The pooled prevalence was 3.2 % (95 % confidence intervals: 1.7 %-5.9 %) for confirmed and 7.7 % (95 % confidence intervals: 5.3 %-11.0 %) for provisional diagnosis. There was high heterogeneity across all studies (I 2 = 99 %). Sources of heterogeneity identified by meta-regression were continent of sample (p 2 = 26 %). Limitations A small number of included studies used full DSM criteria in community settings. Conclusions The point prevalence of premenstrual dysphoric disorder using confirmed diagnosis is lower compared with provisional diagnosis. Studies relying on provisional diagnosis are likely to produce artificially high prevalence rates.
```

### Paper 20/44 — `P-09539D1803`
- **paper_id:** `P-09539D1803`
- **Title:** Management of Premenstrual Dysphoric Disorder: A Scoping Review
- **Authors:** Carlini SV, Lanza di Scalea T, McNally ST, Lester J et al. (2022) · **Venue:** International journal of women's health
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `social_cultural_historical` | **Design Hint:** `systematic_review` | **Citations:** 33 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
AbstractPremenstrual dysphoric disorder (PMDD) and premenstrual syndrome (PMS) refer to physical, cognitive, or affective symptoms that arise in the late luteal phase and remit with menses. The present work is a clinically focused scoping review of the last twenty years of research on treatment for these disorders. A search of key terms using the PubMed/Medline, the Cochrane Library, Embase, and Web of Science databases was performed, and 194 studies of adult women met initial inclusion criteria for review. Research studies concerning medications, pharmacological and non-pharmacological complementary and alternative medicine treatments, and surgical interventions with the most available evidence were appraised and summarized. The most high-quality evidence can be found for the use of selective serotonin reuptake inhibitors (SSRIs) and combined oral contraceptives (COCs), with gonadotropin releasing hormone (GnRH) agonists and surgical interventions showing efficacy for refractory cases. While there is some evidence of the efficacy of alternative and complementary medicine treatments such as nutraceuticals, acupuncture, and yoga, variability in quality and methods of studies must be taken into account.

INTRODUCTION:
A subset of women experience physical, cognitive, or affective symptoms in the luteal phase of the menstrual cycle that range from mild to severe and disabling.1 Initially described as “premenstrual tension” in the 1930s,2 further observation of common symptoms led to changes in the accepted clinical definition and the use of the new term “premenstrual syndrome” in the 1950s.3 Premenstrual syndrome (PMS) was initially argued to be culturally bound,4 however, epidemiological data have demonstrated that the experience of clinically significant premenstrual symptoms is a phenomenon affecting girls and women globally and in various cultural settings.5 In the past several decades, efforts to establish more rigorous and clearly defined standards of severe premenstrual symptoms have given rise to the additional term premenstrual dysphoric disorder (PMDD), first established by the Diagnostic and Statistical Manual of Mental Disorders 4th edition.6DiagnosisThere has been considerable debate as well as heterogeneity in guidelines across disciplines regarding the appropriate diagnostic criteria for syndromes of clinically significant premenstrual symptoms. The International Society for the Study of Premenstrual Disorders (ISPMD) is an international consensus group that undertook the task of consolidating expert opinion into operational diagnostic, research, and management guidelines.7,8 The ISPMD describes a spectrum of premenstrual disorders (PMDs) including core and variant PMDs.7 Variant PMDs include premenstrual exacerbations of underlying psychiatric disorders, symptoms occurring in response to exogenous progesterone administration, symptoms arising from ovarian activity other than ovulation, and symptoms arising from ovarian activity although menstruation has been suppressed.7 Core PMDs, the topic of the present paper, are defined as the psychological or somatic symptoms that: 1) arise in the 14 day luteal phase; 2) affect normal daily functioning, affect school, work, or interpersonal relationships, or cause significant distress; and 3) and resolve with the onset of menstruation (Table 1).7 Both PMS and PMDD are considered core PMDs. Table 1Diagnosis of Premenstrual Dysphoric DisorderDiagnostic and Statistical Manual of Mental Disorders, Fifth Edition: Premenstrual Dysphoric Disorder1A. In the majority of menstrual cycles, at least five symptoms must be present in the final week before onset of menses, start to improve within few days after onset of menses, and become minimal or absent in week postmenses.B. One (or more) of the following symptoms must be present:1. Marked affective lability (eg, mood swings; feeling suddenly sad or tearful or increased sensitivity to rejection).2. Marked irritability or anger or increased interpersonal conflicts.3. Marked depressed mood, feelings of hopelessness, or self-deprecating thoughts.4. Marked anxiety, tension, and/or feelings of being “keyed up”, or “on edge”.C.
```

### Paper 21/44 — `P-49129ECDFE`
- **paper_id:** `P-49129ECDFE`
- **Title:** Premenstrual Syndrome Diagnosis: A Comparative Study between the Daily Record of Severity of Problems (DRSP) and the Premenstrual Symptoms Screening Tool (PSST)
- **Authors:** Henz A, Ferreira CF, Oderich CL, Gallon CW et al. (2018) · **Venue:** Revista brasileira de ginecologia e obstetricia : revista da Federacao Brasileira das Sociedades de Ginecologia e Obstetricia
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `public_health` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 56 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Objective To validate the premenstrual symptoms screening tool (PSST) in relation to the daily record of severity of problems (DRSP) for premenstrual syndrome (PMS) and premenstrual dysphoric disorder (PMDD) diagnoses.Methods A cross-sectional study with 127 women (20–45 years) with PMS complaints. The women were evaluated in terms of weight, height and body mass index (BMI). After using the primary care evaluation of mental disorders (PRIME-MD) questionnaire to exclude the diagnosis of depression, the PSST was completed and the women were instructed to fill out the DRSP for two consecutive menstrual cycles. The agreement between the two questionnaires was assessed by the Kappa (k) and the prevalence-adjusted, bias-adjusted kappa (PABAK) values.Results Two-hundred and eighty-two women met the eligibility criteria and answered the PSST. The DRSP was completed for two cycles by 127 women. The percentages of women with PMS and PMDD diagnoses by the DRSP were 74.8% and 3.9% respectively; by PSST, the percentages were41.7% and 34.6% respectively. The number of patients considered “normal” (with symptoms below the threshold for the diagnosis of PMS) was similar in both questionnaires. There was no agreement (Kappa = 0.12) in the results of PMS/ PMDD diagnosis (the PABAK coefficient confirmed this result = 0.39). The PSST had a high sensitivity (79%) and a low specificity (33.3%) for PMS/PMDD diagnosis.Conclusion The PSST should be considered a diagnostic screening tool. Positive PMS/PMDD cases by PSST should be further evaluated by DRSP to confirm the diagnosis.

INTRODUCTION:
Premenstrual syndrome (PMS) is defined as a recurring pattern of symptoms that occur during the premenstrual phase and decline soon after the start of menses.1 It is characterized by physical, affective, and behavioral symptoms that significantly impair the daily lives of women, including work and personal activities, during the luteal phase and spontaneously resolve within a few days of the onset of menstruation.2 About 50–80% of women report that they experience at least some PMS symptoms during the premenstrual phase, and the condition occurs in approximately 30–40% of reproductive females that report symptoms of PMS, who end up requiring some type of treatment or better attention.1 2 3 4 5 6 7 8 Women with severe symptoms, including at least one disabling affective symptom, to the extent of causing marked functional impairment are classified as having premenstrual dysphoric disorder (PMDD). It is estimated that PMDD affects from 3–8% of menstruating women.9 The symptoms of PMS can be very similar to those of other diseases, such as depression and anxiety crisis, among others; therefore, an accurate prospective evaluation of the symptoms is required to make the diagnosis. The International Society for Premenstrual Disorders (ISPMD) recommends that the diagnosis is only confirmed after reviewing the data recorded for 2 consecutive menstrual cycles.10 The use of structured questionnaires is established, and several validated diagnostic techniques are available. The most accepted and widely used system is the daily record of severity problems (DRSP), a prospective, self-administered questionnaire. To use the DRSP as a diagnostic tool for PMS, it is necessary that the patient fills it for at least two consecutive menstrual cycles. However, this requirement limits this practical applicability in the day-to-day care of patients with premenstrual symptoms.11 12 13 The premenstrual symptoms screening tool (PSST) is a retrospective questionnaire completed during clinical consultation with the patient. It is a screening tool used to identify women who suffer from severe PMS/PMDD.14 It is less time-consuming and more practical than two cycles of prospective charting. However, the retrospective assessment of symptoms has limited value and requires validation against an established prospective technique, such as the DRSP.11 Based on these considerations, the aim of this study was to validate the PSST in relation to the DRSP for the diagnosis of PMS and PMDD.

METHODS:
The selected women read and signed the informed consent, which was approved by the Commit
```

### Paper 22/44 — `P-CEC771A226`
- **paper_id:** `P-CEC771A226`
- **Title:** Suicidality in women with Premenstrual Dysphoric Disorder: a systematic literature review
- **Authors:** Osborn E, Brooks J, O'Brien PMS, Wittkowski A (2021) · **Venue:** Archives of women's mental health
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 48 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Previous research has identified how menstruation is an important factor in both attempted and completed suicides for women. The purpose of this review was to outline (a) the risk profile for suicidality in women who were identified to experience Premenstrual Dysphoric Disorder (PMDD), a condition characterized by severe physical and psychological changes that occur during the luteal menstrual phase, and (b) the implications of these findings for clinical practice. A systematic literature review was conducted using five databases to identify any peer-reviewed articles published between 1989 and 2019. Ten papers eligible for inclusion were identified: three pertaining to suicide cognitions, five to suicide attempts and two to both cognitions and attempts. Findings showed that suicidal thoughts, ideation, plans and attempts were strongly associated with experiences of PMDD and that these findings were independent of psychiatric co-morbidities. However, women with PMDD did not present with more severe risk profiles for suicide attempts (in terms of frequency, impulsivity and lethality) or make more frequent attempts during the luteal menstrual phase compared with suicide attempters without PMDD. Women with PMDD should be considered a high risk group for suicidality; thus, identifying and treating symptoms are vital in reducing suicide attempts. Implications for clinical practice are outlined in the discussion.
```

### Paper 23/44 — `P-CA354A73FC`
- **paper_id:** `P-CA354A73FC`
- **Title:** Suicidality in patients with premenstrual dysphoric disorder-A systematic review and meta-analysis
- **Authors:** Yan H, Ding Y, Guo W (2021) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Whether premenstrual dysphoric disorder (PMDD) is correlated with the risk of suicidality and the extent of its effect on suicidality are unclear. The present study was conducted to elucidate the association between PMDD and suicidality from relevant studies. Methods Four electronic databases, namely, Scopus, Embase, PubMed, and Web of Science, were searched from inception to November 15, 2020. Quality assessment, data synthesis, and sensitivity analysis were performed on the included studies. Results Six studies with 8 532 participants were included in this meta-analysis. PMDD was associated with an increased risk of suicidal ideation (odds ratio [OR]=2.34, 95% confidence interval [CI]=1.50-3.18, I 2 =0.0%, p=0.99, k=4). Patients with PMDD had a greater risk of experiencing suicide attempt (OR=2.13, 95% CI=1.05-3.21, I 2 =0.0%, p=0.81, k=5). PMDD was associated with an increased risk of suicidal plan (OR=2.24, 95% CI=1.03-3.45, I 2 =0.0%, p=0.96, k=2). Limitations The diagnosis of PMDD should be considered "provisional" in all the included studies. Conclusions Among PMDD sufferers there would be a group of particularly suicidal women. Clinicians who treat patients with PMDD should be vigilant for signs of suicidal ideation and behavior to implement better treatment and preventive measures.
```

### Paper 24/44 — `P-5B6C895325`
- **paper_id:** `P-5B6C895325`
- **Title:** Facial emotion discrimination across the menstrual cycle in women with premenstrual dysphoric disorder (PMDD) and controls
- **Authors:** Rubinow DR, Smith MJ, Schenkel LA, Schmidt PJ et al. (2007) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `cognitive_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Depressed patients show mood-congruent errors in the identification of emotion in facial expressions. Errors consist of impaired performance (recognition errors) and negative bias (seeing faces as sadder than they are). This abnormal processing may both reflect and contribute to the negative affective state. In this study, we administered an emotional recognition in facial expression task to women with premenstrual dysphoric disorder (PMDD) to determine whether processing errors similar to those in depression were present and whether they were confined to the luteal phase (i.e., state dependent). Methods The Facial Discrimination Task (FDT) was administered in the follicular and luteal phases to women with PMDD (n=28) and asymptomatic controls (n=27). Results ANOVA with repeated measures identified significantly increased negative judgments (both performance errors and bias) in women with PMDD during the luteal phase (more neutral to sad misjudgments and higher negative bias index) as well as impaired "specificity" of judgments [an inability to discriminate neutral from emotional stimuli] (diagnosis by phase interactions, p Limitations The levels of significance obtained were modest and would not withstand correction for multiple comparisons. Conclusion Women with PMDD display a luteal phase-dependent impairment (negative bias) in the processing of non-verbal affective information. This negative bias may contribute to the generation of negative mood states during the luteal phase and could suggest the presence of dysfunction in those brain regions whose coordinated activity mediates the recognition of emotion in facial expression.
```

### Paper 25/44 — `P-55AB253C87`
- **paper_id:** `P-55AB253C87`
- **Title:** Neuroimaging premenstrual dysphoric disorder: A systematic and critical review
- **Authors:** Dubol M, Epperson CN, Lanzenberger R, Sundström-Poromaa I et al. (2020) · **Venue:** Frontiers in neuroendocrinology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 59 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Endocrine organizational and activational influences on cognitive and affective circuits are likely critical to the development of premenstrual dysphoric disorder (PMDD), a sex-specific hormone-dependent mood disorder. An overview of the anatomical and functional neural characterization of this disorder is presented here by means of neuroimaging correlates, identified from eighteen publications (n = 361 subjects). While white matter integrity remains uninvestigated, greater cerebellar grey matter volume and metabolism were observed in patients with PMDD, along with altered serotonergic and GABAergic neurotransmission. Differential corticolimbic activation in response to emotional stimuli distinguishes the PMDD brain, namely enhanced amygdalar and diminished fronto-cortical function. Thus far, the emotional distress and dysregulation linked to PMDD seem to be defined by structural, chemical and functional brain signatures; however, their characterization remains sparsely studied and somewhat inconsistent. Clear and well-replicated neurobiological features of PMDD are needed to promote timely diagnoses and inform development of prevention and treatment strategies.
```

### Paper 26/44 — `P-A650F22629`
- **paper_id:** `P-A650F22629`
- **Title:** Childhood Trauma and Premenstrual Symptoms: The Role of Emotion Regulation
- **Authors:** Azoulay M, Reuveni I, Dan R, Goelman G et al. (2020) · **Venue:** Child abuse & neglect
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `historical` | **Citations:** 42 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Women with Premenstrual Dysphoric Disorder (PMDD) are more likely to have a history of childhood trauma, and may experience more severe premenstrual symptomatology. However, the pathway in which childhood trauma affects the prevalence and severity of premenstrual symptoms remains largely unclear. Objective To determine whether childhood trauma is associated with increased premenstrual symptoms, and if so, whether emotional dysregulation mediates or moderates this relationship. Participants and settings A total of 112 women were recruited for the study among students at the Hebrew University of Jerusalem. Methods Participants completed the Premenstrual Symptoms Screening Tool (PSST), the Childhood Trauma Questionnaire (CTQ) and the Difficulties in Emotion Regulation Scale (DERS). To test the mediation hypothesis, direct and indirect effects of childhood trauma on premenstrual symptoms were calculated. To test moderation, we performed multiple regression, including the interaction term between childhood trauma and emotion dysregulation RESULTS: Twenty-two women (18.6%) met criteria for premenstrual syndrome (PMS) and sixteen (13.6 %) for PMDD. The number and severity of premenstrual symptoms increased with more childhood trauma (r = .282), and this relationship was completely mediated by emotion regulation difficulties. Specifically, exposure to Sexual abuse (r = .243) and Emotional neglect (r = .198) were significantly associated with premenstrual symptoms. Abuse predicted greater emotion dysregulation (r = .33), whereas, neglect did not. Conclusions This study contributes to the current knowledge on the long-term effects of childhood trauma. Promoting use of adaptive emotion regulation strategies for women with a history of childhood trauma, could improve their capability to confront and adapt to premenstrual changes.
```

### Paper 27/44 — `P-7A0247EE3F`
- **paper_id:** `P-7A0247EE3F`
- **Title:** Emotional fronto-cingulate cortex activation and brain derived neurotrophic factor polymorphism in premenstrual dysphoric disorder
- **Authors:** Comasco E, Hahn A, Ganger S, Gingnell M et al. (2014) · **Venue:** Human brain mapping
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 59 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Premenstrual dysphoric disorder (PMDD) is the prototypical sex-specific disorder in which symptom onset and offset require a particular hormonal milieu and for which there is moderate heritability. The present study investigated brain emotion processing in PMDD and healthy controls, as well as functional polymorphisms in two candidate genes for PMDD, the serotonin transporter (5-HTT) and brain derived neurotrophic factor (BDNF). The 5-HTT linked polymorphic region (5-HTTLPR) and BDNF Val66Met polymorphisms were genotyped in 31 patients with PMDD and 31 healthy controls. A subset of 16 patients and 15 controls participated in two functional magnetic resonance imaging-sessions performing an emotion processing task; once in the mid-follicular, and once in the late luteal phase which corresponds with maximum severity of mood symptoms. Genotypes were not directly associated with PMDD. A main effect of group was found in the whole brain analysis, with patients having lower activation of the pre-genual anterior cingulate and ventro-medial prefrontal cortex, independent of menstrual cycle phase. Post-hoc functional ROI analyses in the fronto-cingulate cluster showed no effect of 5-HTTLPR genotype but a genotype-by-group-by-phase interaction effect of BDNF Val66Met. Women with PMDD who were carriers of the Met-allele had lower fronto-cingulate cortex activation in the luteal phase compared to Met-allele carrying controls. The results provide suggestive evidence of impaired emotion-induced fronto-cingulate cortex activation in PMDD patients. Although limited by a small sample, the potential influence of BDNF Val66Met in PMDD is in line with preclinical findings.
```

### Paper 28/44 — `P-14845D33AE`
- **paper_id:** `P-14845D33AE`
- **Title:** Prevalence of premenstrual syndrome and premenstrual dysphoric disorder in India: A systematic review and meta-analysis
- **Authors:** Dutta A, Sharma A (2021) · **Venue:** Health promotion perspectives
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 64 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: The burden and impact of premenstrual syndrome (PMS) and premenstrual dysphoric disorder (PMDD) is not well characterised among Indian population. Therefore, we conducted this systematic review and meta-analysis to estimate the prevalence of PMS and PMDD among females of reproductive age group living in India. Methods: We searched PubMed, Cochrane Library, Scopus and IndMed for studies reporting the prevalence of PMS and/ or PMDD from any part of India, published from 2000 up to Aug 2020. We performed random-effects meta-analyses evaluated using I 2 statistic, subgroup analyses, sensitivity analyses and assessed study quality. Estimated prevalence along with 95% confidence intervals (CIs) were reported for each outcome of interest. The quality of each study was evaluated using modified Newcastle Ottawa Scale (NOS). This review was conducted following the standard of Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) and Meta-Analysis of Observational Studies in Epidemiology (MOOSE) guidelines. The protocol was registered prospectively in PROSPERO (CRD42020199787). Results: Our search identified 524 citations in total, of which 25 studies (22 reported PMS, and 11 reported PMDD) with 8542 participants were finally included. The pooled prevalence of PMS and PMDD were 43% (95% CI: 0.35-0.50) and 8% (95% CI: 0.60-0.10) respectively. The estimated prevalence of PMS in adolescence was higher and account to be 49.6% (95% CI: 0.40-0.59). The heterogeneity for all the estimates was very high and could be explained through several factors involved within and between studies. Conclusion: This study identified a substantially high prevalence of PMS and PMDD in India. To identify potentially related factors, more focused epidemiological research is warranted. However, noticing the fact of significant prevalence and its potential impact on the population, stakeholders and policymakers need to address this problem at the community and individual level.
```

### Paper 29/44 — `P-E6520B9270`
- **paper_id:** `P-E6520B9270`
- **Title:** Selective serotonin reuptake inhibitors for premenstrual syndrome and premenstrual dysphoric disorder
- **Authors:** Jespersen C, Lauritsen MP, Frokjaer VG, Schroll JB (2024) · **Venue:** The Cochrane database of systematic reviews
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `meta_analysis` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Premenstrual syndrome (PMS) is a combination of physical, psychological and social symptoms in women of reproductive age, and premenstrual dysphoric disorder (PMDD) is a severe type of the syndrome, previously known as late luteal phase dysphoric disorder (LLPDD). Both syndromes cause symptoms during the two weeks leading up to menstruation (the luteal phase). Selective serotonin reuptake inhibitors (SSRIs) are increasingly used as a treatment for PMS and PMDD, either administered in the luteal phase or continuously. We undertook a systematic review to assess the evidence of the positive effects and the harms of SSRIs in the management of PMS and PMDD. Objectives To evaluate the benefits and harms of SSRIs in treating women diagnosed with PMS and PMDD. Search methods We searched the Cochrane Gynaecology and Fertility (CGF) Specialised Register of Controlled Trials, CENTRAL, MEDLINE, Embase and PsycINFO for randomised controlled trials (RCTs) in November 2023. We checked reference lists of relevant studies, searched trial registers and contacted experts in the field for any additional trials. This is an update of a review last published in 2013. Selection criteria We considered studies in which women with a prospective diagnosis of PMS, PMDD or LLPDD were randomised to receive SSRIs or placebo. Data collection and analysis We used standard Cochrane methods. We pooled data using a random-effects model. We calculated standardised mean differences (SMDs) with 95% confidence intervals (CIs) for premenstrual symptom scores, using 'post-treatment' scores for continuous data. We calculated odds ratios (ORs) with 95% CIs for dichotomous outcomes. We stratified analyses by type of administration (luteal phase or continuous). We calculated absolute risks and the number of women who would need to be taking SSRIs in order to cause one additional adverse event (i.e. the number needed to treat for an additional harmful outcome (NNTH)). We rated the overall certainty of the evidence for the main findings using GRADE. Main results We included 34 RCTs in the review. The studies compared SSRIs (i.e. fluoxetine, paroxetine, sertraline, escitalopram and citalopram) to placebo. SSRIs probably reduce overall self-rated premenstrual symptoms in women with PMS and PMDD (SMD -0.57, 95% CI -0.72 to -0.42; I 2 = 51%; 12 studies, 1742 participants; moderate-certainty evidence). SSRI treatment was probably more effective when administered continuously than when administered only in the luteal phase (P = 0.03 for subgroup difference; luteal phase group: SMD -0.39, 95% CI -0.58 to -0.21; 6 studies, 687 participants; moderate-certainty evidence; continuous group: SMD -0.69, 95% CI -0.88 to -0.51; 7 studies, 1055 participants; moderate-certainty evidence). The adverse effects associated with SSRIs were nausea (OR 3.30, 95% CI 2.58 to 4.21; I 2 = 0%; 18 studies, 3664 women), insomnia (OR 1.99, 95% CI 1.51 to 2.63; I 2 = 0%; 18 studies, 3722 women), sexual dysfunction or decreased libido (OR 2.32, 95% CI 1.57 to 3.42; I 2 = 0%; 14 studies, 2781 women), fatigue or sedation (OR 1.52, 95% CI 1.05 to 2.20; I 2 = 0%; 10 studies, 1230 women), dizziness or vertigo (OR 1.96, 95% CI 1.36 to 2.83; I 2 = 0%; 13 studies, 2633 women), tremor (OR 5.38, 95% CI 2.20 to 13.16; I 2 = 0%; 4 studies, 1352 women), somnolence and decreased concentration (OR 3.26, 95% CI 2.01 to 5.30; I 2 = 0%; 8 studies, 2050 women), sweating (OR 2.17, 95% CI 1.36 to 3.47; I 2 = 0%; 10 studies, 2304 women), dry mouth (OR 2.70, 95% CI 1.75 to 4.17; I 2 = 0%; 11 studies, 1753 women), asthenia or decreased energy (OR 3.28, 95% CI 2.16 to 4.98; I 2 = 0%; 7 studies, 1704 women), diarrhoea (OR 2.06, 95% CI 1.37 to 3.08; I 2 = 0%; 12 studies, 2681 women), and constipation (OR 2.39, 95% CI 1.09 to 5.26; I 2 = 0%; 7 studies, 1022 women). There was moderate-certainty evidence for all adverse effects other than somnolence/decreased concentration, which was low-certainty evidence. Overall, the certainty of the evidence was moderate. The main weakness was poor reporting of study methodology. Heterogeneity was low or absent for most outcomes, although there was moderate heterogeneity in the analysis
```

### Paper 30/44 — `P-5D40618BCC`
- **paper_id:** `P-5D40618BCC`
- **Title:** Trends in Research Related to Premenstrual Syndrome and Premenstrual Dysphoric Disorder From 1945 to 2018: A Bibliometric Analysis
- **Authors:** Gao M, Gao D, Sun H, Cheng X et al. (2021) · **Venue:** Frontiers in public health
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `public_health` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background: The global incidence of premenstrual syndrome (PMS) and premenstrual dysphoric disorder (PMDD) is increasing, with increasing suicide reports. However, the bibliometric analysis of global research on PMS and PMDD is rare. We aimed to evaluate the global scientific output of research on PMS and PMDD and to explore their research hotspots and frontiers from 1945 to 2018 using a bibliometric analysis methodology. Methods: Articles with research on PMS and PMDD between 1945 and 2018 were retrieved from the Web of Science Core Collection (WoSCC). We used the bibliometric method, CiteSpace V and VOSviewer to analyze publication years, journals, countries, institutions, authors, research hotspots, and trends. We plotted the reference co-citation network, and we used keywords to analyze the research hotspots and trends. Results: We identified 2,833 publications on PMS and PMDD research from 1945 to 2018, and the annual publication number increased with time, with fluctuations. Psychoneuroendocrinology published the highest number of articles. The USA ranked the highest among the countries with the most publications, and the leading institute was UNIV PENN. Keyword and reference analysis indicated that the menstrual cycle, depression and ovarian hormones were the research hotspots, whereas prevalence, systematic review, anxiety and depression and young women were the research frontiers. Conclusions: We depicted overall research on PMS and PMDD by a bibliometric analysis methodology. Prevalence and impact in young women, systematic review evaluations of risk factors, and the association of anxiety and depression with menstrual cycle phases are the latest research frontiers that will pioneer the direction of research in the next few years.
```

### Paper 31/44 — `P-04488AE10B`
- **paper_id:** `P-04488AE10B`
- **Title:** Short report: cognitive behavioral therapy - a primary mode for premenstrual syndrome management: systematic literature review
- **Authors:** Kancheva Landolt N, Ivanov K (2021) · **Venue:** Psychology, health & medicine
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `clinical_psychology` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 26 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Most women in reproductive age experience at least one premenstrual syndrome (PMS) symptom every month over many years, and about 5% experience significant impairment, requiring professional intervention. Offering effective and sustainable treatment, is essential. While research acknowledges the effectiveness of nonpharmacological methods, cognitive behavioral therapy (CBT) and lifestyle modifications, as a treatment alternative, selective serotonin reuptake inhibitors or hormonal ovulation suppression continue to be recommended as a first-line treatment. We hypothesize that nonpharmacological methods will be sufficient for effective and sustainable PMS management. A systematic literature review was conducted for peer-reviewed original studies with the search terms: CBT, psychoeducation, PMS and premenstrual dysphoric disorder. All 32 identified studies found a significant reduction in PMS to complete remission with nonpharmacological interventions. No side effects were reported, and positive effect was sustained over time. Psychoeducational self-help packages, delivered with the affordance of modern technology, appeared to be enough for most women to manage successfully their PMS distress. Most severe PMS forms required one-to-one CBT. Nonpharmacological methods can be recommended as the primary mode for PMS management. More high-quality research is required, for developing personalized self-help packages, as well as the full use of modern technology for delivering the service.
```

### Paper 32/44 — `P-30EA583727`
- **paper_id:** `P-30EA583727`
- **Title:** Traditional Chinese medicine on treating premenstrual syndrome and premenstrual dysphoric disorder: A protocol for systematic review and meta-analysis
- **Authors:** Gao M, Sun H, Sun W, Gao D et al. (2020) · **Venue:** Medicine
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `meta_analysis` | **Citations:** 3 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Premenstrual syndrome (PMS) and premenstrual dysphoric disorder (PMDD) are common disorders that manifest themselves in the late luteal phase, and significantly interfere with an individual's daily activities. Clinical evidence suggests that traditional Chinese medicine (TCM) may ease PMS/PMDD symptoms. Here, we review a protocol for exploring the effectiveness and safety of TCM in PMS/PMDD management. Methods We will conduct a literature search for randomized controlled trials (RCT) for TCM use in PMS/PMDD on PubMed, web of science, EMBASE, the Cochrane central register of controlled trials (Cochrane Library), Chinese national knowledge infrastructure, Chinese VIP Information, Wanfang, as well as Chinese biomedical literature database. The search included all relevant reports for up to June 1, 2020. The search results were independently analyzed by 2 reviewers who extracted the data. RCT quality will be assessed using the risk-of-bias tool. The evidence will be inspected using the grading of recommendations assessment development and evaluation (GRADE). We will utilize Stata and Revman for systematic review and meta-analysis and analysis of direct and indirect evidence. Results Based on current evidence, this study will elucidate the rationale for the utilization of TCM in PMS/PMDD treatment. Conclusion Conclusions from this study will inform about the effectiveness and safety of TCM in PMS/PMDD management. Trial registration number CRD42020192822. Ethics and dissemination Since all data utilized in this systematic review and meta-analysis are published, ethical approval is not needed. Additionally, in the trial of the review process, all data will be evaluated anonymously.
```

### Paper 33/44 — `P-3F0A18E0E9`
- **paper_id:** `P-3F0A18E0E9`
- **Title:** Towards understanding the biology of premenstrual dysphoric disorder: From genes to GABA
- **Authors:** Hantsoo L, Payne JL (2023) · **Venue:** Neuroscience and biobehavioral reviews
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `neuroscience` | **Track:** `mainstream_clinical` | **Design Hint:** `neuroimaging` | **Citations:** 43 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Premenstrual dysphoric disorder (PMDD) is a severe mood disorder, with affective symptoms that rise and fall in concert with the hormonal fluctuations of the menstrual cycle. PMDD's pathophysiology is poorly understood. This review describes recent research on potential biological contributors to PMDD, with a focus on neuroactive steroids, genetics, neuroimaging and cellular studies. Studies suggest that a key contributor is abnormal central nervous system (CNS) response to fluctuations in neuroactive steroid hormones. Imaging studies are limited but support alterations in serotonergic and GABA transmission. Genetic studies suggest heritability, yet specific genetic contributors have not been characterized. Finally, recent cutting-edge cellular studies indicate an underlying vulnerability to the effect of sex hormones at a cellular level. Overall the findings across studies do not yet fit together into a complete description of the underlying biology of PMDD. It is possible that PMDD consists of biological subtypes, and future research may benefit from a subtyping approach.
```

### Paper 34/44 — `P-1B3082EF6F`
- **paper_id:** `P-1B3082EF6F`
- **Title:** Association between adverse childhood experiences and premenstrual disorders: a cross-sectional analysis of 11,973 women
- **Authors:** Yang Q, Þórðardóttir EB, Hauksdóttir A, Aspelund T et al. (2022) · **Venue:** BMC medicine
- **Relevance (Agent 2.5):** `core_primary` (78.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `developmental_psychology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 41 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Childhood abuse and neglect have been associated with premenstrual disorders (PMDs), including premenstrual syndrome (PMS) and premenstrual dysphoric disorder (PMDD). However, the associations of other adverse childhood experiences (ACEs) and the cumulative number of ACEs with PMDs remain to be explored. Methods To evaluate the associations of the cumulative number and types of ACEs with PMDs, we conducted a cross-sectional analysis with a subsample of menstruating women within the Stress-And-Gene-Analysis (SAGA) cohort, assessed for PMDs and ACEs (N=11,973). The cumulative and individual exposure of 13 types of ACEs was evaluated by a modified ACE-International Questionnaire. A modified version of the Premenstrual Symptom Screening Tool was used to identify probable cases of PMDs, further sub-grouped into PMS and PMDD. Prevalence ratios (PRs) of PMDs in relation to varying ACEs were estimated using Poisson regression. Results At a mean age of 34.0 years (standard deviation (SD) 9.1), 3235 (27%) met the criteria of probable PMDs, including 2501 (21%) for PMS and 734 (6%) for PMDD. The number of ACEs was linearly associated with PMDs (fully-adjusted PR 1.12 per ACE, 95% CI 1.11-1.13). Specifically, the PR for PMDs was 2.46 (95% CI 2.21-2.74) for women with 4 or more ACEs compared with women with no ACEs. A stronger association was observed for probable PMDD compared to PMS (p for difference Conclusions Our findings suggest that childhood adverse experiences are associated with PMDs in a dose-dependent manner. If confirmed by prospective data, our findings support the importance of early intervention for girls exposed to ACEs to minimize risks of PMDs and other morbidities in adulthood.
```

### Paper 35/44 — `P-C2FFD7A827`
- **paper_id:** `P-C2FFD7A827`
- **Title:** Reproductive Affective Disorders: a Review of the Genetic Evidence for Premenstrual Dysphoric Disorder and Postpartum Depression
- **Authors:** McEvoy K, Osborne LM, Nanavati J, Payne JL (2017) · **Venue:** Current psychiatry reports
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with postpartum depression)
- **Discipline Hint:** `genetics` | **Track:** `critical_lived_heterodox` | **Design Hint:** `genetics_gwas` | **Citations:** 39 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Purpose of review The purpose of this study is to review and summarize the literature exploring the genetic basis for premenstrual dysphoric disorder (PMDD) and postpartum depression (PPD). Recent findings There is more evidence for a genetic basis for PPD than for PMDD, but only when PPD is defined as beginning in the immediate postpartum time period. Familial, genome-wide linkage and association studies, and candidate gene studies, most in the past 10 years, have examined the genetic etiology of reproductive affective disorders, including PMDD and PPD. The most commonly studied genes include SERT, COMT, MAOA, BDNF, and ESR1 and 2. This qualitative review of the recent literature finds limited evidence so far for the genetic basis for PMDD, with both familial and candidate gene studies having negative or conflicting results. Evidence is stronger for the genetic basis for PPD, with positive associations found in family studies and in several genes associated with major depression as well as genes involved in estrogen signaling but only when PPD onset is shortly after delivery. Epigenetic biomarkers on genes responsive to estrogen have also been found to predict PPD. Our findings underscore the need for additional studies with larger samples, as well as the crucial importance of timing in the definition of PPD for genetic studies.
```

### Paper 36/44 — `P-0A3DFD4338`
- **paper_id:** `P-0A3DFD4338`
- **Title:** Prevalence and predictors of premenstrual dysphoric disorder (PMDD) in older premenopausal women. The Harvard Study of Moods and Cycles
- **Authors:** Cohen LS, Soares CN, Otto MW, Sweeney BH et al. (2002) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 138 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Consistent data on the prevalence and predictors of premenstrual dysphoric disorder (PMDD) in the general population are lacking. Methods Premenstrual symptoms of 4164 women (aged 36-44 years) were retrospectively assessed by the Moos Premenstrual Inventory. From this original sample, 976 subjects were further interviewed at which time demographic and lifestyle characteristics, gynecologic history, and medical conditions were examined. The Structured Clinical Interview for DSM-IV Axis I disorders (SCID) was used to assess past and current psychiatric morbidity. Additionally, 513 of these women completed a prospective evaluation of premenstrual symptoms by using the Daily Rating of Severity of Problems Form (DRSP). Results The diagnosis of PMDD was confirmed in 33 of 513 women (6.4%) who completed the prospective evaluation with daily records. Fourteen subjects (2.7%) met criteria for PMDD without a previous history of depression. PMDD was associated with lower education (odds ratio [OR]=2.3, confidence interval [CI]=1.1-4.9), a history of major depression (OR=3.6, CI=1.7-7.4), and current cigarette smoking (OR=4.1, CI=1.5-11.1). In addition, women not working outside the home were significantly less likely to meet criteria for PMDD (OR=0.2, CI=0.1-0.9). Limitations Only 513 of 976 women agreed to have their symptoms documented prospectively. Symptoms were assessed over the course of one menstrual cycle. Conclusions This study indicates a significant prevalence of PMDD in a large community-based sample. Given the associated impairment in social and occupational functioning seen in PMDD, these prevalence data provide a strong rationale for enhanced recognition and treatment of the disorder.
```

### Paper 37/44 — `P-1966DEC583`
- **paper_id:** `P-1966DEC583`
- **Title:** Intermittent selective serotonin reuptake inhibitors for premenstrual syndromes: A systematic review and meta-analysis of randomised trials
- **Authors:** Reilly TJ, Wallman P, Clark I, Knox CL et al. (2023) · **Venue:** Journal of psychopharmacology (Oxford, England)
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `philosophy_epistemology` | **Design Hint:** `meta_analysis` | **Citations:** 17 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Intermittent (luteal phase) dosing of selective serotonin reuptake inhibitors is one treatment strategy for premenstrual syndromes such as premenstrual dysphoric disorder. This avoids the risk of the antidepressant withdrawal syndrome associated with long-term continuous dosing. Aims To compare intermittent dosing to continuous dosing in terms of efficacy and acceptability. Methods We searched the Cochrane Central Register of Controlled Trials, MEDLINE, EMBASE, PsycINFO, PubMed and CINAHL for randomised trials of intermittent compared with continuous dosing of selective serotonin reuptake inhibitors in premenstrual syndromes. We extracted response rates, dropout rates and changes in symptom scores. We used random effects meta-analyses to pool study-level data and calculated odds ratio for dichotomous data and standardised mean difference for continuous data. Risk of bias was assessed using the Cochrane risk-of-bias tool. The study was registered with PROSPERO (CRD42020224176). Results A total of 1841 references were identified, with eight studies being eligible for analysis, consisting of a total of 460 participants. All included studies provided response rates, six provided dropout rates and five provided symptom scores. There was no statistically significant differences between intermittent and continuous dosing in terms of response rate (odds ratio: 1.0, 95% confidence interval (CI): 0.23-4.31, I 2 = 71%), dropout rate (odds ratio 1.26, 95% CI: 0.39-4.09, I 2 = 33%) or symptom change (standardised mean difference: 0.04, 95% CI: -0.27 to 0.35, I 2 = 39%). All studies had a moderate or high risk of bias. Conclusion Since intermittent dosing avoids the potential for withdrawal symptoms, it should be considered more commonly in this patient population.
```

### Paper 38/44 — `P-4B34AAB8E4`
- **paper_id:** `P-4B34AAB8E4`
- **Title:** Menstrual Cycle Disorders in Professional Female Rhythmic Gymnasts
- **Authors:** Czajkowska M, Plinta R, Rutkowska M, Brzęk A et al. (2019) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `core_primary` (72.0/100 — Indirect title, substantive focus in abstract (3 mentions))
- **Discipline Hint:** `public_health` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The aim of this research was to compare menstrual cycles, menstrual disorders, and the prevalence of premenstrual syndrome (PMS)and premenstrual dysphoric disorder (PMDD) in professional female gymnasts and their peers who donot practice any sport, and to identify factors causing a predisposition to premenstrual tension syndrome and premenstrual dysphoric disorders in both groups. The prospective study involved apopulation of 85 girls. The study group consisted of 45 professional female gymnasts (15-17 years of age) who lived inthe territory of Silesia, in the southern area of Poland. The control group consisted of 40 girls of the same age who lived in the same area but did not professionally practice any sport. The research tools included a questionnaire, a daily diary of PMS symptoms, a daily diary of PMDD symptoms, and a premenstrual symptom screening tool (PSST). The study showed that intensive physical activity undertaken by girls before their first menstruation is a menarche-delaying factor andthat competitive sport promotes premenstrual syndrome and premenstrual dysphoric disorder. The risk factors for PMS and PMDD were also identified, andincluded alcohol and coffee consumption.
```

### Paper 39/44 — `P-AAC2281AA4`
- **paper_id:** `P-AAC2281AA4`
- **Title:** Persistent alterations in biological profiles in women with abuse histories: influence of premenstrual dysphoric disorder
- **Authors:** Girdler SS, Leserman J, Bunevicius R, Klatzkin R et al. (2007) · **Venue:** Health psychology : official journal of the Division of Health Psychology, American Psychological Association
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 55 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective To examine dysregulation in biological measures associated with histories of abuse in women and whether women with premenstrual dysphoric disorder (PMDD) differ in their dysregulation. Design Twenty-five women meeting prospective criteria for PMDD and 42 non-PMDD controls underwent structured interview to determine abuse histories and lifetime Axis I diagnoses, excluding those with current Axis I disorders or using medications. Major outcome measures Plasma cortisol and norepinephrine (NE), heart rate (HR), blood pressure (BP), and vascular resistance index (VRI) were assessed at rest and in response to mental stress. Results A greater proportion of PMDD women had prior abuse compared with non-PMDD women. Regardless of PMDD status, all abused women had lower plasma NE and higher HRs and tended to have lower plasma cortisol at rest and during stress. Abused women also reported more severe daily emotional and physical symptoms. Greater VRI and BP at rest and during stress were seen only in PMDD women with abuse. Conclusion There is persistent dysregulation in stress-responsive systems in all abused women that cannot be accounted for by current psychiatric illness or medications, and PMDD women may be differentially more vulnerable to the impact of abuse on measures reflecting alpha-adrenergic receptor function.
```

### Paper 40/44 — `P-5930DFD29F`
- **paper_id:** `P-5930DFD29F`
- **Title:** Premenstrual Dysphoric Disorder Without Comorbid Psychiatric Conditions: A Systematic Review of Therapeutic Options
- **Authors:** Sepede G, Sarchione F, Matarazzo I, Di Giannantonio M et al. (2016) · **Venue:** Clinical neuropharmacology
- **Relevance (Agent 2.5):** `core_primary` (98.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `systematic_review` | **Citations:** 24 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives Premenstrual dysphoric disorder (PMDD) is a disabling condition affecting approximately 2% to 8% of women during reproductive age. It has been recently included in the mood disorder section of the Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition, but its treatment as a primary psychiatric illness is still debated, because of the high prevalence of other mental disturbances in PMDD patients. On the other hand, clear clinical guidelines for PMDD patients not suffering from comorbid mental conditions are not yet available. The aim of the present study was therefore to systematically review the original articles pertaining to the treatment of PMDD in adult women free of any current or previous psychiatric comorbidity. Methods We searched PubMed to identify published studies on PMDD, including randomized controlled trials, open-label trials, and case series or case reports involving adult women with no history of comorbid mental conditions. The search was conducted in April 2015. Results We found 55 studies fulfilling our inclusion criteria, 49 of them focused on pharmacological/chemical agents and the remaining 6 on nonpharmacological interventions. Conclusions Based on the results of our qualitative synthesis, the best therapeutic option in the treatment of adult PMDD patients free of other mental disorders are selective serotonin reuptake inhibitor antidepressants (especially paroxetine and fluoxetine) and low doses of oral estroprogestins. Other interventions, such as light therapy, cognitive behavioral therapy, food supplements, and herbal medicines, showed promising effects, but other investigations are needed to confirm their efficacy.
```

### Paper 41/44 — `P-2739043364`
- **paper_id:** `P-2739043364`
- **Title:** Pathophysiology of premenstrual syndrome and premenstrual dysphoric disorder
- **Authors:** Rapkin AJ, Akopians AL (2012) · **Venue:** Menopause international
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `neuroscience` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 119 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Premenstrual syndrome (PMS) and premenstrual dysphoric disorder are triggered by hormonal events ensuing after ovulation. The symptoms can begin in the early, mid or late luteal phase and are not associated with defined concentrations of any specific gonadal or non-gonadal hormone. Although evidence for a hormonal abnormality has not been established, the symptoms of the premenstrual disorders are related to the production of progesterone by the ovary. The two best-studied and relevant neurotransmitter systems implicated in the genesis of the symptoms are the GABArgic and the serotonergic systems. Metabolites of progesterone formed by the corpus luteum of the ovary and in the brain bind to a neurosteroid-binding site on the membrane of the gamma-aminobutyric acid (GABA) receptor, changing its configuration, rendering it resistant to further activation and finally decreasing central GABA-mediated inhibition. By a similar mechanism, the progestogens in some hormonal contraceptives are also thought to adversely affect the GABAergic system. The lowering of serotonin can give rise to PMS-like symptoms and serotonergic functioning seems to be deficient by some methods of estimating serotonergic activity in the brain; agents that augment serotonin are efficacious and are as effective even if administered only in the luteal phase. However, similar to the affective disorders, PMS is ultimately not likely to be related to the dysregulation of individual neurotransmitters. Brain imaging studies have begun to shed light on the complex brain circuitry underlying affect and behaviour and may help to explicate the intricate neurophysiological foundation of the syndrome.
```

### Paper 42/44 — `P-07CA6A9A25`
- **paper_id:** `P-07CA6A9A25`
- **Title:** Premenstrual Dysphoric Disorder: Epidemiology and Treatment
- **Authors:** Hantsoo L, Epperson CN (2015) · **Venue:** Current psychiatry reports
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on PMDD (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `epidemiological_cohort` | **Citations:** 199 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Recently designated as a disorder in the DSM-5, premenstrual dysphoric disorder (PMDD) presents an array of avenues for further research. PMDD's profile, characterized by cognitive-affective symptoms during the premenstruum, is unique from that of other affective disorders in its symptoms and cyclicity. Neurosteroids may be a key contributor to PMDD's clinical presentation and etiology, and represent a potential avenue for drug development. This review will present recent literature on potential contributors to PMDD's pathophysiology, including neurosteroids and stress, and explore potential treatment targets.
```

### Paper 43/44 — `P-1295D236D0`
- **paper_id:** `P-1295D236D0`
- **Title:** New Pharmacological Approaches to the Management of Premenstrual Dysphoric Disorder
- **Authors:** Sundström-Poromaa I, Comasco E (2023) · **Venue:** CNS drugs
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on PMDD)
- **Discipline Hint:** `psychopharmacology` | **Track:** `philosophy_epistemology` | **Design Hint:** `rct` | **Citations:** 20 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Premenstrual symptoms are experienced by many female individuals during their fertile age. Premenstrual dysphoric disorder (PMDD), a sex-specific mood disorder, affects about 5% of female individuals during the luteal phase of the menstrual cycle. Treatment with selective serotonin reuptake inhibitors represents a valid solution to manage PMDD for many, but not all, patients. Owing to maladaptive neural reactivity to gonadal hormone fluctuations, that is, the putative mechanism postulated to underlie PMDD, drugs suppressing or stabilizing such variations have been tested. Recently, a clinically significant reduction in the severity of the mental symptoms of PMDD was observed upon treatment with a selective progesterone receptor modulator (SPRM), as demonstrated when comparing ulipristal acetate with placebo in a randomised controlled trial. Stable and low progesterone levels, with maintained low-medium oestradiol levels, define the endocrine profile of this treatment. Importantly, the efficacy of SPRM treatment was accompanied by negligible side effects. These promising results represent a headway to understanding the mechanisms behind PMDD symptomatology and opening up new solutions in the management of PMDD. They also call for studies on the long-term efficacy, safety, and viability of SPRMs in female individuals during their fertile age to further support the development of targeted management of female's mental ill-health in relation to the menstrual cycle. The present overview thus seeks to inform about current and new pharmacological approaches to the management of premenstrual dysphoric disorder.

KEY POINTS:
Premenstrual dysphoric disorder (PMDD) is triggered by gonadal hormone fluctuations.Treatment with selective serotonin reuptake inhibitors represent a valid solution to managing PMDD.Selective progesterone receptor modulator is a potential new treatment for PMDD.

FEMALE MENTAL HEALTH:
At the intersection between the endocrine and nervous systems, the ovarian hormones oestradiol and progesterone extend their influence beyond the hypothalamic–pituitary–gonadal axis to gene expression, neurotransmission, neurogenesis, and neuroprotection across the entire brain [1]. Indeed, these ovarian hormones easily pass through the blood–brain barrier and their nuclear and membrane receptors are widespread in brain areas of relevance to emotion and cognition [2], as also illustrated by neuroimaging findings in female individuals [3]. Taking account of this functional crosstalk, and the additional in loco production of neuroactive progesterone metabolites, also called neurosteroids (e.g. allopregnanolone) [4], the brain of a woman is exposed, during each menstrual cycle, to fluctuations of these hormones throughout her entire reproductive period [5].Female individuals per se display greater susceptibility to develop mood disorders in comparison with male individuals, especially after the onset of puberty and at stages of life associated with changes in the hormonal milieu [6]. Along with the major hormonal transition periods (i.e. puberty and menopause), pregnancy and postpartum, the hormonal changes occurring throughout the menstrual cycle have also been associated with manifestation of mood symptoms. The menstrual cycle consists of two phases: the follicular (or proliferative) phase, characterised by folliculogenesis, and in the absence of pregnancy, the luteal (or secretory) phase, during which the corpus luteum is formed and degenerated. At the beginning of the follicular phase, both oestradiol and progesterone are at their nadir levels; then, oestradiol levels increase to reach a pre-ovulatory peak 1–2 days ahead of ovulation. Following ovulation, the oestradiol levels decrease and, during the early luteal phase, increase again, together with the progesterone levels. The peak of both hormones is in the mid-luteal phase, after which both oestradiol and progesterone levels drop until reaching the lowest levels in the late luteal phase [7]. The neuroactive metabolite of progesterone, allopregnanolone, tightly follows the levels of circulating progesterone across the menstrual cycle with an offset of 1–3 days [4, 8
```

### Paper 44/44 — `P-56D6D584E1`
- **paper_id:** `P-56D6D584E1`
- **Title:** Association between Generalized Anxiety Disorder and Premenstrual Dysphoric Disorder in a Diagnostic Interviewing Study
- **Authors:** Yen JY, Lin PC, Huang MF, Chou WP et al. (2020) · **Venue:** International journal of environmental research and public health
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with generalized anxiety disorder)
- **Discipline Hint:** `public_health` | **Track:** `broad_landscape` | **Design Hint:** `qualitative` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Premenstrual dysphoric disorder (PMDD) demonstrates predictable, cyclic, affective and somatic symptoms that are aggravated in the late luteal phase and are resolved by menstruation. Generalized anxiety disorder (GAD) is characterized by excessive and persistant worry. The present study aims to evaluate the association between PMDD and GAD. The fluctuations of behavior inhibition, anxiety, depression, and irritability were also evaluated during the menstrual cycle among women with PMDD and healthy women. Methods : There were 100 women diagnosed with PMDD based on a psychiatric interview and on a prospective evaluation in three menstrual cycles. A total of 96 healthy women were recruited as controls. Each individual's GAD diagnosis, behavior inhibition, behavior activation, depression, anxiety, and irritability were assessed in both luteal and follicular phases. Results : The odds ratio of women with GAD having PMDD was 7.65 (95% CI: 1.69-34.63) in relation to those without it. This association was partially mediated by behavior inhibition and irritability and was completely mediated by depression. Women with PMDD and GAD had higher anxiety during the luteal phase and higher PMDD severity, depression, and irritability than those without GAD in the follicular phase. There is no difference in anxiety, depression, or irritability between the luteal and follicular phases among women with PMDD and GAD. Conclusions : Women with GAD were more likely to have PMDD. Anxiety, depression, and irritability symptoms in women with PMDD and GAD were not relieved in the follicular phase. Thus, GAD should be assessed for women with PMDD. Their anxiety, depression, and irritability should be intervened not only in the luteal phase, but also in the follicular phase. Depression, irritability and behavior inhibition mediated the association between PMDD and GAD. Intervening with these mediators to attenuate GAD and PMDD comorbidity should be researched in the future.
```
