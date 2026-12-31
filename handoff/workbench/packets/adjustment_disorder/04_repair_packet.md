# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`adjustment_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/adjustment_disorder/04_hub_revised.json`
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
      "claim": "factor analysis supported the construct validity of the resulting questionnaire, though its authors advise against clinical use before validation with interviews [P-27A6EF7F54]",
      "cited_paper_id": "P-27A6EF7F54",
      "verdict": "supported",
      "note": "Both the confirmatory factor analysis and the authors' warning match the digest. The overview repeats only the first half, so a reader who stops there misses the warning."
    },
    {
      "module_id": "nosology_heterogeneity",
      "claim": "latent classes in one survey reflected low, mild and moderate-to-severe symptoms [P-1AC77FB57A]",
      "cited_paper_id": "P-1AC77FB57A",
      "verdict": "overstated",
      "note": "The classes are described correctly but offered as evidence that adjustment disorder is a milder point on a continuum with other disorders. They grade adjustment disorder symptoms only, and the authors read them as supporting a uni-faceted concept, not continuity with depression."
    },
    {
      "module_id": "lived_experience_epistemic",
      "claim": "In another study, 16 patients described preoccupations that seemed to overlap with rumination and worry [P-2D3FDAE94D], which supports the ICD-11 focus on preoccupation while questioning how specific it is.",
      "cited_paper_id": "P-2D3FDAE94D",
      "verdict": "overstated",
      "note": "The overlap finding matches. The study was designed to explore the two ICD-11 core symptoms, so finding preoccupation cannot count as support for the ICD-11 focus. The hub's own lived-experience perspective makes this point, which contradicts the takeaway."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "Problem solving therapy shortened time to partial return to work versus non-guideline care (MD -17.00 days; 95% CI -26.48 to -7.52), while CBT did not significantly do so versus no treatment (MD -8.78 days; 95% CI -23.26 to 5.71) in a low-powered analysis [P-BC3A83FB33].",
      "cited_paper_id": "P-BC3A83FB33",
      "verdict": "partially_supported",
      "note": "All figures match, but the same review found no significant effect of problem solving therapy on full return to work (MD -17.73; 95% CI -37.35 to 1.90), which the draft leaves out. Only the favourable outcome is reported."
    },
    {
      "module_id": "historical_trajectory",
      "claim": "Prognosis is also less benign than the idea of a passing reaction suggests, because many patients keep the diagnosis or receive another one months to years later [P-A2FCB5A524].",
      "cited_paper_id": "P-A2FCB5A524",
      "verdict": "partially_supported",
      "note": "The persistence finding matches. The same review also says adjustment disorder appears to progress as a milder disorder than others, that results on suicidality and occupational impairment were mixed, and that most studies had moderate risk of bias; the overview gives none of this."
    },
    {
      "module_id": "nosology_heterogeneity",
      "claim": "in a Polish pandemic survey 49% reported increased symptoms, but 14% met criteria after co-occurring symptoms were excluded [P-6D7CD28E87]",
      "cited_paper_id": "P-6D7CD28E87",
      "verdict": "supported",
      "note": "Both percentages and the reason for the drop match. This is a sound illustration of how exclusion rules drive prevalence."
    },
    {
      "module_id": "interdisciplinary_interfaces",
      "claim": "A review reports a strong association with suicidal behaviours in medical settings, but most of its studies were retrospective chart reviews [P-26B4D3E1D8].",
      "cited_paper_id": "P-26B4D3E1D8",
      "verdict": "supported",
      "note": "Association and design weakness both match. The 9.8% to 100% range of adjustment disorder prevalence across studies would show the reader how unstable this evidence is."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "Probable adjustment disorder was more common in Lithuanian (11.7%) than Japanese (6.9%) adolescents [P-796A7E71D8]",
      "cited_paper_id": "P-796A7E71D8",
      "verdict": "supported",
      "note": "Percentages match and 'probable' is kept. These are screening-scale results (ADNM-8), so the gap may reflect how the scale works in each language as well as true differences."
    }
  ],
  "disciplinary_balance_score": 85,
  "disciplinary_balance_note": "All extracted disciplines receive a perspective, the absence of history, bioethics/law and critical psychiatry is disclosed, and the draft honestly says that its anthropology papers are questionnaire studies and not ethnography. The weak spots are a null neuroimaging study left out of the brain discussion and an edited volume on the concept's history and philosophy that is never mentioned.",
  "fringe_fairness_score": 87,
  "fringe_fairness_note": "The pathologised-adaptation critique gets a charitable statement, its conceptual limits and a clinician reply, and the brain-signature claim is properly marked as a minority hypothesis. The continuum theory is helped along by latent-class evidence that does not bear on it.",
  "tier_consistency_score": 83,
  "tier_consistency_note": "The indices, cohesion figures, WEIRD share and biopsychosocial splits I checked match the analytics, with n = 44 stated. The lived-experience takeaway contradicts the lived-experience perspective about what the 16-patient study can show, and the overview is more one-sided on prognosis than its source.",
  "flagged_caveats": [
    "Overstated claim, continuum theory (evidence). Replace 'Transitions to more severe states are not uncommon [P-A2FCB5A524], and latent classes in one survey reflected low, mild and moderate-to-severe symptoms [P-1AC77FB57A].' with 'Transitions to more severe states are not uncommon [P-A2FCB5A524]. Latent classes in one survey reflected low, mild and moderate-to-severe adjustment symptoms, which suggests graded severity within the condition but does not test continuity with depression [P-1AC77FB57A].'",
    "Overstated claim, lived_experience_epistemic. Replace 'which supports the ICD-11 focus on preoccupation while questioning how specific it is.' with 'which raises doubt about how specific preoccupation is; because the study was built around the ICD-11 core symptoms, it cannot independently confirm them.'",
    "Partially supported claim, treatment_landscape. After '(MD -17.00 days; 95% CI -26.48 to -7.52)' add 'but not significantly to full return (MD -17.73 days; 95% CI -37.35 to 1.90)'.",
    "Partially supported claim, overview. Replace 'because many patients keep the diagnosis or receive another one months to years later [P-A2FCB5A524].' with 'because many patients keep the diagnosis or receive another one months to years later, although the same review describes a generally milder course than other disorders and mostly moderate risk of bias [P-A2FCB5A524].'",
    "Omitted null result: in 157 postpartum women scanned within 6 days of childbirth, no brain differences were found between those who later developed adjustment disorder (n = 19), postpartum depression or neither [P-3D887D50A5]. The study is not cited. Add it to the neurobiological distinctness theory, which now lists two positive studies and one null.",
    "Uncited statement, overview. Replace 'so the strongest objections to the category appear mostly through psychiatry's own critics.' with 'so the main objections to the category come from the few philosophy-of-psychiatry papers [P-BAB3039A94] [P-2ABC51C905].' Both critiques used in the hub are classed under philosophy of psychiatry.",
    "History: the statement that no history-of-psychiatry paper was surveyed matches the discipline counts, but the analytics also list 3 surveyed papers of historical type, and an edited volume with chapters on the concept's history is in the digest [P-D69B030DDB]. The gap should be described as one of classification and depth.",
    "Psychiatry blind spots: 'Because the diagnosis often gives way to others' is uncited and stronger than the source, which says transitions are not uncommon [P-A2FCB5A524]. Change 'often' to 'sometimes'.",
    "The odds ratio of 2.45 for COVID-19 stressors is given without its interval (95% CI 1.27-4.72) [P-8CA8021477]. Add it, since the interval is wide."
  ],
  "limitations": [
    "Same-model audit: the packet names claude-opus-5-6 as drafter of this hub, and the auditor is also a Claude model. The queue lists Gemini as author, but the cross-model independence the workflow intends was not achieved.",
    "Claims were checked against the digest only, not the original papers. Just 2 of the 44 deep extractions used full text.",
    "Three extracted papers are citation-level records with no findings [P-518FE2AF0A] [P-5552647A5F] [P-E27F424A7A], and the job-loss study gives no results in the available text [P-F71A996494].",
    "Several entries rest on scout-written summaries and not the authors' own words, including the etifoxine trial, the drug review, the 16-patient study and the tautology critique [P-A181C99A0D] [P-540321F886] [P-2D3FDAE94D] [P-2ABC51C905].",
    "Many prevalence figures come from pandemic-era online questionnaires and describe probable cases, so they should not be read as clinical prevalence."
  ]
}
```

---

## Prior Executive Hub Draft (`02_hub_draft.json`)
```json
{
  "model_used": "claude-opus-5-6",
  "revision_count": 0,
  "overview_md": "Adjustment disorder is widely diagnosed and thinly understood. Reviewers describe it as a very common diagnosis for which data about its \"rightful clinical entity\" are lacking [P-CA39C87CD6], and as one that has drawn little academic attention but substantial criticism [P-7E327201C3]. This hub surveys 294 papers, of which 44 were deep-extracted. The corpus-derived Validity Index is 72.2 and the Controversy Index 65.2. Both summarise this literature and are not measures of whether the disorder is real.\n\nThe central problem is a boundary on two sides. On one side lies ordinary distress: critics warn that neglecting context may pathologise normal adaptive processes [P-BAB3039A94], and that excluding \"normal\" stress responses by definition is tautological [P-2ABC51C905]. On the other lies depression. ICD-11 was presented as defining the disorder by explicit symptom groups for the first time, unlike DSM-5 [P-7E327201C3], and a questionnaire built on that definition shows construct validity [P-27A6EF7F54]. Yet rates still depend on exclusion rules: probable adjustment disorder among Taiwanese students fell to 1.96% once probable depression was excluded [P-E74E4E09C4]. Clinicians interviewed about the category nonetheless defended it as a possible safeguard against overdiagnosing depression [P-1FB8333CFE].\n\nAcross the 44 deep-extracted papers, framing averages 30.7% biological, 39.6% psychological and 29.7% social. The balance shifts by approach: the 20 biological-approach papers average 50.4% biological content, and the 9 social-approach papers average 11.7%. Social exposure is prominent in the surveys, which link the disorder to job-related and health-related stressors [P-F02857D25E]. Brain findings are preliminary, with a grey-matter difference in 25 patients [P-223A675A5A] and no significant hippocampal subfield differences between stress-related disorders in soldiers [P-5C3E7BE103]. Discipline-level citation cohesion is 67.8 and approach-level cohesion 50.0.\n\nTreatment evidence has not caught up with clinical use: a review of 29 studies rated the evidence for positive effects as low to very low [P-7EF895085C]. Prognosis is also less benign than the idea of a passing reaction suggests, because many patients keep the diagnosis or receive another one months to years later [P-A2FCB5A524]. Of 250 papers with known geography, 83.6% are WEIRD. No history of psychiatry, bioethics or law, or critical psychiatry paper was surveyed, so the strongest objections to the category appear mostly through psychiatry's own critics. First-person evidence is equally narrow. In one study, four patients who had been diagnosed with both conditions distinguished adjustment disorder, with hope preserved, from the shutdown of major depression [P-BFAC08DE48].",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "ICD-11's explicit symptom groups gave researchers something testable [P-7E327201C3], and factor analysis supported the construct validity of the resulting questionnaire, though its authors advise against clinical use before validation with interviews [P-27A6EF7F54]. In a German sample, a six-factor model fitted best but the factors were highly correlated and not distinguishable [P-1AC77FB57A]. The Validity Index of 72.2 is a corpus-derived indicator, not proof of a distinct entity.",
      "citations": [
        "P-7E327201C3",
        "P-27A6EF7F54",
        "P-1AC77FB57A"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "The main dispute is where adaptation ends and disorder begins: one author finds little to guide the distinction [P-2ABC51C905], and others warn of pathologising normal adaptive processes [P-BAB3039A94]. Interviewed psychiatrists and psychologists saw the same risk but argued that the label could also protect against overdiagnosis of depression and overuse of antidepressants [P-1FB8333CFE]. The corpus-derived Controversy Index is 65.2.",
      "citations": [
        "P-2ABC51C905",
        "P-BAB3039A94",
        "P-1FB8333CFE"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "Over the 44 deep-extracted papers, framing averages 30.7% biological, 39.6% psychological and 29.7% social, which describes emphasis in the papers and not causal shares. In a UK survey, cumulative COVID-19-related stressful events were associated with probable ICD-11 adjustment disorder (OR 2.45) [P-8CA8021477]; among adolescents, socioeconomic status, loneliness and resilience were also associated [P-796A7E71D8]. Biological signals come from small comparisons, such as lower grey-matter volume in 25 patients [P-223A675A5A].",
      "citations": [
        "P-8CA8021477",
        "P-796A7E71D8",
        "P-223A675A5A"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "The condition was formerly called transient situational disturbance and has been presented as a maladaptive but temporary reaction [P-BF89007B5C]. Follow-up complicates the word 'temporary': across 31 studies, many patients kept the diagnosis or received another months to years later [P-A2FCB5A524]. No history-of-psychiatry paper was surveyed and no deep-extracted paper predates 2000, so this corpus cannot trace the older shift in framing.",
      "citations": [
        "P-BF89007B5C",
        "P-A2FCB5A524"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "General medicine is the clearest interface: interview-based prevalence was 19.4% (95% CI 14.5-24.8) in oncology and haematology [P-4A593DC2EB] and 6.9% (95% CI 4.6 to 9.7%) after stroke [P-99070AC00B]. A review reports a strong association with suicidal behaviours in medical settings, but most of its studies were retrospective chart reviews [P-26B4D3E1D8]. The diagnosis also enters legal damage claims, where assessors must separate exaggeration from fabrication [P-4254253AD2].",
      "citations": [
        "P-4A593DC2EB",
        "P-99070AC00B",
        "P-26B4D3E1D8",
        "P-4254253AD2"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 23 were coded as mainstream consensus and 21 as active debate, with none coded as fringe. Doubt about the category therefore sits inside the main literature, where authors both call it a diagnosis whose time has come [P-7E327201C3] and fault the way DSM-IV and ICD-10 defined it [P-BAB3039A94]. One paper that uses the phrase 'adjustment disorder' for monoaminergic neurons is a model of depression and is not evidence about this diagnosis [P-79DC91584B].",
      "citations": [
        "P-7E327201C3",
        "P-BAB3039A94",
        "P-79DC91584B"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "Exclusion rules change who counts: in a Polish pandemic survey 49% reported increased symptoms, but 14% met criteria after co-occurring symptoms were excluded [P-6D7CD28E87]. The ICD-11 questionnaire correlated strongly with depression, anxiety and posttraumatic stress [P-27A6EF7F54]. Subtypes have been criticised for lacking operational clarity [P-BAB3039A94], and Swedish exhaustion disorder shows more severe symptoms than adjustment disorder in every domain measured [P-6AB6BF8468].",
      "citations": [
        "P-6D7CD28E87",
        "P-27A6EF7F54",
        "P-BAB3039A94",
        "P-6AB6BF8468"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "Much of the prevalence work rests on self-report and probable cases, as in the 18.2% figure from eleven European countries [P-31C080E74E]. Only three studies in a review of suicidal behaviour used structured diagnostic instruments [P-26B4D3E1D8], and most studies in a large prognosis review had a moderate risk of bias [P-A2FCB5A524]. Just 2 of the 44 deep extractions used full text, so methodological detail is limited here too.",
      "citations": [
        "P-31C080E74E",
        "P-26B4D3E1D8",
        "P-A2FCB5A524"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "Most tested psychological therapies include CBT components, but evidence for all treatments was ranked low to very low by GRADE [P-7EF895085C]. Problem solving therapy shortened time to partial return to work versus non-guideline care (MD -17.00 days; 95% CI -26.48 to -7.52), while CBT did not significantly do so versus no treatment (MD -8.78 days; 95% CI -23.26 to 5.71) in a low-powered analysis [P-BC3A83FB33]. One review says antidepressants are not properly supported and should be avoided [P-CA39C87CD6]; a trial favoured etifoxine over alprazolam but had no placebo group [P-A181C99A0D].",
      "citations": [
        "P-7EF895085C",
        "P-BC3A83FB33",
        "P-CA39C87CD6",
        "P-A181C99A0D"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "Probable adjustment disorder was more common in Lithuanian (11.7%) than Japanese (6.9%) adolescents [P-796A7E71D8], and the ICD-11 symptom structure was coherent across three African countries, though replication elsewhere is called for [P-131C834C0A]. Among Lithuanian adults with recent stressors, 16.5% met ICD-11 criteria [P-F02857D25E]. Of 250 surveyed papers with known geography, 83.6% are WEIRD and only 3 come from Sub-Saharan Africa.",
      "citations": [
        "P-796A7E71D8",
        "P-131C834C0A",
        "P-F02857D25E"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "Four patients who had been diagnosed with both conditions described adjustment disorder as a dynamic reaction with hope preserved, in contrast with the generalized shutdown of major depression [P-BFAC08DE48]. In another study, 16 patients described preoccupations that seemed to overlap with rumination and worry [P-2D3FDAE94D], which supports the ICD-11 focus on preoccupation while questioning how specific it is. These samples are small and clinical, so they say little about people who recover without care.",
      "citations": [
        "P-BFAC08DE48",
        "P-2D3FDAE94D"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry treats adjustment disorder as a stress-related diagnosis that needs clearer criteria and better separation from depression and normal distress [P-7E327201C3]. The 131 surveyed papers include 11 deep-extracted ones, averaging 24.0% biological, 45.3% psychological and 30.7% social content.",
      "primary_methods": "Population surveys using ICD-11 criteria, factor analysis and systematic review [P-1AC77FB57A] [P-27A6EF7F54] [P-A2FCB5A524].",
      "blind_spots": "Refining symptom criteria does not settle whether a proportionate reaction to a bad situation is a disorder. Because the diagnosis often gives way to others, its own course is easily lost from follow-up.",
      "key_citations": [
        "P-7E327201C3",
        "P-1AC77FB57A",
        "P-27A6EF7F54",
        "P-A2FCB5A524",
        "P-CA39C87CD6",
        "P-26B4D3E1D8"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience looks for biological markers separating adjustment disorder from health or from other stress-related conditions [P-223A675A5A] [P-5C3E7BE103]. The 17 surveyed papers include 5 deep-extracted ones, averaging 84.0% biological, 11.8% psychological and 4.2% social content.",
      "primary_methods": "Cross-sectional structural and resting-state MRI, and cerebrospinal fluid assays [P-026CB2638B] [P-DC72952845].",
      "blind_spots": "The stressor that defines the condition is nearly invisible in a scan. Groups are small, two studies sampled soldiers or new recruits [P-5C3E7BE103] [P-026CB2638B], and in some papers adjustment disorder is only a comparison group.",
      "key_citations": [
        "P-223A675A5A",
        "P-5C3E7BE103",
        "P-026CB2638B",
        "P-DC72952845",
        "P-3D887D50A5"
      ]
    },
    {
      "discipline": "psychopharmacology",
      "framing": "Psychopharmacology asks whether short-term drug treatment relieves adjustment disorder with anxiety, with etifoxine compared against benzodiazepines [P-A181C99A0D] [P-518FE2AF0A]. The 16 surveyed papers include 4 deep-extracted ones, averaging 81.2% biological, 13.5% psychological and 5.3% social content, and one of those models depression instead [P-79DC91584B].",
      "primary_methods": "Active-comparator trials and narrative review [P-540321F886].",
      "blind_spots": "Without placebo arms, drug benefit cannot be separated from natural recovery [P-A181C99A0D]. The frame rarely asks whether the stressor itself could be changed.",
      "key_citations": [
        "P-A181C99A0D",
        "P-518FE2AF0A",
        "P-79DC91584B",
        "P-540321F886"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology sees a failure to adapt that can be helped by structured therapy, and studies how it responds to events such as pandemics and job loss [P-39F277658B] [P-F71A996494]. The 40 surveyed papers include 7 deep-extracted ones, averaging 15.7% biological, 50.7% psychological and 33.6% social content.",
      "primary_methods": "Treatment reviews, symptom surveys and psychometric assessment [P-7EF895085C] [P-4254253AD2].",
      "blind_spots": "Focusing on coping can leave the cause of distress, such as unemployment, untouched. Reviews that pool several disorders may report no separate result for adjustment disorder [P-4E2D010383].",
      "key_citations": [
        "P-39F277658B",
        "P-F71A996494",
        "P-7EF895085C",
        "P-4254253AD2",
        "P-4E2D010383",
        "P-6D7CD28E87"
      ]
    },
    {
      "discipline": "developmental_psychology",
      "framing": "Developmental work studies adjustment disorder in adolescents and links it to cumulative stressors, loneliness and social support [P-796A7E71D8]. The 8 surveyed papers include 2 deep-extracted ones, averaging 12.5% biological, 45.0% psychological and 42.5% social content.",
      "primary_methods": "Cross-national school-age surveys and clinical samples of adolescents [P-796A7E71D8] [P-E27F424A7A].",
      "blind_spots": "Cross-sectional questionnaires cannot show whether distress resolves as young people mature. With two extracted papers, one known only at citation level, coverage is sparse.",
      "key_citations": [
        "P-796A7E71D8",
        "P-E27F424A7A"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology measures how often distress follows named stressors, with self-reported probable adjustment disorder at 18.2% across eleven European countries during the pandemic [P-31C080E74E]. The 57 surveyed papers include 6 deep-extracted ones, averaging 11.7% biological, 39.2% psychological and 49.1% social content.",
      "primary_methods": "Large online or representative surveys, brief screening scales and meta-analysis [P-6F6EE08E10] [P-4A593DC2EB].",
      "blind_spots": "Screening scales count probable cases and may absorb normal reactions to abnormal events. Cross-sectional surveys [P-8CA8021477] cannot establish that a stressor caused the symptoms.",
      "key_citations": [
        "P-31C080E74E",
        "P-6F6EE08E10",
        "P-4A593DC2EB",
        "P-8CA8021477",
        "P-F69396B524",
        "P-F02857D25E"
      ]
    },
    {
      "discipline": "public_health",
      "framing": "Public health treats adjustment disorder as a matter of managing stress in organised settings such as military deployment [P-5552647A5F]. The 9 surveyed papers include 1 deep-extracted one, so its split of 20.0% biological, 40.0% psychological and 40.0% social describes a single review.",
      "primary_methods": "Service-oriented review of management in deployed personnel [P-5552647A5F].",
      "blind_spots": "An institutional focus on fitness and return to duty may leave the person's own goals in the background. The one extracted review was available only as a citation, so its findings are unknown here.",
      "key_citations": [
        "P-5552647A5F"
      ]
    },
    {
      "discipline": "anthropology",
      "framing": "The two papers classed here test whether the ICD-11 concept holds across cultures, in three African countries [P-131C834C0A] and among Taiwanese students [P-E74E4E09C4]. Both surveyed papers were deep-extracted (n = 2), averaging 7.5% biological, 55.0% psychological and 37.5% social content.",
      "primary_methods": "Translated questionnaires and network analysis of symptoms, not ethnography [P-131C834C0A] [P-E74E4E09C4].",
      "blind_spots": "Testing an imported scale can confirm that its items hang together while missing local idioms of distress. No ethnographic study appears in this corpus.",
      "key_citations": [
        "P-131C834C0A",
        "P-E74E4E09C4"
      ]
    },
    {
      "discipline": "philosophy_of_psychiatry",
      "framing": "Philosophical work asks what makes a stress reaction disordered when the usual exclusion of normal responses is described as tautological [P-2ABC51C905]. The 4 surveyed papers include 3 deep-extracted ones, averaging 27.7% biological, 35.3% psychological and 37.0% social content.",
      "primary_methods": "Conceptual analysis of definitions, clinical significance and context [P-BAB3039A94] [P-9ACA0F51E7].",
      "blind_spots": "Showing that a definition is weak does not show what should replace it or how people in distress should reach care. The most general source is not about adjustment disorder specifically [P-9ACA0F51E7].",
      "key_citations": [
        "P-2ABC51C905",
        "P-BAB3039A94",
        "P-9ACA0F51E7"
      ]
    },
    {
      "discipline": "phenomenology",
      "framing": "Phenomenological work compares how adjustment disorder and major depression feel from inside, and how clinicians recognise the difference [P-BFAC08DE48] [P-1FB8333CFE]. Both surveyed papers were deep-extracted (n = 2), averaging 7.5% biological, 60.0% psychological and 32.5% social content.",
      "primary_methods": "In-depth interviews and grounded theory [P-BFAC08DE48] [P-1FB8333CFE].",
      "blind_spots": "Four patients [P-BFAC08DE48] cannot establish a reliable diagnostic boundary. Participants who already hold both labels may describe the difference in terms learned from clinicians.",
      "key_citations": [
        "P-BFAC08DE48",
        "P-1FB8333CFE"
      ]
    },
    {
      "discipline": "lived_experience",
      "framing": "Patients' accounts describe preoccupation as tied to negative emotion and hard to separate from worry and rumination [P-2D3FDAE94D]. The single surveyed paper was deep-extracted, so its split of 5.0% biological, 75.0% psychological and 20.0% social describes one study.",
      "primary_methods": "Qualitative interviews with 16 patients [P-2D3FDAE94D].",
      "blind_spots": "The study was organised around ICD-11 core symptoms, so it is not a patient-led account of the diagnosis. One surveyed sociology paper on sick leave was not deep-extracted and was not limited to adjustment disorder [P-0E91D41338].",
      "key_citations": [
        "P-2D3FDAE94D",
        "P-0E91D41338"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "ICD-11 stress-response model",
      "tier": "mainstream_consensus",
      "core_claim": "Adjustment disorder is a distinct reaction to an identifiable stressor, marked by preoccupation and failure to adapt [P-2D3FDAE94D].",
      "evidence_status": "The definition offers explicit symptom groups [P-7E327201C3] and a questionnaire with support for construct validity [P-27A6EF7F54]. Its symptom factors were highly correlated in a German sample [P-1AC77FB57A], and preoccupation appears to overlap with worry and rumination [P-2D3FDAE94D].",
      "mainstream_response": "Many researchers have adopted it, but they ask for validation against clinical interviews [P-27A6EF7F54] and for study of how well ICD-11 and DSM-5 concepts agree [P-7E327201C3].",
      "citations": [
        "P-2D3FDAE94D",
        "P-7E327201C3",
        "P-27A6EF7F54",
        "P-1AC77FB57A"
      ]
    },
    {
      "theory_name": "Pathologised-adaptation critique",
      "tier": "active_debate",
      "core_claim": "The diagnosis risks turning ordinary human adaptation into illness, because its definition gives too little weight to context [P-BAB3039A94].",
      "evidence_status": "The critique is conceptual, resting on an inadequate clinical significance criterion [P-BAB3039A94] and on the claim that excluding normal responses is tautological [P-2ABC51C905]. It does not show how often misdiagnosis occurs.",
      "mainstream_response": "Clinicians acknowledge the risk but argue that the label may also prevent overdiagnosis of depression and unnecessary antidepressants [P-1FB8333CFE]. The critics cited here seek better criteria.",
      "citations": [
        "P-BAB3039A94",
        "P-2ABC51C905",
        "P-1FB8333CFE"
      ]
    },
    {
      "theory_name": "Milder point on a continuum with other disorders",
      "tier": "active_debate",
      "core_claim": "Adjustment disorder may be a milder or earlier form of distress that shades into depression and other conditions, not a separate kind [P-A2FCB5A524].",
      "evidence_status": "Transitions to more severe states are not uncommon [P-A2FCB5A524], and latent classes in one survey reflected low, mild and moderate-to-severe symptoms [P-1AC77FB57A]. Against this, four patients described qualitative differences from depression [P-BFAC08DE48], and suicidal patients with major depression had lower CSF orexin-A than those with adjustment disorder or dysthymia [P-DC72952845].",
      "mainstream_response": "Clinicians in one study rejected the 'wastebasket' reading and argued for rank equal to major depressive episode [P-1FB8333CFE]. Longitudinal data with structured interviews would be needed to decide.",
      "citations": [
        "P-A2FCB5A524",
        "P-1AC77FB57A",
        "P-BFAC08DE48",
        "P-DC72952845",
        "P-1FB8333CFE"
      ]
    },
    {
      "theory_name": "Social-stressor and resources model",
      "tier": "mainstream_consensus",
      "core_claim": "Adjustment disorder arises where stressors outrun a person's material and social resources [P-31C080E74E] [P-796A7E71D8].",
      "evidence_status": "Surveys associate symptoms with job and health stressors [P-F02857D25E], housing difficulties [P-31C080E74E], and cumulative stress and loneliness [P-796A7E71D8]. These are cross-sectional associations, mostly from self-report.",
      "mainstream_response": "The role of stressors is built into the diagnosis, yet treatment research mostly tests therapies and drugs for individuals [P-7EF895085C]. Return-to-work trials are a partial exception [P-BC3A83FB33].",
      "citations": [
        "P-31C080E74E",
        "P-796A7E71D8",
        "P-F02857D25E",
        "P-7EF895085C",
        "P-BC3A83FB33"
      ]
    },
    {
      "theory_name": "Neurobiological distinctness hypothesis",
      "tier": "heterodox_minority",
      "core_claim": "Adjustment disorder has its own brain signature, which would count against the view that it is a non-specific or residual label [P-223A675A5A].",
      "evidence_status": "Support comes from structural differences in 25 patients [P-223A675A5A] and resting-state differences in 31 new recruits [P-026CB2638B]. Another study found no significant hippocampal subfield differences between stress-related disorders [P-5C3E7BE103]; the measures differ, so it neither refutes nor confirms the first two.",
      "mainstream_response": "Reviewers list biological underpinnings as a question for future research [P-7E327201C3], and no biomarker is supported for clinical use in this corpus.",
      "citations": [
        "P-223A675A5A",
        "P-026CB2638B",
        "P-5C3E7BE103",
        "P-7E327201C3"
      ]
    },
    {
      "theory_name": "Transient situational disturbance",
      "tier": "historical",
      "core_claim": "The older concept described a maladaptive but temporary reaction to circumstances, expected to pass [P-BF89007B5C].",
      "evidence_status": "The label is reported in a later clinical work, not in a dedicated historical study [P-BF89007B5C]. Evidence that many patients keep the diagnosis or receive another one weakens the assumption of brief duration [P-A2FCB5A524].",
      "mainstream_response": "The current category keeps the link to a stressor but has moved toward explicit symptoms in ICD-11 [P-7E327201C3].",
      "citations": [
        "P-BF89007B5C",
        "P-A2FCB5A524",
        "P-7E327201C3"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Adjustment Disorder (`adjustment_disorder`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 294 | Deep Extracted: 44 | Research Depth: 92.2/100 (Comprehensive)
- Mechanical Gate: citations 223/223 (100.0%), verbatim quotes 42/42 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 294, "extracted_papers": 44, "extracted_full_text_count": 2, "full_text_count": 20, "abstract_only_count": 274, "metadata_only_count": 0, "full_text_pct": 6.8, "total_citations": 23649, "median_citations": 42.0, "median_sample_size": 753, "empirical_with_sample_n": 23, "year_min": 1981, "year_max": 2026, "unclassified_reference_edges": 130, "bps_framing_divergence": 58.7, "extracted_evidence_pyramid": {"review_or_commentary": 7, "rct": 2, "epidemiological_cohort": 16, "qualitative": 3, "philosophical_conceptual": 3, "systematic_review": 5, "meta_analysis": 4, "neuroimaging": 4}}, "approach_counts_surveyed": {"biological": 169, "psychological": 49, "social": 69, "philosophical": 7}, "discipline_counts_surveyed": {"psychiatry": 131, "neuroscience": 17, "genetics": 5, "psychopharmacology": 16, "clinical_psychology": 40, "cognitive_psychology": 1, "developmental_psychology": 8, "epidemiology": 57, "public_health": 9, "sociology": 1, "anthropology": 2, "history_of_psychiatry": 0, "philosophy_of_psychiatry": 4, "phenomenology": 2, "bioethics_law": 0, "critical_psychiatry": 0, "lived_experience": 1}, "cross_discipline_cohesion_score": 67.8, "cross_discipline_resolved_links": 180, "approach_cohesion_score": 50.0, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.385, "neuroscience": 0.615, "genetics": 0.154, "psychopharmacology": 0.219, "clinical_psychology": 0.0, "epidemiology": 0.529, "public_health": 0.438, "anthropology": 0.0}, "strongest_citation_bridges": [{"source_discipline": "psychiatry", "target_discipline": "clinical_psychology", "citation_share": 0.246, "count": 16}, {"source_discipline": "psychopharmacology", "target_discipline": "psychiatry", "citation_share": 0.406, "count": 13}, {"source_discipline": "clinical_psychology", "target_discipline": "psychiatry", "citation_share": 1.0, "count": 9}, {"source_discipline": "psychopharmacology", "target_discipline": "public_health", "citation_share": 0.25, "count": 8}, {"source_discipline": "anthropology", "target_discipline": "clinical_psychology", "citation_share": 0.467, "count": 7}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 294 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"biological": 20, "social": 9, "psychological": 9, "philosophical": 6}, "bps_n_by_discipline": {"psychopharmacology": 4, "anthropology": 2, "developmental_psychology": 2, "lived_experience": 1, "philosophy_of_psychiatry": 3, "clinical_psychology": 7, "psychiatry": 11, "public_health": 1, "phenomenology": 2, "neuroscience": 5, "epidemiology": 6}, "bps_n_by_era": {"2015–Present": 35, "2000–2014": 9}, "bps_overall": {"bio": 0.307, "psycho": 0.396, "social": 0.297}, "bps_by_approach": {"biological": {"bio": 0.504, "psycho": 0.305, "social": 0.191}, "psychological": {"bio": 0.15, "psycho": 0.494, "social": 0.356}, "social": {"bio": 0.117, "psycho": 0.428, "social": 0.455}, "philosophical": {"bio": 0.172, "psycho": 0.502, "social": 0.326}}, "bps_by_discipline": {"psychopharmacology": {"bio": 0.812, "psycho": 0.135, "social": 0.053}, "anthropology": {"bio": 0.075, "psycho": 0.55, "social": 0.375}, "developmental_psychology": {"bio": 0.125, "psycho": 0.45, "social": 0.425}, "lived_experience": {"bio": 0.05, "psycho": 0.75, "social": 0.2}, "philosophy_of_psychiatry": {"bio": 0.277, "psycho": 0.353, "social": 0.37}, "clinical_psychology": {"bio": 0.157, "psycho": 0.507, "social": 0.336}, "psychiatry": {"bio": 0.24, "psycho": 0.453, "social": 0.307}, "public_health": {"bio": 0.2, "psycho": 0.4, "social": 0.4}, "phenomenology": {"bio": 0.075, "psycho": 0.6, "social": 0.325}, "neuroscience": {"bio": 0.84, "psycho": 0.118, "social": 0.042}, "epidemiology": {"bio": 0.117, "psycho": 0.392, "social": 0.491}}, "bps_by_era": {"2000–2014": {"bio": 0.444, "psycho": 0.314, "social": 0.242}, "2015–Present": {"bio": 0.272, "psycho": 0.417, "social": 0.311}}, "evidence_pyramid": {"review_or_commentary": 149, "epidemiological_cohort": 57, "qualitative": 32, "meta_analysis": 11, "rct": 23, "systematic_review": 11, "neuroimaging": 4, "historical": 3, "philosophical_conceptual": 4}, "weird_analysis": {"weird_pct": 83.6, "non_weird_pct": 16.4, "unknown_geo_count": 44, "known_geo_count": 250, "by_region": {"Western & Northern Europe": 97, "North America": 69, "East & Southeast Asia": 28, "Southern & Eastern Europe": 20, "Middle East & North Africa": 14, "Oceania": 13, "South Asia": 6, "Sub-Saharan Africa": 3}, "top_countries": [{"country": "US", "count": 57}, {"country": "DE", "count": 30}, {"country": "GB", "count": 16}, {"country": "CH", "count": 13}, {"country": "SE", "count": 12}, {"country": "AU", "count": 12}, {"country": "CA", "count": 12}, {"country": "IT", "count": 11}, {"country": "IL", "count": 11}, {"country": "JP", "count": 9}]}, "epistemic_distribution": {"active_debate": 21, "mainstream_consensus": 23}, "validity_index": 72.2, "controversy_index": 65.2, "literature_comorbidity_updates": []}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-4A593DC2EB] (2011) Prevalence of depression, anxiety, and adjustment disorder in oncological, haematological, and palliative-care settings: | disc=epidemiology | tier=mainstream_consensus | n=14078 | bps=(0.40/0.35/0.25) | findings: Interview-based prevalence of adjustment disorder was 19.4% (95% CI 14.5-24.8) in oncological and haematological settings and 15.4% (10.1-21.6) in palliative care.; Combination diagnoses were common; depression or adjustment disorder occurred in 31.6% (25.0-38.7) of oncology and haematology patients. | quotes: "Interview-defined depression and anxiety is less common in patients with cancer than previously thought" (Lower than earlier estimates)
- [P-6D7CD28E87] (2021) Adjustment disorder, traumatic stress, depression and anxiety in Poland during an early phase of the COVID-19 pandemic | disc=clinical_psychology | tier=mainstream_consensus | n=1742 | bps=(0.05/0.40/0.55) | findings: In 1,742 Polish adults early in the pandemic, 49% reported increased adjustment disorder symptoms, but 14% met diagnostic criteria after exclusion of co-occurring symptomatology.; Increased symptoms were associated with female gender and not having a full-time job. | quotes: "after exclusion of co-occurring symptomatology, 14% of the sample were finally qualified as meeting diagnostic criteria of adjustment disorder." (Effect of exclusion on prevalence)
- [P-F69396B524] (2020) Stressors, coping and symptoms of adjustment disorder in the course of the COVID-19 pandemic - study protocol of the Eur | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.05/0.35/0.60) | findings: This protocol describes a longitudinal online study planning 1,000 to 2,000 participants in each of ten European countries; no results are reported.; The design estimates contributions of risk factors, resilience factors, stressors and coping behaviours, using a framework based on the WHO's social framework of health. | quotes: "Participants will be assessed at two timepoints with a six-month interval." (Planned design)
- [P-31C080E74E] (2021) Risk and protective factors, stressors, and symptoms of adjustment disorder during the COVID-19 pandemic - First results | disc=epidemiology | tier=mainstream_consensus | n=15563 | bps=(0.10/0.30/0.60) | findings: Among 15,563 adults in eleven European countries, self-reported probable adjustment disorder prevalence was 18.2%.; Higher symptoms were associated with factors including female gender, older age, trauma exposure and housing difficulties; higher income, retirement and more face-to-face contact were associated with lower symptoms. | quotes: "The prevalence of self-reported probable adjustment disorder was 18.2%." (Self-reported prevalence)
- [P-BC3A83FB33] (2012) Interventions to facilitate return to work in adults with adjustment disorders | disc=psychiatry | tier=mainstream_consensus | n=1546 | bps=(0.05/0.60/0.35) | findings: Moderate-quality evidence showed that CBT did not significantly reduce time to partial return to work versus no treatment (MD -8.78 days; 95% CI -23.26 to 5.71).; Problem solving therapy shortened time to partial return to work versus non-guideline care (MD -17.00 days; 95% CI -26.48 to -7.52) but not significantly to full return (MD -17.73; 95% CI -37.35 to 1.90).; The nine studies (1546 participants) included no trials of drugs, exercise or employee assistance programmes, and small numbers lowered statistical power. | quotes: "An important limitation was the small number of studies included in the meta-analyses and the small number of participants, which lowered the power of the analyses." (Low power)
- [P-3D887D50A5] (2021) Examining early structural and functional brain alterations in postpartum depression through multimodal neuroimaging | disc=neuroscience | tier=mainstream_consensus | n=157 | bps=(0.75/0.20/0.05) | findings: In 157 postpartum women scanned within 6 days of childbirth, no structural or functional differences were apparent between those who later developed postpartum depression, adjustment disorder or neither.; By 12 weeks, 12.1% (n = 19) had developed adjustment disorder and 13.4% (n = 21) postpartum depression. | quotes: "Our findings do not support the notion that the brain's structural and resting-state functional alterations, if present, can be used as an early biomarker of PPD or AD." (No early biomarker)
- [P-5C3E7BE103] (2023) Cross-sectional field study comparing hippocampal subfields in patients with post-traumatic stress disorder, major depre | disc=neuroscience | tier=mainstream_consensus | n=185 | bps=(0.80/0.15/0.05) | findings: Among 185 soldiers, 27 with adjustment disorder, no significant hippocampal subfield volume differences were found between PTSD, MDD, comorbid PTSD/MDD and adjustment disorder.; The authors offer explanations for the non-results and still regard subfield differences as possible. | quotes: "No significant volume differences in hippocampal subfields between stress-related mental disorders were found." (Null result)
- [P-6AB6BF8468] (2025) Exhaustion Disorder in Primary Care: A Comparison With Major Depressive Disorder and Adjustment Disorder | disc=psychiatry | tier=active_debate | n=753 | bps=(0.25/0.40/0.35) | findings: Exhaustion disorder patients (n = 352) reported more severe symptoms than adjustment disorder patients (n = 302) in every symptom domain, but overlapped substantially with major depressive disorder (n = 99).; Exhaustion disorder was introduced to the Swedish ICD-10 in 2005 and has become one of Sweden's most common mental health diagnoses. | quotes: "Compared with AD patients, ED patients reported more severe symptoms in every symptom domain." (Severity contrast)
- [P-1FB8333CFE] (2024) The adjustment disorder is not a wastebasket diagnosis: a grounded theory study of psychiatrists' and psychologists' cli | disc=phenomenology | tier=active_debate | n=20 | bps=(0.10/0.50/0.40) | findings: Interviews with twelve psychiatrists and eight psychologists led the authors to argue that adjustment disorder should rank equally with major depressive episode in reactive syndromes, not as a residual category.; Clinicians saw a risk of pathologizing stressful experience, but also saw the label as potentially protecting against overdiagnosis of depression and antidepressant overuse. | quotes: "The AD label could potentially protect against overdiagnosis of MDE and overuse of antidepressants." (Protective use of the label)
- [P-CA39C87CD6] (2009) Adjustment Disorder: epidemiology, diagnosis and treatment | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.30/0.40/0.30) | findings: The review states that antidepressant use in adjustment disorder with anxious or depressed mood is not properly supported and should be avoided, while psychotherapies are more solidly supported.; Adjustment disorder is a very common diagnosis, but data about its rightful clinical entity are said to be lacking. | quotes: "AD is a very common diagnosis in clinical practice, but we still lack data about its rightful clinical entity." (Uncertain status)
- [P-4E2D010383] (2019) Efficacy of synchronous telepsychology interventions for people with anxiety, depression, posttraumatic stress disorder, | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.05/0.75/0.20) | findings: A rapid evidence assessment of 24 studies found sufficient evidence for telephone and video teleconference interventions for mental health conditions; evidence for text-based internet delivery was ranked 'unknown'.; Adjustment disorder was one of four target conditions; the source text reports no separate result for it. | quotes: "There was sufficient evidence to support VTC and telephone-delivered interventions for mental health conditions." (Pooled across conditions)
- [P-99070AC00B] (2017) Prevalence and predictors of post-stroke mood disorders: A meta-analysis and meta-regression of depression, anxiety and  | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.60/0.25/0.15) | findings: In people after stroke, pooled prevalence of adjustment disorder was 6.9% (95% CI 4.6 to 9.7%), compared with 17.7% for major depressive disorder.; For any depressive disorder, relative risk was higher after left (dominant) hemisphere stroke, with aphasia, and with personal or family history of mood disorder. | quotes: "Depression, adjustment disorder and anxiety are common after stroke." (Post-stroke prevalence)
- [P-1AC77FB57A] (2015) Adjustment disorder as proposed for ICD-11: Dimensionality and symptom differentiation | disc=psychiatry | tier=active_debate | n=2512 | bps=(0.05/0.65/0.30) | findings: In a representative German sample (N=2512), 2.0% met the new ICD-11-oriented algorithm and a six-factor model fitted best, though the factors were highly correlated and not distinguishable.; Latent class analysis identified three classes reflecting low, mild and moderate-to-severe symptoms, which the authors read as supporting a uni-faceted concept. | quotes: "However the factors are highly correlated and not distinguishable." (Factor overlap)
- [P-9ACA0F51E7] (2019) Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy) | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.34/0.33/0.33) | findings: Terms for mental disorder and particular diagnostic labels are contested, and some question whether these mental differences are illnesses or disorders at all.; DSM and ICD revisions of titles and terminology have often aimed solely at reducing negative and stigmatizing associations. | quotes: "Controversy attaches to these terms, as it does to particular" (Contested terminology (general, not adjustment-disorder-specific))
- [P-F02857D25E] (2020) Risk factors of ICD-11 adjustment disorder in the Lithuanian general population exposed to life stressors | disc=epidemiology | tier=mainstream_consensus | n=649 | bps=(0.05/0.35/0.60) | findings: Among 649 Lithuanian adults with recent significant stressors, ICD-11 adjustment disorder prevalence was 16.5%; female gender, greater age and university education were risk factors.; Job-related and health-related stressors were significantly associated with adjustment disorder. | quotes: "Job-related stressors and health-related stressors were significantly associated with adjustment disorder." (Stressor types)
- [P-26B4D3E1D8] (2019) Adjustment Disorder and Suicidal Behaviours Presenting in the General Medical Setting: A Systematic Review | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.15/0.45/0.40) | findings: The review reports a strong association between adjustment disorder and suicidal behaviours, with adjustment disorder prevalence ranging from 9.8 to 100% across studies.; Most studies were retrospective chart reviews and only three used structured diagnostic instruments. | quotes: "A majority of studies were retrospective chart-based reviews, and only three used structured diagnostic instruments." (Method weakness)
- [P-27A6EF7F54] (2020) Measuring ICD-11 adjustment disorder: the development and initial validation of the International Adjustment Disorder Qu | disc=psychiatry | tier=mainstream_consensus | n=1020 | bps=(0.05/0.65/0.30) | findings: Confirmatory factor analysis supported the construct validity of the IADQ, and 7.0% of a representative Irish sample (N = 1,020) met criteria after adjusting for exclusionary disorders.; The authors advise against clinical use until it is validated with clinical interviews.; The IADQ correlated strongly with depression, anxiety and posttraumatic stress. | quotes: "The criteria were met by 7.0% of the sample, adjusted for other exclusionary disorders." (General population rate)
- [P-7E327201C3] (2018) Adjustment disorder: A diagnosis whose time has come | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.25/0.45/0.30) | findings: ICD-11 for the first time intends to define adjustment disorder by explicit symptom groups, unlike DSM-5.; Adjustment disorder is among the most frequently diagnosed mental disorders in clinical practice, yet has received little academic attention and substantial criticism.; Future research should examine the concordance of ICD-11 and DSM-5 concepts and the disorder's biological underpinnings. | quotes: "Importantly, for the first time ICD-11 intends to define adjustment disorder by explicit symptom groups, unlike DSM-5." (ICD-11 versus DSM-5)
- [P-6F6EE08E10] (2018) Screening of adjustment disorder: Scale based on the ICD-11 and the Adjustment Disorder New Module | disc=epidemiology | tier=mainstream_consensus | n=1003 | bps=(0.05/0.65/0.30) | findings: In a representative sample of 1003 Israelis, the brief ADNM-8 and ultra-brief ADNM-4 correlated highly with the original instrument and had Cronbach's alpha above 0.800.; The authors conclude that both can serve as brief screening tools for ICD-11 adjustment disorder symptoms. | quotes: "Cronbach's Alpha for the Brief ADNM-8 and the Ultra-Brief ADNM-4 were above 0.800." (Reliability)
- [P-BAB3039A94] (2009) Adjustment disorder with depressed mood: a critique of its DSM-IV and ICD-10 conceptualisations and recommendations for  | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.15/0.40/0.45) | findings: The authors identify three limitations of the DSM-IV/ICD-10 definition: an inadequate clinical significance criterion, relegation behind other diagnoses, and neglect of contextual factors.; Neglecting context means that normal human adaptive processes might be pathologised.; Subtypes of adjustment disorder are said to lack operational clarity. | quotes: "The scientific neglect of AD seems to result from the inadequate operationalisation of AD in DSM-IV and ICD-10." (Neglect tied to poor operationalisation) | "such that normal human adaptive processes might be pathologised." (Pathologisation risk)
- [P-BFAC08DE48] (2023) "I was very sad, but not depressed": phenomenological differences between adjustment disorder and a major depressive epi | disc=phenomenology | tier=active_debate | n=4 | bps=(0.05/0.70/0.25) | findings: Four patients who had been diagnosed with both conditions described differences in attribution, thought content, variability of course, mood modulation, severity and hopelessness.; Adjustment disorder was described as a dynamic reaction to a stressful event with preserved hope, and major depressive episode as a generalized shutdown with little response to events. | quotes: "Phenomenological differences were found in the subjective experience of MDE and AD." (Boundary with depression)
- [P-4254253AD2] (2019) Indicators to distinguish symptom accentuators from symptom producers in individuals with a diagnosed adjustment disorde | disc=clinical_psychology | tier=active_debate | n=132 | bps=(0.10/0.60/0.30) | findings: In 132 people with diagnosed adjustment disorder assessed for damages, SIMS and MMPI-2-RF scales discriminated symptom accentuators, symptom producers and consistent participants.; The authors argue that malingering is not a unitary construct and that exaggerating real symptoms should be distinguished from fabricating them. | quotes: "In the context of legal damage evaluations, evaluees may exaggerate or simulate symptoms in an attempt to obtain greater economic compensation." (Medico-legal context)
- [P-7EF895085C] (2018) A Systematic Review of Psychological and Pharmacological Treatments for Adjustment Disorder in Adults | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.30/0.60/0.10) | findings: Of 29 included studies, 59% tested psychological therapies and 35% pharmacological treatments; most psychological therapies had CBT components.; Evidence for positive effects of all psychological and pharmacological treatments was ranked low to very low by GRADE. | quotes: "the quality of the evidence for positive effects of all psychological and pharmacological treatments on symptoms of adjustment disorder was ranked as low to very low." (GRADE rating)
- [P-8CA8021477] (2021) Investigating the relationship between COVID-19-related and distress and ICD-11 adjustment disorder: two cross-sectional | disc=epidemiology | tier=mainstream_consensus | n=2366 | bps=(0.05/0.35/0.60) | findings: In the second UK study (N = 1073), cumulative COVID-19-related stressful events were associated with probable ICD-11 adjustment disorder (OR 2.45; 95% CI 1.27-4.72).; The data come from two separate cross-sectional internet surveys (N = 1293 and N = 1073). | quotes: "Cumulative COVID-19-related stressful events were associated with elevated risk of serious mental illness in study 1" (Cumulative stress association)
- [P-DC72952845] (2007) Reduced orexin levels in the cerebrospinal fluid of suicidal patients with major depressive disorder | disc=neuroscience | tier=mainstream_consensus | n=66 | bps=(0.95/0.04/0.01) | findings: In 66 patients studied after a suicide attempt, cerebrospinal fluid orexin-A was significantly lower in major depressive disorder than in adjustment disorder and dysthymia.; The authors suggest that suicidal patients with major depressive disorder have distinct neurobiological features. | quotes: "CSF levels of orexin-A were significantly lower in patients with MDD than in patients with adjustment disorder and dysthymia." (Between-diagnosis difference)
- [P-39F277658B] (2020) Adjustment and coronavirus: How to prepare for COVID-19 pandemic-related adjustment disorder worldwide? | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.05/0.35/0.60) | findings: The authors argue that pandemic stressors such as health concerns, job loss and work-related stress could increase adjustment disorder prevalence worldwide. | quotes: "could increase the prevalence of adjustment disorders worldwide." (Prediction, not a finding)
- [P-4D9CA68697] (2020) Postoperative Psychological Disorders Among Heart Transplant Recipients: A Meta-Analysis and Meta-Regression | disc=clinical_psychology | tier=mainstream_consensus | n=2169 | bps=(0.50/0.35/0.15) | findings: Across 20 studies (2169 heart transplant recipients), pooled adjustment disorder prevalence was 11.0% (95% CI 3.1%-32.1%), a wide interval.; There was significant heterogeneity across studies. | quotes: "The prevalence of psychiatric conditions, particularly depression, is high in heart transplant recipients." (Psychiatric burden)
- [P-A2FCB5A524] (2022) Outcomes and prognosis of adjustment disorder in adults: A systematic review | disc=psychiatry | tier=mainstream_consensus | n=1385358 | bps=(0.40/0.35/0.25) | findings: Across 31 studies (1,385,358 participants), many patients kept the diagnosis or received another mental health diagnosis months to years later.; Adjustment disorder appears to progress as a milder disorder than others but not uncommonly transitions to more severe mental health states.; Most studies had a moderate risk of bias, and results on suicidality and occupational impairment were mixed. | quotes: "Many patients maintained an AD diagnosis or were diagnosed with another mental health disorder months to years after initial diagnosis." (Persistence and transition) | "Results were mixed regarding suicidality and occupational impairment." (Mixed outcomes)
- [P-79DC91584B] (2001) Depression as a spreading adjustment disorder of monoaminergic neurons: a case for primary implication of the locus coer | disc=psychopharmacology | tier=active_debate | n=N/A | bps=(0.95/0.04/0.01) | findings: The paper models depression, not the adjustment disorder diagnosis, as a primary defect in firing-rate regulation of brainstem monoaminergic neurons, starting with the locus coeruleus.; The model departs from the classic view that a deficit of synaptic monoamines is the primary cause of depression. | quotes: "It is proposed that the initial defect involves, in particular, the noradrenergic innervation from the locus coeruleus (LC)." (Proposed mechanism of depression)
- [P-223A675A5A] (2016) Decreased medial frontal gyrus in patients with adjustment disorder | disc=neuroscience | tier=active_debate | n=50 | bps=(0.85/0.10/0.05) | findings: Twenty-five patients had decreased right medial frontal gyrus gray matter volume compared with 25 healthy controls in a cross-sectional study.; The authors interpret this as evidence against the view that adjustment disorder is a non-specific or residual term. | quotes: "Patients with adjustment disorder had decreased gray matter volume in the right medial frontal gyrus as compared to healthy controls." (Structural finding, small sample)
- [P-026CB2638B] (2017) Abnormal regional homogeneity and functional connectivity in adjustment disorder of new recruits: a resting-state fMRI s | disc=neuroscience | tier=active_debate | n=62 | bps=(0.85/0.10/0.05) | findings: Compared with 31 control recruits, 31 recruits with adjustment disorder had lower regional homogeneity in areas including the medial orbitofrontal cortex and caudate, and higher values in the posterior cingulate/precuneus.; Only the left posterior cerebellar lobe correlated significantly with SCL-90 scores. | quotes: "Decreased functional connectivity was found between the ROI and bilateral supplementary motor area." (Connectivity finding)
- [P-2ABC51C905] (2020) Adjustment disorder or adaptive adjustment? | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.34/0.33/0.33) | findings: Little guides the distinction between pathological and adaptive stress responses.; The ICD-10 and DSM-5 exclusion of normal stress responses is described as tautological. | quotes: "Describes the ICD-10 and DSM-5 exclusion of normal stress responses as tautological." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-D69B030DDB] (2018) Adjustment Disorder: From Controversy to Clinical Practice | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.34/0.33/0.33) | findings: The edited volume covers the concept's history and philosophical issues alongside epidemiology, biology and treatment, and addresses child psychiatry, occupational health and forensic practice. | quotes: "Contains chapters on the history of the concept and on its philosophical issues, alongside epidemiology, biology and treatment." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-BF89007B5C] (2013) Adjustment Disorder Considered | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.20/0.45/0.35) | findings: Adjustment disorder is presented as a maladaptive but temporary reaction, formerly called transient situational disturbance.; The work notes the lack of detailed criteria and an association with self-harm and suicide in some people. | quotes: "Presents it as a maladaptive but temporary reaction, formerly called transient situational disturbance." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-0E91D41338] (2021) Enhancing credibility: A qualitative study of being on sick leave with a stress-related psychiatric diagnosis | disc=sociology | abstract: Grounded theory analysis of interviews with 26 employees on sick leave. Centres on managing credibility and emotional labour; the sample is not limited to adjustment disorder.
- [P-2D3FDAE94D] (2024) Exploring Characteristics of Preoccupation and Failure to Adapt Among Patients Suffering From Adjustment Disorder: A Qua | disc=lived_experience | tier=active_debate | n=16 | bps=(0.05/0.75/0.20) | findings: In 16 patients, preoccupations appeared to overlap with rumination and worry and were tied to negative emotions.; The study explores the two ICD-11 core symptoms, preoccupation and failure to adapt. | quotes: "Preoccupations appeared to overlap with rumination and worry and were tied to negative emotions." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-F71A996494] (2022) The 12-Month Course of ICD-11 Adjustment Disorder in the Context of Involuntary Job Loss | disc=clinical_psychology | tier=active_debate | n=105 | bps=(0.05/0.50/0.45) | findings: The study follows a selected sample of 105 people after involuntary job loss to test the ICD-11 definition and predictors of course; results are not given in the source text. | quotes: "Tests the validity of the ICD-11 definition and predictors of its course." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-A181C99A0D] (2015) Etifoxine Versus Alprazolam for the Treatment of Adjustment Disorder with Anxiety: a Randomized Controlled Trial | disc=psychopharmacology | tier=active_debate | n=N/A | bps=(0.80/0.15/0.05) | findings: A 28-day comparison of etifoxine and alprazolam in outpatients supports etifoxine, particularly after discontinuation.; There was no placebo group, so the absolute effect of both drugs is unclear. | quotes: "There was no placebo group, so both drugs' absolute effect is unclear." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-540321F886] (2018) Pharmacotherapy of adjustment disorder: A review | disc=psychopharmacology | tier=active_debate | n=N/A | bps=(0.70/0.20/0.10) | findings: The review finds few controlled trials and only limited support for antidepressants in adjustment disorder.; It notes a series of comparator studies favouring etifoxine for adjustment disorder with anxiety. | quotes: "Finds few controlled trials and only limited support for antidepressants." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-518FE2AF0A] (2006) Efficacy of etifoxine compared to lorazepam monotherapy in the treatment of patients with adjustment disorders with anxi | disc=psychopharmacology | tier=active_debate | n=N/A | bps=(0.80/0.15/0.05) | findings: The trial compares etifoxine with lorazepam in general practice patients; no results are available in the source text (citation-level record only).
- [P-5552647A5F] (2012) Review: management of adjustment disorder in the deployed setting | disc=public_health | tier=mainstream_consensus | n=N/A | bps=(0.20/0.40/0.40) | findings: The review addresses management of adjustment disorder among deployed personnel; no findings are available in the source text (citation-level record only).
- [P-E27F424A7A] (2015) Suicidal tendency among adolescents with adjustment disorder | disc=developmental_psychology | tier=mainstream_consensus | n=N/A | bps=(0.20/0.50/0.30) | findings: The study examines suicidal tendency in adolescents with adjustment disorder; no results are available in the source text (citation-level record only).
- [P-131C834C0A] (2021) Network structure of ICD-11 adjustment disorder: a cross-cultural comparison of three African countries | disc=anthropology | tier=mainstream_consensus | n=N/A | bps=(0.05/0.55/0.40) | findings: The ICD-11 symptom structure was coherent across three African countries, with preoccupation prominent; replication outside Africa is called for.
- [P-796A7E71D8] (2022) Cross-Cultural Comparison of ICD-11 Adjustment Disorder Prevalence and Its Risk Factors in Japanese and Lithuanian Adole | disc=developmental_psychology | tier=mainstream_consensus | n=1745 | bps=(0.05/0.40/0.55) | findings: Among 1745 adolescents, probable adjustment disorder (ADNM-8) was 11.7% in Lithuania and 6.9% in Japan.; Gender, socioeconomic status, cumulative stressors, resilience, loneliness and perceived positive social support were each significantly associated with adjustment disorder risk. | quotes: "The prevalence of probable AjD was 11.7% in Lithuanian adolescents and 6.9% in Japanese adolescents." (Cross-national prevalence)
- [P-E74E4E09C4] (2025) Investigating ICD-11 adjustment disorder among college students in Taiwan using the Chinese version of the International | disc=anthropology | tier=active_debate | n=N/A | bps=(0.10/0.55/0.35) | findings: Probable adjustment disorder fell to 1.96% after probable depression was excluded under ICD-11 rules, showing how strongly exclusion criteria affect prevalence. | quotes: "Probable adjustment disorder fell to 1.96% after probable depression was excluded under ICD-11 rules." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)

