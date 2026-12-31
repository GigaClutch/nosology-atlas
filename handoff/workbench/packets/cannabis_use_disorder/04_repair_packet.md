# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`cannabis_use_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/cannabis_use_disorder/04_hub_revised.json`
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
  "model_used": "claude-opus-5-6",
  "claim_spot_checks": [
    {
      "module_id": "validity_state_of_research",
      "claim": "CUD tracks exposure: risk rises log-linearly with frequency of use [P-12522E3FC0], and greater daily THC quantity predicted more criteria and higher odds of mild, moderate and severe disorder [P-5B60D10DD5].",
      "cited_paper_id": "P-12522E3FC0",
      "verdict": "supported",
      "note": "Both dose-response findings match. The takeaway leaves out that the frequency result rests on six cohorts from two source studies, though the overview says so."
    },
    {
      "module_id": "interdisciplinary_interfaces",
      "claim": "CUD overlaps with mood and psychotic disorders at several levels: it is genetically correlated with ADHD, major depression and schizophrenia [P-88DD1D1E2C], and cannabis use was present in 24% (95% CI 18-29) of patients with bipolar disorder [P-527384B8C2].",
      "cited_paper_id": "P-527384B8C2",
      "verdict": "overstated",
      "note": "The numbers match, but the 24% is for cannabis use, not cannabis use disorder. It is offered as one of the levels at which the disorder overlaps with mood disorder, although the hub elsewhere stresses that use and disorder differ."
    },
    {
      "module_id": "mainstream_vs_fringe",
      "claim": "Many people use cannabis to relieve anxiety, poor sleep, pain or low mood, so apparent disorder may partly express an unmet need [P-8A33284439].",
      "cited_paper_id": "P-8A33284439",
      "verdict": "overstated",
      "note": "The motives match (76% of 290). The inference about apparent disorder is not in the digest, and the same study found that lower CUDIT-R scores went with higher rates of self-medication. The draft omits this result, which complicates the theory it is cited for."
    },
    {
      "module_id": "controversy_fault_lines",
      "claim": "adolescent findings are mixed, with ten studies reporting no change in use, six a decrease and seven an increase after recreational laws [P-4AC52FFBBF]",
      "cited_paper_id": "P-4AC52FFBBF",
      "verdict": "partially_supported",
      "note": "The counts match but concern use only. The review also reports on the disorder itself: both adolescent studies that measured it found an increase and the one young adult study found no change. Most young adult studies of use showed an increase. All of this is left out."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "an 82-participant phase 2a trial of cannabidiol 400 mg found 0.48 more abstinent days per week (0.15 to 0.82) [P-4C56F6B397], which needs replication",
      "cited_paper_id": "P-4C56F6B397",
      "verdict": "partially_supported",
      "note": "The 400 mg result matches. The draft does not say that the 82 participants were spread across doses, that 200 mg was dropped as inefficacious, or that the 800 mg interval included no effect (0.27, -0.09 to 0.64)."
    },
    {
      "module_id": "historical_trajectory",
      "claim": "A later study found that time since last use was related to every listed DSM-5 withdrawal symptom except appetite loss [P-FF6C04CFF2].",
      "cited_paper_id": "P-FF6C04CFF2",
      "verdict": "supported",
      "note": "Matches the digest, and the sequence 1996, 2005, 2011, 2013 is in the right order. The sample was people using several substances, which the draft should mention."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "Absolute racial and ethnic gaps in justice-system treatment referral fell between 2007 and 2019, but relative gaps grew in states that legalised [P-1CEE18D66D].",
      "cited_paper_id": "P-1CEE18D66D",
      "verdict": "supported",
      "note": "Matches the digest, including the absolute and relative distinction. The digest text is a scout-written summary, so the size of the gaps cannot be checked."
    },
    {
      "module_id": "evidence_quality_replication",
      "claim": "Pooled withdrawal prevalence was very heterogeneous (I2 = 99.2%), from 17% in population-based to 87% in inpatient samples [P-DE853C4F52].",
      "cited_paper_id": "P-DE853C4F52",
      "verdict": "supported",
      "note": "All three figures match, and the draft uses the spread properly as a warning about the pooled 47%."
    }
  ],
  "disciplinary_balance_score": 85,
  "disciplinary_balance_note": "Law, critical psychiatry, sociology, anthropology and lived experience all receive specific, limited claims, and thin coverage is stated discipline by discipline. The draft calls missing developmental work a serious gap for youth, yet leaves out youth findings that the packet does contain, and it reports legalisation effects on use but not on the disorder.",
  "fringe_fairness_score": 86,
  "fringe_fairness_note": "The net-widening critique is stated fairly, matched with the mainstream concern about under-recognition, and marked as mostly US evidence. The self-medication account is treated more generously than its source allows because a complicating result from the same study is omitted.",
  "tier_consistency_score": 84,
  "tier_consistency_note": "The indices, cohesion figures, WEIRD share and biopsychosocial splits I checked match the analytics, and n = 44 is stated. The main inconsistency is between a hub that separates cannabis use from the disorder in nosology and genetics and then uses figures on use as evidence about the disorder in two takeaways.",
  "flagged_caveats": [
    "Overstated claim, interdisciplinary_interfaces. Replace 'CUD overlaps with mood and psychotic disorders at several levels: it is genetically correlated with ADHD, major depression and schizophrenia [P-88DD1D1E2C], and cannabis use was present in 24% (95% CI 18-29) of patients with bipolar disorder [P-527384B8C2].' with 'CUD is genetically correlated with ADHD, major depression and schizophrenia [P-88DD1D1E2C]. Cannabis use, which is not the same as CUD, was present in 24% (95% CI 18-29) of patients with bipolar disorder [P-527384B8C2].'",
    "Overstated claim, self-medication theory (core claim). Replace 'Many people use cannabis to relieve anxiety, poor sleep, pain or low mood, so apparent disorder may partly express an unmet need [P-8A33284439].' with 'Many people say they use cannabis to relieve anxiety, poor sleep, pain or low mood [P-8A33284439]; on this account, some apparent disorder may express an unmet need.' and add to the evidence: 'In the same study, lower CUDIT-R scores were associated with higher rates of self-medication [P-8A33284439].'",
    "Partially supported claim, controversy_fault_lines. After 'six a decrease and seven an increase after recreational laws [P-4AC52FFBBF].' add 'Few studies measured the disorder itself: both adolescent studies that did found an increase, the one young adult study found no change, and most studies had risk of bias [P-4AC52FFBBF].'",
    "Partially supported claim, treatment_landscape. Replace 'an 82-participant phase 2a trial of cannabidiol 400 mg found 0.48 more abstinent days per week (0.15 to 0.82) [P-4C56F6B397], which needs replication.' with 'an 82-participant phase 2a trial found 0.48 more abstinent days per week with cannabidiol 400 mg (0.15 to 0.82), while the 800 mg estimate included no effect (0.27, -0.09 to 0.64) and 200 mg was dropped as inefficacious [P-4C56F6B397]; replication is needed.'",
    "Overview wording. Replace 'Cannabis use disorder (CUD) is a graded condition with good evidence that it exists and unresolved disagreement about its edges.' with 'Cannabis use disorder (CUD) is a graded diagnosis with consistent dose-response evidence and unresolved disagreement about its edges.' The original is uncited and sits badly with the later statement that the indices are not truth scores.",
    "Null trial hidden: the 72-participant rTMS trial did not change craving, its primary outcome [P-5218193927], but the hub cites it only as an example of a method. State the null result in treatment_landscape or the neuroscience perspective.",
    "Evidence quality in treatment_landscape: psychosocial treatment is said to have the best support without noting that the Cochrane abstinence result (RR 2.55, 95% CI 1.34-4.83) was rated low quality [P-B0AFCD5880] and that brief-intervention evidence was low to very low quality [P-337ED422E8].",
    "Youth: the packet reports that dependence risk rose to 33% (22-44%) among young people using weekly or daily [P-4DE89C2B69]. This belongs in the hub, which calls youth coverage a serious gap.",
    "Screening accuracy [P-C60A55FACE] shows that a short questionnaire agrees with the diagnosis. It is not evidence that the diagnosis itself is valid, so it should be moved or qualified in validity_state_of_research."
  ],
  "limitations": [
    "Same-model audit: the packet names claude-opus-5-6 as drafter of this hub, and the auditor is also a Claude model. The queue lists Gemini as author, but the cross-model independence the workflow intends was not achieved.",
    "Claims were checked against the digest only, not the original papers. Just 2 of the 44 deep extractions used full text.",
    "Most legal, critical and lived-experience evidence rests on scout-written summaries or an abstract, not the authors' own words [P-1CEE18D66D] [P-3BED0F860C] [P-652492FA3F] [P-1337A55656] [P-FF6FC9C536].",
    "98.0% of the 254 papers with known geography are from WEIRD settings and 158 are from the United States, so findings on law, race and treatment access may not transfer.",
    "Older studies use DSM-IV dependence or abuse and newer ones DSM-5 cannabis use disorder. The figures are not interchangeable, and the hub does not always say which applies."
  ]
}
```

---

## Prior Executive Hub Draft (`02_hub_draft.json`)
```json
{
  "model_used": "claude-opus-5-6",
  "revision_count": 0,
  "overview_md": "Cannabis use disorder (CUD) is a graded condition with good evidence that it exists and unresolved disagreement about its edges. Among people who use cannabis, one meta-analysis found that 22% (18-26%) had CUD [P-4DE89C2B69], while a major review put the figure at about 10% of users worldwide [P-FE68C82F57]. Even among 4134 daily consumers, 65% met criteria, so about a third did not [P-5B60D10DD5]. This hub surveys 273 papers, of which 44 were deep-extracted. The corpus-derived Validity Index is 76.4 and the Controversy Index 73.4. They describe this literature and are not truth scores.\n\nSupport for validity comes from several directions. Risk rises with frequency of use in a log-linear pattern, though that finding rests on six cohort studies from two main sources [P-12522E3FC0]. Withdrawal affected a pooled 47% (95% CI 41%-52%) of regular or dependent users, with very high heterogeneity [P-DE853C4F52]. A genome-wide meta-analysis found that liability to cannabis use and to CUD are correlated but partly distinct [P-88DD1D1E2C]. Against this, tobacco co-use can confound the diagnosis, because withdrawal from one substance may be counted as dependence on the other [P-652492FA3F].\n\nAcross the 44 deep-extracted papers, framing averages 45.0% biological, 27.7% psychological and 27.3% social. The 17 biological-approach papers average 64.7% biological content, and the 6 philosophical-approach papers average 46.3% social content. These literatures rarely meet: approach-level citation cohesion is only 26.9, against 63.7 between disciplines. The evidence is also narrow in origin, since 98.0% of the 254 papers with known geography are WEIRD. No phenomenology or developmental psychology paper was surveyed, which is a serious gap for a condition so often discussed in relation to youth.\n\nTreatment shows the limits of the mainstream model. Psychosocial interventions reduced days of use against inactive control (MD 5.67, 95% CI 3.08-8.26) [P-B0AFCD5880], yet enduring abstinence is not a common outcome and no medication is approved [P-FE68C82F57]. Critics press a different point: who gets the label, and why. Policy authors argue that courts often mandate treatment for people who do not meet criteria [P-3BED0F860C], and one study suggests that referral widened the diagnostic net most markedly for Black people [P-FF6FC9C536]. Many hazardous users, meanwhile, describe their use as a way to manage anxiety, sleep or pain [P-8A33284439]. These accounts do not cancel the clinical evidence of harm, but they show that a diagnosis can be valid on average and still be misapplied.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "CUD tracks exposure: risk rises log-linearly with frequency of use [P-12522E3FC0], and greater daily THC quantity predicted more criteria and higher odds of mild, moderate and severe disorder [P-5B60D10DD5]. Brief screens perform well, with the CUDIT-R reaching 91% sensitivity and 90% specificity in 144 patients with concurrent depression and substance misuse [P-C60A55FACE]. The Validity Index of 76.4 is a corpus-derived indicator, not a measure of biological truth.",
      "citations": [
        "P-12522E3FC0",
        "P-5B60D10DD5",
        "P-C60A55FACE"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "Legalisation is the sharpest dispute: adolescent findings are mixed, with ten studies reporting no change in use, six a decrease and seven an increase after recreational laws [P-4AC52FFBBF]. A second dispute is whether brain differences reflect harm from cannabis or prior liability, since a sibling-pair analysis found support for both [P-070D189844]. The corpus-derived Controversy Index is 73.4.",
      "citations": [
        "P-4AC52FFBBF",
        "P-070D189844"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "Over the 44 deep-extracted papers, framing averages 45.0% biological, 27.7% psychological and 27.3% social, which describes emphasis and not causal shares. A multi-ancestry study of 1,054,365 people found genome-wide significant loci [P-00AFE4BA7C], while a review of cannabis laws suggests that less regulated supply may increase adult disorder [P-E523743B66]. Genetic liability and market conditions are therefore both in evidence, but few papers here study them together.",
      "citations": [
        "P-00AFE4BA7C",
        "P-E523743B66"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "Withdrawal shows how the category changed: in 1996 it was reported by almost 16% of more frequent users [P-CA030FC465], it went unrecognised in DSM-IV-TR [P-9F04F3E7CD], and a 2011 article argued for including it in DSM-5 [P-680104344E]. A later study found that time since last use was related to every listed DSM-5 withdrawal symptom except appetite loss [P-FF6C04CFF2]. With 1 deep-extracted paper from before 2000, the corpus cannot support a claim about long-run change in framing.",
      "citations": [
        "P-CA030FC465",
        "P-9F04F3E7CD",
        "P-680104344E",
        "P-FF6C04CFF2"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "CUD overlaps with mood and psychotic disorders at several levels: it is genetically correlated with ADHD, major depression and schizophrenia [P-88DD1D1E2C], and cannabis use was present in 24% (95% CI 18-29) of patients with bipolar disorder [P-527384B8C2]. A genetic correlation is not a co-occurrence rate and does not settle causation. Approach-level citation cohesion is 26.9, so legal, social and biological accounts of the disorder seldom draw on one another.",
      "citations": [
        "P-88DD1D1E2C",
        "P-527384B8C2"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 23 were coded as active debate, 20 as mainstream consensus and 1 as historical, with none coded as fringe. Critical work mostly accepts that dependence occurs and questions measurement, as with tobacco confounding [P-652492FA3F], or application, as with court-mandated treatment of people who do not meet criteria [P-3BED0F860C]. These are arguments about boundaries and power, not denials of the disorder.",
      "citations": [
        "P-652492FA3F",
        "P-3BED0F860C"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "One label covers varied patterns: latent class analysis of 1390 college users found five classes differing in consequences and symptoms [P-18359D60E4]. Daily blunt smokers had 2.4-4.1 times greater predicted odds of dependence symptoms than people who had not smoked blunts in the past 30 days [P-F3D7D9C768]. Use and disorder also differ genetically, correlating at rg 0.50 and diverging across 12 of 22 other traits [P-88DD1D1E2C].",
      "citations": [
        "P-18359D60E4",
        "P-F3D7D9C768",
        "P-88DD1D1E2C"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "Pooled withdrawal prevalence was very heterogeneous (I2 = 99.2%), from 17% in population-based to 87% in inpatient samples [P-DE853C4F52]. Trials are hard to compare because their outcome measures vary [P-42997E6E2B], and only half of the psychosocial trials in a Cochrane review checked self-report against collateral or urine evidence [P-B0AFCD5880]. Just 2 of the 44 deep extractions used full text.",
      "citations": [
        "P-DE853C4F52",
        "P-42997E6E2B",
        "P-B0AFCD5880"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "Psychosocial treatment has the best support, and motivational interviewing improved adult abstinence at month 3 (OR 3.84, 95% CI 2.40-6.16) [P-A562C397C4]. Medication remains unproven: THC preparations did not make abstinence more likely than placebo (RR 0.98, 95% CI 0.64-1.52) [P-1C807129D4], and an 82-participant phase 2a trial of cannabidiol 400 mg found 0.48 more abstinent days per week (0.15 to 0.82) [P-4C56F6B397], which needs replication. In a separate trial dronabinol improved retention and withdrawal symptoms without improving abstinence [P-218BA30FCD].",
      "citations": [
        "P-A562C397C4",
        "P-1C807129D4",
        "P-4C56F6B397",
        "P-218BA30FCD"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "Of 254 surveyed papers with known geography, 98.0% are WEIRD and 158 come from the United States, so global claims rest on a narrow base. Absolute racial and ethnic gaps in justice-system treatment referral fell between 2007 and 2019, but relative gaps grew in states that legalised [P-1CEE18D66D]. Genome-wide significant loci also differed by ancestry, with 22 found in European samples and 2 each in African and East Asian samples [P-00AFE4BA7C]; unequal sample sizes may explain part of that gap.",
      "citations": [
        "P-1CEE18D66D",
        "P-00AFE4BA7C"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "Among 290 young adults with hazardous use, seventy-six percent said they used cannabis to reduce problems such as anxiety, sleep difficulty, pain or loneliness [P-8A33284439]. In 119 volunteers who had recovered, natural and treatment-assisted recovery were largely similar in process, and moderation was considered alongside abstinence [P-1337A55656]. The second sample was self-selected, and it is the only lived-experience paper surveyed.",
      "citations": [
        "P-8A33284439",
        "P-1337A55656"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry treats CUD as a diagnosable disorder whose risk and course are shaped by potency, comorbidity and access to treatment [P-EAAB897024]. The 85 surveyed papers include 4 deep-extracted ones, averaging 21.3% biological, 48.8% psychological and 29.9% social content.",
      "primary_methods": "Systematic reviews and meta-analyses of trials and observational studies [P-B0AFCD5880] [P-A562C397C4].",
      "blind_spots": "Treatment samples show severe cases, yet only a minority of people with the disorder seek help [P-B0AFCD5880]. Studies of diagnosed patients can also miss how legal pressure shapes who arrives in clinic.",
      "key_citations": [
        "P-EAAB897024",
        "P-B0AFCD5880",
        "P-A562C397C4",
        "P-4AC52FFBBF"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience frames CUD as altered reward, stress and cognitive circuitry in regions rich in cannabinoid receptors [P-50E2C16AEB]. The 20 surveyed papers include 4 deep-extracted ones, averaging 82.5% biological, 11.3% psychological and 6.2% social content.",
      "primary_methods": "PET, structural MRI and brain stimulation trials [P-C49E0E87DF] [P-070D189844] [P-5218193927].",
      "blind_spots": "A PET finding from 12 people per group is preliminary, and whether it reverses with abstinence is unknown [P-C49E0E87DF]. Cross-sectional scans cannot by themselves separate the effects of cannabis from earlier vulnerability.",
      "key_citations": [
        "P-50E2C16AEB",
        "P-C49E0E87DF",
        "P-070D189844",
        "P-5218193927"
      ]
    },
    {
      "discipline": "genetics",
      "framing": "Genetics frames CUD as a partly heritable liability that overlaps with, but is not identical to, liability to cannabis use [P-88DD1D1E2C]. The 14 surveyed papers include 3 deep-extracted ones, averaging 85.0% biological, 8.3% psychological and 6.7% social content.",
      "primary_methods": "Genome-wide association, genetic correlation and genetically informed causal analysis [P-00AFE4BA7C] [P-A28AF3BEC8].",
      "blind_spots": "Genetic correlation can reflect shared causes, diagnostic practice or smoking [P-00AFE4BA7C], and does not predict an individual's outcome. Law, price and policing cannot be seen in these designs.",
      "key_citations": [
        "P-88DD1D1E2C",
        "P-00AFE4BA7C",
        "P-A28AF3BEC8"
      ]
    },
    {
      "discipline": "psychopharmacology",
      "framing": "Psychopharmacology treats CUD as a dependence syndrome that might respond to agonist substitution or cannabinoid-based medication [P-218BA30FCD] [P-4C56F6B397]. The 34 surveyed papers include 6 deep-extracted ones, averaging 71.7% biological, 18.3% psychological and 10.0% social content.",
      "primary_methods": "Placebo-controlled trials and Cochrane review [P-1C807129D4].",
      "blind_spots": "A focus on abstinence and withdrawal can miss gains in functioning or controlled use. Evidence was incomplete for every medication reviewed [P-1C807129D4], so failure to show benefit is not always evidence of no benefit.",
      "key_citations": [
        "P-218BA30FCD",
        "P-4C56F6B397",
        "P-1C807129D4",
        "P-42997E6E2B",
        "P-E47036A908",
        "P-9F04F3E7CD"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology sees CUD as a learned and motivated pattern that can change through brief intervention, CBT and motivational work [P-FE68C82F57] [P-337ED422E8]. The 22 surveyed papers include 5 deep-extracted ones, averaging 30.0% biological, 47.0% psychological and 23.0% social content.",
      "primary_methods": "Screening validation, latent class analysis and trials [P-C60A55FACE] [P-18359D60E4].",
      "blind_spots": "Short-term change in use may not last, and brief-intervention evidence was rated low to very low quality [P-337ED422E8]. College and treatment samples also under-represent people outside both settings.",
      "key_citations": [
        "P-FE68C82F57",
        "P-337ED422E8",
        "P-C60A55FACE",
        "P-18359D60E4",
        "P-FF6C04CFF2"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology treats CUD as a graded population risk that rises with frequency of use [P-12522E3FC0]. The 76 surveyed papers include 7 deep-extracted ones, averaging 43.6% biological, 24.3% psychological and 32.1% social content.",
      "primary_methods": "Cohorts, prevalence surveys and meta-analysis [P-4DE89C2B69] [P-DE853C4F52].",
      "blind_spots": "Survey criteria are counted the same way whatever the reason for use or the local law. Cohort data were lacking to estimate disorder risk among regular users [P-4DE89C2B69], and researchers have historically assumed a single mode and product of cannabis [P-18359D60E4].",
      "key_citations": [
        "P-12522E3FC0",
        "P-4DE89C2B69",
        "P-DE853C4F52",
        "P-18359D60E4",
        "P-1133FEF097",
        "P-1B962D4DE4"
      ]
    },
    {
      "discipline": "public_health",
      "framing": "Public health looks upstream to supply, potency and law, asking how regulation changes the amount of disorder [P-E523743B66]. The 6 surveyed papers include 4 deep-extracted ones, averaging 31.2% biological, 28.7% psychological and 40.1% social content.",
      "primary_methods": "Policy evaluation, consumer surveys and evidence review [P-E523743B66] [P-5B60D10DD5] [P-536F987DFA].",
      "blind_spots": "Early policy studies need attention to short- versus long-term effects and to control groups [P-E523743B66]. Population averages can conceal who bears the cost of enforcement.",
      "key_citations": [
        "P-E523743B66",
        "P-5B60D10DD5",
        "P-536F987DFA"
      ]
    },
    {
      "discipline": "sociology",
      "framing": "Sociological work examines the market around the disorder: in a survey covering 351 dispensaries, few staff counselled customers about cannabis use disorder or withdrawal [P-1B949F2E53]. The 2 surveyed papers include 1 deep-extracted one, so its split of 15.0% biological, 20.0% psychological and 65.0% social describes a single study.",
      "primary_methods": "Survey of dispensary staff linked to state law scores [P-1B949F2E53].",
      "blind_spots": "Staff self-report does not show what customers heard or did. One extracted paper cannot represent the sociology of cannabis, including stigma and class.",
      "key_citations": [
        "P-1B949F2E53"
      ]
    },
    {
      "discipline": "anthropology",
      "framing": "The papers classed here attend to local practice, such as blunt smoking among users surveyed by ethnographers [P-F3D7D9C768], and to care developed with Aboriginal mental health workers [P-FAFC6954A1]. The 4 surveyed papers include 2 deep-extracted ones, averaging 20.0% biological, 37.5% psychological and 42.5% social content.",
      "primary_methods": "Ethnographer-administered survey and a mixed-methods trial in remote communities [P-F3D7D9C768] [P-FAFC6954A1].",
      "blind_spots": "The trial concerned mental illness, with substance dependence only a secondary measure [P-FAFC6954A1], so it says little about cannabis. Neither paper gives an extended account of what cannabis means to its users.",
      "key_citations": [
        "P-F3D7D9C768",
        "P-FAFC6954A1"
      ]
    },
    {
      "discipline": "bioethics_law",
      "framing": "Legal scholarship treats CUD as a label with consequences, because courts may mandate treatment for people who do not meet criteria [P-3BED0F860C]. Both surveyed papers were deep-extracted (n = 2), averaging 2.5% biological, 12.5% psychological and 85.0% social content.",
      "primary_methods": "Policy analysis and trends in treatment referral data [P-3BED0F860C] [P-1CEE18D66D].",
      "blind_spots": "Referral records show who was sent to treatment, not who needed it. This frame can also underplay dependence that causes harm where no legal pressure exists.",
      "key_citations": [
        "P-3BED0F860C",
        "P-1CEE18D66D"
      ]
    },
    {
      "discipline": "critical_psychiatry",
      "framing": "Critical work asks whether the diagnosis measures what it claims, given tobacco co-use [P-652492FA3F], and whether it expands control over some groups [P-FF6FC9C536]. The 2 surveyed papers include 1 deep-extracted one, so its split of 40.0% biological, 30.0% psychological and 30.0% social describes a single commentary.",
      "primary_methods": "Commentary and analysis of referral records [P-652492FA3F] [P-FF6FC9C536].",
      "blind_spots": "Showing misuse of a diagnosis does not show that the condition is absent. The referral study covers one US state, North Carolina, and may not generalise [P-FF6FC9C536].",
      "key_citations": [
        "P-652492FA3F",
        "P-FF6FC9C536"
      ]
    },
    {
      "discipline": "lived_experience",
      "framing": "People who recovered describe routes with and without treatment, and moderation as well as abstinence [P-1337A55656]. The single surveyed paper was deep-extracted, so its split of 10.0% biological, 60.0% psychological and 30.0% social describes one study.",
      "primary_methods": "Accounts from 119 volunteers with lifetime but not past-year CUD [P-1337A55656].",
      "blind_spots": "Volunteers who recovered cannot speak for those who did not. No phenomenology paper was surveyed, so the experience of craving, intoxication and loss of control is barely described here.",
      "key_citations": [
        "P-1337A55656"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Dose-related substance dependence model",
      "tier": "mainstream_consensus",
      "core_claim": "CUD is a graded disorder of impaired control that becomes more likely as frequency, quantity and potency of cannabis use rise [P-12522E3FC0] [P-5B60D10DD5].",
      "evidence_status": "Dose-response findings [P-12522E3FC0], THC quantity data [P-5B60D10DD5] and a potency review [P-EAAB897024] point the same way. The frequency evidence draws on two main source studies, and standardised exposure measures are still needed [P-EAAB897024].",
      "mainstream_response": "This is the working model behind screening and treatment. It must also explain why about a third of daily consumers did not meet criteria [P-5B60D10DD5].",
      "citations": [
        "P-12522E3FC0",
        "P-5B60D10DD5",
        "P-EAAB897024"
      ]
    },
    {
      "theory_name": "Shared-liability model",
      "tier": "active_debate",
      "core_claim": "Some of the link between cannabis, CUD and other mental disorders reflects common vulnerability, not only effects of the drug [P-88DD1D1E2C].",
      "evidence_status": "Genetic correlations with schizophrenia, ADHD and depression [P-88DD1D1E2C] and pleiotropy with major depression [P-A28AF3BEC8] support shared liability. A sibling-pair analysis found evidence for both causal and graded liability effects on brain structure [P-070D189844], so the two accounts are not exclusive.",
      "mainstream_response": "Mainstream reviews still report that higher-potency use is associated with psychosis risk [P-EAAB897024]. Neither genetic correlation nor observational association settles how much of that link is causal.",
      "citations": [
        "P-88DD1D1E2C",
        "P-A28AF3BEC8",
        "P-070D189844",
        "P-EAAB897024"
      ]
    },
    {
      "theory_name": "Withdrawal as a core physiological feature",
      "tier": "mainstream_consensus",
      "core_claim": "Stopping heavy use produces a real, recognisable withdrawal syndrome that can drive relapse and belongs in the diagnosis [P-1B962D4DE4] [P-9F04F3E7CD].",
      "evidence_status": "Lifetime withdrawal was reported by 42.4% of non-treatment-seeking smokers [P-1B962D4DE4], and one study supports the validity of the DSM-5 proposal while questioning its symptom list and threshold [P-D992C1F8B2]. Prevalence ranges widely by setting [P-DE853C4F52], and tobacco may confound it [P-652492FA3F].",
      "mainstream_response": "The case for inclusion in DSM-5 was argued openly in 2011 [P-680104344E]. Debate now concerns thresholds more than existence.",
      "citations": [
        "P-1B962D4DE4",
        "P-9F04F3E7CD",
        "P-D992C1F8B2",
        "P-DE853C4F52",
        "P-652492FA3F",
        "P-680104344E"
      ]
    },
    {
      "theory_name": "Self-medication account",
      "tier": "active_debate",
      "core_claim": "Many people use cannabis to relieve anxiety, poor sleep, pain or low mood, so apparent disorder may partly express an unmet need [P-8A33284439].",
      "evidence_status": "Self-reported motives among 290 young adults were common [P-8A33284439], but motives do not show that cannabis relieves the problem. Observational data associate cannabis use with increased depressive and manic symptoms [P-536F987DFA].",
      "mainstream_response": "Reviewers find that trials do not support cannabis for most promoted conditions, and that 29% of medical users met criteria for CUD in one meta-analysis [P-E47036A908]. Clinicians can still take the underlying complaint seriously.",
      "citations": [
        "P-8A33284439",
        "P-536F987DFA",
        "P-E47036A908"
      ]
    },
    {
      "theory_name": "Net-widening and social control critique",
      "tier": "heterodox_minority",
      "core_claim": "Legal and institutional pressure enlarges the diagnosed population, drawing in people with few cannabis problems, especially those who are racially marginalised [P-FF6FC9C536] [P-3BED0F860C].",
      "evidence_status": "Support comes from referral data in North Carolina [P-FF6FC9C536] and policy analysis [P-3BED0F860C], with the criminal legal system also identified as a driver of treatment disparities [P-1133FEF097]. The evidence is mostly from the United States and does not measure the true rate of misdiagnosis.",
      "mainstream_response": "Clinical researchers stress the opposite problem, describing CUD as underrecognised and largely untreated [P-F839E61FF9]. Both can hold if courts over-refer some people while clinics miss others.",
      "citations": [
        "P-FF6FC9C536",
        "P-3BED0F860C",
        "P-1133FEF097",
        "P-F839E61FF9"
      ]
    },
    {
      "theory_name": "Recovery through moderation or without treatment",
      "tier": "active_debate",
      "core_claim": "People can recover from CUD without formal treatment, and some do so through moderation instead of abstinence [P-1337A55656].",
      "evidence_status": "In 119 recovered volunteers, natural and assisted recoveries were largely similar in process [P-1337A55656]. The sample was self-selected and the design cannot show how often either route succeeds.",
      "mainstream_response": "Reviews note that trials use varied outcome measures [P-42997E6E2B] and that enduring abstinence is uncommon after treatment [P-FE68C82F57], which gives reduced use some clinical relevance.",
      "citations": [
        "P-1337A55656",
        "P-42997E6E2B",
        "P-FE68C82F57"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Cannabis Use Disorder (`cannabis_use_disorder`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 273 | Deep Extracted: 44 | Research Depth: 92.1/100 (Comprehensive)
- Mechanical Gate: citations 214/214 (100.0%), verbatim quotes 42/42 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 273, "extracted_papers": 44, "extracted_full_text_count": 2, "full_text_count": 20, "abstract_only_count": 253, "metadata_only_count": 0, "full_text_pct": 7.3, "total_citations": 32982, "median_citations": 82, "median_sample_size": 1390, "empirical_with_sample_n": 23, "year_min": 1996, "year_max": 2026, "unclassified_reference_edges": 336, "bps_framing_divergence": 59.8, "extracted_evidence_pyramid": {"qualitative": 1, "epidemiological_cohort": 13, "review_or_commentary": 8, "philosophical_conceptual": 1, "systematic_review": 4, "rct": 4, "genetics_gwas": 3, "meta_analysis": 8, "neuroimaging": 2}}, "approach_counts_surveyed": {"biological": 153, "psychological": 23, "social": 89, "philosophical": 8}, "discipline_counts_surveyed": {"psychiatry": 85, "neuroscience": 20, "genetics": 14, "psychopharmacology": 34, "clinical_psychology": 22, "cognitive_psychology": 1, "developmental_psychology": 0, "epidemiology": 76, "public_health": 6, "sociology": 2, "anthropology": 4, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 3, "phenomenology": 0, "bioethics_law": 2, "critical_psychiatry": 2, "lived_experience": 1}, "cross_discipline_cohesion_score": 63.7, "cross_discipline_resolved_links": 212, "approach_cohesion_score": 26.9, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.22, "neuroscience": 0.294, "genetics": 0.688, "psychopharmacology": 0.423, "epidemiology": 0.267}, "strongest_citation_bridges": [{"source_discipline": "psychiatry", "target_discipline": "psychopharmacology", "citation_share": 0.385, "count": 35}, {"source_discipline": "epidemiology", "target_discipline": "psychiatry", "citation_share": 0.6, "count": 18}, {"source_discipline": "psychiatry", "target_discipline": "epidemiology", "citation_share": 0.187, "count": 17}, {"source_discipline": "neuroscience", "target_discipline": "psychopharmacology", "citation_share": 0.647, "count": 11}, {"source_discipline": "psychopharmacology", "target_discipline": "neuroscience", "citation_share": 0.269, "count": 7}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 273 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"philosophical": 6, "social": 15, "biological": 17, "psychological": 6}, "bps_n_by_discipline": {"lived_experience": 1, "epidemiology": 7, "psychopharmacology": 6, "clinical_psychology": 5, "bioethics_law": 2, "critical_psychiatry": 1, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 2, "sociology": 1, "psychiatry": 4, "anthropology": 2, "cognitive_psychology": 1, "neuroscience": 4, "genetics": 3, "public_health": 4}, "bps_n_by_era": {"2015–Present": 34, "2000–2014": 9, "Pre-2000": 1}, "bps_overall": {"bio": 0.45, "psycho": 0.277, "social": 0.273}, "bps_by_approach": {"biological": {"bio": 0.647, "psycho": 0.221, "social": 0.132}, "psychological": {"bio": 0.3, "psycho": 0.458, "social": 0.242}, "social": {"bio": 0.363, "psycho": 0.267, "social": 0.37}, "philosophical": {"bio": 0.257, "psycho": 0.28, "social": 0.463}}, "bps_by_discipline": {"lived_experience": {"bio": 0.1, "psycho": 0.6, "social": 0.3}, "epidemiology": {"bio": 0.436, "psycho": 0.243, "social": 0.321}, "psychopharmacology": {"bio": 0.717, "psycho": 0.183, "social": 0.1}, "clinical_psychology": {"bio": 0.3, "psycho": 0.47, "social": 0.23}, "bioethics_law": {"bio": 0.025, "psycho": 0.125, "social": 0.85}, "critical_psychiatry": {"bio": 0.4, "psycho": 0.3, "social": 0.3}, "history_of_psychiatry": {"bio": 0.6, "psycho": 0.2, "social": 0.2}, "philosophy_of_psychiatry": {"bio": 0.495, "psycho": 0.265, "social": 0.24}, "sociology": {"bio": 0.15, "psycho": 0.2, "social": 0.65}, "psychiatry": {"bio": 0.213, "psycho": 0.488, "social": 0.299}, "anthropology": {"bio": 0.2, "psycho": 0.375, "social": 0.425}, "cognitive_psychology": {"bio": 0.3, "psycho": 0.4, "social": 0.3}, "neuroscience": {"bio": 0.825, "psycho": 0.113, "social": 0.062}, "genetics": {"bio": 0.85, "psycho": 0.083, "social": 0.067}, "public_health": {"bio": 0.312, "psycho": 0.287, "social": 0.401}}, "bps_by_era": {"Pre-2000": {"bio": 0.65, "psycho": 0.2, "social": 0.15}, "2000–2014": {"bio": 0.528, "psycho": 0.278, "social": 0.194}, "2015–Present": {"bio": 0.423, "psycho": 0.279, "social": 0.298}}, "evidence_pyramid": {"review_or_commentary": 121, "genetics_gwas": 9, "epidemiological_cohort": 61, "meta_analysis": 22, "rct": 28, "systematic_review": 11, "historical": 6, "neuroimaging": 6, "qualitative": 7, "philosophical_conceptual": 2}, "weird_analysis": {"weird_pct": 98.0, "non_weird_pct": 2.0, "unknown_geo_count": 19, "known_geo_count": 254, "by_region": {"North America": 182, "Western & Northern Europe": 44, "Oceania": 17, "Southern & Eastern Europe": 4, "East & Southeast Asia": 3, "Latin America": 2, "Middle East & North Africa": 2}, "top_countries": [{"country": "US", "count": 158}, {"country": "CA", "count": 24}, {"country": "GB", "count": 18}, {"country": "AU", "count": 12}, {"country": "DE", "count": 11}, {"country": "NL", "count": 7}, {"country": "DK", "count": 5}, {"country": "NZ", "count": 5}, {"country": "BR", "count": 2}, {"country": "CN", "count": 2}]}, "epistemic_distribution": {"active_debate": 23, "mainstream_consensus": 20, "historical": 1}, "validity_index": 76.4, "controversy_index": 73.4, "literature_comorbidity_updates": [{"target_id": "adhd", "target_name": "Attention-Deficit/Hyperactivity Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-88DD1D1E2C"], "description": "Positive genetic correlation, not a co-occurrence rate."}, {"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.72, "supporting_paper_count": 3, "supporting_paper_ids": ["P-88DD1D1E2C", "P-536F987DFA", "P-A28AF3BEC8"], "description": "Positive genetic correlation, not a co-occurrence rate."}, {"target_id": "schizophrenia", "target_name": "Schizophrenia", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.64, "supporting_paper_count": 2, "supporting_paper_ids": ["P-88DD1D1E2C", "P-A28AF3BEC8"], "description": "Positive genetic correlation, not a co-occurrence rate."}]}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-FE68C82F57] (2021) Cannabis use and cannabis use disorder | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.35/0.35/0.30) | findings: Cannabis use disorder is described as affecting about 10% of the 193 million cannabis users worldwide.; CBT, motivational enhancement therapy and contingency management can substantially reduce use and problems, but enduring abstinence is not a common outcome; no pharmacotherapies have been approved.; Legalization in some high-income countries may increase prevalence by making more potent products more available at lower price. | quotes: "enduring abstinence is not a common outcome" (Limits of psychosocial treatment) | "No pharmacotherapies have been approved for cannabis use or CUD" (Pharmacotherapy gap)
- [P-88DD1D1E2C] (2020) A large-scale genome-wide association study meta-analysis of cannabis use disorder | disc=genetics | tier=mainstream_consensus | n=384032 | bps=(0.85/0.10/0.05) | findings: A GWAS meta-analysis of 20,916 cases and 363,116 controls found two genome-wide significant loci, near FOXP2 and near CHRNA2/EPHX2.; Cannabis use and cannabis use disorder were genetically correlated (rg 0.50) but differed in their genetic correlations with 12 of 22 traits, suggesting partially different genetic underpinnings.; The disorder was positively genetically correlated with ADHD, major depression and schizophrenia. | quotes: "there is a distinction between genetic liability to cannabis use and cannabis use disorder" (Use versus disorder liability)
- [P-4C56F6B397] (2020) Cannabidiol for the treatment of cannabis use disorder: a phase 2a, double-blind, placebo-controlled, randomised, adapti | disc=psychopharmacology | tier=active_debate | n=82 | bps=(0.85/0.10/0.05) | findings: In an 82-participant phase 2a Bayesian trial, cannabidiol 400 mg increased abstinence by 0.48 days per week (0.15 to 0.82) versus placebo; the 800 mg estimate was 0.27 (-0.09 to 0.64).; Cannabidiol 200 mg was eliminated from the trial as an inefficacious dose at interim analysis. | quotes: "Cannabidiol was well tolerated, with no severe adverse events recorded, and 77 (94%) of 82 participants completed treatment." (Tolerability and completion)
- [P-00AFE4BA7C] (2023) Multi-ancestry genome-wide association study of cannabis use disorder yields insight into disease biology and public hea | disc=genetics | tier=mainstream_consensus | n=1054365 | bps=(0.85/0.05/0.10) | findings: A meta-analysis of 1,054,365 individuals (64,314 cases) found ancestry-specific genome-wide significant loci: 22 in European, 2 each in African and East Asian, and 1 in admixed American ancestries.; SNP-based heritability was significant in all but the smallest (East Asian) population.; A genetically informed causal analysis indicated a possible effect of liability on lung cancer risk that needs disentangling from factors such as cigarette smoking. | quotes: "We discovered genome-wide significant loci unique to each ancestry" (Ancestry-specific loci)
- [P-DE853C4F52] (2020) Prevalence of Cannabis Withdrawal Symptoms Among People With Regular or Dependent Use of Cannabinoids: A Systematic Revi | disc=epidemiology | tier=mainstream_consensus | n=23518 | bps=(0.65/0.20/0.15) | findings: Pooled prevalence of cannabis withdrawal syndrome was 47% (95% CI 41%-52%) across 47 studies and 23,518 participants.; Prevalence varied by source: 17% in population-based, 54% in outpatient and 87% in inpatient samples.; Heterogeneity between estimates was very high (I2 = 99.2%). | quotes: "with significant heterogeneity between estimates (I2 = 99.2%)" (Heterogeneity of pooled prevalence)
- [P-B0AFCD5880] (2016) Psychosocial interventions for cannabis use disorder | disc=psychiatry | tier=mainstream_consensus | n=4045 | bps=(0.05/0.80/0.15) | findings: Across 23 RCTs (4045 participants), psychosocial intervention reduced days of use versus inactive control (MD 5.67, 95% CI 3.08-8.26; six studies) and made point-prevalence abstinence more likely (RR 2.55, 95% CI 1.34-4.83; low-quality evidence).; Participant blinding was not possible and only half of studies used collateral verification or urinalysis to confirm self-report.; Interventions of more than four sessions over longer than one month gave consistently improved short-term outcomes compared with low-intensity ones. | quotes: "only a minority of those with the disorder seek professional assistance" (Treatment gap)
- [P-50E2C16AEB] (2020) Deconstructing the neurobiology of cannabis use disorder | disc=neuroscience | tier=mainstream_consensus | n=N/A | bps=(0.75/0.10/0.15) | findings: Cannabinoid receptors are abundant in regions underlying reward, cognition, emotional regulation and stress responsivity relevant to addiction vulnerability.; Neurobiological systems associated with cannabis use disorder often share neural characteristics with other substance use disorders. | quotes: "cannabis use disorder is a clinical diagnosis with high prevalence in the general population" (Affirmation of clinical diagnosis)
- [P-A28AF3BEC8] (2016) Genome-wide Association Study of Cannabis Dependence Severity, Novel Risk Variants, and Shared Genetic Risks | disc=genetics | tier=mainstream_consensus | n=14754 | bps=(0.85/0.10/0.05) | findings: In 14,754 participants, three independent regions reached genome-wide significance for DSM-IV cannabis dependence criterion count, including variants in SLC35G1 and CSMD1.; There was evidence of genome-level pleiotropy between cannabis dependence and major depressive disorder and association with schizophrenia risk genes. | quotes: "at present no well-established specific genetic risk factors for CAD have been elucidated" (State of genetic evidence before the study)
- [P-536F987DFA] (2024) Cannabis use and mood disorders: a systematic review | disc=public_health | tier=active_debate | n=N/A | bps=(0.50/0.30/0.20) | findings: Across 78 studies, cannabis use was associated with increased depressive and manic symptoms and an elevated likelihood of developing major depressive and bipolar disorder.; Studies that consider type, amount and frequency of use while addressing confounding are needed. | quotes: "we observed that cannabis use is linked to an unfavorable prognosis in both MDD or BD" (Prognostic association)
- [P-1C807129D4] (2019) Pharmacotherapies for cannabis dependence | disc=psychopharmacology | tier=mainstream_consensus | n=1755 | bps=(0.85/0.10/0.05) | findings: Across 21 RCTs (1755 participants), abstinence at end of treatment was no more likely with THC preparations than placebo (RR 0.98, 95% CI 0.64-1.52; moderate-quality evidence).; Evidence was incomplete for all pharmacotherapies and low or very low quality for many outcomes; SSRIs, mixed action antidepressants, bupropion, buspirone and atomoxetine are probably of little value. | quotes: "There is incomplete evidence for all of the pharmacotherapies investigated, and for many outcomes the quality of the evidence was low or very low." (Overall evidence judgement)
- [P-E523743B66] (2019) Early evidence of the impact of cannabis legalization on cannabis use, cannabis use disorder, and the use of other subst | disc=public_health | tier=active_debate | n=N/A | bps=(0.10/0.10/0.80) | findings: Medical cannabis laws appear to increase adult but not adolescent use, and provisions associated with less regulated supply may increase adult cannabis use disorders.; Research on recreational laws was only emerging at the time of review and requires attention to short- versus long-term effects and control groups. | quotes: "provisions of the laws associated with less regulated supply may increase adult cannabis use disorders" (Supply regulation and disorder)
- [P-18359D60E4] (2020) Complex cannabis use patterns: Associations with cannabis consequences and cannabis use disorder symptomatology | disc=clinical_psychology | tier=active_debate | n=1390 | bps=(0.20/0.45/0.35) | findings: Latent class analysis of 1390 past-year college users identified five classes that differed in consequences and disorder symptoms by frequency as well as product.; Researchers have historically assumed a single mode and product of cannabis, so more comprehensive assessment is needed. | quotes: "Historically, cannabis researchers have assumed a single mode and product of cannabis (e.g., smoking plant)." (Measurement assumption)
- [P-8A33284439] (2022) Predicting Self-Medication with Cannabis in Young Adults with Hazardous Cannabis Use | disc=public_health | tier=active_debate | n=290 | bps=(0.15/0.50/0.35) | findings: Of 290 young adult users, seventy-six percent endorsed using cannabis to reduce problems such as anxiety, sleep, depression, pain and loneliness.; Lower CUDIT-R scores, withdrawal, living where cannabis was illegal and being female were associated with higher rates of self-medication. | quotes: "These results suggest widespread self-medication among young adults with likely CUD and underscore the complexity of their cannabis use." (Self-medication)
- [P-C60A55FACE] (2010) An improved brief measure of cannabis misuse: the Cannabis Use Disorders Identification Test-Revised (CUDIT-R) | disc=clinical_psychology | tier=mainstream_consensus | n=144 | bps=(0.20/0.60/0.20) | findings: In 144 patients with concurrent depression and substance misuse, the 8-item CUDIT-R reached 91% sensitivity and 90% specificity for current cannabis use disorder. | quotes: "High sensitivity (91%) and specificity (90%) were achieved." (Screening accuracy)
- [P-218BA30FCD] (2011) Dronabinol for the treatment of cannabis dependence: a randomized, double-blind, placebo-controlled trial | disc=psychopharmacology | tier=mainstream_consensus | n=156 | bps=(0.80/0.15/0.05) | findings: In 156 cannabis-dependent adults, two weeks of abstinence at the end of maintenance did not differ between dronabinol (17.7%) and placebo (15.6%).; Dronabinol improved treatment retention (77% vs 61%) and withdrawal symptoms. | quotes: "This is the first trial using an agonist substitution strategy for treatment of cannabis dependence." (Agonist substitution strategy)
- [P-337ED422E8] (2019) Brief interventions for cannabis use in emerging adults: A systematic review, meta-analysis, and evidence map | disc=clinical_psychology | tier=mainstream_consensus | n=6318 | bps=(0.05/0.75/0.20) | findings: At 1-3 months, brief interventions versus passive control slightly reduced cannabis use disorder symptoms (SMD -0.14, 95% CI -0.26 to -0.01) and increased odds of abstinence (OR 1.73, 95% CI 1.13-2.66).; The quality of evidence was rated low to very low. | quotes: "Quality assessment suggested low to very low-quality evidence." (Evidence quality)
- [P-527384B8C2] (2019) The prevalence and clinical correlates of cannabis use and cannabis use disorder among patients with bipolar disorder: A | disc=epidemiology | tier=mainstream_consensus | n=51756 | bps=(0.40/0.30/0.30) | findings: The prevalence of cannabis use among patients with bipolar disorder was 24% (95% CI 18-29; k = 35; n = 51,756).; Cannabis use in bipolar disorder was associated with being younger, male and single, fewer years of education and earlier onset of affective symptoms. | quotes: "cannabis use present in almost one-quarter of patients with BD" (Cannabis use in bipolar disorder)
- [P-F3D7D9C768] (2008) Smoking tobacco along with marijuana increases symptoms of cannabis dependence | disc=anthropology | tier=active_debate | n=481 | bps=(0.35/0.25/0.40) | findings: In 481 marijuana users surveyed by ethnographers, blunt smoking and chasing marijuana with tobacco were each uniquely associated with five of seven cannabis dependence symptoms.; Predicted odds of dependence symptoms were 2.4-4.1 times greater for daily blunt smokers than for those who had not smoked blunts in the past 30 days.; Treatment may be more effective if it addresses concurrent tobacco use. | quotes: "Blunt smoking and chasing marijuana with tobacco were each uniquely associated with five of the seven cannabis dependence symptoms." (Tobacco co-use and dependence symptoms)
- [P-9ACA0F51E7] (2019) Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy) | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.34/0.33/0.33) | findings: Whether mental differences are forms of illness or disorder at all is contested, and controversy attaches to the general terms as well as to particular diagnostic labels.; The increasing use of 'mental and behavioral' reflects substantive change, including the inclusion of addictions in the class of disorders.; Concepts of mental disorder differ between folk psychology and medical psychiatry; Murphy argues folk psychology is inadequate to discovering the causal structure of disorders. | quotes: "The language here is highly contentious." (Contested terminology of mental disorder; the excerpt does not discuss cannabis specifical)
- [P-F839E61FF9] (2022) Validity of the Single-Item Screen-Cannabis (SIS-C) for Cannabis Use Disorder Screening in Routine Care | disc=cognitive_psychology | tier=mainstream_consensus | n=1688 | bps=(0.30/0.40/0.30) | findings: In a diagnostic study of 1688 adult patients, a single-item cannabis screen had excellent performance for past-year cannabis use disorder in routine primary care.; Background estimates put prevalence at 2% to 5% in the general population, 5% to 14% in young adults and 8% to 23% among those with mental health or other substance use disorders.; The disorder is described as underrecognized and largely untreated despite evidence-based behavioural treatment. | quotes: "These findings suggest that the brief SIS-C is a valid screen for cannabis use disorder" (Screening validity)
- [P-1B949F2E53] (2021) Analysis of State Cannabis Laws and Dispensary Staff Recommendations to Adults Purchasing Medical Cannabis | disc=sociology | tier=active_debate | n=434 | bps=(0.15/0.20/0.65) | findings: In a survey with 434 responses from 351 dispensaries, few staff counselled customers about cannabis use disorder, withdrawal, motor vehicle collision risk or psychotic reactions.; Higher state medicalization score was associated with basing recommendations on clinician input (OR 1.23; 95% CI 1.05-1.43) but not with counselling about cannabis risks. | quotes: "Medicalization score was not associated with counseling about cannabis risks." (Regulatory medicalization and risk counselling)
- [P-5218193927] (2024) A preliminary randomized controlled trial of repetitive transcranial magnetic stimulation applied to the left dorsolater | disc=neuroscience | tier=active_debate | n=72 | bps=(0.75/0.20/0.05) | findings: In a 72-participant phase-2 sham-controlled trial, rTMS to the left DLPFC did not significantly change craving, the primary outcome.; Weeks of abstinence did not differ significantly (rate ratio 1.66, 95% CI 0.84-3.28), while days per week of use over the final two weeks were fewer with active rTMS (-0.72; p=0.02), a secondary outcome. | quotes: "There were no significant differences in craving between conditions." (Null primary outcome)
- [P-5B60D10DD5] (2025) Quantity of delta-9-tetrahydrocannabinol consumption and cannabis use disorder among daily cannabis consumers | disc=public_health | tier=active_debate | n=4134 | bps=(0.50/0.25/0.25) | findings: Of 4134 daily consumers, 65% met criteria for cannabis use disorder (39% mild, 18% moderate, 8% severe), so about a third of daily consumers did not.; Greater daily THC quantity predicted more criteria endorsed and higher odds of mild, moderate and severe disorder. | quotes: "On average, participants endorsed 2.5 CUD criteria, and 65% met criteria for CUD (39% mild, 18% moderate, 8% severe)." (Severity distribution among daily consumers)
- [P-42997E6E2B] (2019) Systematic review of outcome domains and measures used in psychosocial and pharmacological treatment trials for cannabis | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.35/0.45/0.20) | findings: Heterogeneity of measures and outcomes has limited quantitative comparison of existing interventions for cannabis use disorder.; Few individuals engage in formal treatment and the efficacy of established interventions is modest. | quotes: "The heterogeneity of measures and outcomes has limited quantitative analyses of the comparative effectiveness of existing interventions." (Outcome heterogeneity)
- [P-4DE89C2B69] (2020) What is the prevalence and risk of cannabis use disorders among people who use cannabis? a systematic review and meta-an | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.30/0.30/0.40) | findings: Across 21 studies of people who used cannabis, 22% (18-26%) had cannabis use disorder, 13% (8-18%) cannabis abuse and 13% (10-15%) cannabis dependence.; In cohort studies, dependence risk rose to 33% (22-44%) among young people using weekly or daily.; Cohort data were lacking to estimate risk of cannabis use disorder or abuse among regular users. | quotes: "Meta-analyses showed that among people who used cannabis, 22% (18-26%) have CUD, 13% (8-18%) have CA, and 13% (10-15%) have CD." (Conditional prevalence among users)
- [P-EAAB897024] (2022) Association of cannabis potency with mental ill health and addiction: a systematic review | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.65/0.20/0.15) | findings: Across 20 included studies, higher-potency relative to lower-potency cannabis was associated with increased risk of psychosis and cannabis use disorder; evidence varied for depression and anxiety.; Standardised exposure measures and longitudinal designs are needed to strengthen the evidence. | quotes: "Overall, use of higher potency cannabis, relative to lower potency cannabis, was associated with an increased risk of psychosis and CUD." (Potency association)
- [P-070D189844] (2020) Brain structural changes in cannabis dependence: association with MAGL | disc=neuroscience | tier=active_debate | n=178 | bps=(0.90/0.07/0.03) | findings: Cannabis dependence (89 cases, 89 matched controls) was associated with lower fractional anisotropy in several white matter tracts and less gray matter thickness and density in precuneus.; Sibling-pair analysis found support for both causal and graded liability effects of cannabis on precuneus structure.; Regions with higher MAGL expression were more vulnerable to cortical thinning. | quotes: "Sibling-pair analysis found support for causal and graded liability effects of cannabis on precuneus structure." (Cause versus predisposition)
- [P-12522E3FC0] (2022) Identifying risk-thresholds for the association between frequency of cannabis use and development of cannabis use disord | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.35/0.30/0.35) | findings: A log-linear dose-response association was found between frequency of cannabis use and risk of cannabis use disorder.; Only six prospective cohort studies, drawn from two main source studies, were included. | quotes: "Six prospective cohort studies were included in this review, drawn from two main source studies." (Narrow evidence base)
- [P-4AC52FFBBF] (2024) Is legalization of recreational cannabis associated with levels of use and cannabis use disorder among youth in the Unit | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.10/0.15/0.75) | findings: Results for adolescents were mixed: ten studies reported no change in use prevalence with recreational legalization, six a decrease and seven an increase; most young adult studies (8) showed an increase.; Only two adolescent studies and one young adult study examined cannabis use disorder; both adolescent studies showed an increase and the young adult study no change, and most studies had risk of bias. | quotes: "Recreational legalization may be associated with increases in prevalence of cannabis use in young adults while results for adolescents are mixed." (Legalization and youth use)
- [P-E47036A908] (2026) Therapeutic Use of Cannabis and Cannabinoids: A Review | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.70/0.15/0.15) | findings: A meta-analysis of observational studies reported that 29% of people using cannabis for medical purposes met criteria for cannabis use disorder.; Randomized trial evidence does not support cannabis or cannabinoids for most promoted conditions, such as acute pain and insomnia.; High-potency versus low-potency use is associated with more psychotic symptoms (12.4% vs 7.1%) and generalized anxiety disorder (19.1% vs 11.6%). | quotes: "A meta-analysis of observational studies reported that 29% of individuals who used cannabis for medical purposes met criteria for cannabis use disorder." (CUD among medical users)
- [P-C49E0E87DF] (2021) Preliminary in vivo evidence of lower hippocampal synaptic density in cannabis use disorder | disc=neuroscience | tier=active_debate | n=24 | bps=(0.90/0.08/0.02) | findings: PET showed about 10% lower hippocampal binding of a synaptic density marker in cannabis use disorder than in matched controls (n = 12 in each group; p = 0.008, effect size 1.2); the disorder group also performed worse on verbal memory.; Whether the lower synaptic density resolves with abstinence is unknown. | quotes: "Whether the lower hippocampal synaptic density resolves with abstinence warrants further study." (Open question on reversibility)
- [P-A562C397C4] (2021) Motivational Interviewing for Cannabis Use Disorders: A Systematic Review and Meta-Analysis | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.05/0.80/0.15) | findings: Motivational interviewing was efficacious for abstinence in adults (OR 3.84, 95% CI 2.40-6.16) at month 3; the review covered forty studies, 24 in adults and 16 in adolescents.; Further investigation is needed to assess the effect on cannabis use disorder symptoms. | quotes: "There is no gold standard treatment for cannabis use disorder (CUD)." (No gold-standard treatment)
- [P-CA030FC465] (1996) An evaluation of the history of a marijuana withdrawal syndrome in a large population | disc=epidemiology | tier=active_debate | n=5611 | bps=(0.65/0.20/0.15) | findings: Among 5611 people interviewed, almost 16% of the more frequent marijuana users reported a history of a withdrawal syndrome.; Published in 1996, the paper noted that case reports and laboratory research indicated a withdrawal syndrome but said little about its prevalence in users outside treatment. | quotes: "marijuana use was still significantly related to a self-report of a history of marijuana withdrawal" (Withdrawal after adjustment for other substance use)
- [P-FAFC6954A1] (2009) Approach to treatment of mental illness and substance dependence in remote Indigenous communities: results of a mixed me | disc=anthropology | tier=active_debate | n=49 | bps=(0.05/0.50/0.45) | findings: A brief intervention developed with Aboriginal mental health workers was tested in 49 patients with mental illness in three remote communities.; Motivational care planning showed a significant advantage on the Health of the Nation Outcome Scales; substance dependence was a secondary measure and cannabis is not reported on separately in the text. | quotes: "These results suggest that MCP is an effective treatment for Indigenous people with mental illness" (Culturally adapted intervention; not specific to cannabis)
- [P-1337A55656] (2018) Insights from individuals successfully recovered from cannabis use disorder: natural versus treatment-assisted recoverie | disc=lived_experience | tier=active_debate | n=119 | bps=(0.10/0.60/0.30) | findings: Among 119 volunteers with lifetime but not past-year cannabis use disorder, natural and treatment-assisted recoveries were largely similar in process.; Moderation outcomes were considered alongside abstinence in recovery. | quotes: "Natural and treatment-assisted recoveries were largely similar in process, and moderation outcomes are considered alongside abstinence." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-FF6FC9C536] (2016) Black–White Disparities in Criminal Justice Referrals to Drug Treatment: Addressing Treatment Need or Expanding the Diag | disc=critical_psychiatry | abstract: Examines race and diagnosis among treatment referrals in North Carolina. Suggests that cannabis abuse diagnoses widened the net to people under criminal justice control with few cannabis problems, most markedly for Black people.
- [P-1CEE18D66D] (2023) Exploring the Impact of Adult-use Cannabis Legalization on Legal System Referrals to Treatment for Cannabis Use: Do Age  | disc=bioethics_law | tier=active_debate | n=N/A | bps=(0.00/0.10/0.90) | findings: Between 2007 and 2019, absolute racial and ethnic gaps in justice-system treatment referral fell, but relative gaps grew in states that legalised. | quotes: "Absolute racial and ethnic gaps in referral fell, but relative gaps grew in states that legalised." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-3BED0F860C] (2023) Mandated Drug Treatment in the Aftermath of Recreational Cannabis Legalization | disc=bioethics_law | tier=active_debate | n=N/A | bps=(0.05/0.15/0.80) | findings: The authors argue that the legal system often mandates treatment for people who do not meet criteria for a disorder.; They argue that the legal system connects people who do meet criteria with care poorly. | quotes: "Argues that the legal system often mandates treatment for people who do not meet criteria for a disorder while connecting those who do with care poorly." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-1133FEF097] (2025) Trends in cannabis use disorder and treatment by race and ethnicity, 2002–2019 | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.05/0.15/0.80) | findings: The study addresses racial and ethnic differences in treatment uptake and perceived need among people with cannabis use disorder.; It identifies the criminal legal system as a driver of treatment disparities. | quotes: "Identifies the criminal legal system as a driver of treatment disparities." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-652492FA3F] (2019) Ian Hamilton: The gaps in our understanding of cannabis dependence | disc=critical_psychiatry | tier=active_debate | n=N/A | bps=(0.40/0.30/0.30) | findings: Tobacco co-use can confound diagnosis, since withdrawal from one substance may be counted as dependence on the other.; The commentary highlights uncertainty in estimates of cannabis dependence. | quotes: "Points out that tobacco co-use can confound diagnosis, since withdrawal from one may be counted as dependence on the other." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-680104344E] (2011) Marijuana Withdrawal Syndrome: Should Cannabis Withdrawal Disorder Be Included in DSM-5? | disc=history_of_psychiatry | tier=historical | n=N/A | bps=(0.60/0.20/0.20) | findings: The article makes the case for including cannabis withdrawal in DSM-5, which DSM-IV had omitted.
- [P-9F04F3E7CD] (2005) The marijuana withdrawal syndrome: Diagnosis and treatment | disc=psychopharmacology | tier=active_debate | n=N/A | bps=(0.75/0.15/0.10) | findings: The paper describes cannabis withdrawal features to support diagnosis and treatment at a time when DSM-IV-TR did not recognise them.
- [P-FF6C04CFF2] (2013) Time-course of the DSM-5 cannabis withdrawal symptoms in poly-substance abusers | disc=clinical_psychology | tier=active_debate | n=N/A | bps=(0.70/0.20/0.10) | findings: Time since last use was related to every listed DSM-5 cannabis withdrawal symptom except appetite loss.; The findings support the withdrawal syndrome and its unpleasant dreams criterion.
- [P-D992C1F8B2] (2012) Diagnostic criteria for cannabis withdrawal syndrome | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.65/0.20/0.15) | findings: The study supports the concurrent and predictive validity of the DSM-5 cannabis withdrawal proposal.; It suggests that the symptom list and diagnostic threshold need further evaluation. | quotes: "Suggests that the symptom list and threshold need further evaluation." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-1B962D4DE4] (2010) Cannabis withdrawal symptoms in non-treatment-seeking adult cannabis smokers | disc=epidemiology | tier=active_debate | n=N/A | bps=(0.65/0.25/0.10) | findings: Lifetime cannabis withdrawal was reported by 42.4% of non-treatment-seeking adult smokers, of whom 70.4% used cannabis in response.; The authors conclude that withdrawal can drive relapse and so matters clinically. | quotes: "Lifetime withdrawal was reported by 42.4%, of whom 70.4% used cannabis in response." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)

