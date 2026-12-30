# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`body_dysmorphic_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.
- **Exact Output Path (write ONLY this file):** `outputs/body_dysmorphic_disorder/01_extractions.json`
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

# TARGET DIAGNOSIS: Body Dysmorphic Disorder (`body_dysmorphic_disorder`)
- **Status:** `core_dsm_icd` | **Cluster:** `obsessive_compulsive` | **Prevalence:** ~1.7–2.0% general population
- **DSM-5-TR:** F45.22 | **ICD-11:** 6B21 | **HiTOP:** Internalizing / Thought Disorder (delusional variant)
- **Summary:** Preoccupation with perceived flaws in physical appearance; bridges OCD neurobiology, visual processing research, and social-media/cultural beauty norms.
- **Total Corpus Surveyed:** 289 works | **Core Packet:** 44 works across 14 disciplines
- **Relevance Mix:** comorbidity_interface: 3, core_primary: 41
- **Discipline Mix:** Anthropology & Cross-Cultural: 2, Bioethics & Mental Health Law: 3, Clinical Psychology: 3, Cognitive Psychology & Science: 2, Developmental Psychology: 3, Epidemiology: 3, Genetics & Genomics: 4, Lived Experience & Mad Studies: 3, Neuroscience: 4, Phenomenology: 5, Philosophy of Psychiatry: 4, Psychiatry & Clinical Medicine: 3, Psychopharmacology: 3, Public Health & Policy: 2

Write ONLY the valid JSON array to: `outputs/body_dysmorphic_disorder/01_extractions.json`

---

## SOURCE PAPERS TO EXTRACT

### Paper 1/44 — `P-51090EDDBF`
- **paper_id:** `P-51090EDDBF`
- **Title:** A phenomenological exploration of self-identified origins and experiences of body dysmorphic disorder
- **Authors:** Shioma‐Lei Craythorne, Rachel Louise Shaw, Michael Larkin (2022) · **Venue:** Frontiers in Psychology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Body dysmorphic disorder (BDD) is a debilitating mental health condition that presently affects ~2% of the general population. Individuals with BDD experience distressing preoccupations regarding one or more perceived defects in their physical appearance. These preoccupations and perceived distortions can have a profound impact on key areas of social functioning and psychological health. Individuals’ BDD origins have not been explored in significant depth and have been, often unhelpfully, conflated with social media usage and exposure to idealistic imagery of the body. Such generalisations fail to acknowledge the complexity of BDD development and onset, highlighting the importance of moving towards an understanding of people’s implicit theories regarding their own experience. It is therefore essential to gain insight into how individuals make sense of the experiences which they believe led to the development and onset of BDD. The aim of this exploratory study was to elicit and phenomenologically analyse the accounts of individuals with lived experience of BDD in order to examine their beliefs about its origins and understand how they navigate the world with a distorted sense of self. Participants provided written and verbal accounts regarding both their BDD onset and experiences of living with the disorder. Both components of the study were analysed using Interpretative Phenomenological Analysis. Four main themes were generated from the data: Exposure to bullying and external critique of appearance; Experiencing rejection, shame, and a sense of not being enough; Developing an awareness of the solidification of concerns, and Learning about and reflecting upon triggers. Participants attributed their BDD onset to adverse experiences such as childhood bullying, receiving appearance-focused criticism, rejection and being subjected to emotional and physical abuse. The findings from this study highlight the complexity of BDD development and onset in individuals, and the need for appropriate care and treatment for those affected by BDD.

INTRODUCTION:
Body Dysmorphic Disorder (BDD) is a debilitating mental disorder, characterised by “a distressing or impairing preoccupation with an imagined or slight defect in appearance” (Ruffolo et al., 2006: 11). The prevalence of the disorder is thought to range from 0.7% to 2.4% within the general population (Faravelli et al., 1997; Phillips, 2005; Kelly et al., 2010) and can affect people of varying ages. Typically, the average age at onset is during adolescence, at around 16 years of age (Bjornsson et al., 2013), but the root causes of the disorder remain unknown. At present, it can take up to 15 years to receive a clinical diagnosis for BDD (Veale et al., 2016: 183). Many people living with it are misdiagnosed with depression, social anxiety or social phobia (Phillips, 2005: 40), and therefore do not receive appropriate treatment. Often, people living with BDD are too ashamed to seek help, largely due to the fear of being perceived as vain (Phillips, 2005; Buhlmann et al., 2009). Recent findings regarding suicidality in BDD also discovered that people living with BDD were four times more likely to have experienced suicidal ideation and 2.6 times more likely to have attempted suicide than individuals diagnosed with eating disorders, Obsessive Compulsive Disorder (OCD) or other anxiety disorders (Angelakis et al., 2016: 61). It is therefore important to increase awareness of this under-researched disorder, and amplify the voices of people who live with it. Accounts of the lived experience of people living with BDD and its origins are lacking in academic research, and it is essential to understand the condition better through people’s experiences, helping to provide earlier diagnosis and design acceptable and appropriate services. In order to do this, we must understand how it can develop and in what circumstances. With regard to the identification of potential contributing factors of BDD development, this is still an area that remains unclear and under-researched across the literature. It should be noted that, as yet, there is no definitive set of events that are ‘proven’ to contri
```

### Paper 2/44 — `P-2EDBE8E19C`
- **paper_id:** `P-2EDBE8E19C`
- **Title:** More than just filler: an empirically informed ethical analysis of non-surgical cosmetic procedures in body dysmorphic disorder
- **Authors:** Natalie M Lane (2020) · **Venue:** Journal of Medical Ethics
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Interview-informed analysis of best interests and capacity. Concludes that non-surgical cosmetic procedures are generally not in the best interests of people with BDD, and warns against value judgements entering capacity assessment. Published online in 2020; issue 47(12).
```

### Paper 3/44 — `P-29E5E2FBD4`
- **paper_id:** `P-29E5E2FBD4`
- **Title:** An exploration of the experience of living with Body Dysmorphic Disorder (BDD) using multimodal hermeneutic phenomenological approaches and Interpretative Phenomenological Analysis
- **Authors:** Craythorne, Shioma-Lei (2020) · **Venue:** Aston University (PhD thesis)
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `lived_experience` | **Track:** `external_research_scout` | **Design Hint:** `qualitative` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Uses hermeneutic phenomenology, autoethnography and visual data to explore the experience of BDD and the relation between BDD and the lifeworld. Unpublished thesis that partly overlaps with the 2022 article.
```

### Paper 4/44 — `P-D14D0F15CB`
- **paper_id:** `P-D14D0F15CB`
- **Title:** The Phenomenology of Shame, Guilt and the Body in Body Dysmorphic Disorder and Depression
- **Authors:** Fuchs, Thomas (2003) · **Venue:** Journal of Phenomenological Psychology
- **Relevance (Agent 2.5):** `core_primary` (86.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `phenomenology` | **Track:** `external_research_scout` | **Design Hint:** `philosophical_conceptual` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Treats shame and guilt as emotions that incorporate the gaze and voice of the other. The polarity of lived and corporeal body is used to understand BDD and melancholic depression. Vol. 33(2); some catalogues date it 2002.
```

### Paper 5/44 — `P-4FCB955606`
- **paper_id:** `P-4FCB955606`
- **Title:** Ethical Challenges Regarding Cosmetic Surgery in Patients with Body Dysmorphic Disorder
- **Authors:** Sorin Hostiuc, Oana-Maria Isailă, Mugurel Constantin Rusu, Ionuţ Negoi (2022) · **Venue:** Healthcare
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 21 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Unsystematised review of beneficence, autonomy and related values. Argues that the likely post-operative dissatisfaction associated with BDD weighs ethically against performing cosmetic procedures.
```

### Paper 6/44 — `P-9E7A405D86`
- **paper_id:** `P-9E7A405D86`
- **Title:** Evidence for a genetic overlap between body dysmorphic concerns and obsessive–compulsive symptoms in an adult female community twin sample
- **Authors:** Benedetta A. Monzani, Frühling Vesta Rijsdijk, Alessandra C. Iervolino, Martin Anson et al. (2012) · **Venue:** American Journal of Medical Genetics Part B: Neuropsychiatric Genetics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `genetics` | **Track:** `external_research_scout` | **Design Hint:** `epidemiological_cohort` | **Citations:** 88 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
In 1,074 pairs of female twins, covariation between body dysmorphic and obsessive-compulsive traits was largely explained by shared genetic influences.
```

### Paper 7/44 — `P-C03589E2DC`
- **paper_id:** `P-C03589E2DC`
- **Title:** Body Dysmorphic Disorder: Neurobiological Features and an Updated Model
- **Authors:** Wei Li, Donatello Arienzo, Jamie D. Feusner (2013) · **Venue:** Zeitschrift für Klinische Psychologie und Psychotherapie
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `neuroscience` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 62 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Synthesises neuropsychological, genetic, neurochemical, psychophysical and imaging studies into an updated model that the authors describe as still preliminary.
```

### Paper 8/44 — `P-1F4564AD01`
- **paper_id:** `P-1F4564AD01`
- **Title:** Forensic Aspects of Body Dysmorphic Disorder in the Context of Informed Consent
- **Authors:** Troncoso, Ariel L., Sharma, Kaushal K. (2007) · **Venue:** American Academy of Forensic Sciences (meeting abstract)
- **Relevance (Agent 2.5):** `core_primary` (80.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `bioethics_law` | **Track:** `external_research_scout` | **Design Hint:** `review_or_commentary` | **Citations:** 0 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Proposes adding brief BDD screening questions to informed consent for cosmetic, dermatological and bariatric procedures, with prompt mental health referral. Conference abstract, not a full paper.
```