## Executive Hub Draft To Audit
### Overview
Adjustment disorder is widely diagnosed and thinly understood. Reviewers describe it as a very common diagnosis for which data about its "rightful clinical entity" are lacking [P-CA39C87CD6], and as one that has drawn little academic attention but substantial criticism [P-7E327201C3]. This hub surveys 294 papers, of which 44 were deep-extracted. The corpus-derived Validity Index is 72.2 and the Controversy Index 65.2. Both summarise this literature and are not measures of whether the disorder is real.

The central problem is a boundary on two sides. On one side lies ordinary distress: critics warn that neglecting context may pathologise normal adaptive processes [P-BAB3039A94], and that excluding "normal" stress responses by definition is tautological [P-2ABC51C905]. On the other lies depression. ICD-11 was presented as defining the disorder by explicit symptom groups for the first time, unlike DSM-5 [P-7E327201C3], and a questionnaire built on that definition shows construct validity [P-27A6EF7F54]. Yet rates still depend on exclusion rules: probable adjustment disorder among Taiwanese students fell to 1.96% once probable depression was excluded [P-E74E4E09C4]. Clinicians interviewed about the category nonetheless defended it as a possible safeguard against overdiagnosing depression [P-1FB8333CFE].

Across the 44 deep-extracted papers, framing averages 30.7% biological, 39.6% psychological and 29.7% social. The balance shifts by approach: the 20 biological-approach papers average 50.4% biological content, and the 9 social-approach papers average 11.7%. Social exposure is prominent in the surveys, which link the disorder to job-related and health-related stressors [P-F02857D25E]. Brain findings are preliminary, with a grey-matter difference in 25 patients [P-223A675A5A] and no significant hippocampal subfield differences between stress-related disorders in soldiers [P-5C3E7BE103]. Discipline-level citation cohesion is 67.8 and approach-level cohesion 50.0.