## Executive Hub Draft To Audit
### Overview
Cannabis use disorder (CUD) is a graded condition with good evidence that it exists and unresolved disagreement about its edges. Among people who use cannabis, one meta-analysis found that 22% (18-26%) had CUD [P-4DE89C2B69], while a major review put the figure at about 10% of users worldwide [P-FE68C82F57]. Even among 4134 daily consumers, 65% met criteria, so about a third did not [P-5B60D10DD5]. This hub surveys 273 papers, of which 44 were deep-extracted. The corpus-derived Validity Index is 76.4 and the Controversy Index 73.4. They describe this literature and are not truth scores.

Support for validity comes from several directions. Risk rises with frequency of use in a log-linear pattern, though that finding rests on six cohort studies from two main sources [P-12522E3FC0]. Withdrawal affected a pooled 47% (95% CI 41%-52%) of regular or dependent users, with very high heterogeneity [P-DE853C4F52]. A genome-wide meta-analysis found that liability to cannabis use and to CUD are correlated but partly distinct [P-88DD1D1E2C]. Against this, tobacco co-use can confound the diagnosis, because withdrawal from one substance may be counted as dependence on the other [P-652492FA3F].

Across the 44 deep-extracted papers, framing averages 45.0% biological, 27.7% psychological and 27.3% social. The 17 biological-approach papers average 64.7% biological content, and the 6 philosophical-approach papers average 46.3% social content. These literatures rarely meet: approach-level citation cohesion is only 26.9, against 63.7 between disciplines. The evidence is also narrow in origin, since 98.0% of the 254 papers with known geography are WEIRD. No phenomenology or developmental psychology paper was surveyed, which is a serious gap for a condition so often discussed in relation to youth.

