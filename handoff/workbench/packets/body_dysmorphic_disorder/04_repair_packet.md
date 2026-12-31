# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`body_dysmorphic_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/body_dysmorphic_disorder/04_hub_revised.json`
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
      "module_id": "lived_experience_epistemic",
      "claim": "First-person research is stronger here than for many diagnoses.",
      "cited_paper_id": "P-7E1CF870A1",
      "verdict": "unsupported",
      "note": "The sentence has no citation, and nothing in the packet compares BDD with other diagnoses. The first-person paper cited two sentences later points the other way: its authors call BDD understudied and say few studies give voice to people with firsthand experience."
    },
    {
      "module_id": "evidence_quality_replication",
      "claim": "Measurement strongly affects prevalence: a questionnaire survey of Saudi adults gave 24.4% [P-946ED4B2D7], against a weighted community estimate of 1.9% [P-FD47107D72].",
      "cited_paper_id": "P-946ED4B2D7",
      "verdict": "overstated",
      "note": "Both figures match, but the comparison cannot isolate measurement. The two estimates also differ in country, recruitment (an online survey against pooled community studies) and period. Measurement is a likely contributor, not a demonstrated cause."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "Cosmetic treatment rarely helps: in one retrospective study, overall BDD severity improved with only 2.3% of procedures [P-FB7890ED49].",
      "cited_paper_id": "P-FB7890ED49",
      "verdict": "overstated",
      "note": "Checked from the overview. The 2.3% figure is right, but it covers surgical and minimally invasive treatments received by 42 people and recalled later. The abstract in the extraction packet adds that these treatments were more likely than other cosmetic procedures to reduce preoccupation with the treated body part, so 'rarely helps' is broader than the finding."
    },
    {
      "module_id": "nosology_heterogeneity",
      "claim": "BDD belongs to a family of conditions related to OCD, with shared familial and genetic influences [P-226CCC010D].",
      "cited_paper_id": "P-226CCC010D",
      "verdict": "partially_supported",
      "note": "Checked from the theory comparison. The study supports familial aggregation only: the digest says its design does not separate genetic from shared environmental influence, as the draft itself notes under genetics. The genetic half needs the twin paper P-9E7A405D86, which concerns traits in women, not diagnosed BDD."
    },
    {
      "module_id": "biopsychosocial_balance",
      "claim": "78.7% of 75 people with BDD reported childhood maltreatment, although there was no comparison group in the evidence supplied [P-C70FB80C17]",
      "cited_paper_id": "P-C70FB80C17",
      "verdict": "supported",
      "note": "The figure and sample match, and the draft rightly points out the missing comparison group, so the figure is not presented as evidence of raised risk."
    },
    {
      "module_id": "interdisciplinary_interfaces",
      "claim": "BDD was also associated with suicidality (OR=3.63, 95% CI=2.62 to 4.63), but the authors urge caution because studies were few and of low methodological quality [P-0D29440E86].",
      "cited_paper_id": "P-0D29440E86",
      "verdict": "supported",
      "note": "The estimate, interval and caution all match. The separate estimates for attempts (OR 3.30) and ideation (OR 2.57), and the scarcity of evidence on suicide deaths, would add clinical value."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "American students reported more body image concern than German students, but the prevalence of probable BDD did not show the same contrast [P-72D80F1D93]",
      "cited_paper_id": "P-72D80F1D93",
      "verdict": "supported",
      "note": "Matches the authors' summary. With 101 and 133 students and about 4% meeting criteria, the study had little power to detect a difference in disorder, and the draft should say so."
    },
    {
      "module_id": "mainstream_vs_fringe",
      "claim": "a review of psychedelic treatment included five studies, none listed as a randomised trial [P-050501B5E7]",
      "cited_paper_id": "P-050501B5E7",
      "verdict": "supported",
      "note": "Matches the digest: two exploratory studies, two case reports and one prospective study. The conclusion that this does not support clinical use is proportionate."
    }
  ],
  "disciplinary_balance_score": 82,
  "disciplinary_balance_note": "Phenomenology, ethics, history and first-person work shape the argument, and the lack of sociology and critical psychiatry papers is disclosed. However, lived experience (3 papers) and anthropology (1) were deep-extracted but have no perspective, the six surveyed philosophy papers are never mentioned, and population sex differences are left out.",
  "fringe_fairness_score": 86,
  "fringe_fairness_note": "The metabolomic and psychedelic papers are treated with proportionate scepticism, and the muscle dysmorphia proposal is stated fairly. The social media explanation is answered partly with a meta-regression of surgical samples, which is weak evidence on that question.",
  "tier_consistency_score": 79,
  "tier_consistency_note": "Every discipline count, BPS split and cited figure I checked by script matches the packet. The faults are inferential: an unsupported claim about the strength of first-person research, a causal reading of a confounded prevalence comparison, and an OCD-spectrum model called mainstream consensus in one place and a live dispute in another.",
  "flagged_caveats": [
    "Unsupported claim, lived_experience_epistemic. Replace 'First-person research is stronger here than for many diagnoses.' with 'Several first-person studies were found, although researchers note that few studies give voice to people with direct experience of BDD [P-7E1CF870A1].'",
    "Overstated claim, evidence_quality_replication. Replace 'Measurement strongly affects prevalence: a questionnaire survey of Saudi adults gave 24.4% [P-946ED4B2D7], against a weighted community estimate of 1.9% [P-FD47107D72].' with 'Prevalence estimates vary widely: an online questionnaire survey of Saudi adults gave 24.4% [P-946ED4B2D7], against a weighted community estimate of 1.9% [P-FD47107D72]. Measurement probably contributes, but the samples also differ in country and recruitment.'",
    "Overstated claim, overview. Replace 'Cosmetic treatment rarely helps: in one retrospective study, overall BDD severity improved with only 2.3% of procedures [P-FB7890ED49].' with 'Cosmetic procedures rarely improved the disorder as a whole: in one retrospective study in which 42 people had received surgical or minimally invasive treatment, overall BDD severity improved with only 2.3% of treatments [P-FB7890ED49].'",
    "Overstated claim, treatment_landscape. Replace 'Cosmetic procedures seldom improved overall severity [P-FB7890ED49].' with 'In one retrospective study, surgical and minimally invasive procedures seldom improved overall severity [P-FB7890ED49].'",
    "Partially supported claim, obsessive-compulsive spectrum model. Replace 'BDD belongs to a family of conditions related to OCD, with shared familial and genetic influences [P-226CCC010D].' with 'BDD belongs to a family of conditions related to OCD: it aggregates in the families of people with OCD [P-226CCC010D], and related traits share genetic influences in female twins [P-9E7A405D86].'",
    "Tier conflict: the obsessive-compulsive spectrum model is labelled mainstream consensus, but controversy_fault_lines presents it as a dispute, and the comparison paper calls the relationship unclear [P-4A0AEEBCD6]. The statement that it is 'Widely used in classification and research' has no source in the digest. Relabel it active_debate or add support.",
    "Unverified statement: 'Current classification continues to treat it as a type of BDD' (muscle dysmorphia) rests here on a 2010 review written before DSM-5 [P-235AFC0FBC]. Replace 'Current classification continues to treat it as a type of BDD' with 'The 2010 review describes it as classed under BDD at that time [P-235AFC0FBC]', or add a current source.",
    "Omitted sex differences: a twin study found clinically significant symptoms in 1.3-3.3% of females and 0.2-0.6% of males [P-46A96B1465], while the US survey found similar rates of 2.5% and 2.2% [P-175B485DEA]. This disagreement belongs in cross_cultural_demographic, which covers only which body areas concern men and women.",
    "Omitted screening evidence: the draft says the consent-screening proposal is untested but never mentions the questionnaire with 100% sensitivity and 93% specificity in 46 cosmetic dermatology patients [P-33072337D2]. The sample is small, but the omission leaves the impression that no screening tool has been studied.",
    "The later CBT meta-analysis had high heterogeneity (I2 above 75%) in most analyses and a wide remission interval [P-2672E99775]. The draft cites it only on whether CBT is superior to other treatments and gives none of its effect estimates or this limit.",
    "Lived experience and anthropology have deep-extracted papers but no perspective, and philosophy of psychiatry had six surveyed papers and none extracted. Add short perspectives or state the reasons. If P-29E5E2FBD4 is added, note that it overlaps with P-51090EDDBF and is not independent evidence."
  ],
  "limitations": [
    "7 of the 44 extracted papers rest on scout-written summaries, not abstracts, including all three bioethics and law papers, the phenomenology of shame paper and the twin study of genetic overlap with OCD.",
    "Only 4 of the 44 extracted papers were read in full text.",
    "90.9% of papers with known geography are from WEIRD institutions, and no sociology or critical psychiatry paper was found.",
    "Most evidence on adversity, shame, self-esteem and social media is cross-sectional or retrospective.",
    "Morselli's 1891 paper is known only through secondary sources.",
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
  "overview_md": "Body Dysmorphic Disorder (BDD), a preoccupation with perceived flaws in appearance, lies between obsessive-compulsive research, cosmetic medicine and studies of shame. This review surveyed 289 papers and deep-extracted 44. The corpus-derived Validity Index is 79.9 and the corpus-derived Controversy Index is 92.5; both describe this literature and are not measures of biological truth. BDD affects an estimated 1.9% of adults in the community and 20.1% of people seeking rhinoplasty, yet is poorly identified [P-FD47107D72]. Its severity can be measured reliably with a dedicated clinician-rated scale [P-E28ADD8313].\n\nWhere the disorder belongs is less certain. In 1,074 pairs of female twins, body dysmorphic and obsessive-compulsive traits overlapped largely through shared genetic influences [P-9E7A405D86]. Direct comparison is more cautious: people with BDD had poorer insight than those with OCD and were more likely to have had suicidal ideation and major depression [P-4A0AEEBCD6]. Phenomenological work offers another starting point, describing shame and guilt as emotions that incorporate the gaze and voice of others [P-D14D0F15CB].\n\nAcross the 44 deep-extracted papers, framing averages 23.7% biological, 49.1% psychological and 27.2% social. The 17 biological-approach papers average 45.3% biological, while the 7 social-approach papers average 45.0% social. Interdisciplinary Cohesion is 75.4, but cohesion between the four broad approaches is lower at 49.6. Early experience links several fields. A meta-analysis of 27 articles associated adverse childhood experiences with body dysmorphic symptoms, most strongly for teasing (r = 0.423, 95% CI .360 to .482) [P-7B78A97D78].\n\nSocial media is the most visible point of dispute. A Saudi survey found BDD more frequent among heavy users of Instagram and Snapchat [P-946ED4B2D7], but its cross-sectional design cannot show cause. Researchers working from first-person accounts argue that such explanations neglect the complexity of onset, which participants traced to bullying, criticism, rejection and abuse [P-51090EDDBF].\n\nCognitive-behavioural therapy (CBT) outperformed waitlist or credible psychological placebo when seven trials were pooled [P-E68E110660], although a later meta-analysis found insufficient evidence that it is the best psychological treatment [P-2672E99775]. Cosmetic treatment rarely helps: in one retrospective study, overall BDD severity improved with only 2.3% of procedures [P-FB7890ED49]. Of the 263 papers with known geography, 90.9% come from WEIRD institutions, and no sociology or critical psychiatry paper was found.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "The corpus-derived Validity Index is 79.9. A national US telephone survey put point prevalence at 2.4% (49/2,048), though it used lay interviewers and had a 56.3% response rate [P-175B485DEA]. The BDD-YBOCS showed good interrater and test-retest reliability in 125 people with BDD [P-E28ADD8313]. In 200 individuals the disorder usually began in adolescence and was marked by poor insight and high comorbidity [P-D0ADD5FF07].",
      "citations": [
        "P-175B485DEA",
        "P-E28ADD8313",
        "P-D0ADD5FF07"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "The corpus-derived Controversy Index is 92.5. One dispute is whether BDD is part of an obsessive-compulsive spectrum or even a type of OCD [P-4A0AEEBCD6]. Another is whether social media explains onset, a claim that first-person research calls an unhelpful conflation [P-51090EDDBF]. Ethicists add a third, concluding that non-surgical cosmetic procedures are generally not in the best interests of people with BDD while warning against value judgements in assessing capacity [P-2EDBE8E19C].",
      "citations": [
        "P-4A0AEEBCD6",
        "P-51090EDDBF",
        "P-2EDBE8E19C"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "The 44 deep-extracted papers average 23.7% biological, 49.1% psychological and 27.2% social framing, which describes the literature selected, not the causes of BDD. Twin research estimated heritability of body dysmorphic concerns at 49% (95% CI 38-54%) at age 15 and 37% (95% CI 29-42) at ages 20-28 [P-46A96B1465]. Adversity is also common: 78.7% of 75 people with BDD reported childhood maltreatment, although there was no comparison group in the evidence supplied [P-C70FB80C17].",
      "citations": [
        "P-46A96B1465",
        "P-C70FB80C17"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "Enrico Morselli proposed dysmorphophobia in 1891 as a form of insanity with fixed ideas; the original is known here only through secondary sources [P-0D7232AE93]. A study of 178 historical cases found those reported before DSM III more heterogeneous than later ones [P-DF90E690BA]. By 1993 a series of 30 patients described a secretive, chronic and impairing disorder possibly related to OCD or mood disorder [P-95A4594B89].",
      "citations": [
        "P-0D7232AE93",
        "P-DF90E690BA",
        "P-95A4594B89"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "Interdisciplinary Cohesion is 75.4, but cohesion between the four broad approaches is 49.6. Cosmetic medicine is the key meeting point, with an estimated BDD prevalence of 18.6% across 65 studies of plastic surgery patients [P-9A2D6CEEF4]. BDD was also associated with suicidality (OR=3.63, 95% CI=2.62 to 4.63), but the authors urge caution because studies were few and of low methodological quality [P-0D29440E86].",
      "citations": [
        "P-9A2D6CEEF4",
        "P-0D29440E86"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 22 were coded mainstream consensus, 19 active debate, 2 heterodox minority and 1 historical; none was coded fringe. The heterodox papers are preliminary: a metabolite study compared eight patients with eight controls [P-011986DB0D], and a review of psychedelic treatment included five studies, none listed as a randomised trial [P-050501B5E7]. Neither supports clinical use at present.",
      "citations": [
        "P-011986DB0D",
        "P-050501B5E7"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "Family evidence places BDD within a familial OCD spectrum [P-226CCC010D], but clinical comparison finds poorer insight and more frequent delusional belief in BDD than in OCD [P-4A0AEEBCD6]. Muscle dysmorphia is a further boundary problem, since one review argues that it fits better with eating disorders [P-235AFC0FBC]. Low self-esteem was related to severity beyond depressive symptoms, though controlling for depression reduced the association [P-4E65D3569E].",
      "citations": [
        "P-226CCC010D",
        "P-4A0AEEBCD6",
        "P-235AFC0FBC",
        "P-4E65D3569E"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "Only 4 of the 44 deep-extracted papers were read in full text; 29 report a usable sample size (median 200). Measurement strongly affects prevalence: a questionnaire survey of Saudi adults gave 24.4% [P-946ED4B2D7], against a weighted community estimate of 1.9% [P-FD47107D72]. Biological studies are small, such as an EEG comparison of 18 patients and 18 controls [P-6955FCD60D], and a leading neurobiological model is described by its authors as preliminary [P-C03589E2DC].",
      "citations": [
        "P-946ED4B2D7",
        "P-FD47107D72",
        "P-6955FCD60D",
        "P-C03589E2DC"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "International consensus supports psychoeducation, CBT adapted to BDD, and SSRIs, sometimes at high doses, but large-scale trials of added medications are lacking [P-8FAF8DE16A]. In seven trials with 299 participants, CBT reduced symptoms (delta=-1.22, 95% CI=-1.66 to -0.79) [P-E68E110660]. Internet-based CBT was followed by lower symptoms in routine Swedish care, without a control group [P-D59E689D0B]. Cosmetic procedures seldom improved overall severity [P-FB7890ED49].",
      "citations": [
        "P-8FAF8DE16A",
        "P-E68E110660",
        "P-D59E689D0B",
        "P-FB7890ED49"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "Of the 263 papers with known geography, 90.9% are from WEIRD institutions. American students reported more body image concern than German students, but the prevalence of probable BDD did not show the same contrast [P-72D80F1D93], so concern and disorder should not be equated. In a comparison of 49 women and 27 men with BDD, skin was the most common concern in both, while men focused more on muscularity [P-6AD7A97BB2].",
      "citations": [
        "P-72D80F1D93",
        "P-6AD7A97BB2"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "First-person research is stronger here than for many diagnoses. Ten participants described mirrors as controlling, imprisoning and disempowering [P-7336774FBC], and 12 others spoke of being consumed by the disorder, of a flawed self and of intolerable uncertainty about appearance [P-7E1CF870A1]. Young people saw both harm and some benefit in family accommodation of their symptoms [P-12F97BC6F9]. These samples are small.",
      "citations": [
        "P-7336774FBC",
        "P-7E1CF870A1",
        "P-12F97BC6F9"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry presents BDD as a chronic, impairing and often hidden disorder that usually begins in adolescence [P-D0ADD5FF07]. It debates how closely BDD is related to OCD [P-4A0AEEBCD6]. (138 surveyed; 9 deep-extracted: 26.7% bio, 47.8% psycho, 25.5% social.)",
      "primary_methods": "Clinical case series, structured interviews and severity scales.",
      "blind_spots": "Focus on insight and symptoms can hide the bullying and criticism that people describe. Several of the extracted papers share a lead author, and samples often come from people already in contact with services or studies.",
      "key_citations": [
        "P-D0ADD5FF07",
        "P-4A0AEEBCD6"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience looks for differences in attention and visual processing. One EEG study found reduced alpha power in BDD while participants viewed optical illusions, suggesting impaired allocation of attention [P-6955FCD60D]. (10 surveyed; 2 deep-extracted: 72.5% bio, 22.5% psycho, 5.0% social.)",
      "primary_methods": "EEG and synthesis of imaging, neurochemical and neuropsychological studies.",
      "blind_spots": "Small case-control samples cannot show whether differences cause BDD or result from it. The integrated model remains preliminary [P-C03589E2DC], and cultural standards of beauty do not appear in it.",
      "key_citations": [
        "P-6955FCD60D",
        "P-C03589E2DC"
      ]
    },
    {
      "discipline": "genetics",
      "framing": "Genetics finds body dysmorphic concerns moderately heritable in twins [P-46A96B1465]. It links BDD traits to obsessive-compulsive traits through shared genetic influence [P-9E7A405D86]. (7 surveyed; 4 deep-extracted: 71.3% bio, 16.3% psycho, 12.4% social.)",
      "primary_methods": "Twin modelling and family studies.",
      "blind_spots": "Trait-level results may not apply to diagnosed BDD, and one key twin sample included only women [P-9E7A405D86]. The family study does not separate genes from shared environment [P-226CCC010D].",
      "key_citations": [
        "P-46A96B1465",
        "P-9E7A405D86",
        "P-226CCC010D"
      ]
    },
    {
      "discipline": "psychopharmacology",
      "framing": "Psychopharmacology centres on SSRIs, which may need high doses and long periods to reach full benefit [P-8FAF8DE16A]. Interest in psychedelics is at an exploratory stage [P-050501B5E7]. (11 surveyed; 2 deep-extracted: 50.0% bio, 40.0% psycho, 10.0% social.)",
      "primary_methods": "Expert consensus, treatment synthesis and early exploratory studies.",
      "blind_spots": "The consensus itself notes the lack of large-scale trials of adjunctive drugs. A partial response to medication does not explain what the distress is about.",
      "key_citations": [
        "P-8FAF8DE16A",
        "P-050501B5E7"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology treats BDD as maintained by shame, compulsions and self-evaluation, and sees CBT as efficacious with substantial room for improvement [P-E68E110660]. Body shame was more closely tied to BDD symptoms, and general shame to wider outcomes [P-DEB81E74CB]. (51 surveyed; 7 deep-extracted: 8.6% bio, 74.3% psycho, 17.1% social.)",
      "primary_methods": "Randomised trials, meta-analysis, online surveys and symptom network models.",
      "blind_spots": "Therapy aimed at individual beliefs may leave appearance-based discrimination unexamined. Trials comparing CBT with medication are lacking [P-E68E110660], and network findings need replication [P-36E3F06EAF].",
      "key_citations": [
        "P-E68E110660",
        "P-DEB81E74CB",
        "P-36E3F06EAF"
      ]
    },
    {
      "discipline": "cognitive_psychology",
      "framing": "Cognitive psychology places excessive self-focused attention on a distorted body image at the core of BDD [P-4773A8588D]. Memory differences appear linked to weaker organisational strategies [P-9DE4946E1A]. (4 surveyed; 2 deep-extracted: 25.0% bio, 65.0% psycho, 10.0% social.)",
      "primary_methods": "Theoretical modelling and neuropsychological testing.",
      "blind_spots": "The memory study compared only 17 patients with 17 healthy controls and no OCD group, so specificity is unknown [P-9DE4946E1A]. The models say little about where harsh standards come from.",
      "key_citations": [
        "P-4773A8588D",
        "P-9DE4946E1A"
      ]
    },
    {
      "discipline": "developmental_psychology",
      "framing": "Developmental psychology traces symptoms to early adversity, with teasing showing the largest association [P-7B78A97D78]. It also studies how families adapt to a young person's BDD [P-12F97BC6F9]. (3 surveyed; 3 deep-extracted: 6.7% bio, 48.3% psycho, 45.0% social.)",
      "primary_methods": "Meta-analysis of childhood experience, retrospective reports and family interviews.",
      "blind_spots": "Adult recall and cross-sectional associations cannot establish cause. In one sample, sexual abuse severity did not predict BDD severity once other factors were included [P-C70FB80C17].",
      "key_citations": [
        "P-7B78A97D78",
        "P-12F97BC6F9",
        "P-C70FB80C17"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology shows that prevalence depends on setting, from 1.9% of community adults to 13.2% in general cosmetic surgery [P-FD47107D72]. Prevalence among plastic surgery patients also varied by country and specialty [P-9A2D6CEEF4]. (43 surveyed; 3 deep-extracted: 16.7% bio, 40.0% psycho, 43.3% social.)",
      "primary_methods": "Population surveys, weighted prevalence reviews and meta-analysis.",
      "blind_spots": "Counts depend on questionnaires and lay interviews that may not match clinical diagnosis. High rates in cosmetic clinics reflect who seeks treatment, not the general population.",
      "key_citations": [
        "P-FD47107D72",
        "P-9A2D6CEEF4"
      ]
    },
    {
      "discipline": "public_health",
      "framing": "Public health examines wide exposures and access to care. It reports an association between heavy Instagram and Snapchat use and BDD [P-946ED4B2D7], and tests internet therapy in routine services [P-D59E689D0B]. (3 surveyed; 2 deep-extracted: 5.0% bio, 52.5% psycho, 42.5% social.)",
      "primary_methods": "Online surveys and uncontrolled service evaluation.",
      "blind_spots": "Cross-sectional surveys invite causal claims that they cannot support. Emphasis on screen time may distract from bullying and abuse.",
      "key_citations": [
        "P-946ED4B2D7",
        "P-D59E689D0B"
      ]
    },
    {
      "discipline": "history_of_psychiatry",
      "framing": "History describes dysmorphophobia as a convergence of Morselli's term, late 19th-century concepts and later clinical usage [P-DF90E690BA]. On this view, the category's stability depends partly on social conditions. (2 surveyed; 1 deep-extracted: 15.0% bio, 35.0% psycho, 50.0% social.)",
      "primary_methods": "Conceptual history and quantitative analysis of published cases.",
      "blind_spots": "Published historical cases are selected and reported by different standards, which may explain part of the change across eras. Only one paper was deep-extracted.",
      "key_citations": [
        "P-DF90E690BA"
      ]
    },
    {
      "discipline": "phenomenology",
      "framing": "Phenomenology starts from the lived body and how it feels to be seen. It uses the contrast between lived and corporeal body to understand both BDD and melancholic depression [P-D14D0F15CB]. (4 surveyed; 2 deep-extracted: 5.0% bio, 52.5% psycho, 42.5% social.)",
      "primary_methods": "Philosophical analysis and interpretative study of personal accounts.",
      "blind_spots": "Rich description cannot establish frequency or cause. Accounts of origin are given in retrospect by people who identified the causes themselves [P-51090EDDBF].",
      "key_citations": [
        "P-D14D0F15CB",
        "P-51090EDDBF"
      ]
    },
    {
      "discipline": "bioethics_law",
      "framing": "Bioethics asks whether cosmetic treatment can be justified when dissatisfaction is likely [P-4FCB955606]. Forensic authors propose brief BDD screening as part of informed consent [P-1F4564AD01]. (3 surveyed; 3 deep-extracted: 11.7% bio, 46.7% psycho, 41.6% social.)",
      "primary_methods": "Ethical analysis, unsystematised review and a conference proposal.",
      "blind_spots": "A protective stance may slide into paternalism if BDD is assumed to remove capacity. The screening proposal has not been tested in the evidence supplied. No sociology or critical psychiatry paper was available to question beauty norms or the cosmetic industry.",
      "key_citations": [
        "P-4FCB955606",
        "P-1F4564AD01"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Cognitive behavioural model",
      "tier": "mainstream_consensus",
      "core_claim": "Excessive self-focused attention on a distorted body image, followed by negative appraisal and rumination, maintains BDD [P-4773A8588D].",
      "evidence_status": "Trials show that CBT reduces symptoms [P-E68E110660], which is consistent with the model without proving its mechanism. Its superiority over other psychological treatments is not established [P-2672E99775].",
      "mainstream_response": "CBT customised to BDD is recommended by international consensus [P-8FAF8DE16A].",
      "citations": [
        "P-4773A8588D",
        "P-E68E110660",
        "P-2672E99775",
        "P-8FAF8DE16A"
      ]
    },
    {
      "theory_name": "Obsessive-compulsive spectrum model",
      "tier": "mainstream_consensus",
      "core_claim": "BDD belongs to a family of conditions related to OCD, with shared familial and genetic influences [P-226CCC010D].",
      "evidence_status": "Supported by a blinded family study and by twin evidence at the level of traits [P-9E7A405D86]. Differences in insight, suicidal ideation and depression show that the two are not interchangeable [P-4A0AEEBCD6].",
      "mainstream_response": "Widely used in classification and research, although the exact relationship is still described as unclear [P-4A0AEEBCD6].",
      "citations": [
        "P-226CCC010D",
        "P-9E7A405D86",
        "P-4A0AEEBCD6"
      ]
    },
    {
      "theory_name": "Adversity and shame pathway",
      "tier": "active_debate",
      "core_claim": "Bullying, appearance-focused criticism, rejection and abuse contribute to BDD, with shame as a central experience [P-51090EDDBF].",
      "evidence_status": "Meta-analysis links adverse childhood experiences to symptoms (r = 0.289, 95% CI .240 to .337) [P-7B78A97D78], and body shame relates to BDD features [P-DEB81E74CB]. The evidence is mainly retrospective or cross-sectional.",
      "mainstream_response": "Broadly compatible with cognitive accounts, but treatments still need testing for whether they reduce shame [P-DEB81E74CB].",
      "citations": [
        "P-51090EDDBF",
        "P-7B78A97D78",
        "P-DEB81E74CB"
      ]
    },
    {
      "theory_name": "Social media and beauty-ideal explanation",
      "tier": "active_debate",
      "core_claim": "Heavy use of image-based platforms encourages negative appraisal of one's appearance and so contributes to BDD [P-946ED4B2D7].",
      "evidence_status": "Based here on one cross-sectional online survey, in which 29% of those using the platforms 4-7 h per day and 19% of those using them under an hour screened positive [P-946ED4B2D7]. Reverse causation is possible, and a meta-regression of surgical studies found no significant relationship between publication year and prevalence [P-9A2D6CEEF4].",
      "mainstream_response": "Researchers using first-person accounts caution that this explanation oversimplifies onset [P-51090EDDBF].",
      "citations": [
        "P-946ED4B2D7",
        "P-9A2D6CEEF4",
        "P-51090EDDBF"
      ]
    },
    {
      "theory_name": "Neurobiological processing model",
      "tier": "active_debate",
      "core_claim": "BDD reflects differences in brain systems identified through neuropsychological, genetic, neurochemical and imaging research [P-C03589E2DC].",
      "evidence_status": "Its authors describe the model as preliminary. Supporting studies are small, including an EEG study of 18 patients and 18 controls [P-6955FCD60D].",
      "mainstream_response": "Treated as a promising research direction and not as a basis for diagnosis; no biomarker is established in this literature.",
      "citations": [
        "P-C03589E2DC",
        "P-6955FCD60D"
      ]
    },
    {
      "theory_name": "Muscle dysmorphia as an eating disorder",
      "tier": "heterodox_minority",
      "core_claim": "Muscle dysmorphia belongs on an eating disorder spectrum and not under BDD, because of its conceptual similarity to anorexia nervosa [P-235AFC0FBC].",
      "evidence_status": "A conceptual review whose authors call for better measures of male eating disorder pathology. It questions one subtype, not BDD as a whole.",
      "mainstream_response": "Current classification continues to treat it as a type of BDD, and gender studies of BDD report muscularity concerns in men [P-6AD7A97BB2].",
      "citations": [
        "P-235AFC0FBC",
        "P-6AD7A97BB2"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Body Dysmorphic Disorder (`body_dysmorphic_disorder`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 289 | Deep Extracted: 44 | Research Depth: 92.6/100 (Comprehensive)
- Mechanical Gate: citations 167/167 (100.0%), verbatim quotes 60/60 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 289, "extracted_papers": 44, "extracted_full_text_count": 4, "full_text_count": 19, "abstract_only_count": 270, "metadata_only_count": 0, "full_text_pct": 6.6, "total_citations": 19938, "median_citations": 44, "median_sample_size": 200, "empirical_with_sample_n": 29, "year_min": 1891, "year_max": 2025, "unclassified_reference_edges": 327, "bps_framing_divergence": 54.4, "extracted_evidence_pyramid": {"qualitative": 5, "philosophical_conceptual": 3, "review_or_commentary": 4, "epidemiological_cohort": 20, "meta_analysis": 6, "systematic_review": 3, "historical": 1, "neuroimaging": 1, "clinical_guideline": 1}}, "approach_counts_surveyed": {"biological": 166, "psychological": 58, "social": 49, "philosophical": 16}, "discipline_counts_surveyed": {"psychiatry": 138, "neuroscience": 10, "genetics": 7, "psychopharmacology": 11, "clinical_psychology": 51, "cognitive_psychology": 4, "developmental_psychology": 3, "epidemiology": 43, "public_health": 3, "sociology": 0, "anthropology": 1, "history_of_psychiatry": 2, "philosophy_of_psychiatry": 6, "phenomenology": 4, "bioethics_law": 3, "critical_psychiatry": 0, "lived_experience": 3}, "cross_discipline_cohesion_score": 75.4, "cross_discipline_resolved_links": 256, "approach_cohesion_score": 49.6, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.684, "neuroscience": 0.077, "genetics": 0.319, "psychopharmacology": 0.2, "clinical_psychology": 0.087, "developmental_psychology": 0.143, "epidemiology": 0.167, "public_health": 0.0, "anthropology": 0.214, "phenomenology": 0.053, "bioethics_law": 0.214}, "strongest_citation_bridges": [{"source_discipline": "epidemiology", "target_discipline": "psychiatry", "citation_share": 0.619, "count": 26}, {"source_discipline": "genetics", "target_discipline": "psychiatry", "citation_share": 0.489, "count": 23}, {"source_discipline": "phenomenology", "target_discipline": "psychiatry", "citation_share": 0.579, "count": 22}, {"source_discipline": "clinical_psychology", "target_discipline": "psychiatry", "citation_share": 0.565, "count": 13}, {"source_discipline": "neuroscience", "target_discipline": "psychiatry", "citation_share": 0.538, "count": 7}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 289 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"philosophical": 8, "biological": 17, "psychological": 12, "social": 7}, "bps_n_by_discipline": {"phenomenology": 2, "bioethics_law": 3, "lived_experience": 3, "genetics": 4, "neuroscience": 2, "cognitive_psychology": 2, "clinical_psychology": 7, "psychiatry": 9, "anthropology": 1, "developmental_psychology": 3, "epidemiology": 3, "public_health": 2, "history_of_psychiatry": 1, "psychopharmacology": 2}, "bps_n_by_era": {"2015–Present": 26, "2000–2014": 15, "Pre-2000": 3}, "bps_overall": {"bio": 0.237, "psycho": 0.491, "social": 0.272}, "bps_by_approach": {"biological": {"bio": 0.453, "psycho": 0.365, "social": 0.182}, "psychological": {"bio": 0.108, "psycho": 0.663, "social": 0.229}, "social": {"bio": 0.121, "psycho": 0.429, "social": 0.45}, "philosophical": {"bio": 0.075, "psycho": 0.556, "social": 0.369}}, "bps_by_discipline": {"phenomenology": {"bio": 0.05, "psycho": 0.525, "social": 0.425}, "bioethics_law": {"bio": 0.117, "psycho": 0.467, "social": 0.416}, "lived_experience": {"bio": 0.05, "psycho": 0.667, "social": 0.283}, "genetics": {"bio": 0.713, "psycho": 0.163, "social": 0.124}, "neuroscience": {"bio": 0.725, "psycho": 0.225, "social": 0.05}, "cognitive_psychology": {"bio": 0.25, "psycho": 0.65, "social": 0.1}, "clinical_psychology": {"bio": 0.086, "psycho": 0.743, "social": 0.171}, "psychiatry": {"bio": 0.267, "psycho": 0.478, "social": 0.255}, "anthropology": {"bio": 0.1, "psycho": 0.4, "social": 0.5}, "developmental_psychology": {"bio": 0.067, "psycho": 0.483, "social": 0.45}, "epidemiology": {"bio": 0.167, "psycho": 0.4, "social": 0.433}, "public_health": {"bio": 0.05, "psycho": 0.525, "social": 0.425}, "history_of_psychiatry": {"bio": 0.15, "psycho": 0.35, "social": 0.5}, "psychopharmacology": {"bio": 0.5, "psycho": 0.4, "social": 0.1}}, "bps_by_era": {"Pre-2000": {"bio": 0.317, "psycho": 0.417, "social": 0.266}, "2000–2014": {"bio": 0.287, "psycho": 0.443, "social": 0.27}, "2015–Present": {"bio": 0.2, "psycho": 0.527, "social": 0.273}}, "evidence_pyramid": {"epidemiological_cohort": 34, "review_or_commentary": 161, "rct": 16, "meta_analysis": 17, "clinical_guideline": 1, "qualitative": 23, "historical": 10, "systematic_review": 10, "neuroimaging": 5, "philosophical_conceptual": 11, "genetics_gwas": 1}, "weird_analysis": {"weird_pct": 90.9, "non_weird_pct": 9.1, "unknown_geo_count": 26, "known_geo_count": 263, "by_region": {"North America": 137, "Western & Northern Europe": 69, "Oceania": 20, "Southern & Eastern Europe": 12, "Middle East & North Africa": 7, "East & Southeast Asia": 6, "Latin America": 6, "South Asia": 3, "Sub-Saharan Africa": 2, "Other / Multi-region": 1}, "top_countries": [{"country": "US", "count": 133}, {"country": "GB", "count": 38}, {"country": "AU", "count": 20}, {"country": "DE", "count": 12}, {"country": "SE", "count": 11}, {"country": "IT", "count": 7}, {"country": "NL", "count": 6}, {"country": "BR", "count": 6}, {"country": "CN", "count": 5}, {"country": "ES", "count": 5}]}, "epistemic_distribution": {"active_debate": 19, "mainstream_consensus": 22, "heterodox_minority": 2, "historical": 1}, "validity_index": 79.9, "controversy_index": 92.5, "literature_comorbidity_updates": [{"target_id": "obsessive_compulsive_disorder", "target_name": "Obsessive-Compulsive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.8, "supporting_paper_count": 4, "supporting_paper_ids": ["P-9E7A405D86", "P-4D1280F87F", "P-226CCC010D", "P-8FAF8DE16A"], "description": "Trait-level covariation largely explained by shared genetic influences; no diagnostic co-occurrence rate given."}, {"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.85, "supporting_paper_count": 5, "supporting_paper_ids": ["P-4A0AEEBCD6", "P-4D1280F87F", "P-DEB81E74CB", "P-8FAF8DE16A", "P-36E3F06EAF"], "description": "Lifetime rate significantly higher in BDD than in OCD; no percentage given."}, {"target_id": "social_anxiety_disorder", "target_name": "Social Anxiety Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-8FAF8DE16A"], "description": "Described as common (social anxiety); no rate given."}]}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-D0ADD5FF07] (2005) Demographic characteristics, phenomenology, comorbidity, and family history in 200 individuals with body dysmorphic diso | disc=psychiatry | tier=mainstream_consensus | n=200 | bps=(0.30/0.45/0.25) | findings: In 200 individuals, BDD usually began in adolescence, involved numerous body areas and behaviours, and was marked by poor insight, high comorbidity, functional impairment, suicidal ideation and suicide attempts.; Currently treated and untreated subjects were far more alike than different, although treated subjects had better insight and more comorbidity. | quotes: "There were far more similarities than differences between the currently treated and untreated subjects, although the treated subjects displayed better insight and had more comorbid" (Comparison of treated and untreated subjects.)
- [P-4E65D3569E] (2021) Body dysmorphic disorder and self-esteem: a meta-analysis | disc=clinical_psychology | tier=mainstream_consensus | n=6278 | bps=(0.05/0.80/0.15) | findings: Across 25 studies (6278 participants), BDD symptom severity had a moderately negative relationship with global self-esteem (r = -.42, CI = [-.48, -.35], uncorrected).; Controlling for depressive symptom severity reduced the association (pr = -.20, CI = [-.25, -.15], uncorrected), so depression partly accounts for it.; The meta-analysed relationships are cross-sectional, so they do not show whether low self-esteem precedes or follows BDD. | quotes: "The findings demonstrate that low self-esteem is an important hallmark of BDD beyond the influence of depressive symptoms." (Self-esteem and BDD beyond depression.) | "A moderately negative relationship between BDD symptom severity and global self-esteem was found" (Main pooled association.)
- [P-8FAF8DE16A] (2021) Body dysmorphic disorder: a treatment synthesis and consensus on behalf of the International College of Obsessive-Compul | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.45/0.45/0.10) | findings: The consensus supports psychoeducation, CBT customised to BDD, and SSRIs, which may need high doses and protracted periods to reach full benefit.; Adjunctive medications can be used after inadequate SSRI response, but large-scale randomised controlled trials are lacking and BDD is not an approved indication for these drugs.; Comorbid depression, social anxiety and obsessive-compulsive disorder are described as common and as affecting treatment. | quotes: "However, large-scale randomized controlled trials are lacking and BDD is not an approved indication for these medications." (Evidence gap for medication.) | "Cognitive-behavioural therapy has good evidence for efficacy for BDD, and on-line and telephone-assisted forms of therapy are showing promise." (Position on CBT.)
- [P-E28ADD8313] (1997) A severity rating scale for body dysmorphic disorder: development, reliability, and validity of a modified version of th | disc=psychiatry | tier=mainstream_consensus | n=125 | bps=(0.35/0.50/0.15) | findings: The 12-item clinician-rated BDD-YBOCS, tested in 125 subjects with BDD, showed good interrater reliability, test-retest reliability and internal consistency.; Three factors accounted for 59.6 percent of the variance. Scores correlated with global severity but not with general psychopathology, and only modestly with depression severity.; The scale was sensitive to change in a study of fluvoxamine, and the authors consider it a suitable outcome measure for treatment studies. | quotes: "The BDD-YBOCS appears to be a reliable and valid measure of BDD severity and is a suitable outcome measure in treatment studies of BDD." (Conclusion on the scale.)
- [P-FD47107D72] (2016) Body dysmorphic disorder in different settings: A systematic review and estimated weighted prevalence | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.20/0.40/0.40) | findings: Weighted prevalence of BDD was estimated at 1.9% in community adults, 2.2% in adolescents and 3.3% in student populations.; Prevalence was higher in cosmetic settings, at 13.2% in general cosmetic surgery and 20.1% in rhinoplasty surgery. Women outnumbered men in most settings, but not in cosmetic or dermatological ones.; BDD was estimated at 7.4% in adult psychiatric inpatients and 5.8% in adult outpatients, yet the authors say it is poorly identified. | quotes: "BDD is common in some psychiatric and cosmetic settings but is poorly identified." (Overall conclusion.) | "The weighted prevalence of BDD in adults in the community was estimated to be 1.9%" (Community prevalence.)
- [P-226CCC010D] (2000) The relationship of obsessive-compulsive disorder to possible spectrum disorders: results from a family study | disc=genetics | tier=mainstream_consensus | n=796 | bps=(0.65/0.20/0.15) | findings: In a blinded family study, BDD occurred more often in OCD case probands than controls, and more often in case relatives whether or not the proband had BDD, supporting a place in the familial OCD spectrum.; Familial aggregation is shown, but the design as described does not separate genetic from shared environmental influence. | quotes: "These findings indicate that certain somatoform and pathologic grooming conditions are part of the familial OCD spectrum." (Conclusion on the familial OCD spectrum.)
- [P-95A4594B89] (1993) Body dysmorphic disorder: 30 cases of imagined ugliness | disc=psychiatry | tier=historical | n=30 | bps=(0.45/0.40/0.15) | findings: In a series of 30 patients, average onset was at 15 years and average duration 18 years; 97% avoided usual social and occupational activities, 30% had been housebound and 17% had made suicide attempts.; Patients generally responded poorly to surgical, dermatologic and dental treatment and to most psychotropic medications, except fluoxetine and clomipramine, to which more than half had a complete or partial response. This is uncontrolled evidence.; The authors suggest BDD may be related to obsessive-compulsive disorder or mood disorder; 12 patients had preoccupations of probable delusional intensity. | quotes: "This often secret, chronic disorder can cause considerable distress and impairment, may be related to obsessive-compulsive disorder or mood disorder, and may respond to serotonin r" (Early conclusion on nosology and treatment.)
- [P-050501B5E7] (2023) Therapeutic uses of psychedelics for eating disorders and body dysmorphic disorder | disc=psychopharmacology | tier=heterodox_minority | n=N/A | bps=(0.55/0.35/0.10) | findings: Of 372 studies detected, five met inclusion criteria: two exploratory studies, two case reports and one prospective study. No randomised trial is listed among them.; Effects on BDD and eating disorder symptoms were identified mostly through thematic analyses and self-reports. The authors say more research is needed on safety and efficacy. | quotes: "Our findings highlight that more research is needed to determine the safety and efficacy of psychedelics in BDD and EDs" (Authors' conclusion.)
- [P-7E1CF870A1] (2023) A qualitative exploration of the lived experiences of Body Dysmorphic Disorder | disc=lived_experience | tier=active_debate | n=12 | bps=(0.05/0.75/0.20) | findings: Interviews with 12 participants with BDD gave three superordinate themes: consumed by the disorder, the flawed self, and intolerance of uncertainty about appearance.; The authors describe BDD as understudied and poorly understood, with few studies giving voice to people with firsthand experience. | quotes: "The results identified three superordinate themes; (1) consumed by the disorder, (2) the flawed self, and (3) intolerance of uncertainty about appearance." (Themes from lived experience.)
- [P-6955FCD60D] (2022) Deciding on Optical Illusions: Reduced Alpha Power in Body Dysmorphic Disorder | disc=neuroscience | tier=active_debate | n=36 | bps=(0.70/0.25/0.05) | findings: In 18 BDD patients and 18 controls viewing optical illusions, the BDD group showed significantly reduced fronto-central and parietal alpha power on EEG, and lower alpha power went with higher BDD severity.; The proposal that alpha power might serve as a biomarker rests on one small case-control sample. | quotes: "the BDD group showed significantly reduced alpha power at the fronto-central and parietal scalp areas, suggesting impaired allocation of attention." (Main EEG finding.)
- [P-46A96B1465] (2018) Prevalence and heritability of body dysmorphic symptoms in adolescents and young adults: a population-based nationwide t | disc=genetics | tier=mainstream_consensus | n=N/A | bps=(0.60/0.20/0.20) | findings: Heritability of body dysmorphic concerns was estimated at 49% (95% CI 38-54%) at age 15, 39% (95% CI 30-46) at age 18 and 37% (95% CI 29-42) at ages 20-28, with the rest attributed to non-shared environment.; Clinically significant BDD symptoms were estimated at 1 to 2% across cohorts aged 15 (n = 6968), 18 (n = 3738) and 20-28 (n = 4671), higher in females (1.3-3.3%) than males (0.2-0.6%).; Odds ratios for co-existing neuropsychiatric and alcohol-related problems ranged from 2.3 to 13.2. | quotes: "The heritability of body dysmorphic concerns was estimated to be 49% (95% CI 38-54%) at age 15" (Heritability estimate in mid-adolescence.) | "The low occurrence of BDD symptoms in adolescent boys may indicate sex differences in age of onset and/or etiological mechanisms." (Interpretation of the sex difference.)
- [P-4A0AEEBCD6] (2007) Obsessive-compulsive disorder versus body dysmorphic disorder: a comparison study of two possibly related disorders | disc=psychiatry | tier=active_debate | n=295 | bps=(0.35/0.50/0.15) | findings: OCD (n=210) and BDD (n=45) did not differ significantly on demographics, age of onset, illness duration and many other variables, but subjects with BDD had poorer insight and were more likely to be delusional.; Subjects with BDD were more likely than those with OCD to have lifetime suicidal ideation, major depressive disorder and a substance use disorder.; The authors call the OCD-BDD relationship unclear, noting proposals that BDD is an OCD-spectrum disorder or even a type of OCD. | quotes: "subjects with BDD had significantly poorer insight than those with OCD and were more likely to be delusional." (Key clinical difference from OCD.) | "OCD and BDD did not significantly differ on many variables but did have some clinically important differences." (Summary bearing on classification.)
- [P-FB7890ED49] (2010) Surgical and minimally invasive cosmetic procedures among persons with body dysmorphic disorder | disc=psychiatry | tier=mainstream_consensus | n=200 | bps=(0.20/0.45/0.35) | findings: Among 200 persons with BDD, 42 had received surgical or minimally invasive treatments, and overall BDD severity improved with only 2.3% of treatments.; Physicians were more likely to provide requested surgical or minimally invasive treatment than other cosmetic treatment, despite the poor longer-term outcome.; The evaluation was cross-sectional and retrospective, so outcomes depend on recall. | quotes: "overall BDD severity improved with only 2.3% of treatments." (Poor effect of procedures on BDD severity.) | "Cost and physician refusal were the most common reasons requested treatment was not received." (Reasons for nonreceipt.)
- [P-E68E110660] (2016) Cognitive-behavioral therapy for body dysmorphic disorder: A systematic review and meta-analysis of randomized controlle | disc=clinical_psychology | tier=mainstream_consensus | n=299 | bps=(0.10/0.80/0.10) | findings: Across seven RCTs (N=299), CBT was superior to waitlist or credible psychological placebo in reducing BDD symptoms (delta=-1.22, 95% CI=-1.66 to -0.79) and depression symptoms (5 studies; delta=-0.49, 95% CI=-0.76 to -0.22).; CBT was associated with improved insight/delusionality (4 studies; delta=-0.56, 95% CI=-0.93 to -0.19), and BDD gains were maintained at 2-4 months follow-up (3 studies; delta=-0.89, 95% CI=-1.24 to -0.54).; The specificity and long-term effects of CBT need further evaluation against credible control conditions, and trials comparing CBT with medication are lacking. | quotes: "CBT is an efficacious treatment for BDD but there is substantial room for improvement." (Overall conclusion on CBT.) | "The specificity and long-term effects of CBT for BDD require further evaluation using credible control conditions." (Limits of the trial evidence.)
- [P-0D29440E86] (2016) Suicidality in body dysmorphic disorder (BDD): A systematic review with meta-analysis | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.15/0.60/0.25) | findings: Across 17 studies, BDD was associated with suicidality (OR=3.63, 95% CI=2.62 to 4.63), including attempts (OR=3.30, 95% CI=2.18 to 4.43) and ideation (OR=2.57, 95% CI=1.44 to 3.69).; The authors advise caution because the included studies were few and of low methodological quality. Evidence on suicide deaths was scarce. | quotes: "A positive and statistically significant association was found between BDD and suicidality (OR=3.63, 95% CI=2.62 to 4.63)." (Main pooled estimate.) | "The evidence concerning suicide deaths in BDD was scarce." (Gap in the evidence.)
- [P-2672E99775] (2024) Is cognitive behavioral therapy an efficacious treatment for psychological interventions in body dysmorphic disorders? A | disc=clinical_psychology | tier=mainstream_consensus | n=667 | bps=(0.10/0.80/0.10) | findings: In 11 RCTs with 667 patients, CBT reduced BDD severity (SMD = -1.73, 95% CI -2.90 to -0.57) and increased remission (OR = 7.37, 95% CI 2.17 to 24.98) and response (OR = 8.86, 95% CI 4.85 to 16.18).; Heterogeneity was high in most analyses (I2 above 75%), and the remission interval is wide.; The authors conclude there is insufficient evidence that CBT is the best psychological intervention for BDD. | quotes: "Although CBT is effective in treating BDD, there is insufficient evidence to suggest that it is the best psychological intervention for BDD." (Efficacy is distinguished from superiority.)
- [P-235AFC0FBC] (2010) Muscle dysmorphia and the DSM-V conundrum: where does it belong? A review paper | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.15/0.55/0.30) | findings: Suggests that muscle dysmorphia, classed as a type of BDD, be reanalysed as part of an eating disorder spectrum because of its conceptual similarity to anorexia nervosa.; Muscle dysmorphia has been variously conceptualised as an eating disorder and as a type of BDD, and its placement remains debated.; The authors say future research needs more appropriate measures of male eating disorder pathology. | quotes: "We suggest that muscle dysmorphia be reanalyzed through the lens of an eating disorder spectrum." (Reclassification proposal.) | "the research suggests a strong conceptual similarity with anorexia nervosa." (Basis for the proposal.)
- [P-9A2D6CEEF4] (2024) Body Dysmorphic Disorder in Aesthetic and Reconstructive Plastic Surgery-A Systematic Review and Meta-Analysis | disc=epidemiology | tier=mainstream_consensus | n=17107 | bps=(0.15/0.40/0.45) | findings: Across 65 studies with 17,107 patients, the estimated prevalence of BDD in aesthetic and reconstructive plastic surgery was 18.6%.; Prevalence varied significantly by country and specialty, with Brazil showing the highest proportion and dermatology the smallest.; Meta-regression found no significant relationship between year of publication and prevalence. The introduction credits Enrico Morselli with coining dysmorphophobia in 1891. | quotes: "Meta-regression analysis found no significant relationship between the year of publication and prevalence rates." (No detected time trend.) | "Subgroup meta-analysis found significant variability in effect sizes across countries and types of specialty" (Heterogeneity by country and specialty.)
- [P-946ED4B2D7] (2024) The association between use of social media and the development of body dysmorphic disorder and attitudes toward cosmeti | disc=public_health | tier=active_debate | n=1483 | bps=(0.05/0.30/0.65) | findings: In an online cross-sectional survey of 1,483 Saudi adults, BDD was found in 24.4% of the sample. This questionnaire-based figure is not a diagnostic interview prevalence.; BDD was more frequent among those spending 4-7 h per day on Instagram and Snapchat (29%) than among those spending less than an hour (19%).; The design is cross-sectional, so the authors' statement that heavy use fosters a tendency toward cosmetic surgery is not a demonstrated causal effect. | quotes: "This study reveals that heavy use of these platforms is associated with negative appraisals about one's physical appearance, and it fosters one's tendency toward cosmetic surgery, " (Authors' conclusion on social media; the causal wording goes beyond the design.)
- [P-C17F0B417E] (2019) The cross-cultural and transdiagnostic nature of unwanted mental intrusions | disc=clinical_psychology | tier=active_debate | n=1473 | bps=(0.05/0.70/0.25) | findings: Among 1,473 non-clinical participants from seven countries, 64% reported having experienced all four types of unwanted mental intrusion (related to OCD, BDD, illness anxiety and eating disorders).; All intrusion types were related to each other in frequency and disturbance and to clinical measures of the four disorders, which the authors read as transdiagnostic operation.; The sample was non-clinical, 74% women and mostly university educated, so the findings do not directly describe people with BDD. | quotes: "UMIs are a common phenomenon across different cultural contexts and operate transdiagnostically across clinically different disorders." (Authors' conclusion.)
- [P-72D80F1D93] (2002) Prevalence of symptoms of body dysmorphic disorder and its correlates: a cross-cultural comparison | disc=anthropology | tier=mainstream_consensus | n=234 | bps=(0.10/0.40/0.50) | findings: Body image concerns and preoccupation were significantly greater in American (n=101) than in German (n=133) students, but the prevalence of probable BDD was not significantly different.; Among American students, 74.3% endorsed body image concerns and 28.7% were preoccupied by them, but only 4.0% appeared to meet DSM-IV criteria for BDD. | quotes: "Body image concerns and preoccupation were significantly greater in American than in German students, although the prevalence of probable body dysmorphic disorder was not." (Cross-cultural contrast between concern and disorder.)
- [P-6AD7A97BB2] (2021) An update on gender differences in major symptom phenomenology among adults with body dysmorphic disorder | disc=psychiatry | tier=active_debate | n=76 | bps=(0.15/0.50/0.35) | findings: Comparing 49 women and 27 men with BDD, skin was the most common concern in both. Women had more concerns about their legs, and men about muscularity and body build.; Women showed more severe distress about BDD behaviours and poorer insight than men. The authors call the insight finding novel and in need of further investigation. | quotes: "These data suggest that the most common body areas of concern in people with BDD have not dramatically changed over the past two decades." (Stability of body concerns over time.)
- [P-011986DB0D] (2023) Untargeted metabolomic analysis of metabolites related to body dysmorphic disorder (BDD) | disc=genetics | tier=heterodox_minority | n=16 | bps=(0.85/0.10/0.05) | findings: Plasma metabolomics comparing eight BDD patients with eight healthy controls found significant differences in metabolite abundance. The authors suggest BDD may be related to several metabolic pathways.; The sample is very small, and the pathways listed include several with no evident link to human psychiatry, such as insect hormone biosynthesis. The findings can only generate hypotheses. | quotes: "We obtained plasma samples from two independent cohorts (including eight BDD patients and eight healthy control patients)." (Very small sample.) | "However, the mechanisms causing BDD remain unclear, and its pathogenesis and adjuvant treatment methods still need to be explored." (Authors' statement of uncertainty.)
- [P-DEB81E74CB] (2017) Relative relationships of general shame and body shame with body dysmorphic phenomenology and psychosocial outcomes | disc=clinical_psychology | tier=active_debate | n=184 | bps=(0.05/0.75/0.20) | findings: In an online survey (N = 184), body shame was more strongly related to body dysmorphic phenomenology, while general shame was more strongly related to depression severity, suicide risk and functional impairment.; The paper notes that early documentation described BDD as an obsession with shame of the body (Janet, 1903).; The authors suggest treatment may need to reduce both general and body shame, and that current treatments should be tested for this. | quotes: "Body shame was more strongly related to phenomenology, whereas general shame was more strongly related to psychosocial outcomes." (Differential roles of shame.)
- [P-12F97BC6F9] (2020) Family accommodation in pediatric body dysmorphic disorder: A qualitative study | disc=developmental_psychology | tier=active_debate | n=15 | bps=(0.05/0.50/0.45) | findings: In interviews with five young people with BDD, five parents and five clinicians, every participant reported significant family accommodation, most often reassurance and engagement in rituals, then funding products.; All participants described negative effects of accommodation, yet all young people also saw positive aspects. | quotes: "Every participant commented on the negative impact FA had, including the financial burden, social implications, emotional well-being of family members, relationships, and conflict " (Mixed view of family accommodation.)
- [P-7336774FBC] (2016) 'I Once Stared at Myself in the Mirror for Eleven Hours.' Exploring mirror gazing in participants with body dysmorphic d | disc=lived_experience | tier=active_debate | n=10 | bps=(0.05/0.70/0.25) | findings: Ten participants who identified as having BDD described mirrors as controlling, imprisoning and disempowering forces with a crippling effect on life.; The authors argue that health psychologists must ask clients about their embodied experience when looking in the mirror. | quotes: "participants described mirrors as being controlling, imprisoning and disempowering forces that had a crippling and paralysing effect on life." (Lived experience of mirror gazing.)
- [P-DF90E690BA] (1996) A conceptual and quantitative analysis of 178 historical cases of dysmorphophobia | disc=history_of_psychiatry | tier=active_debate | n=178 | bps=(0.15/0.35/0.50) | findings: The category dysmorphophobia is presented as a historical convergence of a neologism coined by Enrico Morselli, late 19th century clinical concepts, and a specifiable behaviour.; Cases reported before DSM III (139 subjects) were more heterogeneous than those reported after it (39 subjects), and the later group had a better outcome.; The stability of the category is said to have depended on the epistemological capacity of its concepts and the social duration of the attitude involved. | quotes: "Patients in the former group were found to constitute a more heterogeneous group, and in the latter to have a better outcome." (Comparison of cases before and after DSM III.) | "The stability of such convergence has so far depended upon the epistemological capacity of the concepts involved and the social duration of the said attitude." (Conceptual argument about the category.)
- [P-175B485DEA] (2008) The prevalence of body dysmorphic disorder in the United States adult population | disc=epidemiology | tier=mainstream_consensus | n=2048 | bps=(0.15/0.40/0.45) | findings: In a national telephone survey, the point prevalence of DSM-IV BDD was 2.4% (49/2,048): 2.5% for women and 2.2% for men.; Interviews were done by trained lay interviewers with a 56.3% response rate, and the authors call for a study using clinically valid interviews.; Prevalence decreased after 44 years of age, and a larger proportion of respondents with BDD had never married. | quotes: "The estimated point prevalence of DSM-IV BDD among respondents was 2.4% (49/2,048)" (National prevalence estimate.) | "A study using clinically valid interviews is needed to evaluate these results." (Stated limitation.)
- [P-9DE4946E1A] (2000) Characteristics of memory dysfunction in body dysmorphic disorder | disc=cognitive_psychology | tier=active_debate | n=34 | bps=(0.40/0.55/0.05) | findings: Seventeen patients with BDD differed significantly from 17 healthy controls on verbal and nonverbal learning and memory indices.; Free recall differences were statistically mediated by organisational strategy deficits, a pattern the authors compare with OCD. No OCD group was tested directly. | quotes: "Multiple regression analyses revealed that group differences in free recall were statistically mediated by deficits in organizational strategies in the BDD cohort." (Mechanism of the memory deficit.)
- [P-36E3F06EAF] (2020) A network perspective on body dysmorphic disorder and major depressive disorder | disc=clinical_psychology | tier=active_debate | n=148 | bps=(0.10/0.75/0.15) | findings: Models BDD as a system of interacting symptoms. In 148 patients, interference from appearance-related compulsions, feelings of worthlessness and loss of pleasure were the most central symptoms.; The networks are cross-sectional, and the authors warn that precision may be limited by a small sample relative to the number of parameters. | quotes: "conceptualizes mental disorders as systems of symptoms that cause and exacerbate one another" (Definition of the network perspective.) | "Replication studies in larger samples of BDD patients are needed." (Stated limitation.)
- [P-D59E689D0B] (2023) Effectiveness of Internet-based cognitive-behavioural therapy for obsessive-compulsive disorder (OCD-NET) and body dysmo | disc=public_health | tier=mainstream_consensus | n=597 | bps=(0.05/0.75/0.20) | findings: Among 163 participants who started BDD-NET in routine care, symptoms fell from pre- to post-treatment (mean reduction = -11.37, 95% CI -12.9 to -9.87); 69% were classified as responders and 48% were in full or partial remission.; Seventy-eight percent of BDD-NET participants completed treatment. The most reported negative effects were transient unpleasant feelings (52%) and anxiety (50%), across the treatments.; The evaluation is a pre-post comparison without a control group, so change cannot be attributed to treatment alone. | quotes: "Our results indicate that OCD-NET and BDD-NET are suitable treatments for implementation in a Swedish public health service." (Implementation conclusion.)
- [P-C70FB80C17] (2006) Childhood abuse and neglect in body dysmorphic disorder | disc=developmental_psychology | tier=mainstream_consensus | n=75 | bps=(0.10/0.45/0.45) | findings: Of 75 subjects with BDD, 78.7% reported childhood maltreatment, most often emotional neglect (68.0%) and emotional abuse (56.0%); 28.0% reported sexual abuse.; Only sexual abuse severity was associated with current BDD severity (r=.23, p=.047), and it did not predict severity in a regression with age and treatment status.; A history of attempted suicide was related to emotional, physical and sexual abuse. | quotes: "severity of sexual abuse did not predict current BDD severity in a simultaneous multiple regression analysis with age and current treatment status." (Limits the severity association.) | "Certain types of abuse and neglect appear modestly associated with BDD symptom severity and with gender, suicidality, and certain disorders." (Authors' cautious conclusion.)
- [P-4773A8588D] (2004) Advances in a cognitive behavioural model of body dysmorphic disorder | disc=cognitive_psychology | tier=mainstream_consensus | n=N/A | bps=(0.10/0.75/0.15) | findings: Cognitive behavioural model places excessive self-focused attention on a distorted body image at the core of BDD, with negative appraisal leading to rumination, mood change and safety behaviours.; The model is meant to explain symptom maintenance, assist engagement in therapy and guide the choice of strategies. | quotes: "At the core of BDD is an excessive self-focussed attention on a distorted body image, the negative appraisal of such images leading to rumination, changes in mood and the use of sa" (Core of the cognitive behavioural model.)
- [P-7B78A97D78] (2022) Adverse childhood experiences and body dysmorphic symptoms: A meta-analysis | disc=developmental_psychology | tier=mainstream_consensus | n=9167 | bps=(0.05/0.50/0.45) | findings: In 27 articles (9167 participants), adverse childhood experiences overall were associated with BDD symptomatology (r = 0.289, 95% CI .240 to .337).; The largest association was for teasing (r = 0.423, 95% CI .360 to .482), compared with bullying (r = 0.282) and abuse (r = 0.223).; Type of adverse experience, type of sample and participant gender moderated the size of the association. The outcome is symptomatology, not necessarily diagnosis. | quotes: "a moderate to large association was found for experienced teasing (r = 0.423, 95% CI [.360,.482])" (Teasing had the largest association.)
- [P-4D1280F87F] (2020) Body Dysmorphic Disorder in Dermatology: a Systematic Review | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.30/0.40/0.30) | findings: From 45 articles, 5 relevant ones remained. The authors conclude that BDD is more frequent among dermatology patients than in the background population.; BDD did not appear to be associated with setting (cosmetic versus general dermatology), but BDD patients had lower quality of life and were more often unemployed or on sick leave.; Combined dermatological and psychiatric treatment may be necessary where there is visible skin pathology. | quotes: "BDD does not appear associated with the setting, i.e. cosmetic vs general dermatology, but BDD patients have a lower quality of life and are more commonly unemployed or on sick lea" (Setting and functional impact.)
- [P-33072337D2] (2001) A screening questionnaire for body dysmorphic disorder in a cosmetic dermatologic surgery practice | disc=psychiatry | tier=mainstream_consensus | n=46 | bps=(0.15/0.55/0.30) | findings: A brief self-report questionnaire had 100% sensitivity and 93% specificity for BDD in 46 subjects in a cosmetic dermatology setting, against a clinician-administered interview. The sample is small.; The authors regard recognition as essential to avoid unnecessary and generally unsatisfying surgical outcomes. | quotes: "The self-report questionnaire had a sensitivity of 100% and a specificity of 93%." (Screening accuracy.)
- [P-D14D0F15CB] (2003) The Phenomenology of Shame, Guilt and the Body in Body Dysmorphic Disorder and Depression | disc=phenomenology | tier=active_debate | n=N/A | bps=(0.05/0.60/0.35) | findings: Treats shame and guilt as emotions that incorporate the gaze and voice of the other.; Uses the polarity of lived and corporeal body to understand both BDD and melancholic depression. | quotes: "The polarity of lived and corporeal body is used to understand BDD and melancholic depression." (Central phenomenological argument. Scout-written summary, not the authors' own words.)
- [P-51090EDDBF] (2022) A phenomenological exploration of self-identified origins and experiences of body dysmorphic disorder | disc=phenomenology | tier=active_debate | n=N/A | bps=(0.05/0.45/0.50) | findings: Interpretative Phenomenological Analysis of written and verbal accounts produced four themes: bullying and external critique of appearance; rejection, shame and not being enough; solidification of concerns; and learning about triggers.; The authors argue that BDD origins have often been unhelpfully conflated with social media use and idealised body imagery, and that this neglects the complexity of onset.; Participants attributed onset to adverse experiences including childhood bullying, appearance-focused criticism, rejection, and emotional and physical abuse. These are self-identified origins, not tested causes. | quotes: "Participants attributed their BDD onset to adverse experiences such as childhood bullying, receiving appearance-focused criticism, rejection and being subjected to emotional and ph" (Self-identified origins of BDD.) | "Such generalisations fail to acknowledge the complexity of BDD development and onset" (Critique of social-media explanations.)
- [P-29E5E2FBD4] (2020) An exploration of the experience of living with Body Dysmorphic Disorder (BDD) using multimodal hermeneutic phenomenolog | disc=lived_experience | tier=active_debate | n=N/A | bps=(0.05/0.55/0.40) | findings: Uses hermeneutic phenomenology, autoethnography and visual data to explore the experience of BDD and its relation to the lifeworld. The text supplied reports no specific findings.; Unpublished thesis that partly overlaps with the 2022 article, so the two should not be counted as independent evidence. | quotes: "Uses hermeneutic phenomenology, autoethnography and visual data to explore the experience of BDD and the relation between BDD and the lifeworld." (Method and aim of the thesis. Scout-written summary, not the authors' own words.)
- [P-0D7232AE93] (1891) Sulla dismorfofobia e sulla tafefobia, due forme non per anco descritte di pazzia con idee fisse | disc=history_of_psychiatry | abstract: Citation seen only for the original (6:110-9). Secondary sources describe it as proposing dysmorphophobia and taphephobia as new varieties of insanity with fixed ideas, essentially phobic in character.
- [P-2EDBE8E19C] (2020) More than just filler: an empirically informed ethical analysis of non-surgical cosmetic procedures in body dysmorphic d | disc=bioethics_law | tier=active_debate | n=N/A | bps=(0.10/0.50/0.40) | findings: Concludes that non-surgical cosmetic procedures are generally not in the best interests of people with BDD.; Warns against value judgements entering the assessment of decision-making capacity. | quotes: "Concludes that non-surgical cosmetic procedures are generally not in the best interests of people with BDD, and warns against value judgements entering capacity assessment." (Ethical conclusion on best interests and capacity. Scout-written summary, not the authors')
- [P-4FCB955606] (2022) Ethical Challenges Regarding Cosmetic Surgery in Patients with Body Dysmorphic Disorder | disc=bioethics_law | tier=mainstream_consensus | n=N/A | bps=(0.15/0.45/0.40) | findings: Argues that the likely post-operative dissatisfaction associated with BDD weighs ethically against performing cosmetic procedures.; The review is described as unsystematised, so its coverage of the literature may be selective. | quotes: "Argues that the likely post-operative dissatisfaction associated with BDD weighs ethically against performing cosmetic procedures." (Ethical position on cosmetic surgery. Scout-written summary, not the authors' own words.)
- [P-1F4564AD01] (2007) Forensic Aspects of Body Dysmorphic Disorder in the Context of Informed Consent | disc=bioethics_law | tier=active_debate | n=N/A | bps=(0.10/0.45/0.45) | findings: Proposes adding brief BDD screening questions to informed consent for cosmetic, dermatological and bariatric procedures, with prompt mental health referral.; This is a conference abstract, not a full paper, and the text supplied reports no test of the proposal. | quotes: "Proposes adding brief BDD screening questions to informed consent for cosmetic, dermatological and bariatric procedures, with prompt mental health referral." (Forensic proposal on consent. Scout-written summary, not the authors' own words.)
- [P-9E7A405D86] (2012) Evidence for a genetic overlap between body dysmorphic concerns and obsessive–compulsive symptoms in an adult female com | disc=genetics | tier=mainstream_consensus | n=2148 | bps=(0.75/0.15/0.10) | findings: In 1,074 pairs of female twins, covariation between body dysmorphic and obsessive-compulsive traits was largely explained by shared genetic influences.; The result supports a link between BDD and OCD at the level of traits. It comes from women only and does not concern clinical diagnoses. | quotes: "covariation between body dysmorphic and obsessive-compulsive traits was largely explained by shared genetic influences." (Genetic overlap of BDD and OCD traits. Scout-written summary, not the authors' own words.)
- [P-C03589E2DC] (2013) Body Dysmorphic Disorder: Neurobiological Features and an Updated Model | disc=neuroscience | tier=active_debate | n=N/A | bps=(0.75/0.20/0.05) | findings: Synthesises neuropsychological, genetic, neurochemical, psychophysical and imaging studies into an updated neurobiological model of BDD.; The authors describe the model as still preliminary. | quotes: "Synthesises neuropsychological, genetic, neurochemical, psychophysical and imaging studies into an updated model that the authors describe as still preliminary." (Scope and status of the model. Scout-written summary, not the authors' own words.)

## Executive Hub Draft To Audit
### Overview
Body Dysmorphic Disorder (BDD), a preoccupation with perceived flaws in appearance, lies between obsessive-compulsive research, cosmetic medicine and studies of shame. This review surveyed 289 papers and deep-extracted 44. The corpus-derived Validity Index is 79.9 and the corpus-derived Controversy Index is 92.5; both describe this literature and are not measures of biological truth. BDD affects an estimated 1.9% of adults in the community and 20.1% of people seeking rhinoplasty, yet is poorly identified [P-FD47107D72]. Its severity can be measured reliably with a dedicated clinician-rated scale [P-E28ADD8313].

Where the disorder belongs is less certain. In 1,074 pairs of female twins, body dysmorphic and obsessive-compulsive traits overlapped largely through shared genetic influences [P-9E7A405D86]. Direct comparison is more cautious: people with BDD had poorer insight than those with OCD and were more likely to have had suicidal ideation and major depression [P-4A0AEEBCD6]. Phenomenological work offers another starting point, describing shame and guilt as emotions that incorporate the gaze and voice of others [P-D14D0F15CB].

Across the 44 deep-extracted papers, framing averages 23.7% biological, 49.1% psychological and 27.2% social. The 17 biological-approach papers average 45.3% biological, while the 7 social-approach papers average 45.0% social. Interdisciplinary Cohesion is 75.4, but cohesion between the four broad approaches is lower at 49.6. Early experience links several fields. A meta-analysis of 27 articles associated adverse childhood experiences with body dysmorphic symptoms, most strongly for teasing (r = 0.423, 95% CI .360 to .482) [P-7B78A97D78].

Social media is the most visible point of dispute. A Saudi survey found BDD more frequent among heavy users of Instagram and Snapchat [P-946ED4B2D7], but its cross-sectional design cannot show cause. Researchers working from first-person accounts argue that such explanations neglect the complexity of onset, which participants traced to bullying, criticism, rejection and abuse [P-51090EDDBF].

Cognitive-behavioural therapy (CBT) outperformed waitlist or credible psychological placebo when seven trials were pooled [P-E68E110660], although a later meta-analysis found insufficient evidence that it is the best psychological treatment [P-2672E99775]. Cosmetic treatment rarely helps: in one retrospective study, overall BDD severity improved with only 2.3% of procedures [P-FB7890ED49]. Of the 263 papers with known geography, 90.9% come from WEIRD institutions, and no sociology or critical psychiatry paper was found.

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): The corpus-derived Validity Index is 79.9. A national US telephone survey put point prevalence at 2.4% (49/2,048), though it used lay interviewers and had a 56.3% response rate [P-175B485DEA]. The BDD-YBOCS showed good interrater and test-retest reliability in 125 people with BDD [P-E28ADD8313]. In 200 individuals the disorder usually began in adolescence and was marked by poor insight and high comorbidity [P-D0ADD5FF07]. ['P-175B485DEA', 'P-E28ADD8313', 'P-D0ADD5FF07']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): The corpus-derived Controversy Index is 92.5. One dispute is whether BDD is part of an obsessive-compulsive spectrum or even a type of OCD [P-4A0AEEBCD6]. Another is whether social media explains onset, a claim that first-person research calls an unhelpful conflation [P-51090EDDBF]. Ethicists add a third, concluding that non-surgical cosmetic procedures are generally not in the best interests of people with BDD while warning against value judgements in assessing capacity [P-2EDBE8E19C]. ['P-4A0AEEBCD6', 'P-51090EDDBF', 'P-2EDBE8E19C']
- **biopsychosocial_balance** (Biopsychosocial Balance): The 44 deep-extracted papers average 23.7% biological, 49.1% psychological and 27.2% social framing, which describes the literature selected, not the causes of BDD. Twin research estimated heritability of body dysmorphic concerns at 49% (95% CI 38-54%) at age 15 and 37% (95% CI 29-42) at ages 20-28 [P-46A96B1465]. Adversity is also common: 78.7% of 75 people with BDD reported childhood maltreatment, although there was no comparison group in the evidence supplied [P-C70FB80C17]. ['P-46A96B1465', 'P-C70FB80C17']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): Enrico Morselli proposed dysmorphophobia in 1891 as a form of insanity with fixed ideas; the original is known here only through secondary sources [P-0D7232AE93]. A study of 178 historical cases found those reported before DSM III more heterogeneous than later ones [P-DF90E690BA]. By 1993 a series of 30 patients described a secretive, chronic and impairing disorder possibly related to OCD or mood disorder [P-95A4594B89]. ['P-0D7232AE93', 'P-DF90E690BA', 'P-95A4594B89']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): Interdisciplinary Cohesion is 75.4, but cohesion between the four broad approaches is 49.6. Cosmetic medicine is the key meeting point, with an estimated BDD prevalence of 18.6% across 65 studies of plastic surgery patients [P-9A2D6CEEF4]. BDD was also associated with suicidality (OR=3.63, 95% CI=2.62 to 4.63), but the authors urge caution because studies were few and of low methodological quality [P-0D29440E86]. ['P-9A2D6CEEF4', 'P-0D29440E86']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 22 were coded mainstream consensus, 19 active debate, 2 heterodox minority and 1 historical; none was coded fringe. The heterodox papers are preliminary: a metabolite study compared eight patients with eight controls [P-011986DB0D], and a review of psychedelic treatment included five studies, none listed as a randomised trial [P-050501B5E7]. Neither supports clinical use at present. ['P-011986DB0D', 'P-050501B5E7']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): Family evidence places BDD within a familial OCD spectrum [P-226CCC010D], but clinical comparison finds poorer insight and more frequent delusional belief in BDD than in OCD [P-4A0AEEBCD6]. Muscle dysmorphia is a further boundary problem, since one review argues that it fits better with eating disorders [P-235AFC0FBC]. Low self-esteem was related to severity beyond depressive symptoms, though controlling for depression reduced the association [P-4E65D3569E]. ['P-226CCC010D', 'P-4A0AEEBCD6', 'P-235AFC0FBC', 'P-4E65D3569E']
- **evidence_quality_replication** (Evidence Quality & Replication Health): Only 4 of the 44 deep-extracted papers were read in full text; 29 report a usable sample size (median 200). Measurement strongly affects prevalence: a questionnaire survey of Saudi adults gave 24.4% [P-946ED4B2D7], against a weighted community estimate of 1.9% [P-FD47107D72]. Biological studies are small, such as an EEG comparison of 18 patients and 18 controls [P-6955FCD60D], and a leading neurobiological model is described by its authors as preliminary [P-C03589E2DC]. ['P-946ED4B2D7', 'P-FD47107D72', 'P-6955FCD60D', 'P-C03589E2DC']
- **treatment_landscape** (Treatment & Intervention Landscape): International consensus supports psychoeducation, CBT adapted to BDD, and SSRIs, sometimes at high doses, but large-scale trials of added medications are lacking [P-8FAF8DE16A]. In seven trials with 299 participants, CBT reduced symptoms (delta=-1.22, 95% CI=-1.66 to -0.79) [P-E68E110660]. Internet-based CBT was followed by lower symptoms in routine Swedish care, without a control group [P-D59E689D0B]. Cosmetic procedures seldom improved overall severity [P-FB7890ED49]. ['P-8FAF8DE16A', 'P-E68E110660', 'P-D59E689D0B', 'P-FB7890ED49']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): Of the 263 papers with known geography, 90.9% are from WEIRD institutions. American students reported more body image concern than German students, but the prevalence of probable BDD did not show the same contrast [P-72D80F1D93], so concern and disorder should not be equated. In a comparison of 49 women and 27 men with BDD, skin was the most common concern in both, while men focused more on muscularity [P-6AD7A97BB2]. ['P-72D80F1D93', 'P-6AD7A97BB2']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): First-person research is stronger here than for many diagnoses. Ten participants described mirrors as controlling, imprisoning and disempowering [P-7336774FBC], and 12 others spoke of being consumed by the disorder, of a flawed self and of intolerable uncertainty about appearance [P-7E1CF870A1]. Young people saw both harm and some benefit in family accommodation of their symptoms [P-12F97BC6F9]. These samples are small. ['P-7336774FBC', 'P-7E1CF870A1', 'P-12F97BC6F9']

### Discipline Perspectives
- **psychiatry**: Psychiatry presents BDD as a chronic, impairing and often hidden disorder that usually begins in adolescence [P-D0ADD5FF07]. It debates how closely BDD is related to OCD [P-4A0AEEBCD6]. (138 surveyed; 9 deep-extracted: 26.7% bio, 47.8% psycho, 25.5% social.) | Methods: Clinical case series, structured interviews and severity scales. | Blind spots: Focus on insight and symptoms can hide the bullying and criticism that people describe. Several of the extracted papers share a lead author, and samples often come from people already in contact with services or studies.
- **neuroscience**: Neuroscience looks for differences in attention and visual processing. One EEG study found reduced alpha power in BDD while participants viewed optical illusions, suggesting impaired allocation of attention [P-6955FCD60D]. (10 surveyed; 2 deep-extracted: 72.5% bio, 22.5% psycho, 5.0% social.) | Methods: EEG and synthesis of imaging, neurochemical and neuropsychological studies. | Blind spots: Small case-control samples cannot show whether differences cause BDD or result from it. The integrated model remains preliminary [P-C03589E2DC], and cultural standards of beauty do not appear in it.
- **genetics**: Genetics finds body dysmorphic concerns moderately heritable in twins [P-46A96B1465]. It links BDD traits to obsessive-compulsive traits through shared genetic influence [P-9E7A405D86]. (7 surveyed; 4 deep-extracted: 71.3% bio, 16.3% psycho, 12.4% social.) | Methods: Twin modelling and family studies. | Blind spots: Trait-level results may not apply to diagnosed BDD, and one key twin sample included only women [P-9E7A405D86]. The family study does not separate genes from shared environment [P-226CCC010D].
- **psychopharmacology**: Psychopharmacology centres on SSRIs, which may need high doses and long periods to reach full benefit [P-8FAF8DE16A]. Interest in psychedelics is at an exploratory stage [P-050501B5E7]. (11 surveyed; 2 deep-extracted: 50.0% bio, 40.0% psycho, 10.0% social.) | Methods: Expert consensus, treatment synthesis and early exploratory studies. | Blind spots: The consensus itself notes the lack of large-scale trials of adjunctive drugs. A partial response to medication does not explain what the distress is about.
- **clinical_psychology**: Clinical psychology treats BDD as maintained by shame, compulsions and self-evaluation, and sees CBT as efficacious with substantial room for improvement [P-E68E110660]. Body shame was more closely tied to BDD symptoms, and general shame to wider outcomes [P-DEB81E74CB]. (51 surveyed; 7 deep-extracted: 8.6% bio, 74.3% psycho, 17.1% social.) | Methods: Randomised trials, meta-analysis, online surveys and symptom network models. | Blind spots: Therapy aimed at individual beliefs may leave appearance-based discrimination unexamined. Trials comparing CBT with medication are lacking [P-E68E110660], and network findings need replication [P-36E3F06EAF].
- **cognitive_psychology**: Cognitive psychology places excessive self-focused attention on a distorted body image at the core of BDD [P-4773A8588D]. Memory differences appear linked to weaker organisational strategies [P-9DE4946E1A]. (4 surveyed; 2 deep-extracted: 25.0% bio, 65.0% psycho, 10.0% social.) | Methods: Theoretical modelling and neuropsychological testing. | Blind spots: The memory study compared only 17 patients with 17 healthy controls and no OCD group, so specificity is unknown [P-9DE4946E1A]. The models say little about where harsh standards come from.
- **developmental_psychology**: Developmental psychology traces symptoms to early adversity, with teasing showing the largest association [P-7B78A97D78]. It also studies how families adapt to a young person's BDD [P-12F97BC6F9]. (3 surveyed; 3 deep-extracted: 6.7% bio, 48.3% psycho, 45.0% social.) | Methods: Meta-analysis of childhood experience, retrospective reports and family interviews. | Blind spots: Adult recall and cross-sectional associations cannot establish cause. In one sample, sexual abuse severity did not predict BDD severity once other factors were included [P-C70FB80C17].
- **epidemiology**: Epidemiology shows that prevalence depends on setting, from 1.9% of community adults to 13.2% in general cosmetic surgery [P-FD47107D72]. Prevalence among plastic surgery patients also varied by country and specialty [P-9A2D6CEEF4]. (43 surveyed; 3 deep-extracted: 16.7% bio, 40.0% psycho, 43.3% social.) | Methods: Population surveys, weighted prevalence reviews and meta-analysis. | Blind spots: Counts depend on questionnaires and lay interviews that may not match clinical diagnosis. High rates in cosmetic clinics reflect who seeks treatment, not the general population.
- **public_health**: Public health examines wide exposures and access to care. It reports an association between heavy Instagram and Snapchat use and BDD [P-946ED4B2D7], and tests internet therapy in routine services [P-D59E689D0B]. (3 surveyed; 2 deep-extracted: 5.0% bio, 52.5% psycho, 42.5% social.) | Methods: Online surveys and uncontrolled service evaluation. | Blind spots: Cross-sectional surveys invite causal claims that they cannot support. Emphasis on screen time may distract from bullying and abuse.
- **history_of_psychiatry**: History describes dysmorphophobia as a convergence of Morselli's term, late 19th-century concepts and later clinical usage [P-DF90E690BA]. On this view, the category's stability depends partly on social conditions. (2 surveyed; 1 deep-extracted: 15.0% bio, 35.0% psycho, 50.0% social.) | Methods: Conceptual history and quantitative analysis of published cases. | Blind spots: Published historical cases are selected and reported by different standards, which may explain part of the change across eras. Only one paper was deep-extracted.
- **phenomenology**: Phenomenology starts from the lived body and how it feels to be seen. It uses the contrast between lived and corporeal body to understand both BDD and melancholic depression [P-D14D0F15CB]. (4 surveyed; 2 deep-extracted: 5.0% bio, 52.5% psycho, 42.5% social.) | Methods: Philosophical analysis and interpretative study of personal accounts. | Blind spots: Rich description cannot establish frequency or cause. Accounts of origin are given in retrospect by people who identified the causes themselves [P-51090EDDBF].
- **bioethics_law**: Bioethics asks whether cosmetic treatment can be justified when dissatisfaction is likely [P-4FCB955606]. Forensic authors propose brief BDD screening as part of informed consent [P-1F4564AD01]. (3 surveyed; 3 deep-extracted: 11.7% bio, 46.7% psycho, 41.6% social.) | Methods: Ethical analysis, unsystematised review and a conference proposal. | Blind spots: A protective stance may slide into paternalism if BDD is assumed to remove capacity. The screening proposal has not been tested in the evidence supplied. No sociology or critical psychiatry paper was available to question beauty norms or the cosmetic industry.

### Theory Comparisons
- **Cognitive behavioural model** [mainstream_consensus]: Excessive self-focused attention on a distorted body image, followed by negative appraisal and rumination, maintains BDD [P-4773A8588D]. | Evidence: Trials show that CBT reduces symptoms [P-E68E110660], which is consistent with the model without proving its mechanism. Its superiority over other psychological treatments is not established [P-2672E99775]. | Mainstream: CBT customised to BDD is recommended by international consensus [P-8FAF8DE16A].
- **Obsessive-compulsive spectrum model** [mainstream_consensus]: BDD belongs to a family of conditions related to OCD, with shared familial and genetic influences [P-226CCC010D]. | Evidence: Supported by a blinded family study and by twin evidence at the level of traits [P-9E7A405D86]. Differences in insight, suicidal ideation and depression show that the two are not interchangeable [P-4A0AEEBCD6]. | Mainstream: Widely used in classification and research, although the exact relationship is still described as unclear [P-4A0AEEBCD6].
- **Adversity and shame pathway** [active_debate]: Bullying, appearance-focused criticism, rejection and abuse contribute to BDD, with shame as a central experience [P-51090EDDBF]. | Evidence: Meta-analysis links adverse childhood experiences to symptoms (r = 0.289, 95% CI .240 to .337) [P-7B78A97D78], and body shame relates to BDD features [P-DEB81E74CB]. The evidence is mainly retrospective or cross-sectional. | Mainstream: Broadly compatible with cognitive accounts, but treatments still need testing for whether they reduce shame [P-DEB81E74CB].
- **Social media and beauty-ideal explanation** [active_debate]: Heavy use of image-based platforms encourages negative appraisal of one's appearance and so contributes to BDD [P-946ED4B2D7]. | Evidence: Based here on one cross-sectional online survey, in which 29% of those using the platforms 4-7 h per day and 19% of those using them under an hour screened positive [P-946ED4B2D7]. Reverse causation is possible, and a meta-regression of surgical studies found no significant relationship between publication year and prevalence [P-9A2D6CEEF4]. | Mainstream: Researchers using first-person accounts caution that this explanation oversimplifies onset [P-51090EDDBF].
- **Neurobiological processing model** [active_debate]: BDD reflects differences in brain systems identified through neuropsychological, genetic, neurochemical and imaging research [P-C03589E2DC]. | Evidence: Its authors describe the model as preliminary. Supporting studies are small, including an EEG study of 18 patients and 18 controls [P-6955FCD60D]. | Mainstream: Treated as a promising research direction and not as a basis for diagnosis; no biomarker is established in this literature.
- **Muscle dysmorphia as an eating disorder** [heterodox_minority]: Muscle dysmorphia belongs on an eating disorder spectrum and not under BDD, because of its conceptual similarity to anorexia nervosa [P-235AFC0FBC]. | Evidence: A conceptual review whose authors call for better measures of male eating disorder pathology. It questions one subtype, not BDD as a whole. | Mainstream: Current classification continues to treat it as a type of BDD, and gender studies of BDD report muscularity concerns in men [P-6AD7A97BB2].
