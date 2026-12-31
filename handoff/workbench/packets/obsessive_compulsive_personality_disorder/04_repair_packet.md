# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`obsessive_compulsive_personality_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/obsessive_compulsive_personality_disorder/04_hub_revised.json`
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
      "claim": "patients with it showed no overall improvement in functioning over two years [P-277F412C35], although their impairment was less than in schizotypal or borderline personality disorder [P-1B01E53530]",
      "cited_paper_id": "P-277F412C35",
      "verdict": "supported",
      "note": "Both findings match. The same 2005 paper also reports considerable instability in personality disorder diagnoses, which the takeaway omits but the theory section states."
    },
    {
      "module_id": "historical_trajectory",
      "claim": "The ICD-11 anankastia domain overlaps with DSM-5 OCPD traits [P-039CE46976], so the older name has partly returned.",
      "cited_paper_id": "P-039CE46976",
      "verdict": "overstated",
      "note": "The overlap is supported; the return of the name is not. No digest entry says the term had gone, and a 2014 paper written before ICD-11 already carries 'anankastic' in its title [P-F98FABFE07]. The hub's own historical theory says ICD-11 'retains' the term, which contradicts this sentence."
    },
    {
      "module_id": "nosology_heterogeneity",
      "claim": "Perfectionism and intolerance of uncertainty keep the problem going, and coping and flexibility can change in therapy [P-5D0C1BF339] [P-E6124C5F00].",
      "cited_paper_id": "P-5D0C1BF339",
      "verdict": "overstated",
      "note": "The survey found that intolerance of uncertainty statistically mediated the link between OCPD traits and reduced quality of life. That is not evidence that it maintains OCPD over time, and the digest describes no longitudinal data. The group with OCPD was also self-identified."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "participants with OCPD (n=117) gained more in emotional approach coping and psychological flexibility with radically open DBT, but not significantly more in depression or interpersonal functioning [P-E6124C5F00]",
      "cited_paper_id": "P-E6124C5F00",
      "verdict": "partially_supported",
      "note": "The results match and the nulls are reported. The takeaway omits that OCPD did not moderate the treatment effect, so the gains are not shown to be specific to OCPD, and that this moderation analysis was exploratory and not pre-registered."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "Pooled global prevalence was 6.5% (95% CI 4.3-9.1%) with no gender-related effect [P-A899EA718F], and a US survey of 43,093 adults found 7.8% lifetime prevalence with equal rates in men and women [P-DADDFD9923].",
      "cited_paper_id": "P-A899EA718F",
      "verdict": "supported",
      "note": "All figures match. The draft does not mention that these two sources point in different directions on age: the meta-analysis suggests a decrease with age, while the US survey found OCPD less common in younger adults."
    },
    {
      "module_id": "controversy_fault_lines",
      "claim": "Under DSM-IV criteria, 75% of people with OCD did not have OCPD, and 80% of people with OCPD did not have OCD [P-AA76CED11F].",
      "cited_paper_id": "P-AA76CED11F",
      "verdict": "supported",
      "note": "Both percentages and the DSM-IV basis match. This is the strongest evidence in the hub for separating the two conditions."
    },
    {
      "module_id": "interdisciplinary_interfaces",
      "claim": "it was found in 55.2% of patients with REM sleep behavior disorder versus 13.3% of healthy controls [P-25F2732ACE]",
      "cited_paper_id": "P-25F2732ACE",
      "verdict": "supported",
      "note": "The figures match. The whole study had 89 participants, and the rate did not differ significantly from that in Parkinson's disease patients; both points would help readers weigh the figure."
    },
    {
      "module_id": "evidence_quality_replication",
      "claim": "One gene-expression study combined OCD, OCPD and tic cases in a group of 16 [P-4F03A6B4AB], so it cannot speak to OCPD alone.",
      "cited_paper_id": "P-4F03A6B4AB",
      "verdict": "supported",
      "note": "Matches the digest, which confirms that OCPD was not analysed separately. This is properly cautious handling of a biomedical source."
    }
  ],
  "disciplinary_balance_score": 84,
  "disciplinary_balance_note": "The draft is frank that sociology, anthropology, bioethics/law and critical psychiatry are absent and that its only lived-experience paper gives relatives' views and not patients'. It does not disclose that developmental psychology has a single surveyed paper, none extracted and no perspective, or that it leaves out the packet's one study of childhood traits.",
  "fringe_fairness_score": 83,
  "fringe_fairness_note": "The work-culture account is properly marked as a minority view, and the draft says that no study here tests it. However, the overview ends by describing agreement between mainstream and 'dissenting' accounts although no critical-psychiatry paper was surveyed, so the dissenting position is assumed and not shown.",
  "tier_consistency_score": 81,
  "tier_consistency_note": "The indices, cohesion figures, WEIRD share and biopsychosocial splits I checked match the analytics, and n = 44 is stated. Two sections disagree on whether the anankastic label 'returned' or was 'retained', and OCPD is called common without noting the packet's much lower community estimate of about 1%.",
  "flagged_caveats": [
    "Overstated claim, historical_trajectory. Replace 'The ICD-11 anankastia domain overlaps with DSM-5 OCPD traits [P-039CE46976], so the older name has partly returned.' with 'The ICD-11 anankastia domain overlaps with DSM-5 OCPD traits [P-039CE46976], and its name continues the older anankastic label.'",
    "Overstated claim, maintenance theory (core claim). Replace 'Perfectionism and intolerance of uncertainty keep the problem going, and coping and flexibility can change in therapy [P-5D0C1BF339] [P-E6124C5F00].' with 'This model proposes that perfectionism and intolerance of uncertainty keep the problem going. The available data show statistical mediation of quality of life in a self-identified group [P-5D0C1BF339] and change in coping and flexibility during therapy [P-E6124C5F00], not maintenance over time.'",
    "Overstated claim, overview. Replace 'The mainstream and dissenting accounts therefore agree that rigidity can cause suffering, but they do not yet agree on when conscientiousness becomes disorder.' with 'Most sources here accept that rigidity can impair functioning [P-277F412C35], but this corpus contains no critical-psychiatry paper to test when conscientiousness should count as disorder.'",
    "Partially supported claim, treatment_landscape. After 'depression or interpersonal functioning [P-E6124C5F00].' add 'OCPD did not moderate the treatment effect in this exploratory analysis, so the gains are not shown to be specific to OCPD [P-E6124C5F00].'",
    "Conflicting prevalence: the packet also gives background estimates of around 1% in community samples and 3% to 10% in clinical samples [P-D6AD78AEBB]. The overview cites that paper for another point but gives only the 1.9% to 7.8% range [P-D87672EB76]. Report both and say that method and criteria may explain the gap.",
    "Conflicting age pattern: prevalence may decrease with age in the meta-analysis [P-A899EA718F], but OCPD was less common in younger adults in the US survey [P-DADDFD9923]. Add this to cross_cultural_demographic as unresolved.",
    "Developmental gap: only 1 developmental psychology paper was surveyed and none was extracted, and the hub never says so. The retrospective study linking childhood obsessive-compulsive traits to later eating disorders [P-D9B1D73A75] is not cited and should be added with its recall limits.",
    "Drug trials: treatment_landscape gives no results. Add that citalopram outperformed sertraline in 71 depressed patients with OCPD and fluvoxamine outperformed placebo in 24, both with very low certainty [P-89D5E326E1].",
    "Genetics perspective: 'signs of shared liability with anorexia nervosa' [P-A0B99B7C95] rests on higher rates of OCPD in relatives. The authors' own conclusion, as quoted, concerns shared familial liability with anxiety phenotypes, so the wording should be 'familial association'."
  ],
  "limitations": [
    "Same-model audit: the packet names claude-opus-5-6 as drafter of this hub, and the auditor is also a Claude model. The queue lists Gemini as author, but the cross-model independence the workflow intends was not achieved.",
    "Claims were checked against the digest only, not the original papers. Of the 44 deep extractions, 6 used full text.",
    "The analytics give a latest publication year of 2027, which is probably a metadata error and should be corrected before publication.",
    "Some extracted papers contribute little about OCPD: a family study of OCD that reports nothing on OCPD [P-65702D69E6], a Cochrane protocol without results [P-D6AD78AEBB] and a review whose findings were not available [P-DE2F0039ED]. They still count towards the biopsychosocial averages.",
    "The history, lived-experience and 'myth of perfection' entries rest on scout-written summaries, not the authors' own words [P-2E029FBF7D] [P-9E67EC97E9] [P-265D1B2D8C], and no source records how people with OCPD describe themselves."
  ]
}
```

---

## Prior Executive Hub Draft (`02_hub_draft.json`)
```json
{
  "model_used": "claude-opus-5-6",
  "revision_count": 0,
  "overview_md": "Obsessive-compulsive personality disorder (OCPD) is common in surveys and strikingly under-studied. Reviewers describe it as one of the most common personality disorders, with prevalence estimates from 1.9% to 7.8%, yet report no definitive empirically supported treatment [P-D87672EB76]. This hub surveys 249 papers, of which 44 were deep-extracted. The corpus-derived Validity Index is 70.9 and the Controversy Index 79.2. Both describe this literature, not the biological truth of the diagnosis.\n\nIts best-supported boundary is with obsessive-compulsive disorder (OCD). Under DSM-IV criteria, 75% of people with OCD did not have OCPD, and 80% of people with OCPD did not have OCD [P-AA76CED11F]. The older distinction holds that OCD symptoms feel alien to the person while OCPD traits feel like part of the self [P-D6AD78AEBB]. Even so, set-shifting errors and slower planning in 21 nonclinical people meeting OCPD criteria overlap with the OCD profile [P-8DA1DD199A]. A systematic review finds both a possible continuum with OCD and important differences in neuroimaging, and judges the data insufficient for a full neurobiological model [P-1159251B91].\n\nWhat the core of the disorder is remains open. Rigid perfectionism captured its central features in an online sample of 1008 [P-FEFE2C271A], but critics argue that the DSM-5 alternative model misses workaholism, excessive deliberation and moral scrupulousness [P-F8ED33A0F1]. In adults from OCD-affected families, the criteria split into order/control and hoarding/indecision [P-C8D1F238D4]. Across the 44 deep-extracted papers, framing averages 38.2% biological, 44.7% psychological and 17.1% social. The 19 biological-approach papers average 63.7% biological content, and the 7 psychological-approach papers average 70.0% psychological content.\n\nThe social side is thin. No sociology, anthropology, bioethics or law, or critical psychiatry paper was surveyed, which matters for a condition whose traits some workplaces may reward. OCPD has been proposed as a major risk factor for work addiction [P-E96E2CA369], and 40% of 84 women with stress-related exhaustion met its criteria [P-34C9132790]. The only lived-experience paper records daughters of fathers with OCPD, not people with the diagnosis [P-9E67EC97E9]. Among 221 papers with known geography, 81.0% are WEIRD. Discipline-level citation cohesion is 61.7 and approach-level cohesion 43.0. The mainstream and dissenting accounts therefore agree that rigidity can cause suffering, but they do not yet agree on when conscientiousness becomes disorder.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "OCPD is linked to lasting difficulty: patients with it showed no overall improvement in functioning over two years [P-277F412C35], although their impairment was less than in schizotypal or borderline personality disorder [P-1B01E53530]. Rigid perfectionism appears central to the construct [P-FEFE2C271A], and factor analyses support the diagnostic validity of ICD-11 anankastia [P-039CE46976]. The Validity Index of 70.9 is a corpus-derived indicator, not proof of a natural kind.",
      "citations": [
        "P-277F412C35",
        "P-1B01E53530",
        "P-FEFE2C271A",
        "P-039CE46976"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "One dispute is whether OCPD belongs with personality disorders or with obsessive-compulsive and related disorders [P-F98FABFE07]. Another is whether the DSM-5 alternative model can describe it, since critics say the model as a whole fails to capture its broader features [P-F8ED33A0F1]. The corpus-derived Controversy Index is 79.2, and 33 of the 44 deep-extracted papers were coded as active debate.",
      "citations": [
        "P-F98FABFE07",
        "P-F8ED33A0F1"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "Over the 44 deep-extracted papers, framing averages 38.2% biological, 44.7% psychological and 17.1% social, which describes emphasis and not causal shares. Small imaging studies report altered spontaneous activity in 37 patients [P-C50EBA3613], while adverse parenting was associated with OCPD features in 827 Chinese students [P-717ECEAFAC]. The parenting study was cross-sectional and self-reported, so it cannot show that parenting caused the traits.",
      "citations": [
        "P-C50EBA3613",
        "P-717ECEAFAC"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "A recent review roots OCPD in Janet's psychasthenia, Freud's anal character and Schneider's anankastia [P-2E029FBF7D], and it has long been conceptualised as closely related to OCD [P-F98FABFE07]. The ICD-11 anankastia domain overlaps with DSM-5 OCPD traits [P-039CE46976], so the older name has partly returned. With only 1 deep-extracted paper from before 2000, no trend in framing should be inferred from that era.",
      "citations": [
        "P-2E029FBF7D",
        "P-F98FABFE07",
        "P-039CE46976"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "OCPD appears across several specialties: it was found in 55.2% of patients with REM sleep behavior disorder versus 13.3% of healthy controls [P-25F2732ACE], and it was more prevalent among first-degree relatives of people with anorexia nervosa than among relatives of controls [P-A0B99B7C95]. Depressed patients with OCPD reported more suicide ideation and past attempts than comparison groups [P-E3FBCE7DC3]. Approach-level citation cohesion is 43.0, which suggests these findings are only loosely joined.",
      "citations": [
        "P-25F2732ACE",
        "P-A0B99B7C95",
        "P-E3FBCE7DC3"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 33 were coded as active debate, 10 as mainstream consensus and 1 as historical, with none coded as fringe. The leading alternatives are dimensional trait models [P-FEFE2C271A] and placement on an obsessive-compulsive spectrum [P-FA7E3BEE4B]. These are arguments within the field about how to describe the condition, not denials that it causes difficulty.",
      "citations": [
        "P-FEFE2C271A",
        "P-FA7E3BEE4B"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "The criteria do not behave alike: rigidity and problems delegating were the most prevalent and least changeable over two years, and the authors suggest personality disorders are hybrids of traits and symptomatic behaviours [P-FD73E60C78]. A factor analysis found two dimensions, order/control and hoarding/indecision, in OCD-affected families [P-C8D1F238D4]. OCD and OCPD can co-occur but neither is a necessary or sufficient component of the other [P-AA76CED11F].",
      "citations": [
        "P-FD73E60C78",
        "P-C8D1F238D4",
        "P-AA76CED11F"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "Biological findings rest on small groups, such as 30 people with OCPD in one machine-learning imaging study [P-2D7F158C1A], and no well-powered genetic study of OCPD was found by a 49-article review [P-1159251B91]. One gene-expression study combined OCD, OCPD and tic cases in a group of 16 [P-4F03A6B4AB], so it cannot speak to OCPD alone. Of the 44 deep extractions, 6 used full text.",
      "citations": [
        "P-2D7F158C1A",
        "P-1159251B91",
        "P-4F03A6B4AB"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "Treatment evidence is weak: a systematic review found only two randomised drug trials, with very low certainty [P-89D5E326E1]. In a secondary analysis of a depression trial, participants with OCPD (n=117) gained more in emotional approach coping and psychological flexibility with radically open DBT, but not significantly more in depression or interpersonal functioning [P-E6124C5F00]. OCPD may also matter for OCD care, since it predicted poorer drug response in a study of 30 patients [P-D147BA54ED].",
      "citations": [
        "P-89D5E326E1",
        "P-E6124C5F00",
        "P-D147BA54ED"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "Pooled global prevalence was 6.5% (95% CI 4.3-9.1%) with no gender-related effect [P-A899EA718F], and a US survey of 43,093 adults found 7.8% lifetime prevalence with equal rates in men and women [P-DADDFD9923]. In that survey OCPD was less common among Asians and Hispanics [P-DADDFD9923], a difference that could reflect measurement or norms as well as true rates. Of 221 surveyed papers with known geography, 81.0% are WEIRD, and no anthropology paper was surveyed.",
      "citations": [
        "P-A899EA718F",
        "P-DADDFD9923"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "The only lived-experience paper interviewed 15 daughters of fathers with OCPD, who described severe mental pressure, and it did not record patients' own accounts [P-9E67EC97E9]. A self-identified OCPD group (n = 76) reported higher intolerance of uncertainty than a community sample, and this mediated the link between traits and reduced quality of life [P-5D0C1BF339]. How people with OCPD themselves understand their standards and rigidity is largely missing from this corpus.",
      "citations": [
        "P-9E67EC97E9",
        "P-5D0C1BF339"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry treats OCPD as a personality disorder with real functional cost and a contested relation to OCD [P-D87672EB76] [P-AA76CED11F]. The 118 surveyed papers include 7 deep-extracted ones, averaging 32.7% biological, 51.1% psychological and 16.2% social content.",
      "primary_methods": "Clinical samples, comorbidity studies and scoping reviews [P-E3FBCE7DC3] [P-039CE46976].",
      "blind_spots": "Clinical samples, often recruited for depression or anxiety, can make OCPD look more ill than it is in the community. The frame rarely asks who benefits from perfectionistic work before it becomes a complaint.",
      "key_citations": [
        "P-D87672EB76",
        "P-AA76CED11F",
        "P-E3FBCE7DC3",
        "P-039CE46976",
        "P-A2D4E93328",
        "P-D9B1D73A75"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience looks for circuit differences in OCPD and compares them with OCD [P-1159251B91]. The 16 surveyed papers include 4 deep-extracted ones, averaging 88.0% biological, 8.5% psychological and 3.5% social content.",
      "primary_methods": "Resting-state and structural MRI with matched controls, and systematic review [P-C50EBA3613] [P-2D7F158C1A].",
      "blind_spots": "Samples are small and cross-sectional, so differences may be cause, consequence or chance. Excluding comorbid patients [P-C50EBA3613] gives cleaner groups that resemble ordinary patients less.",
      "key_citations": [
        "P-1159251B91",
        "P-C50EBA3613",
        "P-2D7F158C1A",
        "P-25F2732ACE"
      ]
    },
    {
      "discipline": "genetics",
      "framing": "Genetics asks what is familial in OCPD and finds signs of shared liability with anorexia nervosa [P-A0B99B7C95] and a familial hoarding/indecision factor [P-C8D1F238D4]. The 12 surveyed papers include 4 deep-extracted ones, averaging 77.5% biological, 17.0% psychological and 5.5% social content.",
      "primary_methods": "Family studies, linkage analysis and post-mortem gene expression [P-C8D1F238D4] [P-4F03A6B4AB].",
      "blind_spots": "One of the four papers reports on OCD and says nothing about OCPD in the available text [P-65702D69E6]. Family resemblance can also come from shared upbringing, which these designs do not separate.",
      "key_citations": [
        "P-A0B99B7C95",
        "P-C8D1F238D4",
        "P-4F03A6B4AB",
        "P-65702D69E6"
      ]
    },
    {
      "discipline": "psychopharmacology",
      "framing": "Psychopharmacology approaches OCPD through compulsivity and serotonergic treatment, often as a modifier of response in OCD [P-30F49DBA29] [P-D147BA54ED]. The 9 surveyed papers include 4 deep-extracted ones, averaging 80.0% biological, 14.5% psychological and 5.5% social content.",
      "primary_methods": "Randomised trials, a treatment-response study and systematic review [P-89D5E326E1].",
      "blind_spots": "Only two randomised trials were found [P-89D5E326E1], and the Cochrane item here is a protocol without results [P-D6AD78AEBB]. The frame can treat a style of living as a symptom target without asking what the person wants to change.",
      "key_citations": [
        "P-30F49DBA29",
        "P-D147BA54ED",
        "P-89D5E326E1",
        "P-D6AD78AEBB"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology frames OCPD through perfectionism, emotion regulation and coping, which can become targets for therapy [P-E6124C5F00] [P-717ECEAFAC]. The 40 surveyed papers include 4 deep-extracted ones, averaging 7.0% biological, 70.5% psychological and 22.5% social content.",
      "primary_methods": "Secondary trial analysis, longitudinal follow-up and questionnaire surveys [P-E6124C5F00] [P-277F412C35].",
      "blind_spots": "Student surveys measure tendencies, not the disorder [P-BA5FF9B87A]. Placing the problem inside the person can hide demanding families and employers that sustain it.",
      "key_citations": [
        "P-E6124C5F00",
        "P-717ECEAFAC",
        "P-277F412C35",
        "P-BA5FF9B87A"
      ]
    },
    {
      "discipline": "cognitive_psychology",
      "framing": "Cognitive psychology studies inflexibility, planning and beliefs about thinking in people with OCPD [P-8DA1DD199A] [P-BFEE982B3B]. All 3 surveyed papers were deep-extracted, averaging 20.7% biological, 69.3% psychological and 10.0% social content.",
      "primary_methods": "Neuropsychological tests, matched-control questionnaires and a single therapy case [P-8DA1DD199A] [P-D96FCCECBD].",
      "blind_spots": "Laboratory set-shifting may not capture rigidity in relationships or at work. One of the three papers describes a single good-outcome case [P-D96FCCECBD], which cannot show that a therapy works.",
      "key_citations": [
        "P-8DA1DD199A",
        "P-BFEE982B3B",
        "P-D96FCCECBD"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology treats OCPD as a common condition, with a pooled prevalence of 6.5% (95% CI 4.3-9.1%) [P-A899EA718F]. The 34 surveyed papers include 5 deep-extracted ones, averaging 21.0% biological, 48.0% psychological and 31.0% social content.",
      "primary_methods": "National surveys, multi-site follow-up of clinical cohorts and meta-analysis [P-DADDFD9923] [P-FD73E60C78].",
      "blind_spots": "Structured criteria may count valued conscientiousness as pathology, or miss people who see no problem. Cross-sectional tools may not detect OCPD across a person's life [P-A899EA718F].",
      "key_citations": [
        "P-A899EA718F",
        "P-DADDFD9923",
        "P-FD73E60C78",
        "P-1B01E53530",
        "P-34C9132790"
      ]
    },
    {
      "discipline": "public_health",
      "framing": "Public health sees a recognition problem, with low mental health literacy for OCPD among 89 rural participants [P-E0E1A635A4], and an occupational one through compulsive overworking [P-E96E2CA369]. The 4 surveyed papers include 3 deep-extracted ones, averaging 10.0% biological, 41.7% psychological and 48.3% social content.",
      "primary_methods": "Literacy surveys and policy-oriented review [P-1581CB7785] [P-E96E2CA369].",
      "blind_spots": "Literacy research assumes that recognising the label leads to better help, although definitive treatment is lacking. No systematic effort has examined the role of OCPD in the consequences of work stress [P-E96E2CA369].",
      "key_citations": [
        "P-E0E1A635A4",
        "P-E96E2CA369",
        "P-1581CB7785"
      ]
    },
    {
      "discipline": "history_of_psychiatry",
      "framing": "History traces OCPD through Janet, Freud and Schneider, showing that similar traits have been explained in very different ways [P-2E029FBF7D]. The single surveyed paper was deep-extracted, so its split of 25.0% biological, 55.0% psychological and 20.0% social describes one review.",
      "primary_methods": "Literature review of historical and contemporary concepts [P-2E029FBF7D].",
      "blind_spots": "A lineage of great authors can imply that one stable disorder was always there. It says little about how class, gender or work discipline shaped which traits were called pathological.",
      "key_citations": [
        "P-2E029FBF7D"
      ]
    },
    {
      "discipline": "philosophy_of_psychiatry",
      "framing": "Work classed here asks how OCPD should be carved up: which chapter it belongs in [P-F98FABFE07], and which traits are essential [P-F8ED33A0F1]. The 7 surveyed papers include 5 deep-extracted ones, averaging 22.0% biological, 64.0% psychological and 14.0% social content.",
      "primary_methods": "Conceptual critique of classification, combined with trait measurement [P-F8ED33A0F1] [P-FEFE2C271A].",
      "blind_spots": "Most of these papers refine the category and do not ask whether rigidity is a disorder, a value or a fit problem. No bioethics or critical psychiatry paper was surveyed to press that question.",
      "key_citations": [
        "P-F98FABFE07",
        "P-F8ED33A0F1",
        "P-FEFE2C271A",
        "P-4FC556CB36",
        "P-5D0C1BF339"
      ]
    },
    {
      "discipline": "phenomenology",
      "framing": "Phenomenological work describes a 'myth of perfection' that protects the person while driving inhibition and excessive concern with detail [P-265D1B2D8C]. All 3 surveyed papers were deep-extracted, averaging 35.0% biological, 55.0% psychological and 10.0% social content.",
      "primary_methods": "Clinical description and comparison of symptoms with OCD [P-265D1B2D8C] [P-FA7E3BEE4B].",
      "blind_spots": "These are clinicians' descriptions, not first-person reports. One of the three papers is mainly about misophonia, where 26% had comorbid OCPD traits [P-765DCE11B4].",
      "key_citations": [
        "P-265D1B2D8C",
        "P-FA7E3BEE4B",
        "P-765DCE11B4"
      ]
    },
    {
      "discipline": "lived_experience",
      "framing": "The one study here presents OCPD as it is felt by family members, with severe mental pressure on daughters [P-9E67EC97E9]. The single surveyed paper was deep-extracted, so its split of 5.0% biological, 55.0% psychological and 40.0% social describes one study.",
      "primary_methods": "Interviews with 15 daughters of fathers with OCPD [P-9E67EC97E9].",
      "blind_spots": "Relatives' suffering is real evidence but does not tell us what the condition is like from within. With no patient voice, the corpus risks describing people with OCPD only as a burden on others.",
      "key_citations": [
        "P-9E67EC97E9"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Categorical personality disorder model",
      "tier": "mainstream_consensus",
      "core_claim": "OCPD is an enduring pattern of perfectionism, rigidity and control that impairs functioning and is distinct from OCD [P-D87672EB76] [P-AA76CED11F].",
      "evidence_status": "Persistent functional difficulty [P-277F412C35] and limited overlap with OCD [P-AA76CED11F] support it. Personality disorder diagnoses have nonetheless shown considerable instability [P-277F412C35], and individual criteria differ in how much they change [P-FD73E60C78].",
      "mainstream_response": "This remains the working diagnosis in most studies here. Its defenders accept that treatment research is sparse and that no definitive empirically supported treatment exists [P-D87672EB76].",
      "citations": [
        "P-D87672EB76",
        "P-AA76CED11F",
        "P-277F412C35",
        "P-FD73E60C78"
      ]
    },
    {
      "theory_name": "Dimensional trait and anankastia models",
      "tier": "active_debate",
      "core_claim": "OCPD is better described as a trait profile centred on rigid perfectionism, or as ICD-11 anankastia, than as a yes-or-no category [P-FEFE2C271A] [P-039CE46976].",
      "evidence_status": "A revised trait profile that added anxiousness and workaholism showed good validity [P-FEFE2C271A], and factor analyses support anankastia [P-039CE46976]. Support for clinical utility is limited [P-039CE46976].",
      "mainstream_response": "Critics working in the same tradition say the DSM-5 alternative model omits important features such as excessive deliberation and moral scrupulousness [P-F8ED33A0F1]. The disagreement is over which traits to include as much as over dimensions themselves.",
      "citations": [
        "P-FEFE2C271A",
        "P-039CE46976",
        "P-F8ED33A0F1"
      ]
    },
    {
      "theory_name": "Obsessive-compulsive spectrum model",
      "tier": "active_debate",
      "core_claim": "OCPD resembles OCD closely enough in phenomenology, comorbidity and neurocognition to be considered part of an obsessive-compulsive spectrum [P-FA7E3BEE4B].",
      "evidence_status": "Set-shifting and planning deficits overlap with OCD [P-8DA1DD199A]. Neuroimaging suggests important differences [P-1159251B91], and most people with either condition do not have the other [P-AA76CED11F].",
      "mainstream_response": "A practice review treats them as two distinct but frequently comorbid conditions that may share mechanisms [P-4FC556CB36]. Data remain insufficient for a comprehensive neurobiological model [P-1159251B91].",
      "citations": [
        "P-FA7E3BEE4B",
        "P-8DA1DD199A",
        "P-1159251B91",
        "P-AA76CED11F",
        "P-4FC556CB36"
      ]
    },
    {
      "theory_name": "Perfectionism and uncertainty-intolerance maintenance model",
      "tier": "active_debate",
      "core_claim": "Perfectionism and intolerance of uncertainty keep the problem going, and coping and flexibility can change in therapy [P-5D0C1BF339] [P-E6124C5F00].",
      "evidence_status": "Intolerance of uncertainty mediated reduced quality of life [P-5D0C1BF339], and radically open DBT improved some coping processes in depressed people with OCPD [P-E6124C5F00]. That analysis found no significant difference in depression, and OCPD did not moderate treatment effects [P-E6124C5F00].",
      "mainstream_response": "The approach is taken seriously but lacks dedicated trials in this corpus; the metacognitive therapy evidence here is a single case [P-D96FCCECBD].",
      "citations": [
        "P-5D0C1BF339",
        "P-E6124C5F00",
        "P-D96FCCECBD"
      ]
    },
    {
      "theory_name": "Work-culture and overwork account",
      "tier": "heterodox_minority",
      "core_claim": "Compulsive overworking links OCPD to work addiction and burnout, so the disorder may partly be sustained by settings that reward it [P-E96E2CA369].",
      "evidence_status": "OCPD criteria were met by 40% of 84 women with stress-related exhaustion and were associated with burnout over 7 years [P-34C9132790]. The claim that workplaces sustain the traits is an interpretation; no study here tests it, and the sample was selected.",
      "mainstream_response": "Some personality research treats workaholism as relevant to the construct [P-F8ED33A0F1] [P-FEFE2C271A], but frames it as a trait of the person more than as a feature of the job.",
      "citations": [
        "P-E96E2CA369",
        "P-34C9132790",
        "P-F8ED33A0F1",
        "P-FEFE2C271A"
      ]
    },
    {
      "theory_name": "Psychasthenia and the anal character",
      "tier": "historical",
      "core_claim": "Early accounts explained orderliness and rigidity through Janet's psychasthenia, Freud's anal character and Schneider's anankastia [P-2E029FBF7D].",
      "evidence_status": "These concepts are known here through one review [P-2E029FBF7D]. They were clinical and theoretical formulations, and no paper in this corpus tests the developmental claims behind them.",
      "mainstream_response": "Current classifications keep the description more than the explanation; ICD-11 retains the term anankastia for a domain that overlaps with DSM-5 OCPD traits [P-039CE46976].",
      "citations": [
        "P-2E029FBF7D",
        "P-039CE46976"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Obsessive-Compulsive Personality Disorder (`obsessive_compulsive_personality_disorder`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 249 | Deep Extracted: 44 | Research Depth: 91.5/100 (Comprehensive)
- Mechanical Gate: citations 215/215 (100.0%), verbatim quotes 42/42 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 249, "extracted_papers": 44, "extracted_full_text_count": 6, "full_text_count": 20, "abstract_only_count": 228, "metadata_only_count": 1, "full_text_pct": 8.0, "total_citations": 13151, "median_citations": 23, "median_sample_size": 280, "empirical_with_sample_n": 26, "year_min": 1983, "year_max": 2027, "unclassified_reference_edges": 122, "bps_framing_divergence": 62.4, "extracted_evidence_pyramid": {"qualitative": 2, "philosophical_conceptual": 3, "review_or_commentary": 8, "epidemiological_cohort": 21, "rct": 1, "systematic_review": 4, "genetics_gwas": 2, "meta_analysis": 1, "neuroimaging": 2}}, "approach_counts_surveyed": {"biological": 155, "psychological": 44, "social": 39, "philosophical": 11}, "discipline_counts_surveyed": {"psychiatry": 118, "neuroscience": 16, "genetics": 12, "psychopharmacology": 9, "clinical_psychology": 40, "cognitive_psychology": 3, "developmental_psychology": 1, "epidemiology": 34, "public_health": 4, "sociology": 0, "anthropology": 0, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 7, "phenomenology": 3, "bioethics_law": 0, "critical_psychiatry": 0, "lived_experience": 1}, "cross_discipline_cohesion_score": 61.7, "cross_discipline_resolved_links": 230, "approach_cohesion_score": 43.0, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.524, "neuroscience": 0.1, "genetics": 0.429, "psychopharmacology": 0.207, "clinical_psychology": 0.491, "epidemiology": 0.059, "phenomenology": 0.0}, "strongest_citation_bridges": [{"source_discipline": "clinical_psychology", "target_discipline": "psychiatry", "citation_share": 0.351, "count": 20}, {"source_discipline": "psychiatry", "target_discipline": "clinical_psychology", "citation_share": 0.232, "count": 19}, {"source_discipline": "psychopharmacology", "target_discipline": "psychiatry", "citation_share": 0.379, "count": 11}, {"source_discipline": "genetics", "target_discipline": "psychiatry", "citation_share": 0.381, "count": 8}, {"source_discipline": "psychopharmacology", "target_discipline": "neuroscience", "citation_share": 0.276, "count": 8}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 249 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"philosophical": 9, "social": 9, "biological": 19, "psychological": 7}, "bps_n_by_discipline": {"lived_experience": 1, "phenomenology": 3, "history_of_psychiatry": 1, "public_health": 3, "psychiatry": 7, "philosophy_of_psychiatry": 5, "clinical_psychology": 4, "cognitive_psychology": 3, "neuroscience": 4, "genetics": 4, "epidemiology": 5, "psychopharmacology": 4}, "bps_n_by_era": {"2015–Present": 25, "2000–2014": 18, "Pre-2000": 1}, "bps_overall": {"bio": 0.382, "psycho": 0.447, "social": 0.171}, "bps_by_approach": {"biological": {"bio": 0.637, "psycho": 0.273, "social": 0.09}, "psychological": {"bio": 0.129, "psycho": 0.7, "social": 0.171}, "social": {"bio": 0.178, "psycho": 0.467, "social": 0.355}, "philosophical": {"bio": 0.244, "psycho": 0.6, "social": 0.156}}, "bps_by_discipline": {"lived_experience": {"bio": 0.05, "psycho": 0.55, "social": 0.4}, "phenomenology": {"bio": 0.35, "psycho": 0.55, "social": 0.1}, "history_of_psychiatry": {"bio": 0.25, "psycho": 0.55, "social": 0.2}, "public_health": {"bio": 0.1, "psycho": 0.417, "social": 0.483}, "psychiatry": {"bio": 0.327, "psycho": 0.511, "social": 0.162}, "philosophy_of_psychiatry": {"bio": 0.22, "psycho": 0.64, "social": 0.14}, "clinical_psychology": {"bio": 0.07, "psycho": 0.705, "social": 0.225}, "cognitive_psychology": {"bio": 0.207, "psycho": 0.693, "social": 0.1}, "neuroscience": {"bio": 0.88, "psycho": 0.085, "social": 0.035}, "genetics": {"bio": 0.775, "psycho": 0.17, "social": 0.055}, "epidemiology": {"bio": 0.21, "psycho": 0.48, "social": 0.31}, "psychopharmacology": {"bio": 0.8, "psycho": 0.145, "social": 0.055}}, "bps_by_era": {"Pre-2000": {"bio": 0.75, "psycho": 0.2, "social": 0.05}, "2000–2014": {"bio": 0.417, "psycho": 0.407, "social": 0.176}, "2015–Present": {"bio": 0.342, "psycho": 0.486, "social": 0.172}}, "evidence_pyramid": {"epidemiological_cohort": 44, "review_or_commentary": 139, "meta_analysis": 5, "rct": 6, "systematic_review": 8, "historical": 6, "neuroimaging": 4, "qualitative": 24, "genetics_gwas": 5, "philosophical_conceptual": 8}, "weird_analysis": {"weird_pct": 81.0, "non_weird_pct": 19.0, "unknown_geo_count": 28, "known_geo_count": 221, "by_region": {"North America": 90, "Western & Northern Europe": 55, "Southern & Eastern Europe": 25, "Middle East & North Africa": 15, "Oceania": 12, "Sub-Saharan Africa": 8, "East & Southeast Asia": 8, "South Asia": 4, "Latin America": 4}, "top_countries": [{"country": "US", "count": 83}, {"country": "GB", "count": 28}, {"country": "IT", "count": 19}, {"country": "AU", "count": 10}, {"country": "TR", "count": 9}, {"country": "ZA", "count": 8}, {"country": "CA", "count": 7}, {"country": "SE", "count": 6}, {"country": "CN", "count": 6}, {"country": "FR", "count": 5}]}, "epistemic_distribution": {"active_debate": 33, "historical": 1, "mainstream_consensus": 10}, "validity_index": 70.9, "controversy_index": 79.2, "literature_comorbidity_updates": [{"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.72, "supporting_paper_count": 3, "supporting_paper_ids": ["P-E6124C5F00", "P-E96E2CA369", "P-E3FBCE7DC3"], "description": "OCPD is described as commonly comorbid with MDD and associated with worse outcomes; the 117 of 250 with OCPD come from a selected treatment-refractory sample."}, {"target_id": "obsessive_compulsive_disorder", "target_name": "Obsessive-Compulsive Disorder", "odds_ratio": null, "co_occurrence_pct": 25.0, "likelihood_score": 0.5, "supporting_paper_count": 4, "supporting_paper_ids": ["P-AA76CED11F", "P-D147BA54ED", "P-BA5FF9B87A", "P-4FC556CB36"], "description": "The text states 75% of people with OCD do not have OCPD, implying about 25% of OCD clinical samples do."}, {"target_id": "misophonia", "target_name": "Misophonia", "odds_ratio": null, "co_occurrence_pct": 26.0, "likelihood_score": 0.51, "supporting_paper_count": 1, "supporting_paper_ids": ["P-765DCE11B4"], "description": "26% of misophonia subjects had comorbid traits of OCPD; the denominator is misophonia patients."}, {"target_id": "anorexia_nervosa", "target_name": "Anorexia Nervosa", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-A0B99B7C95"], "description": "Familial association: OCPD more prevalent among first-degree relatives of probands; not within-person co-occurrence."}]}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-765DCE11B4] (2020) Misophonia: Phenomenology, comorbidity and demographics in a large sample | disc=phenomenology | tier=active_debate | n=575 | bps=(0.40/0.50/0.10) | findings: In a misophonia clinic sample of 575, 148 (26%) had comorbid traits of OCPD, not necessarily the full disorder.; The authors note possible selection and confirmation bias because this was a single-site study using their own criteria. | quotes: "148 (26%) subjects had comorbid traits of obsessive-compulsive personality disorder" (OCPD traits in misophonia)
- [P-E96E2CA369] (2020) Work Addiction, Obsessive-Compulsive Personality Disorder, Burn-Out, and Global Burden of Disease: Implications from the | disc=public_health | tier=active_debate | n=N/A | bps=(0.10/0.40/0.50) | findings: Compulsive overworking in OCPD is closely related to work addiction, for which OCPD was suggested to be the major risk factor.; There has been no systematic effort to investigate the role of OCPD in the consequences of occupational stress and high workload. | quotes: "This compulsive overworking is closely related to the concept of work addiction" (Overlap with work addiction)
- [P-277F412C35] (2005) Stability of functional impairment in patients with schizotypal, borderline, avoidant, or obsessive-compulsive personali | disc=clinical_psychology | tier=mainstream_consensus | n=600 | bps=(0.15/0.50/0.35) | findings: Over two years, patients with borderline or obsessive-compulsive personality disorder showed no overall improvement in functioning.; Diagnoses of personality disorder have shown considerable instability, whereas impairment, especially social, may be the enduring component. | quotes: "Follow-up and follow-along studies have shown considerable diagnostic instability of PDs" (Diagnostic instability)
- [P-FD73E60C78] (2005) Two-year prevalence and stability of individual DSM-IV criteria for schizotypal, borderline, avoidant, and obsessive-com | disc=epidemiology | tier=mainstream_consensus | n=474 | bps=(0.20/0.60/0.20) | findings: Rigidity and problems delegating were the most prevalent and least changeable OCPD criteria over two years; miserly and strict moral behaviors were the least prevalent and most changeable.; The patterns suggest that personality disorders are hybrids of traits and symptomatic behaviors. | quotes: "These patterns suggest that personality disorders are hybrids of traits and symptomatic behaviors" (Hybrid model)
- [P-D87672EB76] (2022) Obsessive-Compulsive Personality Disorder: A Review of Symptomatology, Impact on Functioning, and Treatment | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.20/0.65/0.15) | findings: OCPD is described as one of the most common personality disorders, with estimated prevalence from 1.9% to 7.8%.; There is little empirical research on treatment and no definitive empirically supported treatment. | quotes: "there is no definitive empirically supported treatment for the condition" (Treatment gap)
- [P-A899EA718F] (2022) A meta-analysis and meta-regression analysis of the global prevalence of obsessive-compulsive personality disorder | disc=epidemiology | tier=mainstream_consensus | n=89264 | bps=(0.30/0.40/0.30) | findings: Pooled global prevalence was 6.5% (95% CI 4.3-9.1%) across 46 articles and 89,264 individuals, with higher rates in clinical populations.; There was no gender-related effect, but prevalence may decrease with age.; Current diagnostic tools may detect OCPD in cross-sectional assessment but not throughout a person's life. | quotes: "There was no gender-related effect, but OCPD prevalence rates may decrease with age increase." (Demographic pattern)
- [P-039CE46976] (2021) Obsessive-Compulsive (Anankastic) Personality Disorder in the ICD-11: A Scoping Review | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.30/0.50/0.20) | findings: Across 19 included articles, the ICD-11 anankastia domain overlapped with DSM-5 OCPD traits, and factor analyses supported its diagnostic validity.; There is only some support for clinical utility, and further studies are needed. | quotes: "There is some support for the clinical utility of the ICD-11 PD model of anankastia but further studies are needed" (Clinical utility)
- [P-A2D4E93328] (2020) Mental Fatigue, But Not other Fatigue Characteristics, as a Candidate Feature of Obsessive Compulsive Personality Disord | disc=psychiatry | tier=active_debate | n=85 | bps=(0.35/0.55/0.10) | findings: In 85 patients with anxiety and mood disorders, OCPD was linked to mental fatigue (OR 1.27; 95% CI 1.02-1.58) but not to other fatigue dimensions or executive functions. | quotes: "there was a significant link between OCPD and mental fatigue (OR, 1.27; 95% CI, 1.02 to 1.58; p = 0.033)" (Mental fatigue association)
- [P-1B01E53530] (2002) Functional impairment in patients with schizotypal, borderline, avoidant, or obsessive-compulsive personality disorder | disc=epidemiology | tier=mainstream_consensus | n=668 | bps=(0.20/0.50/0.30) | findings: Schizotypal and borderline patients had significantly more impairment at work, in relationships and at leisure than patients with OCPD or major depressive disorder.; Differences remained after covarying for demographic differences and comorbid axis I psychopathology. | quotes: "These differences were found across assessment modalities and remained significant after covarying for demographic differences and comorbid axis I psychopathology." (Robustness of impairment differences)
- [P-65702D69E6] (2000) A family study of obsessive-compulsive disorder | disc=genetics | tier=mainstream_consensus | n=N/A | bps=(0.75/0.15/0.10) | findings: Lifetime OCD prevalence was higher in relatives of 80 OCD probands than in control relatives (11.7% vs 2.7%); the available text concerns OCD and reports nothing on OCPD. | quotes: "Obsessions are more specific to the phenotype than are compulsions." (OCD phenotype specificity; not about OCPD)
- [P-D9B1D73A75] (2003) Childhood obsessive-compulsive personality traits in adult women with eating disorders: defining a broader eating disord | disc=psychiatry | tier=active_debate | n=100 | bps=(0.35/0.55/0.10) | findings: In a retrospective case-control study, the odds ratio for eating disorders rose by a factor of 6.9 for each additional childhood obsessive-compulsive personality trait.; Women with eating disorders who recalled childhood perfectionism and rigidity had higher later rates of OCPD and OCD than those who did not. | quotes: "Childhood traits reflecting obsessive-compulsive personality appear to be important risk factors for the development of eating disorders" (Childhood traits and eating disorders)
- [P-30F49DBA29] (2010) Probing compulsive and impulsive behaviors, from animal models to endophenotypes: a narrative review | disc=psychopharmacology | tier=active_debate | n=N/A | bps=(0.90/0.08/0.02) | findings: The review proposes that failures of cortical control over fronto-striatal circuits may underpin impulsive and compulsive acts in disorders including OCPD.; Impulsivity and compulsivity each seem multidimensional and are mediated by overlapping as well as distinct neural substrates. | quotes: "Impulsive or compulsive behaviors are mediated by overlapping as well as distinct neural substrates." (Overlapping and distinct substrates)
- [P-2D7F158C1A] (2025) Gray and white matter alterations in Obsessive-Compulsive Personality Disorder: a data fusion machine learning approach | disc=neuroscience | tier=active_debate | n=64 | bps=(0.92/0.06/0.02) | findings: In 30 people with OCPD and 34 controls, two gray matter networks and one white matter network differed, including Default Mode and Salience Network regions.; The neural bases of OCPD are understudied, and the contribution of white matter abnormalities is still unclear. | quotes: "unlike OCD, the neural bases of OCPD are understudied" (Evidence gap)
- [P-4F03A6B4AB] (2014) Genetic neuropathology of obsessive psychiatric syndromes | disc=genetics | tier=active_debate | n=N/A | bps=(0.95/0.03/0.02) | findings: Prefrontal expression of 286 genes differed between controls and a combined OCD/OCPD/tic group (N=16), and of 6 genes between controls and eating disorder cases.; No clinical risk SNPs were associated with expression in the obsessive cohort, suggesting that larger samples or other brain regions may be required; OCPD was not analysed separately. | quotes: "none of the clinical risk SNPs were among the eQTLs and none were significantly associated with gene expression within the broad obsessive cohort" (Null genetic association)
- [P-C50EBA3613] (2020) Altered spontaneous brain activity in obsessive-compulsive personality disorder | disc=neuroscience | tier=active_debate | n=74 | bps=(0.90/0.08/0.02) | findings: In 37 patients and 37 controls, OCPD showed increased low-frequency activity in caudate, precuneus, insula and medial superior frontal gyrus and decreased activity in fusiform and lingual gyri.; Patients with comorbidity were excluded, cognition was not assessed and the analysis was cross-sectional. | quotes: "The ALFF values in the left precuneus correlated with OCPD severity scores." (Severity correlate)
- [P-1159251B91] (2022) The neurobiology of obsessive-compulsive personality disorder: a systematic review | disc=neuroscience | tier=mainstream_consensus | n=N/A | bps=(0.85/0.10/0.05) | findings: Across 49 articles, executive and flexibility deficits suggest a continuum with OCD, but neuroimaging implicating precuneus and amygdala suggests important differences.; No well-powered genetic studies of OCPD were found and data are insufficient for a comprehensive neurobiological model. | quotes: "there are insufficient data on which to base a comprehensive model of the neurobiology of OCPD" (Limits of neurobiological evidence)
- [P-C8D1F238D4] (2016) OBSESSIVE-COMPULSIVE PERSONALITY DISORDER: EVIDENCE FOR TWO DIMENSIONS | disc=genetics | tier=active_debate | n=844 | bps=(0.70/0.25/0.05) | findings: Factor analysis identified two OCPD dimensions, order/control and hoarding/indecision, in adults from OCD-affected families.; The hoarding/indecision factor was familial (rICC = .354) and showed modest linkage to a region on chromosome 10. | quotes: "The results indicate two factors of OCPD, order/control and hoarding/indecision." (Two-dimensional structure)
- [P-FA7E3BEE4B] (2007) Does obsessive-compulsive personality disorder belong within the obsessive-compulsive spectrum? | disc=phenomenology | tier=active_debate | n=N/A | bps=(0.60/0.30/0.10) | findings: The article critically examines whether OCPD belongs in the obsessive-compulsive spectrum, noting resemblance to OCD in phenomenology, comorbidity, neurocognition and treatment response. | quotes: "This article critically examines the nosological profile of OCPD with special reference to OCD and related disorders." (Nosological question)
- [P-F8ED33A0F1] (2022) The alternative model of personality disorder is inadequate for capturing obsessive-compulsive personality disorder | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.15/0.70/0.15) | findings: The DSM-5 alternative model as a whole fails to account adequately for the broader features of OCPD, although rigid perfectionism relates highly to OCPD measures.; The model lacks traits such as workaholism, excessive deliberation and moral scrupulousness. | quotes: "the AMPD as a whole fails to adequately account for the broader features of the legacy OCPD construct" (Critique of the alternative model)
- [P-BFEE982B3B] (2025) Orthorexia in obsessive-compulsive personality disorder: the impact of perfectionism and metacognition | disc=cognitive_psychology | tier=active_debate | n=146 | bps=(0.05/0.85/0.10) | findings: Compared with 73 matched controls, 73 patients with OCPD scored higher on perfectionism, orthorexia and metacognitive activity and had lower BMIs.; The authors suggest that metacognitive therapy may reduce orthorexic behaviours; the study did not test treatment. | quotes: "metacognition was found to have a partial mediating effect on the relationship between perfectionism and orthorexia" (Partial mediation)
- [P-717ECEAFAC] (2026) Mediating Effects of Emotion Dysregulation and Negative Perfectionism on the Link Between Adverse Parenting and Obsessiv | disc=clinical_psychology | tier=active_debate | n=827 | bps=(0.03/0.72/0.25) | findings: In 827 Chinese university students, adverse parenting was associated with OCPD features directly (beta 0.160) and through maladaptive emotion regulation and negative perfectionism.; The design was cross-sectional with convenience sampling and self-reported features, although the authors use causal language. | quotes: "This study adopted a cross-sectional design and multi-channel convenience sampling approach." (Design limitation)
- [P-E3FBCE7DC3] (2009) Obsessive-compulsive personality disorder and suicidal behavior: evidence for a positive association in a sample of depr | disc=psychiatry | tier=active_debate | n=311 | bps=(0.30/0.55/0.15) | findings: In a sample of 311, depressed patients with OCPD had more current and lifetime suicide ideation (P = .004) and more past attempts (P = .04) than comparison groups.; Limitations were the cross-sectional design, retrospective sample and limited generalizability. | quotes: "Limitations of this study were its cross-sectional design, retrospective sample, and limited generalizability to the population at large." (Study limitations)
- [P-25F2732ACE] (2022) Obsessive-compulsive personality disorder in rapid eye movement sleep behavior disorder | disc=neuroscience | tier=active_debate | n=89 | bps=(0.85/0.10/0.05) | findings: OCPD was more frequent in REM sleep behavior disorder patients (55.2%) than healthy controls (13.3%), and did not differ significantly from Parkinson's disease patients.; The authors suggest a possible common RBD-PD personality profile. | quotes: "The most frequent PeDs was the Obsessive–Compulsive one (OCPeD)" (Most frequent personality disorder)
- [P-FEFE2C271A] (2023) Validity of a Revised Obsessive-Compulsive Personality Disorder (OCPD) Trait Profile and Its Relationship with Social In | disc=philosophy_of_psychiatry | tier=active_debate | n=1008 | bps=(0.15/0.65/0.20) | findings: In an online sample of 1008, rigid perfectionism captured the core phenomenology of OCPD, while restricted affectivity and intimacy avoidance were not conceptually related to it.; A revised trait profile adding anxiousness and workaholism showed good validity and was marked by social interaction anxiety and dysfunctional coping. | quotes: "rigid perfectionism captured the core phenomenology of OCPD whereas restricted affectivity and intimacy avoidance were not conceptually related to the OCPD construct" (Trait content of the construct)
- [P-F98FABFE07] (2014) Obsessive-compulsive (anankastic) personality disorder: toward the ICD-11 classification | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.50/0.35/0.15) | findings: The paper weighs whether OCPD belongs with obsessive-compulsive and related disorders or personality disorders, using phenomenology, course, heritability, comorbidity, neurocognition and treatment response.; OCPD has historically been conceptualized as closely related to OCD. | quotes: "Historically, OCPD has been conceptualized as bearing a close relationship with obsessive-compulsive disorder (OCD)." (Historical conceptualization)
- [P-E6124C5F00] (2026) Obsessive-compulsive personality disorder in radically open dialectical behavior therapy for treatment-refractory depres | disc=clinical_psychology | tier=active_debate | n=250 | bps=(0.05/0.85/0.10) | findings: In a secondary analysis of a 250-participant trial, those with OCPD (n=117) improved more in emotional approach coping and psychological flexibility with RO DBT plus usual treatment at 12 months, but not in depression or interpersonal functioning.; OCPD did not moderate treatment effects; that moderation aim was added as an exploratory analysis and was not pre-registered. | quotes: "with no significant differences observed for depression or interpersonal functioning" (Null effects on depression and interpersonal functioning) | "OCPD presence did not predict any outcomes within the RO DBT group, nor moderate the effect of treatment on outcomes" (No moderation by OCPD)
- [P-BA5FF9B87A] (2025) The Association Between Oral Health and the Tendencies to Obsessive-Compulsive Behavior in Biomedical Students-A Questio | disc=clinical_psychology | tier=active_debate | n=384 | bps=(0.05/0.75/0.20) | findings: Among 384 biomedical students, those with higher OCPD tendencies had better oral health behaviour scores (8.0 vs. 7.0).; The survey was cross-sectional, and the authors call for larger longitudinal studies. | quotes: "though excessive rigidity may pose risks such as over-brushing" (Limits of adaptive rigidity)
- [P-D6AD78AEBB] (2010) Pharmacological interventions for obsessive-compulsive personality disorder | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.70/0.20/0.10) | findings: This is a Cochrane review protocol setting out the aim of evaluating drug treatment for OCPD; it reports no results.; Background estimates put prevalence around 1% in community samples and 3% to 10% in clinical samples.; The classic distinction holds that OCD symptoms are egodystonic whereas OCPD traits are ego-syntonic. | quotes: "This is the protocol for a review and there is no abstract." (Protocol status)
- [P-D96FCCECBD] (2011) Progressively promoting metacognition in a case of obsessive-compulsive personality disorder treated with metacognitive  | disc=cognitive_psychology | tier=active_debate | n=1 | bps=(0.02/0.83/0.15) | findings: Session transcripts from one good-outcome case are used to illustrate how metacognitive interpersonal therapy promotes metacognition in OCPD.; Generalizing the procedure and testing it empirically are discussed as future steps. | quotes: "Qualitative analysis of session transcript excerpts from a good-outcome case treated with metacognitive interpersonal therapy." (Single-case design)
- [P-5D0C1BF339] (2020) Intolerance of uncertainty and obsessive-compulsive personality disorder | disc=philosophy_of_psychiatry | tier=active_debate | n=610 | bps=(0.10/0.80/0.10) | findings: A self-identified OCPD group (n = 76) reported higher intolerance of uncertainty than a community sample (n = 534) after controlling for anxiety, depression, stress and OCD symptoms.; Intolerance of uncertainty significantly mediated the relationship between OCPD traits and reduced quality of life. | quotes: "IU significantly mediated the relationship between OCPD traits and reduced quality of life" (Mediation of quality of life)
- [P-A0B99B7C95] (2007) The association of anxiety disorders and obsessive compulsive personality disorder with anorexia nervosa: evidence from  | disc=genetics | tier=active_debate | n=1221 | bps=(0.70/0.25/0.05) | findings: First-degree relatives of probands with anorexia nervosa had higher prevalence of OCPD and several anxiety disorders than relatives of never-ill controls.; Anorexia nervosa may share familial liability factors with various anxiety phenotypes. | quotes: "Anorexia nervosa may share familial liability factors in common with various anxiety phenotypes." (Shared familial liability)
- [P-DADDFD9923] (2012) Prevalence, correlates, and comorbidity of DSM-IV obsessive-compulsive personality disorder: results from the National E | disc=epidemiology | tier=mainstream_consensus | n=43093 | bps=(0.25/0.35/0.40) | findings: Lifetime prevalence of OCPD was 7.8% among 43,093 US adults, with the same rate in men and women.; OCPD was less common in younger adults, Asians and Hispanics and more common in people with a high school education or less.; After adjustment, current associations remained significant for all mood and anxiety disorders and lifetime personality disorders. | quotes: "The prevalence of lifetime OCPD was 7.8%, with rates the same for men and women." (National prevalence)
- [P-8DA1DD199A] (2015) The neuropsychology of obsessive-compulsive personality disorder: a new analysis | disc=cognitive_psychology | tier=active_debate | n=36 | bps=(0.55/0.40/0.05) | findings: Twenty-one nonclinical people meeting OCPD criteria made more set-shifting errors and showed slower planning than 15 controls, while decision-making did not differ.; The authors interpret the impairment profile as overlapping with that of OCD. | quotes: "This profile of impairment overlaps with that of OCD" (Overlap with OCD profile)
- [P-89D5E326E1] (2022) Efficacy and tolerability of pharmacotherapy for obsessive-compulsive personality disorder: a systematic review of rando | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.85/0.10/0.05) | findings: Only two randomized trials of pharmacotherapy were found: citalopram outperformed sertraline in depressed patients with comorbid OCPD (n = 71), and fluvoxamine outperformed placebo in a small study (n = 24).; Risk of bias could not be assessed and findings have very low certainty. | quotes: "Risk of bias and quality assessment of these studies was not possible, and findings have very low levels of certainty." (Certainty of evidence)
- [P-34C9132790] (2024) Is the road to burnout paved with perfectionism? The prevalence of obsessive-compulsive personality disorder in a clinic | disc=epidemiology | tier=active_debate | n=84 | bps=(0.10/0.55/0.35) | findings: Of 84 female patients with stress-related exhaustion, 40% fulfilled criteria for OCPD.; OCPD was associated with burnout and depression symptoms at baseline and over 7 years, but not with levels of anxiety. | quotes: "No significant association between OCPD and levels of anxiety was observed." (Null anxiety association)
- [P-4FC556CB36] (2022) Obsessive-Compulsive Disorder With Co-Occurring Obsessive-Compulsive Personality Disorder: A Practice Focused Review | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.20/0.70/0.10) | findings: The review treats OCD and OCPD as two distinct but frequently comorbid conditions and discusses shared mechanisms that may link them.; It addresses how comorbid OCPD may complicate cognitive-behavioral treatment for OCD. | quotes: "including shared mechanisms that may drive the association between these two distinct conditions" (Shared mechanisms, distinct conditions)
- [P-D147BA54ED] (1997) Predictive value of obsessive-compulsive personality disorder in antiobsessional pharmacological treatment | disc=psychopharmacology | tier=active_debate | n=30 | bps=(0.75/0.20/0.05) | findings: In 30 OCD patients given ten weeks of serotonin reuptake inhibitor treatment, the presence of OCPD predicted poorer response, as did the total number of personality disorders. | quotes: "did predict poorer response to pharmacological treatment in OCD" (OCPD as predictor of response)
- [P-AA76CED11F] (2005) Obsessive compulsive personality disorder and obsessive compulsive disorder: clinical characteristics, diagnostic diffic | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.45/0.45/0.10) | findings: Using DSM-IV criteria, most people with OCD (75%) did not have OCPD, and most people with OCPD (80%) did not have OCD.; The literature does not support either condition as a necessary or sufficient component of the other. | quotes: "the literature does not support either one as a necessary or sufficient component of the other" (Boundary with OCD)
- [P-2E029FBF7D] (2025) Anankastic personality in historical and contemporary perspective: a literature review | disc=history_of_psychiatry | tier=historical | n=N/A | bps=(0.25/0.55/0.20) | findings: The review roots OCPD in Janet's psychasthenia, Freud's anal character and Schneider's anankastia.; It describes OCPD as common yet rarely diagnosed, with frequent comorbidity. | quotes: "Roots OCPD in Janet's psychasthenia, Freud's anal character and Schneider's anankastia." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-9E67EC97E9] (2018) Experience of Living With Patients With Obsessive-Compulsive Personality Disorder: A Qualitative Study | disc=lived_experience | tier=active_debate | n=15 | bps=(0.05/0.55/0.40) | findings: Interviews with 15 daughters of fathers with OCPD found severe mental pressure on the daughters; patients' own accounts were not recorded.; The study recommends preventive support. | quotes: "Recommends preventive support; it does not record patients' own accounts." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-265D1B2D8C] (2009) The Myth of Perfection: Perfectionism in the Obsessive Personality | disc=phenomenology | tier=active_debate | n=N/A | bps=(0.05/0.85/0.10) | findings: The paper proposes a nuclear adaptive and defensive 'myth of perfection' in the obsessive personality.; It sets out the phenomenology of problematic perfectionism, including inhibition and excessive concern with detail. | quotes: "Sets out the phenomenology of problematic perfectionism, including inhibition and excessive concern with detail." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-1581CB7785] (2013) Mental health literacy and obsessive–compulsive personality disorder | disc=public_health | tier=active_debate | n=N/A | bps=(0.10/0.45/0.45) | findings: The authors conclude that greater public awareness and psychoeducation are needed for people with OCPD to seek treatment successfully.
- [P-E0E1A635A4] (2019) Mental Health Literacy of OCD and OCPD in a Rural Area | disc=public_health | tier=active_debate | n=89 | bps=(0.10/0.40/0.50) | findings: Among 89 rural participants, mental health literacy was low, specifically for OCPD.
- [P-DE2F0039ED] (2012) Obsessive–compulsive personality disorder: a review of current empirical findings | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.34/0.33/0.33) | findings: The packet identifies this only as a review of empirical findings on OCPD; no specific finding is available because the abstract was not read.

## Executive Hub Draft To Audit
### Overview
Obsessive-compulsive personality disorder (OCPD) is common in surveys and strikingly under-studied. Reviewers describe it as one of the most common personality disorders, with prevalence estimates from 1.9% to 7.8%, yet report no definitive empirically supported treatment [P-D87672EB76]. This hub surveys 249 papers, of which 44 were deep-extracted. The corpus-derived Validity Index is 70.9 and the Controversy Index 79.2. Both describe this literature, not the biological truth of the diagnosis.

Its best-supported boundary is with obsessive-compulsive disorder (OCD). Under DSM-IV criteria, 75% of people with OCD did not have OCPD, and 80% of people with OCPD did not have OCD [P-AA76CED11F]. The older distinction holds that OCD symptoms feel alien to the person while OCPD traits feel like part of the self [P-D6AD78AEBB]. Even so, set-shifting errors and slower planning in 21 nonclinical people meeting OCPD criteria overlap with the OCD profile [P-8DA1DD199A]. A systematic review finds both a possible continuum with OCD and important differences in neuroimaging, and judges the data insufficient for a full neurobiological model [P-1159251B91].

What the core of the disorder is remains open. Rigid perfectionism captured its central features in an online sample of 1008 [P-FEFE2C271A], but critics argue that the DSM-5 alternative model misses workaholism, excessive deliberation and moral scrupulousness [P-F8ED33A0F1]. In adults from OCD-affected families, the criteria split into order/control and hoarding/indecision [P-C8D1F238D4]. Across the 44 deep-extracted papers, framing averages 38.2% biological, 44.7% psychological and 17.1% social. The 19 biological-approach papers average 63.7% biological content, and the 7 psychological-approach papers average 70.0% psychological content.

The social side is thin. No sociology, anthropology, bioethics or law, or critical psychiatry paper was surveyed, which matters for a condition whose traits some workplaces may reward. OCPD has been proposed as a major risk factor for work addiction [P-E96E2CA369], and 40% of 84 women with stress-related exhaustion met its criteria [P-34C9132790]. The only lived-experience paper records daughters of fathers with OCPD, not people with the diagnosis [P-9E67EC97E9]. Among 221 papers with known geography, 81.0% are WEIRD. Discipline-level citation cohesion is 61.7 and approach-level cohesion 43.0. The mainstream and dissenting accounts therefore agree that rigidity can cause suffering, but they do not yet agree on when conscientiousness becomes disorder.

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): OCPD is linked to lasting difficulty: patients with it showed no overall improvement in functioning over two years [P-277F412C35], although their impairment was less than in schizotypal or borderline personality disorder [P-1B01E53530]. Rigid perfectionism appears central to the construct [P-FEFE2C271A], and factor analyses support the diagnostic validity of ICD-11 anankastia [P-039CE46976]. The Validity Index of 70.9 is a corpus-derived indicator, not proof of a natural kind. ['P-277F412C35', 'P-1B01E53530', 'P-FEFE2C271A', 'P-039CE46976']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): One dispute is whether OCPD belongs with personality disorders or with obsessive-compulsive and related disorders [P-F98FABFE07]. Another is whether the DSM-5 alternative model can describe it, since critics say the model as a whole fails to capture its broader features [P-F8ED33A0F1]. The corpus-derived Controversy Index is 79.2, and 33 of the 44 deep-extracted papers were coded as active debate. ['P-F98FABFE07', 'P-F8ED33A0F1']
- **biopsychosocial_balance** (Biopsychosocial Balance): Over the 44 deep-extracted papers, framing averages 38.2% biological, 44.7% psychological and 17.1% social, which describes emphasis and not causal shares. Small imaging studies report altered spontaneous activity in 37 patients [P-C50EBA3613], while adverse parenting was associated with OCPD features in 827 Chinese students [P-717ECEAFAC]. The parenting study was cross-sectional and self-reported, so it cannot show that parenting caused the traits. ['P-C50EBA3613', 'P-717ECEAFAC']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): A recent review roots OCPD in Janet's psychasthenia, Freud's anal character and Schneider's anankastia [P-2E029FBF7D], and it has long been conceptualised as closely related to OCD [P-F98FABFE07]. The ICD-11 anankastia domain overlaps with DSM-5 OCPD traits [P-039CE46976], so the older name has partly returned. With only 1 deep-extracted paper from before 2000, no trend in framing should be inferred from that era. ['P-2E029FBF7D', 'P-F98FABFE07', 'P-039CE46976']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): OCPD appears across several specialties: it was found in 55.2% of patients with REM sleep behavior disorder versus 13.3% of healthy controls [P-25F2732ACE], and it was more prevalent among first-degree relatives of people with anorexia nervosa than among relatives of controls [P-A0B99B7C95]. Depressed patients with OCPD reported more suicide ideation and past attempts than comparison groups [P-E3FBCE7DC3]. Approach-level citation cohesion is 43.0, which suggests these findings are only loosely joined. ['P-25F2732ACE', 'P-A0B99B7C95', 'P-E3FBCE7DC3']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 33 were coded as active debate, 10 as mainstream consensus and 1 as historical, with none coded as fringe. The leading alternatives are dimensional trait models [P-FEFE2C271A] and placement on an obsessive-compulsive spectrum [P-FA7E3BEE4B]. These are arguments within the field about how to describe the condition, not denials that it causes difficulty. ['P-FEFE2C271A', 'P-FA7E3BEE4B']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): The criteria do not behave alike: rigidity and problems delegating were the most prevalent and least changeable over two years, and the authors suggest personality disorders are hybrids of traits and symptomatic behaviours [P-FD73E60C78]. A factor analysis found two dimensions, order/control and hoarding/indecision, in OCD-affected families [P-C8D1F238D4]. OCD and OCPD can co-occur but neither is a necessary or sufficient component of the other [P-AA76CED11F]. ['P-FD73E60C78', 'P-C8D1F238D4', 'P-AA76CED11F']
- **evidence_quality_replication** (Evidence Quality & Replication Health): Biological findings rest on small groups, such as 30 people with OCPD in one machine-learning imaging study [P-2D7F158C1A], and no well-powered genetic study of OCPD was found by a 49-article review [P-1159251B91]. One gene-expression study combined OCD, OCPD and tic cases in a group of 16 [P-4F03A6B4AB], so it cannot speak to OCPD alone. Of the 44 deep extractions, 6 used full text. ['P-2D7F158C1A', 'P-1159251B91', 'P-4F03A6B4AB']
- **treatment_landscape** (Treatment & Intervention Landscape): Treatment evidence is weak: a systematic review found only two randomised drug trials, with very low certainty [P-89D5E326E1]. In a secondary analysis of a depression trial, participants with OCPD (n=117) gained more in emotional approach coping and psychological flexibility with radically open DBT, but not significantly more in depression or interpersonal functioning [P-E6124C5F00]. OCPD may also matter for OCD care, since it predicted poorer drug response in a study of 30 patients [P-D147BA54ED]. ['P-89D5E326E1', 'P-E6124C5F00', 'P-D147BA54ED']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): Pooled global prevalence was 6.5% (95% CI 4.3-9.1%) with no gender-related effect [P-A899EA718F], and a US survey of 43,093 adults found 7.8% lifetime prevalence with equal rates in men and women [P-DADDFD9923]. In that survey OCPD was less common among Asians and Hispanics [P-DADDFD9923], a difference that could reflect measurement or norms as well as true rates. Of 221 surveyed papers with known geography, 81.0% are WEIRD, and no anthropology paper was surveyed. ['P-A899EA718F', 'P-DADDFD9923']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): The only lived-experience paper interviewed 15 daughters of fathers with OCPD, who described severe mental pressure, and it did not record patients' own accounts [P-9E67EC97E9]. A self-identified OCPD group (n = 76) reported higher intolerance of uncertainty than a community sample, and this mediated the link between traits and reduced quality of life [P-5D0C1BF339]. How people with OCPD themselves understand their standards and rigidity is largely missing from this corpus. ['P-9E67EC97E9', 'P-5D0C1BF339']