Treatment shows the limits of the mainstream model. Psychosocial interventions reduced days of use against inactive control (MD 5.67, 95% CI 3.08-8.26) [P-B0AFCD5880], yet enduring abstinence is not a common outcome and no medication is approved [P-FE68C82F57]. Critics press a different point: who gets the label, and why. Policy authors argue that courts often mandate treatment for people who do not meet criteria [P-3BED0F860C], and one study suggests that referral widened the diagnostic net most markedly for Black people [P-FF6FC9C536]. Many hazardous users, meanwhile, describe their use as a way to manage anxiety, sleep or pain [P-8A33284439]. These accounts do not cancel the clinical evidence of harm, but they show that a diagnosis can be valid on average and still be misapplied.

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): CUD tracks exposure: risk rises log-linearly with frequency of use [P-12522E3FC0], and greater daily THC quantity predicted more criteria and higher odds of mild, moderate and severe disorder [P-5B60D10DD5]. Brief screens perform well, with the CUDIT-R reaching 91% sensitivity and 90% specificity in 144 patients with concurrent depression and substance misuse [P-C60A55FACE]. The Validity Index of 76.4 is a corpus-derived indicator, not a measure of biological truth. ['P-12522E3FC0', 'P-5B60D10DD5', 'P-C60A55FACE']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): Legalisation is the sharpest dispute: adolescent findings are mixed, with ten studies reporting no change in use, six a decrease and seven an increase after recreational laws [P-4AC52FFBBF]. A second dispute is whether brain differences reflect harm from cannabis or prior liability, since a sibling-pair analysis found support for both [P-070D189844]. The corpus-derived Controversy Index is 73.4. ['P-4AC52FFBBF', 'P-070D189844']
- **biopsychosocial_balance** (Biopsychosocial Balance): Over the 44 deep-extracted papers, framing averages 45.0% biological, 27.7% psychological and 27.3% social, which describes emphasis and not causal shares. A multi-ancestry study of 1,054,365 people found genome-wide significant loci [P-00AFE4BA7C], while a review of cannabis laws suggests that less regulated supply may increase adult disorder [P-E523743B66]. Genetic liability and market conditions are therefore both in evidence, but few papers here study them together. ['P-00AFE4BA7C', 'P-E523743B66']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): Withdrawal shows how the category changed: in 1996 it was reported by almost 16% of more frequent users [P-CA030FC465], it went unrecognised in DSM-IV-TR [P-9F04F3E7CD], and a 2011 article argued for including it in DSM-5 [P-680104344E]. A later study found that time since last use was related to every listed DSM-5 withdrawal symptom except appetite loss [P-FF6C04CFF2]. With 1 deep-extracted paper from before 2000, the corpus cannot support a claim about long-run change in framing. ['P-CA030FC465', 'P-9F04F3E7CD', 'P-680104344E', 'P-FF6C04CFF2']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): CUD overlaps with mood and psychotic disorders at several levels: it is genetically correlated with ADHD, major depression and schizophrenia [P-88DD1D1E2C], and cannabis use was present in 24% (95% CI 18-29) of patients with bipolar disorder [P-527384B8C2]. A genetic correlation is not a co-occurrence rate and does not settle causation. Approach-level citation cohesion is 26.9, so legal, social and biological accounts of the disorder seldom draw on one another. ['P-88DD1D1E2C', 'P-527384B8C2']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 23 were coded as active debate, 20 as mainstream consensus and 1 as historical, with none coded as fringe. Critical work mostly accepts that dependence occurs and questions measurement, as with tobacco confounding [P-652492FA3F], or application, as with court-mandated treatment of people who do not meet criteria [P-3BED0F860C]. These are arguments about boundaries and power, not denials of the disorder. ['P-652492FA3F', 'P-3BED0F860C']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): One label covers varied patterns: latent class analysis of 1390 college users found five classes differing in consequences and symptoms [P-18359D60E4]. Daily blunt smokers had 2.4-4.1 times greater predicted odds of dependence symptoms than people who had not smoked blunts in the past 30 days [P-F3D7D9C768]. Use and disorder also differ genetically, correlating at rg 0.50 and diverging across 12 of 22 other traits [P-88DD1D1E2C]. ['P-18359D60E4', 'P-F3D7D9C768', 'P-88DD1D1E2C']
- **evidence_quality_replication** (Evidence Quality & Replication Health): Pooled withdrawal prevalence was very heterogeneous (I2 = 99.2%), from 17% in population-based to 87% in inpatient samples [P-DE853C4F52]. Trials are hard to compare because their outcome measures vary [P-42997E6E2B], and only half of the psychosocial trials in a Cochrane review checked self-report against collateral or urine evidence [P-B0AFCD5880]. Just 2 of the 44 deep extractions used full text. ['P-DE853C4F52', 'P-42997E6E2B', 'P-B0AFCD5880']
- **treatment_landscape** (Treatment & Intervention Landscape): Psychosocial treatment has the best support, and motivational interviewing improved adult abstinence at month 3 (OR 3.84, 95% CI 2.40-6.16) [P-A562C397C4]. Medication remains unproven: THC preparations did not make abstinence more likely than placebo (RR 0.98, 95% CI 0.64-1.52) [P-1C807129D4], and an 82-participant phase 2a trial of cannabidiol 400 mg found 0.48 more abstinent days per week (0.15 to 0.82) [P-4C56F6B397], which needs replication. In a separate trial dronabinol improved retention and withdrawal symptoms without improving abstinence [P-218BA30FCD]. ['P-A562C397C4', 'P-1C807129D4', 'P-4C56F6B397', 'P-218BA30FCD']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): Of 254 surveyed papers with known geography, 98.0% are WEIRD and 158 come from the United States, so global claims rest on a narrow base. Absolute racial and ethnic gaps in justice-system treatment referral fell between 2007 and 2019, but relative gaps grew in states that legalised [P-1CEE18D66D]. Genome-wide significant loci also differed by ancestry, with 22 found in European samples and 2 each in African and East Asian samples [P-00AFE4BA7C]; unequal sample sizes may explain part of that gap. ['P-1CEE18D66D', 'P-00AFE4BA7C']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): Among 290 young adults with hazardous use, seventy-six percent said they used cannabis to reduce problems such as anxiety, sleep difficulty, pain or loneliness [P-8A33284439]. In 119 volunteers who had recovered, natural and treatment-assisted recovery were largely similar in process, and moderation was considered alongside abstinence [P-1337A55656]. The second sample was self-selected, and it is the only lived-experience paper surveyed. ['P-8A33284439', 'P-1337A55656']