Treatment evidence has not caught up with clinical use: a review of 29 studies rated the evidence for positive effects as low to very low [P-7EF895085C]. Prognosis is also less benign than the idea of a passing reaction suggests, because many patients keep the diagnosis or receive another one months to years later [P-A2FCB5A524]. Of 250 papers with known geography, 83.6% are WEIRD. No history of psychiatry, bioethics or law, or critical psychiatry paper was surveyed, so the strongest objections to the category appear mostly through psychiatry's own critics. First-person evidence is equally narrow. In one study, four patients who had been diagnosed with both conditions distinguished adjustment disorder, with hope preserved, from the shutdown of major depression [P-BFAC08DE48].

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): ICD-11's explicit symptom groups gave researchers something testable [P-7E327201C3], and factor analysis supported the construct validity of the resulting questionnaire, though its authors advise against clinical use before validation with interviews [P-27A6EF7F54]. In a German sample, a six-factor model fitted best but the factors were highly correlated and not distinguishable [P-1AC77FB57A]. The Validity Index of 72.2 is a corpus-derived indicator, not proof of a distinct entity. ['P-7E327201C3', 'P-27A6EF7F54', 'P-1AC77FB57A']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): The main dispute is where adaptation ends and disorder begins: one author finds little to guide the distinction [P-2ABC51C905], and others warn of pathologising normal adaptive processes [P-BAB3039A94]. Interviewed psychiatrists and psychologists saw the same risk but argued that the label could also protect against overdiagnosis of depression and overuse of antidepressants [P-1FB8333CFE]. The corpus-derived Controversy Index is 65.2. ['P-2ABC51C905', 'P-BAB3039A94', 'P-1FB8333CFE']
- **biopsychosocial_balance** (Biopsychosocial Balance): Over the 44 deep-extracted papers, framing averages 30.7% biological, 39.6% psychological and 29.7% social, which describes emphasis in the papers and not causal shares. In a UK survey, cumulative COVID-19-related stressful events were associated with probable ICD-11 adjustment disorder (OR 2.45) [P-8CA8021477]; among adolescents, socioeconomic status, loneliness and resilience were also associated [P-796A7E71D8]. Biological signals come from small comparisons, such as lower grey-matter volume in 25 patients [P-223A675A5A]. ['P-8CA8021477', 'P-796A7E71D8', 'P-223A675A5A']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): The condition was formerly called transient situational disturbance and has been presented as a maladaptive but temporary reaction [P-BF89007B5C]. Follow-up complicates the word 'temporary': across 31 studies, many patients kept the diagnosis or received another months to years later [P-A2FCB5A524]. No history-of-psychiatry paper was surveyed and no deep-extracted paper predates 2000, so this corpus cannot trace the older shift in framing. ['P-BF89007B5C', 'P-A2FCB5A524']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): General medicine is the clearest interface: interview-based prevalence was 19.4% (95% CI 14.5-24.8) in oncology and haematology [P-4A593DC2EB] and 6.9% (95% CI 4.6 to 9.7%) after stroke [P-99070AC00B]. A review reports a strong association with suicidal behaviours in medical settings, but most of its studies were retrospective chart reviews [P-26B4D3E1D8]. The diagnosis also enters legal damage claims, where assessors must separate exaggeration from fabrication [P-4254253AD2]. ['P-4A593DC2EB', 'P-99070AC00B', 'P-26B4D3E1D8', 'P-4254253AD2']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 23 were coded as mainstream consensus and 21 as active debate, with none coded as fringe. Doubt about the category therefore sits inside the main literature, where authors both call it a diagnosis whose time has come [P-7E327201C3] and fault the way DSM-IV and ICD-10 defined it [P-BAB3039A94]. One paper that uses the phrase 'adjustment disorder' for monoaminergic neurons is a model of depression and is not evidence about this diagnosis [P-79DC91584B]. ['P-7E327201C3', 'P-BAB3039A94', 'P-79DC91584B']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): Exclusion rules change who counts: in a Polish pandemic survey 49% reported increased symptoms, but 14% met criteria after co-occurring symptoms were excluded [P-6D7CD28E87]. The ICD-11 questionnaire correlated strongly with depression, anxiety and posttraumatic stress [P-27A6EF7F54]. Subtypes have been criticised for lacking operational clarity [P-BAB3039A94], and Swedish exhaustion disorder shows more severe symptoms than adjustment disorder in every domain measured [P-6AB6BF8468]. ['P-6D7CD28E87', 'P-27A6EF7F54', 'P-BAB3039A94', 'P-6AB6BF8468']
- **evidence_quality_replication** (Evidence Quality & Replication Health): Much of the prevalence work rests on self-report and probable cases, as in the 18.2% figure from eleven European countries [P-31C080E74E]. Only three studies in a review of suicidal behaviour used structured diagnostic instruments [P-26B4D3E1D8], and most studies in a large prognosis review had a moderate risk of bias [P-A2FCB5A524]. Just 2 of the 44 deep extractions used full text, so methodological detail is limited here too. ['P-31C080E74E', 'P-26B4D3E1D8', 'P-A2FCB5A524']
- **treatment_landscape** (Treatment & Intervention Landscape): Most tested psychological therapies include CBT components, but evidence for all treatments was ranked low to very low by GRADE [P-7EF895085C]. Problem solving therapy shortened time to partial return to work versus non-guideline care (MD -17.00 days; 95% CI -26.48 to -7.52), while CBT did not significantly do so versus no treatment (MD -8.78 days; 95% CI -23.26 to 5.71) in a low-powered analysis [P-BC3A83FB33]. One review says antidepressants are not properly supported and should be avoided [P-CA39C87CD6]; a trial favoured etifoxine over alprazolam but had no placebo group [P-A181C99A0D]. ['P-7EF895085C', 'P-BC3A83FB33', 'P-CA39C87CD6', 'P-A181C99A0D']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): Probable adjustment disorder was more common in Lithuanian (11.7%) than Japanese (6.9%) adolescents [P-796A7E71D8], and the ICD-11 symptom structure was coherent across three African countries, though replication elsewhere is called for [P-131C834C0A]. Among Lithuanian adults with recent stressors, 16.5% met ICD-11 criteria [P-F02857D25E]. Of 250 surveyed papers with known geography, 83.6% are WEIRD and only 3 come from Sub-Saharan Africa. ['P-796A7E71D8', 'P-131C834C0A', 'P-F02857D25E']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): Four patients who had been diagnosed with both conditions described adjustment disorder as a dynamic reaction with hope preserved, in contrast with the generalized shutdown of major depression [P-BFAC08DE48]. In another study, 16 patients described preoccupations that seemed to overlap with rumination and worry [P-2D3FDAE94D], which supports the ICD-11 focus on preoccupation while questioning how specific it is. These samples are small and clinical, so they say little about people who recover without care. ['P-BFAC08DE48', 'P-2D3FDAE94D']

