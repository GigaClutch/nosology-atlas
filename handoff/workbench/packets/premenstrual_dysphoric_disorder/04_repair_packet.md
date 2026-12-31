# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`premenstrual_dysphoric_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/premenstrual_dysphoric_disorder/04_hub_revised.json`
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
      "module_id": "interdisciplinary_interfaces",
      "claim": "A systematic review of ten papers found suicidal thoughts and attempts strongly associated with PMDD independent of psychiatric comorbidity, but not concentrated in the luteal phase [P-CEC771A226].",
      "cited_paper_id": "P-CEC771A226",
      "verdict": "overstated",
      "note": "The first half is supported. The second misreads the finding: women with PMDD did not make more frequent luteal-phase attempts than suicide attempters without PMDD. That is a comparison between two groups of attempters, covers attempts only, and does not show that suicidality in PMDD is spread evenly across the cycle."
    },
    {
      "module_id": "historical_trajectory",
      "claim": "Publications then accumulated, reaching 2,833 between 1945 and 2018 [P-5D40618BCC].",
      "cited_paper_id": "P-5D40618BCC",
      "verdict": "overstated",
      "note": "The total and dates match, but 'then' places the growth after the APA's 1986 decision described in the sentence before. The count starts in 1945, and the digest says only that annual output rose over time with fluctuations. The wording implies a sequence, and perhaps an effect, that the source does not report."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "Pooled PMDD prevalence in India was 8% across 25 studies, with very high heterogeneity [P-14845D33AE], and a questionnaire study of 755 Egyptian students gave 21.1% [P-BD9FAAC1B5]. Such gaps may partly reflect retrospective or provisional diagnosis.",
      "cited_paper_id": "P-14845D33AE",
      "verdict": "partially_supported",
      "note": "Both figures match and the caution is sensible. But India's 8% is close to the 7.7% pooled worldwide for provisional diagnosis [P-4F98789D19], so there is no clear gap to explain. The digest also reports that the interval printed for the Indian figure (0.60-0.10) appears to be a typographical error, which the draft does not mention."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "Another review recommends nonpharmacological methods first for premenstrual syndrome, but its authors expected that result in advance and call for better studies [P-04488AE10B].",
      "cited_paper_id": "P-04488AE10B",
      "verdict": "partially_supported",
      "note": "The recommendation and the call for more research match. The draft leaves out the main result, that all 32 studies found a significant reduction in symptoms, while presenting a stated hypothesis as if it were a fault. A uniformly positive set of studies is a reason for caution, but readers need the finding in order to weigh it."
    },
    {
      "module_id": "nosology_heterogeneity",
      "claim": "Yet PMDD was also confirmed prospectively in 2.7% of women without previous depression, which argues against full reduction to depression [P-0A3DFD4338].",
      "cited_paper_id": "P-0A3DFD4338",
      "verdict": "partially_supported",
      "note": "Checked from the theory comparison on overlap. The figure matches, but the study assessed one cycle, and only 513 of 976 women agreed to daily recording. The draft itself says that confirmed diagnosis needs two cycles, so 'confirmed' is too strong without that limit. Neither limit is disclosed anywhere in the draft."
    },
    {
      "module_id": "evidence_quality_replication",
      "claim": "Two meta-analyses differ widely on suicide attempt, with odds ratios of 6.97 (95% CI: 2.98-16.29) [P-DF030C6BE9] and 2.13 (95% CI 1.05-3.21), the latter noting that every included PMDD diagnosis was provisional [P-CA354A73FC].",
      "cited_paper_id": "P-CA354A73FC",
      "verdict": "supported",
      "note": "Both estimates, both intervals and the note on provisional diagnosis match. Setting the two results side by side is good practice."
    },
    {
      "module_id": "biopsychosocial_balance",
      "claim": "women with 4 or more adverse childhood experiences had a prevalence ratio of 2.46 (95% CI 2.21-2.74) for probable premenstrual disorders [P-1B3082EF6F]",
      "cited_paper_id": "P-1B3082EF6F",
      "verdict": "supported",
      "note": "The ratio, interval and threshold match, and 'probable premenstrual disorders' is correctly not narrowed to PMDD. The comparison group, women with no such experiences, should be named."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "whereas a smaller meta-analysis of eight trials found no statistically significant difference, with a very wide interval that does not establish equivalence [P-1966DEC583]",
      "cited_paper_id": "P-1966DEC583",
      "verdict": "supported",
      "note": "Matches the digest (OR 1.0, 95% CI 0.23-4.31; 460 participants). The null result is handled correctly and is not presented as proof that the two dosing schedules are equal."
    }
  ],
  "disciplinary_balance_score": 79,
  "disciplinary_balance_note": "Medicalisation, cross-national practice and legal questions are used in substance and set against clinical evidence. However, history of psychiatry (2 papers), critical psychiatry and lived experience (1 each) were deep-extracted but get no perspective and no explanation, and the social correlates of PMDD in the packet, lower education and smoking, are omitted.",
  "fringe_fairness_score": 82,
  "fringe_fairness_note": "The medicalisation and culture-specific positions are described charitably and with their limits. But the critique is labelled a minority view although the draft says it holds for 'many observers', and the case for nonpharmacological treatment is discounted without giving its main result.",
  "tier_consistency_score": 80,
  "tier_consistency_note": "Every discipline count, BPS split and cited figure I checked by script matches the packet. The faults are inferential: a null comparison between groups of attempters is misread as a finding about timing, the overview and the genetics perspective disagree on heritability without comment, and the two-cycle standard is not applied to the draft's own key prevalence study.",
  "flagged_caveats": [
    "Overstated claim, interdisciplinary_interfaces. Replace 'A systematic review of ten papers found suicidal thoughts and attempts strongly associated with PMDD independent of psychiatric comorbidity, but not concentrated in the luteal phase [P-CEC771A226].' with 'A systematic review of ten papers found suicidal thoughts and attempts strongly associated with PMDD independent of psychiatric comorbidity; attempts were no more severe, and no more frequent in the luteal phase, than those of suicide attempters without PMDD [P-CEC771A226].'",
    "Overstated claim, historical_trajectory. Replace 'Publications then accumulated, reaching 2,833 between 1945 and 2018 [P-5D40618BCC].' with 'Over a longer span, 1945 to 2018, a bibliometric study counted 2,833 publications, with annual output rising unevenly [P-5D40618BCC].'",
    "Partially supported claim, cross_cultural_demographic. Replace 'Such gaps may partly reflect retrospective or provisional diagnosis.' with 'The Indian figure is close to the 7.7% pooled across countries for provisional diagnosis [P-4F98789D19], and the Egyptian figure comes from a questionnaire in one student sample, so neither shows a true national difference.' Add P-4F98789D19 to the citations array.",
    "Partially supported claim, treatment_landscape. Replace 'Another review recommends nonpharmacological methods first for premenstrual syndrome, but its authors expected that result in advance and call for better studies [P-04488AE10B].' with 'Another review, in which all 32 studies reported a significant reduction in premenstrual syndrome, recommends nonpharmacological methods first, but it does not concern PMDD alone and its authors call for more high-quality research [P-04488AE10B].'",
    "Partially supported claim, overlap theory comparison. Replace 'Yet PMDD was also confirmed prospectively in 2.7% of women without previous depression, which argues against full reduction to depression [P-0A3DFD4338].' with 'Yet daily ratings over one cycle also identified PMDD in 2.7% of women without previous depression, which argues against full reduction to depression, although a confirmed diagnosis needs two cycles and only 513 of 976 women took part [P-0A3DFD4338].' State the same limits beside the 6.4% figure under epidemiology.",
    "Unreconciled conflict on genetics: the overview says genetic studies suggest heritability [P-3F0A18E0E9], while the genetics perspective reports familial and candidate gene studies as negative or conflicting [P-C2FFD7A827]. Replace 'genetic studies suggest heritability but no specific contributors have been characterised' with 'reviews disagree on how far the evidence supports heritability [P-C2FFD7A827], no specific contributors have been characterised'.",
    "Omitted mediation: the odds ratio of 7.65 for generalized anxiety disorder is given without the finding that the association was completely mediated by depression [P-56D6D584E1]. This matters directly to the overlap question and should be added in interdisciplinary_interfaces.",
    "Inference beyond the source, lived_experience_epistemic: 'Diagnosis can therefore be experienced as recognition' is drawn from theme titles alone. Replace 'Diagnosis can therefore be experienced as recognition even while critics describe it as medicalisation [P-4662BBA1BE].' with 'Theme titles such as 'a life transformed' suggest that diagnosis mattered to these women, while critics describe the category as medicalisation [P-4662BBA1BE].'",
    "Weak support in the medicalisation comparison: poor transfer of criteria into practice [P-10D2D38192] shows a contested category, but it does not show that social and economic contributors were neglected. The draft should not say that it supports the critique in part without explaining how.",
    "Treatment omissions: GnRH agonists and surgery for refractory cases [P-09539D1803] are not named in treatment_landscape, and the adverse effect estimates for SSRIs (nausea OR 3.30, insomnia OR 1.99, sexual dysfunction or decreased libido OR 2.32) [P-E6520B9270] are not given.",
    "History of psychiatry, critical psychiatry and lived experience each have at least one deep-extracted paper but no perspective. Add short perspectives or state why they are missing."
  ],
  "limitations": [
    "8 of the 44 extracted papers rest on scout-written summaries, not abstracts. They include nearly all the historical, anthropological, legal, critical and sociological critique, so those positions were checked only against second-hand descriptions.",
    "P-A705186EEC is citation-level only and P-4D7D162403 was seen only in outline; P-FD9B0498AB does not discuss PMDD.",
    "Only 6 of the 44 extracted papers were read in full text.",
    "86.9% of papers with known geography are from WEIRD institutions, and no phenomenology paper was found.",
    "Many cited studies concern premenstrual syndrome or provisional PMDD, not confirmed PMDD.",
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
  "overview_md": "Premenstrual Dysphoric Disorder (PMDD) is a mood diagnosis defined by timing: severe symptoms before menstruation. This review surveyed 268 papers and deep-extracted 44. The corpus-derived Validity Index is 70.0 and the corpus-derived Controversy Index is 89.5; both describe this literature and are not measures of biological truth. How common PMDD appears depends on how it is measured. A meta-analysis of 44 studies pooled prevalence at 3.2% (95% CI 1.7%-5.9%) for confirmed diagnosis and 7.7% (5.3%-11.0%) for provisional diagnosis [P-4F98789D19]. In one sample of 127 women, daily records identified PMDD in 3.9% and a retrospective questionnaire in 34.6% [P-49129ECDFE].\n\nThe leading biological account treats PMDD as suboptimal sensitivity to neuroactive steroid hormones, not as a hormone excess [P-2DABBEEAFD]. An earlier review agreed that no hormonal abnormality had been established [P-2739043364]. The picture is incomplete: genetic studies suggest heritability but no specific contributors have been characterised, and findings do not yet form a complete account [P-3F0A18E0E9]. Imaging evidence is described as sparse and somewhat inconsistent [P-55AB253C87].\n\nAcross the 44 deep-extracted papers, framing averages 48.2% biological, 27.6% psychological and 24.2% social. The 18 biological-approach papers average 75.7% biological, while the 12 social-approach papers average 47.4% social. Interdisciplinary Cohesion is 70.9, but cohesion between the four broad approaches is only 40.6. Social exposures still matter to the evidence: among 11,973 women, probable premenstrual disorders rose with each adverse childhood experience (PR 1.12, 95% CI 1.11-1.13) [P-1B3082EF6F].\n\nThe sharpest dispute concerns medicalisation. A 1987 paper read premenstrual syndrome as a Western cultural idiom for conflicting demands on women [P-DA638D0D4F]. A later critical thesis argues that relational, economic and structural contributors were neglected as premenstrual change became a psychiatric disorder [P-4662BBA1BE]. Clinical reviewers answer that clinically significant symptoms are found globally [P-09539D1803]. Women who received the diagnosis describe both 'misdiagnosis and the lost decades' and 'a life transformed' [P-5B7A7D0E24].\n\nTreatment evidence is stronger than causal evidence. SSRIs probably reduce overall premenstrual symptoms (SMD -0.57, 95% CI -0.72 to -0.42) [P-E6520B9270], though they help many patients and not all [P-1295D236D0]. Of the 245 papers with known geography, 86.9% come from WEIRD institutions, and only 4 of the 44 deep-extracted papers come from the philosophical and critical approach.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "The corpus-derived Validity Index is 70.0. Supporters regard the disorder's cyclic cognitive-affective profile as unique among affective disorders [P-07CA6A9A25]. Confirmed diagnosis needs prospective monitoring over two cycles, and provisional diagnosis probably inflates prevalence [P-4F98789D19]. Historical work finds that the criteria became widely accepted for research but transferred poorly to practice, leaving a contested construct [P-10D2D38192].",
      "citations": [
        "P-07CA6A9A25",
        "P-4F98789D19",
        "P-10D2D38192"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "The corpus-derived Controversy Index is 89.5. For many observers the diagnosis is emblematic of unnecessary medicalization [P-62637CD20E], and its status as a primary psychiatric illness is still debated because of high comorbidity [P-5930DFD29F]. A legal analysis weighs feminist concern about invisibility against concern about labelling [P-6CDB8C6EFF].",
      "citations": [
        "P-62637CD20E",
        "P-5930DFD29F",
        "P-6CDB8C6EFF"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "The 44 deep-extracted papers average 48.2% biological, 27.6% psychological and 24.2% social framing, which describes the literature selected, not the causes of PMDD. Reviews locate the core problem in impaired GABA-A receptor response to changing allopregnanolone [P-2DABBEEAFD]. Other evidence points outward: women with 4 or more adverse childhood experiences had a prevalence ratio of 2.46 (95% CI 2.21-2.74) for probable premenstrual disorders [P-1B3082EF6F], and emotion regulation difficulties mediated the link between childhood trauma and symptoms in a small student sample [P-A650F22629].",
      "citations": [
        "P-2DABBEEAFD",
        "P-1B3082EF6F",
        "P-A650F22629"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "One history follows premenstrual syndrome from its medical 'discovery' by Robert Frank and Katharina Dalton to official codification [P-34AB6A83D0]. The APA's 1986 decision to include a premenstrual diagnosis in DSM-III-R prompted competing claims of ownership from health professions, women and science [P-647FEECC1F]. Publications then accumulated, reaching 2,833 between 1945 and 2018 [P-5D40618BCC]. Only 1 deep-extracted paper predates 2000, so no trend in framing can be drawn from that era.",
      "citations": [
        "P-34AB6A83D0",
        "P-647FEECC1F",
        "P-5D40618BCC"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "Interdisciplinary Cohesion is 70.9, but cohesion between the four broad approaches is only 40.6. PMDD was associated with a history of major depression (OR=3.6, CI=1.7-7.4) in one prospective study [P-0A3DFD4338], and with generalized anxiety disorder in an interview study (OR 7.65, 95% CI: 1.69-34.63), a wide interval [P-56D6D584E1]. A systematic review of ten papers found suicidal thoughts and attempts strongly associated with PMDD independent of psychiatric comorbidity, but not concentrated in the luteal phase [P-CEC771A226].",
      "citations": [
        "P-0A3DFD4338",
        "P-56D6D584E1",
        "P-CEC771A226"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 17 were coded mainstream consensus, 23 active debate, 3 heterodox minority and 1 historical; none was coded fringe. Heterodox positions differ in kind: one argues that menstruation has been medicalised [P-4662BBA1BE], while another proposes traditional Chinese medicine and is a review protocol without results [P-30EA583727]. Neither should be read as disproving the condition or establishing a treatment.",
      "citations": [
        "P-4662BBA1BE",
        "P-30EA583727"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "PMDD is listed as a depressive disorder [P-7D64557BED], yet its edges blur. In women who also had generalized anxiety disorder, symptoms were not relieved in the follicular phase, which complicates a purely cyclical picture [P-56D6D584E1]. One review suggests that PMDD may consist of biological subtypes [P-3F0A18E0E9], and a recent proposal would investigate suicidality as a possible criterion [P-55CEF6552C].",
      "citations": [
        "P-7D64557BED",
        "P-56D6D584E1",
        "P-3F0A18E0E9",
        "P-55CEF6552C"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "Only 6 of the 44 deep-extracted papers were read in full text; 17 report a usable sample size (median 215). Heterogeneity in pooled prevalence was very high (99%) [P-4F98789D19]. Two meta-analyses differ widely on suicide attempt, with odds ratios of 6.97 (95% CI: 2.98-16.29) [P-DF030C6BE9] and 2.13 (95% CI 1.05-3.21), the latter noting that every included PMDD diagnosis was provisional [P-CA354A73FC].",
      "citations": [
        "P-4F98789D19",
        "P-DF030C6BE9",
        "P-CA354A73FC"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "The most high-quality evidence supports SSRIs and combined oral contraceptives [P-09539D1803]. Cochrane reviewers judged continuous SSRI dosing probably more effective than luteal-phase dosing [P-E6520B9270], whereas a smaller meta-analysis of eight trials found no statistically significant difference, with a very wide interval that does not establish equivalence [P-1966DEC583]. Another review recommends nonpharmacological methods first for premenstrual syndrome, but its authors expected that result in advance and call for better studies [P-04488AE10B].",
      "citations": [
        "P-09539D1803",
        "P-E6520B9270",
        "P-1966DEC583",
        "P-04488AE10B"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "Of the 245 papers with known geography, 86.9% are from WEIRD institutions. Pooled PMDD prevalence in India was 8% across 25 studies, with very high heterogeneity [P-14845D33AE], and a questionnaire study of 755 Egyptian students gave 21.1% [P-BD9FAAC1B5]. Such gaps may partly reflect retrospective or provisional diagnosis. Treatment also varies by country: SSRIs were favoured in North America and the UK, hormones and analgesics in France, and Vitex agnus-castus in Germany [P-62637CD20E].",
      "citations": [
        "P-14845D33AE",
        "P-BD9FAAC1B5",
        "P-62637CD20E"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "Interviews with seventeen diagnosed women produced four themes: a broken woman, misdiagnosis and the lost decades, a life transformed, and negotiating the aftermath [P-5B7A7D0E24]. Diagnosis can therefore be experienced as recognition even while critics describe it as medicalisation [P-4662BBA1BE]. A 2026 doctoral thesis on living with PMDD was available only as a title page and contents, so its findings are not reported here [P-A705186EEC].",
      "citations": [
        "P-5B7A7D0E24",
        "P-4662BBA1BE",
        "P-A705186EEC"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry treats PMDD as a distinct affective disorder marked by its cyclicity [P-07CA6A9A25]. It also stresses risk, supporting routine suicide risk assessment in moderate-to-severe premenstrual disturbance [P-DF030C6BE9]. (108 surveyed; 5 deep-extracted: 43.0% bio, 43.0% psycho, 14.0% social.)",
      "primary_methods": "Diagnostic interviews, clinical review and meta-analysis.",
      "blind_spots": "Placing the disorder in the individual can obscure workload, relationships and inequality. Many studies rely on provisional diagnosis, so findings may not describe confirmed PMDD [P-CA354A73FC].",
      "key_citations": [
        "P-07CA6A9A25",
        "P-DF030C6BE9",
        "P-CA354A73FC"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience locates PMDD in the brain's response to normal hormone change, especially through the GABA-A receptor [P-2DABBEEAFD]. Imaging reports describe enhanced amygdalar and diminished fronto-cortical function [P-55AB253C87]. (32 surveyed; 4 deep-extracted: 92.0% bio, 5.8% psycho, 2.2% social.)",
      "primary_methods": "Neuroimaging, neurosteroid studies and mechanistic review.",
      "blind_spots": "Brain differences do not decide when distress counts as disorder. Reviewers call the imaging evidence sparse and somewhat inconsistent, and well-replicated features are still needed [P-55AB253C87].",
      "key_citations": [
        "P-2DABBEEAFD",
        "P-55AB253C87"
      ]
    },
    {
      "discipline": "genetics",
      "framing": "Genetic research asks why some women react strongly to ordinary hormone cycles. A 2017 review found limited evidence for a genetic basis, with familial and candidate gene studies negative or conflicting [P-C2FFD7A827]. (4 surveyed; 3 deep-extracted: 93.7% bio, 4.3% psycho, 2.0% social.)",
      "primary_methods": "Candidate gene studies, gene expression in cell lines and mouse models.",
      "blind_spots": "Mouse and cell-line findings are preclinical and cannot show how the disorder arises in women [P-1069C12D57]. Tested serotonin transporter and BDNF genotypes were not directly associated with PMDD in one small study, which cannot rule out an effect [P-7A0247EE3F].",
      "key_citations": [
        "P-C2FFD7A827",
        "P-1069C12D57",
        "P-7A0247EE3F"
      ]
    },
    {
      "discipline": "psychopharmacology",
      "framing": "Psychopharmacology defines PMDD largely through what relieves it, chiefly SSRIs and ovulation-suppressing hormones [P-09539D1803]. Newer work targets the progesterone receptor, with ulipristal acetate reducing mental symptoms compared with placebo in one trial [P-1295D236D0]. (33 surveyed; 6 deep-extracted: 83.2% bio, 10.5% psycho, 6.3% social.)",
      "primary_methods": "Randomised trials, Cochrane review and reviews of drug options.",
      "blind_spots": "Drug response does not prove a cause. Trials are often poorly reported, and side effects such as nausea and loss of libido weigh on daily life [P-E6520B9270].",
      "key_citations": [
        "P-09539D1803",
        "P-1295D236D0",
        "P-E6520B9270"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology examines how PMDD is measured, experienced and treated without drugs. A retrospective screening tool over-diagnosed premenstrual disorders in depressed women compared with daily ratings [P-FDDF23BBA0]. (19 surveyed; 5 deep-extracted: 28.0% bio, 55.0% psycho, 17.0% social.)",
      "primary_methods": "Symptom diaries, interviews, questionnaire comparison and therapy reviews.",
      "blind_spots": "A focus on coping can suggest that distress is the woman's to manage. Evidence for therapy mostly concerns premenstrual syndrome, not PMDD alone [P-04488AE10B].",
      "key_citations": [
        "P-FDDF23BBA0",
        "P-04488AE10B"
      ]
    },
    {
      "discipline": "cognitive_psychology",
      "framing": "Cognitive psychology studies whether the luteal phase changes how women process information. In one study, women with PMDD judged facial emotions more negatively than controls in the luteal phase only [P-5B6C895325]. (5 surveyed; 2 deep-extracted: 50.0% bio, 46.0% psycho, 4.0% social.)",
      "primary_methods": "Laboratory tasks repeated across cycle phases.",
      "blind_spots": "Its authors said the results would not survive correction for multiple comparisons [P-5B6C895325]. It remains unclear whether cognitive changes reflect mood or hormones, and progesterone has been neglected [P-495B6148AD].",
      "key_citations": [
        "P-5B6C895325",
        "P-495B6148AD"
      ]
    },
    {
      "discipline": "developmental_psychology",
      "framing": "Developmental research links premenstrual disorders to early life, reporting a dose-dependent association with adverse childhood experiences [P-1B3082EF6F]. It also addresses how the disorder presents and is treated in adolescents [P-7D64557BED]. (5 surveyed; 3 deep-extracted: 30.0% bio, 41.7% psycho, 28.3% social.)",
      "primary_methods": "Large cross-sectional surveys, mediation analysis and clinical review.",
      "blind_spots": "Cross-sectional recall cannot establish that adversity causes PMDD. Stressing trauma may lead women without such a history to feel overlooked.",
      "key_citations": [
        "P-1B3082EF6F",
        "P-7D64557BED"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology asks how many women meet criteria and who they are. In a prospective study, 6.4% of 513 women had PMDD, falling to 2.7% in those without previous depression [P-0A3DFD4338]. (45 surveyed; 4 deep-extracted: 33.8% bio, 30.0% psycho, 36.2% social.)",
      "primary_methods": "Community surveys, prospective daily ratings and meta-analysis.",
      "blind_spots": "Counting cases assumes that the threshold between distress and disorder is already settled. Few studies apply full DSM criteria in community settings [P-4F98789D19].",
      "key_citations": [
        "P-0A3DFD4338",
        "P-4F98789D19"
      ]
    },
    {
      "discipline": "public_health",
      "framing": "Public health looks at screening and at how attention to the topic has grown. One study advises using the PSST only for screening and confirming with daily records [P-49129ECDFE]. (4 surveyed; 3 deep-extracted: 40.0% bio, 31.7% psycho, 28.3% social.)",
      "primary_methods": "Instrument comparison, bibliometrics and small group surveys.",
      "blind_spots": "Publication counts show interest, not need. Some claims outrun the design, such as causal wording about sport from a comparison of 45 gymnasts and 40 peers [P-4B34AAB8E4].",
      "key_citations": [
        "P-49129ECDFE",
        "P-4B34AAB8E4"
      ]
    },
    {
      "discipline": "sociology",
      "framing": "Sociology studies how the diagnosis is used and contested. In five Western countries relatively few doctors diagnosed it, despite literature claiming high prevalence [P-62637CD20E]; Figert's book analyses who claimed ownership of it [P-647FEECC1F]. (4 surveyed; 2 deep-extracted: 12.5% bio, 12.5% psycho, 75.0% social.)",
      "primary_methods": "Cross-national comparison of practice and analysis of professional controversy.",
      "blind_spots": "Attention to medicalisation can understate severe symptoms and suicide risk. One further thesis was seen only in outline, so its conclusions are unknown [P-4D7D162403].",
      "key_citations": [
        "P-62637CD20E",
        "P-647FEECC1F",
        "P-4D7D162403"
      ]
    },
    {
      "discipline": "anthropology",
      "framing": "Anthropology interprets premenstrual syndrome as a cultural idiom expressing the conflicting expectation that women be both productive and reproductive [P-DA638D0D4F]. (1 surveyed; 1 deep-extracted: 10.0% bio, 15.0% psycho, 75.0% social.)",
      "primary_methods": "Cultural interpretation of illness categories.",
      "blind_spots": "The single paper dates from 1987 and predates the PMDD label. It acknowledges biopsychological determinants but does not explain why only some women in one culture are severely affected.",
      "key_citations": [
        "P-DA638D0D4F"
      ]
    },
    {
      "discipline": "bioethics_law",
      "framing": "Legal scholarship asks what PMDD means for responsibility, arguing that affected women should have access to defences that accurately reflect culpability [P-6CDB8C6EFF]. (1 surveyed; 1 deep-extracted: 25.0% bio, 30.0% psycho, 45.0% social.)",
      "primary_methods": "Doctrinal analysis informed by feminist theory.",
      "blind_spots": "A courtroom focus draws on unusual cases and may reinforce the stereotype it seeks to correct. Philosophical coverage is thin: the one philosophy paper extracted discusses disease in general, not PMDD [P-FD9B0498AB], and no phenomenology paper was found.",
      "key_citations": [
        "P-6CDB8C6EFF",
        "P-FD9B0498AB"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Neurosteroid sensitivity model",
      "tier": "mainstream_consensus",
      "core_claim": "PMDD is a disorder of suboptimal sensitivity to neuroactive steroid hormones, rooted in impaired GABA-A receptor response to changing allopregnanolone [P-2DABBEEAFD].",
      "evidence_status": "Supported by reviews of physiology and drug response, but findings do not yet fit into a complete description [P-3F0A18E0E9]. Clear and well-replicated brain features are still needed [P-55AB253C87].",
      "mainstream_response": "This is the prevailing biological account and guides new drug development [P-07CA6A9A25].",
      "citations": [
        "P-2DABBEEAFD",
        "P-3F0A18E0E9",
        "P-55AB253C87",
        "P-07CA6A9A25"
      ]
    },
    {
      "theory_name": "Serotonergic involvement and SSRI response",
      "tier": "mainstream_consensus",
      "core_claim": "Serotonin function contributes to premenstrual symptoms and is a useful treatment target; it is among the best studied systems alongside GABA [P-2739043364].",
      "evidence_status": "Moderate-certainty evidence shows that SSRIs probably reduce symptoms [P-E6520B9270]. Treatment benefit does not show that a serotonin deficit causes PMDD, and the reviewers of mechanism doubt single-transmitter explanations [P-2739043364].",
      "mainstream_response": "SSRIs are a standard treatment, while researchers also interpret their benefit through allopregnanolone and GABA [P-2DABBEEAFD].",
      "citations": [
        "P-2739043364",
        "P-E6520B9270",
        "P-2DABBEEAFD"
      ]
    },
    {
      "theory_name": "Early adversity and emotion regulation pathway",
      "tier": "active_debate",
      "core_claim": "Childhood adversity raises the likelihood of premenstrual disorders, possibly through difficulty regulating emotion [P-A650F22629].",
      "evidence_status": "A survey of 11,973 women found a dose-dependent association [P-1B3082EF6F]. The mediation finding comes from 112 students [P-A650F22629], and both designs are cross-sectional with retrospective screening.",
      "mainstream_response": "It is treated as a risk factor to be confirmed prospectively, not as a rival to hormonal accounts; a small study also found prior abuse more common in women with PMDD than in controls [P-AAC2281AA4].",
      "citations": [
        "P-A650F22629",
        "P-1B3082EF6F",
        "P-AAC2281AA4"
      ]
    },
    {
      "theory_name": "Overlap with other mood and anxiety disorders",
      "tier": "active_debate",
      "core_claim": "Some of what is diagnosed as PMDD may reflect depression or anxiety, or their worsening before menstruation, so its status as a primary illness is uncertain [P-5930DFD29F].",
      "evidence_status": "Depression biased a retrospective screening tool towards over-diagnosis [P-FDDF23BBA0]. Yet PMDD was also confirmed prospectively in 2.7% of women without previous depression, which argues against full reduction to depression [P-0A3DFD4338].",
      "mainstream_response": "Mainstream reviews maintain that PMDD differs from other affective disorders in its symptoms and cyclicity [P-07CA6A9A25].",
      "citations": [
        "P-5930DFD29F",
        "P-FDDF23BBA0",
        "P-0A3DFD4338",
        "P-07CA6A9A25"
      ]
    },
    {
      "theory_name": "Medicalisation critique",
      "tier": "heterodox_minority",
      "core_claim": "Normal premenstrual change was recast as a psychiatric disorder while social, economic and structural contributors were neglected [P-4662BBA1BE].",
      "evidence_status": "Argued in an unpublished doctoral thesis and supported in part by evidence that criteria transferred poorly to practice [P-10D2D38192]. It explains the category's history better than the severity some women report.",
      "mainstream_response": "Clinicians point to symptoms found globally [P-09539D1803] and to suicidality associated with PMDD [P-CEC771A226]; the dispute over medicalization remains open [P-62637CD20E].",
      "citations": [
        "P-4662BBA1BE",
        "P-10D2D38192",
        "P-09539D1803",
        "P-CEC771A226",
        "P-62637CD20E"
      ]
    },
    {
      "theory_name": "Western culture-specific disorder",
      "tier": "heterodox_minority",
      "core_claim": "Premenstrual syndrome is best understood as a culturally standardised way of expressing conflicting social demands on women [P-DA638D0D4F].",
      "evidence_status": "An interpretive argument from 1987 that acknowledges biopsychological determinants. Reports of the condition in India [P-14845D33AE] and Egypt [P-BD9FAAC1B5] weigh against a strictly Western condition, although shared questionnaires may carry Western categories with them.",
      "mainstream_response": "A recent scoping review states that clinically significant symptoms are found globally [P-09539D1803].",
      "citations": [
        "P-DA638D0D4F",
        "P-14845D33AE",
        "P-BD9FAAC1B5",
        "P-09539D1803"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Premenstrual Dysphoric Disorder (`premenstrual_dysphoric_disorder`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 268 | Deep Extracted: 44 | Research Depth: 92.6/100 (Comprehensive)
- Mechanical Gate: citations 185/185 (100.0%), verbatim quotes 76/76 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 268, "extracted_papers": 44, "extracted_full_text_count": 6, "full_text_count": 19, "abstract_only_count": 247, "metadata_only_count": 2, "full_text_pct": 7.1, "total_citations": 20809, "median_citations": 54.0, "median_sample_size": 215, "empirical_with_sample_n": 17, "year_min": 1987, "year_max": 2026, "unclassified_reference_edges": 651, "bps_framing_divergence": 67.2, "extracted_evidence_pyramid": {"philosophical_conceptual": 5, "qualitative": 2, "review_or_commentary": 13, "historical": 2, "meta_analysis": 6, "epidemiological_cohort": 9, "systematic_review": 6, "neuroimaging": 1}}, "approach_counts_surveyed": {"biological": 177, "psychological": 29, "social": 56, "philosophical": 6}, "discipline_counts_surveyed": {"psychiatry": 108, "neuroscience": 32, "genetics": 4, "psychopharmacology": 33, "clinical_psychology": 19, "cognitive_psychology": 5, "developmental_psychology": 5, "epidemiology": 45, "public_health": 4, "sociology": 4, "anthropology": 1, "history_of_psychiatry": 2, "philosophy_of_psychiatry": 3, "phenomenology": 0, "bioethics_law": 1, "critical_psychiatry": 1, "lived_experience": 1}, "cross_discipline_cohesion_score": 70.9, "cross_discipline_resolved_links": 340, "approach_cohesion_score": 40.6, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.4, "neuroscience": 0.333, "genetics": 0.276, "psychopharmacology": 0.0, "clinical_psychology": 0.267, "cognitive_psychology": 0.229, "developmental_psychology": 0.255, "epidemiology": 0.214, "public_health": 0.132, "sociology": 0.5}, "strongest_citation_bridges": [{"source_discipline": "neuroscience", "target_discipline": "psychopharmacology", "citation_share": 0.4, "count": 18}, {"source_discipline": "public_health", "target_discipline": "psychiatry", "citation_share": 0.421, "count": 16}, {"source_discipline": "psychiatry", "target_discipline": "psychopharmacology", "citation_share": 0.168, "count": 16}, {"source_discipline": "developmental_psychology", "target_discipline": "epidemiology", "citation_share": 0.298, "count": 14}, {"source_discipline": "developmental_psychology", "target_discipline": "psychiatry", "citation_share": 0.234, "count": 11}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 268 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"social": 12, "philosophical": 4, "biological": 18, "psychological": 10}, "bps_n_by_discipline": {"anthropology": 1, "bioethics_law": 1, "critical_psychiatry": 1, "lived_experience": 1, "psychiatry": 5, "history_of_psychiatry": 2, "sociology": 2, "philosophy_of_psychiatry": 1, "clinical_psychology": 5, "epidemiology": 4, "cognitive_psychology": 2, "neuroscience": 4, "developmental_psychology": 3, "genetics": 3, "psychopharmacology": 6, "public_health": 3}, "bps_n_by_era": {"Pre-2000": 1, "2000–2014": 11, "2015–Present": 32}, "bps_overall": {"bio": 0.482, "psycho": 0.276, "social": 0.242}, "bps_by_approach": {"biological": {"bio": 0.757, "psycho": 0.174, "social": 0.069}, "psychological": {"bio": 0.33, "psycho": 0.492, "social": 0.178}, "social": {"bio": 0.288, "psycho": 0.238, "social": 0.474}, "philosophical": {"bio": 0.21, "psycho": 0.307, "social": 0.483}}, "bps_by_discipline": {"anthropology": {"bio": 0.1, "psycho": 0.15, "social": 0.75}, "bioethics_law": {"bio": 0.25, "psycho": 0.3, "social": 0.45}, "critical_psychiatry": {"bio": 0.05, "psycho": 0.2, "social": 0.75}, "lived_experience": {"bio": 0.2, "psycho": 0.4, "social": 0.4}, "psychiatry": {"bio": 0.43, "psycho": 0.43, "social": 0.14}, "history_of_psychiatry": {"bio": 0.275, "psycho": 0.15, "social": 0.575}, "sociology": {"bio": 0.125, "psycho": 0.125, "social": 0.75}, "philosophy_of_psychiatry": {"bio": 0.34, "psycho": 0.33, "social": 0.33}, "clinical_psychology": {"bio": 0.28, "psycho": 0.55, "social": 0.17}, "epidemiology": {"bio": 0.338, "psycho": 0.3, "social": 0.362}, "cognitive_psychology": {"bio": 0.5, "psycho": 0.46, "social": 0.04}, "neuroscience": {"bio": 0.92, "psycho": 0.058, "social": 0.022}, "developmental_psychology": {"bio": 0.3, "psycho": 0.417, "social": 0.283}, "genetics": {"bio": 0.937, "psycho": 0.043, "social": 0.02}, "psychopharmacology": {"bio": 0.832, "psycho": 0.105, "social": 0.063}, "public_health": {"bio": 0.4, "psycho": 0.317, "social": 0.283}}, "bps_by_era": {"Pre-2000": {"bio": 0.1, "psycho": 0.15, "social": 0.75}, "2000–2014": {"bio": 0.386, "psycho": 0.227, "social": 0.387}, "2015–Present": {"bio": 0.527, "psycho": 0.297, "social": 0.176}}, "evidence_pyramid": {"review_or_commentary": 158, "epidemiological_cohort": 31, "meta_analysis": 12, "rct": 25, "qualitative": 6, "systematic_review": 12, "neuroimaging": 9, "philosophical_conceptual": 7, "historical": 8}, "weird_analysis": {"weird_pct": 86.9, "non_weird_pct": 13.1, "unknown_geo_count": 23, "known_geo_count": 245, "by_region": {"North America": 125, "Western & Northern Europe": 70, "East & Southeast Asia": 15, "Southern & Eastern Europe": 11, "Middle East & North Africa": 8, "Oceania": 7, "South Asia": 5, "Latin America": 4}, "top_countries": [{"country": "US", "count": 110}, {"country": "SE", "count": 28}, {"country": "CA", "count": 15}, {"country": "GB", "count": 14}, {"country": "DE", "count": 9}, {"country": "CN", "count": 7}, {"country": "AU", "count": 6}, {"country": "IT", "count": 6}, {"country": "NL", "count": 6}, {"country": "IN", "count": 5}]}, "epistemic_distribution": {"active_debate": 23, "heterodox_minority": 3, "historical": 1, "mainstream_consensus": 17}, "validity_index": 70.0, "controversy_index": 89.5, "literature_comorbidity_updates": [{"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": 3.6, "co_occurrence_pct": null, "likelihood_score": 0.73, "supporting_paper_count": 2, "supporting_paper_ids": ["P-FDDF23BBA0", "P-0A3DFD4338"], "description": "Symptom overlap leads to over-diagnosis by the PSST; no co-occurrence figure given."}, {"target_id": "generalized_anxiety_disorder", "target_name": "Generalized Anxiety Disorder", "odds_ratio": 7.65, "co_occurrence_pct": null, "likelihood_score": 0.89, "supporting_paper_count": 1, "supporting_paper_ids": ["P-56D6D584E1"], "description": "95% CI: 1.69-34.63; wide interval."}]}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-2DABBEEAFD] (2020) Allopregnanolone in premenstrual dysphoric disorder (PMDD): Evidence for dysregulated sensitivity to GABA-A receptor mod | disc=neuroscience | tier=mainstream_consensus | n=N/A | bps=(0.90/0.07/0.03) | findings: Conceptualises PMDD as a disorder of suboptimal sensitivity to neuroactive steroid hormones, centred on impaired GABA-A receptor response to changing allopregnanolone.; Reads SSRI response and new GABA-A targeting drugs as evidence for impaired allopregnanolone-GABA function. | quotes: "PMDD can be conceptualized as a disorder of suboptimal sensitivity to neuroactive steroid hormones (NASs)." (Sensitivity model.) | "the literature supports the hypothesis that PMDD pathophysiology is rooted in impaired GABA A -R response to dynamic ALLO fluctuations across the menstrual cycle" (Authors' conclusion.)
- [P-07CA6A9A25] (2015) Premenstrual Dysphoric Disorder: Epidemiology and Treatment | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.80/0.15/0.05) | findings: Holds that PMDD's cyclic cognitive-affective profile is unique among affective disorders.; Proposes neurosteroids as a possible key contributor and a target for drug development. | quotes: "is unique from that of other affective disorders in its symptoms and cyclicity" (Distinctness claim.) | "Neurosteroids may be a key contributor to PMDD's clinical presentation and etiology, and represent a potential avenue for drug development." (Mechanism and treatment target.)
- [P-495B6148AD] (2020) Cognition, The Menstrual Cycle, and Premenstrual Disorders: A Review | disc=cognitive_psychology | tier=active_debate | n=N/A | bps=(0.60/0.35/0.05) | findings: A narrative review finds a lack of consistent findings on cognitive functioning across the menstrual cycle.; It remains unclear whether cognitive disturbances in premenstrual disorders reflect mood symptoms or hormonal dysregulation or sensitivity.; Most studies focused on estrogen and neglected hormones such as progesterone. | quotes: "Cognitive research involving premenstrual disorders is in its infancy" (State of the field.) | "there is a lack of consistent findings regarding cognitive functioning across the menstrual cycle" (Main conclusion.)
- [P-DF030C6BE9] (2021) Suicidal Risk in Women with Premenstrual Syndrome and Premenstrual Dysphoric Disorder: A Systematic Review and Meta-Anal | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.35/0.45/0.20) | findings: Pooled odds of suicide attempt were higher in women with PMDD (OR: 6.97; 95% CI: 2.98-16.29), with ten of thirteen studies in the meta-analysis.; An estimate for suicide attempt of OR: 1.85 (95% CI: 0.77 to 4.46) was not significant; the source text is damaged here but the conclusions suggest it refers to PMS.; The authors support routine suicide risk assessment in moderate-to-severe premenstrual disturbance. | quotes: "women with PMDD are almost seven times at higher risk of suicide attempt (OR: 6.97; 95% CI: 2.98-16.29" (Pooled attempt risk; packet paper P-CA354A73FC reports a much smaller OR.) | "Women with PMDD and PMS are at higher risk of suicidality compared with women without premenstrual disturbances." (Main conclusion.)
- [P-14845D33AE] (2021) Prevalence of premenstrual syndrome and premenstrual dysphoric disorder in India: A systematic review and meta-analysis | disc=epidemiology | tier=mainstream_consensus | n=8542 | bps=(0.30/0.25/0.45) | findings: Across 25 studies with 8542 participants in India, pooled prevalence was 43% for PMS and 8% for PMDD.; Heterogeneity was very high for all estimates; the PMDD interval printed in the abstract (0.60-0.10) appears to contain a typographical error. | quotes: "The pooled prevalence of PMS and PMDD were 43% (95% CI: 0.35-0.50) and 8% (95% CI: 0.60-0.10) respectively." (Pooled estimates as printed.) | "The heterogeneity for all the estimates was very high and could be explained through several factors involved within and between studies." (Heterogeneity.)
- [P-5B7A7D0E24] (2020) Women's experiences of receiving a diagnosis of premenstrual dysphoric disorder: a qualitative investigation | disc=clinical_psychology | tier=mainstream_consensus | n=17 | bps=(0.25/0.45/0.30) | findings: Interviews with seventeen women diagnosed with PMDD gave four themes: a broken woman, misdiagnosis and the lost decades, a life transformed, and negotiating the aftermath.; The authors say PMDD often seems indistinguishable from other mental health difficulties, which makes diagnosis hard. | quotes: "(1) A broken woman, (2) Misdiagnosis and the lost decades, (3) A life transformed and (4) Negotiating the aftermath" (Main themes.) | "there needs to be a greater understanding and awareness of PMDD within both the medical and lay communities" (Authors' recommendation.)
- [P-CEC771A226] (2021) Suicidality in women with Premenstrual Dysphoric Disorder: a systematic literature review | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.30/0.55/0.15) | findings: Across ten papers, suicidal thoughts, ideation, plans and attempts were strongly associated with PMDD, independent of psychiatric co-morbidities.; Attempts by women with PMDD were not more severe, nor more frequent in the luteal phase, than those of attempters without PMDD. | quotes: "suicidal thoughts, ideation, plans and attempts were strongly associated with experiences of PMDD and that these findings were independent of psychiatric co-morbidities" (Main association.) | "women with PMDD did not present with more severe risk profiles for suicide attempts (in terms of frequency, impulsivity and lethality)" (Qualifying null finding.)
- [P-3F0A18E0E9] (2023) Towards understanding the biology of premenstrual dysphoric disorder: From genes to GABA | disc=neuroscience | tier=mainstream_consensus | n=N/A | bps=(0.93/0.05/0.02) | findings: Identifies abnormal central nervous system response to fluctuating neuroactive steroids as a key contributor.; Genetic studies suggest heritability but no specific contributors have been characterised, and imaging studies are limited.; Suggests PMDD may consist of biological subtypes. | quotes: "Overall the findings across studies do not yet fit together into a complete description of the underlying biology of PMDD." (Limits of biological knowledge.) | "Genetic studies suggest heritability, yet specific genetic contributors have not been characterized." (Genetic evidence.)
- [P-1B3082EF6F] (2022) Association between adverse childhood experiences and premenstrual disorders: a cross-sectional analysis of 11,973 women | disc=developmental_psychology | tier=mainstream_consensus | n=11973 | bps=(0.15/0.40/0.45) | findings: The number of adverse childhood experiences was linearly associated with probable premenstrual disorders (PR 1.12 per ACE, 95% CI 1.11-1.13).; Women with 4 or more ACEs had a prevalence ratio of 2.46 (95% CI 2.21-2.74) compared with those with none; the association was stronger for PMDD than PMS.; The design is cross-sectional with retrospective screening, and the authors ask for prospective confirmation. | quotes: "childhood adverse experiences are associated with PMDs in a dose-dependent manner" (Main conclusion.) | "The number of ACEs was linearly associated with PMDs (fully-adjusted PR 1.12 per ACE, 95% CI 1.11-1.13)." (Dose-response estimate.)
- [P-5D40618BCC] (2021) Trends in Research Related to Premenstrual Syndrome and Premenstrual Dysphoric Disorder From 1945 to 2018: A Bibliometri | disc=public_health | tier=mainstream_consensus | n=N/A | bps=(0.40/0.35/0.25) | findings: Identified 2,833 publications on PMS and PMDD from 1945 to 2018, with annual output rising over time with fluctuations.; Menstrual cycle, depression and ovarian hormones were the research hotspots; the USA published most. | quotes: "We identified 2,833 publications on PMS and PMDD research from 1945 to 2018, and the annual publication number increased with time, with fluctuations." (Growth of the literature.)
- [P-1069C12D57] (2020) Epigenetic intersection of BDNF Val66Met genotype with premenstrual dysphoric disorder transcriptome in a cross-species  | disc=genetics | tier=active_debate | n=N/A | bps=(0.95/0.03/0.02) | findings: In a mouse study, estradiol add-back induced anxiety-like and depression-like behaviour in mice heterozygous for BDNF Met but not in wild-type mice.; Comparison of mouse hippocampus with cell lines from women with PMDD and controls found common epigenetic biomarkers; this is preclinical evidence. | quotes: "Little is known about the genetic and epigenetic factors that increase the risk to develop PMDD." (State of genetic knowledge.) | "we discovered common epigenetic biomarkers that transcend species and cell types" (Cross-species claim.)
- [P-E6520B9270] (2024) Selective serotonin reuptake inhibitors for premenstrual syndrome and premenstrual dysphoric disorder | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.88/0.09/0.03) | findings: SSRIs probably reduce overall self-rated premenstrual symptoms (SMD -0.57, 95% CI -0.72 to -0.42; 12 studies, 1742 participants; moderate-certainty evidence).; Continuous dosing was probably more effective than luteal-phase dosing (SMD -0.69 versus -0.39; P = 0.03 for subgroup difference).; Adverse effects included nausea (OR 3.30), insomnia (OR 1.99) and sexual dysfunction or decreased libido (OR 2.32); poor reporting of methods was the main weakness across 34 RCTs. | quotes: "SSRIs probably reduce overall self-rated premenstrual symptoms in women with PMS and PMDD (SMD -0.57, 95% CI -0.72 to -0.42" (Main efficacy estimate.) | "SSRI treatment was probably more effective when administered continuously than when administered only in the luteal phase" (Dosing comparison; packet paper P-1966DEC583 found no significant difference.)
- [P-7A0247EE3F] (2014) Emotional fronto-cingulate cortex activation and brain derived neurotrophic factor polymorphism in premenstrual dysphori | disc=genetics | tier=active_debate | n=62 | bps=(0.93/0.05/0.02) | findings: Serotonin transporter and BDNF Val66Met genotypes were not directly associated with PMDD in 31 patients and 31 controls.; In an imaging subset of 16 patients and 15 controls, patients had lower fronto-cingulate activation; BDNF Met carriers with PMDD had lower luteal activation than Met-carrying controls. | quotes: "Genotypes were not directly associated with PMDD." (Null genetic association.) | "The results provide suggestive evidence of impaired emotion-induced fronto-cingulate cortex activation in PMDD patients." (Imaging claim, hedged by the authors.)
- [P-AAC2281AA4] (2007) Persistent alterations in biological profiles in women with abuse histories: influence of premenstrual dysphoric disorde | disc=clinical_psychology | tier=active_debate | n=67 | bps=(0.55/0.30/0.15) | findings: A greater proportion of women with PMDD (25 studied) than of 42 controls had prior abuse.; Abused women had lower norepinephrine and higher heart rates regardless of PMDD status; greater vascular resistance and blood pressure appeared only in PMDD women with abuse. | quotes: "A greater proportion of PMDD women had prior abuse compared with non-PMDD women." (Abuse history.) | "Greater VRI and BP at rest and during stress were seen only in PMDD women with abuse." (Interaction with PMDD.)
- [P-5B6C895325] (2007) Facial emotion discrimination across the menstrual cycle in women with premenstrual dysphoric disorder (PMDD) and contro | disc=cognitive_psychology | tier=active_debate | n=55 | bps=(0.40/0.57/0.03) | findings: Women with PMDD (n=28) showed more negative judgments of facial emotion than controls (n=27) in the luteal phase only.; The authors state that the significance levels were modest and would not withstand correction for multiple comparisons. | quotes: "Women with PMDD display a luteal phase-dependent impairment (negative bias) in the processing of non-verbal affective information." (Main claim.) | "The levels of significance obtained were modest and would not withstand correction for multiple comparisons." (Statistical limit.)
- [P-55AB253C87] (2020) Neuroimaging premenstrual dysphoric disorder: A systematic and critical review | disc=neuroscience | tier=active_debate | n=361 | bps=(0.92/0.06/0.02) | findings: Eighteen neuroimaging publications (n = 361 subjects) report enhanced amygdalar and diminished fronto-cortical function and greater cerebellar grey matter volume.; The authors call the evidence sparsely studied and somewhat inconsistent, and say well-replicated features are needed. | quotes: "Clear and well-replicated neurobiological features of PMDD are needed to promote timely diagnoses" (Replication need.) | "their characterization remains sparsely studied and somewhat inconsistent" (State of the imaging evidence.)
- [P-4F98789D19] (2024) The prevalence of premenstrual dysphoric disorder: Systematic review and meta-analysis | disc=epidemiology | tier=mainstream_consensus | n=50659 | bps=(0.35/0.30/0.35) | findings: Across 44 studies and 50,659 participants, pooled prevalence was 3.2 % (95 % confidence intervals: 1.7 %-5.9 %) for confirmed and 7.7 % (5.3 %-11.0 %) for provisional diagnosis.; Heterogeneity was very high (99 %), and few studies used full DSM criteria in community settings.; Confirmed diagnosis requires prospective monitoring over two cycles; provisional diagnosis probably inflates prevalence. | quotes: "Studies relying on provisional diagnosis are likely to produce artificially high prevalence rates." (Method effect on prevalence.) | "The pooled prevalence was 3.2 % (95 % confidence intervals: 1.7 %-5.9 %) for confirmed and 7.7 % (95 % confidence intervals: 5.3 %-11.0 %) for provisional diagnosis." (Pooled prevalence.)
- [P-7D64557BED] (2022) Premenstrual syndrome and premenstrual dysphoric disorder in adolescents | disc=developmental_psychology | tier=mainstream_consensus | n=N/A | bps=(0.70/0.20/0.10) | findings: The pathophysiology is described as unclear, with sensitivity to hormonal fluctuation, serotonergic activity, progesterone and GABA all hypothesised to contribute.; Severe PMS and PMDD typically require drug treatment (SSRIs, oral contraceptives, GnRH agonists or estrogen); CBT, diet, exercise and others may help some people. | quotes: "PMDD, affecting a smaller percentage of women, is characterized by more severe symptoms and is listed as a depressive disorder" (Nosological placement.) | "While the pathophysiology of these premenstrual disorders remains unclear, it has been hypothesized that sensitivity to hormonal fluctuations during the luteal phase" (Hypothesised mechanism.)
- [P-09539D1803] (2022) Management of Premenstrual Dysphoric Disorder: A Scoping Review | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.80/0.12/0.08) | findings: A scoping review of 194 studies finds the most high-quality evidence for SSRIs and combined oral contraceptives, with GnRH agonists and surgery showing efficacy in refractory cases.; Evidence for nutraceuticals, acupuncture and yoga is limited by variable study quality.; States that PMS was first argued to be culturally bound but that clinically significant symptoms are found globally. | quotes: "The most high-quality evidence can be found for the use of selective serotonin reuptake inhibitors (SSRIs) and combined oral contraceptives (COCs)" (Treatment ranking.) | "There has been considerable debate as well as heterogeneity in guidelines across disciplines regarding the appropriate diagnostic criteria" (Criteria dispute.)
- [P-A650F22629] (2020) Childhood Trauma and Premenstrual Symptoms: The Role of Emotion Regulation | disc=developmental_psychology | tier=active_debate | n=112 | bps=(0.05/0.65/0.30) | findings: Premenstrual symptoms increased with childhood trauma (r = .282), and the relationship was completely mediated by emotion regulation difficulties.; A cross-sectional student sample of 112 with retrospective screening; the reported counts and percentages (22 as 18.6%, 16 as 13.6 %) do not match a base of 112. | quotes: "The number and severity of premenstrual symptoms increased with more childhood trauma (r = .282), and this relationship was completely mediated by emotion regulation difficulties." (Mediation result.)
- [P-0A3DFD4338] (2002) Prevalence and predictors of premenstrual dysphoric disorder (PMDD) in older premenopausal women. The Harvard Study of M | disc=epidemiology | tier=mainstream_consensus | n=513 | bps=(0.30/0.30/0.40) | findings: PMDD was confirmed in 33 of 513 women (6.4%) who completed prospective ratings, and in 2.7% without a previous history of depression.; PMDD was associated with a history of major depression (OR=3.6, CI=1.7-7.4), lower education (OR=2.3, CI=1.1-4.9) and current smoking (OR=4.1, CI=1.5-11.1).; Only 513 of 976 women agreed to prospective recording, and only one cycle was assessed. | quotes: "The diagnosis of PMDD was confirmed in 33 of 513 women (6.4%) who completed the prospective evaluation with daily records." (Prospective prevalence.) | "Symptoms were assessed over the course of one menstrual cycle." (Limit against the two-cycle standard.)
- [P-FD9B0498AB] (2008) Concepts of Disease and Health (Stanford Encyclopedia of Philosophy) | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.34/0.33/0.33) | findings: Contrasts a naturalistic model of disease, based on failure of natural function, with a constructivist position; the text shown does not discuss PMDD.; States that it is very difficult to find an interesting philosophical or scientific cleavage between diseases and other complaints.; Describes the social model of disability, on which disability is a mere difference and disadvantage arises from how society is set up. | quotes: "disease is an abstract kind that is realized in different ways (Carter" (One account of disease as a kind.) | "health insists that it is not just the absence of disease but the" (Positive conception of health (line break in source limits the quote).)
- [P-1295D236D0] (2023) New Pharmacological Approaches to the Management of Premenstrual Dysphoric Disorder | disc=psychopharmacology | tier=active_debate | n=N/A | bps=(0.93/0.05/0.02) | findings: SSRIs help many but not all patients; ulipristal acetate reduced mental symptoms compared with placebo in one randomised controlled trial.; Long-term efficacy, safety and viability of selective progesterone receptor modulators still need study.; The putative mechanism is maladaptive neural reactivity to gonadal hormone fluctuations. | quotes: "Treatment with selective serotonin reuptake inhibitors represents a valid solution to manage PMDD for many, but not all, patients." (Limits of standard treatment.) | "They also call for studies on the long-term efficacy, safety, and viability of SPRMs in female individuals during their fertile age" (Evidence gap.)
- [P-49129ECDFE] (2018) Premenstrual Syndrome Diagnosis: A Comparative Study between the Daily Record of Severity of Problems (DRSP) and the Pre | disc=public_health | tier=active_debate | n=127 | bps=(0.30/0.45/0.25) | findings: Among 127 women, prospective daily records gave PMDD in 3.9% while the retrospective PSST gave 34.6%.; Agreement was poor (Kappa = 0.12), and the PSST had high sensitivity (79%) but low specificity (33.3%).; The authors advise using the PSST only for screening, with daily records to confirm. | quotes: "The PSST had a high sensitivity (79%) and a low specificity (33.3%) for PMS/PMDD diagnosis." (Screening accuracy.) | "Positive PMS/PMDD cases by PSST should be further evaluated by DRSP to confirm the diagnosis." (Recommendation.)
- [P-1966DEC583] (2023) Intermittent selective serotonin reuptake inhibitors for premenstrual syndromes: A systematic review and meta-analysis o | disc=psychopharmacology | tier=active_debate | n=460 | bps=(0.88/0.10/0.02) | findings: Eight trials with 460 participants showed no statistically significant difference between intermittent and continuous SSRI dosing in response (odds ratio: 1.0, 95% CI 0.23-4.31), dropout or symptom change.; The confidence interval for response is very wide and all studies had a moderate or high risk of bias, so equivalence is not established.; The authors favour more use of intermittent dosing because it avoids potential withdrawal symptoms. | quotes: "All studies had a moderate or high risk of bias." (Evidence quality.) | "Since intermittent dosing avoids the potential for withdrawal symptoms, it should be considered more commonly in this patient population." (Authors' recommendation.)
- [P-4B34AAB8E4] (2019) Menstrual Cycle Disorders in Professional Female Rhythmic Gymnasts | disc=public_health | tier=active_debate | n=85 | bps=(0.50/0.15/0.35) | findings: In 45 professional gymnasts aged 15-17 and 40 non-athlete peers, the authors conclude that competitive sport promotes PMS and PMDD and that intensive training before menarche delays it.; Alcohol and coffee consumption were named as risk factors; the sample was small and no effect sizes appear in the abstract. | quotes: "competitive sport promotes premenstrual syndrome and premenstrual dysphoric disorder" (Authors' causal wording from an observational comparison.)
- [P-BD9FAAC1B5] (2021) Prevalence, phenomenology and personality characteristics of premenstrual dysphoric disorder among female students at Za | disc=epidemiology | tier=active_debate | n=755 | bps=(0.40/0.35/0.25) | findings: PMDD was found in 159 of 755 students (21.1%) in a cross-sectional questionnaire study, far above the 1%–8% the paper cites for women generally.; Related factors included longer and heavier bleeding, dysmenorrhea, family history of PMS, being a medical student, high neuroticism and low extroversion and agreeableness.; Most frequently reported symptoms were overeating or food cravings (84.2%), fatigue (83.6%) and depressed mood (82.0%). | quotes: "Premenstrual dysphoric disorder was found in 159 out of 755 students (21.1%)." (Questionnaire-based prevalence.) | "low extroversion and agreeableness, and high neuroticism were also significant PMDD risk factors" (Personality correlates.)
- [P-FDDF23BBA0] (2021) The Influence of Depression on Biased Diagnosis of Premenstrual Syndrome and Premenstrual Dysphoric Disorder by the PSST | disc=clinical_psychology | tier=active_debate | n=215 | bps=(0.20/0.65/0.15) | findings: Among 215 women, the retrospective PSST over-diagnosed PMS/PMDD in the depressed group, unlike daily symptom ratings.; PMDD is estimated at around 3–5% of women of reproductive age, falling to 1 to 2% with strict DSM criteria. | quotes: "the PSST over-diagnosed PMS/PMDD in the depressed group but not in the group of women without PMS/PMDD" (Measurement bias.) | "a retrospective diagnosis with PSST can be more sensitive to mood disorders and cycle phases than a prospective diagnosis with a daily symptoms calendar" (Authors' caution.)
- [P-30EA583727] (2020) Traditional Chinese medicine on treating premenstrual syndrome and premenstrual dysphoric disorder: A protocol for syste | disc=psychopharmacology | tier=heterodox_minority | n=N/A | bps=(0.65/0.15/0.20) | findings: A protocol for a systematic review of randomized trials of traditional Chinese medicine in PMS/PMDD; it reports no results.; Risk of bias and GRADE assessments are planned. | quotes: "Clinical evidence suggests that traditional Chinese medicine (TCM) may ease PMS/PMDD symptoms." (Rationale, not a finding.)
- [P-C2FFD7A827] (2017) Reproductive Affective Disorders: a Review of the Genetic Evidence for Premenstrual Dysphoric Disorder and Postpartum De | disc=genetics | tier=active_debate | n=N/A | bps=(0.93/0.05/0.02) | findings: Finds limited evidence so far for a genetic basis for PMDD, with familial and candidate gene studies negative or conflicting.; Evidence is stronger for postpartum depression, but only when onset is shortly after delivery. | quotes: "limited evidence so far for the genetic basis for PMDD, with both familial and candidate gene studies having negative or conflicting results" (Genetic evidence for PMDD.) | "There is more evidence for a genetic basis for PPD than for PMDD" (Comparison of the two disorders.)
- [P-5930DFD29F] (2016) Premenstrual Dysphoric Disorder Without Comorbid Psychiatric Conditions: A Systematic Review of Therapeutic Options | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.85/0.12/0.03) | findings: Across 55 studies of women without psychiatric comorbidity, SSRIs (especially paroxetine and fluoxetine) and low-dose oral estroprogestins were judged the best options.; Treatment of PMDD as a primary psychiatric illness is described as still debated because of high comorbidity.; Light therapy, CBT, supplements and herbal medicines showed promise but need further study. | quotes: "its treatment as a primary psychiatric illness is still debated, because of the high prevalence of other mental disturbances in PMDD patients" (Disorder-status debate.) | "clear clinical guidelines for PMDD patients not suffering from comorbid mental conditions are not yet available" (Guideline gap.)
- [P-62637CD20E] (2009) Diagnosing and treating premenstrual syndrome in five western nations | disc=sociology | tier=active_debate | n=N/A | bps=(0.20/0.10/0.70) | findings: Relatively few doctors in any of five countries diagnosed PMS/PMDD, despite literature claiming high prevalence.; Practitioners in North America and the UK favoured SSRIs, while hormones and analgesics dominated in France and Vitex agnus-castus in Germany.; Describes the diagnoses as controversial and, for many, emblematic of unnecessary medicalization. | quotes: "Relatively few doctors in any country diagnose women as suffering from PMS/PMDD, despite significant national variations in frequency of diagnosis" (Low diagnosis rates in practice.) | "on the other they are for many emblematic of unnecessary medicalization of natural physiological processes" (Medicalisation dispute.)
- [P-56D6D584E1] (2020) Association between Generalized Anxiety Disorder and Premenstrual Dysphoric Disorder in a Diagnostic Interviewing Study | disc=psychiatry | tier=active_debate | n=196 | bps=(0.25/0.65/0.10) | findings: The odds ratio for PMDD in women with generalized anxiety disorder was 7.65 (95% CI: 1.69-34.63), from 100 women with PMDD and 96 controls.; The association was completely mediated by depression and partially by behavior inhibition and irritability.; In women with both conditions, symptoms were not relieved in the follicular phase. | quotes: "The odds ratio of women with GAD having PMDD was 7.65 (95% CI: 1.69-34.63) in relation to those without it." (Comorbidity estimate.) | "Anxiety, depression, and irritability symptoms in women with PMDD and GAD were not relieved in the follicular phase." (Challenge to clean cyclicity.)
- [P-04488AE10B] (2021) Short report: cognitive behavioral therapy - a primary mode for premenstrual syndrome management: systematic literature  | disc=clinical_psychology | tier=active_debate | n=N/A | bps=(0.10/0.80/0.10) | findings: All 32 identified studies found a significant reduction in PMS, up to complete remission, with nonpharmacological interventions.; Recommends nonpharmacological methods as the primary mode for PMS management, against guidance that favours SSRIs or ovulation suppression first.; The authors hypothesised this result in advance and call for more high-quality research; the focus is PMS rather than PMDD alone. | quotes: "Nonpharmacological methods can be recommended as the primary mode for PMS management." (Challenge to drug-first guidance.) | "Most severe PMS forms required one-to-one CBT." (Need in severe cases.)
- [P-CA354A73FC] (2021) Suicidality in patients with premenstrual dysphoric disorder-A systematic review and meta-analysis | disc=psychiatry | tier=mainstream_consensus | n=8532 | bps=(0.35/0.45/0.20) | findings: Six studies with 8 532 participants linked PMDD to suicidal ideation (OR=2.34, 95% CI 1.50-3.18), attempt (OR=2.13, 95% CI 1.05-3.21) and plan (OR=2.24, 95% CI 1.03-3.45).; The PMDD diagnosis should be considered provisional in all the included studies. | quotes: "The diagnosis of PMDD should be considered "provisional" in all the included studies." (Main limitation.) | "PMDD was associated with an increased risk of suicidal ideation (odds ratio [OR]=2.34, 95% confidence interval [CI]=1.50-3.18" (Ideation estimate.)
- [P-2739043364] (2012) Pathophysiology of premenstrual syndrome and premenstrual dysphoric disorder | disc=neuroscience | tier=mainstream_consensus | n=N/A | bps=(0.93/0.05/0.02) | findings: Symptoms are triggered by events after ovulation but are not tied to defined concentrations of any specific hormone, and no hormonal abnormality has been established.; The GABA and serotonin systems are the best studied, though the authors doubt that PMS comes down to individual neurotransmitters. | quotes: "Although evidence for a hormonal abnormality has not been established, the symptoms of the premenstrual disorders are related to the production of progesterone by the ovary." (Hormone relation without abnormality.) | "PMS is ultimately not likely to be related to the dysregulation of individual neurotransmitters" (Caution against single-transmitter accounts.)
- [P-647FEECC1F] (1996) Women and the Ownership of PMS: The Structuring of a Psychiatric Disorder | disc=sociology | abstract: Studies the controversy around the APA's 1986 decision to include a premenstrually related diagnosis in DSM-III-R. Analyses competing ownership claims in three domains: health and mental health, women, and science.
- [P-10D2D38192] (2008) The biomedical standardization of premenstrual syndrome | disc=history_of_psychiatry | tier=active_debate | n=N/A | bps=(0.25/0.15/0.60) | findings: Traces PMS in French, British and American medical literature from 1950 to 2004.; Finds that criteria including PMDD became widely accepted for research but transferred poorly to practice, leaving PMDD a contested disease construct. | quotes: "Finds that criteria including PMDD became widely accepted for research but transferred poorly to practice, leaving PMDD a contested disease construct." (Research-practice gap. [Quoted text is the scout's summary in the packet, not the authors')
- [P-DA638D0D4F] (1987) Premenstrual syndrome as a Western culture-specific disorder | disc=anthropology | tier=active_debate | n=N/A | bps=(0.10/0.15/0.75) | findings: Interprets PMS as a standardised cultural idiom expressing conflicting expectations that women be both productive and reproductive.; Acknowledges biopsychological determinants but holds that the condition is best understood socioculturally.; Concerns PMS and predates the PMDD label. | quotes: "Interprets PMS as a standardised cultural idiom expressing conflicting expectations that women be both productive and reproductive." (Culture-specific account of PMS. [Quoted text is the scout's summary in the packet, not th)
- [P-6CDB8C6EFF] (2012) “That Time of Month:” Premenstrual Dysphoric Disorder in the Criminal Law-Another Look | disc=bioethics_law | tier=active_debate | n=N/A | bps=(0.25/0.30/0.45) | findings: Argues that women with PMDD should have access to a range of defences that accurately reflect culpability.; Weighs feminist concerns about both invisibility and labelling, and compares PMDD with other disordered states affecting capacity. | quotes: "Argues that women with PMDD should have access to a range of defences that accurately reflect culpability." (Legal position. [Quoted text is the scout's summary in the packet, not the authors' own wo)
- [P-A705186EEC] (2026) Women’s experiences of living with premenstrual dysphoric disorder (PMDD) | disc=lived_experience | tier=active_debate | n=N/A | bps=(0.20/0.40/0.40) | findings: Only the title page and contents were available, so no findings are extracted; the title concerns women's experiences of living with PMDD. | quotes: "Citation seen only (title page and contents), so findings are not summarised." (Citation-level record; BPS weights are placeholders resting on the title only. [Quoted tex)
- [P-55CEF6552C] (2025) Suicidality should be considered for inclusion in the diagnostic criteria for PMDD | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.40/0.45/0.15) | findings: Argues that suicidality is common enough in PMDD to be investigated for possible inclusion in its diagnostic criteria.; Rests the case on patient-survey and meta-analytic evidence. | quotes: "Argues that suicidality is common enough in PMDD to be investigated for possible inclusion in its criteria" (Proposed criteria change. [Quoted text is the scout's summary in the packet, not the autho)
- [P-4662BBA1BE] (2013) Medicalising menstruation: the case of Premenstrual Dysphoric Disorder and DSM 5 | disc=critical_psychiatry | tier=heterodox_minority | n=N/A | bps=(0.05/0.20/0.75) | findings: Explores how premenstrual changes evolved from a normal biological fact into a psychiatric disorder.; Argues that the literature neglected relational, social, economic, cultural and structural contributors. | quotes: "Explores how premenstrual changes evolved from a normal biological fact into a psychiatric disorder." (Medicalisation thesis. [Quoted text is the scout's summary in the packet, not the authors')
- [P-4D7D162403] (2003) A Sociological Analysis of Premenstrual Syndrome | disc=sociology | tier=heterodox_minority | n=N/A | bps=(0.05/0.15/0.80) | findings: Treats PMS and PMDD alongside hysteria, menopause and culture-bound syndrome in an analysis of medicalisation.; Only the title page, keywords and contents of this unpublished thesis were seen, so its conclusions are not known. | quotes: "Treats PMS and PMDD alongside hysteria, menopause and culture-bound syndrome in an analysis of medicalisation." (Scope of the thesis. [Quoted text is the scout's summary in the packet, not the authors' o)
- [P-34AB6A83D0] (2016) The Genesis of Premenstrual Syndrome | disc=history_of_psychiatry | tier=historical | n=N/A | bps=(0.30/0.15/0.55) | findings: Follows PMS from its medical 'discovery' by Robert Frank and Katharina Dalton to official codification, at both scientific and sociocultural levels. | quotes: "Follows PMS from its medical 'discovery' (Robert Frank, Katharina Dalton) to official codification, at both scientific and sociocultural levels." (Historical trajectory. [Quoted text is the scout's summary in the packet, not the authors')

## Executive Hub Draft To Audit
### Overview
Premenstrual Dysphoric Disorder (PMDD) is a mood diagnosis defined by timing: severe symptoms before menstruation. This review surveyed 268 papers and deep-extracted 44. The corpus-derived Validity Index is 70.0 and the corpus-derived Controversy Index is 89.5; both describe this literature and are not measures of biological truth. How common PMDD appears depends on how it is measured. A meta-analysis of 44 studies pooled prevalence at 3.2% (95% CI 1.7%-5.9%) for confirmed diagnosis and 7.7% (5.3%-11.0%) for provisional diagnosis [P-4F98789D19]. In one sample of 127 women, daily records identified PMDD in 3.9% and a retrospective questionnaire in 34.6% [P-49129ECDFE].

The leading biological account treats PMDD as suboptimal sensitivity to neuroactive steroid hormones, not as a hormone excess [P-2DABBEEAFD]. An earlier review agreed that no hormonal abnormality had been established [P-2739043364]. The picture is incomplete: genetic studies suggest heritability but no specific contributors have been characterised, and findings do not yet form a complete account [P-3F0A18E0E9]. Imaging evidence is described as sparse and somewhat inconsistent [P-55AB253C87].

Across the 44 deep-extracted papers, framing averages 48.2% biological, 27.6% psychological and 24.2% social. The 18 biological-approach papers average 75.7% biological, while the 12 social-approach papers average 47.4% social. Interdisciplinary Cohesion is 70.9, but cohesion between the four broad approaches is only 40.6. Social exposures still matter to the evidence: among 11,973 women, probable premenstrual disorders rose with each adverse childhood experience (PR 1.12, 95% CI 1.11-1.13) [P-1B3082EF6F].

The sharpest dispute concerns medicalisation. A 1987 paper read premenstrual syndrome as a Western cultural idiom for conflicting demands on women [P-DA638D0D4F]. A later critical thesis argues that relational, economic and structural contributors were neglected as premenstrual change became a psychiatric disorder [P-4662BBA1BE]. Clinical reviewers answer that clinically significant symptoms are found globally [P-09539D1803]. Women who received the diagnosis describe both 'misdiagnosis and the lost decades' and 'a life transformed' [P-5B7A7D0E24].

Treatment evidence is stronger than causal evidence. SSRIs probably reduce overall premenstrual symptoms (SMD -0.57, 95% CI -0.72 to -0.42) [P-E6520B9270], though they help many patients and not all [P-1295D236D0]. Of the 245 papers with known geography, 86.9% come from WEIRD institutions, and only 4 of the 44 deep-extracted papers come from the philosophical and critical approach.

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): The corpus-derived Validity Index is 70.0. Supporters regard the disorder's cyclic cognitive-affective profile as unique among affective disorders [P-07CA6A9A25]. Confirmed diagnosis needs prospective monitoring over two cycles, and provisional diagnosis probably inflates prevalence [P-4F98789D19]. Historical work finds that the criteria became widely accepted for research but transferred poorly to practice, leaving a contested construct [P-10D2D38192]. ['P-07CA6A9A25', 'P-4F98789D19', 'P-10D2D38192']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): The corpus-derived Controversy Index is 89.5. For many observers the diagnosis is emblematic of unnecessary medicalization [P-62637CD20E], and its status as a primary psychiatric illness is still debated because of high comorbidity [P-5930DFD29F]. A legal analysis weighs feminist concern about invisibility against concern about labelling [P-6CDB8C6EFF]. ['P-62637CD20E', 'P-5930DFD29F', 'P-6CDB8C6EFF']
- **biopsychosocial_balance** (Biopsychosocial Balance): The 44 deep-extracted papers average 48.2% biological, 27.6% psychological and 24.2% social framing, which describes the literature selected, not the causes of PMDD. Reviews locate the core problem in impaired GABA-A receptor response to changing allopregnanolone [P-2DABBEEAFD]. Other evidence points outward: women with 4 or more adverse childhood experiences had a prevalence ratio of 2.46 (95% CI 2.21-2.74) for probable premenstrual disorders [P-1B3082EF6F], and emotion regulation difficulties mediated the link between childhood trauma and symptoms in a small student sample [P-A650F22629]. ['P-2DABBEEAFD', 'P-1B3082EF6F', 'P-A650F22629']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): One history follows premenstrual syndrome from its medical 'discovery' by Robert Frank and Katharina Dalton to official codification [P-34AB6A83D0]. The APA's 1986 decision to include a premenstrual diagnosis in DSM-III-R prompted competing claims of ownership from health professions, women and science [P-647FEECC1F]. Publications then accumulated, reaching 2,833 between 1945 and 2018 [P-5D40618BCC]. Only 1 deep-extracted paper predates 2000, so no trend in framing can be drawn from that era. ['P-34AB6A83D0', 'P-647FEECC1F', 'P-5D40618BCC']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): Interdisciplinary Cohesion is 70.9, but cohesion between the four broad approaches is only 40.6. PMDD was associated with a history of major depression (OR=3.6, CI=1.7-7.4) in one prospective study [P-0A3DFD4338], and with generalized anxiety disorder in an interview study (OR 7.65, 95% CI: 1.69-34.63), a wide interval [P-56D6D584E1]. A systematic review of ten papers found suicidal thoughts and attempts strongly associated with PMDD independent of psychiatric comorbidity, but not concentrated in the luteal phase [P-CEC771A226]. ['P-0A3DFD4338', 'P-56D6D584E1', 'P-CEC771A226']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 17 were coded mainstream consensus, 23 active debate, 3 heterodox minority and 1 historical; none was coded fringe. Heterodox positions differ in kind: one argues that menstruation has been medicalised [P-4662BBA1BE], while another proposes traditional Chinese medicine and is a review protocol without results [P-30EA583727]. Neither should be read as disproving the condition or establishing a treatment. ['P-4662BBA1BE', 'P-30EA583727']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): PMDD is listed as a depressive disorder [P-7D64557BED], yet its edges blur. In women who also had generalized anxiety disorder, symptoms were not relieved in the follicular phase, which complicates a purely cyclical picture [P-56D6D584E1]. One review suggests that PMDD may consist of biological subtypes [P-3F0A18E0E9], and a recent proposal would investigate suicidality as a possible criterion [P-55CEF6552C]. ['P-7D64557BED', 'P-56D6D584E1', 'P-3F0A18E0E9', 'P-55CEF6552C']
- **evidence_quality_replication** (Evidence Quality & Replication Health): Only 6 of the 44 deep-extracted papers were read in full text; 17 report a usable sample size (median 215). Heterogeneity in pooled prevalence was very high (99%) [P-4F98789D19]. Two meta-analyses differ widely on suicide attempt, with odds ratios of 6.97 (95% CI: 2.98-16.29) [P-DF030C6BE9] and 2.13 (95% CI 1.05-3.21), the latter noting that every included PMDD diagnosis was provisional [P-CA354A73FC]. ['P-4F98789D19', 'P-DF030C6BE9', 'P-CA354A73FC']
- **treatment_landscape** (Treatment & Intervention Landscape): The most high-quality evidence supports SSRIs and combined oral contraceptives [P-09539D1803]. Cochrane reviewers judged continuous SSRI dosing probably more effective than luteal-phase dosing [P-E6520B9270], whereas a smaller meta-analysis of eight trials found no statistically significant difference, with a very wide interval that does not establish equivalence [P-1966DEC583]. Another review recommends nonpharmacological methods first for premenstrual syndrome, but its authors expected that result in advance and call for better studies [P-04488AE10B]. ['P-09539D1803', 'P-E6520B9270', 'P-1966DEC583', 'P-04488AE10B']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): Of the 245 papers with known geography, 86.9% are from WEIRD institutions. Pooled PMDD prevalence in India was 8% across 25 studies, with very high heterogeneity [P-14845D33AE], and a questionnaire study of 755 Egyptian students gave 21.1% [P-BD9FAAC1B5]. Such gaps may partly reflect retrospective or provisional diagnosis. Treatment also varies by country: SSRIs were favoured in North America and the UK, hormones and analgesics in France, and Vitex agnus-castus in Germany [P-62637CD20E]. ['P-14845D33AE', 'P-BD9FAAC1B5', 'P-62637CD20E']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): Interviews with seventeen diagnosed women produced four themes: a broken woman, misdiagnosis and the lost decades, a life transformed, and negotiating the aftermath [P-5B7A7D0E24]. Diagnosis can therefore be experienced as recognition even while critics describe it as medicalisation [P-4662BBA1BE]. A 2026 doctoral thesis on living with PMDD was available only as a title page and contents, so its findings are not reported here [P-A705186EEC]. ['P-5B7A7D0E24', 'P-4662BBA1BE', 'P-A705186EEC']

### Discipline Perspectives
- **psychiatry**: Psychiatry treats PMDD as a distinct affective disorder marked by its cyclicity [P-07CA6A9A25]. It also stresses risk, supporting routine suicide risk assessment in moderate-to-severe premenstrual disturbance [P-DF030C6BE9]. (108 surveyed; 5 deep-extracted: 43.0% bio, 43.0% psycho, 14.0% social.) | Methods: Diagnostic interviews, clinical review and meta-analysis. | Blind spots: Placing the disorder in the individual can obscure workload, relationships and inequality. Many studies rely on provisional diagnosis, so findings may not describe confirmed PMDD [P-CA354A73FC].
- **neuroscience**: Neuroscience locates PMDD in the brain's response to normal hormone change, especially through the GABA-A receptor [P-2DABBEEAFD]. Imaging reports describe enhanced amygdalar and diminished fronto-cortical function [P-55AB253C87]. (32 surveyed; 4 deep-extracted: 92.0% bio, 5.8% psycho, 2.2% social.) | Methods: Neuroimaging, neurosteroid studies and mechanistic review. | Blind spots: Brain differences do not decide when distress counts as disorder. Reviewers call the imaging evidence sparse and somewhat inconsistent, and well-replicated features are still needed [P-55AB253C87].
- **genetics**: Genetic research asks why some women react strongly to ordinary hormone cycles. A 2017 review found limited evidence for a genetic basis, with familial and candidate gene studies negative or conflicting [P-C2FFD7A827]. (4 surveyed; 3 deep-extracted: 93.7% bio, 4.3% psycho, 2.0% social.) | Methods: Candidate gene studies, gene expression in cell lines and mouse models. | Blind spots: Mouse and cell-line findings are preclinical and cannot show how the disorder arises in women [P-1069C12D57]. Tested serotonin transporter and BDNF genotypes were not directly associated with PMDD in one small study, which cannot rule out an effect [P-7A0247EE3F].
- **psychopharmacology**: Psychopharmacology defines PMDD largely through what relieves it, chiefly SSRIs and ovulation-suppressing hormones [P-09539D1803]. Newer work targets the progesterone receptor, with ulipristal acetate reducing mental symptoms compared with placebo in one trial [P-1295D236D0]. (33 surveyed; 6 deep-extracted: 83.2% bio, 10.5% psycho, 6.3% social.) | Methods: Randomised trials, Cochrane review and reviews of drug options. | Blind spots: Drug response does not prove a cause. Trials are often poorly reported, and side effects such as nausea and loss of libido weigh on daily life [P-E6520B9270].
- **clinical_psychology**: Clinical psychology examines how PMDD is measured, experienced and treated without drugs. A retrospective screening tool over-diagnosed premenstrual disorders in depressed women compared with daily ratings [P-FDDF23BBA0]. (19 surveyed; 5 deep-extracted: 28.0% bio, 55.0% psycho, 17.0% social.) | Methods: Symptom diaries, interviews, questionnaire comparison and therapy reviews. | Blind spots: A focus on coping can suggest that distress is the woman's to manage. Evidence for therapy mostly concerns premenstrual syndrome, not PMDD alone [P-04488AE10B].
- **cognitive_psychology**: Cognitive psychology studies whether the luteal phase changes how women process information. In one study, women with PMDD judged facial emotions more negatively than controls in the luteal phase only [P-5B6C895325]. (5 surveyed; 2 deep-extracted: 50.0% bio, 46.0% psycho, 4.0% social.) | Methods: Laboratory tasks repeated across cycle phases. | Blind spots: Its authors said the results would not survive correction for multiple comparisons [P-5B6C895325]. It remains unclear whether cognitive changes reflect mood or hormones, and progesterone has been neglected [P-495B6148AD].
- **developmental_psychology**: Developmental research links premenstrual disorders to early life, reporting a dose-dependent association with adverse childhood experiences [P-1B3082EF6F]. It also addresses how the disorder presents and is treated in adolescents [P-7D64557BED]. (5 surveyed; 3 deep-extracted: 30.0% bio, 41.7% psycho, 28.3% social.) | Methods: Large cross-sectional surveys, mediation analysis and clinical review. | Blind spots: Cross-sectional recall cannot establish that adversity causes PMDD. Stressing trauma may lead women without such a history to feel overlooked.
- **epidemiology**: Epidemiology asks how many women meet criteria and who they are. In a prospective study, 6.4% of 513 women had PMDD, falling to 2.7% in those without previous depression [P-0A3DFD4338]. (45 surveyed; 4 deep-extracted: 33.8% bio, 30.0% psycho, 36.2% social.) | Methods: Community surveys, prospective daily ratings and meta-analysis. | Blind spots: Counting cases assumes that the threshold between distress and disorder is already settled. Few studies apply full DSM criteria in community settings [P-4F98789D19].
- **public_health**: Public health looks at screening and at how attention to the topic has grown. One study advises using the PSST only for screening and confirming with daily records [P-49129ECDFE]. (4 surveyed; 3 deep-extracted: 40.0% bio, 31.7% psycho, 28.3% social.) | Methods: Instrument comparison, bibliometrics and small group surveys. | Blind spots: Publication counts show interest, not need. Some claims outrun the design, such as causal wording about sport from a comparison of 45 gymnasts and 40 peers [P-4B34AAB8E4].
- **sociology**: Sociology studies how the diagnosis is used and contested. In five Western countries relatively few doctors diagnosed it, despite literature claiming high prevalence [P-62637CD20E]; Figert's book analyses who claimed ownership of it [P-647FEECC1F]. (4 surveyed; 2 deep-extracted: 12.5% bio, 12.5% psycho, 75.0% social.) | Methods: Cross-national comparison of practice and analysis of professional controversy. | Blind spots: Attention to medicalisation can understate severe symptoms and suicide risk. One further thesis was seen only in outline, so its conclusions are unknown [P-4D7D162403].
- **anthropology**: Anthropology interprets premenstrual syndrome as a cultural idiom expressing the conflicting expectation that women be both productive and reproductive [P-DA638D0D4F]. (1 surveyed; 1 deep-extracted: 10.0% bio, 15.0% psycho, 75.0% social.) | Methods: Cultural interpretation of illness categories. | Blind spots: The single paper dates from 1987 and predates the PMDD label. It acknowledges biopsychological determinants but does not explain why only some women in one culture are severely affected.
- **bioethics_law**: Legal scholarship asks what PMDD means for responsibility, arguing that affected women should have access to defences that accurately reflect culpability [P-6CDB8C6EFF]. (1 surveyed; 1 deep-extracted: 25.0% bio, 30.0% psycho, 45.0% social.) | Methods: Doctrinal analysis informed by feminist theory. | Blind spots: A courtroom focus draws on unusual cases and may reinforce the stereotype it seeks to correct. Philosophical coverage is thin: the one philosophy paper extracted discusses disease in general, not PMDD [P-FD9B0498AB], and no phenomenology paper was found.

### Theory Comparisons
- **Neurosteroid sensitivity model** [mainstream_consensus]: PMDD is a disorder of suboptimal sensitivity to neuroactive steroid hormones, rooted in impaired GABA-A receptor response to changing allopregnanolone [P-2DABBEEAFD]. | Evidence: Supported by reviews of physiology and drug response, but findings do not yet fit into a complete description [P-3F0A18E0E9]. Clear and well-replicated brain features are still needed [P-55AB253C87]. | Mainstream: This is the prevailing biological account and guides new drug development [P-07CA6A9A25].
- **Serotonergic involvement and SSRI response** [mainstream_consensus]: Serotonin function contributes to premenstrual symptoms and is a useful treatment target; it is among the best studied systems alongside GABA [P-2739043364]. | Evidence: Moderate-certainty evidence shows that SSRIs probably reduce symptoms [P-E6520B9270]. Treatment benefit does not show that a serotonin deficit causes PMDD, and the reviewers of mechanism doubt single-transmitter explanations [P-2739043364]. | Mainstream: SSRIs are a standard treatment, while researchers also interpret their benefit through allopregnanolone and GABA [P-2DABBEEAFD].
- **Early adversity and emotion regulation pathway** [active_debate]: Childhood adversity raises the likelihood of premenstrual disorders, possibly through difficulty regulating emotion [P-A650F22629]. | Evidence: A survey of 11,973 women found a dose-dependent association [P-1B3082EF6F]. The mediation finding comes from 112 students [P-A650F22629], and both designs are cross-sectional with retrospective screening. | Mainstream: It is treated as a risk factor to be confirmed prospectively, not as a rival to hormonal accounts; a small study also found prior abuse more common in women with PMDD than in controls [P-AAC2281AA4].
- **Overlap with other mood and anxiety disorders** [active_debate]: Some of what is diagnosed as PMDD may reflect depression or anxiety, or their worsening before menstruation, so its status as a primary illness is uncertain [P-5930DFD29F]. | Evidence: Depression biased a retrospective screening tool towards over-diagnosis [P-FDDF23BBA0]. Yet PMDD was also confirmed prospectively in 2.7% of women without previous depression, which argues against full reduction to depression [P-0A3DFD4338]. | Mainstream: Mainstream reviews maintain that PMDD differs from other affective disorders in its symptoms and cyclicity [P-07CA6A9A25].
- **Medicalisation critique** [heterodox_minority]: Normal premenstrual change was recast as a psychiatric disorder while social, economic and structural contributors were neglected [P-4662BBA1BE]. | Evidence: Argued in an unpublished doctoral thesis and supported in part by evidence that criteria transferred poorly to practice [P-10D2D38192]. It explains the category's history better than the severity some women report. | Mainstream: Clinicians point to symptoms found globally [P-09539D1803] and to suicidality associated with PMDD [P-CEC771A226]; the dispute over medicalization remains open [P-62637CD20E].
- **Western culture-specific disorder** [heterodox_minority]: Premenstrual syndrome is best understood as a culturally standardised way of expressing conflicting social demands on women [P-DA638D0D4F]. | Evidence: An interpretive argument from 1987 that acknowledges biopsychological determinants. Reports of the condition in India [P-14845D33AE] and Egypt [P-BD9FAAC1B5] weigh against a strictly Western condition, although shared questionnaires may carry Western categories with them. | Mainstream: A recent scoping review states that clinically significant symptoms are found globally [P-09539D1803].
