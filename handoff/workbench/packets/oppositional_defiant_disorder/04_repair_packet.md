# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`oppositional_defiant_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/oppositional_defiant_disorder/04_hub_revised.json`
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
      "claim": "ODD predicted later secondary disorders after controlling for conduct disorder in 3,199 adults reporting retrospectively [P-5A70FAA51E]",
      "cited_paper_id": "P-5A70FAA51E",
      "verdict": "supported",
      "note": "Sample size, control for conduct disorder and retrospective reporting all match the digest and its verbatim quote. The 10.2% lifetime prevalence and the 92.4% comorbidity figure used elsewhere also match."
    },
    {
      "module_id": "nosology_heterogeneity",
      "claim": "The strongest nosological finding is that ODD is not one thing.",
      "cited_paper_id": "P-0EA2B5A527",
      "verdict": "overstated",
      "note": "The twin study cited in the same paragraph tested a bifactor model and found a general ODD factor associated with all five external dimensions, beside the specific irritability and defiance factors. The evidence supports partly separable dimensions within a shared construct, and the draft never mentions the general factor."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "Treatment evidence favours family-based approaches: parenting interventions are reported to have large effects in early childhood [P-B419F7DDF1], and a cluster randomised trial of 636 children supported multiple family groups [P-B998D40C44].",
      "cited_paper_id": "P-B998D40C44",
      "verdict": "overstated",
      "note": "Each half matches its paper, but the first is one sentence in a primer and the second enrolled children who screened positive, rated by caregivers. The draft omits contrary data it holds: in P-E3B99861FE behavioural treatment reached 34% success against 56% for medication and 68% for combined treatment, in children with ADHD, and only the two higher figures are quoted."
    },
    {
      "module_id": "evidence_quality_replication",
      "claim": "Informants also disagree: measurement was consistent for parent report but not for youth report [P-9F8DBC9466].",
      "cited_paper_id": "P-9F8DBC9466",
      "verdict": "overstated",
      "note": "The paper found that measurement invariance and scale consistency failed for youth report. That is a reliability problem within one informant, not disagreement between informants; the two-factor model fitted both reports, and P-0033D18F23 found parent and teacher symptom networks highly comparable."
    },
    {
      "module_id": "biopsychosocial_balance",
      "claim": "persistent maternal depressive symptoms showed a strong but observational association (AOR 3.59, 95% CI 1.98–6.52) [P-4A39C9EAE4]",
      "cited_paper_id": "P-4A39C9EAE4",
      "verdict": "supported",
      "note": "Odds ratio, interval and non-causal framing match. The draft could add that the outcome was parent-reported and the cohort fell from about 8,000 to 4,000 pairs."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "Other findings suggest some cross-cultural recognisability: Latino mothers' understanding of ODD symptoms was largely consistent with the clinical disorder [P-7ED2AD7DDE], and anger was the most central symptom in a Malaysian community sample [P-0033D18F23].",
      "cited_paper_id": "P-0033D18F23",
      "verdict": "partially_supported",
      "note": "Both findings are reported accurately. The Malaysian network study compared parent and teacher ratings, not cultures, so it is not evidence of cross-cultural recognisability; only the Latino mothers study bears on that point."
    },
    {
      "module_id": "interdisciplinary_interfaces",
      "claim": "ODD was its most common comorbid disorder, at 34.7% across a meta-analysis of 39,894 young people [P-C656DA404E]",
      "cited_paper_id": "P-C656DA404E",
      "verdict": "supported",
      "note": "Matches the digest and the analytics co-occurrence figure. The denominator is young people with ADHD, so the reverse rate (ADHD among those with ODD) is not known from this paper; saying so would prevent misreading."
    },
    {
      "module_id": "mainstream_vs_fringe",
      "claim": "The comparison with drapetomania is a conceptual argument made in a preprint, and disparity alone does not show that the category is invalid.",
      "cited_paper_id": "P-134C5CA07B",
      "verdict": "supported",
      "note": "The digest records a comparison with a discredited diagnosis and a claim of disproportionate labelling, with no empirical test. The draft states the critique in its own terms, backs the disparity with P-F62B2E8D26 and marks the inferential limit."
    }
  ],
  "disciplinary_balance_score": 82,
  "disciplinary_balance_note": "The draft gives real space to critical, philosophical, anthropological and family perspectives and openly reports that history, phenomenology, sociology and children's own accounts are missing or nearly so. It does not say that roughly eight of the 44 extracted papers are primarily about ADHD or autism, which shapes the framing percentages, and its demographic section reports nothing on sex or gender although several papers do.",
  "fringe_fairness_score": 89,
  "fringe_fairness_note": "The antiracist critique is presented charitably, tied to independent evidence of disparity and answered with the defenders' actual arguments, and the cannabis protocol is kept clearly apart from it. The draft avoids both ridicule and false equivalence.",
  "tier_consistency_score": 79,
  "tier_consistency_note": "Every metric I checked matches the analytics and the sections agree with one another. The interpretation is less steady: the 'not one thing' headline ignores the general factor, the treatment headline ignores an unfavourable result, and 'low and developmentally stable prevalence' is not squared with the 10.2% lifetime figure or with rule-dependent age trends.",
  "flagged_caveats": [
    "Overstated claim, overview. Replace 'The strongest nosological finding is that ODD is not one thing.' with 'The best-supported nosological finding is that ODD has partly separable dimensions within a shared construct: a twin study found a general factor linked to all five external dimensions alongside specific irritability and defiance factors [P-0EA2B5A527].'",
    "Overstated claim, overview and treatment_landscape. Replace 'Treatment evidence favours family-based approaches: parenting interventions are reported to have large effects in early childhood [P-B419F7DDF1], and a cluster randomised trial of 636 children supported multiple family groups [P-B998D40C44].' with 'Family-based approaches have support but the evidence extracted here is thin: a primer reports large effects of parenting interventions in early childhood [P-B419F7DDF1], and a cluster randomised trial of 636 children who screened positive found caregiver-rated gains from multiple family groups [P-B998D40C44]. In children with ADHD, success on combined ADHD and ODD symptoms was 68% for combined treatment, 56% for medication, 34% for behavioural treatment and 25% for community comparison [P-E3B99861FE].'",
    "Overstated claim, evidence_quality_replication. Replace 'Informants also disagree: measurement was consistent for parent report but not for youth report [P-9F8DBC9466].' with 'Youth self-report is less dependable: measurement invariance and scale consistency held for parent report but not consistently for youth report [P-9F8DBC9466].' If informant disagreement is wanted, cite P-43EB33E4C4, where gender differences varied by reporter.",
    "Selective reporting, psychopharmacology perspective: give all four MTA success rates (68%, 56%, 34%, 25%), not only the two highest [P-E3B99861FE].",
    "Partially supported claim, cross_cultural_demographic: present the Malaysian finding as a symptom-network result from one community sample, not as evidence of cross-cultural recognisability [P-0033D18F23].",
    "Missing sex and gender evidence in cross_cultural_demographic: lifetime prevalence was 11.2% in males and 9.2% in females [P-5A70FAA51E], gender differences varied by reporter [P-43EB33E4C4], and higher prevalence is reported in males particularly before adolescence [P-B419F7DDF1].",
    "The theory 'ODD as a valid, distinct disorder' repeats the defenders' claim of low, developmentally stable prevalence without noting that age trends depended on the ODD-CD exclusion rule [P-43EB33E4C4] or that lifetime prevalence was estimated at 10.2% [P-5A70FAA51E]. Add both to its evidence line.",
    "The two-dimension account leaves out the third, 'hurtful' dimension, which was associated with callousness and aggressive conduct symptoms [P-2375E79096]. P-FBB6EDC6AF linked headstrong/hurtful symptoms to later substance use, not to antisocial outcomes generally, so it only partly supports the theory line that cites it.",
    "The genetics perspective should state that no genetic polymorphism has been identified with confidence despite high heritability [P-5A9C07C04B], and that the available text of P-A4AA3B0C89 reports no result.",
    "About eight extracted papers are primarily about ADHD or autism (P-C41A18861C, P-1763D9C369, P-9C9896CFE0, P-C656DA404E, P-E3B99861FE, P-FF52894C6F, P-A4AA3B0C89, P-5583E8CBCE). Note this beside the 32.6/37.8/29.6 split."
  ],
  "limitations": [
    "Digest entries for scouted papers, including all the philosophical and critical ones, rest on scout-written summaries, so the critique was checked only against second-hand descriptions.",
    "P-971C295D7C and P-EBC8F1F3F7 are citation-level only, and P-F62B2E8D26 and P-C5008A3729 were not deep-extracted.",
    "Only 5 of the 44 extracted papers were read in full text, and many findings pool ODD with conduct disorder.",
    "90.3% of papers with known geography are from WEIRD institutions; there is no history or phenomenology paper.",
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
  "overview_md": "Oppositional Defiant Disorder (ODD) has a large empirical literature and an unusually sharp dispute over what the diagnosis means. This review surveyed 295 papers and deep-extracted 44. The corpus-derived Validity Index is 68.4 and the corpus-derived Controversy Index is 85.6; both describe this literature and are not measures of whether ODD is real. In a US survey of 3,199 adults, estimated lifetime prevalence was 10.2%, and ODD predicted later disorders even after conduct disorder was controlled for, although onset was recalled in adulthood [P-5A70FAA51E]. A recent primer puts population prevalence at about 3 to 5% [P-B419F7DDF1].\n\nThe strongest nosological finding is that ODD is not one thing. Among 18,415 young people, irritability was the only oppositional dimension to predict emotional disorders, while the headstrong dimension was most strongly associated with ADHD [P-2375E79096]. A twin study likewise found genetic influences partly shared across dimensions and partly specific to irritability or defiance [P-0EA2B5A527]. Boundaries remain disputed. A meta-analysis suggested that inhibitory control problems in ODD and conduct disorder may be due to ADHD symptoms [P-8F3BF89710], and irritability itself appears to be transdiagnostic [P-61564FC4DF].\n\nAcross the 44 deep-extracted papers, framing averages 32.6% biological, 37.8% psychological and 29.6% social. The apparent balance conceals a split between the 17 biological-approach papers (53.2% biological) and the 5 philosophical and critical papers (73.0% social). Interdisciplinary Cohesion is 66.9, with citations flowing chiefly towards psychiatry. Family research links ODD to persistent maternal depressive symptoms [P-4A39C9EAE4] and clinical work links it to a history of maltreatment [P-57EA5B0491]; both associations are observational and do not establish cause.\n\nThe sharpest conflict concerns race and social norms. Burke and colleagues defend ODD as a real disorder that does not medicalise normal childhood behaviour [P-96687996B3]. Legha argues that its overdiagnosis in minoritised children is connected to racism in mental health care [P-3394B1A446], and Potter asks through which norms a child's defiance comes to be read as disorder [P-D7CD3B1EA9]. A review of unconscious bias reports that ethnic and racial minority youth receive disruptive behaviour diagnoses more often than non-Hispanic white youth, and ADHD diagnoses less often [P-F62B2E8D26].\n\nTreatment evidence favours family-based approaches: parenting interventions are reported to have large effects in early childhood [P-B419F7DDF1], and a cluster randomised trial of 636 children supported multiple family groups [P-B998D40C44]. Of the 267 papers with known geography, however, 90.3% come from WEIRD institutions, and children's own accounts of the diagnosis are missing from this evidence.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "The corpus-derived Validity Index is 68.4. Support comes from predictive evidence: ODD predicted later secondary disorders after controlling for conduct disorder in 3,199 adults reporting retrospectively [P-5A70FAA51E], and ODD symptoms predicted later criminal charges in 1,517 boys, although conduct disorder symptoms were the more robust predictor of antisocial outcomes [P-59C7AF1D67]. A narrative review regards ODD as distinct from related externalising disorders [P-5A9C07C04B].",
      "citations": [
        "P-5A70FAA51E",
        "P-59C7AF1D67",
        "P-5A9C07C04B"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "The corpus-derived Controversy Index is 85.6. Burke and colleagues hold that ODD does not erroneously medicalise normal behaviour and that dismissing it may keep suffering families from treatment [P-96687996B3]. Legha contends the opposite, comparing the diagnosis to drapetomania in a preprint [P-134C5CA07B], while Potter examines the norms through which defiance is read as disorder [P-D7CD3B1EA9].",
      "citations": [
        "P-96687996B3",
        "P-134C5CA07B",
        "P-D7CD3B1EA9"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "The 44 deep-extracted papers average 32.6% biological, 37.8% psychological and 29.6% social framing, which describes the literature selected, not the causes of ODD. A primer concludes that no single risk factor accounts for ODD and that genetic and environmental factors interact [P-B419F7DDF1]. A review of 62 studies orders family risk at system, dyadic and individual levels [P-B772DA7E9A], while persistent maternal depressive symptoms showed a strong but observational association (AOR 3.59, 95% CI 1.98–6.52) [P-4A39C9EAE4].",
      "citations": [
        "P-B419F7DDF1",
        "P-B772DA7E9A",
        "P-4A39C9EAE4"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "The historical record is thin: the corpus holds no history-of-psychiatry paper, and surveyed works span only 1990 to 2025. Within that window, a review in 2000 found the ODD and conduct disorder symptoms distinguishable but the place of aggression controversial [P-80EE07E4BD]. Later work moved towards dimensions of oppositionality [P-2375E79096] and support for ICD-11 subtyping [P-0EA2B5A527].",
      "citations": [
        "P-80EE07E4BD",
        "P-2375E79096",
        "P-0EA2B5A527"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "Interdisciplinary Cohesion is 66.9, but cohesion between the four broad approaches is only 46.6. ADHD is the main clinical interface: ODD was its most common comorbid disorder, at 34.7% across a meta-analysis of 39,894 young people [P-C656DA404E]. Trauma is another, since ODD remained associated with PTSD hyperarousal symptoms after overlapping symptoms were controlled for [P-57EA5B0491]; sleep problems also predicted, and were predicted by, a cluster including ODD [P-53638A0F83].",
      "citations": [
        "P-C656DA404E",
        "P-57EA5B0491",
        "P-53638A0F83"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 29 were coded mainstream consensus, 12 active debate and 3 heterodox minority; none was coded fringe. Two heterodox papers offer an antiracist critique of the diagnosis [P-3394B1A446] [P-134C5CA07B]. The third is a study protocol on medicinal cannabis in patients with ADHD and ODD features, which reports no results and itself acknowledges the lack of evidence for cannabis in ADHD [P-FF52894C6F].",
      "citations": [
        "P-3394B1A446",
        "P-134C5CA07B",
        "P-FF52894C6F"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "Irritability and defiance are related but separable: by parent report, irritability was associated with anxiety and depressive disorders and defiance with conduct disorder in 1,030 referred youths [P-9F8DBC9466]. Classification rules matter too, because age trends in ODD depended heavily on how overlap with conduct disorder was handled [P-43EB33E4C4]. In a vignette study of 196 clinicians, ICD-11 gave more accurate identification of severe irritability than ICD-10 or DSM-5 [P-549C7E634A].",
      "citations": [
        "P-9F8DBC9466",
        "P-43EB33E4C4",
        "P-549C7E634A"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "Only 5 of the 44 deep-extracted papers were read in full text; 24 report a usable sample size (median 1468). Many findings pool ODD with conduct disorder, as in the main imaging meta-analysis, so they cannot be assigned to ODD alone [P-08974AD612]. Informants also disagree: measurement was consistent for parent report but not for youth report [P-9F8DBC9466].",
      "citations": [
        "P-08974AD612",
        "P-9F8DBC9466"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "Relatively brief parenting interventions are reported to give large effects in early childhood [P-B419F7DDF1], and a cluster randomised trial found multiple family groups reduced ODD scores relative to usual care, using caregiver ratings [P-B998D40C44]. Access is unequal: low socioeconomic status and minority membership were associated with not completing parent training in 86 families [P-9EEA1A5199]. Canadian guidelines favour psychostimulants where ADHD is present and support risperidone only conditionally because of major adverse effects [P-B6795154B5].",
      "citations": [
        "P-B419F7DDF1",
        "P-B998D40C44",
        "P-9EEA1A5199",
        "P-B6795154B5"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "Of the 267 papers with known geography, 90.3% are from WEIRD institutions. A review reports that ethnic and racial minority youth receive disruptive behaviour diagnoses more often than non-Hispanic white youth [P-F62B2E8D26]. Other findings suggest some cross-cultural recognisability: Latino mothers' understanding of ODD symptoms was largely consistent with the clinical disorder [P-7ED2AD7DDE], and anger was the most central symptom in a Malaysian community sample [P-0033D18F23].",
      "citations": [
        "P-F62B2E8D26",
        "P-7ED2AD7DDE",
        "P-0033D18F23"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "First-person evidence is almost absent, with one lived-experience paper surveyed and none among the 44 deep-extracted. That paper interviewed 19 parents, who described vulnerability, isolation and helplessness [P-C5008A3729]. No catalogue paper presents children's own account of being diagnosed, a serious omission given the claim that their defiance may be an adaptation to circumstances [P-3394B1A446].",
      "citations": [
        "P-C5008A3729",
        "P-3394B1A446"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry treats ODD as a disorder of irritable mood and defiance with impairment across contexts, and defends it against the charge of medicalising normal behaviour [P-96687996B3]. Its main work has been separating ODD from conduct disorder [P-80EE07E4BD]. (104 surveyed; 9 deep-extracted: 32.7% bio, 44.0% psycho, 23.3% social.)",
      "primary_methods": "Population and clinic cohorts, structured diagnosis, narrative review and vignette-based field studies.",
      "blind_spots": "Diagnosis locates the problem in the child, so the conduct of the adults who report defiance is seldom examined. Trauma can be missed unless it is screened for [P-57EA5B0491].",
      "key_citations": [
        "P-96687996B3",
        "P-80EE07E4BD",
        "P-57EA5B0491"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience links ODD and conduct disorder to altered punishment processing, reward processing and cognitive control [P-8E8B288E2B]. Imaging meta-analysis reports smaller structures and lower activity in mainly 'hot' executive areas [P-08974AD612]. (16 surveyed; 2 deep-extracted: 82.5% bio, 15.0% psycho, 2.5% social.)",
      "primary_methods": "Structural and functional MRI, meta-analysis and neurobiological review.",
      "blind_spots": "Pooling ODD with conduct disorder hides whether either has its own profile. Group imaging cannot show whether differences precede adversity or follow it.",
      "key_citations": [
        "P-8E8B288E2B",
        "P-08974AD612"
      ]
    },
    {
      "discipline": "genetics",
      "framing": "Genetics uses twins to ask whether ODD's dimensions have separate roots, finding influences both shared and specific [P-0EA2B5A527]. Irritability uniquely predicted internalising problems, with shared genetic influences accounting for links to later psychopathology [P-FBB6EDC6AF]. (11 surveyed; 3 deep-extracted: 76.7% bio, 16.7% psycho, 6.6% social.)",
      "primary_methods": "Twin modelling and genome-wide association analysis.",
      "blind_spots": "Heritability says nothing about why particular children are referred or labelled. A genome-wide study used an ADHD-ascertained sample, which limits its bearing on ODD without ADHD [P-A4AA3B0C89].",
      "key_citations": [
        "P-0EA2B5A527",
        "P-FBB6EDC6AF",
        "P-A4AA3B0C89"
      ]
    },
    {
      "discipline": "psychopharmacology",
      "framing": "Psychopharmacology approaches ODD mostly as a target alongside ADHD, with guidelines strongly favouring psychostimulants when ADHD is present [P-B6795154B5]. In secondary analyses of the MTA trial, success defined by low ADHD and ODD symptoms was 68% for combined treatment and 56% for medication management [P-E3B99861FE]. (12 surveyed; 3 deep-extracted: 71.7% bio, 21.7% psycho, 6.6% social.)",
      "primary_methods": "Randomised trials, symptom ratings and clinical guidelines.",
      "blind_spots": "Results from children with ADHD may not apply to ODD alone. Reduced defiance on a rating scale does not reveal what the child was reacting to.",
      "key_citations": [
        "P-B6795154B5",
        "P-E3B99861FE"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology measures ODD as correlated dimensions of irritability and defiance [P-9F8DBC9466]. It increasingly regards irritability as transdiagnostic emotion dysregulation [P-61564FC4DF]. (24 surveyed; 3 deep-extracted: 15.0% bio, 73.3% psycho, 11.7% social.)",
      "primary_methods": "Factor analysis, network analysis, rating scales and meta-analysis.",
      "blind_spots": "Scales take the adult's judgement of defiance as data, not as something to explain. A symptom's centrality in a network does not show that it causes the others.",
      "key_citations": [
        "P-9F8DBC9466",
        "P-61564FC4DF"
      ]
    },
    {
      "discipline": "cognitive_psychology",
      "framing": "Cognitive psychology looks for control deficits underlying disruptive behaviour. Children with ODD or conduct disorder showed more inhibitory difficulty than healthy controls (g = -0.58), but the effect may be due to ADHD symptoms [P-8F3BF89710]. (12 surveyed; 3 deep-extracted: 43.3% bio, 51.7% psycho, 5.0% social.)",
      "primary_methods": "Laboratory tasks, case-control comparison and meta-analysis.",
      "blind_spots": "Two of its three extracted papers are primarily about ADHD, so ODD-specific cognition is little studied here [P-1763D9C369] [P-C41A18861C]. Laboratory tasks remove the relationships in which defiance occurs.",
      "key_citations": [
        "P-8F3BF89710",
        "P-1763D9C369",
        "P-C41A18861C"
      ]
    },
    {
      "discipline": "developmental_psychology",
      "framing": "Developmental psychology studies ODD as a pattern unfolding between child and caregivers: maternal positive regard predicted a decrease in ODD symptoms from preschool to school age [P-5DB74C2C6C]. Ratings become mainly trait-like after school entry [P-47EE0FBB93]. (37 surveyed; 5 deep-extracted: 20.0% bio, 49.0% psycho, 31.0% social.)",
      "primary_methods": "Longitudinal cohorts, parent ratings and parenting intervention studies.",
      "blind_spots": "Stable parent ratings may partly reflect a stable rater or setting. A focus on parenting can overlook poverty and discrimination, though these shape who completes treatment [P-9EEA1A5199].",
      "key_citations": [
        "P-5DB74C2C6C",
        "P-47EE0FBB93",
        "P-9EEA1A5199"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology counts ODD and traces its companions, finding that 92.4% of those with lifetime ODD met criteria for at least one other lifetime disorder [P-5A70FAA51E]. It also shows that apparent age trends depend on diagnostic rules [P-43EB33E4C4]. (59 surveyed; 7 deep-extracted: 30.1% bio, 34.0% psycho, 35.9% social.)",
      "primary_methods": "National surveys, birth and school cohorts and meta-analysis of comorbidity.",
      "blind_spots": "Surveys inherit the diagnostic criteria and cannot test whether they are fair. Exposure findings, such as those on screen time, are observational [P-A00A3C34C0].",
      "key_citations": [
        "P-5A70FAA51E",
        "P-43EB33E4C4",
        "P-A00A3C34C0"
      ]
    },
    {
      "discipline": "public_health",
      "framing": "Public health places ODD within families and communities, organising risk at system, dyadic and individual levels [P-B772DA7E9A]. It tests group interventions delivered by parent peers and community health workers [P-B998D40C44]. (8 surveyed; 2 deep-extracted: 2.5% bio, 40.0% psycho, 57.5% social.)",
      "primary_methods": "Cluster randomised trials and systematic review.",
      "blind_spots": "Screening-positive samples are not confirmed diagnoses. A family-risk framework can underplay clinician bias, which a further catalogue review addresses [P-F62B2E8D26].",
      "key_citations": [
        "P-B772DA7E9A",
        "P-B998D40C44",
        "P-F62B2E8D26"
      ]
    },
    {
      "discipline": "anthropology",
      "framing": "Culturally focused studies ask how parents understand defiance. Latino mothers' understanding was largely consistent with clinical definitions [P-7ED2AD7DDE], while a grounded theory study sought parents' views of contributing factors in Isfahan [P-1B988636C4]. (3 surveyed; 2 deep-extracted: 10.0% bio, 35.0% psycho, 55.0% social.)",
      "primary_methods": "Qualitative interviews and grounded theory with parents.",
      "blind_spots": "Asking parents about DSM symptoms may presuppose the category. The available text for the Isfahan study does not state which factors were found.",
      "key_citations": [
        "P-7ED2AD7DDE",
        "P-1B988636C4"
      ]
    },
    {
      "discipline": "philosophy_of_psychiatry",
      "framing": "Potter's work examines the constructs and norms by which children's defiance is read as disorder, attending to race and gender [P-D7CD3B1EA9]. A related chapter, known here only at citation level, addresses cultural influences on that reading [P-971C295D7C]. (3 surveyed; 2 deep-extracted: 0.0% bio, 20.0% psycho, 80.0% social.)",
      "primary_methods": "Conceptual and normative analysis.",
      "blind_spots": "It does not estimate how often misreading occurs or who benefits from treatment. Both extracted works are by one author.",
      "key_citations": [
        "P-D7CD3B1EA9",
        "P-971C295D7C"
      ]
    },
    {
      "discipline": "critical_psychiatry",
      "framing": "Critical psychiatry argues that aggression and defiance in minoritised children may be adaptations and that overdiagnosis is connected to racism in care [P-3394B1A446]. (2 surveyed; 2 deep-extracted: 0.0% bio, 15.0% psycho, 85.0% social.)",
      "primary_methods": "Conceptual critique, historical analogy and antiracist practice proposals.",
      "blind_spots": "It says less about children whose impairment persists across settings. Both papers are by one author and one is a preprint [P-134C5CA07B]; the corpus also has no phenomenology or history paper and only one each in sociology and lived experience.",
      "key_citations": [
        "P-3394B1A446",
        "P-134C5CA07B"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "ODD as a valid, distinct disorder",
      "tier": "mainstream_consensus",
      "core_claim": "ODD is a real disorder with low and developmentally stable prevalence, impairment across contexts and risk of later psychopathology [P-96687996B3].",
      "evidence_status": "Supported by prediction of secondary disorders beyond conduct disorder [P-5A70FAA51E]. Heavy comorbidity and retrospective onset reports limit the inference.",
      "mainstream_response": "This is the prevailing view, although symptom threshold and dimensional versus categorical definition remain debated [P-5A9C07C04B].",
      "citations": [
        "P-96687996B3",
        "P-5A70FAA51E",
        "P-5A9C07C04B"
      ]
    },
    {
      "theory_name": "Irritable and defiant dimensions",
      "tier": "mainstream_consensus",
      "core_claim": "ODD contains separable dimensions: irritability leads towards depression and anxiety, and defiance towards antisocial outcomes [P-0EA2B5A527].",
      "evidence_status": "Supported in 18,415 young people, though with cross-sectional data [P-2375E79096], and in a twin study assessed at 11 and 17 [P-FBB6EDC6AF].",
      "mainstream_response": "Taken up in ICD-11 subtyping; ICD-11 also outperformed ICD-10 and DSM-5 for severe irritability in clinicians rating vignettes [P-549C7E634A].",
      "citations": [
        "P-0EA2B5A527",
        "P-2375E79096",
        "P-FBB6EDC6AF",
        "P-549C7E634A"
      ]
    },
    {
      "theory_name": "Family and social-interactional model",
      "tier": "mainstream_consensus",
      "core_claim": "ODD arises from interacting genetic and environmental factors and is partly maintained through social relationships [P-B419F7DDF1].",
      "evidence_status": "A review of 62 studies supports family risk at several levels [P-B772DA7E9A], and positive regard predicted declining ODD symptoms in 138 children [P-5DB74C2C6C]. Most risk evidence is observational.",
      "mainstream_response": "Widely accepted as the basis for parenting interventions, while defenders of the diagnosis reject the idea that ODD is merely the product of bad parenting [P-96687996B3].",
      "citations": [
        "P-B419F7DDF1",
        "P-B772DA7E9A",
        "P-5DB74C2C6C",
        "P-96687996B3"
      ]
    },
    {
      "theory_name": "Trauma-related defiance",
      "tier": "active_debate",
      "core_claim": "Some oppositional behaviour is bound up with maltreatment and post-traumatic hyperarousal, so screening for trauma matters [P-57EA5B0491].",
      "evidence_status": "One retrospective case-control study of child psychiatric outpatients found the association after controlling for overlapping symptoms. It cannot show that trauma caused ODD.",
      "mainstream_response": "Compatible with mainstream multifactorial accounts, but only this one extracted paper tests it directly.",
      "citations": [
        "P-57EA5B0491"
      ]
    },
    {
      "theory_name": "Shared externalising liability with ADHD",
      "tier": "active_debate",
      "core_claim": "Cognitive deficits attributed to ODD and conduct disorder may be due to ADHD symptoms, favouring a dimensional approach [P-8F3BF89710].",
      "evidence_status": "Based on a meta-analysis of 25 studies. Imaging evidence points the other way in part, reporting amygdala abnormalities specific to ODD and conduct disorder compared with ADHD [P-08974AD612].",
      "mainstream_response": "Unresolved; some argue instead for studying ODD and conduct disorder separately [P-8E8B288E2B].",
      "citations": [
        "P-8F3BF89710",
        "P-08974AD612",
        "P-8E8B288E2B"
      ]
    },
    {
      "theory_name": "Antiracist critique of the diagnosis",
      "tier": "heterodox_minority",
      "core_claim": "ODD can recast understandable defiance by racially minoritised children as disorder, and is ascribed disproportionately to Black, Hispanic and Indigenous children [P-134C5CA07B].",
      "evidence_status": "Unequal diagnosis is supported by a review of racial and ethnic disparities [P-F62B2E8D26]. The comparison with drapetomania is a conceptual argument made in a preprint, and disparity alone does not show that the category is invalid.",
      "mainstream_response": "Defenders reply that ODD does not medicalise normative behaviour and that dismissing it may deter families from seeking treatment [P-96687996B3].",
      "citations": [
        "P-134C5CA07B",
        "P-F62B2E8D26",
        "P-96687996B3"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Oppositional Defiant Disorder (`oppositional_defiant_disorder`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 295 | Deep Extracted: 44 | Research Depth: 93.3/100 (Comprehensive)
- Mechanical Gate: citations 174/174 (100.0%), verbatim quotes 59/59 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 295, "extracted_papers": 44, "extracted_full_text_count": 5, "full_text_count": 20, "abstract_only_count": 275, "metadata_only_count": 0, "full_text_pct": 6.8, "total_citations": 58362, "median_citations": 116, "median_sample_size": 1468, "empirical_with_sample_n": 24, "year_min": 1990, "year_max": 2025, "unclassified_reference_edges": 97, "bps_framing_divergence": 72.1, "extracted_evidence_pyramid": {"philosophical_conceptual": 3, "qualitative": 2, "review_or_commentary": 7, "epidemiological_cohort": 21, "clinical_guideline": 1, "genetics_gwas": 1, "meta_analysis": 5, "systematic_review": 1, "rct": 3}}, "approach_counts_surveyed": {"biological": 143, "psychological": 73, "social": 71, "philosophical": 8}, "discipline_counts_surveyed": {"psychiatry": 104, "neuroscience": 16, "genetics": 11, "psychopharmacology": 12, "clinical_psychology": 24, "cognitive_psychology": 12, "developmental_psychology": 37, "epidemiology": 59, "public_health": 8, "sociology": 1, "anthropology": 3, "history_of_psychiatry": 0, "philosophy_of_psychiatry": 3, "phenomenology": 0, "bioethics_law": 2, "critical_psychiatry": 2, "lived_experience": 1}, "cross_discipline_cohesion_score": 66.9, "cross_discipline_resolved_links": 399, "approach_cohesion_score": 46.6, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.541, "genetics": 0.367, "psychopharmacology": 0.382, "clinical_psychology": 0.07, "cognitive_psychology": 0.232, "developmental_psychology": 0.242}, "strongest_citation_bridges": [{"source_discipline": "clinical_psychology", "target_discipline": "psychiatry", "citation_share": 0.592, "count": 42}, {"source_discipline": "cognitive_psychology", "target_discipline": "psychiatry", "citation_share": 0.406, "count": 28}, {"source_discipline": "developmental_psychology", "target_discipline": "psychiatry", "citation_share": 0.387, "count": 24}, {"source_discipline": "psychiatry", "target_discipline": "developmental_psychology", "citation_share": 0.15, "count": 20}, {"source_discipline": "genetics", "target_discipline": "psychiatry", "citation_share": 0.367, "count": 11}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 295 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"philosophical": 5, "social": 11, "biological": 17, "psychological": 11}, "bps_n_by_discipline": {"critical_psychiatry": 2, "philosophy_of_psychiatry": 2, "anthropology": 2, "psychiatry": 9, "genetics": 3, "bioethics_law": 1, "psychopharmacology": 3, "neuroscience": 2, "clinical_psychology": 3, "cognitive_psychology": 3, "developmental_psychology": 5, "epidemiology": 7, "public_health": 2}, "bps_n_by_era": {"2015–Present": 28, "2000–2014": 16}, "bps_overall": {"bio": 0.326, "psycho": 0.378, "social": 0.296}, "bps_by_approach": {"biological": {"bio": 0.532, "psycho": 0.318, "social": 0.15}, "psychological": {"bio": 0.25, "psycho": 0.564, "social": 0.186}, "social": {"bio": 0.215, "psycho": 0.353, "social": 0.432}, "philosophical": {"bio": 0.04, "psycho": 0.23, "social": 0.73}}, "bps_by_discipline": {"critical_psychiatry": {"bio": 0.0, "psycho": 0.15, "social": 0.85}, "philosophy_of_psychiatry": {"bio": 0.0, "psycho": 0.2, "social": 0.8}, "anthropology": {"bio": 0.1, "psycho": 0.35, "social": 0.55}, "psychiatry": {"bio": 0.327, "psycho": 0.44, "social": 0.233}, "genetics": {"bio": 0.767, "psycho": 0.167, "social": 0.066}, "bioethics_law": {"bio": 0.2, "psycho": 0.45, "social": 0.35}, "psychopharmacology": {"bio": 0.717, "psycho": 0.217, "social": 0.066}, "neuroscience": {"bio": 0.825, "psycho": 0.15, "social": 0.025}, "clinical_psychology": {"bio": 0.15, "psycho": 0.733, "social": 0.117}, "cognitive_psychology": {"bio": 0.433, "psycho": 0.517, "social": 0.05}, "developmental_psychology": {"bio": 0.2, "psycho": 0.49, "social": 0.31}, "epidemiology": {"bio": 0.301, "psycho": 0.34, "social": 0.359}, "public_health": {"bio": 0.025, "psycho": 0.4, "social": 0.575}}, "bps_by_era": {"2000–2014": {"bio": 0.325, "psycho": 0.39, "social": 0.285}, "2015–Present": {"bio": 0.327, "psycho": 0.371, "social": 0.302}}, "evidence_pyramid": {"epidemiological_cohort": 70, "review_or_commentary": 140, "meta_analysis": 19, "systematic_review": 8, "qualitative": 26, "genetics_gwas": 2, "rct": 16, "neuroimaging": 4, "historical": 4, "philosophical_conceptual": 5, "clinical_guideline": 1}, "weird_analysis": {"weird_pct": 90.3, "non_weird_pct": 9.7, "unknown_geo_count": 28, "known_geo_count": 267, "by_region": {"North America": 172, "Western & Northern Europe": 56, "East & Southeast Asia": 15, "Middle East & North Africa": 7, "Southern & Eastern Europe": 7, "Oceania": 6, "South Asia": 3, "Latin America": 1}, "top_countries": [{"country": "US", "count": 156}, {"country": "GB", "count": 17}, {"country": "CA", "count": 16}, {"country": "DE", "count": 10}, {"country": "NL", "count": 10}, {"country": "NO", "count": 7}, {"country": "CN", "count": 6}, {"country": "IT", "count": 6}, {"country": "TW", "count": 5}, {"country": "SE", "count": 5}]}, "epistemic_distribution": {"heterodox_minority": 3, "active_debate": 12, "mainstream_consensus": 29}, "validity_index": 68.4, "controversy_index": 85.6, "literature_comorbidity_updates": [{"target_id": "adhd", "target_name": "Attention-Deficit/Hyperactivity Disorder", "odds_ratio": 3.21, "co_occurrence_pct": 34.7, "likelihood_score": 0.71, "supporting_paper_count": 13, "supporting_paper_ids": ["P-B6795154B5", "P-A4AA3B0C89", "P-8F3BF89710", "P-5DB74C2C6C", "P-2375E79096", "P-57EA5B0491", "P-08974AD612", "P-CECDFBC2A9"], "description": "The guideline covers disruptive and aggressive behaviour in young people with ADHD, ODD or CD."}, {"target_id": "conduct_disorder", "target_name": "Conduct Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.85, "supporting_paper_count": 5, "supporting_paper_ids": ["P-8E8B288E2B", "P-9F8DBC9466", "P-0EA2B5A527", "P-80EE07E4BD", "P-43EB33E4C4"], "description": "Reviewed jointly with ODD; no rate given."}, {"target_id": "generalized_anxiety_disorder", "target_name": "Generalized Anxiety Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-53638A0F83"], "description": "Part of the diagnostic cluster linked to sleep problems; no rate given."}, {"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-0EA2B5A527"], "description": "Symptom dimension associated with the irritability and general factors."}, {"target_id": "persistent_depressive_disorder", "target_name": "Persistent Depressive Disorder (Dysthymia)", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-0EA2B5A527"], "description": "Symptom dimension associated with the irritability and general factors."}, {"target_id": "borderline_personality_disorder", "target_name": "Borderline Personality Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-F4ACED95E0"], "description": "Symptoms at age 14 predicted by earlier ODD and ADHD symptoms; no co-occurrence rate given."}]}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-CECDFBC2A9] (2020) ADHD and Psychiatric Comorbidity: Functional Outcomes in a School-Based Sample of Children | disc=epidemiology | tier=mainstream_consensus | n=17230 | bps=(0.30/0.35/0.35) | findings: CD/ODD was associated with grade retention both with ADHD (OR 3.0, 95% CI 1.5-5.9) and without it (OR 4.0, 95% CI 1.7-9.7).; School discipline or police involvement was associated with ADHD plus CD/ODD (OR 14.1, 95% CI 7.3-27.1) far more than with CD/ODD alone (OR 2.8) or ADHD alone (OR 3.2).; ODD and CD were combined, and diagnostic interviews were completed for 1,056 of the 17,230 screened children. | quotes: "Most children with ADHD have psychiatric comorbidities, which worsens functional outcomes." (Overall conclusion.)
- [P-5583E8CBCE] (2008) Psychiatric disorders in children with autism spectrum disorders: prevalence, comorbidity, and associated factors in a p | disc=psychiatry | tier=mainstream_consensus | n=112 | bps=(0.40/0.35/0.25) | findings: Among 112 children aged 10-14 with autism spectrum disorders, three-month prevalence of ODD was 28.1% (95% CI 13.9-42.2), and 70% had at least one comorbid disorder.; Few associations were found between putative risk factors and psychiatric disorder. | quotes: "There were few associations between putative risk factors and psychiatric disorder." (Risk-factor null result in a small sample.)
- [P-80EE07E4BD] (2000) Oppositional defiant and conduct disorder: a review of the past 10 years, part I | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.34/0.36/0.30) | findings: Evidence supports distinguishing the symptoms of ODD from many symptoms of CD, but whether aggressive symptoms belong to ODD or CD is controversial.; A proportion of children with ODD later develop CD, and a proportion of those with CD later meet criteria for antisocial personality disorder.; How to combine information from different informants remains unresolved. | quotes: "there is controversy about whether aggressive symptoms should be considered to be part of ODD or CD" (Boundary dispute.) | "A proportion of children with ODD later develop CD, and a proportion of those with CD later meet criteria for antisocial personality disorder." (Developmental sequence.)
- [P-08974AD612] (2016) A Systematic Review and Meta-analysis of Neuroimaging in Oppositional Defiant Disorder (ODD) and Conduct Disorder (CD) T | disc=neuroscience | tier=mainstream_consensus | n=N/A | bps=(0.90/0.10/0.00) | findings: Across 12 structural and 17 functional MRI studies, ODD/CD was associated with smaller structures and lower activity in mainly 'hot' executive areas, including bilateral amygdala and insula, irrespective of ADHD comorbidity.; The authors report strong evidence that amygdala abnormalities are specific to ODD/CD compared with ADHD.; ODD and CD were analysed together, so findings cannot be assigned to ODD alone. | quotes: "There is strong evidence that abnormalities in the amygdala are specific for ODD/CD as compared to ADHD" (Specificity claim.) | "Evidence was present in both structural and functional studies, and irrespective of the presence of ADHD comorbidity." (Robustness to ADHD.)
- [P-C41A18861C] (2016) Attention-Deficit/Hyperactivity Disorder and Monetary Delay Discounting: A Meta-Analysis of Case-Control Studies | disc=cognitive_psychology | tier=mainstream_consensus | n=3913 | bps=(0.50/0.45/0.05) | findings: Across 25 case-control comparisons (N = 3,913), monetary delay discounting was higher in ADHD than controls (d = 0.43).; No significant differences were detected by the prevalence of conduct disorder or ODD in the samples; the paper is primarily about ADHD. | quotes: "No significant differences based on sample age, reward outcome, or comorbid status was detected." (Null moderator result.)
- [P-53638A0F83] (2014) Sleep problems predict and are predicted by generalized anxiety/depression and oppositional defiant disorder | disc=psychiatry | tier=mainstream_consensus | n=1420 | bps=(0.45/0.40/0.15) | findings: In 1,420 children assessed repeatedly between ages 9 and 16, sleep problems predicted later increases in ODD and generalized anxiety/depression, and these in turn predicted increases in sleep problems. | quotes: "Sleep problems both predict and are predicted by a diagnostic cluster that includes ODD, GAD, and depression." (Bidirectional association.)
- [P-0EA2B5A527] (2021) External validation of a bifactor model of oppositional defiant disorder | disc=genetics | tier=mainstream_consensus | n=1692 | bps=(0.70/0.25/0.05) | findings: In 846 twin pairs aged 6-18, the irritability factor was associated only with depression/dysthymia and generalized anxiety, the defiant factor only with ADHD dimensions and conduct disorder, and the general factor with all five.; Genetic influences were partly shared across dimensions and partly specific to irritability or defiance, supporting the external validity of the three ODD dimensions. | quotes: "Irritability predicts depression and anxiety, whereas defiant behavior is a precursor to antisocial outcomes." (Separable developmental risks.) | "Our study provides additional support for subtyping ODD based on these symptom dimensions, as in the revisions in the ICD-11" (Support for ICD-11 subtyping.)
- [P-A00A3C34C0] (2023) Contemporary screen time modalities and disruptive behavior disorders in children: a prospective cohort study | disc=epidemiology | tier=active_debate | n=11875 | bps=(0.05/0.35/0.60) | findings: Each daily hour of total screen time was associated with a 5% higher prevalence of ODD (95% CI 1.03-1.08) and a 7% higher prevalence of conduct disorder one year later.; More than 4 hours a day was associated with a 46% higher prevalence of ODD; video chat, texting, television and video games were each associated with ODD.; Screen time was child-reported and the design is observational, so causation is not established. | quotes: "exposure to >4 hr of total screen time per day was associated with a higher prevalence of conduct disorder (69%) and oppositional defiant disorder (46%)" (Threshold association.)
- [P-1763D9C369] (2001) Executive functioning, temporal discounting, and sense of time in adolescents with attention deficit hyperactivity disor | disc=cognitive_psychology | tier=mainstream_consensus | n=140 | bps=(0.40/0.55/0.05) | findings: Adolescents with ADHD and ODD (N = 101) showed more inattention, steeper temporal discounting and poorer time reproduction than community controls (N = 39).; These differences were not a function of the level of comorbid ODD, delinquency or anxiety-depression.; No group differences emerged for working memory or response inhibition; the authors suggest age-related improvement or insufficient task difficulty as possible reasons. | quotes: "were not a function of level of comorbid oppositional defiant disorder, delinquency, or anxiety-depression" (Deficits not attributable to ODD level.)
- [P-9C9896CFE0] (2001) The comorbidity of ADHD in the general population of Swedish school-age children | disc=epidemiology | tier=mainstream_consensus | n=409 | bps=(0.45/0.30/0.25) | findings: In a Swedish population sample of 409 seven-year-olds, 87% of children meeting full ADHD criteria (N = 15) had at least one comorbid diagnosis, most commonly ODD and developmental coordination disorder.; The full-ADHD group had only 15 children, so percentages are imprecise. | quotes: "The most common comorbidities were oppositional defiant disorder and developmental coordination disorder." (Leading comorbidities in ADHD.)
- [P-549C7E634A] (2021) Diagnostic classification of irritability and oppositionality in youth: a global field study comparing ICD-11 with ICD-1 | disc=psychiatry | tier=active_debate | n=196 | bps=(0.20/0.60/0.20) | findings: Among 196 clinicians from 48 countries randomised to a diagnostic system, ICD-11 gave more accurate identification of severe irritability than ICD-10 or DSM-5.; Clinicians using DSM-5 largely failed to apply DMDD when appropriate and more often gave diagnoses to developmentally normative irritability.; Accuracy was tested on written vignettes, not on patients. | quotes: "Compared to ICD-10 and DSM-5, ICD-11 led to more accurate identification of severe irritability and better differentiation from boundary presentations." (Comparative diagnostic accuracy.) | "they more often applied psychopathological diagnoses to developmentally normative irritability" (DSM-5 false positives.)
- [P-59C7AF1D67] (2010) Symptoms of conduct disorder, oppositional defiant disorder, attention-deficit/hyperactivity disorder, and callous-unemo | disc=psychiatry | tier=active_debate | n=1517 | bps=(0.25/0.55/0.20) | findings: In 1,517 boys, ODD symptoms predicted later criminal charges and conduct problems, although conduct disorder symptoms were the most robust predictor of antisocial outcomes.; The authors argue that allowing an ODD diagnosis when CD is present may give unique prognostic information.; Both ADHD and ODD symptoms predicted social and internalizing problems. | quotes: "ODD symptoms predicted later criminal charges and conduct problems, and CU traits were robustly associated with serious and persistent criminal behavior in boys" (Unique prediction.) | "allowing a diagnosis of ODD when CD is present may provide unique prognostic information" (Argument against the DSM-IV exclusion.)
- [P-57EA5B0491] (2000) Child maltreatment, other trauma exposure, and posttraumatic symptomatology among children with oppositional defiant and | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.10/0.50/0.40) | findings: ODD, and to a lesser extent ADHD, was associated with a history of physical or sexual maltreatment in consecutive child psychiatric outpatients.; The association between ODD and PTSD hyperarousal symptoms remained after controlling for overlapping symptoms, whereas the ADHD association was largely due to an overlapping symptom.; The design was a retrospective case-control comparison. | quotes: "ODD and (although to a lesser extent) ADHD were associated with a history of physical or sexual maltreatment." (Trauma history.) | "screening for maltreatment, other trauma, and PTSD symptoms may enhance prevention, treatment, and research concerning childhood disruptive behavior disorders" (Clinical implication.)
- [P-61564FC4DF] (2025) Irritability as a Transdiagnostic Construct Across Childhood and Adolescence: A Systematic Review and Meta-analysis | disc=clinical_psychology | tier=mainstream_consensus | n=122456 | bps=(0.25/0.65/0.10) | findings: Across 119 studies (122,456 participants), irritability had a moderate association with concurrent psychopathology and small to moderate associations with later outcomes.; Findings support irritability as a transdiagnostic construct reflecting emotion dysregulation across diverse forms of childhood psychopathology. | quotes: "Findings support the conceptualization of irritability as a transdiagnostic construct reflecting emotion dysregulation across diverse forms of psychopathology in childhood and adol" (Transdiagnostic interpretation.) | "Irritability nonetheless remains a somewhat elusive construct" (Definitional difficulty.)
- [P-4A39C9EAE4] (2021) Association of Maternal Depressive Symptoms During the Perinatal Period With Oppositional Defiant Disorder in Children a | disc=epidemiology | tier=mainstream_consensus | n=7994 | bps=(0.30/0.35/0.35) | findings: Maternal antenatal depressive symptoms at 32 weeks were associated with offspring ODD (AOR 1.75, 95% CI 1.33-2.31), as were postpartum symptoms at 8 weeks (AOR 2.24) and 8 months (AOR 2.04).; Persistent maternal depressive symptoms had the strongest association (AOR 3.59, 95% CI 1.98-6.52).; The cohort shrank from about 8,000 pairs at age 7 to 4,000 at age 15, and the outcome was parent-reported; the design shows association, not cause. | quotes: "Maternal antenatal depressive symptoms (measured at 32 weeks of gestation) were associated with offspring ODD (adjusted odds ratio [AOR], 1.75; 95% CI, 1.33-2.31)." (Antenatal association.)
- [P-F4ACED95E0] (2012) Trajectories of attention deficit hyperactivity disorder and oppositional defiant disorder symptoms as precursors of bor | disc=developmental_psychology | tier=mainstream_consensus | n=1233 | bps=(0.35/0.50/0.15) | findings: In 1,233 girls, higher ADHD and ODD scores at age 8 uniquely predicted borderline personality disorder symptoms at age 14, as did growth in ODD scores from 8-10 and in ADHD scores from 10-13.; Places the findings within biosocial theory, in which impulsivity and affective dysregulation transact with invalidating environments. | quotes: "We found that higher levels of ADHD and ODD scores at age 8 uniquely predicted BPD symptoms at age 14." (Developmental precursor finding.)
- [P-0033D18F23] (2022) Network analyses of Oppositional Defiant Disorder (ODD) symptoms in children | disc=clinical_psychology | tier=active_debate | n=934 | bps=(0.10/0.80/0.10) | findings: In a Malaysian community sample (N = 934), anger was the most central ODD symptom for both parent and teacher ratings, followed by argue (parents) and defy (teachers).; Network structure was highly comparable across parent and teacher ratings. | quotes: "The most central ODD symptom for parent ratings was anger, followed by argue." (Symptom centrality.)
- [P-FF52894C6F] (2021) Pharmacokinetics and Perceptions of Children and Young Adults Using Cannabis for Attention-Deficit/Hyperactivity Disorde | disc=psychopharmacology | tier=heterodox_minority | n=N/A | bps=(0.70/0.25/0.05) | findings: A protocol for a mixed-methods study of 10-20 patients aged 12-25 with ADHD and ODD features already taking 1:20 THC:CBD extract alongside stimulants; it reports no results.; States that evidence for cannabis in ADHD is lacking, although some psychiatrists authorise it for ADHD with ODD features. | quotes: "Despite the lack of evidence on the use of cannabis for the treatment of attention-deficit/hyperactivity disorder (ADHD), the growing perception that cannabis is safe has led more " (Evidence gap and rationale.)
- [P-5DB74C2C6C] (2021) Parental positive regard and expressed emotion-prediction of developing attention deficit, oppositional and callous unem | disc=developmental_psychology | tier=mainstream_consensus | n=138 | bps=(0.10/0.50/0.40) | findings: In 138 five-year-olds with elevated ADHD symptoms followed to age eight, maternal positive regard specifically predicted a decrease in ODD symptoms.; High negative expressed emotion predicted an increase in callous-unemotional behaviours, while parenting did not predict ADHD symptoms. | quotes: "positive regard specifically predicted a decrease in ODD symptoms between preschool and school age" (Parenting and ODD course.)
- [P-5A9C07C04B] (2017) Oppositional defiant disorder: current insight | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.50/0.25/0.25) | findings: States that studies strongly suggest ODD exists distinctly from related externalizing disorders, while symptom threshold, dimensional versus categorical conceptualisation and sex-specific symptoms remain unresolved.; ODD was found to be highly heritable, but no genetic polymorphism has been identified with confidence.; Psychosocial treatments are described as effective; pharmacotherapy is reserved for severe aggression and comorbidity, with limited effects of antipsychotics and mood stabilizers. | quotes: "Although ODD was found to be highly heritable, no genetic polymorphism has been identified with confidence." (Heritability without identified variants.) | "As we aimed for a narrative review, we were overinclusive and did not restrict data inclusion by any standardized methodology." (Method limitation.)
- [P-9EEA1A5199] (2010) Predictors and correlates of completing behavioral parent training for the treatment of oppositional defiant disorder in | disc=developmental_psychology | tier=mainstream_consensus | n=86 | bps=(0.00/0.40/0.60) | findings: Among 86 families of children aged 3 to 6 offered therapist-led parent training, only socioeconomic status and minority group membership were significantly associated with not completing treatment.; Low-SES minority status correctly predicted noncompletion 72.7% of the time, whereas low-SES white status predicted completion 80% of the time; measured barriers to treatment were unrelated to attendance. | quotes: "Only socioeconomic status (SES) and minority group membership were significantly associated with not completing treatment." (Predictors of dropout.)
- [P-43EB33E4C4] (2004) Conduct disorder and oppositional defiant disorder in a national sample: developmental epidemiology | disc=epidemiology | tier=mainstream_consensus | n=10438 | bps=(0.33/0.34/0.33) | findings: Whether ODD declines with age depended on the diagnostic rule: rates fell under the DSM-IV exclusion of ODD when CD is present, but clinically significant oppositionality persisted at similar levels when it was lifted.; Gender differences in ODD varied by reporter, whereas CD was significantly more common in boys.; CD and ODD overlapped heavily, and both showed substantial comorbidity with other disorders. | quotes: "Estimates of age trends in ODD depended heavily on treatment of overlaps with CD." (Rule-dependence of age trends.) | "Gender differences in ODD varied by reporter." (Informant dependence of gender differences.)
- [P-5A70FAA51E] (2007) Lifetime prevalence, correlates, and persistence of oppositional defiant disorder: results from the National Comorbidity | disc=epidemiology | tier=mainstream_consensus | n=3199 | bps=(0.33/0.34/0.33) | findings: Estimated lifetime prevalence of ODD was 10.2% (males 11.2%, females 9.2%) in 3,199 adult respondents.; Of those with lifetime ODD, 92.4% met criteria for at least one other lifetime DSM-IV disorder, and ODD usually came first.; ODD predicted later disorders even after controlling for conduct disorder, which the authors take as support for studying it as distinct; onset was reported retrospectively. | quotes: "Lifetime prevalence of ODD is estimated to be 10.2% (males = 11.2%; females = 9.2%)." (Lifetime prevalence.) | "Both active and remitted ODD significantly predict subsequent onset of secondary disorders even after controlling for comorbid conduct disorder (CD)." (Predictive validity beyond CD.)
- [P-2375E79096] (2009) Three dimensions of oppositionality in youth | disc=psychiatry | tier=mainstream_consensus | n=18415 | bps=(0.30/0.60/0.10) | findings: In 18,415 young people aged 5-16, irritability was the only oppositional dimension to predict emotional disorders (parent report OR 3.26, 95% CI 2.79-3.80).; The headstrong dimension was most strongly associated with ADHD, and the hurtful dimension with callousness and aggressive conduct symptoms.; The data were cross-sectional, so differential prognosis and treatment response were suggested, not shown. | quotes: "The three dimensions of oppositionality have distinctive external correlates, suggesting they may also be differential predictors of aetiology, prognosis and treatment responsivene" (Dimensional validity.)
- [P-C656DA404E] (2025) Psychiatric comorbidity in children and adolescents with ADHD: A systematic review and meta-analysis | disc=epidemiology | tier=mainstream_consensus | n=39894 | bps=(0.35/0.35/0.30) | findings: Across 121 studies of 39,894 young people with ADHD, ODD was the most common comorbid disorder (34.7%).; Few gender differences in comorbidity were found; conduct disorder was more prevalent in boys and OCD in girls. | quotes: "The most common comorbid disorders were Oppositional Defiant Disorder (34.7 %), Behavior Disorders (30.7 %), Anxiety Disorders (18.4 %)" (Pooled comorbidity rates.)
- [P-E3B99861FE] (2001) Clinical relevance of the primary findings of the MTA: success rates based on severity of ADHD and ODD symptoms at the e | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.65/0.30/0.05) | findings: Success rates, defined by low ADHD and ODD symptom severity at end of treatment, were 68% for combined treatment, 56% for medication management, 34% for behavioural treatment and 25% for community comparison.; These were secondary analyses of children with ADHD; the ODD measure was a symptom rating, not a diagnosis. | quotes: "The secondary analyses of group differences in success rates (Comb = 68%; MedMgt = 56%; Beh = 34%; CC = 25%) confirmed the large effect of the MTA medication algorithm" (Success rates by treatment group.)
- [P-47EE0FBB93] (2020) Are Sluggish Cognitive Tempo, ADHD, and Oppositional Defiant Disorder Trait- or State-Like Constructs from Prekindergart | disc=developmental_psychology | tier=mainstream_consensus | n=978 | bps=(0.20/0.70/0.10) | findings: In 978 children, parent-rated ODD symptoms were slightly more state-like in prekindergarten (55% occasion-specific variance) but mainly trait-like from kindergarten to 4th grade (60-69% trait variance). | quotes: "particularly after children start formal schooling, these psychopathology dimensions are primarily stable traits" (Stability after school entry.)
- [P-B998D40C44] (2022) The longitudinal impact of an evidence-based multiple family group intervention (Amaka Amasanyufu) on oppositional defia | disc=public_health | tier=mainstream_consensus | n=636 | bps=(0.00/0.40/0.60) | findings: In a cluster randomised trial of 636 children screening positive for ODD or other disruptive disorders, both parent-peer and community-health-worker delivery outperformed usual care on ODD and impairment at 16 weeks, with no difference between the two.; At 8 weeks the community-delivered group had lower ODD scores than controls (mean difference -0.84, p = .016), while the parent-delivered group had lower overall impairment (-0.71, p = .001).; Outcomes were caregiver-reported scales in children who screened positive, not confirmed diagnoses. | quotes: "The Amaka Amasanyufu intervention was efficacious in reducing ODD and impaired functioning relative to usual care." (Main trial conclusion.)
- [P-B772DA7E9A] (2022) A Systematic Review of Multiple Family Factors Associated with Oppositional Defiant Disorder | disc=public_health | tier=mainstream_consensus | n=N/A | bps=(0.05/0.40/0.55) | findings: Drawing on 62 studies, proposes a three-level framework of family risk: system (socioeconomic status, family dysfunction), dyadic (marital conflict, parent-child interaction) and individual (parent and child factors).; Argues that prevention and intervention should address familial risk at multiple levels. | quotes: "the individual level that is affected by parent and child factors" (Third level of the family framework.) | "this three-level model emphasizes the necessity of focusing on familial risk factors at multiple levels" (Implication for prevention.)
- [P-9F8DBC9466] (2020) Assessing the Irritable and Defiant Dimensions of Youth Oppositional Behavior Using CBCL and YSR Items | disc=clinical_psychology | tier=mainstream_consensus | n=1030 | bps=(0.10/0.75/0.15) | findings: A correlated two-factor model of irritability and defiance fit well for parent and youth report in 1,030 clinically referred youths aged 6-15.; By parent report, irritability was associated with anxiety and depressive disorders, defiance with conduct disorder, and both with ODD.; Measurement invariance and scale consistency held for parent report but not consistently for youth report. | quotes: "Results also provide further support for a two subdimension model of oppositional defiant disorder symptoms that includes irritability and defiance." (Dimensional structure.) | "Adequate measurement invariance and scale consistency was consistently found for parent-report but not youth-report." (Informant limitation.)
- [P-8F3BF89710] (2021) Inhibitory Control Deficits in Children with Oppositional Defiant Disorder and Conduct Disorder Compared to Attention De | disc=cognitive_psychology | tier=active_debate | n=N/A | bps=(0.40/0.55/0.05) | findings: Across 25 studies, children with ODD/CD had more inhibitory control difficulty than healthy controls (g = -0.58, p < .001), which the authors describe as a small effect.; Comparisons between clinical groups suggested the effect may be due to ADHD symptoms, and the authors favour considering a dimensional approach to ODD/CD and ADHD. | quotes: "comparisons between clinical groups suggested this effect may be due to ADHD symptomatology present in each group" (ADHD confounding.) | "a dimensional approach to understanding ODD/CD and ADHD may be more useful to consider in future diagnostic criteria" (Nosological implication.)
- [P-B419F7DDF1] (2023) Oppositional defiant disorder | disc=developmental_psychology | tier=mainstream_consensus | n=N/A | bps=(0.35/0.35/0.30) | findings: Population prevalence is put at about 3 to 5%, with onset typically before age 8 and higher prevalence reported in males, particularly before adolescence.; No single risk factor accounts for ODD; it seems to arise from interacting genetic and environmental factors and to be maintained partly through social relationships.; Relatively brief parenting interventions are reported to produce large treatment effects in early childhood. | quotes: "relatively brief parenting interventions produce large sized treatment effects in early childhood" (Treatment effectiveness.) | "No single risk factor accounts for ODD. The development of this disorder seems to arise from the interaction of genetic and environmental factors" (Multifactorial aetiology.)
- [P-D7CD3B1EA9] (2016) Interpreting defiant behavior in children: Constructs, norms, and intersectionalities | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.00/0.20/0.80) | findings: Examines the constructs and norms through which children's defiance is read as disorder.; Gives particular attention to how race and gender intersect in interpretations of Black children's behaviour. | quotes: "Examines the constructs and norms through which children's defiance is read as disorder." (Normative basis of the diagnosis. [Quoted text is the scout's summary in the packet, not t)
- [P-971C295D7C] (2014) Oppositional Defiant Disorder: Cultural Factors That Influence Interpretations of Defiant Behavior and Their Social and  | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.00/0.20/0.80) | findings: Addresses how cultural factors shape whether behaviour is interpreted as defiant, and the social and scientific consequences. The packet holds citation-level information only; the abstract was not read, so no result is available. | quotes: "Addresses how cultural factors shape whether behaviour is interpreted as defiant" (Topic of the chapter; citation-level only. [Quoted text is the scout's summary in the pack)
- [P-3394B1A446] (2025) There Are No Bad Kids: An Antiracist Approach to Oppositional Defiant Disorder | disc=critical_psychiatry | tier=heterodox_minority | n=N/A | bps=(0.00/0.20/0.80) | findings: Connects overdiagnosis of ODD in minoritised children to racism within mental health care.; Reframes aggression and defiance as possible adaptations and proposes an antiracist approach to practice. | quotes: "Connects ODD overdiagnosis in minoritised children to racism within mental health care." (Link between diagnosis and racism. [Quoted text is the scout's summary in the packet, not )
- [P-134C5CA07B] (2025) Oppositional Defiant Disorder is the 21st Century Version of Drapetomania: Diagnostic Condemnation in Child Mental Healt | disc=critical_psychiatry | tier=heterodox_minority | n=N/A | bps=(0.00/0.10/0.90) | findings: Compares ODD to the discredited historical diagnosis of drapetomania and contends that it pathologises the children it claims to help.; Argues that the label is ascribed disproportionately to Black, Hispanic and Indigenous children. | quotes: "it labels defiance and resistance ascribed disproportionately to Black, Hispanic and Indigenous children, pathologising those it claims to help" (Core critical claim. [Quoted text is the scout's summary in the packet, not the authors' o)
- [P-96687996B3] (2022) Debate: Oppositional defiant disorder is a real disorder | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.40/0.35/0.25) | findings: Argues that ODD is a valid disorder because prevalence is very low and stable over development, impairment occurs across contexts and later psychopathology risk is raised.; Rejects the view that ODD is merely the product of bad parenting, citing evidence for a variety of factors including genetic and neurobiological ones.; Distinguishes ODD from conduct disorder, which involves aggression, violations of laws or status offences and psychopathic features. | quotes: "suggests that ODD does not erroneously medicalize normative childhood behavior" (Reply to the medicalisation critique.) | "Minimizing and mischaracterizing ODD increases the likelihood that families who are suffering may not seek the treatment that they need." (Claimed harm of dismissing the diagnosis.)
- [P-F62B2E8D26] (2019) Unconscious Bias and the Diagnosis of Disruptive Behavior Disorders and ADHD in African American and Hispanic Youth | disc=public_health | abstract: Reviews evidence that ethnic and racial minority youth receive disruptive behaviour diagnoses more often than non-Hispanic white youth and ADHD diagnoses less often. Considers the role of unconscious clinician bias.
- [P-FBB6EDC6AF] (2017) Oppositional Defiant Disorder dimensions: genetic influences and risk for later psychopathology | disc=genetics | tier=mainstream_consensus | n=2450 | bps=(0.70/0.20/0.10) | findings: In 1,225 twin pairs assessed at 11 and 17, irritability uniquely predicted internalising problems, while headstrong/hurtful symptoms uniquely predicted substance use symptoms.; Shared genetic influences accounted for the links to later psychopathology. | quotes: "Shared genetic influences accounted for links to later psychopathology." (Twin-model result. [Quoted text is the scout's summary in the packet, not the authors' own)
- [P-A4AA3B0C89] (2016) Gene-set and multivariate genome-wide association analysis of oppositional defiant behavior subtypes in attention-defici | disc=genetics | tier=active_debate | n=N/A | bps=(0.90/0.05/0.05) | findings: Tests candidate polymorphisms and genome-wide associations for irritable and defiant/vindictive dimensions in young people with ADHD; the source text states no result.; The ADHD-ascertained sample limits generalisation to ODD without ADHD. | quotes: "The ADHD-ascertained sample limits generalisation to ODD without ADHD." (Generalisability caveat. [Quoted text is the scout's summary in the packet, not the author)
- [P-8E8B288E2B] (2012) The neurobiology of oppositional defiant disorder and conduct disorder: Altered functioning in three mental domains | disc=neuroscience | tier=active_debate | n=N/A | bps=(0.75/0.20/0.05) | findings: Organises neurobiological findings in ODD and CD around punishment processing, reward processing and cognitive control.; Argues that the two disorders should be studied separately and that symptom heterogeneity within each needs attention. | quotes: "the two disorders should be studied separately and that symptom heterogeneity within each needs attention" (Nosological recommendation. [Quoted text is the scout's summary in the packet, not the aut)
- [P-B6795154B5] (2015) Canadian Guidelines on Pharmacotherapy for Disruptive and Aggressive Behaviour in Children and Adolescents with Attentio | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.80/0.10/0.10) | findings: The guideline strongly favours psychostimulants where ADHD is present.; Risperidone receives only conditional support because moderate-to-large benefit is offset by major adverse effects. | quotes: "Gives only conditional support to risperidone because moderate-to-large benefit is offset by major adverse effects." (Risk-benefit judgement. [Quoted text is the scout's summary in the packet, not the authors)
- [P-C5008A3729] (2020) “Since his birth, I’ve always been old” the experience of being parents to children displaying disruptive behavior probl | disc=lived_experience | abstract: Interviews 19 parents of children aged 3 to 8 about everyday family life. Highlights parental vulnerability, isolation and helplessness, and the need to address parents' own mental health.
- [P-EBC8F1F3F7] (2016) Oppositional defiant disorder dimensions and subtypes among detained male adolescent offenders | disc=bioethics_law | tier=active_debate | n=N/A | bps=(0.20/0.45/0.35) | findings: Brings ODD's dimensional structure into the juvenile justice setting. The packet holds citation-level information only; the abstract was not read, so no result is available. | quotes: "Brings ODD's dimensional structure into the juvenile justice setting." (Topic of the paper; citation-level only. [Quoted text is the scout's summary in the packet)
- [P-7ED2AD7DDE] (2009) Latino Parents' Perceptions of, and Response to, Child Attention Deficit/Hyperactivity Disorder and Oppositional Defiant | disc=anthropology | tier=mainstream_consensus | n=N/A | bps=(0.10/0.35/0.55) | findings: Latino mothers' understanding of DSM-IV ADHD and ODD symptoms was largely consistent with the clinical disorders.; Uses an ecological perspective to inform service engagement. | quotes: "Latino mothers' understanding of DSM-IV symptoms was largely consistent with the clinical disorders" (Cross-cultural concordance. [Quoted text is the scout's summary in the packet, not the aut)
- [P-1B988636C4] (2020) Contributing factors of oppositional defiant disorder: qualitative research | disc=anthropology | tier=active_debate | n=N/A | bps=(0.10/0.35/0.55) | findings: A grounded theory study with parents of children aged 6 to 12 with ODD in Isfahan sought contributing factors; the source text does not state which factors were found or the sample size. | quotes: "Uses grounded theory with parents of children aged 6 to 12 with ODD in Isfahan to identify contributing factors." (Design and setting. [Quoted text is the scout's summary in the packet, not the authors' ow)

## Executive Hub Draft To Audit
### Overview
Oppositional Defiant Disorder (ODD) has a large empirical literature and an unusually sharp dispute over what the diagnosis means. This review surveyed 295 papers and deep-extracted 44. The corpus-derived Validity Index is 68.4 and the corpus-derived Controversy Index is 85.6; both describe this literature and are not measures of whether ODD is real. In a US survey of 3,199 adults, estimated lifetime prevalence was 10.2%, and ODD predicted later disorders even after conduct disorder was controlled for, although onset was recalled in adulthood [P-5A70FAA51E]. A recent primer puts population prevalence at about 3 to 5% [P-B419F7DDF1].

The strongest nosological finding is that ODD is not one thing. Among 18,415 young people, irritability was the only oppositional dimension to predict emotional disorders, while the headstrong dimension was most strongly associated with ADHD [P-2375E79096]. A twin study likewise found genetic influences partly shared across dimensions and partly specific to irritability or defiance [P-0EA2B5A527]. Boundaries remain disputed. A meta-analysis suggested that inhibitory control problems in ODD and conduct disorder may be due to ADHD symptoms [P-8F3BF89710], and irritability itself appears to be transdiagnostic [P-61564FC4DF].

Across the 44 deep-extracted papers, framing averages 32.6% biological, 37.8% psychological and 29.6% social. The apparent balance conceals a split between the 17 biological-approach papers (53.2% biological) and the 5 philosophical and critical papers (73.0% social). Interdisciplinary Cohesion is 66.9, with citations flowing chiefly towards psychiatry. Family research links ODD to persistent maternal depressive symptoms [P-4A39C9EAE4] and clinical work links it to a history of maltreatment [P-57EA5B0491]; both associations are observational and do not establish cause.

The sharpest conflict concerns race and social norms. Burke and colleagues defend ODD as a real disorder that does not medicalise normal childhood behaviour [P-96687996B3]. Legha argues that its overdiagnosis in minoritised children is connected to racism in mental health care [P-3394B1A446], and Potter asks through which norms a child's defiance comes to be read as disorder [P-D7CD3B1EA9]. A review of unconscious bias reports that ethnic and racial minority youth receive disruptive behaviour diagnoses more often than non-Hispanic white youth, and ADHD diagnoses less often [P-F62B2E8D26].

Treatment evidence favours family-based approaches: parenting interventions are reported to have large effects in early childhood [P-B419F7DDF1], and a cluster randomised trial of 636 children supported multiple family groups [P-B998D40C44]. Of the 267 papers with known geography, however, 90.3% come from WEIRD institutions, and children's own accounts of the diagnosis are missing from this evidence.

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): The corpus-derived Validity Index is 68.4. Support comes from predictive evidence: ODD predicted later secondary disorders after controlling for conduct disorder in 3,199 adults reporting retrospectively [P-5A70FAA51E], and ODD symptoms predicted later criminal charges in 1,517 boys, although conduct disorder symptoms were the more robust predictor of antisocial outcomes [P-59C7AF1D67]. A narrative review regards ODD as distinct from related externalising disorders [P-5A9C07C04B]. ['P-5A70FAA51E', 'P-59C7AF1D67', 'P-5A9C07C04B']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): The corpus-derived Controversy Index is 85.6. Burke and colleagues hold that ODD does not erroneously medicalise normal behaviour and that dismissing it may keep suffering families from treatment [P-96687996B3]. Legha contends the opposite, comparing the diagnosis to drapetomania in a preprint [P-134C5CA07B], while Potter examines the norms through which defiance is read as disorder [P-D7CD3B1EA9]. ['P-96687996B3', 'P-134C5CA07B', 'P-D7CD3B1EA9']
- **biopsychosocial_balance** (Biopsychosocial Balance): The 44 deep-extracted papers average 32.6% biological, 37.8% psychological and 29.6% social framing, which describes the literature selected, not the causes of ODD. A primer concludes that no single risk factor accounts for ODD and that genetic and environmental factors interact [P-B419F7DDF1]. A review of 62 studies orders family risk at system, dyadic and individual levels [P-B772DA7E9A], while persistent maternal depressive symptoms showed a strong but observational association (AOR 3.59, 95% CI 1.98–6.52) [P-4A39C9EAE4]. ['P-B419F7DDF1', 'P-B772DA7E9A', 'P-4A39C9EAE4']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): The historical record is thin: the corpus holds no history-of-psychiatry paper, and surveyed works span only 1990 to 2025. Within that window, a review in 2000 found the ODD and conduct disorder symptoms distinguishable but the place of aggression controversial [P-80EE07E4BD]. Later work moved towards dimensions of oppositionality [P-2375E79096] and support for ICD-11 subtyping [P-0EA2B5A527]. ['P-80EE07E4BD', 'P-2375E79096', 'P-0EA2B5A527']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): Interdisciplinary Cohesion is 66.9, but cohesion between the four broad approaches is only 46.6. ADHD is the main clinical interface: ODD was its most common comorbid disorder, at 34.7% across a meta-analysis of 39,894 young people [P-C656DA404E]. Trauma is another, since ODD remained associated with PTSD hyperarousal symptoms after overlapping symptoms were controlled for [P-57EA5B0491]; sleep problems also predicted, and were predicted by, a cluster including ODD [P-53638A0F83]. ['P-C656DA404E', 'P-57EA5B0491', 'P-53638A0F83']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 29 were coded mainstream consensus, 12 active debate and 3 heterodox minority; none was coded fringe. Two heterodox papers offer an antiracist critique of the diagnosis [P-3394B1A446] [P-134C5CA07B]. The third is a study protocol on medicinal cannabis in patients with ADHD and ODD features, which reports no results and itself acknowledges the lack of evidence for cannabis in ADHD [P-FF52894C6F]. ['P-3394B1A446', 'P-134C5CA07B', 'P-FF52894C6F']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): Irritability and defiance are related but separable: by parent report, irritability was associated with anxiety and depressive disorders and defiance with conduct disorder in 1,030 referred youths [P-9F8DBC9466]. Classification rules matter too, because age trends in ODD depended heavily on how overlap with conduct disorder was handled [P-43EB33E4C4]. In a vignette study of 196 clinicians, ICD-11 gave more accurate identification of severe irritability than ICD-10 or DSM-5 [P-549C7E634A]. ['P-9F8DBC9466', 'P-43EB33E4C4', 'P-549C7E634A']
- **evidence_quality_replication** (Evidence Quality & Replication Health): Only 5 of the 44 deep-extracted papers were read in full text; 24 report a usable sample size (median 1468). Many findings pool ODD with conduct disorder, as in the main imaging meta-analysis, so they cannot be assigned to ODD alone [P-08974AD612]. Informants also disagree: measurement was consistent for parent report but not for youth report [P-9F8DBC9466]. ['P-08974AD612', 'P-9F8DBC9466']
- **treatment_landscape** (Treatment & Intervention Landscape): Relatively brief parenting interventions are reported to give large effects in early childhood [P-B419F7DDF1], and a cluster randomised trial found multiple family groups reduced ODD scores relative to usual care, using caregiver ratings [P-B998D40C44]. Access is unequal: low socioeconomic status and minority membership were associated with not completing parent training in 86 families [P-9EEA1A5199]. Canadian guidelines favour psychostimulants where ADHD is present and support risperidone only conditionally because of major adverse effects [P-B6795154B5]. ['P-B419F7DDF1', 'P-B998D40C44', 'P-9EEA1A5199', 'P-B6795154B5']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): Of the 267 papers with known geography, 90.3% are from WEIRD institutions. A review reports that ethnic and racial minority youth receive disruptive behaviour diagnoses more often than non-Hispanic white youth [P-F62B2E8D26]. Other findings suggest some cross-cultural recognisability: Latino mothers' understanding of ODD symptoms was largely consistent with the clinical disorder [P-7ED2AD7DDE], and anger was the most central symptom in a Malaysian community sample [P-0033D18F23]. ['P-F62B2E8D26', 'P-7ED2AD7DDE', 'P-0033D18F23']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): First-person evidence is almost absent, with one lived-experience paper surveyed and none among the 44 deep-extracted. That paper interviewed 19 parents, who described vulnerability, isolation and helplessness [P-C5008A3729]. No catalogue paper presents children's own account of being diagnosed, a serious omission given the claim that their defiance may be an adaptation to circumstances [P-3394B1A446]. ['P-C5008A3729', 'P-3394B1A446']

### Discipline Perspectives
- **psychiatry**: Psychiatry treats ODD as a disorder of irritable mood and defiance with impairment across contexts, and defends it against the charge of medicalising normal behaviour [P-96687996B3]. Its main work has been separating ODD from conduct disorder [P-80EE07E4BD]. (104 surveyed; 9 deep-extracted: 32.7% bio, 44.0% psycho, 23.3% social.) | Methods: Population and clinic cohorts, structured diagnosis, narrative review and vignette-based field studies. | Blind spots: Diagnosis locates the problem in the child, so the conduct of the adults who report defiance is seldom examined. Trauma can be missed unless it is screened for [P-57EA5B0491].
- **neuroscience**: Neuroscience links ODD and conduct disorder to altered punishment processing, reward processing and cognitive control [P-8E8B288E2B]. Imaging meta-analysis reports smaller structures and lower activity in mainly 'hot' executive areas [P-08974AD612]. (16 surveyed; 2 deep-extracted: 82.5% bio, 15.0% psycho, 2.5% social.) | Methods: Structural and functional MRI, meta-analysis and neurobiological review. | Blind spots: Pooling ODD with conduct disorder hides whether either has its own profile. Group imaging cannot show whether differences precede adversity or follow it.
- **genetics**: Genetics uses twins to ask whether ODD's dimensions have separate roots, finding influences both shared and specific [P-0EA2B5A527]. Irritability uniquely predicted internalising problems, with shared genetic influences accounting for links to later psychopathology [P-FBB6EDC6AF]. (11 surveyed; 3 deep-extracted: 76.7% bio, 16.7% psycho, 6.6% social.) | Methods: Twin modelling and genome-wide association analysis. | Blind spots: Heritability says nothing about why particular children are referred or labelled. A genome-wide study used an ADHD-ascertained sample, which limits its bearing on ODD without ADHD [P-A4AA3B0C89].
- **psychopharmacology**: Psychopharmacology approaches ODD mostly as a target alongside ADHD, with guidelines strongly favouring psychostimulants when ADHD is present [P-B6795154B5]. In secondary analyses of the MTA trial, success defined by low ADHD and ODD symptoms was 68% for combined treatment and 56% for medication management [P-E3B99861FE]. (12 surveyed; 3 deep-extracted: 71.7% bio, 21.7% psycho, 6.6% social.) | Methods: Randomised trials, symptom ratings and clinical guidelines. | Blind spots: Results from children with ADHD may not apply to ODD alone. Reduced defiance on a rating scale does not reveal what the child was reacting to.
- **clinical_psychology**: Clinical psychology measures ODD as correlated dimensions of irritability and defiance [P-9F8DBC9466]. It increasingly regards irritability as transdiagnostic emotion dysregulation [P-61564FC4DF]. (24 surveyed; 3 deep-extracted: 15.0% bio, 73.3% psycho, 11.7% social.) | Methods: Factor analysis, network analysis, rating scales and meta-analysis. | Blind spots: Scales take the adult's judgement of defiance as data, not as something to explain. A symptom's centrality in a network does not show that it causes the others.
- **cognitive_psychology**: Cognitive psychology looks for control deficits underlying disruptive behaviour. Children with ODD or conduct disorder showed more inhibitory difficulty than healthy controls (g = -0.58), but the effect may be due to ADHD symptoms [P-8F3BF89710]. (12 surveyed; 3 deep-extracted: 43.3% bio, 51.7% psycho, 5.0% social.) | Methods: Laboratory tasks, case-control comparison and meta-analysis. | Blind spots: Two of its three extracted papers are primarily about ADHD, so ODD-specific cognition is little studied here [P-1763D9C369] [P-C41A18861C]. Laboratory tasks remove the relationships in which defiance occurs.
- **developmental_psychology**: Developmental psychology studies ODD as a pattern unfolding between child and caregivers: maternal positive regard predicted a decrease in ODD symptoms from preschool to school age [P-5DB74C2C6C]. Ratings become mainly trait-like after school entry [P-47EE0FBB93]. (37 surveyed; 5 deep-extracted: 20.0% bio, 49.0% psycho, 31.0% social.) | Methods: Longitudinal cohorts, parent ratings and parenting intervention studies. | Blind spots: Stable parent ratings may partly reflect a stable rater or setting. A focus on parenting can overlook poverty and discrimination, though these shape who completes treatment [P-9EEA1A5199].
- **epidemiology**: Epidemiology counts ODD and traces its companions, finding that 92.4% of those with lifetime ODD met criteria for at least one other lifetime disorder [P-5A70FAA51E]. It also shows that apparent age trends depend on diagnostic rules [P-43EB33E4C4]. (59 surveyed; 7 deep-extracted: 30.1% bio, 34.0% psycho, 35.9% social.) | Methods: National surveys, birth and school cohorts and meta-analysis of comorbidity. | Blind spots: Surveys inherit the diagnostic criteria and cannot test whether they are fair. Exposure findings, such as those on screen time, are observational [P-A00A3C34C0].
- **public_health**: Public health places ODD within families and communities, organising risk at system, dyadic and individual levels [P-B772DA7E9A]. It tests group interventions delivered by parent peers and community health workers [P-B998D40C44]. (8 surveyed; 2 deep-extracted: 2.5% bio, 40.0% psycho, 57.5% social.) | Methods: Cluster randomised trials and systematic review. | Blind spots: Screening-positive samples are not confirmed diagnoses. A family-risk framework can underplay clinician bias, which a further catalogue review addresses [P-F62B2E8D26].
- **anthropology**: Culturally focused studies ask how parents understand defiance. Latino mothers' understanding was largely consistent with clinical definitions [P-7ED2AD7DDE], while a grounded theory study sought parents' views of contributing factors in Isfahan [P-1B988636C4]. (3 surveyed; 2 deep-extracted: 10.0% bio, 35.0% psycho, 55.0% social.) | Methods: Qualitative interviews and grounded theory with parents. | Blind spots: Asking parents about DSM symptoms may presuppose the category. The available text for the Isfahan study does not state which factors were found.
- **philosophy_of_psychiatry**: Potter's work examines the constructs and norms by which children's defiance is read as disorder, attending to race and gender [P-D7CD3B1EA9]. A related chapter, known here only at citation level, addresses cultural influences on that reading [P-971C295D7C]. (3 surveyed; 2 deep-extracted: 0.0% bio, 20.0% psycho, 80.0% social.) | Methods: Conceptual and normative analysis. | Blind spots: It does not estimate how often misreading occurs or who benefits from treatment. Both extracted works are by one author.
- **critical_psychiatry**: Critical psychiatry argues that aggression and defiance in minoritised children may be adaptations and that overdiagnosis is connected to racism in care [P-3394B1A446]. (2 surveyed; 2 deep-extracted: 0.0% bio, 15.0% psycho, 85.0% social.) | Methods: Conceptual critique, historical analogy and antiracist practice proposals. | Blind spots: It says less about children whose impairment persists across settings. Both papers are by one author and one is a preprint [P-134C5CA07B]; the corpus also has no phenomenology or history paper and only one each in sociology and lived experience.

### Theory Comparisons
- **ODD as a valid, distinct disorder** [mainstream_consensus]: ODD is a real disorder with low and developmentally stable prevalence, impairment across contexts and risk of later psychopathology [P-96687996B3]. | Evidence: Supported by prediction of secondary disorders beyond conduct disorder [P-5A70FAA51E]. Heavy comorbidity and retrospective onset reports limit the inference. | Mainstream: This is the prevailing view, although symptom threshold and dimensional versus categorical definition remain debated [P-5A9C07C04B].
- **Irritable and defiant dimensions** [mainstream_consensus]: ODD contains separable dimensions: irritability leads towards depression and anxiety, and defiance towards antisocial outcomes [P-0EA2B5A527]. | Evidence: Supported in 18,415 young people, though with cross-sectional data [P-2375E79096], and in a twin study assessed at 11 and 17 [P-FBB6EDC6AF]. | Mainstream: Taken up in ICD-11 subtyping; ICD-11 also outperformed ICD-10 and DSM-5 for severe irritability in clinicians rating vignettes [P-549C7E634A].
- **Family and social-interactional model** [mainstream_consensus]: ODD arises from interacting genetic and environmental factors and is partly maintained through social relationships [P-B419F7DDF1]. | Evidence: A review of 62 studies supports family risk at several levels [P-B772DA7E9A], and positive regard predicted declining ODD symptoms in 138 children [P-5DB74C2C6C]. Most risk evidence is observational. | Mainstream: Widely accepted as the basis for parenting interventions, while defenders of the diagnosis reject the idea that ODD is merely the product of bad parenting [P-96687996B3].
- **Trauma-related defiance** [active_debate]: Some oppositional behaviour is bound up with maltreatment and post-traumatic hyperarousal, so screening for trauma matters [P-57EA5B0491]. | Evidence: One retrospective case-control study of child psychiatric outpatients found the association after controlling for overlapping symptoms. It cannot show that trauma caused ODD. | Mainstream: Compatible with mainstream multifactorial accounts, but only this one extracted paper tests it directly.
- **Shared externalising liability with ADHD** [active_debate]: Cognitive deficits attributed to ODD and conduct disorder may be due to ADHD symptoms, favouring a dimensional approach [P-8F3BF89710]. | Evidence: Based on a meta-analysis of 25 studies. Imaging evidence points the other way in part, reporting amygdala abnormalities specific to ODD and conduct disorder compared with ADHD [P-08974AD612]. | Mainstream: Unresolved; some argue instead for studying ODD and conduct disorder separately [P-8E8B288E2B].
- **Antiracist critique of the diagnosis** [heterodox_minority]: ODD can recast understandable defiance by racially minoritised children as disorder, and is ascribed disproportionately to Black, Hispanic and Indigenous children [P-134C5CA07B]. | Evidence: Unequal diagnosis is supported by a review of racial and ethnic disparities [P-F62B2E8D26]. The comparison with drapetomania is a conceptual argument made in a preprint, and disparity alone does not show that the category is invalid. | Mainstream: Defenders reply that ODD does not medicalise normative behaviour and that dismissing it may deter families from seeking treatment [P-96687996B3].