### Discipline Perspectives
- **psychiatry**: Psychiatry treats CUD as a diagnosable disorder whose risk and course are shaped by potency, comorbidity and access to treatment [P-EAAB897024]. The 85 surveyed papers include 4 deep-extracted ones, averaging 21.3% biological, 48.8% psychological and 29.9% social content. | Methods: Systematic reviews and meta-analyses of trials and observational studies [P-B0AFCD5880] [P-A562C397C4]. | Blind spots: Treatment samples show severe cases, yet only a minority of people with the disorder seek help [P-B0AFCD5880]. Studies of diagnosed patients can also miss how legal pressure shapes who arrives in clinic.
- **neuroscience**: Neuroscience frames CUD as altered reward, stress and cognitive circuitry in regions rich in cannabinoid receptors [P-50E2C16AEB]. The 20 surveyed papers include 4 deep-extracted ones, averaging 82.5% biological, 11.3% psychological and 6.2% social content. | Methods: PET, structural MRI and brain stimulation trials [P-C49E0E87DF] [P-070D189844] [P-5218193927]. | Blind spots: A PET finding from 12 people per group is preliminary, and whether it reverses with abstinence is unknown [P-C49E0E87DF]. Cross-sectional scans cannot by themselves separate the effects of cannabis from earlier vulnerability.
- **genetics**: Genetics frames CUD as a partly heritable liability that overlaps with, but is not identical to, liability to cannabis use [P-88DD1D1E2C]. The 14 surveyed papers include 3 deep-extracted ones, averaging 85.0% biological, 8.3% psychological and 6.7% social content. | Methods: Genome-wide association, genetic correlation and genetically informed causal analysis [P-00AFE4BA7C] [P-A28AF3BEC8]. | Blind spots: Genetic correlation can reflect shared causes, diagnostic practice or smoking [P-00AFE4BA7C], and does not predict an individual's outcome. Law, price and policing cannot be seen in these designs.
- **psychopharmacology**: Psychopharmacology treats CUD as a dependence syndrome that might respond to agonist substitution or cannabinoid-based medication [P-218BA30FCD] [P-4C56F6B397]. The 34 surveyed papers include 6 deep-extracted ones, averaging 71.7% biological, 18.3% psychological and 10.0% social content. | Methods: Placebo-controlled trials and Cochrane review [P-1C807129D4]. | Blind spots: A focus on abstinence and withdrawal can miss gains in functioning or controlled use. Evidence was incomplete for every medication reviewed [P-1C807129D4], so failure to show benefit is not always evidence of no benefit.
- **clinical_psychology**: Clinical psychology sees CUD as a learned and motivated pattern that can change through brief intervention, CBT and motivational work [P-FE68C82F57] [P-337ED422E8]. The 22 surveyed papers include 5 deep-extracted ones, averaging 30.0% biological, 47.0% psychological and 23.0% social content. | Methods: Screening validation, latent class analysis and trials [P-C60A55FACE] [P-18359D60E4]. | Blind spots: Short-term change in use may not last, and brief-intervention evidence was rated low to very low quality [P-337ED422E8]. College and treatment samples also under-represent people outside both settings.
- **epidemiology**: Epidemiology treats CUD as a graded population risk that rises with frequency of use [P-12522E3FC0]. The 76 surveyed papers include 7 deep-extracted ones, averaging 43.6% biological, 24.3% psychological and 32.1% social content. | Methods: Cohorts, prevalence surveys and meta-analysis [P-4DE89C2B69] [P-DE853C4F52]. | Blind spots: Survey criteria are counted the same way whatever the reason for use or the local law. Cohort data were lacking to estimate disorder risk among regular users [P-4DE89C2B69], and researchers have historically assumed a single mode and product of cannabis [P-18359D60E4].
- **public_health**: Public health looks upstream to supply, potency and law, asking how regulation changes the amount of disorder [P-E523743B66]. The 6 surveyed papers include 4 deep-extracted ones, averaging 31.2% biological, 28.7% psychological and 40.1% social content. | Methods: Policy evaluation, consumer surveys and evidence review [P-E523743B66] [P-5B60D10DD5] [P-536F987DFA]. | Blind spots: Early policy studies need attention to short- versus long-term effects and to control groups [P-E523743B66]. Population averages can conceal who bears the cost of enforcement.
- **sociology**: Sociological work examines the market around the disorder: in a survey covering 351 dispensaries, few staff counselled customers about cannabis use disorder or withdrawal [P-1B949F2E53]. The 2 surveyed papers include 1 deep-extracted one, so its split of 15.0% biological, 20.0% psychological and 65.0% social describes a single study. | Methods: Survey of dispensary staff linked to state law scores [P-1B949F2E53]. | Blind spots: Staff self-report does not show what customers heard or did. One extracted paper cannot represent the sociology of cannabis, including stigma and class.
- **anthropology**: The papers classed here attend to local practice, such as blunt smoking among users surveyed by ethnographers [P-F3D7D9C768], and to care developed with Aboriginal mental health workers [P-FAFC6954A1]. The 4 surveyed papers include 2 deep-extracted ones, averaging 20.0% biological, 37.5% psychological and 42.5% social content. | Methods: Ethnographer-administered survey and a mixed-methods trial in remote communities [P-F3D7D9C768] [P-FAFC6954A1]. | Blind spots: The trial concerned mental illness, with substance dependence only a secondary measure [P-FAFC6954A1], so it says little about cannabis. Neither paper gives an extended account of what cannabis means to its users.
- **bioethics_law**: Legal scholarship treats CUD as a label with consequences, because courts may mandate treatment for people who do not meet criteria [P-3BED0F860C]. Both surveyed papers were deep-extracted (n = 2), averaging 2.5% biological, 12.5% psychological and 85.0% social content. | Methods: Policy analysis and trends in treatment referral data [P-3BED0F860C] [P-1CEE18D66D]. | Blind spots: Referral records show who was sent to treatment, not who needed it. This frame can also underplay dependence that causes harm where no legal pressure exists.
- **critical_psychiatry**: Critical work asks whether the diagnosis measures what it claims, given tobacco co-use [P-652492FA3F], and whether it expands control over some groups [P-FF6FC9C536]. The 2 surveyed papers include 1 deep-extracted one, so its split of 40.0% biological, 30.0% psychological and 30.0% social describes a single commentary. | Methods: Commentary and analysis of referral records [P-652492FA3F] [P-FF6FC9C536]. | Blind spots: Showing misuse of a diagnosis does not show that the condition is absent. The referral study covers one US state, North Carolina, and may not generalise [P-FF6FC9C536].
- **lived_experience**: People who recovered describe routes with and without treatment, and moderation as well as abstinence [P-1337A55656]. The single surveyed paper was deep-extracted, so its split of 10.0% biological, 60.0% psychological and 30.0% social describes one study. | Methods: Accounts from 119 volunteers with lifetime but not past-year CUD [P-1337A55656]. | Blind spots: Volunteers who recovered cannot speak for those who did not. No phenomenology paper was surveyed, so the experience of craving, intoxication and loss of control is barely described here.