### Discipline Perspectives
- **psychiatry**: Psychiatry treats OCPD as a personality disorder with real functional cost and a contested relation to OCD [P-D87672EB76] [P-AA76CED11F]. The 118 surveyed papers include 7 deep-extracted ones, averaging 32.7% biological, 51.1% psychological and 16.2% social content. | Methods: Clinical samples, comorbidity studies and scoping reviews [P-E3FBCE7DC3] [P-039CE46976]. | Blind spots: Clinical samples, often recruited for depression or anxiety, can make OCPD look more ill than it is in the community. The frame rarely asks who benefits from perfectionistic work before it becomes a complaint.
- **neuroscience**: Neuroscience looks for circuit differences in OCPD and compares them with OCD [P-1159251B91]. The 16 surveyed papers include 4 deep-extracted ones, averaging 88.0% biological, 8.5% psychological and 3.5% social content. | Methods: Resting-state and structural MRI with matched controls, and systematic review [P-C50EBA3613] [P-2D7F158C1A]. | Blind spots: Samples are small and cross-sectional, so differences may be cause, consequence or chance. Excluding comorbid patients [P-C50EBA3613] gives cleaner groups that resemble ordinary patients less.
- **genetics**: Genetics asks what is familial in OCPD and finds signs of shared liability with anorexia nervosa [P-A0B99B7C95] and a familial hoarding/indecision factor [P-C8D1F238D4]. The 12 surveyed papers include 4 deep-extracted ones, averaging 77.5% biological, 17.0% psychological and 5.5% social content. | Methods: Family studies, linkage analysis and post-mortem gene expression [P-C8D1F238D4] [P-4F03A6B4AB]. | Blind spots: One of the four papers reports on OCD and says nothing about OCPD in the available text [P-65702D69E6]. Family resemblance can also come from shared upbringing, which these designs do not separate.
- **psychopharmacology**: Psychopharmacology approaches OCPD through compulsivity and serotonergic treatment, often as a modifier of response in OCD [P-30F49DBA29] [P-D147BA54ED]. The 9 surveyed papers include 4 deep-extracted ones, averaging 80.0% biological, 14.5% psychological and 5.5% social content. | Methods: Randomised trials, a treatment-response study and systematic review [P-89D5E326E1]. | Blind spots: Only two randomised trials were found [P-89D5E326E1], and the Cochrane item here is a protocol without results [P-D6AD78AEBB]. The frame can treat a style of living as a symptom target without asking what the person wants to change.
- **clinical_psychology**: Clinical psychology frames OCPD through perfectionism, emotion regulation and coping, which can become targets for therapy [P-E6124C5F00] [P-717ECEAFAC]. The 40 surveyed papers include 4 deep-extracted ones, averaging 7.0% biological, 70.5% psychological and 22.5% social content. | Methods: Secondary trial analysis, longitudinal follow-up and questionnaire surveys [P-E6124C5F00] [P-277F412C35]. | Blind spots: Student surveys measure tendencies, not the disorder [P-BA5FF9B87A]. Placing the problem inside the person can hide demanding families and employers that sustain it.
- **cognitive_psychology**: Cognitive psychology studies inflexibility, planning and beliefs about thinking in people with OCPD [P-8DA1DD199A] [P-BFEE982B3B]. All 3 surveyed papers were deep-extracted, averaging 20.7% biological, 69.3% psychological and 10.0% social content. | Methods: Neuropsychological tests, matched-control questionnaires and a single therapy case [P-8DA1DD199A] [P-D96FCCECBD]. | Blind spots: Laboratory set-shifting may not capture rigidity in relationships or at work. One of the three papers describes a single good-outcome case [P-D96FCCECBD], which cannot show that a therapy works.
- **epidemiology**: Epidemiology treats OCPD as a common condition, with a pooled prevalence of 6.5% (95% CI 4.3-9.1%) [P-A899EA718F]. The 34 surveyed papers include 5 deep-extracted ones, averaging 21.0% biological, 48.0% psychological and 31.0% social content. | Methods: National surveys, multi-site follow-up of clinical cohorts and meta-analysis [P-DADDFD9923] [P-FD73E60C78]. | Blind spots: Structured criteria may count valued conscientiousness as pathology, or miss people who see no problem. Cross-sectional tools may not detect OCPD across a person's life [P-A899EA718F].
- **public_health**: Public health sees a recognition problem, with low mental health literacy for OCPD among 89 rural participants [P-E0E1A635A4], and an occupational one through compulsive overworking [P-E96E2CA369]. The 4 surveyed papers include 3 deep-extracted ones, averaging 10.0% biological, 41.7% psychological and 48.3% social content. | Methods: Literacy surveys and policy-oriented review [P-1581CB7785] [P-E96E2CA369]. | Blind spots: Literacy research assumes that recognising the label leads to better help, although definitive treatment is lacking. No systematic effort has examined the role of OCPD in the consequences of work stress [P-E96E2CA369].
- **history_of_psychiatry**: History traces OCPD through Janet, Freud and Schneider, showing that similar traits have been explained in very different ways [P-2E029FBF7D]. The single surveyed paper was deep-extracted, so its split of 25.0% biological, 55.0% psychological and 20.0% social describes one review. | Methods: Literature review of historical and contemporary concepts [P-2E029FBF7D]. | Blind spots: A lineage of great authors can imply that one stable disorder was always there. It says little about how class, gender or work discipline shaped which traits were called pathological.
- **philosophy_of_psychiatry**: Work classed here asks how OCPD should be carved up: which chapter it belongs in [P-F98FABFE07], and which traits are essential [P-F8ED33A0F1]. The 7 surveyed papers include 5 deep-extracted ones, averaging 22.0% biological, 64.0% psychological and 14.0% social content. | Methods: Conceptual critique of classification, combined with trait measurement [P-F8ED33A0F1] [P-FEFE2C271A]. | Blind spots: Most of these papers refine the category and do not ask whether rigidity is a disorder, a value or a fit problem. No bioethics or critical psychiatry paper was surveyed to press that question.
- **phenomenology**: Phenomenological work describes a 'myth of perfection' that protects the person while driving inhibition and excessive concern with detail [P-265D1B2D8C]. All 3 surveyed papers were deep-extracted, averaging 35.0% biological, 55.0% psychological and 10.0% social content. | Methods: Clinical description and comparison of symptoms with OCD [P-265D1B2D8C] [P-FA7E3BEE4B]. | Blind spots: These are clinicians' descriptions, not first-person reports. One of the three papers is mainly about misophonia, where 26% had comorbid OCPD traits [P-765DCE11B4].
- **lived_experience**: The one study here presents OCPD as it is felt by family members, with severe mental pressure on daughters [P-9E67EC97E9]. The single surveyed paper was deep-extracted, so its split of 5.0% biological, 55.0% psychological and 40.0% social describes one study. | Methods: Interviews with 15 daughters of fathers with OCPD [P-9E67EC97E9]. | Blind spots: Relatives' suffering is real evidence but does not tell us what the condition is like from within. With no patient voice, the corpus risks describing people with OCPD only as a burden on others.

