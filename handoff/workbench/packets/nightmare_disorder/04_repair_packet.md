# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`nightmare_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/nightmare_disorder/04_hub_revised.json`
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
      "claim": "Measurement is a relative strength: the Nightmare Disorder Index showed good internal consistency (α = 0.80) and convergent correlations of 0.32-0.45 in 460 nurses [P-ED90D80E69].",
      "cited_paper_id": "P-ED90D80E69",
      "verdict": "overstated",
      "note": "The figures match, but they do not support the conclusion. This is one initial validation in one occupation, with modest convergent correlations and no comparison with a diagnostic interview reported in the digest. It also conflicts with the packet's paediatric review, which found inconsistent definitions and a need for standardised measurement [P-BDECC9B7AB], a point the draft itself makes under epidemiology."
    },
    {
      "module_id": "evidence_quality_replication",
      "claim": "Genetic estimates vary by design: a genome-wide study of 45,255 people estimated heritability at 5% and found no individual risk variants [P-E720654A46], and a larger one reported 7.4% for nightmare frequency [P-2AA655190D].",
      "cited_paper_id": "P-E720654A46",
      "verdict": "partially_supported",
      "note": "Both figures match, but both come from genome-wide studies, so they do not show variation by design, and 5% against 7.4% is a small gap. The contrast that would support the sentence is with the twin estimates of about 44-45% and 36-38% [P-F6D0132FFC], which appear only in another section."
    },
    {
      "module_id": "mainstream_vs_fringe",
      "claim": "Lucid dreaming therapy and the view that nightmares are adaptive are also minority positions, and results for lucid dreaming are scarce and inconsistent [P-DA41D839A3].",
      "cited_paper_id": "P-DA41D839A3",
      "verdict": "overstated",
      "note": "The second half is supported. The first is not: the digest never calls either idea a minority position, and the paper is coded active debate. A treatment with scarce evidence is not the same as a heterodox one, so the label is the draft's own judgement presented as a cited finding."
    },
    {
      "module_id": "controversy_fault_lines",
      "claim": "whether a weekly frequency threshold applies, which one review attributes to DSM-5 but not ICSD-3 [P-68A813E337]",
      "cited_paper_id": "P-68A813E337",
      "verdict": "partially_supported",
      "note": "The attribution is accurate. However, the digest entry itself records that another packet paper, P-D37FC61291, says DSM-5 has no frequency criterion. The draft cites that paper in the same sentence without disclosing the contradiction, so readers may take a disputed reading of DSM-5 as fact."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "Yet in a trial of 96 patients, imagery rescripting and imaginal exposure showed no differential effect against an active control [P-0DCCDF3CBD].",
      "cited_paper_id": "P-0DCCDF3CBD",
      "verdict": "partially_supported",
      "note": "Checked from the overview. The null comparison is accurate, but the draft omits that distress fell in all three groups (d = -1.04, -0.68 and -0.57) and that the authors concluded short treatments are effective. 'Yet' also sets the trial against image rehearsal therapy, which it did not test under that name. Absence of a detected difference in 96 patients is not proof of equivalence."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "higher diagnosis rates in female and Black US service members remain unexplained [P-CCDE97EE25]",
      "cited_paper_id": "P-CCDE97EE25",
      "verdict": "supported",
      "note": "Matches the authors' statement that the reason is not readily apparent. The draft correctly speaks of diagnosis rates, not of true prevalence."
    },
    {
      "module_id": "interdisciplinary_interfaces",
      "claim": "In Finnish survey data linked to 159 suicide deaths, people with occasional nightmares had a 57% higher adjusted suicide risk than those with none [P-4957CAEACB]; this is an association and does not show that nightmares cause suicide.",
      "cited_paper_id": "P-4957CAEACB",
      "verdict": "supported",
      "note": "The number of deaths, the comparison group and the adjusted figure all match, and the causal caution is right. The study asked about nightmares, not nightmare disorder, and its entry rests on a scout summary."
    },
    {
      "module_id": "nosology_heterogeneity",
      "claim": "Among 200 military sleep clinic patients, 45.0% had probable nightmare disorder without disruptive nocturnal behaviours and 6.5% fitted trauma associated sleep disorder, which the authors regard as a distinct, more severe parasomnia [P-E508AA420F].",
      "cited_paper_id": "P-E508AA420F",
      "verdict": "supported",
      "note": "All figures match, and the boundary claim is attributed to the authors. At 6.5% of 200, the proposed category rests on about 13 patients, which would be worth stating."
    }
  ],
  "disciplinary_balance_score": 83,
  "disciplinary_balance_note": "History, anthropology and cognitive models are used in substance, and the single philosophical-approach extraction and the missing sociology, bioethics and critical psychiatry papers are disclosed. Against that, social causes are dismissed in one uncited line about neighbourhood safety and war, and no adult prevalence figure is given although the digest has several.",
  "fringe_fairness_score": 84,
  "fringe_fairness_note": "Threat simulation theory and dream analysis are described charitably, with their thin evidence stated. However, lucid dreaming is grouped with minority positions on no cited basis, and the argument that the early modern 'mare' was sleep paralysis is presented as settled.",
  "tier_consistency_score": 80,
  "tier_consistency_note": "Every discipline count, BPS split and cited figure I checked by script matches the packet. The faults are inferential: measurement is called a strength in one section and inconsistent in another, two similar SNP-based estimates are said to vary by design, and a known conflict over the DSM-5 criteria is not disclosed.",
  "flagged_caveats": [
    "Overstated claim, validity_state_of_research. Replace 'Measurement is a relative strength: the Nightmare Disorder Index showed good internal consistency (α = 0.80) and convergent correlations of 0.32-0.45 in 460 nurses [P-ED90D80E69].' with 'Measurement is developing but uneven: the Nightmare Disorder Index showed good internal consistency (α = 0.80) and modest convergent correlations of 0.32-0.45 in an initial validation with 460 nurses [P-ED90D80E69], while a review of childhood studies found inconsistent definitions and measurement [P-BDECC9B7AB].' Also change the next words 'Mechanism is not, since' to 'Mechanism is less settled, since', and add P-BDECC9B7AB to the citations array.",
    "Overstated claim, mainstream_vs_fringe. Replace 'Lucid dreaming therapy and the view that nightmares are adaptive are also minority positions, and results for lucid dreaming are scarce and inconsistent [P-DA41D839A3].' with 'Lucid dreaming therapy is a debated treatment with scarce and inconsistent results, and the same review sets the view that nightmares are adaptive against evidence of harm to sleep and daytime function [P-DA41D839A3].'",
    "Partially supported claim, evidence_quality_replication. Replace 'Genetic estimates vary by design: a genome-wide study of 45,255 people estimated heritability at 5% and found no individual risk variants [P-E720654A46], and a larger one reported 7.4% for nightmare frequency [P-2AA655190D].' with 'Genetic estimates vary by design: genome-wide studies put heritability at 5% in 45,255 people, with no individual risk variants [P-E720654A46], and at 7.4% for nightmare frequency in a larger sample [P-2AA655190D], against about 36-45% in twins [P-F6D0132FFC].' Add P-F6D0132FFC to the citations array.",
    "Partially supported claim, controversy_fault_lines. Replace 'whether a weekly frequency threshold applies, which one review attributes to DSM-5 but not ICSD-3 [P-68A813E337]' with 'whether a weekly frequency threshold applies, which one review attributes to DSM-5 but not ICSD-3 [P-68A813E337] and another paper says DSM-5 does not contain [P-D37FC61291]'. This relies on the packet's note on P-D37FC61291; the DSM-5 text should be checked before publication.",
    "Partially supported claim, overview. Replace 'Yet in a trial of 96 patients, imagery rescripting and imaginal exposure showed no differential effect against an active control [P-0DCCDF3CBD].' with 'In a trial of 96 patients with idiopathic nightmare disorder, distress fell with imagery rescripting, imaginal exposure and an active control alike, with no detected difference between them [P-0DCCDF3CBD].'",
    "Unsupported framing, overview. 'Treatment evidence also divides along disciplinary lines.' has no citation, and the examples that follow show mixed results within treatments, not a split between disciplines. Replace 'Treatment evidence also divides along disciplinary lines.' with 'Treatment evidence is mixed.'",
    "Argument presented as fact, overview. Replace 'The early modern 'nightmare' can be recognised as sleep paralysis, so old accounts do not map onto the present diagnosis [P-B611254D84].' with 'One historian argues that early modern reports of the 'nightmare' can be recognised as sleep paralysis, so the older term does not map onto the present diagnosis [P-B611254D84].' Apply the same attribution in historical_trajectory and in the theory comparison on supernatural accounts.",
    "Possible underpowered null: no loci were found for nightmare disorder [P-2AA655190D], but the packet gives no sample size for that analysis. The draft should not use the result as evidence of weak biology without saying so. The heartbeat replication also used modest datasets (N = 39 and N = 41) [P-287EA722A8].",
    "Adult prevalence is missing. The digest gives approximately 4% of adults [P-686887C990], 2–8% of the general population with idiopathic nightmares [P-DA41D839A3] and 7.4% probable disorder in nurses [P-ED90D80E69]; the draft reports only paediatric and military figures.",
    "Treatment omissions: the tamsulosin pilot [P-3529D2547A], the doxazosin case [P-01597D2F93] and targeted memory reactivation added to imagery rehearsal in 36 patients [P-C13BDFED40] are extracted but never mentioned. The meta-analysis authors' warning that EMDR studies were few [P-C977848DEA] is also dropped.",
    "The clinical psychology blind spot 'Neighbourhood safety, war and displacement appear mainly as background.' has no citation, and nothing in the digest mentions neighbourhood safety. Remove it or mark it as the author's own observation."
  ],
  "limitations": [
    "15 of the 44 extracted papers rest on scout-written summaries, so their quotes are not the authors' words; this covers most of the genetic, cognitive, historical, anthropological and lived-experience evidence.",
    "Only 8 of the 44 extracted papers were read in full text, and P-FD2A81257D is citation-level only.",
    "86.0% of papers with known geography are from WEIRD institutions, and much of the prevalence and screening evidence comes from the US military.",
    "Several prazosin papers study PTSD-associated nightmares, not nightmare disorder.",
    "The analytics give a year_max of 2027, later than the date of this audit, which looks like a metadata error.",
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
  "overview_md": "Nightmare Disorder is a sleep diagnosis that spends much of its life inside other conditions. This review surveyed 140 papers and deep-extracted 44. The corpus-derived Validity Index is 77.4 and the corpus-derived Controversy Index is 89.5; both describe this literature and are not measures of biological truth. Clinical relevance is well supported: across 34 studies of clinical populations, psychiatric groups were significantly more affected by nightmares and bad dreams than the general population [P-1480722E1F]. The boundaries are less settled. Researchers still debate whether a sleeper must wake for a dream to count as a nightmare [P-D37FC61291], and current criteria do not separate idiopathic from trauma-related nightmares, although some clinicians regard them as distinct [P-5BFE3D9073].\n\nThe leading account holds that chronic nightmares develop when elevated hyperarousal interacts with impaired fear extinction [P-D37FC61291]. Biological confirmation is weak. A raised heartbeat-evoked potential in REM sleep was proposed as a biomarker [P-C9767FCEC0], but two larger datasets did not reproduce it [P-287EA722A8]. In a genome-wide study of up to 207,243 people, 17 risk loci were found for nightmare frequency and none for the disorder itself [P-2AA655190D].\n\nAcross the 44 deep-extracted papers, framing averages 41.0% biological, 41.7% psychological and 17.3% social. The 20 biological-approach papers average 63.9% biological, and the 11 psychological-approach papers average 67.5% psychological. Interdisciplinary Cohesion is 68.7, but cohesion between the four broad approaches is lower at 46.4. Philosophical coverage is thin, with one paper deep-extracted from that approach.\n\nTreatment evidence also divides along disciplinary lines. Image rehearsal therapy is the only therapy given a 'recommended' position by the American Academy of Sleep Medicine for both PTSD-associated nightmares and nightmare disorder [P-686887C990]. Yet in a trial of 96 patients, imagery rescripting and imaginal exposure showed no differential effect against an active control [P-0DCCDF3CBD]. Prazosin did no better than placebo in more than 300 combat veterans with PTSD, contrary to earlier smaller trials [P-C58C0D8FFC].\n\nCulture and history complicate the picture further. Among Cambodian refugees, nightmares are placed within a local trauma ontology that helps to generate PTSD [P-AFC3414AB6]. The early modern 'nightmare' can be recognised as sleep paralysis, so old accounts do not map onto the present diagnosis [P-B611254D84]. Of the 107 papers with known geography, 86.0% come from WEIRD institutions. Minority approaches such as dream analysis rest on very little: here, a single case [P-E5C4DFF62A].",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "The corpus-derived Validity Index is 77.4. Measurement is a relative strength: the Nightmare Disorder Index showed good internal consistency (α = 0.80) and convergent correlations of 0.32-0.45 in 460 nurses [P-ED90D80E69]. Mechanism is not, since a 2019 study described the pathophysiology as largely unknown [P-C9767FCEC0] and its proposed cardiac biomarker failed to replicate in two larger datasets [P-287EA722A8].",
      "citations": [
        "P-ED90D80E69",
        "P-C9767FCEC0",
        "P-287EA722A8"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "The corpus-derived Controversy Index is 89.5. One dispute is definitional: whether waking is needed for a dream to count as a nightmare [P-D37FC61291], and whether a weekly frequency threshold applies, which one review attributes to DSM-5 but not ICSD-3 [P-68A813E337]. Another is biological, with recent polysomnography read as evidence against a phenotype confined to REM sleep [P-455B84FECC].",
      "citations": [
        "P-D37FC61291",
        "P-68A813E337",
        "P-455B84FECC"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "The 44 deep-extracted papers average 41.0% biological, 41.7% psychological and 17.3% social framing, which describes the literature selected, not the causes of nightmares. A consensus paper combines hyperarousal with impaired fear extinction [P-D37FC61291], while a cognitive model stresses daily emotional pressure and a disposition to react strongly [P-13C5A0F99B]. In twins, genetic effects explained about 44-45% of variance in childhood nightmares and 36-38% in adulthood [P-F6D0132FFC].",
      "citations": [
        "P-D37FC61291",
        "P-13C5A0F99B",
        "P-F6D0132FFC"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "Older texts describe something different from the modern diagnosis. Medieval writers read the experience through Church doctrine, classical dream theory and popular belief [P-8B9C22197B], and early modern reports of the 'mare' can be recognised as sleep paralysis [P-B611254D84]. In 1753 John Bond rejected superstition and blamed disturbed circulation when sleeping on the back [P-48DBD93144]. Only 2 deep-extracted papers predate 2000, so no trend in framing can be inferred.",
      "citations": [
        "P-8B9C22197B",
        "P-B611254D84",
        "P-48DBD93144"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "Interdisciplinary Cohesion is 68.7, but cohesion between the four broad approaches is 46.4. Nightmares correlated genetically with anxiety, depression, PTSD and neuroticism [P-E720654A46]. In Finnish survey data linked to 159 suicide deaths, people with occasional nightmares had a 57% higher adjusted suicide risk than those with none [P-4957CAEACB]; this is an association and does not show that nightmares cause suicide.",
      "citations": [
        "P-E720654A46",
        "P-4957CAEACB"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 17 were coded mainstream consensus, 24 active debate, 2 historical and 1 heterodox minority; none was coded fringe. The heterodox paper describes dream analysis in one woman and cannot establish effectiveness [P-E5C4DFF62A]. Lucid dreaming therapy and the view that nightmares are adaptive are also minority positions, and results for lucid dreaming are scarce and inconsistent [P-DA41D839A3].",
      "citations": [
        "P-E5C4DFF62A",
        "P-DA41D839A3"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "The main unresolved split is between idiopathic and trauma-related nightmares, which ICSD-3-TR and DSM-5-TR criteria do not separate [P-5BFE3D9073]. Posttraumatic nightmares have been linked to more severe arousal and more awakenings [P-D37FC61291]. Among 200 military sleep clinic patients, 45.0% had probable nightmare disorder without disruptive nocturnal behaviours and 6.5% fitted trauma associated sleep disorder, which the authors regard as a distinct, more severe parasomnia [P-E508AA420F].",
      "citations": [
        "P-5BFE3D9073",
        "P-D37FC61291",
        "P-E508AA420F"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "Only 8 of the 44 deep-extracted papers were read in full text; 18 report a usable sample size (median 148). Imaging samples are small, with the self-described first neuroimaging study comparing 15 patients with 15 healthy volunteers [P-41CED7D176]. Genetic estimates vary by design: a genome-wide study of 45,255 people estimated heritability at 5% and found no individual risk variants [P-E720654A46], and a larger one reported 7.4% for nightmare frequency [P-2AA655190D].",
      "citations": [
        "P-41CED7D176",
        "P-E720654A46",
        "P-2AA655190D"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "Image rehearsal therapy holds the only 'recommended' position in the 2018 sleep medicine guidance, where prazosin 'may be used' [P-686887C990]; the 2010 guide had recommended prazosin at Level A for PTSD-associated nightmares [P-ABC998863C]. A meta-analysis of 15 studies found that CBT, IRT and EMDR all reduced nightmares and favoured CBT over IRT for frequency (g=0.73, 95% CI [0.58, 0.88]) [P-C977848DEA]. Specific advantages are not assured, since one trial of 96 patients detected no difference between two imagery-based treatments and an active control [P-0DCCDF3CBD].",
      "citations": [
        "P-686887C990",
        "P-ABC998863C",
        "P-C977848DEA",
        "P-0DCCDF3CBD"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "Of the 107 papers with known geography, 86.0% are from WEIRD institutions. Across sixty-nine studies from 23 countries, prevalence of the disorder was approximately 3% to 6% in pediatric developmental samples and 10%-12% in psychiatric samples [P-BDECC9B7AB]. Frequent nightmares were associated with female sex and low family income in Hong Kong [P-3C23DABE23], and higher diagnosis rates in female and Black US service members remain unexplained [P-CCDE97EE25].",
      "citations": [
        "P-BDECC9B7AB",
        "P-3C23DABE23",
        "P-CCDE97EE25"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "First-person evidence is sparse. Cambodian refugees at a psychiatric clinic experienced marked distress on waking, interpreted within a local trauma ontology [P-AFC3414AB6], while one hermeneutic case explores a 34-year-old woman's experience of nightmares and dream analysis [P-E5C4DFF62A]. Reports also depend on who is asked, since children's own accounts were generally higher than their parents' [P-BDECC9B7AB].",
      "citations": [
        "P-AFC3414AB6",
        "P-E5C4DFF62A",
        "P-BDECC9B7AB"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry treats nightmares as clinically important both in isolation and within other disorders. Among 498 patients with diverse diagnoses, those with nightmare disorder scored higher on psychopathology and personality pathology, although the psychopathology effect was small [P-0DE7A8F796]. (55 surveyed; 6 deep-extracted: 34.2% bio, 55.8% psycho, 10.0% social.)",
      "primary_methods": "Diagnostic criteria, inpatient and outpatient surveys, systematic reviews and position papers.",
      "blind_spots": "Treating nightmares as a marker of another disorder can leave them unassessed in their own right. Weekly nightmares were also common in inpatients without PTSD (40.32%), which a trauma-centred view may miss [P-72AB1EDDA9].",
      "key_citations": [
        "P-0DE7A8F796",
        "P-72AB1EDDA9"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience looks for altered brain and body signals during sleep and rest. Findings include higher regional homogeneity in anterior cingulate and inferior parietal clusters [P-41CED7D176] and lower slow-oscillation-spindle coupling in NREM sleep [P-455B84FECC]. (18 surveyed; 5 deep-extracted: 76.0% bio, 20.8% psycho, 3.2% social.)",
      "primary_methods": "Polysomnography, resting-state fMRI and heartbeat-evoked potentials in case-control samples.",
      "blind_spots": "Small group comparisons cannot show whether a signal causes nightmares or follows from them. The meaning of a dream does not register, and one proposed biomarker has already failed to replicate [P-287EA722A8].",
      "key_citations": [
        "P-41CED7D176",
        "P-455B84FECC",
        "P-287EA722A8"
      ]
    },
    {
      "discipline": "genetics",
      "framing": "Genetics treats nightmare frequency as a heritable trait that overlaps with psychiatric risk [P-2AA655190D]. A Finnish twin cohort found genetic effects at both childhood and adult ages [P-F6D0132FFC]. (3 surveyed; 3 deep-extracted: 77.7% bio, 16.3% psycho, 6.0% social.)",
      "primary_methods": "Twin modelling, genome-wide association and Mendelian randomization.",
      "blind_spots": "Questionnaire frequency is not the same as the disorder, and no loci were found for the diagnosis. The African-ancestry frequency sample was only 1,136, so findings may not transfer across populations [P-2AA655190D].",
      "key_citations": [
        "P-2AA655190D",
        "P-F6D0132FFC"
      ]
    },
    {
      "discipline": "psychopharmacology",
      "framing": "Psychopharmacology focuses on drugs acting on the noradrenergic system, above all prazosin for PTSD-associated nightmares [P-FC85303806]. Later trial evidence has weakened the case [P-C58C0D8FFC]. (9 surveyed; 6 deep-extracted: 76.7% bio, 18.3% psycho, 5.0% social.)",
      "primary_methods": "Placebo-controlled trials, meta-analysis, pilot cross-over studies and case reports.",
      "blind_spots": "Evidence from veterans with PTSD is easily carried over to idiopathic nightmares it did not test. A large placebo response, particularly for nightmares, complicates interpretation [P-9B701ACF97].",
      "key_citations": [
        "P-FC85303806",
        "P-C58C0D8FFC",
        "P-9B701ACF97"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology sees nightmares as learned and maintained patterns that brief treatment can change. In youth, one model places nightmare self-efficacy at the centre of maintenance [P-DD4B138C15]. (21 surveyed; 7 deep-extracted: 16.1% bio, 72.4% psycho, 11.5% social.)",
      "primary_methods": "Randomised trials of imagery-based therapy, meta-analysis, questionnaire validation and case studies.",
      "blind_spots": "Similar gains across different treatments leave the active ingredient unknown [P-0DCCDF3CBD]. Neighbourhood safety, war and displacement appear mainly as background.",
      "key_citations": [
        "P-DD4B138C15",
        "P-0DCCDF3CBD"
      ]
    },
    {
      "discipline": "cognitive_psychology",
      "framing": "Cognitive psychology describes a continuum from ordinary bad dreams to post-traumatic nightmares, driven by affect load and affect distress [P-13C5A0F99B]. Later work extends this to explain why nightmares become repetitive [P-B83187EBD5]. (4 surveyed; 4 deep-extracted: 32.5% bio, 58.8% psycho, 8.7% social.)",
      "primary_methods": "Theoretical modelling and neuropsychological tasks.",
      "blind_spots": "Laboratory tasks give inconsistent signals: slowing did not depend on emotional content, and a Color-word Stroop test showed no significant slowing [P-CA97F480BB]. Cultural meaning has little place in the models.",
      "key_citations": [
        "P-13C5A0F99B",
        "P-B83187EBD5",
        "P-CA97F480BB"
      ]
    },
    {
      "discipline": "developmental_psychology",
      "framing": "Developmental research treats childhood nightmares as a possible early risk indicator. In a UK birth cohort, nightmares at age 12 were associated with psychotic experiences at 18 after adjustment (OR 2.14, 95% CI 1.59-2.87) [P-7364846548]. (2 surveyed; 0 deep-extracted, so no framing split is available.)",
      "primary_methods": "Birth cohort follow-up with repeated assessment.",
      "blind_spots": "Association over time does not establish cause, and a risk framing may alarm families whose children have common, passing nightmares. Both catalogue papers draw on the same cohort [P-9B7277F45D].",
      "key_citations": [
        "P-7364846548",
        "P-9B7277F45D"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology counts nightmares and maps their correlates, finding pediatric prevalence peaks between ages 10 and 14 [P-BDECC9B7AB]. Diagnosed incidence in US service members ranged from 11.3 per 10,000 in 2016 to 6.9 in 2018 [P-CCDE97EE25]. (14 surveyed; 4 deep-extracted: 27.5% bio, 40.0% psycho, 32.5% social.)",
      "primary_methods": "Community surveys, health records and systematic review.",
      "blind_spots": "Records count who is diagnosed, not who is affected. Inconsistent definitions of a nightmare limit comparison between studies [P-BDECC9B7AB].",
      "key_citations": [
        "P-BDECC9B7AB",
        "P-CCDE97EE25"
      ]
    },
    {
      "discipline": "public_health",
      "framing": "Public health frames nightmare disorder as under-recognised and correctable through screening. One military sleep center raised its diagnosis rate from 0.60% to 9.12% over three improvement cycles [P-5BFE3D9073]. (4 surveyed; 4 deep-extracted: 22.5% bio, 40.0% psycho, 37.5% social.)",
      "primary_methods": "Quality improvement projects, screening tools and registry linkage.",
      "blind_spots": "A higher diagnosis rate is not evidence of better outcomes. Screening in primary care still left a gap between positive screens and referrals [P-3422D9B5AC], and the projects are military.",
      "key_citations": [
        "P-5BFE3D9073",
        "P-3422D9B5AC"
      ]
    },
    {
      "discipline": "anthropology",
      "framing": "Anthropology studies what a nightmare means to the person and the community. Cambodian refugees' nightmares are described as part of a local trauma ontology that helps to generate PTSD [P-AFC3414AB6]. (3 surveyed; 2 deep-extracted: 15.0% bio, 27.5% psycho, 57.5% social.)",
      "primary_methods": "Qualitative study of specific communities.",
      "blind_spots": "Close study of one community does not yield general rates. The other paper, on Hmong nocturnal deaths, was available only as a citation, so its findings are not reported here [P-FD2A81257D].",
      "key_citations": [
        "P-AFC3414AB6",
        "P-FD2A81257D"
      ]
    },
    {
      "discipline": "history_of_psychiatry",
      "framing": "History shows that 'nightmare' once named an experience close to sleep paralysis, explained by demons, doctrine or dream theory [P-8B9C22197B]. It could even serve to confirm a witch's guilt [P-B611254D84]. (3 surveyed; 2 deep-extracted: 25.0% bio, 20.0% psycho, 55.0% social.)",
      "primary_methods": "Analysis of medieval and early modern texts.",
      "blind_spots": "Because the older concept differs from the DSM one, continuity is easily overstated. The history of the modern diagnosis itself is not covered by the extracted papers.",
      "key_citations": [
        "P-8B9C22197B",
        "P-B611254D84"
      ]
    },
    {
      "discipline": "lived_experience",
      "framing": "The one deep-extracted paper in this area explores a woman's experience of nightmares and of eight sessions of dream analysis [P-E5C4DFF62A]. It treats dream content as meaningful, not only as a symptom to be reduced. (1 surveyed; 1 deep-extracted: 5.0% bio, 80.0% psycho, 15.0% social.)",
      "primary_methods": "Hermeneutic single-case design.",
      "blind_spots": "One case cannot represent sufferers in general. It is also the only deep-extracted paper from the philosophical and critical approach; philosophy and phenomenology papers were surveyed but not extracted, and no bioethics, law, critical psychiatry or sociology paper was found.",
      "key_citations": [
        "P-E5C4DFF62A"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Hyperarousal and impaired fear extinction model",
      "tier": "mainstream_consensus",
      "core_claim": "Chronic nightmares develop through the interaction of elevated hyperarousal and impaired fear extinction [P-D37FC61291].",
      "evidence_status": "Endorsed in a consensus paper and in a later clinical review that also implicates emotion-regulation brain areas [P-68A813E337]. Direct physiological support is limited, and one candidate marker of REM arousal did not replicate [P-287EA722A8].",
      "mainstream_response": "This is the prevailing explanation in recent sleep medicine reviews.",
      "citations": [
        "P-D37FC61291",
        "P-68A813E337",
        "P-287EA722A8"
      ]
    },
    {
      "theory_name": "Affect load and affect distress model",
      "tier": "active_debate",
      "core_claim": "Normal dreaming serves fear extinction, and nightmares reflect failures in emotion regulation driven by daily emotional pressure and a reactive disposition [P-7E0376C666].",
      "evidence_status": "A theoretical synthesis spanning bad dreams to post-traumatic nightmares [P-13C5A0F99B]. The catalogue describes it through reviews and an extension on recurrence [P-B83187EBD5], not through direct tests.",
      "mainstream_response": "It is broadly compatible with the consensus view, which also includes impaired fear extinction [P-D37FC61291].",
      "citations": [
        "P-7E0376C666",
        "P-13C5A0F99B",
        "P-B83187EBD5",
        "P-D37FC61291"
      ]
    },
    {
      "theory_name": "REM parasomnia versus wider sleep disturbance",
      "tier": "active_debate",
      "core_claim": "Nightmares are traditionally seen as essentially a REM pathology [P-C9767FCEC0]; a competing view holds that NREM sleep is altered too [P-455B84FECC].",
      "evidence_status": "The NREM evidence comes from a retrospective study of 26 adults with the disorder and 32 controls, and its authors ask for prospective confirmation [P-455B84FECC]. The heartbeat evidence offered for the REM view was not replicated [P-287EA722A8].",
      "mainstream_response": "Clinical reviews continue to classify nightmare disorder as a REM parasomnia [P-68A813E337].",
      "citations": [
        "P-C9767FCEC0",
        "P-455B84FECC",
        "P-287EA722A8",
        "P-68A813E337"
      ]
    },
    {
      "theory_name": "Trauma associated sleep disorder as a separate entity",
      "tier": "active_debate",
      "core_claim": "Trauma-related nightmares with disruptive nocturnal behaviours form a distinct and more severe parasomnia than nightmare disorder [P-E508AA420F].",
      "evidence_status": "Based on an exploratory study of 200 military sleep clinic patients in which 6.5% fitted the proposed category; its authors call for prospective studies [P-E508AA420F].",
      "mainstream_response": "Current ICSD-3-TR and DSM-5-TR criteria for nightmare disorder do not separate trauma-related from idiopathic nightmares [P-5BFE3D9073].",
      "citations": [
        "P-E508AA420F",
        "P-5BFE3D9073"
      ]
    },
    {
      "theory_name": "Threat simulation theory",
      "tier": "heterodox_minority",
      "core_claim": "Nightmares serve adaptation to stressful events in life and so may be useful, not only pathological [P-DA41D839A3].",
      "evidence_status": "Presented in this catalogue as a theory within one review, which sets it against observed harms to sleep and daytime function [P-DA41D839A3]. No paper here tests it directly.",
      "mainstream_response": "Clinical authors stress harm and argue that nightmares should be treated in their own right [P-B8BF6CED15]; occasional nightmares are nonetheless accepted as common and typically benign [P-DD4B138C15].",
      "citations": [
        "P-DA41D839A3",
        "P-B8BF6CED15",
        "P-DD4B138C15"
      ]
    },
    {
      "theory_name": "Supernatural and circulatory accounts of the 'nightmare'",
      "tier": "historical",
      "core_claim": "The experience was once attributed to supernatural attack or, in Bond's 1753 essay, to disturbed blood circulation when sleeping on the back [P-48DBD93144].",
      "evidence_status": "These accounts are of historical interest only. The experience they describe can often be recognised as sleep paralysis [P-B611254D84].",
      "mainstream_response": "Modern classification treats recurrent isolated sleep paralysis and nightmare disorder as separate REM parasomnias [P-68A813E337].",
      "citations": [
        "P-48DBD93144",
        "P-B611254D84",
        "P-68A813E337"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Nightmare Disorder (`nightmare_disorder`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 140 | Deep Extracted: 44 | Research Depth: 87.3/100 (Comprehensive)
- Mechanical Gate: citations 172/172 (100.0%), verbatim quotes 69/69 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 140, "extracted_papers": 44, "extracted_full_text_count": 8, "full_text_count": 19, "abstract_only_count": 113, "metadata_only_count": 8, "full_text_pct": 13.6, "total_citations": 3886, "median_citations": 5.5, "median_sample_size": 148, "empirical_with_sample_n": 18, "year_min": 1753, "year_max": 2027, "unclassified_reference_edges": 330, "bps_framing_divergence": 66.5, "extracted_evidence_pyramid": {"genetics_gwas": 2, "historical": 2, "epidemiological_cohort": 8, "qualitative": 3, "review_or_commentary": 13, "philosophical_conceptual": 2, "meta_analysis": 2, "rct": 4, "neuroimaging": 4, "clinical_guideline": 2, "systematic_review": 2}}, "approach_counts_surveyed": {"biological": 85, "psychological": 27, "social": 24, "philosophical": 4}, "discipline_counts_surveyed": {"psychiatry": 55, "neuroscience": 18, "genetics": 3, "psychopharmacology": 9, "clinical_psychology": 21, "cognitive_psychology": 4, "developmental_psychology": 2, "epidemiology": 14, "public_health": 4, "sociology": 0, "anthropology": 3, "history_of_psychiatry": 3, "philosophy_of_psychiatry": 2, "phenomenology": 1, "bioethics_law": 0, "critical_psychiatry": 0, "lived_experience": 1}, "cross_discipline_cohesion_score": 68.7, "cross_discipline_resolved_links": 265, "approach_cohesion_score": 46.4, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.255, "neuroscience": 0.492, "genetics": 0.667, "psychopharmacology": 0.077, "clinical_psychology": 0.357, "cognitive_psychology": 0.375, "epidemiology": 0.062, "public_health": 0.0, "anthropology": 0.091, "history_of_psychiatry": 0.1}, "strongest_citation_bridges": [{"source_discipline": "clinical_psychology", "target_discipline": "cognitive_psychology", "citation_share": 0.357, "count": 20}, {"source_discipline": "psychiatry", "target_discipline": "clinical_psychology", "citation_share": 0.236, "count": 13}, {"source_discipline": "psychiatry", "target_discipline": "cognitive_psychology", "citation_share": 0.164, "count": 9}, {"source_discipline": "neuroscience", "target_discipline": "psychiatry", "citation_share": 0.153, "count": 9}, {"source_discipline": "epidemiology", "target_discipline": "clinical_psychology", "citation_share": 0.5, "count": 8}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 140 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"biological": 20, "social": 12, "philosophical": 1, "psychological": 11}, "bps_n_by_discipline": {"genetics": 3, "history_of_psychiatry": 2, "anthropology": 2, "lived_experience": 1, "cognitive_psychology": 4, "public_health": 4, "epidemiology": 4, "psychopharmacology": 6, "neuroscience": 5, "clinical_psychology": 7, "psychiatry": 6}, "bps_n_by_era": {"2015–Present": 31, "2000–2014": 11, "Pre-2000": 2}, "bps_overall": {"bio": 0.41, "psycho": 0.417, "social": 0.173}, "bps_by_approach": {"biological": {"bio": 0.639, "psycho": 0.299, "social": 0.062}, "psychological": {"bio": 0.221, "psycho": 0.675, "social": 0.104}, "social": {"bio": 0.233, "psycho": 0.346, "social": 0.421}, "philosophical": {"bio": 0.05, "psycho": 0.8, "social": 0.15}}, "bps_by_discipline": {"genetics": {"bio": 0.777, "psycho": 0.163, "social": 0.06}, "history_of_psychiatry": {"bio": 0.25, "psycho": 0.2, "social": 0.55}, "anthropology": {"bio": 0.15, "psycho": 0.275, "social": 0.575}, "lived_experience": {"bio": 0.05, "psycho": 0.8, "social": 0.15}, "cognitive_psychology": {"bio": 0.325, "psycho": 0.588, "social": 0.087}, "public_health": {"bio": 0.225, "psycho": 0.4, "social": 0.375}, "epidemiology": {"bio": 0.275, "psycho": 0.4, "social": 0.325}, "psychopharmacology": {"bio": 0.767, "psycho": 0.183, "social": 0.05}, "neuroscience": {"bio": 0.76, "psycho": 0.208, "social": 0.032}, "clinical_psychology": {"bio": 0.161, "psycho": 0.724, "social": 0.115}, "psychiatry": {"bio": 0.342, "psycho": 0.558, "social": 0.1}}, "bps_by_era": {"Pre-2000": {"bio": 0.425, "psycho": 0.225, "social": 0.35}, "2000–2014": {"bio": 0.314, "psycho": 0.468, "social": 0.218}, "2015–Present": {"bio": 0.444, "psycho": 0.411, "social": 0.145}}, "evidence_pyramid": {"systematic_review": 4, "clinical_guideline": 2, "qualitative": 7, "review_or_commentary": 82, "epidemiological_cohort": 14, "neuroimaging": 5, "rct": 12, "meta_analysis": 3, "genetics_gwas": 2, "philosophical_conceptual": 4, "historical": 5}, "weird_analysis": {"weird_pct": 86.0, "non_weird_pct": 14.0, "unknown_geo_count": 33, "known_geo_count": 107, "by_region": {"Western & Northern Europe": 47, "North America": 33, "Southern & Eastern Europe": 7, "East & Southeast Asia": 7, "Middle East & North Africa": 7, "Oceania": 3, "Latin America": 2, "South Asia": 1}, "top_countries": [{"country": "US", "count": 30}, {"country": "DE", "count": 17}, {"country": "GB", "count": 9}, {"country": "FR", "count": 8}, {"country": "CN", "count": 6}, {"country": "IT", "count": 5}, {"country": "TR", "count": 4}, {"country": "AT", "count": 3}, {"country": "AU", "count": 3}, {"country": "CH", "count": 3}]}, "epistemic_distribution": {"mainstream_consensus": 17, "historical": 2, "active_debate": 24, "heterodox_minority": 1}, "validity_index": 77.4, "controversy_index": 89.5, "literature_comorbidity_updates": [{"target_id": "post_traumatic_stress_disorder", "target_name": "Post-Traumatic Stress Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.85, "supporting_paper_count": 6, "supporting_paper_ids": ["P-E720654A46", "P-AFC3414AB6", "P-2AA655190D", "P-DA41D839A3", "P-68A813E337", "P-72AB1EDDA9"], "description": "Genetic correlation, not a co-occurrence rate."}, {"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": null, "co_occurrence_pct": 40.0, "likelihood_score": 0.59, "supporting_paper_count": 3, "supporting_paper_ids": ["P-E720654A46", "P-2AA655190D", "P-E508AA420F"], "description": "Genetic correlation, not a co-occurrence rate."}, {"target_id": "insomnia_disorder", "target_name": "Insomnia Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.64, "supporting_paper_count": 2, "supporting_paper_ids": ["P-3C23DABE23", "P-68A813E337"], "description": "Associated with frequent nightmares; no figure given."}]}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-686887C990] (2018) Position Paper for the Treatment of Nightmare Disorder in Adults: An American Academy of Sleep Medicine Position Paper | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.45/0.50/0.05) | findings: Image rehearsal therapy is the only therapy given a 'recommended' position for both PTSD-associated nightmares and nightmare disorder.; Prazosin is listed as 'may be used' for both; clonazepam and venlafaxine are not recommended for nightmare disorder.; 'May be used' means the evidence or expert consensus is less clear; positions rest on qualitative assessment and clinical judgement. | quotes: "The following therapy is recommended for the treatment of PTSD-associated nightmares and nightmare disorder: image rehearsal therapy." (Sole recommended treatment.) | "Nightmare disorder affects approximately 4% of adults, occurring in isolation or as part of other disorders such as posttraumatic stress disorder (PTSD)" (Prevalence and context.)
- [P-D37FC61291] (2019) Aetiology and treatment of nightmare disorder: State of the art and future perspectives | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.30/0.55/0.15) | findings: Consensus paper holding that chronic nightmares develop through the interaction of elevated hyperarousal and impaired fear extinction, facilitated by trait affect distress.; Reports ongoing debate over whether awakening is required; DSM-5, unlike DSM-IV, does not make waking up a necessary criterion.; Distinguishes posttraumatic nightmares, linked to more severe arousal and more awakenings, from idiopathic nightmares. | quotes: "Chronic nightmares develop through the interaction of elevated hyperarousal and impaired fear extinction." (Consensus aetiological model.) | "There is an ongoing debate about whether the dreamer needs to awaken from a dysphoric dream for the dream to be considered a nightmare" (Definitional dispute.)
- [P-ED90D80E69] (2021) The Nightmare Disorder Index: development and initial validation in a sample of nurses | disc=clinical_psychology | tier=mainstream_consensus | n=460 | bps=(0.10/0.60/0.30) | findings: The Nightmare Disorder Index showed good internal consistency (α = 0.80) and convergent correlations of 0.32-0.45 in 460 nurses.; 7.4% of nurses met full criteria for probable nightmare disorder and 43.9% partial or subthreshold criteria.; Nurses with probable nightmare disorder had poorer psychosocial functioning than those with subthreshold symptoms. | quotes: "48.7% of nurses reported no nightmares in the past month, 43.9% met partial/subthreshold criteria and 7.4% met full criteria for probable nightmare disorder" (Distribution of severity.) | "NDI is an efficient and valid self-report assessment of nightmare disorder." (Authors' validity claim.)
- [P-ABC998863C] (2010) Best practice guide for the treatment of nightmare disorder in adults | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.50/0.45/0.05) | findings: Recommends prazosin for PTSD-associated nightmares and Image Rehearsal Therapy for nightmare disorder, both Level A.; Many other drugs may be considered for PTSD-associated nightmares, but the data are described as low grade and sparse.; Venlafaxine is not suggested for PTSD-associated nightmares; nefazodone is not recommended as first line because of hepatotoxicity. | quotes: "Image Rehearsal Therapy (IRT) is recommended for treatment of nightmare disorder. Level A." (Top-graded psychological treatment.) | "Prazosin is recommended for treatment of Posttraumatic Stress Disorder (PTSD)-associated nightmares. Level A." (2010 position on prazosin.)
- [P-68A813E337] (2021) Nightmare Disorder and Isolated Sleep Paralysis | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.60/0.30/0.10) | findings: Classifies nightmare disorder and recurrent isolated sleep paralysis as separate REM parasomnias.; Hyperarousal, impaired fear extinction and brain areas for emotion regulation are implicated in nightmare generation.; States that DSM-5, unlike ICSD-3, requires nightmares at least once a week.; Describes nonmedication treatment, in particular imagery rehearsal therapy, as especially effective. | quotes: "Hyperarousal and impaired fear extinction are involved in nightmare generation, as well as brain areas involved in emotion regulation." (Mechanism summary.) | "also stipulates that a frequency criterion be met: nightmares should occur at least once a week for a positive diagnosis to be made" (This paper's reading of DSM-5; packet paper P-D37FC61291 says DSM-5 has no frequency crite)
- [P-C9767FCEC0] (2019) Increased heartbeat-evoked potential during REM sleep in nightmare disorder | disc=neuroscience | tier=active_debate | n=N/A | bps=(0.85/0.12/0.03) | findings: Heartbeat-evoked potential amplitude was higher in nightmare patients than controls over a frontal cluster only during REM sleep, with no group difference in cardiac control measures.; The authors interpret this as increased emotional arousal in REM sleep and propose HEP as a biomarker.; States that the pathophysiology of nightmare disorder remains largely unknown. | quotes: "These findings corroborate the notion that nightmares are essentially a REM pathology" (REM-centred interpretation.) | "The pathophysiology of nightmare disorder remains largely unknown." (State of knowledge.)
- [P-287EA722A8] (2022) The heartbeat evoked potential is a questionable biomarker in nightmare disorder: A replication study | disc=neuroscience | tier=active_debate | n=80 | bps=(0.85/0.12/0.03) | findings: Two larger polysomnographic databases (N = 39 and N = 41) showed no significant group difference in heartbeat-evoked potential, failing to replicate a study of 11 nightmare sufferers and 11 controls.; No association was found between depression scores and HEP amplitude.; The authors call reading HEP as a marker of impaired arousal and emotional processing in REM sleep premature. | quotes: "In contrast to the original findings, we did not observe significant differences in HEP across the two groups in either of the two databases." (Failed replication.) | "Our data cast doubts on the utility of HEP as a biomarker in the diagnostic and treatment procedures of nightmare disorder" (Biomarker scepticism.)
- [P-1480722E1F] (2024) Bad dream, nightmares and psychopathology: a systematic review | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.25/0.60/0.15) | findings: Across 34 studies of clinical populations, psychiatric populations were significantly more affected by nightmares and bad dreams than the general population.; The authors state that too few studies exist to understand the basis of the relationship. | quotes: "Psychiatric populations are significantly more affected by nightmares and bad dreams than the general population." (Transdiagnostic burden.) | "However, there are still too few studies available to understand the basis of this relationship." (Evidence limit.)
- [P-BDECC9B7AB] (2023) A systematic review of Nightmare prevalence in children | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.20/0.50/0.30) | findings: Across sixty-nine studies from 23 countries, nightmare disorder prevalence was approximately 3% to 6% in pediatric developmental samples and 10%-12% in psychiatric samples.; Nightmare prevalence peaked between ages 10 and 14 and was generally higher in girls.; Definitions and measurement were inconsistent, and children's self-reports were generally higher than parent reports. | quotes: "Inconsistencies in nightmare definitions and measurement were observed across the literature and indicate a need for standardized measurement of nightmares." (Measurement problem.) | "The prevalence of nightmare disorder was approximately between 3% and 6% in pediatric developmental samples and 10%-12% in psychiatric samples." (Paediatric prevalence.)
- [P-0DE7A8F796] (2017) Nightmare Disorder, Psychopathology Levels, and Coping in a Diverse Psychiatric Sample | disc=psychiatry | tier=mainstream_consensus | n=498 | bps=(0.15/0.75/0.10) | findings: Among 498 patients with diverse psychiatric disorders, those with nightmare disorder scored higher on psychopathology and personality pathology.; The psychopathology effect was small (partial eta squared .03). | quotes: "Nightmare disorder is associated with higher levels of psychopathology and personality pathology in a sample of patients with diverse psychiatric disorders." (Main conclusion.)
- [P-DA41D839A3] (2019) My Dream, My Rules: Can Lucid Dreaming Treat Nightmares? | disc=neuroscience | tier=active_debate | n=N/A | bps=(0.30/0.65/0.05) | findings: Lucid dreaming may reduce nightmare frequency, intensity and distress, but the literature is scarce and does not give consistent results.; Contrasts the 'threat simulation theory', in which nightmares are adaptive, with observations of maladaptive effects on sleep and daytime function.; States that up to 80% of individuals with PTSD report disturbing dreams, against 2–8% of the general population with idiopathic nightmares. | quotes: "the available literature is still scarce and does not provide consistent results" (Evidence limit on lucid dreaming treatment.) | "According to the “threat simulation theory,” nightmares serve adaptation to stressful events in life" (Adaptive account of nightmares.)
- [P-455B84FECC] (2026) Nightmare disorder shows reduced slow oscillation-dominant spindle coupling in NREM sleep | disc=neuroscience | tier=active_debate | n=58 | bps=(0.92/0.05/0.03) | findings: A retrospective case-control polysomnography study of 26 adults with nightmare disorder and 32 controls found lower slow-oscillation-spindle coupling dominance in nightmare disorder (0.137 versus 0.238).; The authors read the findings as altered NREM microarchitecture rather than a phenotype confined to REM sleep.; Peak-timing differences were not robust, and the authors ask for prospective confirmation. | quotes: "These findings suggest altered NREM sleep microarchitecture in nightmare disorder rather than a phenotype confined to REM sleep" (Challenge to the REM-only account.) | "Nightmare disorder is historically conceptualised as a rapid eye movement (REM) sleep parasomnia, but evidence also points to altered non-rapid eye movement (NREM) sleep physiology" (Background conceptual dispute.)
- [P-41CED7D176] (2016) Waking-hour cerebral activations in nightmare disorder: A resting-state functional magnetic resonance imaging study | disc=neuroscience | tier=active_debate | n=30 | bps=(0.88/0.10/0.02) | findings: Resting-state fMRI in 15 patients and 15 healthy volunteers found higher regional homogeneity in left anterior cingulate and right inferior parietal clusters, and lower values in left frontal and bilateral middle occipital gyri.; The authors describe it as, to their knowledge, the first neuroimaging study of nightmare disorder. | quotes: "To our best knowledge, this is the first neuroimaging study on nightmare disorder" (Early stage of the imaging evidence.)
- [P-2AA655190D] (2026) The stuff that dreams are made of: Genomics and biology of nightmares | disc=genetics | tier=active_debate | n=207243 | bps=(0.88/0.09/0.03) | findings: Nightmare frequency in 207,243 European-ancestry participants showed SNP-based heritability of 7.4% and 17 novel risk loci; the nightmare disorder meta-analysis yielded none.; Both phenotypes were genetically correlated with psychiatric traits including PTSD and major depressive disorder, while substantial genetic variance of nightmare frequency was not explained by the shared factor.; The African-ancestry frequency sample was far smaller (1,136) than the European one. | quotes: "NF in EUR showed a SNP-based heritability of 7.4% and yielded 17 novel risk loci; ND meta-analysis yielded none." (Loci for frequency but not for the diagnosis.)
- [P-C13BDFED40] (2022) Enhancing imagery rehearsal therapy for nightmares with targeted memory reactivation | disc=clinical_psychology | tier=active_debate | n=36 | bps=(0.40/0.55/0.05) | findings: Among 36 patients all given imagery rehearsal therapy, those also exposed to an associated sound during REM sleep had less frequent nightmares after 2 weeks than controls, with a sustained decrease after 3 months.; The authors conclude that targeted memory reactivation in REM sleep can modulate emotions in dreams. | quotes: "We found that the TMR group had less frequent nightmares and more positive dream emotions than the control group after 2 weeks of IRT and a sustained decrease of nightmares after 3" (Main result.)
- [P-0DCCDF3CBD] (2021) Imagery Rescripting and Imaginal Exposure in Nightmare Disorder Compared to Positive Imagery: A Randomized Controlled Tr | disc=clinical_psychology | tier=active_debate | n=96 | bps=(0.03/0.92/0.05) | findings: Among 96 patients with idiopathic nightmare disorder, distress fell in all groups (imagery rescripting d = -1.04, imaginal exposure d = -0.68, positive imagery d = -0.57).; No differential treatment effects were found on any primary or secondary measure, including against the active control.; Mechanisms of action remain to be clarified. | quotes: "No differential treatment effects were found on any primary or secondary measure." (No detected advantage over active control.) | "Even short nightmare treatments are effective regardless of personal characteristics, and different interventions produce similar results." (Authors' conclusion.)
- [P-CCDE97EE25] (2023) Nightmare disorder in active-duty US military personnel | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.20/0.35/0.45) | findings: Diagnosed nightmare disorder incidence per 10,000 service members ranged from 11.3 in 2016 to a low of 6.9 in 2018.; Non-white, female, older than 35, married, Army and noncommissioned personnel were diagnosed more often than their share of the force.; The authors say the reason for higher rates in female and Black service members is not readily apparent. | quotes: "the reason for the finding that female and Black service members have higher than expected rates is not readily apparent" (Unexplained disparity.)
- [P-D41D64E111] (2014) Pharmacological and non-pharmacological treatments for nightmare disorder | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.40/0.55/0.05) | findings: Suggests possible future use of imagery rehearsal therapy or prazosin as a first-line intervention for PTSD and as an adjunct to reduce suicide risk in those with nightmares.; Reviews the clinical relevance of nightmare disorder, including its relation to PTSD, other psychiatric conditions and suicidality. | quotes: "research has demonstrated the clinical significance of nightmare disorder" (Clinical relevance claim.) | "using these treatments as an adjunctive therapy to reduce suicide risk in those at risk of suicide with nightmares" (Proposed use, not an established one.)
- [P-DD4B138C15] (2026) DARC-NESS: a mastery-based cognitive-behavioral model for treating chronic nightmares in youth | disc=clinical_psychology | tier=active_debate | n=N/A | bps=(0.10/0.80/0.10) | findings: Introduces DARC-NESS, a model of nightmare maintenance that treats nightmare self-efficacy as a central mechanism.; Matches treatment components to each model element and illustrates them with one case; the authors cite pilot studies and a clinical trial with promising reductions.; Cites a systematic review calling for rigorous clinical trials of nightmare treatment in youth. | quotes: "The current article introduces DARC-NESS, a multi-component theory of nightmare maintenance that emphasizes nightmare self-efficacy as a central mechanism" (Model statement.) | "Although occasional nightmares are common and typically benign, persistent and distressing nightmares represent an understudied malleable contributor to poor sleep health across de" (Normal versus clinically relevant nightmares.)
- [P-E508AA420F] (2026) Prevalence and clinical features of probable nightmare disorder and trauma associated sleep disorder in U.S. military pe | disc=epidemiology | tier=active_debate | n=200 | bps=(0.35/0.45/0.20) | findings: Among 200 active-duty sleep clinic patients, 45.0% had probable nightmare disorder without disruptive nocturnal behaviours and 6.5% were consistent with probable trauma associated sleep disorder.; The authors regard trauma associated sleep disorder as a distinct, more severe parasomnia and call for prospective studies.; Depression was reported in 40% of probable nightmare disorder patients and 84.6% of probable trauma associated sleep disorder patients. | quotes: "probable TSD cases appear to be a distinct, more severe parasomnia compared to NDO" (Boundary claim.) | "This exploratory study reports a high prevalence of probable NDO among active-duty military sleep medicine patients." (Clinic-based prevalence.)
- [P-50B6452B44] (2024) Brief Psychoeducational and Cognitive Therapy for Nightmare Disorder (BPCT-ND) | disc=clinical_psychology | tier=active_debate | n=1 | bps=(0.15/0.75/0.10) | findings: A 23-year-old woman showed fewer nightmares, less sleepiness and fewer insomnia symptoms after a brief telemedicine behavioural therapy, with a 1 month follow-up.; The authors note that evidence for psychological techniques such as exposure, relaxation and lucid dreaming therapy is limited to case reports and a few pilot studies. | quotes: "evidence of the effects of these treatments is limited to case reports and a few pilot studies" (Authors' view of the evidence base.) | "a decrease in nightmares, sleepiness, and insomnia symptoms was observed when the intervention was finished" (Case outcome.)
- [P-01597D2F93] (2020) Doxazosin for the treatment of nightmare disorder: A diary-based case study | disc=psychopharmacology | tier=active_debate | n=1 | bps=(0.85/0.10/0.05) | findings: In one patient followed for 280 days, 55.2% of nights on 8 mg doxazosin were nightmare-free versus 4.3% without it (odds ratio = 28.2; 95% confidence interval = 3.7–213.9).; This is a diary-based case report rather than a controlled trial, and the confidence interval is very wide.; Notes that prazosin helped PTSD-related nightmares in several randomized trials but did not beat placebo in a more recent study of military veterans. | quotes: "Here, we report a case of a patient suffering from severe nightmares following an erroneous medical administration of adrenaline" (Single-case design and unusual onset.) | "It has been argued that a distinction between idiopathic nightmares and posttraumatic stress disorder (PTSD)-related nightmares is warranted." (Subtype distinction.)
- [P-5BFE3D9073] (2026) Enhancing identification and diagnosis of nightmare disorder in active duty patients at a sleep disorders center: A qual | disc=public_health | tier=mainstream_consensus | n=N/A | bps=(0.20/0.35/0.45) | findings: A quality improvement project raised the nightmare disorder diagnosis rate from 0.60% to 9.12% after three Plan-Do-Study-Act cycles, and recognition of probable cases from 3.03% to 55.32%.; ICSD-3-TR and DSM-5-TR criteria do not separate idiopathic from trauma-related nightmares, though the authors call them conceptually and clinically distinct. | quotes: "The diagnosis rate of NDO increased from 0.60% at baseline to 9.12% after three Plan-Do-Study-Act cycles." (Effect of system change on diagnosis.) | "Nightmares are categorized as being trauma-related or idiopathic, and they are conceptually and clinically distinct." (Subtype claim.)
- [P-72AB1EDDA9] (2025) Nightmare frequency and nightmare distress in psychiatric inpatients | disc=psychiatry | tier=mainstream_consensus | n=75 | bps=(0.20/0.65/0.15) | findings: Weekly or more frequent nightmares were reported by 61.54% of inpatients with PTSD (N = 13) and 40.32% of those without (N = 62).; Depression scores and having PTSD were related to heightened nightmare distress.; Whether nightmare interventions help patients with mental disorders is posed as a question for future research. | quotes: "The percentage of patients with nightmares once per week or more often was 61.54% in the group with PTSD diagnosis (N = 13) and 40.32% in the patients without PTSD diagnosis (N = 6" (Frequency by PTSD status.)
- [P-3529D2547A] (2024) Therapeutic Effects of Tamsulosin in Nightmare Disorder: A Randomized, Double Blind, Placebo-Controlled, Cross-Over, Pil | disc=psychopharmacology | tier=active_debate | n=N/A | bps=(0.85/0.10/0.05) | findings: In a cross-over pilot of tamsulosin 0.4 mg, the per protocol analysis showed only a trend (p=0.065, d=0.236) while intention to treat showed a significant fall in severity scores (p=0.030, d=0.651).; Scores also dropped significantly after placebo, though not in the intention to treat analysis, and the authors ask for larger trials. | quotes: "Tamsulosin may be effective in treatment of nightmare disorder. However, further larger clinical trials are recommended" (Tentative conclusion.) | "studies on pharmacotherapy of this debilitating disorder yielded mixed results" (State of drug evidence.)
- [P-FC85303806] (2017) The efficacy of prazosin for the treatment of posttraumatic stress disorder nightmares in U.S. military veterans | disc=psychopharmacology | tier=active_debate | n=N/A | bps=(0.80/0.15/0.05) | findings: A review of three systematic reviews and US clinical guidelines concludes that prazosin is effective for PTSD trauma-related nightmares and suits adjunct use.; The evidence concerns PTSD-associated nightmares in veterans although the paper uses the term nightmare disorder. | quotes: "Prazosin has been shown to be effective in the treatment of PTSD trauma-related nightmares." (2017 favourable reading of prazosin.) | "Management of combat-related nightmares can be difficult and current pharmacologic options are limited and tend to have adverse side effects." (Treatment need.)
- [P-3422D9B5AC] (2026) Enhancing primary care detection and referral of nightmare disorder: a quality improvement initiative : Journal name: Sl | disc=public_health | tier=mainstream_consensus | n=684 | bps=(0.20/0.30/0.50) | findings: After screening with the Nightmare Disorder Index was added in three primary care clinics, nightmare disorder referrals rose from zero to eight of 74 referrals (10.8%).; A gap remained: 22 (29.7%) met criteria for probable nightmare disorder, more than were referred for it. | quotes: "A discrepancy between positive screening and referrals persisted." (Screening did not close the referral gap.) | "Nightmare disorder (NDO) is a clinically under-recognized sleep disorder within the military population." (Under-recognition claim.)
- [P-C977848DEA] (2023) A Systematic Review and Meta-Analysis of Psychotherapeutic Approaches for Recurring Nightmares | disc=clinical_psychology | tier=active_debate | n=1209 | bps=(0.05/0.90/0.05) | findings: Across 15 studies with 1209 participants, CBT, IRT and EMDR all reduced the frequency and intensity of recurring nightmares.; CBT was reported as more effective than IRT in reducing nightmare frequency (g=0.73, 95% CI [0.58, 0.88]).; The small number of EMDR studies limits conclusions about that treatment. | quotes: "CBT was more effective than IRT in reducing the frequency of nightmares (g=0.73, 95% CI [0.58, 0.88], p < 0.001)" (Reported head-to-head effect.) | "the small number of studies on EMDR highlights the need for further research in this area" (Evidence gap for EMDR.)
- [P-CA97F480BB] (2012) Impaired executive functions in subjects with frequent nightmares as reflected by performance in different neuropsycholo | disc=cognitive_psychology | tier=active_debate | n=N/A | bps=(0.45/0.50/0.05) | findings: In Study 1, people with frequent nightmares had longer reaction times in the Emotional Go/NoGo and Emotional Stroop tasks, more perseveration errors and less fluent word generation than matched controls.; The slowing was independent of stimulus valence, and in Study 2 (17 nightmare subjects, 18 controls) the Color-word Stroop showed no significant slowing.; Sleep quality and waking anxiety were related to some deficits but could not solely explain the group difference. | quotes: "individuals with frequent nightmares are impaired in executive tasks involving the suppression of task-irrelevant semantic representations" (Authors' conclusion.) | "In the Color-word Stroop task, nightmare subjects were not significantly slower in comparison with controls." (Null finding.)
- [P-E720654A46] (2024) Nightmares share genetic risk factors with sleep and psychiatric traits | disc=genetics | tier=mainstream_consensus | n=45255 | bps=(0.80/0.15/0.05) | findings: A GWAS of 45,255 people found no individual risk variants and estimated heritability at 5%.; Nightmares correlated genetically with anxiety, depression, PTSD and neuroticism; Mendelian randomization suggested an effect of insomnia on nightmares. | quotes: "GWAS of 45,255 people found no individual risk variants and estimated heritability at 5%." (No genome-wide significant variants; low heritability. [Quoted text is the scout's summary)
- [P-F6D0132FFC] (1999) Nightmares: Familial aggregation and association with psychiatric disorders in a nationwide twin cohort | disc=genetics | tier=mainstream_consensus | n=7434 | bps=(0.65/0.25/0.10) | findings: In 1,298 MZ and 2,419 DZ twin pairs, genetic effects explained about 44-45% of variance in childhood nightmares and 36-38% in adulthood.; Nightmares were fairly stable from childhood to middle age and more common in people with psychiatric disorders. | quotes: "genetic effects explained about 44-45% of variance in childhood nightmares and 36-38% in adulthood" (Twin-based heritability estimates. [Quoted text is the scout's summary in the packet, not )
- [P-13C5A0F99B] (2007) Disturbed dreaming, posttraumatic stress disorder, and affect distress: A review and neurocognitive model | disc=cognitive_psychology | tier=active_debate | n=N/A | bps=(0.35/0.55/0.10) | findings: Proposes a neurocognitive model spanning ordinary bad dreams to post-traumatic nightmares.; Attributes nightmare frequency, severity and comorbidity to affect load (daily emotional pressure) and affect distress (a disposition to react with strong negative emotion). | quotes: "Proposes a neurocognitive model spanning ordinary bad dreams to post-traumatic nightmares." (Continuum from bad dreams to trauma nightmares. [Quoted text is the scout's summary in the)
- [P-7E0376C666] (2009) Nightmares, Bad Dreams, and Emotion Dysregulation: A Review and New Neurocognitive Model of Dreaming | disc=cognitive_psychology | tier=active_debate | n=N/A | bps=(0.35/0.55/0.10) | findings: Proposes that normal dreaming serves fear extinction and that nightmares reflect failures in emotion regulation.; Names affect load and affect distress as the two processes that generate nightmares. | quotes: "Proposes that normal dreaming serves fear extinction and that nightmares reflect failures in emotion regulation." (Core of the neurocognitive model. [Quoted text is the scout's summary in the packet, not t)
- [P-B83187EBD5] (2008) A cognitive model of recurrent nightmares | disc=cognitive_psychology | tier=active_debate | n=N/A | bps=(0.15/0.75/0.10) | findings: Extends the Levin and Nielsen model to explain how nightmares become repetitive and frequent.; Draws out implications for existing treatments and predictions for new ones. | quotes: "Extends the Levin and Nielsen model to explain how nightmares become repetitive and frequent." (Cognitive account of recurrence. [Quoted text is the scout's summary in the packet, not th)
- [P-7364846548] (2015) Childhood sleep disturbance and risk of psychotic experiences at 18: UK birth cohort | disc=developmental_psychology | abstract: Using ALSPAC data, nightmares at age 12 were associated with psychotic experiences at 18 after adjustment (OR 2.14, 95% CI 1.59-2.87). The authors suggest nightmares might be an early risk indicator.
- [P-9B7277F45D] (2014) Childhood Parasomnias and Psychotic Experiences at Age 12 Years in a United Kingdom Birth Cohort | disc=developmental_psychology | abstract: Nightmares and night terrors, but not other sleeping problems, were associated with psychotic experiences at age 12 in the ALSPAC cohort.
- [P-C58C0D8FFC] (2018) Trial of Prazosin for Post-Traumatic Stress Disorder in Military Veterans | disc=psychopharmacology | tier=active_debate | n=N/A | bps=(0.80/0.15/0.05) | findings: In more than 300 combat veterans, prazosin did no better than placebo, contrary to earlier smaller trials reporting relief of PTSD-associated nightmares.; The population is PTSD, not idiopathic nightmare disorder. | quotes: "prazosin did no better than placebo, contrary to earlier smaller trials reporting relief of PTSD-associated nightmares" (Null result against earlier positive trials. [Quoted text is the scout's summary in the pa)
- [P-9B701ACF97] (2020) Prazosin for treatment of post-traumatic stress disorder: a systematic review and meta-analysis | disc=psychopharmacology | tier=active_debate | n=429 | bps=(0.80/0.15/0.05) | findings: Meta-analysis of six placebo-controlled trials (429 patients) covering sleep disturbance and PTSD symptoms; the trials were few and heterogeneous.; Notes that a large placebo response, particularly for nightmares, contributed to the largest trial's null result. | quotes: "Notes that a large placebo response, particularly for nightmares, contributed to the largest trial's null result; the trials were few and heterogeneous." (Interpretation of mixed prazosin evidence. [Quoted text is the scout's summary in the pack)
- [P-AFC3414AB6] (2009) Nightmares among Cambodian refugees: The breaching of concentric ontological security | disc=anthropology | tier=active_debate | n=N/A | bps=(0.10/0.35/0.55) | findings: Among Cambodian refugees at a psychiatric clinic, having nightmares was strongly associated with PTSD and caused marked distress on waking, including panic attacks and fear of bodily dysfunction.; The authors place nightmares within a local trauma ontology that helps to generate PTSD. | quotes: "The authors place nightmares within a local trauma ontology that helps to generate PTSD." (Cultural meaning as part of the causal account. [Quoted text is the scout's summary in the)
- [P-FD2A81257D] (1991) Sudden Unexpected Nocturnal Death Syndrome among Hmong Immigrants: Examining the Role of the “Nightmare.” | disc=anthropology | tier=active_debate | n=N/A | bps=(0.20/0.20/0.60) | findings: Only the citation was available, so no findings are extracted; the title concerns the role of the 'Nightmare' in sudden unexpected nocturnal death among Hmong immigrants.; The scout notes that the author's related thesis treats dab tsog as a culture-specific form of a Nightmare experience close to sleep paralysis, broader than DSM nightmare disorder. | quotes: "Citation seen only, in another article's reference list, so findings are not summarised." (Citation-level record; BPS weights rest on the title and scout note only. [Quoted text is )
- [P-B611254D84] (2003) The Nightmare Experience, Sleep Paralysis, and Witchcraft Accusations | disc=history_of_psychiatry | tier=historical | n=N/A | bps=(0.30/0.20/0.50) | findings: Argues that early modern reports of the 'mare' or 'nightmare' can be recognised as sleep paralysis, so the older term does not map onto DSM nightmare disorder.; The experience was not merely linked with witchcraft but could confirm a witch's power and guilt. | quotes: "Argues that early modern reports of the 'mare' or 'nightmare' can be recognised as sleep paralysis." (Pre-modern 'nightmare' as sleep paralysis. [Quoted text is the scout's summary in the pack) | "Concerns the pre-modern concept, not the DSM one." (Limits on relevance to the modern diagnosis. [Quoted text is the scout's summary in the pa)
- [P-8B9C22197B] (2015) Medical Condition, Demon or Undead Corpse? Sleep Paralysis and the Nightmare in Medieval Europe | disc=history_of_psychiatry | tier=historical | n=N/A | bps=(0.20/0.20/0.60) | findings: Analyses how the base experience of the nightmare was interpreted through Church doctrine, classical dream theory and popular belief.; Concerns an older concept that overlaps sleep paralysis rather than the modern disorder. | quotes: "Analyses how the base experience of the nightmare was interpreted through Church doctrine, classical dream theory and popular belief." (Competing medieval interpretations. [Quoted text is the scout's summary in the packet, not)
- [P-48DBD93144] (1753) An Essay on the Incubus, or Night-mare | disc=history_of_psychiatry | abstract: Rejects superstitious explanations and attributes the nightmare to disturbed blood circulation when sleeping on the back. Bond draws on his own attacks and on earlier authorities, and proposes cures and prevention.
- [P-4957CAEACB] (2001) Nightmares as predictors of suicide | disc=public_health | tier=mainstream_consensus | n=N/A | bps=(0.30/0.50/0.20) | findings: In Finnish survey data linked to the national death register (159 suicide deaths), suicide risk rose with nightmare frequency.; People with occasional nightmares had a 57% higher adjusted suicide risk than those with none. | quotes: "people with occasional nightmares had a 57% higher adjusted risk than those with none" (Adjusted suicide risk for occasional nightmares. [Quoted text is the scout's summary in th)
- [P-3C23DABE23] (2010) Prevalence and correlates of frequent nightmares: a community-based 2-phase study | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.35/0.30/0.35) | findings: In middle-aged Hong Kong Chinese adults, frequent nightmares were associated with female sex and low family income.; Frequent nightmares were also associated with insomnia and sleep-disordered breathing symptoms. | quotes: "frequent nightmares were not uncommon and were associated with female sex, low family income, insomnia and sleep-disordered breathing symptoms" (Correlates in a Chinese community sample. [Quoted text is the scout's summary in the packe)
- [P-B8BF6CED15] (2010) Nightmares: An Under-Diagnosed and Undertreated Condition? | disc=public_health | tier=active_debate | n=N/A | bps=(0.20/0.45/0.35) | findings: Argues that nightmares affect well-being and should be treated in their own right.; Recommends that clinicians ask about nightmares and calls for data on whether sufferers seek and receive care. | quotes: "Argues that nightmares affect well-being and should be treated in their own right." (Case for treating nightmares directly. [Quoted text is the scout's summary in the packet, )
- [P-E5C4DFF62A] (2022) The Effectiveness of Dream Analysis in Reducing Idiopathic Nightmares by Hermeneutic Single Case Efficacy Design (HSCED) | disc=lived_experience | tier=heterodox_minority | n=1 | bps=(0.05/0.80/0.15) | findings: Explores a 34-year-old woman's experience of nightmares and of eight sessions of dream analysis using hermeneutic methods.; As a single case, it cannot establish effectiveness. | quotes: "A single case, so it cannot establish effectiveness." (Design limit. [Quoted text is the scout's summary in the packet, not the authors' own word) | "Uses hermeneutic methods to explore a 34-year-old woman's experience of nightmares and of eight sessions of dream analysis." (Design and focus. [Quoted text is the scout's summary in the packet, not the authors' own )

## Executive Hub Draft To Audit
### Overview
Nightmare Disorder is a sleep diagnosis that spends much of its life inside other conditions. This review surveyed 140 papers and deep-extracted 44. The corpus-derived Validity Index is 77.4 and the corpus-derived Controversy Index is 89.5; both describe this literature and are not measures of biological truth. Clinical relevance is well supported: across 34 studies of clinical populations, psychiatric groups were significantly more affected by nightmares and bad dreams than the general population [P-1480722E1F]. The boundaries are less settled. Researchers still debate whether a sleeper must wake for a dream to count as a nightmare [P-D37FC61291], and current criteria do not separate idiopathic from trauma-related nightmares, although some clinicians regard them as distinct [P-5BFE3D9073].

The leading account holds that chronic nightmares develop when elevated hyperarousal interacts with impaired fear extinction [P-D37FC61291]. Biological confirmation is weak. A raised heartbeat-evoked potential in REM sleep was proposed as a biomarker [P-C9767FCEC0], but two larger datasets did not reproduce it [P-287EA722A8]. In a genome-wide study of up to 207,243 people, 17 risk loci were found for nightmare frequency and none for the disorder itself [P-2AA655190D].

Across the 44 deep-extracted papers, framing averages 41.0% biological, 41.7% psychological and 17.3% social. The 20 biological-approach papers average 63.9% biological, and the 11 psychological-approach papers average 67.5% psychological. Interdisciplinary Cohesion is 68.7, but cohesion between the four broad approaches is lower at 46.4. Philosophical coverage is thin, with one paper deep-extracted from that approach.

Treatment evidence also divides along disciplinary lines. Image rehearsal therapy is the only therapy given a 'recommended' position by the American Academy of Sleep Medicine for both PTSD-associated nightmares and nightmare disorder [P-686887C990]. Yet in a trial of 96 patients, imagery rescripting and imaginal exposure showed no differential effect against an active control [P-0DCCDF3CBD]. Prazosin did no better than placebo in more than 300 combat veterans with PTSD, contrary to earlier smaller trials [P-C58C0D8FFC].

Culture and history complicate the picture further. Among Cambodian refugees, nightmares are placed within a local trauma ontology that helps to generate PTSD [P-AFC3414AB6]. The early modern 'nightmare' can be recognised as sleep paralysis, so old accounts do not map onto the present diagnosis [P-B611254D84]. Of the 107 papers with known geography, 86.0% come from WEIRD institutions. Minority approaches such as dream analysis rest on very little: here, a single case [P-E5C4DFF62A].

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): The corpus-derived Validity Index is 77.4. Measurement is a relative strength: the Nightmare Disorder Index showed good internal consistency (α = 0.80) and convergent correlations of 0.32-0.45 in 460 nurses [P-ED90D80E69]. Mechanism is not, since a 2019 study described the pathophysiology as largely unknown [P-C9767FCEC0] and its proposed cardiac biomarker failed to replicate in two larger datasets [P-287EA722A8]. ['P-ED90D80E69', 'P-C9767FCEC0', 'P-287EA722A8']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): The corpus-derived Controversy Index is 89.5. One dispute is definitional: whether waking is needed for a dream to count as a nightmare [P-D37FC61291], and whether a weekly frequency threshold applies, which one review attributes to DSM-5 but not ICSD-3 [P-68A813E337]. Another is biological, with recent polysomnography read as evidence against a phenotype confined to REM sleep [P-455B84FECC]. ['P-D37FC61291', 'P-68A813E337', 'P-455B84FECC']
- **biopsychosocial_balance** (Biopsychosocial Balance): The 44 deep-extracted papers average 41.0% biological, 41.7% psychological and 17.3% social framing, which describes the literature selected, not the causes of nightmares. A consensus paper combines hyperarousal with impaired fear extinction [P-D37FC61291], while a cognitive model stresses daily emotional pressure and a disposition to react strongly [P-13C5A0F99B]. In twins, genetic effects explained about 44-45% of variance in childhood nightmares and 36-38% in adulthood [P-F6D0132FFC]. ['P-D37FC61291', 'P-13C5A0F99B', 'P-F6D0132FFC']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): Older texts describe something different from the modern diagnosis. Medieval writers read the experience through Church doctrine, classical dream theory and popular belief [P-8B9C22197B], and early modern reports of the 'mare' can be recognised as sleep paralysis [P-B611254D84]. In 1753 John Bond rejected superstition and blamed disturbed circulation when sleeping on the back [P-48DBD93144]. Only 2 deep-extracted papers predate 2000, so no trend in framing can be inferred. ['P-8B9C22197B', 'P-B611254D84', 'P-48DBD93144']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): Interdisciplinary Cohesion is 68.7, but cohesion between the four broad approaches is 46.4. Nightmares correlated genetically with anxiety, depression, PTSD and neuroticism [P-E720654A46]. In Finnish survey data linked to 159 suicide deaths, people with occasional nightmares had a 57% higher adjusted suicide risk than those with none [P-4957CAEACB]; this is an association and does not show that nightmares cause suicide. ['P-E720654A46', 'P-4957CAEACB']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 17 were coded mainstream consensus, 24 active debate, 2 historical and 1 heterodox minority; none was coded fringe. The heterodox paper describes dream analysis in one woman and cannot establish effectiveness [P-E5C4DFF62A]. Lucid dreaming therapy and the view that nightmares are adaptive are also minority positions, and results for lucid dreaming are scarce and inconsistent [P-DA41D839A3]. ['P-E5C4DFF62A', 'P-DA41D839A3']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): The main unresolved split is between idiopathic and trauma-related nightmares, which ICSD-3-TR and DSM-5-TR criteria do not separate [P-5BFE3D9073]. Posttraumatic nightmares have been linked to more severe arousal and more awakenings [P-D37FC61291]. Among 200 military sleep clinic patients, 45.0% had probable nightmare disorder without disruptive nocturnal behaviours and 6.5% fitted trauma associated sleep disorder, which the authors regard as a distinct, more severe parasomnia [P-E508AA420F]. ['P-5BFE3D9073', 'P-D37FC61291', 'P-E508AA420F']
- **evidence_quality_replication** (Evidence Quality & Replication Health): Only 8 of the 44 deep-extracted papers were read in full text; 18 report a usable sample size (median 148). Imaging samples are small, with the self-described first neuroimaging study comparing 15 patients with 15 healthy volunteers [P-41CED7D176]. Genetic estimates vary by design: a genome-wide study of 45,255 people estimated heritability at 5% and found no individual risk variants [P-E720654A46], and a larger one reported 7.4% for nightmare frequency [P-2AA655190D]. ['P-41CED7D176', 'P-E720654A46', 'P-2AA655190D']
- **treatment_landscape** (Treatment & Intervention Landscape): Image rehearsal therapy holds the only 'recommended' position in the 2018 sleep medicine guidance, where prazosin 'may be used' [P-686887C990]; the 2010 guide had recommended prazosin at Level A for PTSD-associated nightmares [P-ABC998863C]. A meta-analysis of 15 studies found that CBT, IRT and EMDR all reduced nightmares and favoured CBT over IRT for frequency (g=0.73, 95% CI [0.58, 0.88]) [P-C977848DEA]. Specific advantages are not assured, since one trial of 96 patients detected no difference between two imagery-based treatments and an active control [P-0DCCDF3CBD]. ['P-686887C990', 'P-ABC998863C', 'P-C977848DEA', 'P-0DCCDF3CBD']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): Of the 107 papers with known geography, 86.0% are from WEIRD institutions. Across sixty-nine studies from 23 countries, prevalence of the disorder was approximately 3% to 6% in pediatric developmental samples and 10%-12% in psychiatric samples [P-BDECC9B7AB]. Frequent nightmares were associated with female sex and low family income in Hong Kong [P-3C23DABE23], and higher diagnosis rates in female and Black US service members remain unexplained [P-CCDE97EE25]. ['P-BDECC9B7AB', 'P-3C23DABE23', 'P-CCDE97EE25']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): First-person evidence is sparse. Cambodian refugees at a psychiatric clinic experienced marked distress on waking, interpreted within a local trauma ontology [P-AFC3414AB6], while one hermeneutic case explores a 34-year-old woman's experience of nightmares and dream analysis [P-E5C4DFF62A]. Reports also depend on who is asked, since children's own accounts were generally higher than their parents' [P-BDECC9B7AB]. ['P-AFC3414AB6', 'P-E5C4DFF62A', 'P-BDECC9B7AB']

### Discipline Perspectives
- **psychiatry**: Psychiatry treats nightmares as clinically important both in isolation and within other disorders. Among 498 patients with diverse diagnoses, those with nightmare disorder scored higher on psychopathology and personality pathology, although the psychopathology effect was small [P-0DE7A8F796]. (55 surveyed; 6 deep-extracted: 34.2% bio, 55.8% psycho, 10.0% social.) | Methods: Diagnostic criteria, inpatient and outpatient surveys, systematic reviews and position papers. | Blind spots: Treating nightmares as a marker of another disorder can leave them unassessed in their own right. Weekly nightmares were also common in inpatients without PTSD (40.32%), which a trauma-centred view may miss [P-72AB1EDDA9].
- **neuroscience**: Neuroscience looks for altered brain and body signals during sleep and rest. Findings include higher regional homogeneity in anterior cingulate and inferior parietal clusters [P-41CED7D176] and lower slow-oscillation-spindle coupling in NREM sleep [P-455B84FECC]. (18 surveyed; 5 deep-extracted: 76.0% bio, 20.8% psycho, 3.2% social.) | Methods: Polysomnography, resting-state fMRI and heartbeat-evoked potentials in case-control samples. | Blind spots: Small group comparisons cannot show whether a signal causes nightmares or follows from them. The meaning of a dream does not register, and one proposed biomarker has already failed to replicate [P-287EA722A8].
- **genetics**: Genetics treats nightmare frequency as a heritable trait that overlaps with psychiatric risk [P-2AA655190D]. A Finnish twin cohort found genetic effects at both childhood and adult ages [P-F6D0132FFC]. (3 surveyed; 3 deep-extracted: 77.7% bio, 16.3% psycho, 6.0% social.) | Methods: Twin modelling, genome-wide association and Mendelian randomization. | Blind spots: Questionnaire frequency is not the same as the disorder, and no loci were found for the diagnosis. The African-ancestry frequency sample was only 1,136, so findings may not transfer across populations [P-2AA655190D].
- **psychopharmacology**: Psychopharmacology focuses on drugs acting on the noradrenergic system, above all prazosin for PTSD-associated nightmares [P-FC85303806]. Later trial evidence has weakened the case [P-C58C0D8FFC]. (9 surveyed; 6 deep-extracted: 76.7% bio, 18.3% psycho, 5.0% social.) | Methods: Placebo-controlled trials, meta-analysis, pilot cross-over studies and case reports. | Blind spots: Evidence from veterans with PTSD is easily carried over to idiopathic nightmares it did not test. A large placebo response, particularly for nightmares, complicates interpretation [P-9B701ACF97].
- **clinical_psychology**: Clinical psychology sees nightmares as learned and maintained patterns that brief treatment can change. In youth, one model places nightmare self-efficacy at the centre of maintenance [P-DD4B138C15]. (21 surveyed; 7 deep-extracted: 16.1% bio, 72.4% psycho, 11.5% social.) | Methods: Randomised trials of imagery-based therapy, meta-analysis, questionnaire validation and case studies. | Blind spots: Similar gains across different treatments leave the active ingredient unknown [P-0DCCDF3CBD]. Neighbourhood safety, war and displacement appear mainly as background.
- **cognitive_psychology**: Cognitive psychology describes a continuum from ordinary bad dreams to post-traumatic nightmares, driven by affect load and affect distress [P-13C5A0F99B]. Later work extends this to explain why nightmares become repetitive [P-B83187EBD5]. (4 surveyed; 4 deep-extracted: 32.5% bio, 58.8% psycho, 8.7% social.) | Methods: Theoretical modelling and neuropsychological tasks. | Blind spots: Laboratory tasks give inconsistent signals: slowing did not depend on emotional content, and a Color-word Stroop test showed no significant slowing [P-CA97F480BB]. Cultural meaning has little place in the models.
- **developmental_psychology**: Developmental research treats childhood nightmares as a possible early risk indicator. In a UK birth cohort, nightmares at age 12 were associated with psychotic experiences at 18 after adjustment (OR 2.14, 95% CI 1.59-2.87) [P-7364846548]. (2 surveyed; 0 deep-extracted, so no framing split is available.) | Methods: Birth cohort follow-up with repeated assessment. | Blind spots: Association over time does not establish cause, and a risk framing may alarm families whose children have common, passing nightmares. Both catalogue papers draw on the same cohort [P-9B7277F45D].
- **epidemiology**: Epidemiology counts nightmares and maps their correlates, finding pediatric prevalence peaks between ages 10 and 14 [P-BDECC9B7AB]. Diagnosed incidence in US service members ranged from 11.3 per 10,000 in 2016 to 6.9 in 2018 [P-CCDE97EE25]. (14 surveyed; 4 deep-extracted: 27.5% bio, 40.0% psycho, 32.5% social.) | Methods: Community surveys, health records and systematic review. | Blind spots: Records count who is diagnosed, not who is affected. Inconsistent definitions of a nightmare limit comparison between studies [P-BDECC9B7AB].
- **public_health**: Public health frames nightmare disorder as under-recognised and correctable through screening. One military sleep center raised its diagnosis rate from 0.60% to 9.12% over three improvement cycles [P-5BFE3D9073]. (4 surveyed; 4 deep-extracted: 22.5% bio, 40.0% psycho, 37.5% social.) | Methods: Quality improvement projects, screening tools and registry linkage. | Blind spots: A higher diagnosis rate is not evidence of better outcomes. Screening in primary care still left a gap between positive screens and referrals [P-3422D9B5AC], and the projects are military.
- **anthropology**: Anthropology studies what a nightmare means to the person and the community. Cambodian refugees' nightmares are described as part of a local trauma ontology that helps to generate PTSD [P-AFC3414AB6]. (3 surveyed; 2 deep-extracted: 15.0% bio, 27.5% psycho, 57.5% social.) | Methods: Qualitative study of specific communities. | Blind spots: Close study of one community does not yield general rates. The other paper, on Hmong nocturnal deaths, was available only as a citation, so its findings are not reported here [P-FD2A81257D].
- **history_of_psychiatry**: History shows that 'nightmare' once named an experience close to sleep paralysis, explained by demons, doctrine or dream theory [P-8B9C22197B]. It could even serve to confirm a witch's guilt [P-B611254D84]. (3 surveyed; 2 deep-extracted: 25.0% bio, 20.0% psycho, 55.0% social.) | Methods: Analysis of medieval and early modern texts. | Blind spots: Because the older concept differs from the DSM one, continuity is easily overstated. The history of the modern diagnosis itself is not covered by the extracted papers.
- **lived_experience**: The one deep-extracted paper in this area explores a woman's experience of nightmares and of eight sessions of dream analysis [P-E5C4DFF62A]. It treats dream content as meaningful, not only as a symptom to be reduced. (1 surveyed; 1 deep-extracted: 5.0% bio, 80.0% psycho, 15.0% social.) | Methods: Hermeneutic single-case design. | Blind spots: One case cannot represent sufferers in general. It is also the only deep-extracted paper from the philosophical and critical approach; philosophy and phenomenology papers were surveyed but not extracted, and no bioethics, law, critical psychiatry or sociology paper was found.

### Theory Comparisons
- **Hyperarousal and impaired fear extinction model** [mainstream_consensus]: Chronic nightmares develop through the interaction of elevated hyperarousal and impaired fear extinction [P-D37FC61291]. | Evidence: Endorsed in a consensus paper and in a later clinical review that also implicates emotion-regulation brain areas [P-68A813E337]. Direct physiological support is limited, and one candidate marker of REM arousal did not replicate [P-287EA722A8]. | Mainstream: This is the prevailing explanation in recent sleep medicine reviews.
- **Affect load and affect distress model** [active_debate]: Normal dreaming serves fear extinction, and nightmares reflect failures in emotion regulation driven by daily emotional pressure and a reactive disposition [P-7E0376C666]. | Evidence: A theoretical synthesis spanning bad dreams to post-traumatic nightmares [P-13C5A0F99B]. The catalogue describes it through reviews and an extension on recurrence [P-B83187EBD5], not through direct tests. | Mainstream: It is broadly compatible with the consensus view, which also includes impaired fear extinction [P-D37FC61291].
- **REM parasomnia versus wider sleep disturbance** [active_debate]: Nightmares are traditionally seen as essentially a REM pathology [P-C9767FCEC0]; a competing view holds that NREM sleep is altered too [P-455B84FECC]. | Evidence: The NREM evidence comes from a retrospective study of 26 adults with the disorder and 32 controls, and its authors ask for prospective confirmation [P-455B84FECC]. The heartbeat evidence offered for the REM view was not replicated [P-287EA722A8]. | Mainstream: Clinical reviews continue to classify nightmare disorder as a REM parasomnia [P-68A813E337].
- **Trauma associated sleep disorder as a separate entity** [active_debate]: Trauma-related nightmares with disruptive nocturnal behaviours form a distinct and more severe parasomnia than nightmare disorder [P-E508AA420F]. | Evidence: Based on an exploratory study of 200 military sleep clinic patients in which 6.5% fitted the proposed category; its authors call for prospective studies [P-E508AA420F]. | Mainstream: Current ICSD-3-TR and DSM-5-TR criteria for nightmare disorder do not separate trauma-related from idiopathic nightmares [P-5BFE3D9073].
- **Threat simulation theory** [heterodox_minority]: Nightmares serve adaptation to stressful events in life and so may be useful, not only pathological [P-DA41D839A3]. | Evidence: Presented in this catalogue as a theory within one review, which sets it against observed harms to sleep and daytime function [P-DA41D839A3]. No paper here tests it directly. | Mainstream: Clinical authors stress harm and argue that nightmares should be treated in their own right [P-B8BF6CED15]; occasional nightmares are nonetheless accepted as common and typically benign [P-DD4B138C15].
- **Supernatural and circulatory accounts of the 'nightmare'** [historical]: The experience was once attributed to supernatural attack or, in Bond's 1753 essay, to disturbed blood circulation when sleeping on the back [P-48DBD93144]. | Evidence: These accounts are of historical interest only. The experience they describe can often be recognised as sleep paralysis [P-B611254D84]. | Mainstream: Modern classification treats recurrent isolated sleep paralysis and nightmare disorder as separate REM parasomnias [P-68A813E337].