### Theory Comparisons
- **Dose-related substance dependence model** [mainstream_consensus]: CUD is a graded disorder of impaired control that becomes more likely as frequency, quantity and potency of cannabis use rise [P-12522E3FC0] [P-5B60D10DD5]. | Evidence: Dose-response findings [P-12522E3FC0], THC quantity data [P-5B60D10DD5] and a potency review [P-EAAB897024] point the same way. The frequency evidence draws on two main source studies, and standardised exposure measures are still needed [P-EAAB897024]. | Mainstream: This is the working model behind screening and treatment. It must also explain why about a third of daily consumers did not meet criteria [P-5B60D10DD5].
- **Shared-liability model** [active_debate]: Some of the link between cannabis, CUD and other mental disorders reflects common vulnerability, not only effects of the drug [P-88DD1D1E2C]. | Evidence: Genetic correlations with schizophrenia, ADHD and depression [P-88DD1D1E2C] and pleiotropy with major depression [P-A28AF3BEC8] support shared liability. A sibling-pair analysis found evidence for both causal and graded liability effects on brain structure [P-070D189844], so the two accounts are not exclusive. | Mainstream: Mainstream reviews still report that higher-potency use is associated with psychosis risk [P-EAAB897024]. Neither genetic correlation nor observational association settles how much of that link is causal.
- **Withdrawal as a core physiological feature** [mainstream_consensus]: Stopping heavy use produces a real, recognisable withdrawal syndrome that can drive relapse and belongs in the diagnosis [P-1B962D4DE4] [P-9F04F3E7CD]. | Evidence: Lifetime withdrawal was reported by 42.4% of non-treatment-seeking smokers [P-1B962D4DE4], and one study supports the validity of the DSM-5 proposal while questioning its symptom list and threshold [P-D992C1F8B2]. Prevalence ranges widely by setting [P-DE853C4F52], and tobacco may confound it [P-652492FA3F]. | Mainstream: The case for inclusion in DSM-5 was argued openly in 2011 [P-680104344E]. Debate now concerns thresholds more than existence.
- **Self-medication account** [active_debate]: Many people use cannabis to relieve anxiety, poor sleep, pain or low mood, so apparent disorder may partly express an unmet need [P-8A33284439]. | Evidence: Self-reported motives among 290 young adults were common [P-8A33284439], but motives do not show that cannabis relieves the problem. Observational data associate cannabis use with increased depressive and manic symptoms [P-536F987DFA]. | Mainstream: Reviewers find that trials do not support cannabis for most promoted conditions, and that 29% of medical users met criteria for CUD in one meta-analysis [P-E47036A908]. Clinicians can still take the underlying complaint seriously.
- **Net-widening and social control critique** [heterodox_minority]: Legal and institutional pressure enlarges the diagnosed population, drawing in people with few cannabis problems, especially those who are racially marginalised [P-FF6FC9C536] [P-3BED0F860C]. | Evidence: Support comes from referral data in North Carolina [P-FF6FC9C536] and policy analysis [P-3BED0F860C], with the criminal legal system also identified as a driver of treatment disparities [P-1133FEF097]. The evidence is mostly from the United States and does not measure the true rate of misdiagnosis. | Mainstream: Clinical researchers stress the opposite problem, describing CUD as underrecognised and largely untreated [P-F839E61FF9]. Both can hold if courts over-refer some people while clinics miss others.
- **Recovery through moderation or without treatment** [active_debate]: People can recover from CUD without formal treatment, and some do so through moderation instead of abstinence [P-1337A55656]. | Evidence: In 119 recovered volunteers, natural and assisted recoveries were largely similar in process [P-1337A55656]. The sample was self-selected and the design cannot show how often either route succeeds. | Mainstream: Reviews note that trials use varied outcome measures [P-42997E6E2B] and that enduring abstinence is uncommon after treatment [P-FE68C82F57], which gives reduced use some clinical relevance.