### Paper 9/44 — `P-4773A8588D`
- **paper_id:** `P-4773A8588D`
- **Title:** Advances in a cognitive behavioural model of body dysmorphic disorder
- **Authors:** Veale D (2004) · **Venue:** Body image
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 192 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Body dysmorphic disorder (BDD) is the most distressing and handicapping of all the body image disorders. A cognitive behavioural model of BDD is discussed which incorporates evidence from recent studies and advances in the author's 1996 conceptual model. The model aims to understand the maintenance of symptoms in BDD, to assist in the process of engagement of therapy and to guide the strategies to use. At the core of BDD is an excessive self-focussed attention on a distorted body image, the negative appraisal of such images leading to rumination, changes in mood and the use of safety behaviours. Evidence for possible risk factors in the development of BDD is also discussed.
```

### Paper 10/44 — `P-E68E110660`
- **paper_id:** `P-E68E110660`
- **Title:** Cognitive-behavioral therapy for body dysmorphic disorder: A systematic review and meta-analysis of randomized controlled trials
- **Authors:** Harrison A, Fernández de la Cruz L, Enander J, Radua J et al. (2016) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 129 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Body dysmorphic disorder (BDD) is a chronic and disabling psychiatric disorder unlikely to remit without treatment. A systematic review and meta-analysis of randomized controlled trials (RCTs) of cognitive-behavioral therapy (CBT) for BDD was conducted, including published and unpublished trials to 26th November 2015. Primary outcomes were validated BDD measures; secondary outcomes included depression and insight. Meta-regressions were conducted to examine potential effects of variables on the primary outcome, including socio-demographic variables, comorbidity, symptom severity/duration, concomitant medication, treatment duration, and methodological quality of the RCTs. Seven RCTs (N=299) met inclusion criteria. CBT was superior to waitlist or credible psychological placebo in reducing BDD (7 studies; delta=-1.22, 95% CI=-1.66 to -0.79) and depression symptoms (5 studies; delta=-0.49, 95% CI=-0.76 to -0.22). CBT was associated with improvements in insight/delusionality (4 studies; delta=-0.56, 95% CI=-0.93 to -0.19). Improvement in BDD was maintained after 2-4months follow-up (3 studies; delta=-0.89, 95% CI=-1.24 to -0.54). Meta-regression analyses did not reveal any significant predictors of outcome. CBT is an efficacious treatment for BDD but there is substantial room for improvement. The specificity and long-term effects of CBT for BDD require further evaluation using credible control conditions. Additional trials comparing CBT with pharmacological therapies, as well as their combination, are warranted. Tele-care options, such as Internet-based CBT, hold great promise to increase access to evidence-based treatment for a majority of patients who need it and should be evaluated further.
```

### Paper 11/44 — `P-4E65D3569E`
- **paper_id:** `P-4E65D3569E`
- **Title:** Body dysmorphic disorder and self-esteem: a meta-analysis
- **Authors:** Kuck N, Cafitz L, Bürkner PC, Hoppen L et al. (2021) · **Venue:** BMC psychiatry
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `meta_analysis` | **Citations:** 38 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Body dysmorphic disorder (BDD) is associated with low self-esteem. The aim of this meta-analysis was to examine the strength of the cross-sectional relationship between BDD symptom severity and global self-esteem in individuals with BDD, mentally healthy controls, community or student samples, and cosmetic surgery patients. Moreover, the role of depressive symptom severity in this relationship and other moderating factors were investigated. Methods A keyword-based literature search was performed to identify studies in which BDD symptoms and global self-esteem were assessed. Random effects meta-analysis of Fisher's z-transformed correlations and partial correlations controlling for the influence of depressive symptom severity was conducted. In addition to meta-analysis of the observed effects, we corrected the individual correlations for variance restrictions to address varying ranges of BDD symptom severity across samples. Results Twenty-five studies with a total of 6278 participants were included. A moderately negative relationship between BDD symptom severity and global self-esteem was found (r = -.42, CI = [-.48, -.35] for uncorrected correlations, r = -.45, CI = [-.51, -.39] for artifact-corrected correlations). A meta-analysis of partial correlations revealed that depressive symptom severity could partly account for the aforementioned relationship (pr = -.20, CI = [-.25, -.15] for uncorrected partial correlations, pr = -.23, CI = [-.28, -.17] for artifact-corrected partial correlations). The sample type (e.g., individuals with BDD, mentally healthy controls, or community samples) and diagnosis of BDD appeared to moderate the relationship only before artifact correction of effect sizes, whereas all moderators were non-significant in the meta-analysis of artifact-corrected correlations. Conclusions The findings demonstrate that low self-esteem is an important hallmark of BDD beyond the influence of depressive symptoms. It appears that negative evaluation in BDD is not limited to appearance but also extends to other domains of the self. Altogether, our findings emphasize the importance of addressing self-esteem and corresponding core beliefs in prevention and treatment of BDD.
```

### Paper 12/44 — `P-D0ADD5FF07`
- **paper_id:** `P-D0ADD5FF07`
- **Title:** Demographic characteristics, phenomenology, comorbidity, and family history in 200 individuals with body dysmorphic disorder
- **Authors:** Phillips KA, Menard W, Fay C, Weisberg R (2005) · **Venue:** Psychosomatics
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `phenomenology` | **Track:** `mainstream_clinical` | **Design Hint:** `historical` | **Citations:** 275 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The authors examined characteristics of body dysmorphic disorder in the largest sample for which a wide range of clinical features has been reported. The authors also compared psychiatrically treated and untreated subjects. Body dysmorphic disorder usually began during adolescence, involved numerous body areas and behaviors, and was characterized by poor insight, high comorbidity rates, and high rates of functional impairment, suicidal ideation, and suicide attempts. There were far more similarities than differences between the currently treated and untreated subjects, although the treated subjects displayed better insight and had more comorbidity.
```