### Discipline Perspectives
- **psychiatry**: Psychiatry treats adjustment disorder as a stress-related diagnosis that needs clearer criteria and better separation from depression and normal distress [P-7E327201C3]. The 131 surveyed papers include 11 deep-extracted ones, averaging 24.0% biological, 45.3% psychological and 30.7% social content. | Methods: Population surveys using ICD-11 criteria, factor analysis and systematic review [P-1AC77FB57A] [P-27A6EF7F54] [P-A2FCB5A524]. | Blind spots: Refining symptom criteria does not settle whether a proportionate reaction to a bad situation is a disorder. Because the diagnosis often gives way to others, its own course is easily lost from follow-up.
- **neuroscience**: Neuroscience looks for biological markers separating adjustment disorder from health or from other stress-related conditions [P-223A675A5A] [P-5C3E7BE103]. The 17 surveyed papers include 5 deep-extracted ones, averaging 84.0% biological, 11.8% psychological and 4.2% social content. | Methods: Cross-sectional structural and resting-state MRI, and cerebrospinal fluid assays [P-026CB2638B] [P-DC72952845]. | Blind spots: The stressor that defines the condition is nearly invisible in a scan. Groups are small, two studies sampled soldiers or new recruits [P-5C3E7BE103] [P-026CB2638B], and in some papers adjustment disorder is only a comparison group.
- **psychopharmacology**: Psychopharmacology asks whether short-term drug treatment relieves adjustment disorder with anxiety, with etifoxine compared against benzodiazepines [P-A181C99A0D] [P-518FE2AF0A]. The 16 surveyed papers include 4 deep-extracted ones, averaging 81.2% biological, 13.5% psychological and 5.3% social content, and one of those models depression instead [P-79DC91584B]. | Methods: Active-comparator trials and narrative review [P-540321F886]. | Blind spots: Without placebo arms, drug benefit cannot be separated from natural recovery [P-A181C99A0D]. The frame rarely asks whether the stressor itself could be changed.
- **clinical_psychology**: Clinical psychology sees a failure to adapt that can be helped by structured therapy, and studies how it responds to events such as pandemics and job loss [P-39F277658B] [P-F71A996494]. The 40 surveyed papers include 7 deep-extracted ones, averaging 15.7% biological, 50.7% psychological and 33.6% social content. | Methods: Treatment reviews, symptom surveys and psychometric assessment [P-7EF895085C] [P-4254253AD2]. | Blind spots: Focusing on coping can leave the cause of distress, such as unemployment, untouched. Reviews that pool several disorders may report no separate result for adjustment disorder [P-4E2D010383].
- **developmental_psychology**: Developmental work studies adjustment disorder in adolescents and links it to cumulative stressors, loneliness and social support [P-796A7E71D8]. The 8 surveyed papers include 2 deep-extracted ones, averaging 12.5% biological, 45.0% psychological and 42.5% social content. | Methods: Cross-national school-age surveys and clinical samples of adolescents [P-796A7E71D8] [P-E27F424A7A]. | Blind spots: Cross-sectional questionnaires cannot show whether distress resolves as young people mature. With two extracted papers, one known only at citation level, coverage is sparse.
- **epidemiology**: Epidemiology measures how often distress follows named stressors, with self-reported probable adjustment disorder at 18.2% across eleven European countries during the pandemic [P-31C080E74E]. The 57 surveyed papers include 6 deep-extracted ones, averaging 11.7% biological, 39.2% psychological and 49.1% social content. | Methods: Large online or representative surveys, brief screening scales and meta-analysis [P-6F6EE08E10] [P-4A593DC2EB]. | Blind spots: Screening scales count probable cases and may absorb normal reactions to abnormal events. Cross-sectional surveys [P-8CA8021477] cannot establish that a stressor caused the symptoms.
- **public_health**: Public health treats adjustment disorder as a matter of managing stress in organised settings such as military deployment [P-5552647A5F]. The 9 surveyed papers include 1 deep-extracted one, so its split of 20.0% biological, 40.0% psychological and 40.0% social describes a single review. | Methods: Service-oriented review of management in deployed personnel [P-5552647A5F]. | Blind spots: An institutional focus on fitness and return to duty may leave the person's own goals in the background. The one extracted review was available only as a citation, so its findings are unknown here.
- **anthropology**: The two papers classed here test whether the ICD-11 concept holds across cultures, in three African countries [P-131C834C0A] and among Taiwanese students [P-E74E4E09C4]. Both surveyed papers were deep-extracted (n = 2), averaging 7.5% biological, 55.0% psychological and 37.5% social content. | Methods: Translated questionnaires and network analysis of symptoms, not ethnography [P-131C834C0A] [P-E74E4E09C4]. | Blind spots: Testing an imported scale can confirm that its items hang together while missing local idioms of distress. No ethnographic study appears in this corpus.
- **philosophy_of_psychiatry**: Philosophical work asks what makes a stress reaction disordered when the usual exclusion of normal responses is described as tautological [P-2ABC51C905]. The 4 surveyed papers include 3 deep-extracted ones, averaging 27.7% biological, 35.3% psychological and 37.0% social content. | Methods: Conceptual analysis of definitions, clinical significance and context [P-BAB3039A94] [P-9ACA0F51E7]. | Blind spots: Showing that a definition is weak does not show what should replace it or how people in distress should reach care. The most general source is not about adjustment disorder specifically [P-9ACA0F51E7].
- **phenomenology**: Phenomenological work compares how adjustment disorder and major depression feel from inside, and how clinicians recognise the difference [P-BFAC08DE48] [P-1FB8333CFE]. Both surveyed papers were deep-extracted (n = 2), averaging 7.5% biological, 60.0% psychological and 32.5% social content. | Methods: In-depth interviews and grounded theory [P-BFAC08DE48] [P-1FB8333CFE]. | Blind spots: Four patients [P-BFAC08DE48] cannot establish a reliable diagnostic boundary. Participants who already hold both labels may describe the difference in terms learned from clinicians.
- **lived_experience**: Patients' accounts describe preoccupation as tied to negative emotion and hard to separate from worry and rumination [P-2D3FDAE94D]. The single surveyed paper was deep-extracted, so its split of 5.0% biological, 75.0% psychological and 20.0% social describes one study. | Methods: Qualitative interviews with 16 patients [P-2D3FDAE94D]. | Blind spots: The study was organised around ICD-11 core symptoms, so it is not a patient-led account of the diagnosis. One surveyed sociology paper on sick leave was not deep-extracted and was not limited to adjustment disorder [P-0E91D41338].

