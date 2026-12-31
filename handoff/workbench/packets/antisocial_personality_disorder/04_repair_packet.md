# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`antisocial_personality_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/antisocial_personality_disorder/04_hub_revised.json`
- **Requirement:** Increment `revision_count` by +1 and resolve EVERY flagged issue below.

---

# Agent 4B — Targeted Executive Hub Audit-Repair Specification (External Handoff)

## Role & Mission
You are **Agent 4B (Executive Hub Revision Specialist)** for **Nosology Atlas**.
Your prior Executive Hub draft (`02_hub_draft.json`) was checked by our programmatic Mechanical Gate and/or **Agent 6 (Independent Skeptical Auditor)**.

Your job is to produce a **clean, single-pass repaired version** (`04_hub_revised.json`) that resolves **every** mechanical failure, `"unsupported"` / `"overstated"` claim, and `"MUST FIX"` / `"FIX"` caveat raised by the auditor — while preserving everything that already passed verification.

---

## Hard Rules (Checked Programmatically & Re-Audited by Agent 6)
1. **Return ONLY a valid JSON object `{ ... }`** matching the exact Executive Hub schema below (no prose outside the JSON; a ` ```json ` fence is fine).
2. **Increment `revision_count`:** Set `"revision_count"` to at least `1` (previous `revision_count + 1`). Keep `"model_used"` accurately set to your model identifier.
3. **100% CITATION FIDELITY (HARD GATE):**
   - Cite ONLY `[P-XXXXXXXXXX]` IDs that appear verbatim in the **Source Paper Digest** below.
   - Remove or replace every invalid, swapped, or misattributed `[P-...]` tag flagged by the auditor.
   - Ensure every `key_takeaways[].citations`, `discipline_perspectives[].key_citations`, and `theory_comparisons[].citations` array includes **all** `[P-...]` IDs cited inline in that entry (never truncate source lists).
4. **FIX EVERY FLAGGED ISSUE — ZERO SHORTCUTS:**
   - Every `"unsupported"` verdict MUST be corrected or deleted so that **0** unsupported claims remain.
   - Every `"overstated"` verdict MUST be softened, properly qualified (sample size `n`, study design, comparator, confidence interval, null-result power caveat, or chronology), or backed by the exact paper that supports it.
   - Every numeric figure MUST match **Agent 5 Computed Analytics** verbatim, and BPS percentages MUST ALWAYS disclose the exact `bps_denominator_n` (deep-extracted `n`) rather than total surveyed papers.
   - If the auditor flagged an editorial tier label (e.g., a theory based on abstract-only works not counted in the deep-extracted tier census), disclose that explicitly in the text.
5. **DO NOT REGRESS:** Keep all 11 exact `dimension_id`s in `key_takeaways`, keep all 4 Broad Epistemic Approaches represented in `discipline_perspectives` (without lumping distinct granular disciplines), and keep 4–6 balanced entries in `theory_comparisons`.
6. **NO WEB SEARCH:** Everything you need is in the **Agent 5 Computed Analytics**, **Source Paper Digest**, **Auditor Feedback**, and **Prior Hub Draft** below. Never introduce facts or numbers that are not supported by the Source Paper Digest.

---

## Exact JSON Schema (`04_hub_revised.json`)
```json
{
  "model_used": "claude-external (or gemini-external)",
  "revision_count": 1,
  "overview_md": "3–4 tightly cited scholarly paragraphs (~350–480 words) with all flagged errors fixed.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "2–3 crisp, audit-hardened sentences strictly grounded in the Source Paper Digest.",
      "citations": ["P-XXXXXXXXXX", "P-YYYYYYYYYY"]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "2 sentences accurately reflecting surveyed vs. deep-extracted n and framing.",
      "primary_methods": "Key methods strictly matching the cited works.",
      "blind_spots": "1–2 concrete structural blind spots without uncited causal leaps.",
      "key_citations": ["P-XXXXXXXXXX"]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Name of explanatory or nosological model",
      "tier": "mainstream_consensus",
      "core_claim": "1–2 concise sentences stating the model's thesis charitably.",
      "evidence_status": "Accurate empirical/conceptual strength, sample sizes, and limitations.",
      "mainstream_response": "Accurate account of mainstream engagement without unsupported adoption claims.",
      "citations": ["P-XXXXXXXXXX"]
    }
  ]
}
```

---

## Issues To Repair
### Independent Auditor Feedback (Agent 6)
```json
{
  "claim_spot_checks": [
    {
      "module_id": "validity_state_of_research",
      "claim": "The diagnosis can be made consistently, with high agreement between two interviews in 80 volunteers (kappa 0.70) [P-F02A1B6BCD].",
      "cited_paper_id": "P-F02A1B6BCD",
      "verdict": "overstated",
      "note": "The kappa and sample match, but one agreement figure from a study validating an alcoholism genetics interview cannot carry a general claim that ASPD is diagnosed consistently. It compared two structured research interviews, not routine or forensic practice. It also sits uneasily beside the sociological charge of vague criteria [P-14559428F8], which the draft reports without connecting the two."
    },
    {
      "module_id": "mainstream_vs_fringe",
      "claim": "The certainty ratings reported from two Cochrane reviews of drug and psychological treatment are low or very low [P-7C042CB171] [P-5B9B12AC4E], which weakens the case for compulsion.",
      "cited_paper_id": "P-7C042CB171",
      "verdict": "overstated",
      "note": "Checked from the theory comparison. The ratings match, but the inference is the draft's own. The proposal's authors argue from the lack of effective remediation [P-73C2BE25A1], so weak evidence for existing treatments is their premise, not a rebuttal. The stronger objection is that no outcome data support the proposed intervention itself."
    },
    {
      "module_id": "interdisciplinary_interfaces",
      "claim": "The diagnosis also carries predictive weight: compared with controls, people with ASPD had raised odds of violence (OR 7.6, 95% CI 5.1-11.5) [P-2510061FC9].",
      "cited_paper_id": "P-2510061FC9",
      "verdict": "partially_supported",
      "note": "Checked from the overview. The estimate and interval match. The draft omits that comorbid substance use disorder was associated with heterogeneity between studies, and that a diagnosis built largely on harm to others, in the draft's own words, will overlap with violence as an outcome. The association is therefore partly circular."
    },
    {
      "module_id": "biopsychosocial_balance",
      "claim": "severe prenatal famine exposure early in pregnancy was associated with ASPD in Dutch men (adjusted OR 2.5, 95% CI 1.5-4.2) [P-4C9BBF02C0]",
      "cited_paper_id": "P-4C9BBF02C0",
      "verdict": "partially_supported",
      "note": "The estimate matches, but the exposure window was the first and/or second trimester, which is wider than 'early in pregnancy' suggests. The draft also leaves out that third-trimester exposure and moderate deficiency showed no association, a result that matters for any causal reading."
    },
    {
      "module_id": "historical_trajectory",
      "claim": "More recent authors favour dimensional traits and regard the DSM-5 alternative model as a vast improvement on earlier versions [P-1DB3B0BC3D].",
      "cited_paper_id": "P-1DB3B0BC3D",
      "verdict": "partially_supported",
      "note": "The content matches one review, but the wording turns a single paper into a general trend. It also omits that the same authors discuss possible problems from overlap with psychopathy."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "In a cohort of urban African American and Puerto Rican adults, high (HR = 2.74) and increasing (HR = 2.55) substance use from adolescence predicted ASPD onset [P-EE3E9D853D].",
      "cited_paper_id": "P-EE3E9D853D",
      "verdict": "supported",
      "note": "Both hazard ratios and the cohort match. The comparison group, no or low use, should be named."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "Only two of 36 oxytocin studies included people with ASPD, and they conflicted [P-6A41187022].",
      "cited_paper_id": "P-6A41187022",
      "verdict": "supported",
      "note": "Matches the digest and is a fair check on enthusiasm for oxytocin. The conflict concerned aggression, which the draft could specify."
    },
    {
      "module_id": "nosology_heterogeneity",
      "claim": "Offenders with ASPD, with and without psychopathy, showed similar executive impairments, although groups of 17 and 28 are too small to prove equivalence [P-694487D6B7].",
      "cited_paper_id": "P-694487D6B7",
      "verdict": "supported",
      "note": "Group sizes and result match, and the null comparison is handled correctly."
    }
  ],
  "disciplinary_balance_score": 81,
  "disciplinary_balance_note": "Philosophy, sociology and ethics are given real argumentative weight, and the absence of lived-experience and critical psychiatry papers is disclosed clearly. However, the public health paper was extracted but is neither cited nor given a perspective, the one phenomenology paper surveyed is not mentioned, and ethnic differences in prevalence are left out.",
  "fringe_fairness_score": 84,
  "fringe_fairness_note": "The eliminativist critique is stated charitably, including its authors' practical concession, and is answered by a cited defender. The compulsory habilitation proposal is rightly shown to lack outcome data, but the draft then rebuts it with evidence that its authors use as their own premise.",
  "tier_consistency_score": 80,
  "tier_consistency_note": "Every discipline count, BPS split and cited figure I checked by script matches the packet. The faults are inferential: a single kappa becomes general diagnostic consistency, violence is called prediction without noting overlap with the criteria, and one review becomes a trend.",
  "flagged_caveats": [
    "Overstated claim, validity_state_of_research. Replace 'The diagnosis can be made consistently, with high agreement between two interviews in 80 volunteers (kappa 0.70) [P-F02A1B6BCD].' with 'In one study of 80 volunteers, two structured research interviews showed high agreement on the diagnosis (kappa 0.70), which does not establish consistency in routine or forensic practice [P-F02A1B6BCD].'",
    "Overstated claim, compulsory moral neurohabilitation comparison. Replace 'The certainty ratings reported from two Cochrane reviews of drug and psychological treatment are low or very low [P-7C042CB171] [P-5B9B12AC4E], which weakens the case for compulsion.' with 'Two Cochrane reviews rate the certainty of evidence for existing drug and psychological treatments as low or very low [P-7C042CB171] [P-5B9B12AC4E]. The authors take the lack of effective treatment as a reason for their proposal, but it provides no evidence that the proposed intervention would work.'",
    "Partially supported claim, overview. Replace 'The diagnosis also carries predictive weight: compared with controls, people with ASPD had raised odds of violence (OR 7.6, 95% CI 5.1-11.5) [P-2510061FC9].' with 'The diagnosis is also associated with serious outcomes: compared with controls, people with ASPD had raised odds of violence (OR 7.6, 95% CI 5.1-11.5), although comorbid substance use disorder contributed to differences between studies [P-2510061FC9]. Because the diagnosis is itself defined largely by harm to others, some of this link is expected.' Then change 'Prediction does not settle' to 'This association does not settle'.",
    "Partially supported claim, biopsychosocial_balance. Replace 'severe prenatal famine exposure early in pregnancy was associated with ASPD in Dutch men (adjusted OR 2.5, 95% CI 1.5-4.2) [P-4C9BBF02C0]' with 'severe prenatal famine exposure in the first and/or second trimester, but not the third, was associated with ASPD in Dutch men (adjusted OR 2.5, 95% CI 1.5-4.2) [P-4C9BBF02C0]'.",
    "Partially supported claim, historical_trajectory. Replace 'More recent authors favour dimensional traits and regard the DSM-5 alternative model as a vast improvement on earlier versions [P-1DB3B0BC3D].' with 'One 2022 review favours work on dimensional traits and regards the DSM-5 alternative model as a vast improvement on earlier versions, while noting possible problems from its overlap with psychopathy [P-1DB3B0BC3D].'",
    "Omitted finding, cross_cultural_demographic: the US survey also found that rates differed by ethnic group [P-A9299A2899]. Report this together with the digest's caution that the text does not test why, and with the draft's own point that rule-breaking criteria may count social disadvantage and policing.",
    "Treatment omissions: the psychological review found no evidence of a difference for CBT added to usual treatment on physical aggression (OR 0.92, 95% CI 0.28 to 3.07) [P-5B9B12AC4E], and one study of 60 participants reported that phenytoin may reduce aggressive acts in male prisoners [P-7C042CB171]. Both belong in treatment_landscape with their low or very low certainty.",
    "The contingency management result is very small (MD -0.08, 95% CI -0.14 to -0.02) [P-5B9B12AC4E]. Give the figure so that readers do not take 'may improve social functioning' as a meaningful clinical gain.",
    "The public health paper on barriers to the mentalization-based treatment trial [P-6FD500177C] was extracted but is not cited, and public health has no perspective. The phenomenology paper surveyed was not extracted. State both.",
    "The DRD2 study [P-FED60B94C9] is about alcoholism and used ASPD only to subtype cases. It says little about ASPD genetics and should not stand as the main example of early genetic work on the disorder."
  ],
  "limitations": [
    "9 of the 44 extracted papers rest on scout-written summaries, not abstracts, including the sociological critique, the history, the UK guideline and both genome-wide studies.",
    "P-DEF8B19E1F and P-9F568CABD4 are citation-level only, so Charland's moral critique was checked only through later papers.",
    "Only 4 of the 44 extracted papers were read in full text.",
    "92.8% of papers with known geography are from WEIRD institutions, and no lived-experience or critical psychiatry paper was found.",
    "Many samples are male offenders, or combine ASPD with conduct disorder or general antisocial behaviour, so findings may not apply to ASPD in women or in the community.",
    "This audit was performed by Claude on a hub that may also have been authored by Claude, so it is not a cross-model audit."
  ],
  "model_used": "claude-opus-5-6"
}
```

---

## Prior Executive Hub Draft (`02_hub_draft.json`)
```json
{
  "model_used": "claude-opus-5-6",
  "revision_count": 0,
  "overview_md": "Antisocial Personality Disorder (ASPD) is a diagnosis defined largely by harm to other people, which places it between psychiatry, criminal justice and moral philosophy. This review surveyed 292 papers and deep-extracted 44. The corpus-derived Validity Index is 72.8 and the corpus-derived Controversy Index is 95.0; both describe this literature and are not measures of biological truth. In a nationally representative US sample, lifetime prevalence was 3.6% [P-A9299A2899]. The diagnosis also carries predictive weight: compared with controls, people with ASPD had raised odds of violence (OR 7.6, 95% CI 5.1-11.5) [P-2510061FC9].\n\nPrediction does not settle whether ASPD is a mental disorder. One philosophical analysis argues that harm to the individual has been replaced by harm to others, and that the arguments for removing the diagnosis outweigh those for keeping it [P-6091F101D2]. Another defends the view that Cluster B disorders are fundamentally mental and not merely moral [P-0F016E118D]. Its relation to psychopathy is also disputed, with one position treating criminal behaviour as a correlate and not a component of psychopathy [P-631A467AC9].\n\nAcross the 44 deep-extracted papers, framing averages 40.5% biological, 34.8% psychological and 24.7% social. The 22 biological-approach papers average 57.2% biological, while the 7 social-approach papers average 47.1% social. Interdisciplinary Cohesion is 66.7, and cohesion between the four broad approaches is 56.1. Development offers common ground. Adult antisocial behaviour virtually required antisocial behaviour in childhood, yet most antisocial children did not become antisocial adults [P-776900B7FD].\n\nBiological findings are suggestive but mostly small or indirect. Twenty-one volunteers with ASPD showed an 11.0% reduction in prefrontal gray matter volume [P-CDA878B1D8]. Genome-wide research concerns broad antisocial behaviour, not the diagnosis [P-461A407B27].\n\nTreatment evidence is weak. Cochrane reviewers rated the certainty of drug evidence as very low for every outcome [P-7C042CB171], and found usable data on psychological treatment from only 10 studies with 605 participants [P-5B9B12AC4E]. This is a lack of evidence, not proof that treatment fails. UK guidance notes that people with ASPD have tended to be excluded from services [P-48AE11A7CB]. Of the 250 papers with known geography, 92.8% come from WEIRD institutions, and no paper classified as lived experience was found.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "The corpus-derived Validity Index is 72.8. The diagnosis can be made consistently, with high agreement between two interviews in 80 volunteers (kappa 0.70) [P-F02A1B6BCD]. Its conceptual basis is weaker: critics argue that it falls outside the general concept of mental disorder because harm to others replaces harm to the individual [P-6091F101D2]. A treatment trial protocol describes ASPD as under-researched, with no established treatment of choice [P-16109C6CD0].",
      "citations": [
        "P-F02A1B6BCD",
        "P-6091F101D2",
        "P-16109C6CD0"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "The corpus-derived Controversy Index is 95.0. The main dispute is whether the diagnosis medicalises wrongdoing, a charge pressed in one analysis [P-6091F101D2] and resisted in another [P-0F016E118D]. A sociological critique argues that vague criteria and little solid evidence did not prevent wide acceptance, and examines the label's effect on offenders [P-14559428F8]. A proposal for compulsory moral habilitation, offered without outcome data, shows the ethical stakes [P-73C2BE25A1].",
      "citations": [
        "P-6091F101D2",
        "P-0F016E118D",
        "P-14559428F8",
        "P-73C2BE25A1"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "The 44 deep-extracted papers average 40.5% biological, 34.8% psychological and 24.7% social framing, which describes the literature selected, not the causes of ASPD. Biological and social influences meet in several studies: severe prenatal famine exposure early in pregnancy was associated with ASPD in Dutch men (adjusted OR 2.5, 95% CI 1.5-4.2) [P-4C9BBF02C0]. In 753 participants, early parental warmth was linked to fewer later ASPD symptoms through lower callous-unemotional traits [P-C9F8B123A8].",
      "citations": [
        "P-4C9BBF02C0",
        "P-C9F8B123A8"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "Historical work traces separate currents of thought behind sociopathy, ASPD and psychopathy, and notes that clinicians have long struggled with treatment and nosological status [P-1962DEE2C2]. Longitudinal research published in 1978 found that the variety of childhood behaviours predicted adult outcome better than any single behaviour [P-776900B7FD]. More recent authors favour dimensional traits and regard the DSM-5 alternative model as a vast improvement on earlier versions [P-1DB3B0BC3D].",
      "citations": [
        "P-1962DEE2C2",
        "P-776900B7FD",
        "P-1DB3B0BC3D"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "Interdisciplinary Cohesion is 66.7, and cohesion between the four broad approaches is 56.1. Substance use is the strongest clinical interface, since virtually all associations between ASPD and specific substance use disorders were positive and statistically significant [P-A9299A2899]. ASPD was more frequent among people with bipolar disorder, especially type I, where overlapping impulsive behaviour makes misdiagnosis common [P-4AF801F780]. Parental ASPD was also associated with ADHD in children [P-BA04E4BDF6].",
      "citations": [
        "P-A9299A2899",
        "P-4AF801F780",
        "P-BA04E4BDF6"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 13 were coded mainstream consensus, 24 active debate, 4 heterodox minority and 3 historical; none was coded fringe. The heterodox group is mixed: it includes the proposal to eliminate the diagnosis [P-6091F101D2] and a single case of ketamine-assisted psychotherapy with several concurrent treatments [P-F347CA435C]. The first is a conceptual argument, while the second cannot show that the drug worked.",
      "citations": [
        "P-6091F101D2",
        "P-F347CA435C"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "ASPD is not uniform. Among 96 male offenders with the diagnosis, 71.9% showed mainly impulsive aggression and 28.1% premeditated aggression [P-3B5DDADA58]. Factor analysis did not sustain the 2-factor model of the PCL-R and favoured three factors under a broader psychopathy construct [P-DD3094ADC7]. Offenders with ASPD, with and without psychopathy, showed similar executive impairments, although groups of 17 and 28 are too small to prove equivalence [P-694487D6B7].",
      "citations": [
        "P-3B5DDADA58",
        "P-DD3094ADC7",
        "P-694487D6B7"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "Only 4 of the 44 deep-extracted papers were read in full text; 20 report a usable sample size (median 127). Biological samples are often very small, as in a PET study of 16 people with ASPD and 16 controls that calls for replication [P-9DA78A2423]. Early genetic work included a failed replication for alcoholism, with no significant difference by ASPD subtype but only 44 cases [P-FED60B94C9]. A 2022 genome-wide study reported associations in FOXP2 for broad antisocial behaviour, which is wider than ASPD [P-461A407B27].",
      "citations": [
        "P-9DA78A2423",
        "P-FED60B94C9",
        "P-461A407B27"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "No treatment is established. The Cochrane drug review included 11 studies, had data from four, and rated certainty very low throughout [P-7C042CB171]. In the psychological review, one study of 83 participants suggested that contingency management may improve social functioning, with low certainty [P-5B9B12AC4E]. Mentalization-based treatment has a trial protocol for 302 male offenders but no results in this catalogue [P-16109C6CD0]. Only two of 36 oxytocin studies included people with ASPD, and they conflicted [P-6A41187022].",
      "citations": [
        "P-7C042CB171",
        "P-5B9B12AC4E",
        "P-16109C6CD0",
        "P-6A41187022"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "Of the 250 papers with known geography, 92.8% are from WEIRD institutions. US survey data found antisocial syndromes more likely in men and in people who were younger, of lower socioeconomic status or urban [P-A9299A2899]. In a cohort of urban African American and Puerto Rican adults, high (HR = 2.74) and increasing (HR = 2.55) substance use from adolescence predicted ASPD onset [P-EE3E9D853D]. Prison research concludes that sex and race subgroups must be considered together when predicting violent crime [P-7B114445DE].",
      "citations": [
        "P-A9299A2899",
        "P-EE3E9D853D",
        "P-7B114445DE"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "No paper classified as lived experience was found, so the voices of people with the diagnosis are largely missing. What exists comes from professionals: experienced therapists stressed being firm, authentic, non-judgmental and genuinely involved [P-4111AA5217], and six clinicians described barriers in running a community service [P-5AE6BFA153]. The label's effects on offenders are discussed by a sociologist, not reported by those labelled [P-14559428F8].",
      "citations": [
        "P-4111AA5217",
        "P-5AE6BFA153",
        "P-14559428F8"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry treats ASPD as a lasting personality disorder with serious risks, including violence and recidivism [P-2510061FC9]. UK guidance covers treatment, management and prevention across primary, secondary and forensic care [P-48AE11A7CB]. (134 surveyed; 9 deep-extracted: 26.0% bio, 47.6% psycho, 26.4% social.)",
      "primary_methods": "Diagnostic interviews, clinical guidelines, meta-analysis and offender samples.",
      "blind_spots": "Risk to others can crowd out the suffering and treatment needs of the person diagnosed. Samples of male offenders may not apply to women or to community groups [P-3B5DDADA58].",
      "key_citations": [
        "P-2510061FC9",
        "P-48AE11A7CB",
        "P-3B5DDADA58"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience links antisocial behaviour to prefrontal, amygdala and cingulate function. A meta-analysis of 513 cases and 488 controls found connectivity deficits across these regions [P-E57DDD5CCD]. (20 surveyed; 4 deep-extracted: 85.0% bio, 11.5% psycho, 3.5% social.)",
      "primary_methods": "Structural MRI, resting-state and task fMRI, and PET.",
      "blind_spots": "Many samples combine conduct disorder, ASPD and general antisocial behaviour, so results are not specific. Group differences cannot establish cause, and brain change after a single oxytocin dose is not clinical benefit [P-E60BB20D3B].",
      "key_citations": [
        "P-E57DDD5CCD",
        "P-E60BB20D3B"
      ]
    },
    {
      "discipline": "genetics",
      "framing": "Genetics studies inherited and epigenetic contributions. Genome-wide work on broad antisocial behaviour identified associations in FOXP2 and negative genetic correlations with education [P-461A407B27]. (18 surveyed; 5 deep-extracted: 81.0% bio, 6.2% psycho, 12.8% social.)",
      "primary_methods": "Genome-wide association, candidate variants, polygenic scores and methylation studies.",
      "blind_spots": "The phenotype studied is usually wider than the diagnosis. A candidate variant finding relies partly on mouse behaviour [P-A4567C5BCB], and genetic correlation with education can be misread as biological destiny when social position is involved.",
      "key_citations": [
        "P-461A407B27",
        "P-A4567C5BCB"
      ]
    },
    {
      "discipline": "psychopharmacology",
      "framing": "Psychopharmacology looks for drugs that reduce aggression, but the evidence comes from unreplicated single reports [P-7C042CB171]. Oxytocin reduced right amygdala reactivity to angry faces in a controlled imaging study [P-AB97166D7D]. (8 surveyed; 4 deep-extracted: 70.0% bio, 24.5% psycho, 5.5% social.)",
      "primary_methods": "Placebo-controlled trials, single-dose imaging studies and systematic review.",
      "blind_spots": "No study in the Cochrane review set out to recruit people because they had ASPD [P-7C042CB171]. Reconviction, quality of life and engagement with services went unreported, although these are outcomes that matter to patients and the public.",
      "key_citations": [
        "P-7C042CB171",
        "P-AB97166D7D"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology focuses on traits, measurement and the working relationship. It warns against confusing a psychopathy checklist with psychopathy itself [P-631A467AC9]. (23 surveyed; 5 deep-extracted: 9.0% bio, 70.0% psycho, 21.0% social.)",
      "primary_methods": "Factor analysis, therapy trials and qualitative interviews with therapists.",
      "blind_spots": "Most evidence on the therapeutic relationship reflects therapists' views, and patients were not reported as participants [P-4111AA5217]. The setting of coercion and probation can recede from view.",
      "key_citations": [
        "P-631A467AC9",
        "P-4111AA5217"
      ]
    },
    {
      "discipline": "cognitive_psychology",
      "framing": "Cognitive psychology connects ASPD with weaker executive function. In a twin sample of 765, more ASPD symptoms went with lower Common Executive Function, an association that was primarily genetic [P-50C42DC406]. (5 surveyed; 2 deep-extracted: 47.5% bio, 45.0% psycho, 7.5% social.)",
      "primary_methods": "Neuropsychological tasks in offenders and twin modelling.",
      "blind_spots": "Laboratory tasks do not capture choices made under threat, poverty or intoxication. Offender groups were small, so apparent similarities between subgroups remain uncertain [P-694487D6B7].",
      "key_citations": [
        "P-50C42DC406",
        "P-694487D6B7"
      ]
    },
    {
      "discipline": "developmental_psychology",
      "framing": "Developmental psychology sees ASPD as one possible end of a path that begins in childhood. Callous-unemotional traits in Grade 7 predicted 5 of 6 antisocial outcomes, including ASPD diagnosis [P-79561AE24C]. (9 surveyed; 5 deep-extracted: 25.0% bio, 39.0% psycho, 36.0% social.)",
      "primary_methods": "Long-term cohorts, mediation models and narrative review.",
      "blind_spots": "Tracing adults back to childhood overstates continuity, because most antisocial children do not become antisocial adults [P-776900B7FD]. Early labelling may itself carry harm that these studies do not measure.",
      "key_citations": [
        "P-79561AE24C",
        "P-776900B7FD"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology estimates how common ASPD is and which exposures precede it, reporting 3.6% lifetime prevalence in the US [P-A9299A2899]. Dutch famine data suggest that severe early prenatal malnutrition may raise risk [P-4C9BBF02C0]. (59 surveyed; 4 deep-extracted: 35.0% bio, 23.8% psycho, 41.2% social.)",
      "primary_methods": "National surveys, retrospective cohorts and longitudinal community studies.",
      "blind_spots": "Criteria based on rule-breaking may count social disadvantage and policing as well as personality. The famine study included only men and used ICD-6 diagnoses [P-4C9BBF02C0].",
      "key_citations": [
        "P-A9299A2899",
        "P-4C9BBF02C0"
      ]
    },
    {
      "discipline": "sociology",
      "framing": "Sociology asks how ASPD came to be widely accepted despite, in one author's view, vague criteria and little solid empirical support [P-14559428F8]. A second study examines how sex, race and psychopathology act together in predicting violent crime [P-7B114445DE]. (2 surveyed; 1 deep-extracted: 5.0% bio, 15.0% psycho, 80.0% social.)",
      "primary_methods": "Critical analysis of forensic use and analysis of prisoner data.",
      "blind_spots": "Critique of the label can understate harm to victims and evidence of predictive value. Only one of the two papers was deep-extracted.",
      "key_citations": [
        "P-14559428F8",
        "P-7B114445DE"
      ]
    },
    {
      "discipline": "history_of_psychiatry",
      "framing": "History shows that today's diagnosis inherits several overlapping ideas, including sociopathy and psychopathy [P-1962DEE2C2]. (1 surveyed; 1 deep-extracted: 20.0% bio, 40.0% psycho, 40.0% social.)",
      "primary_methods": "Review of concepts in psychiatric writing.",
      "blind_spots": "A history of ideas says little about the people who were labelled or confined. A single historical paper cannot represent the field.",
      "key_citations": [
        "P-1962DEE2C2"
      ]
    },
    {
      "discipline": "philosophy_of_psychiatry",
      "framing": "Philosophy asks whether harming others can be enough for a mental disorder, and one analysis concludes that ASPD should be removed from the manuals [P-6091F101D2]. A contrary view defends Cluster B disorders as fundamentally mental [P-0F016E118D]. (4 surveyed; 1 deep-extracted: 10.0% bio, 25.0% psycho, 65.0% social.)",
      "primary_methods": "Conceptual analysis of harm, dysfunction and moral judgement.",
      "blind_spots": "Conceptual argument may give little weight to practical consequences, though the eliminativist authors grant practical reasons for keeping the diagnosis. Charland's moral critique is known here only through later papers [P-9F568CABD4].",
      "key_citations": [
        "P-6091F101D2",
        "P-0F016E118D",
        "P-9F568CABD4"
      ]
    },
    {
      "discipline": "bioethics_law",
      "framing": "Bioethics considers what may be done to people with the diagnosis. One proposal would justify compulsory moral habilitation in specific cases on public safety grounds [P-73C2BE25A1]. (5 surveyed; 2 deep-extracted: 39.0% bio, 34.0% psycho, 27.0% social.)",
      "primary_methods": "Ethical argument and legal commentary.",
      "blind_spots": "Arguments from public safety can overlook consent, error and unequal enforcement. A legal commentary on insanity and ASPD was available only as a citation, so its content is not reported [P-DEF8B19E1F]. No critical psychiatry or lived-experience paper was found to test these claims.",
      "key_citations": [
        "P-73C2BE25A1",
        "P-DEF8B19E1F"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Developmental continuity model",
      "tier": "mainstream_consensus",
      "core_claim": "ASPD usually follows antisocial behaviour in childhood, shaped by individual traits and family environment [P-776900B7FD].",
      "evidence_status": "Supported by longitudinal samples, including prediction of ASPD from callous-unemotional traits in 754 young people [P-79561AE24C]. Most antisocial children do not become antisocial adults, so prediction for any one child is limited.",
      "mainstream_response": "This underlies clinical emphasis on early identification of conduct problems [P-0B21394710].",
      "citations": [
        "P-776900B7FD",
        "P-79561AE24C",
        "P-0B21394710"
      ]
    },
    {
      "theory_name": "Neurobiological deficit model",
      "tier": "active_debate",
      "core_claim": "Differences in prefrontal, amygdala and autonomic function contribute to antisocial behaviour in ASPD [P-CDA878B1D8].",
      "evidence_status": "Supported by a small structural study and a meta-analysis of connectivity [P-E57DDD5CCD], but samples are mixed and designs cannot show cause. Molecular findings such as lower amygdala FAAH need replication [P-9DA78A2423].",
      "mainstream_response": "Accepted as one line of research; no biological test for ASPD is established in this literature.",
      "citations": [
        "P-CDA878B1D8",
        "P-E57DDD5CCD",
        "P-9DA78A2423"
      ]
    },
    {
      "theory_name": "Psychopathy as related but distinct",
      "tier": "active_debate",
      "core_claim": "Psychopathy is not merely a violent variant of ASPD, and criminal behaviour is a correlate, not a component, of it [P-631A467AC9].",
      "evidence_status": "Factor analysis supports interpersonal and affective dimensions beyond conduct [P-DD3094ADC7]. Some cognitive impairments are shared whether or not psychopathy is present, although the groups compared were small [P-694487D6B7].",
      "mainstream_response": "The DSM-5 alternative model responds by describing ASPD through dimensional traits, and is seen by some as a vast improvement [P-1DB3B0BC3D].",
      "citations": [
        "P-631A467AC9",
        "P-DD3094ADC7",
        "P-694487D6B7",
        "P-1DB3B0BC3D"
      ]
    },
    {
      "theory_name": "Adversity and gene-environment pathway",
      "tier": "active_debate",
      "core_claim": "Early adversity affects later antisocial behaviour partly through biological change, such as methylation of the serotonin transporter promoter after childhood sexual abuse [P-68BCC5C508].",
      "evidence_status": "Based on 155 women, with methylation measured in cell lines and not in brain tissue [P-68BCC5C508]. Prenatal famine findings also point to early environmental influence [P-4C9BBF02C0].",
      "mainstream_response": "Broadly compatible with multifactorial accounts of risk [P-0B21394710], but specific mechanisms remain unconfirmed.",
      "citations": [
        "P-68BCC5C508",
        "P-4C9BBF02C0",
        "P-0B21394710"
      ]
    },
    {
      "theory_name": "Eliminativist critique",
      "tier": "heterodox_minority",
      "core_claim": "ASPD is defined by harm to others and by social norms, so it should not count as a mental disorder [P-6091F101D2].",
      "evidence_status": "A conceptual argument, not an empirical test. Sociological work adds that acceptance outran solid evidence [P-14559428F8], while predictive links with violence show usefulness without proving disorder [P-2510061FC9].",
      "mainstream_response": "Defenders argue that Cluster B disorders are fundamentally mental [P-0F016E118D]; the critics themselves accept practical reasons for retaining the diagnosis.",
      "citations": [
        "P-6091F101D2",
        "P-14559428F8",
        "P-2510061FC9",
        "P-0F016E118D"
      ]
    },
    {
      "theory_name": "Compulsory moral neurohabilitation",
      "tier": "heterodox_minority",
      "core_claim": "Undeveloped moral feeling in conduct disorder and ASPD should be corrected, possibly with neurotechnologies and in some cases under compulsion [P-73C2BE25A1].",
      "evidence_status": "An ethical proposal that presents no outcome data. The certainty ratings reported from two Cochrane reviews of drug and psychological treatment are low or very low [P-7C042CB171] [P-5B9B12AC4E], which weakens the case for compulsion.",
      "mainstream_response": "Guidance instead covers treatment, management and prevention and notes that people with ASPD have tended to be excluded from services [P-48AE11A7CB].",
      "citations": [
        "P-73C2BE25A1",
        "P-7C042CB171",
        "P-5B9B12AC4E",
        "P-48AE11A7CB"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Antisocial Personality Disorder (`antisocial_personality_disorder`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 292 | Deep Extracted: 44 | Research Depth: 91.8/100 (Comprehensive)
- Mechanical Gate: citations 172/172 (100.0%), verbatim quotes 55/55 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 292, "extracted_papers": 44, "extracted_full_text_count": 4, "full_text_count": 20, "abstract_only_count": 272, "metadata_only_count": 0, "full_text_pct": 6.8, "total_citations": 46442, "median_citations": 82.5, "median_sample_size": 127, "empirical_with_sample_n": 20, "year_min": 1978, "year_max": 2026, "unclassified_reference_edges": 135, "bps_framing_divergence": 66.4, "extracted_evidence_pyramid": {"qualitative": 3, "genetics_gwas": 3, "historical": 1, "philosophical_conceptual": 5, "clinical_guideline": 1, "review_or_commentary": 5, "epidemiological_cohort": 14, "systematic_review": 2, "meta_analysis": 5, "neuroimaging": 2, "rct": 3}}, "approach_counts_surveyed": {"biological": 180, "psychological": 37, "social": 65, "philosophical": 10}, "discipline_counts_surveyed": {"psychiatry": 134, "neuroscience": 20, "genetics": 18, "psychopharmacology": 8, "clinical_psychology": 23, "cognitive_psychology": 5, "developmental_psychology": 9, "epidemiology": 59, "public_health": 3, "sociology": 2, "anthropology": 0, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 4, "phenomenology": 1, "bioethics_law": 5, "critical_psychiatry": 0, "lived_experience": 0}, "cross_discipline_cohesion_score": 66.7, "cross_discipline_resolved_links": 132, "approach_cohesion_score": 56.1, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.42, "genetics": 0.133, "clinical_psychology": 0.0, "cognitive_psychology": 0.083, "epidemiology": 0.267}, "strongest_citation_bridges": [{"source_discipline": "psychiatry", "target_discipline": "bioethics_law", "citation_share": 0.125, "count": 11}, {"source_discipline": "epidemiology", "target_discipline": "psychiatry", "citation_share": 0.467, "count": 7}, {"source_discipline": "psychiatry", "target_discipline": "clinical_psychology", "citation_share": 0.08, "count": 7}, {"source_discipline": "psychiatry", "target_discipline": "epidemiology", "citation_share": 0.08, "count": 7}, {"source_discipline": "psychiatry", "target_discipline": "philosophy_of_psychiatry", "citation_share": 0.08, "count": 7}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 292 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"psychological": 12, "biological": 22, "social": 7, "philosophical": 3}, "bps_n_by_discipline": {"clinical_psychology": 5, "genetics": 5, "history_of_psychiatry": 1, "sociology": 1, "public_health": 1, "psychiatry": 9, "bioethics_law": 2, "developmental_psychology": 5, "philosophy_of_psychiatry": 1, "cognitive_psychology": 2, "neuroscience": 4, "epidemiology": 4, "psychopharmacology": 4}, "bps_n_by_era": {"2015–Present": 30, "2000–2014": 9, "Pre-2000": 5}, "bps_overall": {"bio": 0.405, "psycho": 0.348, "social": 0.247}, "bps_by_approach": {"biological": {"bio": 0.572, "psycho": 0.274, "social": 0.154}, "psychological": {"bio": 0.221, "psycho": 0.529, "social": 0.25}, "social": {"bio": 0.243, "psycho": 0.286, "social": 0.471}, "philosophical": {"bio": 0.293, "psycho": 0.31, "social": 0.397}}, "bps_by_discipline": {"clinical_psychology": {"bio": 0.09, "psycho": 0.7, "social": 0.21}, "genetics": {"bio": 0.81, "psycho": 0.062, "social": 0.128}, "history_of_psychiatry": {"bio": 0.2, "psycho": 0.4, "social": 0.4}, "sociology": {"bio": 0.05, "psycho": 0.15, "social": 0.8}, "public_health": {"bio": 0.05, "psycho": 0.5, "social": 0.45}, "psychiatry": {"bio": 0.26, "psycho": 0.476, "social": 0.264}, "bioethics_law": {"bio": 0.39, "psycho": 0.34, "social": 0.27}, "developmental_psychology": {"bio": 0.25, "psycho": 0.39, "social": 0.36}, "philosophy_of_psychiatry": {"bio": 0.1, "psycho": 0.25, "social": 0.65}, "cognitive_psychology": {"bio": 0.475, "psycho": 0.45, "social": 0.075}, "neuroscience": {"bio": 0.85, "psycho": 0.115, "social": 0.035}, "epidemiology": {"bio": 0.35, "psycho": 0.238, "social": 0.412}, "psychopharmacology": {"bio": 0.7, "psycho": 0.245, "social": 0.055}}, "bps_by_era": {"Pre-2000": {"bio": 0.488, "psycho": 0.262, "social": 0.25}, "2000–2014": {"bio": 0.333, "psycho": 0.433, "social": 0.234}, "2015–Present": {"bio": 0.413, "psycho": 0.337, "social": 0.25}}, "evidence_pyramid": {"review_or_commentary": 141, "epidemiological_cohort": 65, "meta_analysis": 12, "historical": 13, "systematic_review": 12, "rct": 8, "neuroimaging": 7, "qualitative": 20, "genetics_gwas": 4, "philosophical_conceptual": 9, "clinical_guideline": 1}, "weird_analysis": {"weird_pct": 92.8, "non_weird_pct": 7.2, "unknown_geo_count": 42, "known_geo_count": 250, "by_region": {"North America": 144, "Western & Northern Europe": 73, "Southern & Eastern Europe": 8, "Oceania": 6, "East & Southeast Asia": 6, "Latin America": 5, "Middle East & North Africa": 5, "Sub-Saharan Africa": 2, "South Asia": 1}, "top_countries": [{"country": "US", "count": 123}, {"country": "GB", "count": 29}, {"country": "CA", "count": 21}, {"country": "NL", "count": 13}, {"country": "DE", "count": 8}, {"country": "IT", "count": 7}, {"country": "SE", "count": 6}, {"country": "NO", "count": 6}, {"country": "AU", "count": 4}, {"country": "CN", "count": 4}]}, "epistemic_distribution": {"active_debate": 24, "historical": 3, "heterodox_minority": 4, "mainstream_consensus": 13}, "validity_index": 72.8, "controversy_index": 95.0, "literature_comorbidity_updates": [{"target_id": "adhd", "target_name": "Attention-Deficit/Hyperactivity Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.72, "supporting_paper_count": 3, "supporting_paper_ids": ["P-0B21394710", "P-BA04E4BDF6", "P-19CA84C130"], "description": "Named as a co-occurring condition that complicates treatment; no rate given."}, {"target_id": "conduct_disorder", "target_name": "Conduct Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-C9F8B123A8"], "description": "Adolescent conduct disorder symptoms studied as a mediator of adult antisocial outcomes; no co-occurrence rate given."}, {"target_id": "alcohol_use_disorder", "target_name": "Alcohol Use Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.64, "supporting_paper_count": 2, "supporting_paper_ids": ["P-FED60B94C9", "P-F347CA435C"], "description": "ASPD used only to subtype people with alcohol dependence; no rate given."}, {"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-F347CA435C"], "description": "Present in the single patient described."}]}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-BA04E4BDF6] (2024) A Systematic Review and Meta-analysis of Parental Depression, Antidepressant Usage, Antisocial Personality Disorder, and | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.35/0.25/0.40) | findings: Across 58 articles on parental mental health and child ADHD, parental ASPD was positively associated with ADHD overall and with ADHD diagnosis.; The outcome is ADHD in children, and the association does not separate genetic from social pathways. | quotes: "Parental antisocial personality disorder was also positively associated with ADHD overall and specifically ADHD diagnosis." (Parental ASPD and child ADHD.)
- [P-5B9B12AC4E] (2020) Psychological interventions for antisocial personality disorder | disc=clinical_psychology | tier=mainstream_consensus | n=605 | bps=(0.10/0.75/0.15) | findings: The Cochrane review included 19 studies, but usable data came from only 10 studies with 605 participants. For several comparisons, such as CBT added to usual treatment for physical aggression (OR 0.92, 95% CI 0.28 to 3.07), there was no evidence of a differenc; One study of 83 participants found that contingency management may improve social functioning (MD -0.08, 95% CI -0.14 to -0.02; low-certainty evidence).; Certainty was low or very low for the comparisons shown and most came from single small studies, so a lack of detected difference is not evidence that treatment does not work. | quotes: "Four studies focussed exclusively on participants with AsPD, and 15 on subgroups of participants with AsPD." (Indirectness of the evidence.) | "Risk of bias was high for 13% of criteria, unclear for 54% and low for 33%." (Study quality.)
- [P-C9F8B123A8] (2020) Indirect Effects of Early Parenting on Adult Antisocial Outcomes via Adolescent Conduct Disorder Symptoms and Callous-Un | disc=developmental_psychology | tier=mainstream_consensus | n=753 | bps=(0.10/0.40/0.50) | findings: In 753 participants, observed parental warmth in early school years predicted fewer adolescent callous-unemotional traits, which indirectly accounted for its effect on adult ASPD symptoms.; Harsh punishment predicted adolescent conduct disorder symptoms, which accounted for its effect on adult substance crime, not on ASPD symptoms. | quotes: "adolescent CU traits indirectly accounted for the effect of parental warmth on ASPD symptoms and externalizing psychopathology." (Pathway from warmth to ASPD symptoms.)
- [P-3B5DDADA58] (2020) Impulsive and premeditated aggression in male offenders with antisocial personality disorder | disc=psychiatry | tier=active_debate | n=134 | bps=(0.25/0.60/0.15) | findings: Among 96 male offenders with ASPD, 71.9% showed mainly impulsive aggression and 28.1% premeditated aggression.; Higher psychopathic traits went with a higher probability of premeditated aggression, while impulsivity and substance use disorders did not predict aggression type.; The study was cross-sectional and included only male offenders, so it may not apply to women or community samples. | quotes: "The aggression type that is associated with ASPD is mainly impulsive in nature." (Main conclusion.) | "Although ASPD patients have high levels of impulsivity and a high frequency of SUDs, these two variables were not predictors of the aggression type." (Non-predictors.)
- [P-F02A1B6BCD] (1999) A validity study of the SSAGA--a comparison with the SCAN | disc=psychiatry | tier=mainstream_consensus | n=80 | bps=(0.34/0.33/0.33) | findings: In 80 volunteers (38 men and 42 women), agreement on ASPD between the SSAGA and the SCID was high (kappa 0.70).; The paper is mainly about validating an alcoholism genetics interview, and ASPD was compared with the SCID because the SCAN does not assess it. | quotes: "Kappa for major depression and the ASPD diagnoses were high (0.71 and 0.70), but slightly lower agreement was found for panic disorder (0.62)." (Agreement on the ASPD diagnosis.)
- [P-CDA878B1D8] (2000) Reduced prefrontal gray matter volume and reduced autonomic activity in antisocial personality disorder | disc=neuroscience | tier=active_debate | n=102 | bps=(0.85/0.10/0.05) | findings: Twenty-one community volunteers with ASPD showed an 11.0% reduction in prefrontal gray matter volume and reduced autonomic activity during a social stressor.; These deficits predicted group membership independent of psychosocial risk factors. The ASPD group was small, and the design cannot show that the deficit causes the disorder. | quotes: "The APD group showed an 11.0% reduction in prefrontal gray matter volume in the absence of ostensible brain lesions and reduced autonomic activity during the stressor." (Main structural and autonomic finding.)
- [P-68BCC5C508] (2011) Methylation at 5HTT mediates the impact of child sex abuse on women's antisocial behavior: an examination of the Iowa ad | disc=genetics | tier=active_debate | n=155 | bps=(0.55/0.15/0.30) | findings: In 155 women, childhood sex abuse was associated with methylation of the 5HTT promoter, and methylation was associated with ASPD symptoms.; Methylation was measured in lymphoblast cell lines, not brain tissue, and only women were studied. The authors present mediation as a possible mechanism. | quotes: "hypermethylation may be one mechanism linking childhood sex abuse to changes in risk for adult antisocial behavior in women." (Proposed epigenetic pathway.)
- [P-E60BB20D3B] (2023) Oxytocin normalizes the implicit processing of fearful faces in psychopathy: a randomized crossover study using fMRI | disc=neuroscience | tier=active_debate | n=58 | bps=(0.85/0.13/0.02) | findings: Fearful faces failed to modulate mid-cingulate activity appropriately in violent offenders with ASPD and psychopathy (19), compared with those with ASPD without psychopathy (15).; A single 40 IU dose of intranasal oxytocin abolished these group differences. The outcome is brain activity, not behaviour or clinical change. | quotes: "This represents evidence of neurochemical modulation of the empathic processing of others' distress in psychopathy." (Authors' interpretation.)
- [P-AB97166D7D] (2023) Oxytocin effects on amygdala reactivity to angry faces in males and females with antisocial personality disorder | disc=psychopharmacology | tier=active_debate | n=78 | bps=(0.85/0.13/0.02) | findings: In a double-blind, placebo-controlled fMRI study of 38 people with ASPD and 40 controls, oxytocin attenuated right amygdala hyperactivity to angry faces in ASPD.; There was only a trend toward larger effects in women, so the suggestion that female patients could particularly benefit is preliminary.; The outcome was amygdala activity after a single dose, not aggression. | quotes: "There was also a trend that OT effects were generally larger in women than in men." (Sex effect is a trend only.)
- [P-50C42DC406] (2021) Genetic and environmental relations of executive functions to antisocial personality disorder symptoms and psychopathy | disc=cognitive_psychology | tier=active_debate | n=765 | bps=(0.50/0.40/0.10) | findings: In a twin sample (N = 765), more ASPD symptoms went with lower Common Executive Function, an association that was primarily genetic.; Secondary (impulsive-irresponsible) but not Primary psychopathy was associated with lower Common EF, and the authors infer heterogeneous etiological pathways. | quotes: "Common EF's association with ASPDsx was primarily genetic, whereas its association with LSRP Secondary psychopathy had a significant environmental component." (Different etiologies of the associations.)
- [P-9DA78A2423] (2021) Lower amygdala fatty acid amide hydrolase in violent offenders with antisocial personality disorder: an [&lt;sup&gt;11&l | disc=neuroscience | tier=active_debate | n=32 | bps=(0.90/0.08/0.02) | findings: PET imaging in 16 people with ASPD and 16 controls found lower amygdala FAAH density in ASPD (p = 0.013).; Cerebellar and striatal FAAH were inversely related to impulsivity, for example r = -0.60 in the cerebellum.; The authors say the results require replication; the sample was very small. | quotes: "Novel therapeutics that increase FAAH brain levels in a region-specific manner could hold promise for attenuating certain symptom clusters of ASPD, although our results require rep" (Speculative treatment implication and need for replication.)
- [P-A4567C5BCB] (2021) SNP rs10420324 in the AMPA receptor auxiliary subunit TARP γ-8 regulates the susceptibility to antisocial personality di | disc=genetics | tier=active_debate | n=N/A | bps=(0.95/0.03/0.02) | findings: The G allele of rs10420324 in CACNG8, which suppressed transcription, was more frequent in patients with ASPD than in controls.; This is a candidate-variant study, not a genome-wide scan, and the text supplied gives no human sample size.; Mice with reduced TARP γ-8 expression showed impulsive and aggressive behaviours. Whether this models ASPD in humans is an inference by the authors. | quotes: "the frequency of rs10420324G was higher in patients with anti-social personality disorder (ASPD) than in controls" (Case-control allele difference.)
- [P-79561AE24C] (2010) Predictive validity of callous-unemotional traits measured in early adolescence with respect to multiple antisocial outc | disc=developmental_psychology | tier=mainstream_consensus | n=754 | bps=(0.25/0.50/0.25) | findings: In a longitudinal sample (N = 754), callous-unemotional traits in Grade 7 predicted 5 of 6 antisocial outcomes, including ASPD criterion count and diagnosis, beyond conduct problems and ADHD.; Adding a callous-unemotional specifier to conduct disorder improved prediction, with a very low false-positive rate.; There was minimal evidence of moderation by sex, race or urban/rural status. | quotes: "Findings clearly support the inclusion of CU traits as a specifier for the diagnosis of conduct disorder, at least with respect to predictive validity." (Conclusion on the specifier.)
- [P-DD3094ADC7] (2001) Refining the construct of psychopathy: towards a hierarchical model | disc=clinical_psychology | tier=active_debate | n=N/A | bps=(0.10/0.80/0.10) | findings: Reports that the 2-factor model of the PCL-R cannot be sustained, and develops a hierarchical model with 3 factors: interpersonal style, deficient affective experience, and impulsive and irresponsible behavioural style.; The model was cross-validated on North American and Scottish data and on data from the DSM-IV antisocial personality disorder field trial. | quotes: "A 3-factor hierarchical model was developed in which a coherent superordinate factor, Psychopathy, is underpinned by 3 factors" (Proposed structure.)
- [P-19CA84C130] (2021) Attention-Deficit/Hyperactivity Disorder (ADHD), antisociality and delinquent behavior over the lifespan | disc=developmental_psychology | tier=mainstream_consensus | n=N/A | bps=(0.40/0.30/0.30) | findings: Describes ADHD as closely linked to conduct problems in early life and to higher risk of antisocial activity and delinquency over the lifespan.; Suggests that comorbid disorders such as substance use disorders and changing environmental conditions could mediate the course, an interaction the authors call only partially understood. | quotes: "However, this complex interaction is only partially understood so far." (Stated uncertainty.) | "more research is needed to further elucidate the mechanisms generating unfavorable outcomes" (Research gap.)
- [P-B3C57F9FC8] (2002) Trauma, PTSD, and the course of severe mental illness: an interactive model | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.25/0.45/0.30) | findings: Proposes that PTSD mediates the negative effects of trauma on the course of severe mental illness, with ASPD listed among several variables hypothesised to moderate these relationships.; ASPD is peripheral to this paper, which presents a model to be tested. | quotes: "several intervening variables that are hypothesized to moderate the proposed relationships between PTSD and SMI, including social support, coping and competence, and antisocial per" (Role given to ASPD in the model.)
- [P-631A467AC9] (2010) Is criminal behavior a central component of psychopathy? Conceptual directions for resolving the debate | disc=clinical_psychology | tier=active_debate | n=N/A | bps=(0.15/0.65/0.20) | findings: Argues that the evidence favours viewing criminal behaviour as a correlate, not a component, of psychopathy.; Warns that the field risks equating the PCL-R with the construct of psychopathy, and rejects the view that psychopathy is merely a violent variant of ASPD. | quotes: "the authors believe the evidence favors viewing criminal behavior as a correlate, not a component, of psychopathy." (Position on criminality.) | "Fundamentally, constructs and measures must be recognized as separate entities, and neither reified." (Measure versus construct.)
- [P-E57DDD5CCD] (2021) Impaired attentional and socio-affective networks in subjects with antisocial behaviors: a meta-analysis of resting-stat | disc=neuroscience | tier=active_debate | n=N/A | bps=(0.80/0.15/0.05) | findings: A meta-analysis of seed-based studies (513 cases v. 488 controls) found connectivity deficits in the amygdala, cingulate, prefrontal and other regions in people with antisocial behaviours.; Severity of antisocial behaviour was negatively related to connectivity with the ventromedial prefrontal cortex (3462 subjects in correlational analyses).; Samples showed antisocial behaviours, spanning conduct disorder and ASPD, so the results are not specific to ASPD. | quotes: "we found meta-analytical evidence for negative relationship between the severity of antisocial behaviors and connectivity with the ventromedial prefrontal cortex." (Severity and connectivity.)
- [P-A9299A2899] (2005) Prevalence, correlates, and comorbidity of DSM-IV antisocial personality syndromes and alcohol and specific drug use dis | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.20/0.30/0.50) | findings: In a nationally representative US sample, lifetime prevalence was 3.6% for ASPD, 1.1% for conduct disorder and 12.3% for adult antisocial behavior.; Antisocial syndromes were more likely in men and in people who were younger, of lower socioeconomic status or urban. Rates also differed by ethnic group, and the text supplied does not test why.; Virtually all associations between ASPD and specific substance use disorders were positive and statistically significant. | quotes: "Comorbidity of specific substance disorders with antisocial syndromes is very common in the U.S. population." (Comorbidity conclusion.)
- [P-93D3287988] (1997) Psychopathy and conduct problems in children: II. Implications for subtyping children with conduct problems | disc=psychiatry | tier=active_debate | n=120 | bps=(0.30/0.50/0.20) | findings: Cluster analysis of 120 clinic-referred children aged 6 to 13 identified a small group (n = 11) with both conduct problems and high callous-unemotional traits.; This group had more varied conduct problems, more police contact and a stronger parental history of ASPD than other children with significant conduct problems (n = 29), despite higher intelligence. | quotes: "These children had a greater number and variety of conduct problems, a stronger history of police contacts, and a stronger parental history of antisocial personality disorder" (Features of the subgroup.)
- [P-FED60B94C9] (1991) No association between an allele at the D2 dopamine receptor gene (DRD2) and alcoholism | disc=genetics | tier=historical | n=112 | bps=(0.95/0.03/0.02) | findings: Failed to replicate an association between the DRD2 A1 allele and alcoholism in 44 people with alcohol dependence and 68 controls (A1 frequency 0.23 versus 0.20).; Subtyping by presence or absence of ASPD revealed no significant allele difference. With 44 cases, the subgroup test was too small to rule one out. | quotes: "We were not able to replicate the results previously reported." (Failed replication.)
- [P-7C042CB171] (2020) Pharmacological interventions for antisocial personality disorder | disc=psychopharmacology | tier=mainstream_consensus | n=416 | bps=(0.80/0.15/0.05) | findings: The Cochrane review included 11 studies with 416 participants with ASPD, but data were available from only four studies (274 participants). One study of 60 participants reported that phenytoin may reduce aggressive acts in male prisoners.; Certainty was rated very low for every outcome, all available data came from unreplicated single reports, and no study set out to recruit people on the basis of having ASPD.; No study reported data on reconviction, quality of life or engagement with services. | quotes: "No study set out to recruit participants on the basis of having AsPD; many participants presented primarily with substance abuse problems." (Indirect recruitment.) | "we rated the certainty of evidence for each outcome in this review as very low, meaning that we have very little confidence in the effect estimates reported." (Certainty rating.)
- [P-6091F101D2] (2020) Should Behavior Harmful to Others Be a Sufficient Criterion of Mental Disorders? Conceptual Problems of the Diagnoses of | disc=philosophy_of_psychiatry | tier=heterodox_minority | n=N/A | bps=(0.10/0.25/0.65) | findings: Argues that in ASPD harm to the individual is replaced by harm to others, so the diagnosis falls outside the general concept of mental disorder.; Applying a dysfunction criterion is called problematic because the diagnosis depends heavily on cultural and social norms.; Concludes that the arguments for eliminating ASPD from the manuals outweigh those for keeping it, while granting practical reasons to retain it, namely research and the funding of treatment and prevention. | quotes: "For ASPD, we conclude that the arguments for eliminating it from the diagnostic manuals overweigh the arguments for keeping it." (Eliminativist conclusion.) | "if harming others is a sufficient criterion of a mental disorder, the "evil" is pathologized." (Medicalisation concern.)
- [P-4AF801F780] (2021) Antisocial Personality Disorder in Bipolar Disorder: A Systematic Review | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.50/0.30/0.20) | findings: A review of 17 studies found ASPD more frequent among patients with bipolar disorder, especially type I.; Comorbid ASPD seemed to go with early onset, more numerous and severe affective episodes, aggression, suicidality and poor clinical outcome.; The authors warn of common misdiagnosis because ASPD and bipolar disorder share impulsive and dangerous behaviours. | quotes: "misdiagnosis is a common phenomenon due to the overlapping symptoms of ASPD and BD." (Overlap and misdiagnosis.) | "ASPD was more frequent among BD patients, especially in BD type I." (Comorbidity finding.)
- [P-694487D6B7] (2013) Cool and hot executive function impairments in violent offenders with antisocial personality disorder with and without p | disc=cognitive_psychology | tier=active_debate | n=66 | bps=(0.45/0.50/0.05) | findings: Violent offenders with ASPD and psychopathy (17) and with ASPD alone (28) had similar impairments in verbal working memory and adaptive decision-making compared with 21 non-offenders.; Both offender groups failed to learn from punishment cues and made poorer decisions despite longer deliberation, but did not differ from non-offenders in risk-taking or delay aversion.; Groups were small, so the lack of a difference between the two offender groups should not be read as proof of equivalence. | quotes: "The performance of the two groups of offenders on the measures of cool and hot executive function did not differ, indicating shared deficits." (Shared deficits with and without psychopathy.)
- [P-6A41187022] (2019) The Role of Oxytocin in Antisocial Personality Disorders: A Systematic Review of the Literature | disc=psychopharmacology | tier=active_debate | n=N/A | bps=(0.70/0.25/0.05) | findings: Among 36 studies, only two included participants with ASPD, and they conflicted on whether oxytocin affects aggression.; Most evidence comes from healthy participants. The authors say it is difficult to draw direct inferences from it, and some studies found undesirable effects such as greater violent inclinations toward partners. | quotes: "The two studies looking at participants with ASPD had a number of limitations and had conflicting results on the impact that OT has on aggression in ASPD." (Direct evidence is limited and conflicting.) | "It is difficult to draw any direct inferences from healthy control studies." (Indirectness.)
- [P-4C9BBF02C0] (1999) Prenatal exposure to wartime famine and development of antisocial personality disorder in early adulthood | disc=epidemiology | tier=active_debate | n=100543 | bps=(0.70/0.05/0.25) | findings: Dutch men exposed to severe maternal nutritional deficiency in the first and/or second trimester had increased risk of ASPD (adjusted OR 2.5, 95% CI 1.5-4.2).; Third-trimester exposure and moderate deficiency were not associated with ASPD. The retrospective cohort (N = 100543) included only men and used ICD-6 diagnoses made at age 18. | quotes: "Third-trimester exposure to severe nutritional deficiency and prenatal exposure to moderate nutritional deficiency were not associated with risk for ASPD." (Specificity of timing and severity.) | "severe nutritional insults to the developing brain in utero may be capable of increasing the risk for antisocial behaviors in offspring." (Authors' cautious inference.)
- [P-1DB3B0BC3D] (2022) Antisocial personality disorder and psychopathy: The AMPD in review | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.15/0.65/0.20) | findings: Argues that the DSM-5 alternative model's conceptualisation of ASPD is a vast improvement on earlier versions, while noting possible problems from overlap with psychopathy.; Argues that work should focus on dimensional traits and their prediction of outcomes, not on diagnostic accuracy in defining ASPD or psychopathy. | quotes: "We argue that the DSM-5 conceptualization of ASPD is a vast improvement over previous iterations of the diagnosis" (Assessment of the DSM-5 model.)
- [P-16109C6CD0] (2020) Mentalization for Offending Adult Males (MOAM): study protocol for a randomized controlled trial to evaluate mentalizati | disc=psychiatry | tier=active_debate | n=302 | bps=(0.10/0.60/0.30) | findings: Protocol for a multi-site trial randomising 302 male offenders with ASPD to probation plus mentalization-based treatment or probation as usual, with aggression as the primary outcome. It reports no results.; States that no intervention is established as the treatment of choice for ASPD, which it calls under-researched.; The background cites earlier work in which over 90% of people with ASPD had at least one other psychiatric disorder. | quotes: "No intervention has been established for prevention or as the treatment of choice for this disorder." (Treatment gap.) | "Antisocial personality disorder (ASPD) is the most common personality disorder in criminal justice settings" (Forensic context.)
- [P-73C2BE25A1] (2021) Cultivating conscience: Moral neurohabilitation of adolescents and young adults with conduct and/or antisocial personali | disc=bioethics_law | tier=heterodox_minority | n=N/A | bps=(0.45/0.35/0.20) | findings: Proposes case-specific compulsory moral habilitation, possibly using neurotechnologies, for adolescents and young adults with conduct disorder or ASPD, justified by a public health safety argument.; The authors base the proposal on what they see as a lack of effective remediation under current standards of care. No outcome data are given. | quotes: "we invoke a public health safety argument to justify case‐specific compulsory moral habilitation" (Justification for compulsion.)
- [P-F347CA435C] (2026) Ketamine-Assisted Psychotherapy for Antisocial Personality Disorder: A Case Report | disc=psychopharmacology | tier=heterodox_minority | n=1 | bps=(0.45/0.45/0.10) | findings: A 43-year-old man with alcoholism, depression and ASPD improved over 3 years of low-dose ketamine-assisted psychotherapy combined with other integrative approaches.; This is a single uncontrolled case with several concurrent treatments, so improvement cannot be attributed to ketamine.; The authors state that there are currently no evidence-based treatment guidelines for ASPD. | quotes: "There are currently no evidence-based treatment guidelines for antisocial personality disorder (ASPD)." (Authors' claim about guidelines.)
- [P-EE3E9D853D] (2022) Latent triple trajectories of substance use as predictors for the onset of antisocial personality disorder among urban A | disc=epidemiology | tier=mainstream_consensus | n=674 | bps=(0.15/0.35/0.50) | findings: In the Harlem Longitudinal Development Study (N=674), high (HR = 2.74) and increasing (HR = 2.55) use of alcohol, cigarettes and cannabis from adolescence was associated with a greater hazard of ASPD onset than no or low use.; The cohort was of urban African American and Puerto Rican adults, and models controlled for gender, ethnicity, earlier problem behaviours and victimization. | quotes: "It is, therefore, not known when the onset of ASPD occurred." (Gap the study sets out to fill.) | "The implications of this study for the prediction of adult ASPD onset time may focus on the early use of alcohol, cigarette, and cannabis from mid adolescence to emerging adulthood" (Authors' implication.)
- [P-4111AA5217] (2023) Establishing an optimal working relationship with patients with an antisocial personality disorder. Aspects and processe | disc=clinical_psychology | tier=active_debate | n=N/A | bps=(0.05/0.75/0.20) | findings: Thematic analysis of interviews with experienced therapists found six themes in alliance formation: patient's needs, regulating interpersonal dynamics, connective attitude, connective skills, treatment process and treatment goals.; The findings are therapists' views. Patients were not reported as participants, and no link to outcome was tested. | quotes: "These factors include the ability to be firm, authentic, non-judgmental and genuinely involved." (Recommended therapist stance.)
- [P-2510061FC9] (2025) Personality disorders, violence and antisocial behaviour: updated systematic review and meta-regression analysis | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.25/0.40/0.35) | findings: Violence risk was raised in ASPD (odds ratio 7.6, 95% CI 5.1-11.5) compared with controls, higher than for any personality disorder (odds ratio 4.5, 95% CI 3.0-6.7).; ASPD was also associated with recidivism (odds ratio 2.8, 95% CI 1.6-4.9).; Personality disorder type and comorbid substance use disorder were associated with between-study heterogeneity. | quotes: "Improving identification and treatment of comorbid substance misuse may reduce adverse outcomes in individuals with personality disorders." (Practical implication.)
- [P-0B21394710] (2025) Why Do They Do It? The Psychology Behind Antisocial Behavior in Children and Adolescents | disc=developmental_psychology | tier=mainstream_consensus | n=N/A | bps=(0.35/0.35/0.30) | findings: Presents conduct disorder and oppositional defiant disorder as precursors to ASPD and stresses early identification.; Describes biological, environmental and psychosocial risk factors, including genetic predisposition, family dynamics and socio-economic adversity.; Says treatment options are limited, and that integrative multimodal approaches are promising. This is a narrative review without pooled estimates. | quotes: "Effective intervention remains a challenge, as treatment options are limited and often complicated by co-occurring conditions" (Limits of treatment.)
- [P-14559428F8] (2023) Deconstructing Antisocial Personality Disorder | disc=sociology | tier=heterodox_minority | n=N/A | bps=(0.05/0.15/0.80) | findings: Argues that the diagnosis has vague criteria and little solid empirical support, and asks how it nevertheless came to be widely accepted and used.; Focuses on forensic use of the diagnosis and on the effect of the label on offenders. | quotes: "Examines how a diagnosis with vague criteria and, in the author's view, little solid empirical support came to be widely accepted and used." (Sociological critique of validity. Scout-written summary, not the authors' own words.)
- [P-1962DEE2C2] (2015) Psychopathy and Sociopathy: The History of a Concept | disc=history_of_psychiatry | tier=historical | n=N/A | bps=(0.20/0.40/0.40) | findings: Traces the main currents of thought behind sociopathy, antisocial personality disorder and psychopathy.; Notes that clinicians have struggled with both treatment and the condition's nosological status. | quotes: "Notes that clinicians have struggled with both treatment and the condition's nosological status." (Unsettled nosological status. Scout-written summary, not the authors' own words.)
- [P-0F016E118D] (2013) Moral Disorder In the DSM-IV?: The Cluster B Personality Disorders | disc=philosophy_of_psychiatry | abstract: Responds to the charge that these diagnoses medicalise morals. Judges the arguments of Charland and Elliott weak and defends the view that the Cluster B disorders are fundamentally mental. Covers all four Cluster B disorders, not ASPD alone.
- [P-9F568CABD4] (2006) The moral character of the DSM IV cluster B personality disorders | disc=philosophy_of_psychiatry | abstract: Citation seen only (20(2):116-125; the URL is a later article that cites it). Later papers describe Charland as claiming that antisocial, borderline, histrionic and narcissistic personality disorders are moral, not clinical, conditions.
- [P-DEF8B19E1F] (2023) Insanity Partially Caused by Antisocial Personality Disorder | disc=bioethics_law | tier=active_debate | n=N/A | bps=(0.33/0.33/0.34) | findings: Only the citation was available for this legal commentary on insanity and ASPD, so the case and its holding are unknown here and no finding is reported. | quotes: "Citation seen only (51(1):132-133), so the case and its holding are not summarised." (No findings available. Scout-written summary, not the authors' own words.)
- [P-DA741A667B] (2017) Genome-wide association studies of a broad spectrum of antisocial behavior | disc=genetics | tier=active_debate | n=N/A | bps=(0.80/0.05/0.15) | findings: A meta-analysis of five population cohorts and three target samples found three loci approaching, but not reaching, genome-wide significance, with sex-discordant effects.; Polygenic scores predicted antisocial phenotypes in the Finnish Crime Study.; The phenotype is antisocial behaviour, which is broader than ASPD. | quotes: "Three loci approached genome-wide significance with sex-discordant effects, and polygenic scores predicted antisocial phenotypes in the Finnish Crime Study." (Suggestive loci and polygenic prediction. Scout-written summary, not the authors' own word)
- [P-461A407B27] (2022) Uncovering the genetic architecture of broad antisocial behavior through a genome-wide association study meta-analysis | disc=genetics | tier=active_debate | n=N/A | bps=(0.80/0.05/0.15) | findings: Reports the first significant genetic associations with broad antisocial behaviour, in the FOXP2 gene (p = 6.32e-10).; Finds negative genetic correlations with education and with age at first birth.; The phenotype is broader than ASPD, so the result cannot be read as a genetic finding about the diagnosis. | quotes: "Reports the first significant genetic associations with broad antisocial behaviour, in the FOXP2 gene (p = 6.32e-10)" (Main genetic association. Scout-written summary, not the authors' own words.)
- [P-7B114445DE] (2013) The Intersectionality of Sex, Race, and Psychopathology in Predicting Violent Crimes | disc=sociology | abstract: Analyses a large sample of prisoners for joint effects of sex, race and psychopathology, specifically antisocial personality disorder and psychopathy, on violent crime. Concludes that sex/race subgroups must be considered.
- [P-48AE11A7CB] (2010) Antisocial Personality Disorder: Treatment, Management and Prevention | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.20/0.45/0.35) | findings: NICE guideline covering treatment, management and prevention across primary, secondary and forensic care, including interventions for children with conduct problems.; Notes that people with ASPD have tended to be excluded from services. | quotes: "Notes that people with ASPD have tended to be excluded from services." (Exclusion from care. Scout-written summary, not the authors' own words.)
- [P-776900B7FD] (1978) Sturdy childhood predictors of adult antisocial behaviour: replications from longitudinal studies | disc=developmental_psychology | tier=historical | n=N/A | bps=(0.15/0.40/0.45) | findings: Across longitudinal samples, adult antisocial behaviour virtually required childhood antisocial behaviour, yet most antisocial children did not become antisocial adults.; The variety of childhood behaviours predicted adult outcome better than any single behaviour. | quotes: "adult antisocial behaviour virtually requires childhood antisocial behaviour, yet most antisocial children do not become antisocial adults." (Asymmetry of developmental continuity. Scout-written summary, not the authors' own words.)
- [P-5AE6BFA153] (2022) Exploring Clinician Wellbeing within a Mentalization-Based Treatment Service for Adult Offending Males with Antisocial P | disc=clinical_psychology | tier=active_debate | n=6 | bps=(0.05/0.55/0.40) | findings: Interpretative Phenomenological Analysis of interviews with six clinicians describes challenges and barriers in running a community mentalization-based service for men with ASPD.; The study reports clinicians' views, not patients', so it is not evidence of the lived experience of ASPD. | quotes: "Describes challenges and barriers in running a community service for this group." (Service-level barriers. Scout-written summary, not the authors' own words.)
- [P-6FD500177C] (2023) Mentalization-based treatment for antisocial personality disorder: Evaluating the implementation of a randomized control | disc=public_health | tier=active_debate | n=N/A | bps=(0.05/0.50/0.45) | findings: Identifies barriers to running a multi-site trial of treatment for violent offenders with ASPD under the UK National Probation Service.; An unpublished thesis using interviews among other methods. The text supplied names no specific barriers and reports no treatment outcomes. | quotes: "Identifies barriers to running a multi-site trial of treatment for violent offenders with ASPD under the UK National Probation Service" (Implementation barriers. Scout-written summary, not the authors' own words.)

## Executive Hub Draft To Audit
### Overview
Antisocial Personality Disorder (ASPD) is a diagnosis defined largely by harm to other people, which places it between psychiatry, criminal justice and moral philosophy. This review surveyed 292 papers and deep-extracted 44. The corpus-derived Validity Index is 72.8 and the corpus-derived Controversy Index is 95.0; both describe this literature and are not measures of biological truth. In a nationally representative US sample, lifetime prevalence was 3.6% [P-A9299A2899]. The diagnosis also carries predictive weight: compared with controls, people with ASPD had raised odds of violence (OR 7.6, 95% CI 5.1-11.5) [P-2510061FC9].

Prediction does not settle whether ASPD is a mental disorder. One philosophical analysis argues that harm to the individual has been replaced by harm to others, and that the arguments for removing the diagnosis outweigh those for keeping it [P-6091F101D2]. Another defends the view that Cluster B disorders are fundamentally mental and not merely moral [P-0F016E118D]. Its relation to psychopathy is also disputed, with one position treating criminal behaviour as a correlate and not a component of psychopathy [P-631A467AC9].

Across the 44 deep-extracted papers, framing averages 40.5% biological, 34.8% psychological and 24.7% social. The 22 biological-approach papers average 57.2% biological, while the 7 social-approach papers average 47.1% social. Interdisciplinary Cohesion is 66.7, and cohesion between the four broad approaches is 56.1. Development offers common ground. Adult antisocial behaviour virtually required antisocial behaviour in childhood, yet most antisocial children did not become antisocial adults [P-776900B7FD].

Biological findings are suggestive but mostly small or indirect. Twenty-one volunteers with ASPD showed an 11.0% reduction in prefrontal gray matter volume [P-CDA878B1D8]. Genome-wide research concerns broad antisocial behaviour, not the diagnosis [P-461A407B27].

Treatment evidence is weak. Cochrane reviewers rated the certainty of drug evidence as very low for every outcome [P-7C042CB171], and found usable data on psychological treatment from only 10 studies with 605 participants [P-5B9B12AC4E]. This is a lack of evidence, not proof that treatment fails. UK guidance notes that people with ASPD have tended to be excluded from services [P-48AE11A7CB]. Of the 250 papers with known geography, 92.8% come from WEIRD institutions, and no paper classified as lived experience was found.

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): The corpus-derived Validity Index is 72.8. The diagnosis can be made consistently, with high agreement between two interviews in 80 volunteers (kappa 0.70) [P-F02A1B6BCD]. Its conceptual basis is weaker: critics argue that it falls outside the general concept of mental disorder because harm to others replaces harm to the individual [P-6091F101D2]. A treatment trial protocol describes ASPD as under-researched, with no established treatment of choice [P-16109C6CD0]. ['P-F02A1B6BCD', 'P-6091F101D2', 'P-16109C6CD0']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): The corpus-derived Controversy Index is 95.0. The main dispute is whether the diagnosis medicalises wrongdoing, a charge pressed in one analysis [P-6091F101D2] and resisted in another [P-0F016E118D]. A sociological critique argues that vague criteria and little solid evidence did not prevent wide acceptance, and examines the label's effect on offenders [P-14559428F8]. A proposal for compulsory moral habilitation, offered without outcome data, shows the ethical stakes [P-73C2BE25A1]. ['P-6091F101D2', 'P-0F016E118D', 'P-14559428F8', 'P-73C2BE25A1']
- **biopsychosocial_balance** (Biopsychosocial Balance): The 44 deep-extracted papers average 40.5% biological, 34.8% psychological and 24.7% social framing, which describes the literature selected, not the causes of ASPD. Biological and social influences meet in several studies: severe prenatal famine exposure early in pregnancy was associated with ASPD in Dutch men (adjusted OR 2.5, 95% CI 1.5-4.2) [P-4C9BBF02C0]. In 753 participants, early parental warmth was linked to fewer later ASPD symptoms through lower callous-unemotional traits [P-C9F8B123A8]. ['P-4C9BBF02C0', 'P-C9F8B123A8']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): Historical work traces separate currents of thought behind sociopathy, ASPD and psychopathy, and notes that clinicians have long struggled with treatment and nosological status [P-1962DEE2C2]. Longitudinal research published in 1978 found that the variety of childhood behaviours predicted adult outcome better than any single behaviour [P-776900B7FD]. More recent authors favour dimensional traits and regard the DSM-5 alternative model as a vast improvement on earlier versions [P-1DB3B0BC3D]. ['P-1962DEE2C2', 'P-776900B7FD', 'P-1DB3B0BC3D']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): Interdisciplinary Cohesion is 66.7, and cohesion between the four broad approaches is 56.1. Substance use is the strongest clinical interface, since virtually all associations between ASPD and specific substance use disorders were positive and statistically significant [P-A9299A2899]. ASPD was more frequent among people with bipolar disorder, especially type I, where overlapping impulsive behaviour makes misdiagnosis common [P-4AF801F780]. Parental ASPD was also associated with ADHD in children [P-BA04E4BDF6]. ['P-A9299A2899', 'P-4AF801F780', 'P-BA04E4BDF6']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 13 were coded mainstream consensus, 24 active debate, 4 heterodox minority and 3 historical; none was coded fringe. The heterodox group is mixed: it includes the proposal to eliminate the diagnosis [P-6091F101D2] and a single case of ketamine-assisted psychotherapy with several concurrent treatments [P-F347CA435C]. The first is a conceptual argument, while the second cannot show that the drug worked. ['P-6091F101D2', 'P-F347CA435C']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): ASPD is not uniform. Among 96 male offenders with the diagnosis, 71.9% showed mainly impulsive aggression and 28.1% premeditated aggression [P-3B5DDADA58]. Factor analysis did not sustain the 2-factor model of the PCL-R and favoured three factors under a broader psychopathy construct [P-DD3094ADC7]. Offenders with ASPD, with and without psychopathy, showed similar executive impairments, although groups of 17 and 28 are too small to prove equivalence [P-694487D6B7]. ['P-3B5DDADA58', 'P-DD3094ADC7', 'P-694487D6B7']
- **evidence_quality_replication** (Evidence Quality & Replication Health): Only 4 of the 44 deep-extracted papers were read in full text; 20 report a usable sample size (median 127). Biological samples are often very small, as in a PET study of 16 people with ASPD and 16 controls that calls for replication [P-9DA78A2423]. Early genetic work included a failed replication for alcoholism, with no significant difference by ASPD subtype but only 44 cases [P-FED60B94C9]. A 2022 genome-wide study reported associations in FOXP2 for broad antisocial behaviour, which is wider than ASPD [P-461A407B27]. ['P-9DA78A2423', 'P-FED60B94C9', 'P-461A407B27']
- **treatment_landscape** (Treatment & Intervention Landscape): No treatment is established. The Cochrane drug review included 11 studies, had data from four, and rated certainty very low throughout [P-7C042CB171]. In the psychological review, one study of 83 participants suggested that contingency management may improve social functioning, with low certainty [P-5B9B12AC4E]. Mentalization-based treatment has a trial protocol for 302 male offenders but no results in this catalogue [P-16109C6CD0]. Only two of 36 oxytocin studies included people with ASPD, and they conflicted [P-6A41187022]. ['P-7C042CB171', 'P-5B9B12AC4E', 'P-16109C6CD0', 'P-6A41187022']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): Of the 250 papers with known geography, 92.8% are from WEIRD institutions. US survey data found antisocial syndromes more likely in men and in people who were younger, of lower socioeconomic status or urban [P-A9299A2899]. In a cohort of urban African American and Puerto Rican adults, high (HR = 2.74) and increasing (HR = 2.55) substance use from adolescence predicted ASPD onset [P-EE3E9D853D]. Prison research concludes that sex and race subgroups must be considered together when predicting violent crime [P-7B114445DE]. ['P-A9299A2899', 'P-EE3E9D853D', 'P-7B114445DE']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): No paper classified as lived experience was found, so the voices of people with the diagnosis are largely missing. What exists comes from professionals: experienced therapists stressed being firm, authentic, non-judgmental and genuinely involved [P-4111AA5217], and six clinicians described barriers in running a community service [P-5AE6BFA153]. The label's effects on offenders are discussed by a sociologist, not reported by those labelled [P-14559428F8]. ['P-4111AA5217', 'P-5AE6BFA153', 'P-14559428F8']

### Discipline Perspectives
- **psychiatry**: Psychiatry treats ASPD as a lasting personality disorder with serious risks, including violence and recidivism [P-2510061FC9]. UK guidance covers treatment, management and prevention across primary, secondary and forensic care [P-48AE11A7CB]. (134 surveyed; 9 deep-extracted: 26.0% bio, 47.6% psycho, 26.4% social.) | Methods: Diagnostic interviews, clinical guidelines, meta-analysis and offender samples. | Blind spots: Risk to others can crowd out the suffering and treatment needs of the person diagnosed. Samples of male offenders may not apply to women or to community groups [P-3B5DDADA58].
- **neuroscience**: Neuroscience links antisocial behaviour to prefrontal, amygdala and cingulate function. A meta-analysis of 513 cases and 488 controls found connectivity deficits across these regions [P-E57DDD5CCD]. (20 surveyed; 4 deep-extracted: 85.0% bio, 11.5% psycho, 3.5% social.) | Methods: Structural MRI, resting-state and task fMRI, and PET. | Blind spots: Many samples combine conduct disorder, ASPD and general antisocial behaviour, so results are not specific. Group differences cannot establish cause, and brain change after a single oxytocin dose is not clinical benefit [P-E60BB20D3B].
- **genetics**: Genetics studies inherited and epigenetic contributions. Genome-wide work on broad antisocial behaviour identified associations in FOXP2 and negative genetic correlations with education [P-461A407B27]. (18 surveyed; 5 deep-extracted: 81.0% bio, 6.2% psycho, 12.8% social.) | Methods: Genome-wide association, candidate variants, polygenic scores and methylation studies. | Blind spots: The phenotype studied is usually wider than the diagnosis. A candidate variant finding relies partly on mouse behaviour [P-A4567C5BCB], and genetic correlation with education can be misread as biological destiny when social position is involved.
- **psychopharmacology**: Psychopharmacology looks for drugs that reduce aggression, but the evidence comes from unreplicated single reports [P-7C042CB171]. Oxytocin reduced right amygdala reactivity to angry faces in a controlled imaging study [P-AB97166D7D]. (8 surveyed; 4 deep-extracted: 70.0% bio, 24.5% psycho, 5.5% social.) | Methods: Placebo-controlled trials, single-dose imaging studies and systematic review. | Blind spots: No study in the Cochrane review set out to recruit people because they had ASPD [P-7C042CB171]. Reconviction, quality of life and engagement with services went unreported, although these are outcomes that matter to patients and the public.
- **clinical_psychology**: Clinical psychology focuses on traits, measurement and the working relationship. It warns against confusing a psychopathy checklist with psychopathy itself [P-631A467AC9]. (23 surveyed; 5 deep-extracted: 9.0% bio, 70.0% psycho, 21.0% social.) | Methods: Factor analysis, therapy trials and qualitative interviews with therapists. | Blind spots: Most evidence on the therapeutic relationship reflects therapists' views, and patients were not reported as participants [P-4111AA5217]. The setting of coercion and probation can recede from view.
- **cognitive_psychology**: Cognitive psychology connects ASPD with weaker executive function. In a twin sample of 765, more ASPD symptoms went with lower Common Executive Function, an association that was primarily genetic [P-50C42DC406]. (5 surveyed; 2 deep-extracted: 47.5% bio, 45.0% psycho, 7.5% social.) | Methods: Neuropsychological tasks in offenders and twin modelling. | Blind spots: Laboratory tasks do not capture choices made under threat, poverty or intoxication. Offender groups were small, so apparent similarities between subgroups remain uncertain [P-694487D6B7].
- **developmental_psychology**: Developmental psychology sees ASPD as one possible end of a path that begins in childhood. Callous-unemotional traits in Grade 7 predicted 5 of 6 antisocial outcomes, including ASPD diagnosis [P-79561AE24C]. (9 surveyed; 5 deep-extracted: 25.0% bio, 39.0% psycho, 36.0% social.) | Methods: Long-term cohorts, mediation models and narrative review. | Blind spots: Tracing adults back to childhood overstates continuity, because most antisocial children do not become antisocial adults [P-776900B7FD]. Early labelling may itself carry harm that these studies do not measure.
- **epidemiology**: Epidemiology estimates how common ASPD is and which exposures precede it, reporting 3.6% lifetime prevalence in the US [P-A9299A2899]. Dutch famine data suggest that severe early prenatal malnutrition may raise risk [P-4C9BBF02C0]. (59 surveyed; 4 deep-extracted: 35.0% bio, 23.8% psycho, 41.2% social.) | Methods: National surveys, retrospective cohorts and longitudinal community studies. | Blind spots: Criteria based on rule-breaking may count social disadvantage and policing as well as personality. The famine study included only men and used ICD-6 diagnoses [P-4C9BBF02C0].
- **sociology**: Sociology asks how ASPD came to be widely accepted despite, in one author's view, vague criteria and little solid empirical support [P-14559428F8]. A second study examines how sex, race and psychopathology act together in predicting violent crime [P-7B114445DE]. (2 surveyed; 1 deep-extracted: 5.0% bio, 15.0% psycho, 80.0% social.) | Methods: Critical analysis of forensic use and analysis of prisoner data. | Blind spots: Critique of the label can understate harm to victims and evidence of predictive value. Only one of the two papers was deep-extracted.
- **history_of_psychiatry**: History shows that today's diagnosis inherits several overlapping ideas, including sociopathy and psychopathy [P-1962DEE2C2]. (1 surveyed; 1 deep-extracted: 20.0% bio, 40.0% psycho, 40.0% social.) | Methods: Review of concepts in psychiatric writing. | Blind spots: A history of ideas says little about the people who were labelled or confined. A single historical paper cannot represent the field.
- **philosophy_of_psychiatry**: Philosophy asks whether harming others can be enough for a mental disorder, and one analysis concludes that ASPD should be removed from the manuals [P-6091F101D2]. A contrary view defends Cluster B disorders as fundamentally mental [P-0F016E118D]. (4 surveyed; 1 deep-extracted: 10.0% bio, 25.0% psycho, 65.0% social.) | Methods: Conceptual analysis of harm, dysfunction and moral judgement. | Blind spots: Conceptual argument may give little weight to practical consequences, though the eliminativist authors grant practical reasons for keeping the diagnosis. Charland's moral critique is known here only through later papers [P-9F568CABD4].
- **bioethics_law**: Bioethics considers what may be done to people with the diagnosis. One proposal would justify compulsory moral habilitation in specific cases on public safety grounds [P-73C2BE25A1]. (5 surveyed; 2 deep-extracted: 39.0% bio, 34.0% psycho, 27.0% social.) | Methods: Ethical argument and legal commentary. | Blind spots: Arguments from public safety can overlook consent, error and unequal enforcement. A legal commentary on insanity and ASPD was available only as a citation, so its content is not reported [P-DEF8B19E1F]. No critical psychiatry or lived-experience paper was found to test these claims.

### Theory Comparisons
- **Developmental continuity model** [mainstream_consensus]: ASPD usually follows antisocial behaviour in childhood, shaped by individual traits and family environment [P-776900B7FD]. | Evidence: Supported by longitudinal samples, including prediction of ASPD from callous-unemotional traits in 754 young people [P-79561AE24C]. Most antisocial children do not become antisocial adults, so prediction for any one child is limited. | Mainstream: This underlies clinical emphasis on early identification of conduct problems [P-0B21394710].
- **Neurobiological deficit model** [active_debate]: Differences in prefrontal, amygdala and autonomic function contribute to antisocial behaviour in ASPD [P-CDA878B1D8]. | Evidence: Supported by a small structural study and a meta-analysis of connectivity [P-E57DDD5CCD], but samples are mixed and designs cannot show cause. Molecular findings such as lower amygdala FAAH need replication [P-9DA78A2423]. | Mainstream: Accepted as one line of research; no biological test for ASPD is established in this literature.
- **Psychopathy as related but distinct** [active_debate]: Psychopathy is not merely a violent variant of ASPD, and criminal behaviour is a correlate, not a component, of it [P-631A467AC9]. | Evidence: Factor analysis supports interpersonal and affective dimensions beyond conduct [P-DD3094ADC7]. Some cognitive impairments are shared whether or not psychopathy is present, although the groups compared were small [P-694487D6B7]. | Mainstream: The DSM-5 alternative model responds by describing ASPD through dimensional traits, and is seen by some as a vast improvement [P-1DB3B0BC3D].
- **Adversity and gene-environment pathway** [active_debate]: Early adversity affects later antisocial behaviour partly through biological change, such as methylation of the serotonin transporter promoter after childhood sexual abuse [P-68BCC5C508]. | Evidence: Based on 155 women, with methylation measured in cell lines and not in brain tissue [P-68BCC5C508]. Prenatal famine findings also point to early environmental influence [P-4C9BBF02C0]. | Mainstream: Broadly compatible with multifactorial accounts of risk [P-0B21394710], but specific mechanisms remain unconfirmed.
- **Eliminativist critique** [heterodox_minority]: ASPD is defined by harm to others and by social norms, so it should not count as a mental disorder [P-6091F101D2]. | Evidence: A conceptual argument, not an empirical test. Sociological work adds that acceptance outran solid evidence [P-14559428F8], while predictive links with violence show usefulness without proving disorder [P-2510061FC9]. | Mainstream: Defenders argue that Cluster B disorders are fundamentally mental [P-0F016E118D]; the critics themselves accept practical reasons for retaining the diagnosis.
- **Compulsory moral neurohabilitation** [heterodox_minority]: Undeveloped moral feeling in conduct disorder and ASPD should be corrected, possibly with neurotechnologies and in some cases under compulsion [P-73C2BE25A1]. | Evidence: An ethical proposal that presents no outcome data. The certainty ratings reported from two Cochrane reviews of drug and psychological treatment are low or very low [P-7C042CB171] [P-5B9B12AC4E], which weakens the case for compulsion. | Mainstream: Guidance instead covers treatment, management and prevention and notes that people with ASPD have tended to be excluded from services [P-48AE11A7CB].