### Theory Comparisons
- **Categorical personality disorder model** [mainstream_consensus]: OCPD is an enduring pattern of perfectionism, rigidity and control that impairs functioning and is distinct from OCD [P-D87672EB76] [P-AA76CED11F]. | Evidence: Persistent functional difficulty [P-277F412C35] and limited overlap with OCD [P-AA76CED11F] support it. Personality disorder diagnoses have nonetheless shown considerable instability [P-277F412C35], and individual criteria differ in how much they change [P-FD73E60C78]. | Mainstream: This remains the working diagnosis in most studies here. Its defenders accept that treatment research is sparse and that no definitive empirically supported treatment exists [P-D87672EB76].
- **Dimensional trait and anankastia models** [active_debate]: OCPD is better described as a trait profile centred on rigid perfectionism, or as ICD-11 anankastia, than as a yes-or-no category [P-FEFE2C271A] [P-039CE46976]. | Evidence: A revised trait profile that added anxiousness and workaholism showed good validity [P-FEFE2C271A], and factor analyses support anankastia [P-039CE46976]. Support for clinical utility is limited [P-039CE46976]. | Mainstream: Critics working in the same tradition say the DSM-5 alternative model omits important features such as excessive deliberation and moral scrupulousness [P-F8ED33A0F1]. The disagreement is over which traits to include as much as over dimensions themselves.
- **Obsessive-compulsive spectrum model** [active_debate]: OCPD resembles OCD closely enough in phenomenology, comorbidity and neurocognition to be considered part of an obsessive-compulsive spectrum [P-FA7E3BEE4B]. | Evidence: Set-shifting and planning deficits overlap with OCD [P-8DA1DD199A]. Neuroimaging suggests important differences [P-1159251B91], and most people with either condition do not have the other [P-AA76CED11F]. | Mainstream: A practice review treats them as two distinct but frequently comorbid conditions that may share mechanisms [P-4FC556CB36]. Data remain insufficient for a comprehensive neurobiological model [P-1159251B91].
- **Perfectionism and uncertainty-intolerance maintenance model** [active_debate]: Perfectionism and intolerance of uncertainty keep the problem going, and coping and flexibility can change in therapy [P-5D0C1BF339] [P-E6124C5F00]. | Evidence: Intolerance of uncertainty mediated reduced quality of life [P-5D0C1BF339], and radically open DBT improved some coping processes in depressed people with OCPD [P-E6124C5F00]. That analysis found no significant difference in depression, and OCPD did not moderate treatment effects [P-E6124C5F00]. | Mainstream: The approach is taken seriously but lacks dedicated trials in this corpus; the metacognitive therapy evidence here is a single case [P-D96FCCECBD].
- **Work-culture and overwork account** [heterodox_minority]: Compulsive overworking links OCPD to work addiction and burnout, so the disorder may partly be sustained by settings that reward it [P-E96E2CA369]. | Evidence: OCPD criteria were met by 40% of 84 women with stress-related exhaustion and were associated with burnout over 7 years [P-34C9132790]. The claim that workplaces sustain the traits is an interpretation; no study here tests it, and the sample was selected. | Mainstream: Some personality research treats workaholism as relevant to the construct [P-F8ED33A0F1] [P-FEFE2C271A], but frames it as a trait of the person more than as a feature of the job.
- **Psychasthenia and the anal character** [historical]: Early accounts explained orderliness and rigidity through Janet's psychasthenia, Freud's anal character and Schneider's anankastia [P-2E029FBF7D]. | Evidence: These concepts are known here through one review [P-2E029FBF7D]. They were clinical and theoretical formulations, and no paper in this corpus tests the developmental claims behind them. | Mainstream: Current classifications keep the description more than the explanation; ICD-11 retains the term anankastia for a domain that overlaps with DSM-5 OCPD traits [P-039CE46976].