### Theory Comparisons
- **ICD-11 stress-response model** [mainstream_consensus]: Adjustment disorder is a distinct reaction to an identifiable stressor, marked by preoccupation and failure to adapt [P-2D3FDAE94D]. | Evidence: The definition offers explicit symptom groups [P-7E327201C3] and a questionnaire with support for construct validity [P-27A6EF7F54]. Its symptom factors were highly correlated in a German sample [P-1AC77FB57A], and preoccupation appears to overlap with worry and rumination [P-2D3FDAE94D]. | Mainstream: Many researchers have adopted it, but they ask for validation against clinical interviews [P-27A6EF7F54] and for study of how well ICD-11 and DSM-5 concepts agree [P-7E327201C3].
- **Pathologised-adaptation critique** [active_debate]: The diagnosis risks turning ordinary human adaptation into illness, because its definition gives too little weight to context [P-BAB3039A94]. | Evidence: The critique is conceptual, resting on an inadequate clinical significance criterion [P-BAB3039A94] and on the claim that excluding normal responses is tautological [P-2ABC51C905]. It does not show how often misdiagnosis occurs. | Mainstream: Clinicians acknowledge the risk but argue that the label may also prevent overdiagnosis of depression and unnecessary antidepressants [P-1FB8333CFE]. The critics cited here seek better criteria.
- **Milder point on a continuum with other disorders** [active_debate]: Adjustment disorder may be a milder or earlier form of distress that shades into depression and other conditions, not a separate kind [P-A2FCB5A524]. | Evidence: Transitions to more severe states are not uncommon [P-A2FCB5A524], and latent classes in one survey reflected low, mild and moderate-to-severe symptoms [P-1AC77FB57A]. Against this, four patients described qualitative differences from depression [P-BFAC08DE48], and suicidal patients with major depression had lower CSF orexin-A than those with adjustment disorder or dysthymia [P-DC72952845]. | Mainstream: Clinicians in one study rejected the 'wastebasket' reading and argued for rank equal to major depressive episode [P-1FB8333CFE]. Longitudinal data with structured interviews would be needed to decide.
- **Social-stressor and resources model** [mainstream_consensus]: Adjustment disorder arises where stressors outrun a person's material and social resources [P-31C080E74E] [P-796A7E71D8]. | Evidence: Surveys associate symptoms with job and health stressors [P-F02857D25E], housing difficulties [P-31C080E74E], and cumulative stress and loneliness [P-796A7E71D8]. These are cross-sectional associations, mostly from self-report. | Mainstream: The role of stressors is built into the diagnosis, yet treatment research mostly tests therapies and drugs for individuals [P-7EF895085C]. Return-to-work trials are a partial exception [P-BC3A83FB33].
- **Neurobiological distinctness hypothesis** [heterodox_minority]: Adjustment disorder has its own brain signature, which would count against the view that it is a non-specific or residual label [P-223A675A5A]. | Evidence: Support comes from structural differences in 25 patients [P-223A675A5A] and resting-state differences in 31 new recruits [P-026CB2638B]. Another study found no significant hippocampal subfield differences between stress-related disorders [P-5C3E7BE103]; the measures differ, so it neither refutes nor confirms the first two. | Mainstream: Reviewers list biological underpinnings as a question for future research [P-7E327201C3], and no biomarker is supported for clinical use in this corpus.
- **Transient situational disturbance** [historical]: The older concept described a maladaptive but temporary reaction to circumstances, expected to pass [P-BF89007B5C]. | Evidence: The label is reported in a later clinical work, not in a dedicated historical study [P-BF89007B5C]. Evidence that many patients keep the diagnosis or receive another one weakens the assumption of brief duration [P-A2FCB5A524]. | Mainstream: The current category keeps the link to a stressor but has moved toward explicit symptoms in ICD-11 [P-7E327201C3].
