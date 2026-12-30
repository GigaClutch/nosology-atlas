# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`circadian_rhythm_sleep_wake`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/circadian_rhythm_sleep_wake/04_hub_revised.json`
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
      "claim": "Yet 43% of 182 clinically diagnosed DSPD patients showed no circadian delay by melatonin onset [P-CBF07692C0], so the diagnosis and the mechanism do not fully coincide.",
      "cited_paper_id": "P-CBF07692C0",
      "verdict": "supported",
      "note": "Sample, percentages and method match, and the inference is close to the paper's own statement that clock timing is unlikely to explain these patients' difficulty. The draft uses this result consistently against the misalignment model."
    },
    {
      "module_id": "lived_experience_epistemic",
      "claim": "Young people with DSPD describe a delay relative to conventional norms that causes difficulty at school and work [P-37F39A7452].",
      "cited_paper_id": "P-37F39A7452",
      "verdict": "overstated",
      "note": "In the digest it is the paper that 'situates the disorder as delay relative to conventional norms'; the finding from the nine participants is that they cope with varied challenges. An authors' framing is presented as patient testimony, repeated in the lived-experience perspective, then used as evidence for the social-norms theory."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "Guidelines endorse timed melatonin for several groups at second-tier confidence, but recommend against it in elderly people with dementia [P-626875F6A1].",
      "cited_paper_id": "P-626875F6A1",
      "verdict": "partially_supported",
      "note": "What is stated is right, but the same guideline also endorses light therapy for advanced sleep-wake phase disorder, delayed phase disorder in youth and elderly people with dementia, and advises against sleep-promoting medication in the last group. Leaving out light therapy misdescribes the recommended care."
    },
    {
      "module_id": "nosology_heterogeneity",
      "claim": "among nurses shift work disorder was 54.2% with scales and questionnaires but 32.9% with ICSD-2 criteria [P-578C99409E]",
      "cited_paper_id": "P-578C99409E",
      "verdict": "supported",
      "note": "Both figures match. The ICSD-3 figure of 40.2% is left out, and it matters: it is higher than ICSD-2 here, whereas P-FF709E34AA associated ICSD-3 with lower prevalence, a conflict the draft does not mention."
    },
    {
      "module_id": "controversy_fault_lines",
      "claim": "Whether a rhythm counts as disordered depends partly on social schedules, and ableism and stigma shape how delayed sleepers are seen [P-7BD40D1131].",
      "cited_paper_id": "P-7BD40D1131",
      "verdict": "overstated",
      "note": "The digest supports the ableism and stigma half only. The paper argues that medicine has neglected these disorders and calls for accommodation in care, which is a plea for recognition; listing it as the lead source of a 'medicalisation critique' blurs or reverses its position."
    },
    {
      "module_id": "evidence_quality_replication",
      "claim": "a PER3 association rested on 23 patients [P-795A231AF6], and a PER2 variant reached P = 0.026 after six variants were tested [P-42FED2F8BE]",
      "cited_paper_id": "P-42FED2F8BE",
      "verdict": "supported",
      "note": "Patient count, P value and number of variants tested match both digests. The conclusion that candidate-gene evidence is fragile is fair, and the lack of specificity is reported elsewhere in the draft."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "In New Zealand, self-identified DSPD did not differ in prevalence between Māori and non-Māori adults but was higher in more deprived areas [P-D147C5A808].",
      "cited_paper_id": "P-D147C5A808",
      "verdict": "supported",
      "note": "Both results match, and 'self-identified' is kept. The 54% response rate, a source of possible bias, is not mentioned."
    },
    {
      "module_id": "lived_experience_epistemic",
      "claim": "Trials rarely capture this: a systematic review found that reporting of light therapy users' experiences, expectations and adverse effects was poor [P-E2A49AB74C].",
      "cited_paper_id": "P-E2A49AB74C",
      "verdict": "partially_supported",
      "note": "The poor-reporting finding is accurate. The same review found low attrition and largely positive reported experiences, which the draft leaves out, so the reader gets only the unfavourable half."
    }
  ],
  "disciplinary_balance_score": 80,
  "disciplinary_balance_note": "The biological tilt is stated openly (59.1% over 44 papers), and sociology, law and lived experience are given space with honest notes on how little they rest on. Balance across the disorders themselves is poor: the draft is almost wholly about delayed sleep and shift work, and the lack of a history or philosophy perspective is not explained.",
  "fringe_fairness_score": 84,
  "fringe_fairness_note": "The mouse study of a traditional formula is correctly kept away from any claim about people, and debate over the clock model is shown as a mainstream scientific dispute. The social critique is treated respectfully, but its theory entry merges a call for more recognition with a critique of medicalisation.",
  "tier_consistency_score": 80,
  "tier_consistency_note": "All metrics I checked match the analytics, and the weak basis of the 80.0 cohesion score (80 links) and the ban on era trends are handled well. Consistency suffers from the light-therapy omission, from two shift-work meta-analyses left unreconciled, and from reuse of one authors' framing as independent patient evidence.",
  "flagged_caveats": [
    "Overstated claim, overview. Replace 'Young people with DSPD describe a delay relative to conventional norms that causes difficulty at school and work [P-37F39A7452].' with 'An interview study of nine young people with DSPD found coping with varied challenges to be the core theme, and its authors frame the disorder as a delay relative to conventional norms that brings school, work and emotional difficulties [P-37F39A7452].'",
    "Same fix in the lived_experience perspective. Replace 'People with delayed sleep describe being out of step with conventional norms, with consequences for school, work and emotions [P-37F39A7452].' with 'Nine young people with delayed sleep described coping with varied challenges, which the authors interpret as a delay relative to conventional norms [P-37F39A7452].' In the social-norms theory, do not call this independent interview support.",
    "Overstated claim, social norms theory. Replace 'Whether a rhythm counts as disordered depends partly on social schedules, and ableism and stigma shape how delayed sleepers are seen [P-7BD40D1131].' with 'Ableism and stigma shape how delayed sleepers are seen, and medicine has neglected these disorders, so justice and accommodation belong in care [P-7BD40D1131]; separately, sociological work examines chronobiology's entanglement with medicine and finds a picture that extends beyond medicalisation alone [P-9A650A3D53].'",
    "Partially supported claim, treatment_landscape. Replace 'Guidelines endorse timed melatonin for several groups at second-tier confidence, but recommend against it in elderly people with dementia [P-626875F6A1].' with 'The 2015 guideline endorses, at second-tier confidence, timed melatonin for several groups and light therapy for advanced phase disorder, for delayed phase disorder in youth and for elderly people with dementia; in that last group it recommends against melatonin and sleep-promoting medication [P-626875F6A1].' The Traditional formula entry should likewise name light therapy.",
    "Partially supported claim, lived_experience_epistemic: add that attrition from light therapy was low and reported experiences were largely positive [P-E2A49AB74C].",
    "Unreconciled evidence on shift work disorder: P-FF709E34AA links ICSD-3 criteria to lower prevalence than ICSD-2, while P-578C99409E reports 40.2% with ICSD-3 and 32.9% with ICSD-2. State the conflict, and note beside each other that the pooled figures are 26.5% across 29 studies and 45.5% among nurses.",
    "Coverage gap: the hub presents itself as covering all circadian disorders but reports nothing on advanced phase disorder, although P-D147C5A808 gives 0.25% to 7.13%, and very little on irregular or non-24-hour types. Add one sentence saying that the evidence mostly concerns delayed sleep and shift work.",
    "Historical_trajectory: 'has since neglected' adds a time sequence that is not in the digest for P-7BD40D1131; drop 'since'. No history or philosophy perspective is given (1 and 2 papers surveyed) and the reason should be stated.",
    "Controversy_fault_lines: frequent relapse should be paired with the same paper's statement that circadian treatments are efficacious at least in the short term [P-C529CD0446].",
    "The CBT plus bright light trial's follow-up covered only 15 treated adolescents with no control group, so its durability is unknown [P-8403B3E722]."
  ],
  "limitations": [
    "Several cited works are citation-level only (P-3C7D42C330, P-E5584ADD41, P-8D69E2DCF5, P-270D3DE67A, P-AD83796AA9, P-03FE18D19A); both cognitive psychology papers are in this group.",
    "Digest entries for scouted papers, including the sociological, legal, historical and lived-experience ones, rest on scout-written summaries and not on the authors' wording.",
    "Only 4 of the 44 extracted papers were read in full text, and 15 report a usable sample size.",
    "83.8% of papers with known geography are from WEIRD institutions; there is no anthropology, phenomenology or critical psychiatry paper.",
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
  "overview_md": "Circadian Rhythm Sleep-Wake Disorders (CRSWD) look, at first, like the clearest biological category in the sleep field. This review surveyed 223 papers and deep-extracted 44. The corpus-derived Validity Index is 76.8 and the corpus-derived Controversy Index is 78.8; both describe this literature and are not measures of biological truth. The standard model defines the disorders as misalignment between the body's internal clock and the external light-dark cycle [P-AC5C69B7CF]. One striking support is a CRY1 gene variant that lengthens the molecular clock's period and is linked to a hereditary form of delayed sleep phase disorder (DSPD) [P-9FC77C1D32].\n\nThe central challenge comes from measurement. Of 182 patients clinically diagnosed with DSPD, 57% had a circadian delay by melatonin onset and 43% did not [P-CBF07692C0]. Frequent relapse after circadian treatment has led researchers to suspect causes beyond clock delay [P-C529CD0446]. Prevalence is similarly unstable: in a New Zealand survey, DSPD ranged from 1.51% to 8.90% depending on the definition used [P-D147C5A808]. Shift work disorder pooled at 26.5% (95% CI 21.0–32.8%) across 29 studies, but with very high heterogeneity (I2 98.5%) [P-FF709E34AA].\n\nAcross the 44 deep-extracted papers, framing averages 59.1% biological, 20.3% psychological and 20.6% social. The 22 biological-approach papers average 81.3% biological, while the 10 social-approach papers average 44.0% social. Interdisciplinary Cohesion is high at 80.0, but it rests on only 80 resolved links, and cohesion between the four broad approaches is much lower at 46.2. This matters because the social environment helps to define the problem. Quick shift changes carried the largest reported risk for shift work disorder in a meta-analysis of nurses [P-578C99409E], and DSPD was more prevalent in deprived areas [P-D147C5A808].\n\nCritical and first-person work asks whose schedule counts as normal. Young people with DSPD describe a delay relative to conventional norms that causes difficulty at school and work [P-37F39A7452]. Skolnik and Abbott argue that ableism shapes how circadian disorders are understood and that delayed types attract greater stigma [P-7BD40D1131]. Sociologists describe a picture that extends within and beyond medicalisation [P-9A650A3D53].\n\nTreatment evidence is real but narrow. Melatonin advanced sleep onset in DSPD without significantly changing wake-up or total sleep time [P-3935231BE7], and the 2015 American guideline left the remaining treatments and populations without a recommendation because data were insufficient or absent [P-626875F6A1]. Among the 197 papers with known geography, 83.8% come from WEIRD institutions, and only two extracted papers come from lived-experience research.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "The corpus-derived Validity Index is 76.8, reflecting a well-supported clock mechanism but weaker clinical diagnosis. A CRY1 variant with an allele frequency of up to 0.6% lengthens the circadian period and is linked to familial DSPD [P-9FC77C1D32]. Yet 43% of 182 clinically diagnosed DSPD patients showed no circadian delay by melatonin onset [P-CBF07692C0], so the diagnosis and the mechanism do not fully coincide.",
      "citations": [
        "P-9FC77C1D32",
        "P-CBF07692C0"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "The corpus-derived Controversy Index is 78.8. The main scientific dispute is whether delayed sleep is chiefly a clock problem, since relapse after circadian treatment is frequent and other causes have been proposed [P-C529CD0446]. The main social dispute concerns norms: sociologists examine chronobiology's entanglement with medicine [P-9A650A3D53], and others argue that stigma, justice and accommodation belong in care [P-7BD40D1131].",
      "citations": [
        "P-C529CD0446",
        "P-9A650A3D53",
        "P-7BD40D1131"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "The 44 deep-extracted papers average 59.1% biological, 20.3% psychological and 20.6% social framing, a clear biological tilt in the literature selected. Evidence still points to several levels: CRSWD in visually impaired people was associated with absent light perception but also with unemployment and living alone [P-0B82E75E76]. Evening and night light can alter human rhythms, though its exact relationship to these disorders remains to be established [P-21A8ABC4FA].",
      "citations": [
        "P-0B82E75E76",
        "P-21A8ABC4FA"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "An early clinical description in 1988 covered 22 adolescents who struggled to fall asleep at a socially acceptable time [P-A07C151A2D], followed by a psychiatric journal review in 1995, known here only at citation level [P-03FE18D19A]. A 2024 ethics article argues that medicine has since neglected these disorders [P-7BD40D1131]. With only 2 extracted papers from before 2000, no trend in framing can be drawn.",
      "citations": [
        "P-A07C151A2D",
        "P-03FE18D19A",
        "P-7BD40D1131"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "Interdisciplinary Cohesion is 80.0, though based on just 80 resolved links, and cohesion between the four broad approaches is 46.2. Clinically, delayed sleep-wake phase disorder is often associated with ADHD, autism, substance use, anxiety and depression, with no rates given [P-597054843D]. Among 202 nurses, those at high risk of shift work disorder had higher depression scores, an association that does not establish cause [P-9FD274A506]. Legal work extends the topic to liability, workplace regulation and disability law [P-93096BE123].",
      "citations": [
        "P-597054843D",
        "P-9FD274A506",
        "P-93096BE123"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 24 were coded mainstream consensus, 17 active debate, 2 historical and 1 heterodox minority; none was coded fringe. The heterodox paper tests a traditional Chinese formula in a mouse model of Alzheimer's disease, so it offers no evidence of benefit in people [P-0A99D6D163]. The more consequential debate is within the mainstream, over whether insomnia-like cognitive processes help maintain delayed sleep [P-3C7D42C330].",
      "citations": [
        "P-0A99D6D163",
        "P-3C7D42C330"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "The disorders divide into intrinsic types, with an altered internal rhythm, and extrinsic types driven by environment, such as shift work or jet lag [P-E522380E7C]. Boundaries are unstable: DSPD prevalence ranged from 1.51% to 8.90% by definition [P-D147C5A808], and among nurses shift work disorder was 54.2% with scales and questionnaires but 32.9% with ICSD-2 criteria [P-578C99409E]. One field study notes that the criteria for shift work disorder are not particularly specific [P-BDBF314205].",
      "citations": [
        "P-E522380E7C",
        "P-D147C5A808",
        "P-578C99409E",
        "P-BDBF314205"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "Only 4 of the 44 deep-extracted papers were read in full text, and 15 report a usable sample size (median 182). Candidate-gene evidence is fragile: a PER3 association rested on 23 patients [P-795A231AF6], and a PER2 variant reached P = 0.026 after six variants were tested [P-42FED2F8BE]. Objective tools are improving, with a two-sample blood test predicting melatonin phase at R2 0.90, but no testing in patients is reported in the text available [P-11F87417F2].",
      "citations": [
        "P-795A231AF6",
        "P-42FED2F8BE",
        "P-11F87417F2"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "Melatonin shortened sleep-onset latency in DSPD by 23.27 minutes (95% CI 4.83–41.72), without significant change in wake-up or total sleep time [P-3935231BE7]. In 49 adolescents, CBT plus bright light left 13% still meeting DSPD criteria against 82% on the waitlist, though dropout was 18% and component effects were not separated [P-8403B3E722]. Guidelines endorse timed melatonin for several groups at second-tier confidence, but recommend against it in elderly people with dementia [P-626875F6A1].",
      "citations": [
        "P-3935231BE7",
        "P-8403B3E722",
        "P-626875F6A1"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "Among the 197 papers with known geography, 83.8% are from WEIRD institutions. In New Zealand, self-identified DSPD did not differ in prevalence between Māori and non-Māori adults but was higher in more deprived areas [P-D147C5A808]. Occupation and disability also shape risk: pooled shift work disorder prevalence among nurses was 45.5% (95% CI 39.2–51.8%) [P-578C99409E], and CRSWD affected 33.1% of 157 visually impaired Japanese participants [P-0B82E75E76].",
      "citations": [
        "P-D147C5A808",
        "P-578C99409E",
        "P-0B82E75E76"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "Nine young people with DSPD described coping with varied challenges as their central experience [P-37F39A7452]. Eleven treated with light and melatonin reported an advanced sleep phase and better self-evaluation, but also costs and losses from following the protocol [P-2AC7491620]. Trials rarely capture this: a systematic review found that reporting of light therapy users' experiences, expectations and adverse effects was poor [P-E2A49AB74C].",
      "citations": [
        "P-37F39A7452",
        "P-2AC7491620",
        "P-E2A49AB74C"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry and sleep medicine treat these conditions as diagnosable disorders with guideline-based care [P-626875F6A1]. The same field also questions whether clock delay alone explains delayed sleep [P-C529CD0446]. (86 surveyed; 5 deep-extracted: 59.0% bio, 26.4% psycho, 14.6% social.)",
      "primary_methods": "Clinical guidelines, evidence reviews, sleep logs and actigraphy.",
      "blind_spots": "A diagnosis based on reported sleep timing may not reveal whether the clock is delayed. Actigraphy often differs from patients' logs, and neither shows why a schedule is required [P-21701D33A7].",
      "key_citations": [
        "P-626875F6A1",
        "P-C529CD0446",
        "P-21701D33A7"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience explains sleep timing through the interaction of circadian and homeostatic regulation, understood conceptually but only in part mechanistically [P-4B1DEB802C]. Evening and night light can shift the system [P-21A8ABC4FA]. (35 surveyed; 5 deep-extracted: 80.4% bio, 11.0% psycho, 8.6% social.)",
      "primary_methods": "Melatonin timing, polysomnography or actigraphy, light studies and blood biomarkers.",
      "blind_spots": "Laboratory conditions remove the jobs, homes and school timetables that produce much misalignment. A phase marker measures timing, not distress.",
      "key_citations": [
        "P-4B1DEB802C",
        "P-21A8ABC4FA"
      ]
    },
    {
      "discipline": "genetics",
      "framing": "Genetics seeks clock-gene variants behind extreme sleep timing, with a CRY1 variant in familial DSPD as the clearest example here [P-9FC77C1D32]. Common-variant findings, such as PER2 in a Japanese sample, are statistically weaker and not specific to the disorder [P-42FED2F8BE]. (13 surveyed; 6 deep-extracted: 91.8% bio, 3.3% psycho, 4.9% social.)",
      "primary_methods": "Family studies, candidate-gene association and DNA methylation analysis.",
      "blind_spots": "Rare familial cases may not represent most patients. Case groups are small, and genes cannot explain why a late rhythm becomes a problem in a given society.",
      "key_citations": [
        "P-9FC77C1D32",
        "P-42FED2F8BE"
      ]
    },
    {
      "discipline": "psychopharmacology",
      "framing": "Psychopharmacology aims to resynchronise the clock, chiefly through melatonin and related receptor agonists [P-3935231BE7]. Tasimelteon was the only melatonin agonist approved for a circadian disorder at the time of a 2016 review [P-7B546ED9CD]. (12 surveyed; 6 deep-extracted: 90.2% bio, 5.0% psycho, 4.8% social.)",
      "primary_methods": "Placebo-controlled trials, meta-analysis and drug reviews.",
      "blind_spots": "Shifting a biological marker is not the same as improving daily life. The packet gives no numerical results for the tasimelteon trials in totally blind people, so their effect size cannot be stated here [P-06C55BFA98].",
      "key_citations": [
        "P-3935231BE7",
        "P-7B546ED9CD",
        "P-06C55BFA98"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology adds behaviour, beliefs and mood to the clock model, testing CBT with bright light in adolescents [P-8403B3E722]. It also studies who is vulnerable among shift workers [P-BB6295ED58]. (16 surveyed; 4 deep-extracted: 35.0% bio, 46.3% psycho, 18.7% social.)",
      "primary_methods": "Randomised trials, questionnaires and systematic review.",
      "blind_spots": "Focusing on individual vulnerability can draw attention away from rosters and employers. Combined treatments leave it unclear which component works.",
      "key_citations": [
        "P-8403B3E722",
        "P-BB6295ED58"
      ]
    },
    {
      "discipline": "cognitive_psychology",
      "framing": "Cognitive work asks whether processes linked with insomnia help to cause or maintain delayed sleep [P-3C7D42C330]. It also reports difficult waking from REM sleep and impaired cognitive function in patients [P-E5584ADD41]. (2 surveyed; 2 deep-extracted: 47.5% bio, 45.0% psycho, 7.5% social.)",
      "primary_methods": "Cognitive testing, sleep recording and theoretical review.",
      "blind_spots": "This perspective is very sparse, and both papers are available only at citation level without effect sizes. It can treat late sleep as faulty processing while ignoring schedule demands.",
      "key_citations": [
        "P-3C7D42C330",
        "P-E5584ADD41"
      ]
    },
    {
      "discipline": "developmental_psychology",
      "framing": "Developmental work presents delayed sleep as a problem that emerges in adolescence and affects school and behaviour [P-A07C151A2D]. Recent studies put adolescent prevalence anywhere from 1% to 16% [P-597054843D]. (5 surveyed; 3 deep-extracted: 46.7% bio, 31.7% psycho, 21.6% social.)",
      "primary_methods": "Clinical series and paediatric reviews.",
      "blind_spots": "The broad prevalence range suggests that normal adolescent lateness and disorder are not reliably separated. School start times are rarely questioned in the extracted papers.",
      "key_citations": [
        "P-A07C151A2D",
        "P-597054843D"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology shows how strongly frequency depends on definition, with DSPD ranging from 1.51% to 8.90% in one survey [P-D147C5A808]. For shift work disorder, criteria and sample size partly explain the large differences between studies [P-FF709E34AA]. (43 surveyed; 5 deep-extracted: 38.0% bio, 25.0% psycho, 37.0% social.)",
      "primary_methods": "Population surveys, occupational cohorts and meta-analysis.",
      "blind_spots": "Questionnaires rarely measure circadian phase, so they may count tiredness from work as a clock disorder. Three of the five extracted papers concern shift work disorder, leaving rarer types less visible.",
      "key_citations": [
        "P-D147C5A808",
        "P-FF709E34AA"
      ]
    },
    {
      "discipline": "public_health",
      "framing": "Public health treats these disorders as under-recognised conditions tied to work and disability, offering a four-item screening tool for shift workers [P-31826D9675]. In visually impaired people it finds both light perception and social cues relevant [P-0B82E75E76]. (4 surveyed; 3 deep-extracted: 45.0% bio, 20.0% psycho, 35.0% social.)",
      "primary_methods": "Screening validation and population surveys.",
      "blind_spots": "Screening identifies affected workers without changing the shifts that affect them. The tool's 62% negative predictive value means that some cases will be missed.",
      "key_citations": [
        "P-31826D9675",
        "P-0B82E75E76"
      ]
    },
    {
      "discipline": "sociology",
      "framing": "Sociology asks how chronobiology and medicine together shape ideas of a proper daily rhythm, finding a picture that is wider than medicalisation alone [P-9A650A3D53]. (1 surveyed; 1 deep-extracted: 15.0% bio, 5.0% psycho, 80.0% social.)",
      "primary_methods": "Theoretical and critical analysis.",
      "blind_spots": "One paper cannot represent the field, and it does not test how often lateness is wrongly treated as illness. No anthropology paper was found, so cultures with different sleep schedules are absent.",
      "key_citations": [
        "P-9A650A3D53"
      ]
    },
    {
      "discipline": "bioethics_law",
      "framing": "Legal scholarship examines who is responsible when impaired performance causes harm, covering liability, workers' compensation and disability law [P-93096BE123]. (1 surveyed; 1 deep-extracted: 25.0% bio, 10.0% psycho, 65.0% social.)",
      "primary_methods": "Doctrinal legal analysis, illustrated with road transport in common law countries.",
      "blind_spots": "It rests on one undated chapter. Law can treat sleepiness as individual fault or risk without examining how schedules are set.",
      "key_citations": [
        "P-93096BE123"
      ]
    },
    {
      "discipline": "lived_experience",
      "framing": "People with delayed sleep describe being out of step with conventional norms, with consequences for school, work and emotions [P-37F39A7452]. They value treatment gains but also report losses from shifting their rhythm [P-2AC7491620]. (2 surveyed; 2 deep-extracted: 25.0% bio, 37.5% psycho, 37.5% social.)",
      "primary_methods": "Interview studies with small samples.",
      "blind_spots": "The two studies involve 9 and 11 young people with delayed sleep and share a lead author. Shift workers and blind people with non-24-hour rhythms are not heard here, and the corpus has no phenomenology or critical psychiatry paper.",
      "key_citations": [
        "P-37F39A7452",
        "P-2AC7491620"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Circadian misalignment model",
      "tier": "mainstream_consensus",
      "core_claim": "Symptoms arise when the internal clock is out of step with the external light-dark cycle, so treatment should resynchronise them [P-AC5C69B7CF].",
      "evidence_status": "Supported by melatonin's effect on circadian phase [P-3935231BE7] and by familial genetic evidence [P-9FC77C1D32]. It fits poorly with the 43% of clinically diagnosed DSPD patients who had no measured delay [P-CBF07692C0].",
      "mainstream_response": "This is the organising model of the field and of its treatment guideline [P-626875F6A1].",
      "citations": [
        "P-AC5C69B7CF",
        "P-3935231BE7",
        "P-9FC77C1D32",
        "P-CBF07692C0",
        "P-626875F6A1"
      ]
    },
    {
      "theory_name": "Clock-gene account of delayed sleep",
      "tier": "active_debate",
      "core_claim": "Inherited variation in clock genes, such as a CRY1 variant that lengthens the circadian period, causes or predisposes to delayed sleep [P-9FC77C1D32].",
      "evidence_status": "Strongest for a familial form. Evidence for PER3 rests on 23 patients [P-795A231AF6], and a PER2 variant was present in only 2.5% of patients and also associated with idiopathic hypersomnia [P-42FED2F8BE].",
      "mainstream_response": "Accepted as part of the explanation; the genetic findings are not presented as a clinical test for most patients.",
      "citations": [
        "P-9FC77C1D32",
        "P-795A231AF6",
        "P-42FED2F8BE"
      ]
    },
    {
      "theory_name": "Cognitive-behavioural and insomnia-process model of delayed sleep",
      "tier": "active_debate",
      "core_claim": "Processes associated with insomnia may help to cause or maintain delayed sleep, not only a late clock [P-3C7D42C330].",
      "evidence_status": "Consistent with absent circadian delay in many patients [P-CBF07692C0] and frequent relapse [P-C529CD0446]. The review itself is available only at citation level, and the trial of CBT with bright light did not separate their effects [P-8403B3E722].",
      "mainstream_response": "Discussed alongside circadian treatment; mainstream reviews recommend multimodal care [P-597054843D].",
      "citations": [
        "P-3C7D42C330",
        "P-CBF07692C0",
        "P-C529CD0446",
        "P-8403B3E722",
        "P-597054843D"
      ]
    },
    {
      "theory_name": "Work-schedule model of shift work disorder",
      "tier": "mainstream_consensus",
      "core_claim": "Shift work disorder is an extrinsic condition produced when work requires sleep and waking at odds with internal rhythms [P-E522380E7C].",
      "evidence_status": "Prevalence among 1,968 nurses varied from 4.8% to 44.3% by work schedule [P-22FC6B929E], and quick shifts had the largest reported risk association (OR 2.593, 95% CI 1.979–3.397) [P-578C99409E]. Criteria remain unspecific.",
      "mainstream_response": "Widely accepted, though research also looks at individual factors such as age and morningness, and calls for longitudinal studies [P-BB6295ED58].",
      "citations": [
        "P-E522380E7C",
        "P-22FC6B929E",
        "P-578C99409E",
        "P-BB6295ED58"
      ]
    },
    {
      "theory_name": "Social norms and medicalisation critique",
      "tier": "active_debate",
      "core_claim": "Whether a rhythm counts as disordered depends partly on social schedules, and ableism and stigma shape how delayed sleepers are seen [P-7BD40D1131].",
      "evidence_status": "Conceptual, with support from interviews in which young people describe delay relative to conventional norms [P-37F39A7452]. It does not explain non-24-hour rhythms in totally blind people, where loss of light perception is central.",
      "mainstream_response": "Partly acknowledged: a sleep physiology review notes that some demand for treatment comes from societal demands to sleep and wake out of step with natural light [P-4B1DEB802C].",
      "citations": [
        "P-7BD40D1131",
        "P-37F39A7452",
        "P-4B1DEB802C"
      ]
    },
    {
      "theory_name": "Traditional formula for circadian disruption",
      "tier": "heterodox_minority",
      "core_claim": "A traditional Chinese formula, Guben-Jiannao Ye, is proposed to ease circadian and cognitive dysfunction through a cell-signalling pathway [P-0A99D6D163].",
      "evidence_status": "Evidence consists of a study in genetically modified mice used to model Alzheimer's disease. No human data are presented.",
      "mainstream_response": "Not part of the guideline-endorsed treatments, which centre on timed melatonin and related circadian therapies [P-626875F6A1].",
      "citations": [
        "P-0A99D6D163",
        "P-626875F6A1"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Circadian Rhythm Sleep-Wake Disorders (`circadian_rhythm_sleep_wake`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 223 | Deep Extracted: 44 | Research Depth: 89.6/100 (Comprehensive)
- Mechanical Gate: citations 167/167 (100.0%), verbatim quotes 56/56 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 223, "extracted_papers": 44, "extracted_full_text_count": 4, "full_text_count": 19, "abstract_only_count": 202, "metadata_only_count": 2, "full_text_pct": 8.5, "total_citations": 17913, "median_citations": 39, "median_sample_size": 182, "empirical_with_sample_n": 15, "year_min": 1988, "year_max": 2026, "unclassified_reference_edges": 486, "bps_framing_divergence": 64.6, "extracted_evidence_pyramid": {"historical": 1, "qualitative": 2, "philosophical_conceptual": 1, "review_or_commentary": 16, "rct": 3, "epidemiological_cohort": 9, "genetics_gwas": 5, "systematic_review": 2, "meta_analysis": 4, "clinical_guideline": 1}}, "approach_counts_surveyed": {"biological": 146, "psychological": 23, "social": 49, "philosophical": 5}, "discipline_counts_surveyed": {"psychiatry": 86, "neuroscience": 35, "genetics": 13, "psychopharmacology": 12, "clinical_psychology": 16, "cognitive_psychology": 2, "developmental_psychology": 5, "epidemiology": 43, "public_health": 4, "sociology": 1, "anthropology": 0, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 2, "phenomenology": 0, "bioethics_law": 1, "critical_psychiatry": 0, "lived_experience": 2}, "cross_discipline_cohesion_score": 80.0, "cross_discipline_resolved_links": 80, "approach_cohesion_score": 46.2, "isolated_disciplines": [], "self_citation_rates": {"neuroscience": 0.143, "psychopharmacology": 0.304, "clinical_psychology": 0.2, "developmental_psychology": 0.0, "epidemiology": 0.667, "public_health": 0.0, "sociology": 0.214}, "strongest_citation_bridges": [{"source_discipline": "developmental_psychology", "target_discipline": "psychopharmacology", "citation_share": 0.818, "count": 9}, {"source_discipline": "psychopharmacology", "target_discipline": "neuroscience", "citation_share": 0.348, "count": 8}, {"source_discipline": "neuroscience", "target_discipline": "genetics", "citation_share": 0.429, "count": 6}, {"source_discipline": "sociology", "target_discipline": "philosophy_of_psychiatry", "citation_share": 0.429, "count": 6}, {"source_discipline": "psychopharmacology", "target_discipline": "cognitive_psychology", "citation_share": 0.261, "count": 6}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 223 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"social": 10, "philosophical": 3, "psychological": 9, "biological": 22}, "bps_n_by_discipline": {"history_of_psychiatry": 1, "lived_experience": 2, "sociology": 1, "developmental_psychology": 3, "clinical_psychology": 4, "psychopharmacology": 6, "cognitive_psychology": 2, "bioethics_law": 1, "public_health": 3, "psychiatry": 5, "genetics": 6, "neuroscience": 5, "epidemiology": 5}, "bps_n_by_era": {"2015–Present": 30, "2000–2014": 11, "Pre-2000": 2, "Unknown": 1}, "bps_overall": {"bio": 0.591, "psycho": 0.203, "social": 0.206}, "bps_by_approach": {"biological": {"bio": 0.813, "psycho": 0.108, "social": 0.079}, "psychological": {"bio": 0.417, "psycho": 0.411, "social": 0.172}, "social": {"bio": 0.36, "psycho": 0.2, "social": 0.44}, "philosophical": {"bio": 0.25, "psycho": 0.283, "social": 0.467}}, "bps_by_discipline": {"history_of_psychiatry": {"bio": 0.2, "psycho": 0.1, "social": 0.7}, "lived_experience": {"bio": 0.25, "psycho": 0.375, "social": 0.375}, "sociology": {"bio": 0.15, "psycho": 0.05, "social": 0.8}, "developmental_psychology": {"bio": 0.467, "psycho": 0.317, "social": 0.216}, "clinical_psychology": {"bio": 0.35, "psycho": 0.463, "social": 0.187}, "psychopharmacology": {"bio": 0.902, "psycho": 0.05, "social": 0.048}, "cognitive_psychology": {"bio": 0.475, "psycho": 0.45, "social": 0.075}, "bioethics_law": {"bio": 0.25, "psycho": 0.1, "social": 0.65}, "public_health": {"bio": 0.45, "psycho": 0.2, "social": 0.35}, "psychiatry": {"bio": 0.59, "psycho": 0.264, "social": 0.146}, "genetics": {"bio": 0.918, "psycho": 0.033, "social": 0.049}, "neuroscience": {"bio": 0.804, "psycho": 0.11, "social": 0.086}, "epidemiology": {"bio": 0.38, "psycho": 0.25, "social": 0.37}}, "bps_by_era": {"Pre-2000": {"bio": 0.475, "psycho": 0.3, "social": 0.225}, "2000–2014": {"bio": 0.576, "psycho": 0.207, "social": 0.217}, "2015–Present": {"bio": 0.615, "psycho": 0.198, "social": 0.187}}, "evidence_pyramid": {"historical": 5, "meta_analysis": 9, "genetics_gwas": 7, "clinical_guideline": 1, "review_or_commentary": 146, "epidemiological_cohort": 25, "rct": 15, "qualitative": 6, "neuroimaging": 2, "systematic_review": 4, "philosophical_conceptual": 3}, "weird_analysis": {"weird_pct": 83.8, "non_weird_pct": 16.2, "unknown_geo_count": 26, "known_geo_count": 197, "by_region": {"North America": 68, "Western & Northern Europe": 61, "East & Southeast Asia": 28, "Oceania": 27, "Southern & Eastern Europe": 9, "Middle East & North Africa": 2, "Latin America": 2}, "top_countries": [{"country": "US", "count": 59}, {"country": "AU", "count": 25}, {"country": "NO", "count": 18}, {"country": "GB", "count": 14}, {"country": "CN", "count": 14}, {"country": "NL", "count": 11}, {"country": "JP", "count": 9}, {"country": "CA", "count": 9}, {"country": "FI", "count": 6}, {"country": "DE", "count": 4}]}, "epistemic_distribution": {"active_debate": 17, "historical": 2, "mainstream_consensus": 24, "heterodox_minority": 1}, "validity_index": 76.8, "controversy_index": 78.8, "literature_comorbidity_updates": [{"target_id": "insomnia_disorder", "target_name": "Insomnia Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.85, "supporting_paper_count": 5, "supporting_paper_ids": ["P-3C7D42C330", "P-E522380E7C", "P-0B82E75E76", "P-22FC6B929E", "P-C529CD0446"], "description": "Discussed as a source of shared maintaining processes; no co-occurrence rate reported."}, {"target_id": "adhd", "target_name": "Attention-Deficit/Hyperactivity Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-597054843D"], "description": "Named as often associated with DSWPD; no rate reported."}, {"target_id": "autism_spectrum_disorder", "target_name": "Autism Spectrum Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.64, "supporting_paper_count": 2, "supporting_paper_ids": ["P-597054843D", "P-F7813F6EC8"], "description": "Named as often associated with DSWPD; no rate reported."}, {"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": 1.18, "co_occurrence_pct": null, "likelihood_score": 0.54, "supporting_paper_count": 3, "supporting_paper_ids": ["P-597054843D", "P-578C99409E", "P-9FD274A506"], "description": "Named as often associated with DSWPD; no rate reported."}, {"target_id": "alzheimers_neurocognitive_disorder", "target_name": "Major Neurocognitive Disorder (Alzheimer's Disease)", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-0A99D6D163"], "description": "Studied through a mouse model; no human co-occurrence data."}]}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-21701D33A7] (2018) Use of Actigraphy for the Evaluation of Sleep Disorders and Circadian Rhythm Sleep-Wake Disorders: An American Academy o | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.70/0.20/0.10) | findings: Across 81 studies, actigraphy gave consistent objective data that often differed from patient-reported sleep logs for some sleep parameters, including in suspected or diagnosed circadian disorders.; Actigraphy was not a reliable measure of periodic limb movements. | quotes: "actigraphy provides consistent objective data that is often unique from patient-reported sleep logs for some sleep parameters in adult and pediatric patients" (Core measurement finding.)
- [P-9FC77C1D32] (2017) Mutation of the Human Circadian Clock Gene CRY1 in Familial Delayed Sleep Phase Disorder | disc=genetics | tier=active_debate | n=N/A | bps=(0.97/0.01/0.02) | findings: A dominant gain-of-function CRY1 variant lengthened the circadian molecular period and was linked to a hereditary form of DSPD.; The allele frequency is up to 0.6%, and carriers in unrelated families showed late and/or fragmented sleep.; Attributes the wide DSPD prevalence range (0.2–10%) to heterogeneous presentation and varying stringency of diagnostic criteria.; Notes that earlier proposed polymorphism associations with DSPD have remained controversial. | quotes: "This gain-of-function CRY1 variant causes reduced expression of key transcriptional targets and lengthens the period of circadian molecular rhythms, providing a mechanistic link to" (Mechanistic claim.) | "The wide range of prevalence estimates reflects heterogeneity in the manifestation of the disorder as well as variation in the stringency with which clinical diagnosis criteria are" (Definition-dependent prevalence.)
- [P-626875F6A1] (2015) Clinical Practice Guideline for the Treatment of Intrinsic Circadian Rhythm Sleep-Wake Disorders: Advanced Sleep-Wake Ph | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.80/0.12/0.08) | findings: The 2015 AASM guideline endorses, at a second-tier degree of confidence, timed melatonin for DSWPD, blind adults with N24SWD and children/adolescents with ISWRD and neurological disorders, and light therapy for ASWPD, DSWPD in youth and elderly with dementia.; It recommends against melatonin and against discrete sleep-promoting medications in demented elderly patients.; No recommendation was made for the remaining treatments or populations because data were insufficient or absent. | quotes: "No recommendations were provided for remaining treatments/ populations, due to either insufficient or absent data." (Evidence gaps.) | "Available data allowed for positive endorsement (at a second-tier degree of confidence) of strategically timed melatonin" (Confidence level of main recommendation.)
- [P-FF709E34AA] (2021) Prevalence of Shift Work Disorder: A Systematic Review and Meta-Analysis | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.40/0.20/0.40) | findings: Pooled prevalence of shift work disorder was 26.5% (95% CI 21.0-32.8) across 29 studies.; Heterogeneity was very high (I2 98.5%); the use of ICSD-3 rather than ICSD-2 criteria and larger samples were associated with lower prevalence.; Calls for validated, standardised assessment and agreement on sample restrictions. | quotes: "The between-study disparity was large and was partly explained by diagnostic criteria and sample size." (Criteria-driven heterogeneity.) | "The overall prevalence of SWD was 26.5% (95% confidence interval = 21.0-32.8)." (Pooled estimate.)
- [P-11F87417F2] (2017) Blood transcriptome based biomarkers for human circadian phase | disc=neuroscience | tier=active_debate | n=N/A | bps=(0.97/0.02/0.01) | findings: A blood mRNA model predicted melatonin phase with R2 of 0.74 from one sample and 0.90 from two samples taken 12 hr apart.; States that diagnosis and treatment both require assessment of circadian phase; the source text does not report testing in patients with a circadian disorder. | quotes: "Diagnosis and treatment of circadian rhythm sleep-wake disorders both require assessment of circadian phase" (Rationale for a phase biomarker.)
- [P-E522380E7C] (2022) Treatment of Circadian Rhythm Sleep-Wake Disorders | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.75/0.12/0.13) | findings: Divides the disorders into intrinsic types (altered endogenous rhythm) and extrinsic types (environment-driven, such as jet lag or shift-work disorder).; The disorders are easily mistaken for insomnia or early waking, which leads to inappropriate treatment.; Common treatments are sleep health education, time therapy, light therapy, melatonin and hypnotic drugs. | quotes: "CRSWDs are easily mistaken for insomnia or early waking up, resulting in inappropriate treatment." (Misdiagnosis risk.)
- [P-AC5C69B7CF] (2021) Circadian Rhythm Sleep-Wake Disorders: a Contemporary Review of Neurobiology, Treatment, and Dysregulation in Neurodegen | disc=neuroscience | tier=mainstream_consensus | n=N/A | bps=(0.85/0.08/0.07) | findings: Frames the disorders as misalignment between the endogenous clock and the external light-dark cycle, with treatment aimed at resynchronisation.; Reviews timed light, melatonin, behavioural and pharmacological therapies (including tasimelteon) for each ICSD-3 circadian disorder.; Reviews circadian dysregulation in neurodegenerative diseases. | quotes: "Misalignment between the endogenous biological clock and exogenous light-dark cycle can cause significant distress and dysfunction" (Misalignment model.)
- [P-22FC6B929E] (2012) Shift work disorder in nurses--assessment, prevalence and related health problems | disc=epidemiology | tier=mainstream_consensus | n=1968 | bps=(0.35/0.25/0.40) | findings: In 1968 nurses, symptom prevalence was 32.4–37.6% by assessment method and 4.8–44.3% by work schedule.; Three assessment procedures gave similar results, and the authors argue that three symptom-based questions suffice for epidemiological studies.; Symptoms were associated with age, gender, circadian type, night work and shifts separated by less than 11 hours. | quotes: "Prevalence rates of symptoms of shift work disorder varied from 32.4–37.6% depending on the assessment method and from 4.8–44.3% depending on the work schedule." (Schedule-dependent prevalence.)
- [P-3935231BE7] (2010) The use of exogenous melatonin in delayed sleep phase disorder: a meta-analysis | disc=psychopharmacology | tier=mainstream_consensus | n=317 | bps=(0.92/0.05/0.03) | findings: In 5 trials with 91 adults and 4 trials with 226 children, melatonin advanced endogenous melatonin onset by 1.18 hours (95% CI 0.89-1.48) and sleep onset by 0.67 hours (95% CI 0.45-0.89).; Sleep-onset latency fell by 23.27 minutes (95% CI 4.83-41.72), but wake-up time and total sleep time did not change significantly. | quotes: "The wake-up time and total sleep time did not change significantly." (Limits of melatonin benefit.) | "Melatonin is effective in advancing sleep-wake rhythm and endogenous melatonin rhythm in delayed sleep phase disorder." (Main conclusion.)
- [P-8403B3E722] (2011) A randomized controlled trial of cognitive-behavior therapy plus bright light therapy for adolescent delayed sleep phase | disc=clinical_psychology | tier=mainstream_consensus | n=49 | bps=(0.40/0.50/0.10) | findings: In 49 adolescents, CBT plus bright light produced moderate-to-large improvements over waitlist (d = 0.65-1.24).; At post-treatment, 13% of the treated group versus 82% on the waitlist still met DSPD criteria.; Eighteen percent of adolescents dropped out, follow-up covered only the treated group (N = 15), and component effects were not separated. | quotes: "Studies evaluating the treatment effectiveness of each treatment component are needed." (Unseparated components.) | "moderate-to-large improvements (d = 0.65-1.24) were found at post-treatment for CBT plus BLT adolescents" (Effect sizes against waitlist.)
- [P-7B546ED9CD] (2016) Comparative Review of Approved Melatonin Agonists for the Treatment of Circadian Rhythm Sleep-Wake Disorders | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.92/0.04/0.04) | findings: At the time of this 2016 review, only tasimelteon among melatonin agonists was approved for a circadian disorder (non-24).; Agomelatine, prolonged-release melatonin and ramelteon had been investigated, and further studies were needed for most circadian disorders. | quotes: "Further studies are needed to determine the therapeutic potential of these melatonin agonists for most CRSWDs." (Evidence gap.)
- [P-CBF07692C0] (2017) Prevalence of Circadian Misalignment and Its Association With Depressive Symptoms in Delayed Sleep Phase Disorder | disc=epidemiology | tier=active_debate | n=182 | bps=(0.50/0.40/0.10) | findings: Of 182 clinically diagnosed DSPD patients, 57% had a circadian delay by melatonin onset and 43% did not.; The absence of misalignment in almost half suggests that clock timing is unlikely to explain their difficulty initiating sleep.; Circadian misalignment was associated with more depressive symptoms and greater DSPD severity. | quotes: "Almost half of patients clinically diagnosed with DSPD did not show misalignment between the circadian pacemaker and the DBT" (Core validity challenge.) | "Circadian misalignment in DSPD is associated with increased depressive symptoms and DSPD symptom severity." (Clinical correlate of misalignment.)
- [P-4B1DEB802C] (2019) Sleep Physiology, Circadian Rhythms, Waking Performance and the Development of Sleep-Wake Therapeutics | disc=neuroscience | tier=mainstream_consensus | n=N/A | bps=(0.80/0.15/0.05) | findings: The aetiology of circadian rhythm sleep-wake disorders is understood conceptually through circadian and homeostatic sleep regulation, and only in part mechanistically; insomnia is harder to relate to these mechanisms.; Light and melatonin treatment target circadian rhythmicity, whereas most drugs for sleep disorders act on pathways with no well-established role in sleep homeostasis or circadian rhythmicity.; Part of the need for new treatments comes from societal demand to sleep and wake out of synchrony with the natural light-dark cycle. | quotes: "Most pharmacological treatments of sleep disorders target specific signalling pathways with no well-established role in either sleep homeostasis or circadian rhythmicity." (Limits of current drug targets.) | "is understood at the conceptual level of the circadian and homeostatic regulation of sleep and in part at a mechanistic level" (State of aetiological knowledge.)
- [P-42FED2F8BE] (2019) A missense variant in PER2 is associated with delayed sleep-wake phase disorder in a Japanese population | disc=genetics | tier=active_debate | n=1672 | bps=(0.97/0.01/0.02) | findings: PER2 p.Val1205Met was found in 2.5% of 236 DSWPD patients and 1.1% of 1436 controls (P = 0.026, OR = 2.32); six variants were tested and the evidence is statistically modest.; The variant was also associated with idiopathic hypersomnia (P = 0.038, OR = 2.07), so it is not specific to DSWPD. | quotes: "The p.Val1205Met substitution could be a potential genetic marker for DSWPD." (Tentative marker claim.)
- [P-E996389A03] (2013) Twisting the night away: a review of the neurobiology, genetics, diagnosis, and treatment of shift work disorder | disc=genetics | tier=mainstream_consensus | n=N/A | bps=(0.80/0.08/0.12) | findings: Attributes shift work disorder to misalignment between an individual's endogenous rhythms and environmental stimuli.; Describes how desynchronisation of the molecular clock may lead to physical and psychiatric illness. | quotes: "describes how desynchronization of the molecular clock may lead to both physical and psychiatric illnesses" (Molecular clock hypothesis.)
- [P-21A8ABC4FA] (2019) Effects of light on human circadian rhythms, sleep and mood | disc=neuroscience | tier=mainstream_consensus | n=N/A | bps=(0.80/0.10/0.10) | findings: Evening and night artificial light has been shown to alter human circadian rhythms and sleep and may raise the risk of circadian disorders.; The exact relationship between availability of artificial light and circadian disorders remains to be established.; Describes light as an effective, noninvasive therapeutic option for sleep, mood and general well-being. | quotes: "While the exact relationship between the availability of artificial light and CRSWD remains to be established, nocturnal light has been shown to alter circadian rhythms and sleep i" (Limits of the artificial-light hypothesis.)
- [P-9FD274A506] (2020) Exploring the associations between shift work disorder, depression, anxiety and sick leave taken amongst nurses | disc=clinical_psychology | tier=mainstream_consensus | n=202 | bps=(0.20/0.50/0.30) | findings: Among 202 hospital nurses, those at high risk of SWD had higher depression scores (M 7.54 vs 3.78).; Concludes that depression, in turn, is a significant contributor to sick leave; the online survey design does not establish causation. | quotes: "Shift work disorder is strongly associated with depression and anxiety, providing a potential target to improve mental health in shift workers." (Association with mental health.)
- [P-BB6295ED58] (2018) Individual vulnerability to insomnia, excessive sleepiness and shift work disorder amongst healthcare shift workers. A s | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.40/0.35/0.25) | findings: Across 58 studies of healthcare shift workers, older age, morning-type, circadian flexibility, being married or having children, caffeine intake, higher neuroticism and lower hardiness were related to greater sleep-related impairment, and physical activity was; Diverse measurement tools limit cross-study comparison, and longitudinal studies are needed to establish causal relationships. | quotes: "Longitudinal studies are required to establish causal relationships between individual factors and the development of shift work disorder." (Causal evidence gap.) | "About 20-30% of shift workers experience prominent insomnia symptoms and excessive daytime sleepiness" (Background prevalence statement.)
- [P-C529CD0446] (2016) The etiology of delayed sleep phase disorder | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.55/0.35/0.10) | findings: Circadian treatments are efficacious at least in the short term, but follow-up studies show frequent relapse.; Frequent relapse has led researchers to speculate that causes other than clock delay may contribute to DSPD. | quotes: "follow up studies show frequent patient relapse, leading researchers to speculate that alternative etiologies may be contributing to sleep and circadian clock delays in DSPD" (Challenge to clock-only aetiology.)
- [P-0A99D6D163] (2024) Chinese formula Guben-Jiannao Ye alleviates the dysfunction of circadian and sleep rhythms in APP/PS1 mice implicated in | disc=psychopharmacology | tier=heterodox_minority | n=N/A | bps=(0.97/0.01/0.02) | findings: In APP/PS1 mice, a traditional Chinese formula (GBJNY) reduced wakefulness, increased NREM sleep and altered clock gene expression; this is a preclinical Alzheimer's model, not a human trial.; The authors attribute the effect to PI3K/AKT/mTOR pathway regulation. | quotes: "GBJNY enhanced the cognitive performance of APP/PS1 mice and altered clock gene expression patterns, alleviating sleep-wake circadian rhythm disruptions." (Preclinical claim.)
- [P-597054843D] (2024) Delayed sleep wake phase disorder in adolescents: an updated review | disc=developmental_psychology | tier=mainstream_consensus | n=N/A | bps=(0.50/0.30/0.20) | findings: Recent studies put adolescent DSWPD prevalence between 1% and 16%.; The disorder is often associated with ADHD, autism, substance use, anxiety and depression.; Recommends screening in routine paediatric visits and multimodal treatment (sleep hygiene, chronotherapy, melatonin, bright light). | quotes: "Recent studies indicate that delayed sleep wake phase disorder has a range of prevalence between 1% and 16%." (Wide adolescent prevalence range.)
- [P-795A231AF6] (2010) Polymorphism in the PER3 promoter associates with diurnal preference and delayed sleep phase disorder | disc=genetics | tier=active_debate | n=263 | bps=(0.97/0.02/0.01) | findings: PER3 promoter alleles and the TA2G combination were more frequent in 23 DSPD patients than in morning or evening types; the small case group limits inference.; The TA2G combination drove greater luciferase expression than the more common GC2A, suggesting a possible functional effect on PER3. | quotes: "Polymorphisms in the PER3 promoter could affect its expression, leading to potential differences in the observed functions of PER3." (Tentative functional conclusion.)
- [P-31826D9675] (2012) Validation of a questionnaire to screen for shift work disorder | disc=public_health | tier=mainstream_consensus | n=311 | bps=(0.45/0.20/0.35) | findings: A 4-item questionnaire validated in 311 shift workers against physician ICSD-2 assessment had sensitivity 0.74, specificity 0.82, positive predictive value 89% and negative predictive value 62%.; States that shift work disorder is under-recognised by primary care physicians. | quotes: "A final 4-item questionnaire has 89% positive predictive value and 62% negative predictive value (sensitivity = 0.74; specificity = 0.82)." (Screening accuracy.)
- [P-BDBF314205] (2019) Sleep and alertness in shift work disorder: findings of a field study | disc=neuroscience | tier=mainstream_consensus | n=31 | bps=(0.60/0.20/0.20) | findings: In 22 SWD cases and 9 non-SWD workers, cases had lower objective sleep efficiency and longer sleep latency on most days, and little compensatory sleep on days off.; Notes that ICSD criteria are not particularly specific, so earlier studies defined SWD in various ways, with reported prevalence of 23–63%. | quotes: "The ICSD criteria are not particularly specific. As a result, previous studies have defined SWD in various ways." (Criteria critique.) | "The SWD group had lower objective sleep efficiency and longer sleep latency on most days" (Objective correlates.)
- [P-9AA9D619EB] (2021) Differential DNA methylation in recovery from shift work disorder | disc=genetics | tier=active_debate | n=32 | bps=(0.85/0.05/0.10) | findings: In 32 shift workers (21 SWD cases), the effect of vacation on DNA methylation was more prominent in the SWD group than in controls.; Interprets DNA methylation as dynamic in relation to recovery from a circadian disorder. | quotes: "Our findings provide evidence for the dynamic nature of DNAme in relation to the recovery process from a circadian disorder" (Epigenetic dynamics claim.)
- [P-0B82E75E76] (2021) Prevalence and associated factors of circadian rhythm sleep-wake disorders and insomnia among visually impaired Japanese | disc=public_health | tier=mainstream_consensus | n=157 | bps=(0.55/0.10/0.35) | findings: CRSWD prevalence was 33.1% in 157 visually impaired Japanese individuals, most often the non-24-h/irregular type (26.8%).; Absence of light perception, unemployment, living alone and hypnotic use were associated with CRSWD. | quotes: "The presence of CRSWD among the visually impaired individuals was associated with a lack of light perception and/or social zeitgebers." (Biological and social correlates.)
- [P-E2A49AB74C] (2020) Adherence and acceptability of light therapies to improve sleep in intrinsic circadian rhythm sleep disorders and neurop | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.40/0.35/0.25) | findings: Attrition from light interventions was low and reported experiences largely positive, but self-reported experiences, expectations and adverse effects were poorly measured and reported.; Argues that light schedules still resembling laboratory protocols are unlikely to maximise acceptability or clinical effectiveness. | quotes: "measurement and reporting of self-reported experiences, expectations, and adverse effects were poor" (Weak patient-experience evidence.) | "We suggest framing light therapies as complex interventions" (Proposed reframing.)
- [P-F7813F6EC8] (2024) Sleep Problems in Autism Spectrum Disorder | disc=developmental_psychology | tier=mainstream_consensus | n=N/A | bps=(0.45/0.35/0.20) | findings: Sleep problems, including circadian rhythm sleep-wake disorders, are common in children with autism (40% to 80% for all sleep problems, not circadian disorders alone).; Behavioural interventions with caregiver training remain first-line for sleep disorders in neurotypical and neurodiverse youth. | quotes: "These problems have a multifactorial etiology and can both exacerbate and be exacerbated by core ASD symptoms." (Bidirectional relation with autism.)
- [P-578C99409E] (2026) The prevalence and risk factors of shift work disorder among nurses: A systematic review and meta-analysis | disc=epidemiology | tier=mainstream_consensus | n=15479 | bps=(0.30/0.25/0.45) | findings: Pooled prevalence among nurses was 45.5% (95% CI 39.2-51.8) across 24 studies and 15,479 nurses, with substantial heterogeneity.; Prevalence depended on assessment: 54.2% with scales and questionnaires, 40.2% with ICSD-3 and 32.9% with ICSD-2 criteria.; The number of quick shifts had the largest reported risk association (OR 2.593, 95% CI 1.979-3.397). | quotes: "scales and questionnaires (54.2 %) yielded higher prevalence rates than did the International Classification of Sleep Disorders -3 (40.2 %)" (Assessment-dependent prevalence.) | "The pooled prevalence of shift work disorder among nurses was 45.5 % (95 % CI: 39.2-51.8 %)." (Pooled estimate.)
- [P-D147C5A808] (2014) Identifying advanced and delayed sleep phase disorders in the general population: a national survey of New Zealand adult | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.35/0.15/0.50) | findings: Prevalence depended strongly on the definition used: 0.25% to 7.13% for ASPD and 1.51 to 8.90% for DSPD.; No difference was found in the prevalence of self-identified ASPD or DSPD between Māori and non-Māori adults (survey mailed to 9100, 54% response).; DSPD was more prevalent in more deprived areas and decreased with age; both disorders were associated with self-reported night work. | quotes: "The prevalence of ASPD ranged from 0.25% to 7.13% whereas the prevalence of DSPD was 1.51 to 8.90% depending on the definition used." (Definition-dependent prevalence.) | "The prevalence of DSPD was higher among those living in more deprived areas and decreased with age." (Socio-economic gradient.)
- [P-37F39A7452] (2012) Psychosocial Challenges Related to Delayed Sleep Phase Disorder | disc=lived_experience | tier=active_debate | n=9 | bps=(0.20/0.35/0.45) | findings: Interviews with nine people aged 16 to 23 identified coping with varied challenges as the core theme.; Situates the disorder as a delay relative to conventional norms that brings school, work and emotional difficulties. | quotes: "Situates the disorder as delay relative to conventional norms that brings school, work and emotional difficulties." (Disorder framed relative to social norms. [Quoted text is the scout's summary in the packe)
- [P-2AC7491620] (2025) How do youth with Delayed Sleep-Wake Phase Disorder experience a chronobiological treatment protocol? An interview study | disc=lived_experience | tier=active_debate | n=11 | bps=(0.30/0.40/0.30) | findings: Eleven young adults reported phase advance and better self-evaluation with light and melatonin treatment.; Participants also described costs and losses from adhering to the protocol and shifting their rhythm. | quotes: "They also reported costs and losses from adhering to the protocol and shifting their rhythm." (Lived burden of chronobiological treatment. [Quoted text is the scout's summary in the pac)
- [P-9A650A3D53] (2021) Desynchronised times? Chronobiology, (bio)medicalisation and the rhythms of life itself | disc=sociology | tier=active_debate | n=N/A | bps=(0.15/0.05/0.80) | findings: Critically examines chronobiology's role in society and its entanglement with medicine.; Describes a complex picture that extends within and beyond medicalisation, rather than medicalisation alone. | quotes: "Describes a complex picture extending within and beyond medicalisation." (Medicalisation argument. [Quoted text is the scout's summary in the packet, not the author)
- [P-7BD40D1131] (2024) Why Does the History of Circadian Rhythms Matter for Sleep Today? | disc=history_of_psychiatry | tier=active_debate | n=N/A | bps=(0.20/0.10/0.70) | findings: Argues that medicine has neglected circadian disorders and that ableism shapes how they are understood.; Notes that delayed types attract greater stigma, and calls for stigma, justice and accommodation to be part of care. | quotes: "Confronts medicine's neglect and ableism in understanding circadian disorders, noting the greater stigma attached to delayed types." (Stigma and ableism critique. [Quoted text is the scout's summary in the packet, not the au)
- [P-93096BE123] (None) Legal implications of circadian rhythm sleep disorders | disc=bioethics_law | tier=active_debate | n=N/A | bps=(0.25/0.10/0.65) | findings: Surveys civil and criminal liability, workplace regulation, workers' compensation and disability law as applied to impaired performance.; Illustrates the legal issues with commercial road transport in common law countries. | quotes: "Surveys civil and criminal liability, workplace regulation, workers' compensation and disability law as they apply to impaired performance." (Scope of legal analysis. [Quoted text is the scout's summary in the packet, not the author)
- [P-06C55BFA98] (2015) Tasimelteon for non-24-hour sleep–wake disorder in totally blind people (SET and RESET): two multicentre, randomised, do | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.95/0.03/0.02) | findings: Two consecutive placebo-controlled phase 3 trials (SET and RESET) tested once-daily tasimelteon in totally blind people with non-24.; The trials assessed safety, circadian entrainment and maintenance of effect; the source text gives no numerical results. | quotes: "Assesses safety, circadian entrainment and maintenance of effect in two consecutive placebo-controlled trials." (Trial design; no numerical results available. [Quoted text is the scout's summary in the p)
- [P-47057DD4EA] (2019) Tasimelteon for treating non-24-h sleep-wake rhythm disorder | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.90/0.05/0.05) | findings: Reviews tasimelteon as a dual melatonin receptor agonist and compares it with related drugs.; Presents treatment as resynchronising a free-running rhythm to the light-dark cycle. | quotes: "Presents treatment as resynchronising a free-running rhythm to the light-dark cycle." (Chronobiological rationale for treatment. [Quoted text is the scout's summary in the packe)
- [P-03FE18D19A] (1995) Delayed sleep phase syndrome: a review of its clinical aspects | disc=psychiatry | tier=historical | n=N/A | bps=(0.50/0.30/0.20) | findings: A 1995 psychiatric journal review of the clinical features of delayed sleep phase syndrome, written at an early stage of its psychiatric uptake (citation-level record only). | quotes: "Reviews the clinical features of the syndrome at an early stage of its psychiatric uptake." (Historical placement of the review. [Quoted text is the scout's summary in the packet, not)
- [P-A07C151A2D] (1988) Delayed sleep phase syndrome in adolescents | disc=developmental_psychology | tier=historical | n=22 | bps=(0.45/0.30/0.25) | findings: An early (1988) description of 22 adolescents who had difficulty falling asleep at a socially acceptable time and waking in the morning.; Links the pattern to sleepiness, poor school performance and behaviour problems. | quotes: "Links the pattern to sleepiness, poor school performance and behaviour problems." (Early account of functional impact. [Quoted text is the scout's summary in the packet, not)
- [P-3C7D42C330] (2016) Are cognitive "insomnia" processes involved in the development and maintenance of delayed sleep wake phase disorder? | disc=cognitive_psychology | tier=active_debate | n=N/A | bps=(0.35/0.55/0.10) | findings: Examines whether cognitive processes associated with insomnia are involved in DSWPD, challenging a purely chronobiological account (citation-level record only). | quotes: "Examines whether processes associated with insomnia are involved in DSWPD, challenging a purely chronobiological account." (Cognitive challenge to chronobiological model. [Quoted text is the scout's summary in the )
- [P-E5584ADD41] (2014) Difficult morning awakening from rapid eye movement sleep and impaired cognitive function in delayed sleep phase disorde | disc=cognitive_psychology | tier=active_debate | n=N/A | bps=(0.60/0.35/0.05) | findings: Reports difficult morning awakening from REM sleep and impaired cognitive function in DSPD patients; no sample size or effect size is given (citation-level record only). | quotes: "Reports difficult morning awakening from REM sleep and impaired cognitive function in patients with DSPD." (Headline finding, without effect sizes. [Quoted text is the scout's summary in the packet,)
- [P-8D69E2DCF5] (2015) Cognitive behavioral therapy as an adjunct treatment to light therapy for delayed sleep phase disorder in young adults:  | disc=clinical_psychology | tier=active_debate | n=N/A | bps=(0.40/0.50/0.10) | findings: Randomised controlled feasibility study of adding CBT to light therapy for young adults with DSPD; no results are given in the source text (citation-level record only). | quotes: "Tests the feasibility of adding CBT to light therapy for young adults with DSPD." (Study aim only; no outcome data available. [Quoted text is the scout's summary in the pack)
- [P-270D3DE67A] (2003) Significant association of the arylalkylamine N-acetyltransferase (AA-NAT) gene with delayed sleep phase syndrome | disc=genetics | tier=active_debate | n=N/A | bps=(0.95/0.03/0.02) | findings: Reports an association between the AA-NAT gene and delayed sleep phase syndrome; no sample or effect size is given (citation-level record only). | quotes: "Reports an association between the AA-NAT gene and the syndrome." (Candidate-gene association. [Quoted text is the scout's summary in the packet, not the aut)
- [P-AD83796AA9] (2013) Delayed sleep phase syndrome in adolescents: prevalence and correlates in a large population-based study | disc=public_health | tier=mainstream_consensus | n=N/A | bps=(0.35/0.30/0.35) | findings: A large population-based adolescent study estimating prevalence and correlates of the syndrome; no estimates appear in the source text (citation-level record only). | quotes: "Estimates prevalence and correlates of the syndrome in a large adolescent population." (Study aim only; no figures available. [Quoted text is the scout's summary in the packet, n)

## Executive Hub Draft To Audit
### Overview
Circadian Rhythm Sleep-Wake Disorders (CRSWD) look, at first, like the clearest biological category in the sleep field. This review surveyed 223 papers and deep-extracted 44. The corpus-derived Validity Index is 76.8 and the corpus-derived Controversy Index is 78.8; both describe this literature and are not measures of biological truth. The standard model defines the disorders as misalignment between the body's internal clock and the external light-dark cycle [P-AC5C69B7CF]. One striking support is a CRY1 gene variant that lengthens the molecular clock's period and is linked to a hereditary form of delayed sleep phase disorder (DSPD) [P-9FC77C1D32].

The central challenge comes from measurement. Of 182 patients clinically diagnosed with DSPD, 57% had a circadian delay by melatonin onset and 43% did not [P-CBF07692C0]. Frequent relapse after circadian treatment has led researchers to suspect causes beyond clock delay [P-C529CD0446]. Prevalence is similarly unstable: in a New Zealand survey, DSPD ranged from 1.51% to 8.90% depending on the definition used [P-D147C5A808]. Shift work disorder pooled at 26.5% (95% CI 21.0–32.8%) across 29 studies, but with very high heterogeneity (I2 98.5%) [P-FF709E34AA].

Across the 44 deep-extracted papers, framing averages 59.1% biological, 20.3% psychological and 20.6% social. The 22 biological-approach papers average 81.3% biological, while the 10 social-approach papers average 44.0% social. Interdisciplinary Cohesion is high at 80.0, but it rests on only 80 resolved links, and cohesion between the four broad approaches is much lower at 46.2. This matters because the social environment helps to define the problem. Quick shift changes carried the largest reported risk for shift work disorder in a meta-analysis of nurses [P-578C99409E], and DSPD was more prevalent in deprived areas [P-D147C5A808].

Critical and first-person work asks whose schedule counts as normal. Young people with DSPD describe a delay relative to conventional norms that causes difficulty at school and work [P-37F39A7452]. Skolnik and Abbott argue that ableism shapes how circadian disorders are understood and that delayed types attract greater stigma [P-7BD40D1131]. Sociologists describe a picture that extends within and beyond medicalisation [P-9A650A3D53].

Treatment evidence is real but narrow. Melatonin advanced sleep onset in DSPD without significantly changing wake-up or total sleep time [P-3935231BE7], and the 2015 American guideline left the remaining treatments and populations without a recommendation because data were insufficient or absent [P-626875F6A1]. Among the 197 papers with known geography, 83.8% come from WEIRD institutions, and only two extracted papers come from lived-experience research.

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): The corpus-derived Validity Index is 76.8, reflecting a well-supported clock mechanism but weaker clinical diagnosis. A CRY1 variant with an allele frequency of up to 0.6% lengthens the circadian period and is linked to familial DSPD [P-9FC77C1D32]. Yet 43% of 182 clinically diagnosed DSPD patients showed no circadian delay by melatonin onset [P-CBF07692C0], so the diagnosis and the mechanism do not fully coincide. ['P-9FC77C1D32', 'P-CBF07692C0']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): The corpus-derived Controversy Index is 78.8. The main scientific dispute is whether delayed sleep is chiefly a clock problem, since relapse after circadian treatment is frequent and other causes have been proposed [P-C529CD0446]. The main social dispute concerns norms: sociologists examine chronobiology's entanglement with medicine [P-9A650A3D53], and others argue that stigma, justice and accommodation belong in care [P-7BD40D1131]. ['P-C529CD0446', 'P-9A650A3D53', 'P-7BD40D1131']
- **biopsychosocial_balance** (Biopsychosocial Balance): The 44 deep-extracted papers average 59.1% biological, 20.3% psychological and 20.6% social framing, a clear biological tilt in the literature selected. Evidence still points to several levels: CRSWD in visually impaired people was associated with absent light perception but also with unemployment and living alone [P-0B82E75E76]. Evening and night light can alter human rhythms, though its exact relationship to these disorders remains to be established [P-21A8ABC4FA]. ['P-0B82E75E76', 'P-21A8ABC4FA']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): An early clinical description in 1988 covered 22 adolescents who struggled to fall asleep at a socially acceptable time [P-A07C151A2D], followed by a psychiatric journal review in 1995, known here only at citation level [P-03FE18D19A]. A 2024 ethics article argues that medicine has since neglected these disorders [P-7BD40D1131]. With only 2 extracted papers from before 2000, no trend in framing can be drawn. ['P-A07C151A2D', 'P-03FE18D19A', 'P-7BD40D1131']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): Interdisciplinary Cohesion is 80.0, though based on just 80 resolved links, and cohesion between the four broad approaches is 46.2. Clinically, delayed sleep-wake phase disorder is often associated with ADHD, autism, substance use, anxiety and depression, with no rates given [P-597054843D]. Among 202 nurses, those at high risk of shift work disorder had higher depression scores, an association that does not establish cause [P-9FD274A506]. Legal work extends the topic to liability, workplace regulation and disability law [P-93096BE123]. ['P-597054843D', 'P-9FD274A506', 'P-93096BE123']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 24 were coded mainstream consensus, 17 active debate, 2 historical and 1 heterodox minority; none was coded fringe. The heterodox paper tests a traditional Chinese formula in a mouse model of Alzheimer's disease, so it offers no evidence of benefit in people [P-0A99D6D163]. The more consequential debate is within the mainstream, over whether insomnia-like cognitive processes help maintain delayed sleep [P-3C7D42C330]. ['P-0A99D6D163', 'P-3C7D42C330']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): The disorders divide into intrinsic types, with an altered internal rhythm, and extrinsic types driven by environment, such as shift work or jet lag [P-E522380E7C]. Boundaries are unstable: DSPD prevalence ranged from 1.51% to 8.90% by definition [P-D147C5A808], and among nurses shift work disorder was 54.2% with scales and questionnaires but 32.9% with ICSD-2 criteria [P-578C99409E]. One field study notes that the criteria for shift work disorder are not particularly specific [P-BDBF314205]. ['P-E522380E7C', 'P-D147C5A808', 'P-578C99409E', 'P-BDBF314205']
- **evidence_quality_replication** (Evidence Quality & Replication Health): Only 4 of the 44 deep-extracted papers were read in full text, and 15 report a usable sample size (median 182). Candidate-gene evidence is fragile: a PER3 association rested on 23 patients [P-795A231AF6], and a PER2 variant reached P = 0.026 after six variants were tested [P-42FED2F8BE]. Objective tools are improving, with a two-sample blood test predicting melatonin phase at R2 0.90, but no testing in patients is reported in the text available [P-11F87417F2]. ['P-795A231AF6', 'P-42FED2F8BE', 'P-11F87417F2']
- **treatment_landscape** (Treatment & Intervention Landscape): Melatonin shortened sleep-onset latency in DSPD by 23.27 minutes (95% CI 4.83–41.72), without significant change in wake-up or total sleep time [P-3935231BE7]. In 49 adolescents, CBT plus bright light left 13% still meeting DSPD criteria against 82% on the waitlist, though dropout was 18% and component effects were not separated [P-8403B3E722]. Guidelines endorse timed melatonin for several groups at second-tier confidence, but recommend against it in elderly people with dementia [P-626875F6A1]. ['P-3935231BE7', 'P-8403B3E722', 'P-626875F6A1']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): Among the 197 papers with known geography, 83.8% are from WEIRD institutions. In New Zealand, self-identified DSPD did not differ in prevalence between Māori and non-Māori adults but was higher in more deprived areas [P-D147C5A808]. Occupation and disability also shape risk: pooled shift work disorder prevalence among nurses was 45.5% (95% CI 39.2–51.8%) [P-578C99409E], and CRSWD affected 33.1% of 157 visually impaired Japanese participants [P-0B82E75E76]. ['P-D147C5A808', 'P-578C99409E', 'P-0B82E75E76']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): Nine young people with DSPD described coping with varied challenges as their central experience [P-37F39A7452]. Eleven treated with light and melatonin reported an advanced sleep phase and better self-evaluation, but also costs and losses from following the protocol [P-2AC7491620]. Trials rarely capture this: a systematic review found that reporting of light therapy users' experiences, expectations and adverse effects was poor [P-E2A49AB74C]. ['P-37F39A7452', 'P-2AC7491620', 'P-E2A49AB74C']

### Discipline Perspectives
- **psychiatry**: Psychiatry and sleep medicine treat these conditions as diagnosable disorders with guideline-based care [P-626875F6A1]. The same field also questions whether clock delay alone explains delayed sleep [P-C529CD0446]. (86 surveyed; 5 deep-extracted: 59.0% bio, 26.4% psycho, 14.6% social.) | Methods: Clinical guidelines, evidence reviews, sleep logs and actigraphy. | Blind spots: A diagnosis based on reported sleep timing may not reveal whether the clock is delayed. Actigraphy often differs from patients' logs, and neither shows why a schedule is required [P-21701D33A7].
- **neuroscience**: Neuroscience explains sleep timing through the interaction of circadian and homeostatic regulation, understood conceptually but only in part mechanistically [P-4B1DEB802C]. Evening and night light can shift the system [P-21A8ABC4FA]. (35 surveyed; 5 deep-extracted: 80.4% bio, 11.0% psycho, 8.6% social.) | Methods: Melatonin timing, polysomnography or actigraphy, light studies and blood biomarkers. | Blind spots: Laboratory conditions remove the jobs, homes and school timetables that produce much misalignment. A phase marker measures timing, not distress.
- **genetics**: Genetics seeks clock-gene variants behind extreme sleep timing, with a CRY1 variant in familial DSPD as the clearest example here [P-9FC77C1D32]. Common-variant findings, such as PER2 in a Japanese sample, are statistically weaker and not specific to the disorder [P-42FED2F8BE]. (13 surveyed; 6 deep-extracted: 91.8% bio, 3.3% psycho, 4.9% social.) | Methods: Family studies, candidate-gene association and DNA methylation analysis. | Blind spots: Rare familial cases may not represent most patients. Case groups are small, and genes cannot explain why a late rhythm becomes a problem in a given society.
- **psychopharmacology**: Psychopharmacology aims to resynchronise the clock, chiefly through melatonin and related receptor agonists [P-3935231BE7]. Tasimelteon was the only melatonin agonist approved for a circadian disorder at the time of a 2016 review [P-7B546ED9CD]. (12 surveyed; 6 deep-extracted: 90.2% bio, 5.0% psycho, 4.8% social.) | Methods: Placebo-controlled trials, meta-analysis and drug reviews. | Blind spots: Shifting a biological marker is not the same as improving daily life. The packet gives no numerical results for the tasimelteon trials in totally blind people, so their effect size cannot be stated here [P-06C55BFA98].
- **clinical_psychology**: Clinical psychology adds behaviour, beliefs and mood to the clock model, testing CBT with bright light in adolescents [P-8403B3E722]. It also studies who is vulnerable among shift workers [P-BB6295ED58]. (16 surveyed; 4 deep-extracted: 35.0% bio, 46.3% psycho, 18.7% social.) | Methods: Randomised trials, questionnaires and systematic review. | Blind spots: Focusing on individual vulnerability can draw attention away from rosters and employers. Combined treatments leave it unclear which component works.
- **cognitive_psychology**: Cognitive work asks whether processes linked with insomnia help to cause or maintain delayed sleep [P-3C7D42C330]. It also reports difficult waking from REM sleep and impaired cognitive function in patients [P-E5584ADD41]. (2 surveyed; 2 deep-extracted: 47.5% bio, 45.0% psycho, 7.5% social.) | Methods: Cognitive testing, sleep recording and theoretical review. | Blind spots: This perspective is very sparse, and both papers are available only at citation level without effect sizes. It can treat late sleep as faulty processing while ignoring schedule demands.
- **developmental_psychology**: Developmental work presents delayed sleep as a problem that emerges in adolescence and affects school and behaviour [P-A07C151A2D]. Recent studies put adolescent prevalence anywhere from 1% to 16% [P-597054843D]. (5 surveyed; 3 deep-extracted: 46.7% bio, 31.7% psycho, 21.6% social.) | Methods: Clinical series and paediatric reviews. | Blind spots: The broad prevalence range suggests that normal adolescent lateness and disorder are not reliably separated. School start times are rarely questioned in the extracted papers.
- **epidemiology**: Epidemiology shows how strongly frequency depends on definition, with DSPD ranging from 1.51% to 8.90% in one survey [P-D147C5A808]. For shift work disorder, criteria and sample size partly explain the large differences between studies [P-FF709E34AA]. (43 surveyed; 5 deep-extracted: 38.0% bio, 25.0% psycho, 37.0% social.) | Methods: Population surveys, occupational cohorts and meta-analysis. | Blind spots: Questionnaires rarely measure circadian phase, so they may count tiredness from work as a clock disorder. Three of the five extracted papers concern shift work disorder, leaving rarer types less visible.
- **public_health**: Public health treats these disorders as under-recognised conditions tied to work and disability, offering a four-item screening tool for shift workers [P-31826D9675]. In visually impaired people it finds both light perception and social cues relevant [P-0B82E75E76]. (4 surveyed; 3 deep-extracted: 45.0% bio, 20.0% psycho, 35.0% social.) | Methods: Screening validation and population surveys. | Blind spots: Screening identifies affected workers without changing the shifts that affect them. The tool's 62% negative predictive value means that some cases will be missed.
- **sociology**: Sociology asks how chronobiology and medicine together shape ideas of a proper daily rhythm, finding a picture that is wider than medicalisation alone [P-9A650A3D53]. (1 surveyed; 1 deep-extracted: 15.0% bio, 5.0% psycho, 80.0% social.) | Methods: Theoretical and critical analysis. | Blind spots: One paper cannot represent the field, and it does not test how often lateness is wrongly treated as illness. No anthropology paper was found, so cultures with different sleep schedules are absent.
- **bioethics_law**: Legal scholarship examines who is responsible when impaired performance causes harm, covering liability, workers' compensation and disability law [P-93096BE123]. (1 surveyed; 1 deep-extracted: 25.0% bio, 10.0% psycho, 65.0% social.) | Methods: Doctrinal legal analysis, illustrated with road transport in common law countries. | Blind spots: It rests on one undated chapter. Law can treat sleepiness as individual fault or risk without examining how schedules are set.
- **lived_experience**: People with delayed sleep describe being out of step with conventional norms, with consequences for school, work and emotions [P-37F39A7452]. They value treatment gains but also report losses from shifting their rhythm [P-2AC7491620]. (2 surveyed; 2 deep-extracted: 25.0% bio, 37.5% psycho, 37.5% social.) | Methods: Interview studies with small samples. | Blind spots: The two studies involve 9 and 11 young people with delayed sleep and share a lead author. Shift workers and blind people with non-24-hour rhythms are not heard here, and the corpus has no phenomenology or critical psychiatry paper.

### Theory Comparisons
- **Circadian misalignment model** [mainstream_consensus]: Symptoms arise when the internal clock is out of step with the external light-dark cycle, so treatment should resynchronise them [P-AC5C69B7CF]. | Evidence: Supported by melatonin's effect on circadian phase [P-3935231BE7] and by familial genetic evidence [P-9FC77C1D32]. It fits poorly with the 43% of clinically diagnosed DSPD patients who had no measured delay [P-CBF07692C0]. | Mainstream: This is the organising model of the field and of its treatment guideline [P-626875F6A1].
- **Clock-gene account of delayed sleep** [active_debate]: Inherited variation in clock genes, such as a CRY1 variant that lengthens the circadian period, causes or predisposes to delayed sleep [P-9FC77C1D32]. | Evidence: Strongest for a familial form. Evidence for PER3 rests on 23 patients [P-795A231AF6], and a PER2 variant was present in only 2.5% of patients and also associated with idiopathic hypersomnia [P-42FED2F8BE]. | Mainstream: Accepted as part of the explanation; the genetic findings are not presented as a clinical test for most patients.
- **Cognitive-behavioural and insomnia-process model of delayed sleep** [active_debate]: Processes associated with insomnia may help to cause or maintain delayed sleep, not only a late clock [P-3C7D42C330]. | Evidence: Consistent with absent circadian delay in many patients [P-CBF07692C0] and frequent relapse [P-C529CD0446]. The review itself is available only at citation level, and the trial of CBT with bright light did not separate their effects [P-8403B3E722]. | Mainstream: Discussed alongside circadian treatment; mainstream reviews recommend multimodal care [P-597054843D].
- **Work-schedule model of shift work disorder** [mainstream_consensus]: Shift work disorder is an extrinsic condition produced when work requires sleep and waking at odds with internal rhythms [P-E522380E7C]. | Evidence: Prevalence among 1,968 nurses varied from 4.8% to 44.3% by work schedule [P-22FC6B929E], and quick shifts had the largest reported risk association (OR 2.593, 95% CI 1.979–3.397) [P-578C99409E]. Criteria remain unspecific. | Mainstream: Widely accepted, though research also looks at individual factors such as age and morningness, and calls for longitudinal studies [P-BB6295ED58].
- **Social norms and medicalisation critique** [active_debate]: Whether a rhythm counts as disordered depends partly on social schedules, and ableism and stigma shape how delayed sleepers are seen [P-7BD40D1131]. | Evidence: Conceptual, with support from interviews in which young people describe delay relative to conventional norms [P-37F39A7452]. It does not explain non-24-hour rhythms in totally blind people, where loss of light perception is central. | Mainstream: Partly acknowledged: a sleep physiology review notes that some demand for treatment comes from societal demands to sleep and wake out of step with natural light [P-4B1DEB802C].
- **Traditional formula for circadian disruption** [heterodox_minority]: A traditional Chinese formula, Guben-Jiannao Ye, is proposed to ease circadian and cognitive dysfunction through a cell-signalling pathway [P-0A99D6D163]. | Evidence: Evidence consists of a study in genetically modified mice used to model Alzheimer's disease. No human data are presented. | Mainstream: Not part of the guideline-endorsed treatments, which centre on timed melatonin and related circadian therapies [P-626875F6A1].