### Paper 13/44 — `P-72D80F1D93`
- **paper_id:** `P-72D80F1D93`
- **Title:** Prevalence of symptoms of body dysmorphic disorder and its correlates: a cross-cultural comparison
- **Authors:** Bohne A, Keuthen NJ, Wilhelm S, Deckersbach T et al. (2002) · **Venue:** Psychosomatics
- **Relevance (Agent 2.5):** `core_primary` (92.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 66 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The authors investigated the prevalence of body image concerns, body dysmorphic disorder, and related psychiatric symptoms in a group of 101 American students. Results were compared with data from a group of 133 German students. Survey data were collected on body image concerns, self-esteem, depression, anxiety, obsessive-compulsive symptoms, and skin picking. A total of 74.3% of the American students endorsed body image concerns, and 28.7% were preoccupied by them; 4.0% appeared to meet DSM-IV criteria for body dysmorphic disorder. Body esteem was significantly correlated with self-esteem and depressive, anxiety, and obsessive-compulsive symptoms. Body image concerns and preoccupation were significantly greater in American than in German students, although the prevalence of probable body dysmorphic disorder was not.
```

### Paper 14/44 — `P-33072337D2`
- **paper_id:** `P-33072337D2`
- **Title:** A screening questionnaire for body dysmorphic disorder in a cosmetic dermatologic surgery practice
- **Authors:** Dufresne RG, Phillips KA, Vittorio CC, Wilkel CS (2001) · **Venue:** Dermatologic surgery : official publication for American Society for Dermatologic Surgery [et al.]
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 95 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Dermatologic surgeons frequently see patients with body dysmorphic disorder, a distressing or impairing preoccupation with a nonexistent or slight defect in appearance. Recognition of this disorder is essential to avoid unnecessary and generally unsatisfying surgical outcomes, but no screening tools are available for use in a dermatology setting. Objective To develop and validate a brief self-report questionnaire to screen for body dysmorphic disorder in dermatology settings. Methods A questionnaire was developed and its sensitivity and specificity determined in 46 subjects, using a reliable clinician-administered diagnostic interview for body dysmorphic disorder. The interrater reliability of a defect severity scale was also determined (n = 50). Results The self-report questionnaire had a sensitivity of 100% and a specificity of 93%. The interrater reliability (ICC) of the defect rating scale was.88. Conclusions This brief questionnaire was a highly effective screening tool for body dysmorphic disorder in a cosmetic dermatology setting. Use of this questionnaire may help identify patients with this syndrome.
```

### Paper 15/44 — `P-4A0AEEBCD6`
- **paper_id:** `P-4A0AEEBCD6`
- **Title:** Obsessive-compulsive disorder versus body dysmorphic disorder: a comparison study of two possibly related disorders
- **Authors:** Phillips KA, Pinto A, Menard W, Eisen JL et al. (2007) · **Venue:** Depression and anxiety
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 79 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The relationship between obsessive-compulsive disorder (OCD) and body dysmorphic disorder (BDD) is unclear. BDD has been proposed to be an OCD-spectrum disorder or even a type of OCD. However, few studies have directly compared these disorders' clinical features. We compared characteristics of subjects with OCD (n=210), BDD (n=45), and comorbid BDD/OCD (n=40). OCD and BDD did not significantly differ in terms of demographic features, age of OCD or BDD onset, illness duration, and many other variables. However, subjects with BDD had significantly poorer insight than those with OCD and were more likely to be delusional. Subjects with BDD were also significantly more likely than those with OCD to have lifetime suicidal ideation, as well as lifetime major depressive disorder and a lifetime substance use disorder. The comorbid BDD/OCD group evidenced greater morbidity than subjects with OCD or BDD in a number of domains, but differences between the comorbid BDD/OCD group and the BDD group were no longer significant after controlling for BDD severity. However, differences between the comorbid BDD/OCD group and the OCD group remained significant after controlling for OCD severity. In summary, OCD and BDD did not significantly differ on many variables but did have some clinically important differences. These findings have implications for clinicians and for the classification of these disorders.
```

### Paper 16/44 — `P-7B78A97D78`
- **paper_id:** `P-7B78A97D78`
- **Title:** Adverse childhood experiences and body dysmorphic symptoms: A meta-analysis
- **Authors:** Longobardi C, Badenes-Ribera L, Fabris MA (2022) · **Venue:** Body image
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `developmental_psychology` | **Track:** `broad_landscape` | **Design Hint:** `meta_analysis` | **Citations:** 43 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Adverse childhood experiences (ACEs) are considered a risk factor for the development of various forms of mental disorders, including body dysmorphic disorder (BDD). The aim of the present work was to examine the association between ACEs and BDD symptomatology and to identify features of studies that might moderate this association. We conducted a three-level meta-analysis of 27 articles that included 9167 participants. Results showed that the types of ACE examined (total ACE, abuse, neglect, teasing, and bullying) were positively associated with BDD symptomatology. Specifically, a low to moderate association was found for ACE overall, defined as abuse, neglect, bullying, or teasing (r = 0.289, 95% confidence interval (CI) [.240,.337), for bullying (r = 0.282, 95% CI [.206,.354]), and for abuse (r = 0.223, 95% CI [.169,.276]) were found; and a moderate to large association was found for experienced teasing (r = 0.423, 95% CI [.360,.482]). In addition, moderator analyses of the association between ACE and BDD symptomatology resulted in a predictive model in which the type of ACE, type of sample, and gender of participants moderated the magnitude of the association between ACEs and BDD symptomatology.
```

### Paper 17/44 — `P-46A96B1465`
- **paper_id:** `P-46A96B1465`
- **Title:** Prevalence and heritability of body dysmorphic symptoms in adolescents and young adults: a population-based nationwide twin study
- **Authors:** Enander J, Ivanov VZ, Mataix-Cols D, Kuja-Halkola R et al. (2018) · **Venue:** Psychological medicine
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `genetics` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 35 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Body dysmorphic disorder (BDD) usually begins during adolescence but little is known about the prevalence, etiology, and patterns of comorbidity in this age group. We investigated the prevalence of BDD symptoms in adolescents and young adults. We also report on the relative importance of genetic and environmental influences on BDD symptoms, and the risk for co-existing psychopathology. Methods Prevalence of BDD symptoms was determined by a validated cut-off on the Dysmorphic Concerns Questionnaire (DCQ) in three population-based twin cohorts at ages 15 (n = 6968), 18 (n = 3738), and 20-28 (n = 4671). Heritability analysis was performed using univariate model-fitting for the DCQ. The risk for co-existing psychopathology was expressed as odds ratios (OR). Results The prevalence of clinically significant BDD symptoms was estimated to be between 1 and 2% in the different cohorts, with a significantly higher prevalence in females (1.3-3.3%) than in males (0.2-0.6%). The heritability of body dysmorphic concerns was estimated to be 49% (95% CI 38-54%) at age 15, 39% (95% CI 30-46) at age 18, and 37% (95% CI 29-42) at ages 20-28, with the remaining variance being due to non-shared environment. ORs for co-existing neuropsychiatric and alcohol-related problems ranged from 2.3 to 13.2. Conclusions Clinically significant BDD symptoms are relatively common in adolescence and young adulthood, particularly in females. The low occurrence of BDD symptoms in adolescent boys may indicate sex differences in age of onset and/or etiological mechanisms. BDD symptoms are moderately heritable in young people and associated with an increased risk for co-existing neuropsychiatric and alcohol-related problems.
```

### Paper 18/44 — `P-7336774FBC`
- **paper_id:** `P-7336774FBC`
- **Title:** 'I Once Stared at Myself in the Mirror for Eleven Hours.' Exploring mirror gazing in participants with body dysmorphic disorder
- **Authors:** Silver J, Farrants J (2016) · **Venue:** Journal of health psychology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `lived_experience` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 15 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
This study provides insight into the lived experience of mirror gazing using Interpretative Phenomenological Analysis and Photo Elicitation. A total of 10 participants who identified themselves as suffering from body dysmorphic disorder took photographs that related to their body dysmorphic disorder experience. Photographs were discussed in interviews. It was found that mirror gazing in body dysmorphic disorder is an embodied phenomenon. Motivations for mirror gazing were confusing, complex and masochistic. Overall, participants described mirrors as being controlling, imprisoning and disempowering forces that had a crippling and paralysing effect on life. It is argued that health psychologists must ask clients about their embodied experiences when looking in the mirror.
```

### Paper 19/44 — `P-FD47107D72`
- **paper_id:** `P-FD47107D72`
- **Title:** Body dysmorphic disorder in different settings: A systematic review and estimated weighted prevalence
- **Authors:** Veale D, Gledhill LJ, Christodoulou P, Hodsoll J (2016) · **Venue:** Body image
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `mainstream_clinical` | **Design Hint:** `systematic_review` | **Citations:** 236 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Our aim was to systematically review the prevalence of body dysmorphic disorder (BDD) in a variety of settings. Weighted prevalence estimate and 95% confidence intervals in each study were calculated. The weighted prevalence of BDD in adults in the community was estimated to be 1.9%; in adolescents 2.2%; in student populations 3.3%; in adult psychiatric inpatients 7.4%; in adolescent psychiatric inpatients 7.4%; in adult psychiatric outpatients 5.8%; in general cosmetic surgery 13.2%; in rhinoplasty surgery 20.1%; in orthognathic surgery 11.2%; in orthodontics/cosmetic dentistry settings 5.2%; in dermatology outpatients 11.3%; in cosmetic dermatology outpatients 9.2%; and in acne dermatology clinics 11.1%. Women outnumbered men in the majority of settings but not in cosmetic or dermatological settings. BDD is common in some psychiatric and cosmetic settings but is poorly identified.
```

### Paper 20/44 — `P-E28ADD8313`
- **paper_id:** `P-E28ADD8313`
- **Title:** A severity rating scale for body dysmorphic disorder: development, reliability, and validity of a modified version of the Yale-Brown Obsessive Compulsive Scale
- **Authors:** Phillips KA, Hollander E, Rasmussen SA, Aronowitz BR et al. (1997) · **Venue:** Psychopharmacology bulletin
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 442 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The authors developed the Yale Brown Obsessive Compulsive Scale Modified for Body Dysmorphic Disorder (BDD-YBOCS), a 12-item semistructured clinician-rated instrument designed to rate severity of body dysmorphic disorder (BDD). The scale was administered to 125 subjects with BDD, and interviews with 15 subjects were rated by 3 other raters. Test-retest reliability was assessed in 30 subjects. Other scales were administered to assess convergent and discriminant validity, and sensitivity to change was evaluated in a study of fluvoxamine. Each item was frequently endorsed across a range of severity. Good interrater reliability, test-retest reliability, and internal consistency were obtained. BDD-YBOCS scores correlated with global severity scores but not with a measure of general psychopathology; they were modestly positively correlated with depression severity scores. Three factors accounted for 59.6 percent of the variance. The scale was sensitive to change in BDD severity. The BDD-YBOCS appears to be a reliable and valid measure of BDD severity and is a suitable outcome measure in treatment studies of BDD.
```

### Paper 21/44 — `P-946ED4B2D7`
- **paper_id:** `P-946ED4B2D7`
- **Title:** The association between use of social media and the development of body dysmorphic disorder and attitudes toward cosmetic surgeries: a national survey
- **Authors:** Ateq K, Alhajji M, Alhusseini N (2024) · **Venue:** Frontiers in public health
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `public_health` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Introduction Body dysmorphic disorder (BDD) causes distress due to one's negative appraisal of their body image. The development of BDD has been linked to the passive use of social media and photo-editing apps. People with BDD typically pursue cosmetic surgeries to remedy their perceived flaws. The dramatic increase in the use of photo-editing apps and their well-established effects on mental health is a public health concern. Purpose To study the association between use of social media and the development of BDD and acceptance toward cosmetic surgeries (ACSS) among Saudis. Methods An online, cross-sectional, validated survey conducted among Saudis 18 and older. Descriptive analyses were utilized for demographics and prevalence rates of main study variables. ANOVA was used to compare mean scores in BDD and ACSS among different demographic groups. Tukeys post-hoc test was done to identify the categories that were different when the ANOVA test showed a statistically significance. A p -value of Results A total of 1,483 Saudi adults completed the questionnaire. Key results showed that BDD was found in 24.4 % of the sample. The percentage of participants with BDD who spent 4-7 h per day on Instagram and Snapchat (29%) was significantly higher than those who spent only less than an hour per day on these platforms (19%) ( p p Conclusion A growing body of evidence suggests that social media may impact mental health in different ways. This study reveals that heavy use of these platforms is associated with negative appraisals about one's physical appearance, and it fosters one's tendency toward cosmetic surgery, especially among females.
```

### Paper 22/44 — `P-DF90E690BA`
- **paper_id:** `P-DF90E690BA`
- **Title:** A conceptual and quantitative analysis of 178 historical cases of dysmorphophobia
- **Authors:** Berrios GE, Kan CS (1996) · **Venue:** Acta psychiatrica Scandinavica
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `critical_lived_heterodox` | **Design Hint:** `philosophical_conceptual` | **Citations:** 10 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
The construction of the clinical category dysmorphophobia (now known as body dysmorphic disorder) resulted from the historical convergence of a neologism (coined by Enrico Morselli), a family of clinical concepts (already available during the late 19th century), and a specifiable behaviour (an 'attitude' towards part of the self and/or the body). The stability of such convergence has so far depended upon the epistemological capacity of the concepts involved and the social duration of the said attitude. This paper analyses the historical framework within which such convergence took place, and traces the history of dysmorphophobia in qualitative and quantitative terms. With regard to the latter, it compares cases reported before (139 subjects) and after (39 subjects) the publication of the DSM III criteria map. Patients in the former group were found to constitute a more heterogeneous group, and in the latter to have a better outcome. In the pre-DSM III group, differences were also found between delusional and non-delusional patients. The implications of these differences are discussed.
```

### Paper 23/44 — `P-0D29440E86`
- **paper_id:** `P-0D29440E86`
- **Title:** Suicidality in body dysmorphic disorder (BDD): A systematic review with meta-analysis
- **Authors:** Angelakis I, Gooding PA, Panagioti M (2016) · **Venue:** Clinical psychology review
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 106 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although a considerable number of studies have indicated that the rates of suicidal thoughts and behaviors in Body Dysmorphic Disorder (BDD) are high, no systematic review has been undertaken to explore the strength and patterns of the relationship between suicidality and BDD. This is the first systematic review and meta-analysis which aimed to examine the association between BDD and suicidality and the mechanisms underlying suicidality in BDD. Searches of five bibliographic databases including Medline, PsychINFO, Embase, Web of Science and CINAHL, were conducted from inception to June 2015. Seventeen studies were included in the review. Meta-analyses were performed using random effect models to account for the high levels of heterogeneity in the data. A positive and statistically significant association was found between BDD and suicidality (OR=3.63, 95% CI=2.62 to 4.63). Subgroup analyses showed that BDD was associated with increased odds for both, suicide attempts (OR=3.30, 95% CI=2.18 to 4.43) and suicidal ideation (OR=2.57, 95% CI=1.44 to 3.69). The evidence concerning suicide deaths in BDD was scarce. BDD-specific factors and comorbid diagnoses of Axis I disorders were likely to worsen suicidality in BDD. However, the modest number, and the low methodological quality, of the studies included in this review suggest caution the interpretation of these findings.
```

### Paper 24/44 — `P-4D1280F87F`
- **paper_id:** `P-4D1280F87F`
- **Title:** Body Dysmorphic Disorder in Dermatology: a Systematic Review
- **Authors:** Herbst I, Jemec GBE (2020) · **Venue:** The Psychiatric quarterly
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `systematic_review` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Body Dysmorphic Disorder (BDD) is a psychiatric diagnosis of an impairing condition in which the patient is preoccupied with a slight or perceived defect in their appearance. BDD patients have a higher rate of psychiatric comorbidities than the background population which include obsessive-compulsive disorder (OCD), depression, anxiety and suicide. It causes distress and affects the patient's quality of life. It is previously found that the prevalence of patients that suffers from BDD is higher among dermatology patients than in the background population. To create an overview of the original literature that exist on topic: BDD in dermatology. A systematic review was conducted by two reviewers. PubMed was searched using a predefined search string created in collaboration between the authors and a bibliographic fellow on 18th of August 2018 and again in January 2020. 45 articles were obtained and after exclusion 5 relevant articles remained. Dermatology patients have a higher incidence of BDD than the background population. BDD patients are significantly younger and it has been suggested that BDD develops during adolescence but is diagnosed with a delay of several years because patients seek out health care professionals among non-mental health specialists. BDD does not appear associated with the setting, i.e. cosmetic vs general dermatology, but BDD patients have a lower quality of life and are more commonly unemployed or on sick leave. It is often difficult to treat, and a combination of the dermatologic treatment and the psychiatric treatment may be necessary in the context of visible skin pathology.
```

### Paper 25/44 — `P-6AD7A97BB2`
- **paper_id:** `P-6AD7A97BB2`
- **Title:** An update on gender differences in major symptom phenomenology among adults with body dysmorphic disorder
- **Authors:** Malcolm A, Pikoos TD, Castle DJ, Rossell SL (2021) · **Venue:** Psychiatry research
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `phenomenology` | **Track:** `philosophy_epistemology` | **Design Hint:** `review_or_commentary` | **Citations:** 25 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
There has not been a comprehensive comparison of differences between men and women with body dysmorphic disorder (BDD) for approximately two decades. Major social and technological changes over this time may have changed patterns of bodily concerns and symptom profile among men and women with BDD, thus warranting an updated assessment of gender differences. BDD symptomatology, insight, and associated clinical and sociodemographic characteristics were compared between 49 women and 27 men with BDD. Skin was the most common concern for both men and women. Women showed more concerns than men about the appearance of their legs. Men were more concerned about muscularity/body build. Women demonstrated significantly more severe distress associated with BDD behaviours, and poorer illness insight than men. Age at BDD onset, illness duration, as well as mean severity of depression, anxiety, stress, and social anxiety were similar across the genders. These data suggest that the most common body areas of concern in people with BDD have not dramatically changed over the past two decades. However, the finding of worse insight among women is novel, and suggests a need for further investigation.
```

### Paper 26/44 — `P-C17F0B417E`
- **paper_id:** `P-C17F0B417E`
- **Title:** The cross-cultural and transdiagnostic nature of unwanted mental intrusions
- **Authors:** Pascual-Vera B, Akin B, Belloch A, Bottesi G et al. (2019) · **Venue:** International journal of clinical and health psychology : IJCHP
- **Relevance (Agent 2.5):** `comorbidity_interface` (58.0/100 — Transdiagnostic / cross-disorder study covering multiple conditions)
- **Discipline Hint:** `anthropology` | **Track:** `social_cultural_historical` | **Design Hint:** `review_or_commentary` | **Citations:** 26 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Background/ObjectiveUnwanted mental intrusions (UMIs), typically discussed in relation to Obsessive-Compulsive Disorder (OCD), are highly prevalent, regardless of the specific nationality, religion, and/or cultural context. Studies have also shown that UMIs related to Body Dysmorphic Disorder (BDD), Illness anxiety/Hypochondriasis (IA-H), and Eating Disorders (EDs) are commonly experienced. However, the influence of culture on these UMIs and their transdiagnostic nature has not been investigated.MethodParticipants were 1,473 non-clinical individuals from seven countries in Europe, the Middle-East, and South America. All the subjects completed the Questionnaire of Unpleasant Intrusive Thoughts, which assesses the occurrence and discomfort of four UMI contents related to OCD, BDD, IA-H, and EDs, and symptom questionnaires on the four disorders.ResultsOverall, 64% of the total sample reported having experienced the four UMIs. The EDs intrusions were the most frequently experienced, whereas hypochondriacal intrusions were the least frequent but the most disturbing. All the UMIs were significantly related to each other in frequency and disturbance, and all of them were associated with clinical measures of OCD, BDD, IA-H, and EDs.ConclusionsUMIs are a common phenomenon across different cultural contexts and operate transdiagnostically across clinically different disorders.

METHOD:
ParticipantsA sample of 1,473 participants in 10 cities in seven countries and three continents volunteered to participate in the current study. The sites were located in the Middle East (Herzliya, Tel Aviv in Israel; Ankara in Turkey; and Tehran in Iran), Europe (Firenze and Padova in Italy; Algarve in Portugal; Valencia and Madrid in Spain), and South America (Buenos Aires in Argentina). Of the total sample, 74% participants (N= 1,086) were women, and 26% (n= 387) were men (χ2= 331.705, p<.0001). Their ages ranged from 18 to 64 years (M= 28.09, SD= 11.24 years), with the Israeli and Argentinian participants being the oldest, whereas the Italian, Iranian, and Turkish participants were the youngest (F6, 1458 =142.95, p< .0001). The majority of the participants in all the countries had university studies. See Table 1 for additional participant characteristics.Table 1Demographic information by site.Table 1ContinentCountryAgeM (SD)Gender% FemaleEducation:% University studiesnMediterranean EuropeSpain28.10 (10.25)a70.9a77.8326Portugal30.58 (12.14)a68.6a64.7255Italy22.06 (2.37)b70.3a61.6209Middle-East AsiaIran22.63 (4.38)b70.9a10055Israel40.79 (12.52)c48.6b72.4105Turkey21.54 (4.50)b86.1c92.6366South AmericaArgentina40.70 (11.22)c81.5ac79.6157Overall28.09 (11.12)73.778.31473Note. Values which share the same superscript letter were not significantly different from each other. Differing superscript letters indicate post-hoc between-groups differences (Bonferroni).InstrumentsSocio-demographic data sheet. The data required were the following: age, gender, years of education, marital status, and socio-economic level. Two additional questions about the participants’ current mental-health status were also included.For the self-report questionnaire measures that follow, published translations with established norms were used.Obsessive-Compulsive Inventory-Revised (OCI-R; Foa et al., 2002). This is an 18-item self-report questionnaire that assesses distress associated with obsessive-compulsive symptoms (washing, checking, ordering, obsessing, hoarding, and neutralizing). The total score ranges from 0 to 72, and in this study, the Cronbach's α was .91.Body Dysmorphic Disorder Questionnaire (BDDQ; Phillips, Atala, & Pope, 1995). This screening measure for BDD can be completed either as a self-report or by an interviewer. In this study, the BDDQ was applied as a self-report questionnaire. It includes 11 items with various response formats. The internal consistency in this study was α= .76.Whiteley Index (WI; Pilowsky, Spence, Cobb, & Katsikitis, 1984). This self-report was one of the first dimensional measures developed to assess health anxiety and its items are based on clinicians’ experiences of illness characteristics of severe health anxiety or hypochondr
```

### Paper 27/44 — `P-9DE4946E1A`
- **paper_id:** `P-9DE4946E1A`
- **Title:** Characteristics of memory dysfunction in body dysmorphic disorder
- **Authors:** Deckersbach T, Savage CR, Phillips KA, Wilhelm S et al. (2000) · **Venue:** Journal of the International Neuropsychological Society : JINS
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `cognitive_psychology` | **Track:** `epidemiology_public_health` | **Design Hint:** `review_or_commentary` | **Citations:** 104 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Although body dysmorphic disorder (BDD) is receiving increasing empirical attention, very little is known about neuropsychological deficits in this disorder. The current study investigated the nature of memory dysfunction in BDD, including the relationship between encoding strategies and verbal and nonverbal memory performance. We evaluated 17 patients with BDD and 17 healthy controls using the Rey-Osterrieth Complex Figure Test (RCFT) and the California Verbal Learning Test (CVLT). BDD patients differed significantly from healthy controls on verbal and nonverbal learning and memory indices. Multiple regression analyses revealed that group differences in free recall were statistically mediated by deficits in organizational strategies in the BDD cohort. These findings are similar to patterns previously observed in obsessive-compulsive disorder (OCD), suggesting a potential relationship between OCD and BDD. Studies in both groups have shown that verbal and nonverbal memory deficits are affected by impaired strategic processing.
```

### Paper 28/44 — `P-6955FCD60D`
- **paper_id:** `P-6955FCD60D`
- **Title:** Deciding on Optical Illusions: Reduced Alpha Power in Body Dysmorphic Disorder
- **Authors:** Giannopoulos AE, Zioga I, Kontoangelos K, Papageorgiou P et al. (2022) · **Venue:** Brain sciences
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Body dysmorphic disorder (BDD) is a psychiatric disorder characterized by excessive preoccupation with imagined defects in appearance. Optical illusions induce illusory effects that distort the presented stimulus, thus leading to ambiguous percepts. Using electroencephalography (EEG), we investigated whether BDD is related to differentiated perception during illusory percepts. Methods A total of 18 BDD patients and 18 controls were presented with 39 optical illusions together with a statement testing whether or not they perceived the illusion. After a delay period, they were prompted to answer whether the statement was right/wrong and their degree of confidence in their answer. We investigated differences of BDD patients on task performance and self-reported confidence and analyzed the brain oscillations during decision-making using nonparametric cluster statistics. Results Behaviorally, the BDD group exhibited reduced confidence when responding incorrectly, potentially attributed to higher levels of doubt. Electrophysiologically, the BDD group showed significantly reduced alpha power at the fronto-central and parietal scalp areas, suggesting impaired allocation of attention. Interestingly, the lower the alpha power of the identified cluster, the higher the BDD severity, as assessed by BDD psychometrics. Conclusions Results evidenced that alpha power during illusory processing might serve as a quantitative EEG biomarker of BDD, potentially associated with reduced inhibition of task-irrelevant areas.
```

### Paper 29/44 — `P-12F97BC6F9`
- **paper_id:** `P-12F97BC6F9`
- **Title:** Family accommodation in pediatric body dysmorphic disorder: A qualitative study
- **Authors:** Jassi AD, Baloch A, Thomas-Smith K, Lewis A (2020) · **Venue:** Bulletin of the Menninger Clinic
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `developmental_psychology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `qualitative` | **Citations:** 9 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Family accommodation (FA) is significant in a range of disorders, yet it has never been explored in body dysmorphic disorder (BDD). Interviews were conducted with five young people with BDD, five parents, and five clinicians to explore the types, impact, and purpose of FA in BDD. Every participant reported significant FA of BDD, and the types reported were broadly similar to those found in other disorders. Reassurance giving/seeking and engagement in rituals were the two most common forms of FA reported with funding products being the third. Unsurprisingly, the driver for FA was to reduce the young person's distress and risk. Every participant commented on the negative impact FA had, including the financial burden, social implications, emotional well-being of family members, relationships, and conflict within the family, yet all young people also thought there were positive aspects to FA. Findings are discussed in the context of the limitations of this study.
```

### Paper 30/44 — `P-011986DB0D`
- **paper_id:** `P-011986DB0D`
- **Title:** Untargeted metabolomic analysis of metabolites related to body dysmorphic disorder (BDD)
- **Authors:** Wang Y, Huang J (2023) · **Venue:** Functional & integrative genomics
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `genetics` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 12 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Body dysmorphic disorder (BDD) is a disorder associated with depression and eating disorders. It often arises from minor defects in appearance or an individual imagining that he or she is defective. However, the mechanisms causing BDD remain unclear, and its pathogenesis and adjuvant treatment methods still need to be explored. Here, we employed a liquid chromatography-mass spectrometry (LC–MS)-based metabolomics approach to identify key metabolic differences in BDD versus healthy patients. We obtained plasma samples from two independent cohorts (including eight BDD patients and eight healthy control patients). Raw data were analyzed using Compound Discoverer to determine peak alignment, retention time correction, and extraction of peak areas. Metabolite structure identification was also obtained using Compound Discoverer by of accurate mass matching (< 10 ppm) and secondary spectral matching queries of compound databases. Next, multidimensional statistical analyses were performed using the ropls R package. These analyses included: unsupervised principal component analysis, supervised partial Least-Squares Discriminant Analysis, and orthogonal partial Least-Squares Discriminant Analysis. We then identified the most promising metabolic signatures associated with BDD across all metabolomic datasets. Principal component analysis showed changes in small-molecule metabolites in patients, and we also found significant differences in metabolite abundance between the BDD and normal groups. Our findings suggest that the occurrence of BDD may be related to metabolites participating in the following KEGG pathways: ABC transporters, purine metabolism, glycine, serine and threonine metabolism, pyrimidine, pyrimidine metabolism, biosynthesis of 12-, 14-, and 16-membered macrolides, microbial metabolism in diverse environments, biosynthesis of secondary metabolites, and caffeine and insect hormone biosynthesis.

INTRODUCTION:
Body dysmorphia disorder (BDD), also known as body image disturbance (BID), is a common mental and psychological problem in which an individual's body or appearance is objectively free from defects or has only slight defects, but is imagined by the individual is highly defective, thereby resulting in psychological pain. (Lacroix and Ranson 2021). Many studies have confirmed that social factors, including culture and economic status, have increased the attention people pay to their own body image, resulting in more cases of body image disorder (Akram et al. 2022). Female body image disorder has long been considered a common phenomenon, while male cases of body image disorder have been less well-studied (Day et al. 2022). However, many patients conceal their symptoms, so case prevalence statistics may underestimate how common it is (Moccia et al. 2022). The scientific literature has not come to a consensus on which specific therapy should be used to treat body image disorders, but drug therapy and psychological therapy are common (Graboyes et al. 2019). At present, the pathogenesis of body image disorder remains unclear, and appropriate methods of clinical treatment need to be further explored and improved.Research has suggested that over time, more and more people have indicated that they feel troubled by their appearance, resulting in physical disorders that can lead to depression, serious illness, and even self-mutilation, and suicide (Brooks et al. 2020). Moreover, if medical staff lack awareness of BDD, BDD patients can easily become dissatisfied with medical treatments, which can trigger resistance, promote the development of psychological and physical problems, and increase the likelihood of altercations with medical staff and legal disputes (Demirdel and Ülger 2021). Appearance-induced depression is often accompanied by negative personality traits, including lower self-esteem, higher self-exclusion, and shame (Graboyes et al. 2020). Those individuals with high levels of depression often choose escapism in response to social demands, since social encounters prompt feelings of conversation anxiety and social avoidance (Pauzé et al. 2020).Psychological counseling and drug treatments often accompany the
```

### Paper 31/44 — `P-7E1CF870A1`
- **paper_id:** `P-7E1CF870A1`
- **Title:** A qualitative exploration of the lived experiences of Body Dysmorphic Disorder
- **Authors:** Brennan SN, Rossell SL, Rehm I, Thomas N et al. (2023) · **Venue:** Frontiers in psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `lived_experience` | **Track:** `neurobiology_genetics` | **Design Hint:** `qualitative` | **Citations:** 8 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Body Dysmorphic Disorder (BDD) is characterized by an intense preoccupation with one or more perceived "defects" in physical appearance. Despite the distress and impairment associated with BDD, the disorder remains understudied and poorly understood. In particular, there are limited studies available which give voice to those with firsthand experiences of the disorder. A qualitative approach was employed to study lived experience of BDD. In-depth semi-structured interviews were conducted with 12 participants with BDD, aiming to understand their subjective experiences of the disorder. Data was analyzed using Interpretative Phenomenological Analysis (IPA). The results identified three superordinate themes; (1) consumed by the disorder, (2) the flawed self, and (3) intolerance of uncertainty about appearance. The qualitative findings of this study are discussed in relation to current conceptual understandings of BDD, including the cognitive behavioral model.
```

### Paper 32/44 — `P-9A2D6CEEF4`
- **paper_id:** `P-9A2D6CEEF4`
- **Title:** Body Dysmorphic Disorder in Aesthetic and Reconstructive Plastic Surgery-A Systematic Review and Meta-Analysis
- **Authors:** Kaleeny JD, Janis JE (2024) · **Venue:** Healthcare (Basel, Switzerland)
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `social_cultural_historical` | **Design Hint:** `meta_analysis` | **Citations:** 27 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
(1) Background: Body dysmorphic disorder (BDD) presents significant challenges in aesthetic and reconstructive plastic surgery, impacting patient outcomes and well-being. Understanding its prevalence and associated factors is crucial for effective patient care. (2) Methods: A systematic review of national and international databases on body dysmorphic disorder, plastic surgery, cosmetic surgery, reconstructive surgery, and prevalence yielded 999 studies between 1878 and April 2024. Inclusion criteria focused on studies reporting prevalence while excluding those with small sample sizes (<20 participants), unclear diagnostic criteria for BDD, and non-English accessibility. (3) Results: A meta-analysis using a random effects model was conducted on 65 studies involving 17,107 patients to estimate the prevalence of BDD. The overall estimated prevalence of BDD was 18.6%; 10,776 (62.9%) were females, with a mean age of 35.5 ± 11.7 years. Subgroup meta-analysis found significant variability in effect sizes across countries and types of specialty, of which Brazil showed the highest proportion and dermatology exhibited the smallest. Meta-regression analysis found no significant relationship between the year of publication and prevalence rates. (4) Conclusions: Our findings update the current literature on BDD prevalence in aesthetic and reconstructive plastic surgery. We emphasize the importance of proactive screening and multidisciplinary care approaches to address the complex challenges posed by patients with BDD. Further research is needed to explore evolving trends in BDD prevalence and factors influencing its expression across different cultural contexts.

1. INTRODUCTION:
Body dysmorphic disorder (BDD), characterized by an overwhelming concern over perceived flaws in physical appearance, represents a complex psychiatric condition with significant implications for individuals’ psychological well-being and social functioning [1]. Enrico Morselli, an Italian psychiatrist in 1891, first coined the term ‘dysmorphophobia,’ derived from the Greek word ‘dysmorfia’, meaning ugliness, to describe people who perceive themselves as flawed but have no apparent physical deformities [2,3]. This early recognition laid the foundation for understanding and diagnosing BDD, highlighting the enduring significance of addressing distorted body image perceptions in mental health discourse.Recently, epidemiologic studies have reported a prevalence of BDD ranging from 0.7% to 2.4% in the general population [4,5,6]. With a considerable population affected, treating and managing patients with BDD presents unique challenges for providers of stigma, diagnostic barriers, treatment resistance, access to specialized care, and long-term recovery [7,8]. In an attempt to address perceived imperfections, patients with BDD will often request cosmetic and reconstructive plastic surgery, the prevalence of which among these individuals is the subject of clinical interest and debate [9,10].Cosmetic surgeries and procedures in patients with BDD present complex challenges, although historically have been considered a clear contraindication [11,12]. Despite the potential benefits of plastic surgery in addressing physical concerns, individuals with BDD may experience dissatisfaction with surgical outcomes, irrespective of the quality of technical execution or subsequent results, or pursue unnecessary procedures that can exacerbate their psychological distress [13]. This emphasizes the importance of understanding the prevalence of BDD among patients seeking intervention. Recent systematic reviews and meta-analyses have sought to determine the prevalence of patients with BDD in dermatologic and aesthetic settings which have shown rates ranging from 12.65% to 19.2% [14,15,16]. We aim to update these with more recent findings across a more diverse population with a broader range of variables considered, providing comprehensive and valuable insights into the complex relationship of BDD prevalence in plastic surgery.

2. MATERIALS AND METHODS:
2.1. Literature Search StrategyA systematic literature search was conducted to identify relevant studies on the prevalence of
```

### Paper 33/44 — `P-050501B5E7`
- **paper_id:** `P-050501B5E7`
- **Title:** Therapeutic uses of psychedelics for eating disorders and body dysmorphic disorder
- **Authors:** Ledwos N, Rodas JD, Husain MI, Feusner JD et al. (2023) · **Venue:** Journal of psychopharmacology (Oxford, England)
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `psychopharmacology` | **Track:** `neurobiology_genetics` | **Design Hint:** `systematic_review` | **Citations:** 14 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Clinical use of psychedelics has gained considerable attention, with promising benefits across a range of mental disorders. Current pharmacological and psychotherapeutic treatments for body dysmorphic disorder (BDD) and eating disorders (EDs) have limited efficacy. As such, other treatment options such as psychedelic-assisted therapies are being explored in these clinical groups. Aims This systematic review evaluates evidence related to the therapeutic potential of psychedelics in individuals diagnosed with BDD and EDs. Methods Following Preferred Reporting Items for Systematic Reviews and Meta-Analyses guidelines, we conducted a systematic review of all study designs published to the end of February 2022 that identified changes in ED/BDD symptom severity from psychedelics using validated measures to assess symptom changes. Results Our search detected a total of 372 studies, of which five met inclusion criteria (two exploratory studies, two case reports, and one prospective study). These were included in the data evaluation. Effects of psychedelics on BDD and various ED symptoms were identified mostly through thematic analyses and self-reports. Conclusions Our findings highlight that more research is needed to determine the safety and efficacy of psychedelics in BDD and EDs and we suggest avenues for future exploration.
```

### Paper 34/44 — `P-D59E689D0B`
- **paper_id:** `P-D59E689D0B`
- **Title:** Effectiveness of Internet-based cognitive-behavioural therapy for obsessive-compulsive disorder (OCD-NET) and body dysmorphic disorder (BDD-NET) in the Swedish public health system using the RE-AIM implementation framework
- **Authors:** Lundström L, Flygare O, Ivanova E, Mataix-Cols D et al. (2023) · **Venue:** Internet interventions
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `public_health` | **Track:** `broad_landscape` | **Design Hint:** `review_or_commentary` | **Citations:** 18 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objectives Therapist-guided internet-delivered cognitive behaviour therapy (ICBT) is an efficacious treatment for obsessive-compulsive disorder (OCD) and body dysmorphic disorder (BDD), but it is unclear if the results obtained in controlled trials can be reproduced in clinical settings. We evaluated the implementation of ICBT for OCD (OCD-NET) and BDD (BDD-NET) in the Swedish public health system. Methods Consecutive referrals to an outpatient psychiatric clinic providing ICBT, with a primary diagnosis of OCD or BDD, were included in the study. Four hundred and thirty-four participants started OCD-NET and 163 started BDD-NET. The primary outcome measures were the Yale Brown Obsessive Compulsive Scale (Y-BOCS) and the Y-BOCS for BDD (BDD-YBOCS), respectively. Participants were assessed before treatment, weekly during treatment, and after treatment. The study used the RE-AIM implementation framework, and the elements of reach, effectiveness, adoption, and implementation for the evaluation. Results Intention to treat analysis of the OCD-NET sample ( n = 434) showed a significant decrease in OCD symptoms from pre-treatment to post-treatment (mean reduction = -8.77 [95 % CI -9.48 to -8.05] p d = 1.94 [95 % CI 1.75 to 2.13]). Forty-nine percent (95 % CI 43 % to 56 %) of the participants in OCD-NET were classified as treatment responders and 21 % (95 % CI 16 % to 27 %) were in remission. Participants in BDD-NET ( n = 163) also showed a significant decrease in BDD symptoms from pre-post treatment (mean reduction = -11.37 [95 % CI -12.9 to -9.87] p d = 2.07 [95 % CI 1.74 to 2.40]) and 69 % (95 % CI 58 % to 79 %) of the participants were classified as treatment responders and 48 % (95 % CI 38 % to 58 %) were in full or partial remission. Eighty-seven percent of the participants in OCD-NET and 78 % in BDD-NET were treatment completers and participants in both treatment groups reported a high treatment satisfaction at post treatment (OCD-NET = 87 %, BDD-NET = 79 %). The most reported negative effects attributed to the treatments were transient experiences of unpleasant feelings (52 %) and anxiety (50 %). The implementation also influenced treatment delivery and dramatically decreased the mean number of patients waiting to receive face-to-face treatment at the clinic. Conclusions Our results indicate that OCD-NET and BDD-NET are suitable treatments for implementation in a Swedish public health service.
```

### Paper 35/44 — `P-235AFC0FBC`
- **paper_id:** `P-235AFC0FBC`
- **Title:** Muscle dysmorphia and the DSM-V conundrum: where does it belong? A review paper
- **Authors:** Murray SB, Rieger E, Touyz SW, De la Garza García Lic Y (2010) · **Venue:** The International journal of eating disorders
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `psychology_therapy` | **Design Hint:** `philosophical_conceptual` | **Citations:** 95 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Muscle dysmorphia is a relatively recently identified psychological condition that, since its inception, has been variously conceptualized as an eating disorder and subsequently as a type of body dysmorphic disorder within the somatoform disorders. This review aims to inform and encourage ongoing debate surrounding the diagnostic placement of this disorder. Method We present a review and synthesis of the extant literature with a view to informing future decisions regarding the conceptualization of muscle dysmorphia. Results The validity of muscle dysmorphia as a clinical entity has been empirically demonstrated. While the condition bears little semblance to somatization as currently conceptualized, the research suggests a strong conceptual similarity with anorexia nervosa. However, future research needs to utilize more appropriate measures of male eating disorder pathology. Muscle dysmorphia is also inclusive of obsessive compulsive features that are typical to those seen in eating disorder presentations. Discussion We suggest that muscle dysmorphia be reanalyzed through the lens of an eating disorder spectrum. Recognition of muscle dysmorphia as an eating disorder may offer more clinical utility in recognizing the male experience of eating disorder pathology and also help reduce the number of current male cases falling into the EDNOS category.
```

### Paper 36/44 — `P-2672E99775`
- **paper_id:** `P-2672E99775`
- **Title:** Is cognitive behavioral therapy an efficacious treatment for psychological interventions in body dysmorphic disorders? A meta-analysis based on current evidence from randomized controlled trials
- **Authors:** Zhao F, Guo Z, Bo Y, Feng L et al. (2024) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `clinical_psychology` | **Track:** `psychology_therapy` | **Design Hint:** `meta_analysis` | **Citations:** 29 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Clinical guidelines and some studies recommend cognitive-behavioral therapy (CBT) as the most effective treatment for body dysmorphic disorder (BDD). However, owing to the lack of randomized controlled trials (RCTs), the research evidence is insufficient. This study aimed to explore the effectiveness of CBT in the treatment of BDD using RCTs. This meta-analysis was registered in PROSPERO (CRD42023410577). Methods After a literature search and screening, 11 RCTs with 667 patients were included. The ROB 2.0 tool, funnel plots, sensitivity analysis, and meta-regression analysis were used to assess the quality, publication bias, and sources of heterogeneity. Results After CBT intervention, the severity of BDD (SMD = -1.73, 95 % CI (confidence interval) = [-2.90; -0.57]), depression symptoms (SMD = -1.72, 95 % CI = [-3.16; -0.28]), and anxiety levels were all reduced in the patients of the experimental group; the remission of BDD (OR = 7.37, 95 % CI = [2.17; 24.98]) and the response of BDD (OR = 8.86, 95 % CI = [4.85; 16.18]) were all increased; incorrect beliefs such as disability and BABS were also reduced; the quality of life was improved. The difference between the groups was statistically significant (p Limitations The heterogeneity of most meta-analyses was high (I 2 > 75 %). Conclusions Although CBT is effective in treating BDD, there is insufficient evidence to suggest that it is the best psychological intervention for BDD. More high-quality evidence is still needed in the future.
```

### Paper 37/44 — `P-95A4594B89`
- **paper_id:** `P-95A4594B89`
- **Title:** Body dysmorphic disorder: 30 cases of imagined ugliness
- **Authors:** Phillips KA, McElroy SL, Keck PE Jr, Pope HG Jr et al. (1993) · **Venue:** The American journal of psychiatry
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `psychiatry` | **Track:** `mainstream_clinical` | **Design Hint:** `qualitative` | **Citations:** 290 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective Body dysmorphic disorder, preoccupation with an imagined defect in appearance, is included in DSM-III-R but has received little empirical study. The authors investigated the demographics, phenomenology, course, associated psychopathology, family history, and response to treatment in a series of 30 patients with the disorder. Method The patients (including 12 whose preoccupation was of probable delusional intensity) were assessed with a semistructured interview and the Structural Clinical Interview for DSM-III-R, and their family histories were obtained. Results The 17 men and 13 women reported a lifetime average of four bodily preoccupations, most commonly "defects" of the hair, nose, and skin. The average age at onset of body dysmorphic disorder was 15 years, and the average duration was 18 years. Seventy-three percent of the patients reported associated ideas or delusions of reference; 73%, excessive mirror checking; and 63%, attempts to camouflage their "deformities." As a result of their symptoms, 97% avoided usual social and occupational activities, 30% had been housebound, and 17% had made suicide attempts. Ninety-three percent of the patients had an associated lifetime diagnosis of a major mood disorder; 33%, a psychotic disorder; and 73%, an anxiety disorder. The patients generally responded poorly to surgical, dermatologic, and dental treatments and to adequate trials of most psychotropic medications, with the exception of fluoxetine and clomipramine (to which more than half had a complete or partial response). Conclusions This often secret, chronic disorder can cause considerable distress and impairment, may be related to obsessive-compulsive disorder or mood disorder, and may respond to serotonin reuptake-blocking antidepressants.
```

### Paper 38/44 — `P-DEB81E74CB`
- **paper_id:** `P-DEB81E74CB`
- **Title:** Relative relationships of general shame and body shame with body dysmorphic phenomenology and psychosocial outcomes
- **Authors:** Weingarden H, Renshaw KD, Davidson E, Wilhelm S (2017) · **Venue:** Journal of obsessive-compulsive and related disorders
- **Relevance (Agent 2.5):** `core_primary` (84.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `phenomenology` | **Track:** `critical_lived_heterodox` | **Design Hint:** `review_or_commentary` | **Citations:** 19 | **Text Depth:** `full_text`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
ABSTRACT:
Body Dysmorphic Disorder (BDD) is characterized by a preoccupation with a perceived flaw in appearance and repetitive avoidance behaviors. BDD involves severe psychosocial outcomes (e.g., depression, suicidality, functional impairment). Identifying correlates of BDD symptoms and outcomes can inform treatment. Shame, a painful emotion felt in response to critical self-judgment, may be one key correlate. However, research on shame in BDD is scarce and previous studies have not distinguished general shame from body shame. This study examines the relative relationships between body shame and general shame with body dysmorphic phenomenology and psychosocial outcomes. Participants (N = 184) were recruited online via BDD organizations and completed a survey. Path analysis was used to examine associations between body and general shame with 1) body dysmorphic phenomenology and 2) depression severity, suicide risk, and functional impairment. Both types of shame were differentially related to outcomes. Body shame was more strongly related to phenomenology, whereas general shame was more strongly related to psychosocial outcomes. Thus, it may be important for BDD treatment to focus on reducing both general and body shame. Further research should evaluate whether current treatments adequately address and reduce general and body shame, and whether addressing shame promotes better treatment outcomes.

1. INTRODUCTION:
Body dysmorphic disorder (BDD) is a psychiatric disorder that involves a distressing preoccupation with an imagined or slight defect in one’s physical appearance, accompanied by time-consuming rituals and impairing avoidance behaviors (American Psychiatric Association [APA], 2013). BDD typically involves the experience of exaggerated appearance-related cognitions, such as the belief that “The first thing people notice about me is what’s wrong with my appearance” (Wilhelm, Greenberg, Rosenfield, Kasarskis, & Blashill, 2016). Moreover, BDD often presents with severe psychosocial correlates. Comorbid major depressive disorder (MDD) occurs in 55–83% of individuals with BDD (Phillips et al., 2006; Phillips, Menard, Fay, & Weisberg, 2005). The majority (80%) of patients report lifetime suicidal ideation, and approximately one quarter of patients (24–28%) have made a suicide attempt (Phillips, 2007; Phillips, Coles, et al., 2005; Phillips et al., 2006; Veale, Gournay, et al., 1996). BDD patients also experience functional impairment, including social dysfunction in nearly all patients (Phillips & Diaz, 1997; Phillips et al., 2006), unemployment rates (39–53%) that surpass those documented in patients with MDD or obsessive compulsive disorder (OCD) (Birnbaum et al., 2010; Didie, Menard, Stern, & Phillips, 2008; Frare, Perugi, Ruffolo, & Toni, 2004; Perugi et al., 1997; Veale, Boocock, Gournay, & Dryden, 1996), and lifetime housebound rates of 30% (Phillips et al., 2006).To best understand and treat BDD, it is important to conduct research that focuses on identifying risk factors and correlates to body dysmorphic phenomenology and psychosocial outcomes. Clinical conceptualizations of BDD recognize shame as central to the disorder and its adverse outcomes (e.g., see review by Weingarden & Renshaw, 2015). In its earliest clinical documentation, BDD was described as “an obsession with shame of the body” (Janet, 1903). Research on the etiology of BDD points to childhood and adolescent factors that may engender elevated levels of shame in this population. In particular, individuals with BDD report more frequent childhood abuse (Didie et al., 2006; Neziroglu, Khemlani-Patel, & Yaryura-Tobias, 2006; Veale et al., 2015), as well as more frequent experiences of bullying (Buhlmann, Cook, Fama, & Wilhelm, 2007; Veale et al., 2015) compared to healthy control and clinical comparison groups. These stressful developmental events may increase risk for BDD and heightened shame-proneness.Shame is a painful self-conscious emotion that is felt in response to critically judging oneself as worthless or bad (Tangney & Dearing, 2002). Cognitive behavioral models suggest that processing biases (e.g., selective attention to perceived flaws) and c
```

### Paper 39/44 — `P-FB7890ED49`
- **paper_id:** `P-FB7890ED49`
- **Title:** Surgical and minimally invasive cosmetic procedures among persons with body dysmorphic disorder
- **Authors:** Crerand CE, Menard W, Phillips KA (2010) · **Venue:** Annals of plastic surgery
- **Relevance (Agent 2.5):** `core_primary` (82.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `neuroscience` | **Track:** `neurobiology_genetics` | **Design Hint:** `review_or_commentary` | **Citations:** 68 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Persons with body dysmorphic disorder (BDD) frequently seek surgical and minimally invasive (MI) treatments to improve their appearance, but few studies have evaluated patient characteristics and outcomes. Surgical/MI treatment histories of 200 persons with BDD were cross-sectionally/retrospectively evaluated. Clinical and demographic characteristics of persons who received such treatments (n = 42) were compared to those who had not (n = 158). Outcomes and reasons for nonreceipt of requested procedures were examined. Receivers of surgical/MI treatments reported less severe current BDD symptoms and delusionality than persons who did not receive such treatments. Surgical/MI treatments were more likely than other cosmetic procedures to decrease preoccupation with the treated body part; however, overall BDD severity improved with only 2.3% of treatments. Cost and physician refusal were the most common reasons requested treatment was not received. However, physicians were more likely to provide requested surgical/MI treatment than other types of requested cosmetic treatment, despite the poor longer-term outcome.
```

### Paper 40/44 — `P-C70FB80C17`
- **paper_id:** `P-C70FB80C17`
- **Title:** Childhood abuse and neglect in body dysmorphic disorder
- **Authors:** Didie ER, Tortolani CC, Pope CG, Menard W et al. (2006) · **Venue:** Child abuse & neglect
- **Relevance (Agent 2.5):** `core_primary` (88.0/100 — Primary focus on Body Dysmorphia (BDD))
- **Discipline Hint:** `developmental_psychology` | **Track:** `social_cultural_historical` | **Design Hint:** `qualitative` | **Citations:** 65 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective No published studies have examined childhood abuse and neglect in body dysmorphic disorder (BDD). This study examined the prevalence and clinical correlates of abuse and neglect in individuals with this disorder. Methods Seventy-five subjects (69.3% female, mean age=35.4+/-12.0) with DSM-IV BDD completed the Childhood Trauma Questionnaire and were interviewed with other reliable and valid measures. Results Of these subjects, 78.7% reported a history of childhood maltreatment: emotional neglect (68.0%), emotional abuse (56.0%), physical abuse (34.7%), physical neglect (33.3%), and sexual abuse (28.0%). Forty percent of subjects reported severe maltreatment. Among females (n=52), severity of reported abuse and neglect were .32-.57 standard deviation units higher than norms for a health maintenance organization (HMO) sample of women. Severity of sexual abuse was the only type of maltreatment significantly associated with current BDD severity (r=.23, p=.047). However, severity of sexual abuse did not predict current BDD severity in a simultaneous multiple regression analysis with age and current treatment status. There were other significant associations with childhood maltreatment: history of attempted suicide was related to emotional (p=.004), physical (p=.014), and sexual abuse (p=.038). Childhood emotional abuse was associated with a lifetime substance use disorder (r=.26, p=.02), and physical abuse was negatively associated with a lifetime mood disorder (r=-.37, p=.001). Conclusions A high proportion of individuals with BDD reported childhood abuse and neglect. Certain types of abuse and neglect appear modestly associated with BDD symptom severity and with gender, suicidality, and certain disorders.
```

### Paper 41/44 — `P-226CCC010D`
- **paper_id:** `P-226CCC010D`
- **Title:** The relationship of obsessive-compulsive disorder to possible spectrum disorders: results from a family study
- **Authors:** Bienvenu OJ, Samuels JF, Riddle MA, Hoehn-Saric R et al. (2000) · **Venue:** Biological psychiatry
- **Relevance (Agent 2.5):** `comorbidity_interface` (54.0/100 — Centers on another condition (obsessive-compulsive disorder) with secondary mention)
- **Discipline Hint:** `genetics` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 295 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background The familial relationship between obsessive-compulsive disorder (OCD) and "obsessive-compulsive spectrum" disorders is unclear. This study investigates the relationship of OCD to somatoform disorders (body dysmorphic disorder [BDD] and hypochondriasis), eating disorders (e.g., anorexia nervosa and bulimia nervosa), pathologic "grooming" conditions (e.g., nail biting, skin picking, trichotillomania), and other impulse control disorders (e.g., kleptomania, pathologic gambling, pyromania) using blinded family study methodology. Methods Eighty case and 73 control probands, as well as 343 case and 300 control first-degree relatives, were examined by psychiatrists or Ph.D. psychologists using the Schedule for Affective Disorders and Schizophrenia-Lifetime Anxiety version. Two experienced psychiatrists independently reviewed all diagnostic information and made final consensus diagnoses using DSM-IV criteria. Results Body dysmorphic disorder, hypochondriasis, any eating disorder, and any grooming condition occurred more frequently in case probands. In addition, BDD, either somatoform disorder, and any grooming condition occurred more frequently in case relatives, whether or not case probands also had the same diagnosis. Conclusions These findings indicate that certain somatoform and pathologic grooming conditions are part of the familial OCD spectrum. Though other "spectrum" conditions may resemble OCD, they do not appear to be important parts of the familial spectrum.
```

### Paper 42/44 — `P-175B485DEA`
- **paper_id:** `P-175B485DEA`
- **Title:** The prevalence of body dysmorphic disorder in the United States adult population
- **Authors:** Koran LM, Abujaoude E, Large MD, Serpe RT (2008) · **Venue:** CNS spectrums
- **Relevance (Agent 2.5):** `core_primary` (96.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `epidemiology` | **Track:** `epidemiology_public_health` | **Design Hint:** `qualitative` | **Citations:** 239 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Objective In clinical samples, body dysmorphic disorder (BDD) is associated with substantial suffering and reduced quality of life. Limited surveys report widely varying prevalence estimates. To better establish the prevalence of BDD, we conducted a United States nationwide prevalence survey. Method We conducted a random sample national household telephone survey in the spring and summer of 2004 and interviewed 2,513 adults, of whom 2,048 qualified for the BDD-module administration. The computer-assisted, structured interviews, conducted by trained lay interviewers, addressed Diagnostic and Statistical Manual of Mental Disorders, Fourth Edition criteria for BDD, along with information regarding several impulse-control disorders and the respondents' financial and demographic data. Results The rate of response was 56.3%, which compared favorably with rates in federal national health surveys. The cooperation rate was 97.6%. Respondents included a higher percentage of women and people >55 years of age than in the US adult population, and a lower percentage of Hispanics. The estimated point prevalence of DSM-IV BDD among respondents was 2.4% (49/2,048) (by gender: 2.5% for women, 2.2% for men), exceeding the prevalence of schizophrenia and bipolar disorder type I and about that of generalized anxiety disorder. BDD prevalence decreased after 44 years of age, and a larger proportion of BDD respondents were never married. Of those meeting DSM-IV criteria for BDD, 90% (45/49) met the DSM-IV distress criterion, and 51% (25/49) met the interference-with-functioning criterion. Conclusion A study using clinically valid interviews is needed to evaluate these results. Such studies could inform treatment by documenting rates of seeking treatment from various sources, suicide attempt rates, and the prevalence of comorbid conditions.
```

### Paper 43/44 — `P-8FAF8DE16A`
- **paper_id:** `P-8FAF8DE16A`
- **Title:** Body dysmorphic disorder: a treatment synthesis and consensus on behalf of the International College of Obsessive-Compulsive Spectrum Disorders and the Obsessive Compulsive and Related Disorders Network of the European College of Neuropsychopharmacology
- **Authors:** Castle D, Beilharz F, Phillips KA, Brakoulias V et al. (2021) · **Venue:** International clinical psychopharmacology
- **Relevance (Agent 2.5):** `core_primary` (90.0/100 — Primary focus on Body Dysmorphia (BDD) (landmark/synthesis design))
- **Discipline Hint:** `psychopharmacology` | **Track:** `mainstream_clinical` | **Design Hint:** `review_or_commentary` | **Citations:** 31 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Body dysmorphic disorder (BDD) is characterized by a preoccupation with a perceived appearance flaw or flaws that are not observable to others. BDD is associated with distress and impairment of functioning. Psychiatric comorbidities, including depression, social anxiety, and obsessive-compulsive disorder are common and impact treatment. Treatment should encompass psychoeducation, particularly addressing the dangers associated with cosmetic procedures, and may require high doses of selective serotonin reuptake inhibitors* (SSRI*) and protracted periods to establish full benefit. If there is an inadequate response to SSRIs, various adjunctive medications can be employed including atypical antipsychotics*, anxiolytics*, and the anticonvulsant levetiracetam*. However, large-scale randomized controlled trials are lacking and BDD is not an approved indication for these medications. Oxytocin* may have a potential role in treating BDD, but this requires further exploration. Cognitive-behavioural therapy has good evidence for efficacy for BDD, and on-line and telephone-assisted forms of therapy are showing promise. CBT for BDD should be customized to address such issues as mirror use, perturbations of gaze, and misinterpretation of others' emotions, as well as overvalued ideas about how others view the individual.
```

### Paper 44/44 — `P-36E3F06EAF`
- **paper_id:** `P-36E3F06EAF`
- **Title:** A network perspective on body dysmorphic disorder and major depressive disorder
- **Authors:** Summers BJ, Aalbers G, Jones PJ, McNally RJ et al. (2020) · **Venue:** Journal of affective disorders
- **Relevance (Agent 2.5):** `comorbidity_interface` (64.0/100 — Cross-diagnosis comorbidity / boundary interaction with major depressive disorder)
- **Discipline Hint:** `philosophy_of_psychiatry` | **Track:** `broad_landscape` | **Design Hint:** `philosophical_conceptual` | **Citations:** 20 | **Text Depth:** `abstract_only`
- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**
```text
Background Body dysmorphic disorder (BDD) is a highly debilitating mental disorder associated with notable psychosocial impairment and high rates of suicidality. This study investigated BDD from a network perspective, which conceptualizes mental disorders as systems of symptoms that cause and exacerbate one another (e.g., preoccupation with perceived appearance defect triggering compulsive checking in the mirror). Methods In a sample of BDD patients (N = 148), we used cross-sectional network models to explore the network structure of 1) BDD symptoms and 2) BDD symptoms and major depressive disorder (MDD) symptoms, and tested which symptoms were most central (i.e., most strongly associated to other symptoms). Results Interference in functioning due to appearance-related compulsions (BDD), feelings of worthlessness (MDD), and loss of pleasure (MDD) were most central. Conclusion These symptoms were most strongly predictive of other BDD and MDD symptoms and may be features of BDD that warrant prioritization in theory development and treatment. A limitation of our study is that the precision of these findings may be limited due to a small sample size relative to the number of parameters. Replication studies in larger samples of BDD patients are needed.
```
