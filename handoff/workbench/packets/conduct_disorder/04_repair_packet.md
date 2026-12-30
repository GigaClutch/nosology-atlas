# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`conduct_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/conduct_disorder/04_hub_revised.json`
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
      "module_id": "evidence_quality_replication",
      "claim": "A meta-analysis of 50 studies pooled prevalence at 8% (CI 7–9%), yet two diagnostic interviews gave 0.4% and 0.7% while a screening questionnaire gave 10% to 16% [P-E11EF16867].",
      "cited_paper_id": "P-E11EF16867",
      "verdict": "supported",
      "note": "All figures match the digest, and the measurement effect is the paper's main lesson. The draft rightly refuses to treat the pooled 8% as a stable estimate."
    },
    {
      "module_id": "validity_state_of_research",
      "claim": "Conceptual validity is weaker, since an analysis using harmful dysfunction criteria judged the basis for assuming disorder to be pragmatic rather than scientific [P-1AC4FF266F], and a 2008 review found little evidence precise enough to justify changing the diagnosis [P-2E14128756].",
      "cited_paper_id": "P-2E14128756",
      "verdict": "overstated",
      "note": "The first half is supported. The second is reported accurately but used wrongly: the 2008 review judged the evidence for proposed revisions too thin, which argues for caution about altering the criteria and does not show that the diagnosis is conceptually weak."
    },
    {
      "module_id": "lived_experience_epistemic",
      "claim": "Direct testimony is scarce. In one thesis, participants often portrayed bad behaviour as adaptive and purposive [P-AD11AF4AB1].",
      "cited_paper_id": "P-AD11AF4AB1",
      "verdict": "overstated",
      "note": "The digest does not say who the participants were (young people, parents or professionals), nor how many. Placing the line under 'direct testimony' implies that young people with the diagnosis were speaking, which cannot be verified."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "In British Columbia, diagnosed CD at age 6–12 was 2.72% in first-generation immigrants and 7.03% in nonimmigrants, a gap that may partly reflect cultural differences and barriers to services [P-4F7EDF02CA].",
      "cited_paper_id": "P-4F7EDF02CA",
      "verdict": "supported",
      "note": "Figures, age band and the cautious explanation match. The draft correctly calls these diagnosed rates and not true prevalence."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "Group parent-child therapy was reported as not inferior to the individual format in 81 families, without an untreated comparison [P-5D3BA1AEF2].",
      "cited_paper_id": "P-5D3BA1AEF2",
      "verdict": "partially_supported",
      "note": "The result and the missing untreated comparison match. The draft does not say that the children were aged 3 to 6 and diagnosed with ODD or CD, so the trial cannot be read as evidence for CD specifically or for older children."
    },
    {
      "module_id": "biopsychosocial_balance",
      "claim": "in British twins, maltreatment raised the risk of conduct problems most among children at high genetic risk [P-66549501EA]",
      "cited_paper_id": "P-66549501EA",
      "verdict": "supported",
      "note": "Matches the reported interaction: a 24% increase in the probability of diagnosis at high genetic risk against 2% at low risk, in 1,116 twin pairs aged 5. Giving those figures would make the claim more useful."
    },
    {
      "module_id": "mainstream_vs_fringe",
      "claim": "97.88% accuracy came from 123 children validated on the same dataset, and its authors say larger data are needed before clinical use [P-393010D40D]",
      "cited_paper_id": "P-393010D40D",
      "verdict": "supported",
      "note": "Accuracy, sample size, same-dataset validation and the authors' caution all match. This is appropriate scepticism towards a biomedical claim."
    },
    {
      "module_id": "controversy_fault_lines",
      "claim": "Mainstream research cites heritability and brain differences in support of the diagnosis, while psychiatrists interviewed still regarded the construct as controversial [P-475F43D6E0].",
      "cited_paper_id": "P-475F43D6E0",
      "verdict": "partially_supported",
      "note": "The second half is supported. The first half has no citation, and no digest entry says that heritability or imaging findings are offered as proof that CD is a valid disorder; it attributes an argument to mainstream researchers that the packet does not show them making."
    }
  ],
  "disciplinary_balance_score": 78,
  "disciplinary_balance_note": "History, philosophy, sociology and diagnostic bias are used in substance, and the thin humanities coverage is partly disclosed. However, the extracted phenomenology, anthropology and lived-experience papers get no perspective and no explanation, the demographic section omits the large sex difference, and juvenile justice is named in the first sentence and then dropped.",
  "fringe_fairness_score": 86,
  "fringe_fairness_note": "The harmful-dysfunction and adaptation critiques are stated fairly, with their limits, and the adaptation theory is properly marked as a minority view resting on one thesis. The mainstream reply to the philosophical critique is asserted without a source.",
  "tier_consistency_score": 81,
  "tier_consistency_note": "All metrics I checked match the analytics, and prevalence figures from different sources are kept distinct and attributed. The weak points are inferential: a 2008 review is used for a conclusion it does not reach, and unidentified thesis participants are treated as direct testimony.",
  "flagged_caveats": [
    "Overstated claim, validity_state_of_research. Replace 'Conceptual validity is weaker, since an analysis using harmful dysfunction criteria judged the basis for assuming disorder to be pragmatic rather than scientific [P-1AC4FF266F], and a 2008 review found little evidence precise enough to justify changing the diagnosis [P-2E14128756].' with 'Conceptual validity is disputed: an analysis using harmful dysfunction criteria judged the basis for assuming disorder to be pragmatic rather than scientific [P-1AC4FF266F]. Separately, a 2008 review judged that the evidence for proposed changes to the diagnosis was too thin to justify altering it [P-2E14128756].'",
    "Overstated claim, lived_experience_epistemic. Replace 'Direct testimony is scarce. In one thesis, participants often portrayed bad behaviour as adaptive and purposive [P-AD11AF4AB1].' with 'Testimony from young people with the diagnosis could not be confirmed in this corpus. In one thesis, participants, whose identity and number are not given in the available text, often portrayed bad behaviour as adaptive and purposive [P-AD11AF4AB1].'",
    "Partially supported claim, harmful dysfunction theory. Replace 'Mainstream research cites heritability and brain differences in support of the diagnosis, while psychiatrists interviewed still regarded the construct as controversial [P-475F43D6E0].' with 'Clinical reviews continue to treat CD as a disorder with genetic and environmental causes [P-F49DDC1F57], while psychiatrists interviewed regarded the construct as controversial [P-475F43D6E0].'",
    "Partially supported claim, treatment_landscape. Replace 'Group parent-child therapy was reported as not inferior to the individual format in 81 families, without an untreated comparison [P-5D3BA1AEF2].' with 'Group parent-child therapy was reported as not inferior to the individual format in 81 families of children aged 3 to 6 with ODD or CD, without an untreated comparison [P-5D3BA1AEF2].'",
    "Missing sex difference in cross_cultural_demographic. The digest gives lifetime prevalence of 12.0% in males and 7.1% in females [P-8F1F934B73], pooled child prevalence of 11% and 7% [P-E11EF16867], and twice the prevalence in males [P-F49DDC1F57]. The draft reports only that emotional impairments are similar in boys and girls, which could mislead.",
    "Juvenile justice: the overview says CD sits where psychiatry, schooling and juvenile justice meet, but nothing follows. Add that worse mental health and juvenile justice outcomes after diagnosis have been described [P-CD38AA2B03], or drop the framing.",
    "Predictive validity: CD criteria include antisocial behaviour, so prediction of later antisocial outcomes [P-59C7AF1D67] is partly built in. The draft calls this the main strength without saying so, and the sample was boys only.",
    "Risperidone: the evidence concerns disruptive behaviour disorders broadly, and the moderate-to-large effect applies to youth with subaverage IQ [P-138C5A9515]. The overview and treatment_landscape should not present it as evidence for CD in general.",
    "No perspective is given for phenomenology, anthropology or lived experience although one paper from each was extracted; state this and the reason. The parent interviews [P-4F75EF0283] are not first-person accounts of having the diagnosis.",
    "Several extracted papers say little or nothing about CD itself: P-89B6E43034 is a depression trial with no CD result, P-847D72D786 gives no CD prevalence, and P-26B3E82395 and P-5610FE8BD8 are primarily about ADHD. Note this beside the BPS split and the median sample size."
  ],
  "limitations": [
    "The sociological, historical, philosophical, anthropological and phenomenological entries rest on scout-written summaries, so the critical positions were checked only against second-hand descriptions.",
    "P-8230FA88FD and P-E0861C907D are citation-level only, and P-8CE046FB97 was cited but not deep-extracted.",
    "Only 4 of the 44 extracted papers were read in full text.",
    "92.6% of papers with known geography are from WEIRD institutions; there is no critical psychiatry paper, and the single bioethics and law paper was not extracted.",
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
  "overview_md": "Conduct Disorder (CD) sits where child psychiatry, schooling and juvenile justice meet. This review surveyed 293 papers and deep-extracted 44. The corpus-derived Validity Index is 65.8 and the corpus-derived Controversy Index is 82.6; both describe this literature and are not measures of biological truth. Even basic frequency is unsettled. A meta-analysis of 50 studies pooled prevalence at 8% (CI 7–9%), yet two diagnostic interviews gave 0.4% and 0.7% while a screening questionnaire gave 10% to 16% [P-E11EF16867]. A leading primer puts the figure at about 3% of school-aged children [P-F49DDC1F57].\n\nThe diagnosis does carry predictive information. In 1,517 boys, CD symptoms were the most robust predictor of future antisocial outcomes [P-59C7AF1D67]. It is also heterogeneous: latent class analysis of a US survey identified five subtypes, with greater severity linked to greater risk of later disorders [P-8F1F934B73]. Callous-unemotional traits occur in fewer than half of young people with CD and mark a subgroup with poorer prognosis [P-D397853111]. Their usefulness depends on who is asked, since between 10% and 50% of youth with CD would receive the specifier according to sample and informant [P-8F01B0AA91].\n\nAcross the 44 deep-extracted papers, framing averages 37.5% biological, 34.8% psychological and 27.7% social. The 15 biological-approach papers average 62.6% biological, while the 12 social-approach papers average 49.0% social. Interdisciplinary Cohesion is 70.0, though cohesion between the four broad approaches is lower at 47.5. The best integrative evidence crosses those lines: in British twins, maltreatment raised the risk of conduct problems most among children at high genetic risk [P-66549501EA]. In the largest imaging analysis here, brain differences were subtle, and people with lived experience were not involved [P-D9A11D466F].\n\nCritics question both the concept and its use. Richters and Cicchetti found the basis for calling these children disordered to be pragmatic rather than scientific, while insisting that the behaviour deserves serious attention [P-1AC4FF266F]. Historical work shows the category being shaped by assumptions about race, class and gender [P-179D5670BE]. Only 13 of 136 original research articles contained racial and ethnic data, and most of those showed Black children overrepresented [P-F6B1FD43C3].\n\nTreatment is primarily parent- or family-based [P-F49DDC1F57], with risperidone showing short-term benefit on low- to moderate-quality evidence and weight gain a concern [P-8CE046FB97]. Of the 258 papers with known geography, 92.6% come from WEIRD institutions, and young people's own voices are scarce.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "The corpus-derived Validity Index is 65.8. Predictive validity is the main strength: CD symptoms were the most robust predictor of later antisocial outcomes in 1,517 boys [P-59C7AF1D67]. Conceptual validity is weaker, since an analysis using harmful dysfunction criteria judged the basis for assuming disorder to be pragmatic rather than scientific [P-1AC4FF266F], and a 2008 review found little evidence precise enough to justify changing the diagnosis [P-2E14128756].",
      "citations": [
        "P-59C7AF1D67",
        "P-1AC4FF266F",
        "P-2E14128756"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "The corpus-derived Controversy Index is 82.6. One dispute is whether the criteria capture disorder at all; a sociological thesis concludes that they are over-inclusive and may miss positive functions of the behaviour [P-AD11AF4AB1]. Another concerns bias, with part of the high diagnosis rate among African American and Latino adolescents attributed to diagnostic bias [P-CD38AA2B03]. Psychiatrists themselves described the construct as controversial and reported conflict over blame and responsibility [P-475F43D6E0].",
      "citations": [
        "P-AD11AF4AB1",
        "P-CD38AA2B03",
        "P-475F43D6E0"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "The 44 deep-extracted papers average 37.5% biological, 34.8% psychological and 27.7% social framing, which describes the literature selected, not the causes of CD. Genes and environment appear intertwined: maltreatment had its strongest effect among twins at high genetic risk [P-66549501EA], and genetic predisposition also contributes to selection into higher-risk environments [P-534FC516A2]. Early harsh punishment predicted more adolescent CD symptoms in 753 participants [P-C9F8B123A8].",
      "citations": [
        "P-66549501EA",
        "P-534FC516A2",
        "P-C9F8B123A8"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "A history covering 1900 to 2013 shows the concept shaped by particular actors and by assumptions about race, class and gender [P-179D5670BE]. By 2000 a major review described CD as clearly heterogeneous, with its most useful subtypes unresolved [P-80EE07E4BD]. Debate over DSM-5 then considered several changes, including callous-unemotional traits [P-2E14128756], which were adopted under the wording 'with limited prosocial emotions' because the original term was considered potentially stigmatising [P-D397853111].",
      "citations": [
        "P-179D5670BE",
        "P-80EE07E4BD",
        "P-2E14128756",
        "P-D397853111"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "Interdisciplinary Cohesion is 70.0, but cohesion between the four broad approaches is 47.5. ADHD and oppositional defiant disorder often precede CD, yet most children with either do not develop it [P-D397853111]. Emotional disorders co-occur with CD far more than expected by chance [P-5541A9082A], and in a 20-year follow-up, depressed youths with CD had higher rates of drug misuse, alcoholism and antisocial personality disorder [P-1CEB2A7EAF].",
      "citations": [
        "P-D397853111",
        "P-5541A9082A",
        "P-1CEB2A7EAF"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 22 were coded mainstream consensus, 19 active debate and 3 historical; none was coded heterodox or fringe. Within one of those papers, however, the idea that conduct problems can be adaptive and purposive was classed as a minority theory [P-AD11AF4AB1]. Automated EEG diagnosis should be treated cautiously: 97.88% accuracy came from 123 children validated on the same dataset, and its authors say larger data are needed before clinical use [P-393010D40D].",
      "citations": [
        "P-AD11AF4AB1",
        "P-393010D40D"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "CD is not a single pattern: one survey identified five subtypes graded by severity [P-8F1F934B73]. The callous-unemotional specifier marks more aggression, but some youth without CD also cross its threshold (2%–7% in the community, 14%–32% in the clinic) [P-8F01B0AA91]. The onset distinction is also blurred, since both early-onset and adolescence-onset groups had facial expression recognition deficits, more marked in the early-onset group [P-E4249D22B1].",
      "citations": [
        "P-8F1F934B73",
        "P-8F01B0AA91",
        "P-E4249D22B1"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "Only 4 of the 44 deep-extracted papers were read in full text; 24 report a usable sample size (median 1382). Measurement tools explained near-total heterogeneity (I2 99.77%) in global prevalence [P-E11EF16867]. Biological evidence is similarly unsettled: candidate gene associations include failures to replicate and genome-wide findings await replication [P-534FC516A2], while cortical and subcortical differences across 15 cohorts were subtle [P-D9A11D466F].",
      "citations": [
        "P-E11EF16867",
        "P-534FC516A2",
        "P-D9A11D466F"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "Management is mainly parent- or family-based [P-F49DDC1F57]; in an earlier review of 82 controlled studies, both of the only two well-established treatments were parent-training programmes [P-A1CA73B10C]. Group parent-child therapy was reported as not inferior to the individual format in 81 families, without an untreated comparison [P-5D3BA1AEF2]. Risperidone has some short-term evidence, limited by low-to-moderate quality and weight gain [P-8CE046FB97]; mentalization-based treatment is still at the feasibility stage [P-77A44602B0].",
      "citations": [
        "P-F49DDC1F57",
        "P-A1CA73B10C",
        "P-5D3BA1AEF2",
        "P-8CE046FB97",
        "P-77A44602B0"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "Of the 258 papers with known geography, 92.6% are from WEIRD institutions. In British Columbia, diagnosed CD at age 6–12 was 2.72% in first-generation immigrants and 7.03% in nonimmigrants, a gap that may partly reflect cultural differences and barriers to services [P-4F7EDF02CA]. Only 13 of 136 original research articles contained racial and ethnic data, and few mentioned racism as a possible explanation for disparities [P-F6B1FD43C3]. Boys and girls with CD showed similar emotional impairments [P-36814B33EC].",
      "citations": [
        "P-4F7EDF02CA",
        "P-F6B1FD43C3",
        "P-36814B33EC"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "Direct testimony is scarce. In one thesis, participants often portrayed bad behaviour as adaptive and purposive [P-AD11AF4AB1]. Interviews with 42 parents called for interventions that include the child, a supportive school and a personal feel [P-4F75EF0283]. Psychiatrists described being overwhelmed and uncertain about cause [P-475F43D6E0], and the largest imaging study here did not involve people with lived experience [P-D9A11D466F].",
      "citations": [
        "P-AD11AF4AB1",
        "P-4F75EF0283",
        "P-475F43D6E0",
        "P-D9A11D466F"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry treats CD as a serious childhood disorder with mixed genetic and environmental causes, affecting about 3% of school-aged children [P-F49DDC1F57]. It has focused on subtyping, especially callous-unemotional traits [P-8F01B0AA91]. (103 surveyed; 7 deep-extracted: 44.3% bio, 34.3% psycho, 21.4% social.)",
      "primary_methods": "Diagnostic criteria, clinical and community samples, long-term follow-up and expert review.",
      "blind_spots": "Placing the disorder in the child can hide the contribution of poverty, policing and school exclusion. Psychiatrists' own doubts about the construct appear mainly in qualitative work outside this discipline [P-475F43D6E0].",
      "key_citations": [
        "P-F49DDC1F57",
        "P-8F01B0AA91",
        "P-475F43D6E0"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience describes altered punishment processing, reward processing and cognitive control [P-8E8B288E2B]. It also reports that amygdala responses to fear differ by level of callous-unemotional traits [P-035C1F141D]. (17 surveyed; 4 deep-extracted: 84.5% bio, 12.2% psycho, 3.3% social.)",
      "primary_methods": "Structural and functional MRI, EEG classification and multi-cohort analysis.",
      "blind_spots": "Cross-sectional imaging cannot separate cause from the effects of adversity. Average differences are subtle and cannot diagnose an individual [P-D9A11D466F].",
      "key_citations": [
        "P-8E8B288E2B",
        "P-035C1F141D",
        "P-D9A11D466F"
      ]
    },
    {
      "discipline": "genetics",
      "framing": "Genetics finds CD moderately heritable and stresses that genes and environments are linked [P-534FC516A2]. Twin work shows that maltreatment matters most where genetic risk is high [P-66549501EA]. (14 surveyed; 2 deep-extracted: 61.5% bio, 10.0% psycho, 28.5% social.)",
      "primary_methods": "Twin designs, linkage and genome-wide association studies.",
      "blind_spots": "Heritability does not show that a behaviour is a disorder. Candidate gene claims have failed to replicate in places, which the headline estimates can obscure.",
      "key_citations": [
        "P-534FC516A2",
        "P-66549501EA"
      ]
    },
    {
      "discipline": "psychopharmacology",
      "framing": "Psychopharmacology targets aggression and co-occurring ADHD more than CD itself. Evidence supports a moderate-to-large risperidone effect in youth with subaverage IQ and a disruptive behaviour diagnosis [P-138C5A9515]. (10 surveyed; 2 deep-extracted: 84.0% bio, 8.5% psycho, 7.5% social.)",
      "primary_methods": "Randomised trials, meta-analysis and insurance claims cohorts.",
      "blind_spots": "Short trials say little about long-term harm. Methylphenidate findings are observational and combine conduct disorders with oppositional defiant disorder [P-5610FE8BD8].",
      "key_citations": [
        "P-138C5A9515",
        "P-5610FE8BD8"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology approaches CD through parenting, relationships and treatable processes, with parent training best established in an earlier review [P-A1CA73B10C]. Newer work tests mentalizing as a mechanism [P-03E46B3642]. (29 surveyed; 7 deep-extracted: 17.9% bio, 60.7% psycho, 21.4% social.)",
      "primary_methods": "Controlled treatment studies, symptom prediction studies and session-process ratings.",
      "blind_spots": "Family-focused treatment can imply that parents are the problem and leave neighbourhood conditions untouched. The mentalizing process study covered only three therapies, and one trial sample was 85.2% White [P-5D3BA1AEF2].",
      "key_citations": [
        "P-A1CA73B10C",
        "P-03E46B3642",
        "P-5D3BA1AEF2"
      ]
    },
    {
      "discipline": "cognitive_psychology",
      "framing": "Cognitive psychology links CD to impaired emotion recognition, learning from punishment and emotion regulation [P-36814B33EC]. Executive deficits are present but not shown to be specific to CD [P-4A9D63864E]. (7 surveyed; 3 deep-extracted: 51.7% bio, 44.0% psycho, 4.3% social.)",
      "primary_methods": "Case-control comparison on laboratory tasks.",
      "blind_spots": "A deficit on a task may be an adaptation to a threatening setting, which the laboratory cannot reveal. Social context makes up only a small share of this framing.",
      "key_citations": [
        "P-36814B33EC",
        "P-4A9D63864E"
      ]
    },
    {
      "discipline": "developmental_psychology",
      "framing": "Developmental psychology treats CD as a pathway: harsh punishment predicted adolescent symptoms, and warmth predicted lower callous-unemotional traits [P-C9F8B123A8]. It views those traits as conscience development gone awry [P-222761F7B9]. (22 surveyed; 4 deep-extracted: 26.3% bio, 50.0% psycho, 23.7% social.)",
      "primary_methods": "Longitudinal cohorts, mediation analysis and developmental theory.",
      "blind_spots": "Pathway models can make one outcome look inevitable, although most children with earlier disruptive diagnoses do not develop CD [P-D397853111]. Unmeasured social conditions may lie behind parenting effects.",
      "key_citations": [
        "P-C9F8B123A8",
        "P-222761F7B9",
        "P-D397853111"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology measures how common CD is and what surrounds it, reporting 9.5% lifetime prevalence from retrospective US interviews [P-8F1F934B73]. It also shows that estimates depend heavily on the instrument [P-E11EF16867]. (76 surveyed; 8 deep-extracted: 30.9% bio, 34.4% psycho, 34.7% social.)",
      "primary_methods": "National surveys, health records, cohort studies and meta-analysis.",
      "blind_spots": "Counting rule violations assumes that the rules and their enforcement are neutral. Health records capture who is diagnosed, not everyone affected [P-4F7EDF02CA].",
      "key_citations": [
        "P-8F1F934B73",
        "P-E11EF16867",
        "P-4F7EDF02CA"
      ]
    },
    {
      "discipline": "public_health",
      "framing": "Public health scrutiny reveals how poorly the field reports race: 13 of 136 original articles contained such data, none collected after 2016 [P-F6B1FD43C3]. (4 surveyed; 1 deep-extracted: 10.0% bio, 15.0% psycho, 75.0% social.)",
      "primary_methods": "Structured review of published research.",
      "blind_spots": "A review of reporting cannot estimate the true size of disparities. Only one paper was extracted, so prevention and policy are barely covered.",
      "key_citations": [
        "P-F6B1FD43C3"
      ]
    },
    {
      "discipline": "sociology",
      "framing": "A thesis setting psychiatric beside sociological perspectives finds that participants often portrayed bad behaviour as adaptive and purposive [P-AD11AF4AB1]. (3 surveyed; 1 deep-extracted: 5.0% bio, 20.0% psycho, 75.0% social.)",
      "primary_methods": "Qualitative research and critique of diagnostic criteria.",
      "blind_spots": "Stressing purpose may understate harm to victims and to the young people themselves. One unpublished thesis cannot represent the discipline.",
      "key_citations": [
        "P-AD11AF4AB1"
      ]
    },
    {
      "discipline": "history_of_psychiatry",
      "framing": "History traces how juvenile misconduct became a diagnosis and exposes tension between child psychiatry's expansive goals and limited authority [P-179D5670BE]. (1 surveyed; 1 deep-extracted: 5.0% bio, 10.0% psycho, 85.0% social.)",
      "primary_methods": "Historical analysis of diagnosis and delinquency from 1900 to 2013.",
      "blind_spots": "Showing that a category has a contested past does not show whether it is useful now. The account is a single study.",
      "key_citations": [
        "P-179D5670BE"
      ]
    },
    {
      "discipline": "philosophy_of_psychiatry",
      "framing": "Philosophical analysis asks whether children meeting the criteria truly have a harmful dysfunction, and finds the claim's basis pragmatic rather than scientific [P-1AC4FF266F]. (3 surveyed; 1 deep-extracted: 30.0% bio, 35.0% psycho, 35.0% social.)",
      "primary_methods": "Conceptual analysis using harmful dysfunction criteria.",
      "blind_spots": "The analysis addressed DSM-III-R and predates later genetic and imaging work. Philosophical and critical coverage is sparse: 3 papers were deep-extracted across the whole approach, there is no critical psychiatry paper, and the one bioethics and law paper surveyed was not extracted.",
      "key_citations": [
        "P-1AC4FF266F"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Multifactorial neurodevelopmental model",
      "tier": "mainstream_consensus",
      "core_claim": "CD arises from genetic and environmental risk factors and their interplay, with associated differences in limbic structure and stress reactivity [P-F49DDC1F57].",
      "evidence_status": "Supported by twin evidence of gene-environment interaction [P-66549501EA] and by a 15-cohort imaging analysis, though the brain differences were subtle [P-D9A11D466F]. Molecular genetic findings await replication.",
      "mainstream_response": "This is the prevailing framework in recent clinical reviews.",
      "citations": [
        "P-F49DDC1F57",
        "P-66549501EA",
        "P-D9A11D466F"
      ]
    },
    {
      "theory_name": "Callous-unemotional subtype",
      "tier": "mainstream_consensus",
      "core_claim": "Callous-unemotional traits identify a clinically important and etiologically distinct subgroup of young people with conduct problems [P-222761F7B9].",
      "evidence_status": "Supported by poorer prognosis and treatment response [P-D397853111] and by differing amygdala responses in a small study of 46 boys [P-035C1F141D]. The proportion identified varies from 10% to 50% by sample and informant [P-8F01B0AA91].",
      "mainstream_response": "Adopted in DSM-5 as a specifier with less stigmatising wording.",
      "citations": [
        "P-222761F7B9",
        "P-D397853111",
        "P-035C1F141D",
        "P-8F01B0AA91"
      ]
    },
    {
      "theory_name": "Parenting and coercive environment pathway",
      "tier": "mainstream_consensus",
      "core_claim": "Harsh early parenting contributes to adolescent CD symptoms and, through them, to adult substance crime [P-C9F8B123A8].",
      "evidence_status": "Based on longitudinal mediation in 753 participants, which supports but does not prove causation. The success of parent training is consistent with it [P-A1CA73B10C].",
      "mainstream_response": "Accepted as one strand of a multifactorial account; genetic predisposition also influences exposure to high-risk environments [P-534FC516A2].",
      "citations": [
        "P-C9F8B123A8",
        "P-A1CA73B10C",
        "P-534FC516A2"
      ]
    },
    {
      "theory_name": "Mentalizing deficit model",
      "tier": "active_debate",
      "core_claim": "Difficulty understanding mental states is a potential mechanism of CD, so strengthening mentalizing may help [P-77A44602B0].",
      "evidence_status": "Evidence is preliminary: a trial protocol without efficacy results and a process study of fifteen sessions from three therapies, which did not rate CD outcomes [P-03E46B3642].",
      "mainstream_response": "Regarded as a developing approach alongside established parent- and family-based treatment [P-F49DDC1F57].",
      "citations": [
        "P-77A44602B0",
        "P-03E46B3642",
        "P-F49DDC1F57"
      ]
    },
    {
      "theory_name": "Harmful dysfunction critique",
      "tier": "active_debate",
      "core_claim": "Meeting criteria for CD does not by itself show that a child has a disorder, because an underlying dysfunction has not been demonstrated scientifically [P-1AC4FF266F].",
      "evidence_status": "A conceptual argument aimed at DSM-III-R. Predictive findings show that the diagnosis is informative, but prediction alone does not establish dysfunction [P-59C7AF1D67].",
      "mainstream_response": "Mainstream research cites heritability and brain differences in support of the diagnosis, while psychiatrists interviewed still regarded the construct as controversial [P-475F43D6E0].",
      "citations": [
        "P-1AC4FF266F",
        "P-59C7AF1D67",
        "P-475F43D6E0"
      ]
    },
    {
      "theory_name": "Conduct problems as purposive adaptation",
      "tier": "heterodox_minority",
      "core_claim": "Behaviour labelled CD can serve adaptive and purposive functions for the young people concerned [P-AD11AF4AB1].",
      "evidence_status": "Drawn from one qualitative thesis. It is consistent with concern about diagnostic bias against African American and Latino adolescents [P-CD38AA2B03], but the bias evidence does not test it.",
      "mainstream_response": "Clinical reviews continue to describe CD as a disorder needing treatment [P-F49DDC1F57]; critics of its disorder status also hold that the behaviour merits serious attention [P-1AC4FF266F].",
      "citations": [
        "P-AD11AF4AB1",
        "P-CD38AA2B03",
        "P-F49DDC1F57",
        "P-1AC4FF266F"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Conduct Disorder (`conduct_disorder`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 293 | Deep Extracted: 44 | Research Depth: 92.9/100 (Comprehensive)
- Mechanical Gate: citations 175/175 (100.0%), verbatim quotes 54/54 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 293, "extracted_papers": 44, "extracted_full_text_count": 4, "full_text_count": 19, "abstract_only_count": 274, "metadata_only_count": 0, "full_text_pct": 6.5, "total_citations": 76278, "median_citations": 185, "median_sample_size": 1382, "empirical_with_sample_n": 24, "year_min": 1985, "year_max": 2026, "unclassified_reference_edges": 178, "bps_framing_divergence": 69.3, "extracted_evidence_pyramid": {"systematic_review": 4, "historical": 1, "philosophical_conceptual": 2, "qualitative": 4, "neuroimaging": 2, "review_or_commentary": 12, "meta_analysis": 2, "epidemiological_cohort": 15, "rct": 2}}, "approach_counts_surveyed": {"biological": 144, "psychological": 58, "social": 85, "philosophical": 6}, "discipline_counts_surveyed": {"psychiatry": 103, "neuroscience": 17, "genetics": 14, "psychopharmacology": 10, "clinical_psychology": 29, "cognitive_psychology": 7, "developmental_psychology": 22, "epidemiology": 76, "public_health": 4, "sociology": 3, "anthropology": 1, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 3, "phenomenology": 1, "bioethics_law": 1, "critical_psychiatry": 0, "lived_experience": 1}, "cross_discipline_cohesion_score": 70.0, "cross_discipline_resolved_links": 280, "approach_cohesion_score": 47.5, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.377, "neuroscience": 0.346, "genetics": 0.385, "psychopharmacology": 0.204, "clinical_psychology": 0.233, "cognitive_psychology": 0.257, "developmental_psychology": 0.3}, "strongest_citation_bridges": [{"source_discipline": "developmental_psychology", "target_discipline": "psychiatry", "citation_share": 0.5, "count": 25}, {"source_discipline": "cognitive_psychology", "target_discipline": "psychiatry", "citation_share": 0.429, "count": 15}, {"source_discipline": "psychopharmacology", "target_discipline": "psychiatry", "citation_share": 0.306, "count": 15}, {"source_discipline": "psychiatry", "target_discipline": "epidemiology", "citation_share": 0.195, "count": 15}, {"source_discipline": "psychiatry", "target_discipline": "neuroscience", "citation_share": 0.143, "count": 11}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 293 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"social": 12, "philosophical": 3, "biological": 15, "psychological": 14}, "bps_n_by_discipline": {"public_health": 1, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 1, "phenomenology": 1, "neuroscience": 4, "anthropology": 1, "developmental_psychology": 4, "sociology": 1, "clinical_psychology": 7, "psychopharmacology": 2, "epidemiology": 8, "cognitive_psychology": 3, "genetics": 2, "psychiatry": 7, "lived_experience": 1}, "bps_n_by_era": {"2015–Present": 18, "Pre-2000": 6, "Unknown": 1, "2000–2014": 19}, "bps_overall": {"bio": 0.375, "psycho": 0.348, "social": 0.277}, "bps_by_approach": {"biological": {"bio": 0.626, "psycho": 0.217, "social": 0.157}, "psychological": {"bio": 0.275, "psycho": 0.541, "social": 0.184}, "social": {"bio": 0.227, "psycho": 0.283, "social": 0.49}, "philosophical": {"bio": 0.183, "psycho": 0.367, "social": 0.45}}, "bps_by_discipline": {"public_health": {"bio": 0.1, "psycho": 0.15, "social": 0.75}, "history_of_psychiatry": {"bio": 0.05, "psycho": 0.1, "social": 0.85}, "philosophy_of_psychiatry": {"bio": 0.3, "psycho": 0.35, "social": 0.35}, "phenomenology": {"bio": 0.2, "psycho": 0.3, "social": 0.5}, "neuroscience": {"bio": 0.845, "psycho": 0.122, "social": 0.033}, "anthropology": {"bio": 0.05, "psycho": 0.2, "social": 0.75}, "developmental_psychology": {"bio": 0.263, "psycho": 0.5, "social": 0.237}, "sociology": {"bio": 0.05, "psycho": 0.2, "social": 0.75}, "clinical_psychology": {"bio": 0.179, "psycho": 0.607, "social": 0.214}, "psychopharmacology": {"bio": 0.84, "psycho": 0.085, "social": 0.075}, "epidemiology": {"bio": 0.309, "psycho": 0.344, "social": 0.347}, "cognitive_psychology": {"bio": 0.517, "psycho": 0.44, "social": 0.043}, "genetics": {"bio": 0.615, "psycho": 0.1, "social": 0.285}, "psychiatry": {"bio": 0.443, "psycho": 0.343, "social": 0.214}, "lived_experience": {"bio": 0.05, "psycho": 0.45, "social": 0.5}}, "bps_by_era": {"Pre-2000": {"bio": 0.28, "psycho": 0.432, "social": 0.288}, "2000–2014": {"bio": 0.408, "psycho": 0.356, "social": 0.236}, "2015–Present": {"bio": 0.382, "psycho": 0.316, "social": 0.302}}, "evidence_pyramid": {"systematic_review": 17, "meta_analysis": 24, "review_or_commentary": 129, "epidemiological_cohort": 72, "qualitative": 24, "genetics_gwas": 6, "rct": 5, "neuroimaging": 5, "historical": 5, "philosophical_conceptual": 6}, "weird_analysis": {"weird_pct": 92.6, "non_weird_pct": 7.4, "unknown_geo_count": 35, "known_geo_count": 258, "by_region": {"North America": 146, "Western & Northern Europe": 76, "Oceania": 14, "East & Southeast Asia": 13, "Middle East & North Africa": 4, "Southern & Eastern Europe": 2, "Latin America": 1, "South Asia": 1, "Sub-Saharan Africa": 1}, "top_countries": [{"country": "US", "count": 132}, {"country": "GB", "count": 36}, {"country": "CA", "count": 14}, {"country": "DE", "count": 10}, {"country": "NL", "count": 9}, {"country": "AU", "count": 8}, {"country": "NO", "count": 7}, {"country": "CN", "count": 6}, {"country": "NZ", "count": 6}, {"country": "DK", "count": 5}]}, "epistemic_distribution": {"active_debate": 19, "mainstream_consensus": 22, "historical": 3}, "validity_index": 65.8, "controversy_index": 82.6, "literature_comorbidity_updates": [{"target_id": "adhd", "target_name": "Attention-Deficit/Hyperactivity Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.85, "supporting_paper_count": 10, "supporting_paper_ids": ["P-F6B1FD43C3", "P-138C5A9515", "P-75C7E418E8", "P-D397853111", "P-393010D40D", "P-5610FE8BD8", "P-26B3E82395", "P-F49DDC1F57"], "description": "Data on co-occurring ADHD described as scarce."}, {"target_id": "oppositional_defiant_disorder", "target_name": "Oppositional Defiant Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.85, "supporting_paper_count": 9, "supporting_paper_ids": ["P-8E8B288E2B", "P-138C5A9515", "P-5D3BA1AEF2", "P-D397853111", "P-77A44602B0", "P-A1CA73B10C", "P-80EE07E4BD", "P-263A72C0AE"], "description": "Reviewed alongside conduct disorder; no co-occurrence rate reported."}, {"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.72, "supporting_paper_count": 3, "supporting_paper_ids": ["P-89B6E43034", "P-1CEB2A7EAF", "P-263A72C0AE"], "description": "Conduct disorder was permitted at entry; its frequency is not reported."}, {"target_id": "antisocial_personality_disorder", "target_name": "Antisocial Personality Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.72, "supporting_paper_count": 3, "supporting_paper_ids": ["P-C9F8B123A8", "P-F49DDC1F57", "P-80EE07E4BD"], "description": "Adult ASPD symptoms predicted by CU traits; no rate reported."}]}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-847D72D786] (2022) Prevalence of mental disorders in school children and adolescents in China: diagnostic data from detailed clinical asses | disc=epidemiology | tier=mainstream_consensus | n=73992 | bps=(0.33/0.33/0.34) | findings: A two-stage national survey (73,992 screened aged 6-16; 17,524 assessed diagnostically) found 17.5% weighted prevalence of any disorder; no figure specific to conduct disorder appears in the source text.; Conduct disorder was among the diagnoses with the highest rates of comorbidity. | quotes: "Individuals diagnosed with attention-deficit hyperactivity disorder, oppositional defiant disorder, a tic disorder, conduct disorder, and major depression disorder had the highest " (Comorbidity ranking.)
- [P-26B3E82395] (1991) Comorbidity of attention deficit hyperactivity disorder with conduct, depressive, anxiety, and other disorders | disc=psychiatry | tier=historical | n=N/A | bps=(0.45/0.35/0.20) | findings: A 1991 review found considerable comorbidity of ADHD with conduct disorder, ODD, mood and anxiety disorders and learning disabilities.; Suggests that ADHD subgroups defined by comorbidity may differ in risk factors, course and drug response. | quotes: "These subgroups may have differing risk factors, clinical courses, and pharmacological responses." (Subgrouping hypothesis.)
- [P-2E14128756] (2008) Research review: DSM-V conduct disorder: research needs for an evidence base | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.45/0.30/0.25) | findings: Judges that very little of the research on proposed changes to the conduct disorder diagnosis provides the evidence needed to justify altering DSM-V.; Lists proposals under debate in 2008: a childhood-limited subtype, family psychiatric history, callous-unemotional traits, female- and preschool-specific criteria, early substance use and biomarkers. | quotes: "very little of it provides the precise sort of evidence base required to justify any alteration to the DSM-V" (Evidence threshold judgement.)
- [P-F49DDC1F57] (2019) Conduct disorder | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.50/0.25/0.25) | findings: CD affects ~3% of school-aged children and is twice as prevalent in males as in females.; Aetiology involves genetic and environmental risk factors and their interplay, with smaller limbic grey matter volume and lower stress reactivity reported.; Management is primarily parent- or family-based psychosocial intervention, with stimulants and atypical antipsychotics sometimes used. | quotes: "Management of CD primarily involves parent-based or family-based psychosocial interventions" (First-line management.) | "The aetiology of CD is complex, with contributions of both genetic and environmental risk factors" (Mixed causal model.)
- [P-4A9D63864E] (2002) How specific is a deficit of executive functioning for attention-deficit/hyperactivity disorder? | disc=cognitive_psychology | tier=mainstream_consensus | n=N/A | bps=(0.55/0.42/0.03) | findings: Finds strong differences between child psychopathological groups (ADHD, ODD, CD, autism, Tourette syndrome) and controls on five executive function areas.; No executive function deficit or profile had been shown to be specific to any of these disorders. | quotes: "future research will be needed to identify an EF deficit or profile, which is specific for these disorders" (Lack of specificity.)
- [P-A1CA73B10C] (1998) Effective psychosocial treatments of conduct-disordered children and adolescents: 29 years, 82 studies, and 5,272 kids | disc=clinical_psychology | tier=mainstream_consensus | n=5272 | bps=(0.05/0.65/0.30) | findings: Of 82 controlled studies, only two interventions met criteria for well-established treatments, both of them parent-training programmes.; Twenty of the 82 studies supported probably efficacious treatments. | quotes: "Two interventions were identified that met the stringent criteria for well-established treatments" (Small number of well-established treatments.)
- [P-8F1F934B73] (2006) Prevalence, subtypes, and correlates of DSM-IV conduct disorder in the National Comorbidity Survey Replication | disc=epidemiology | tier=mainstream_consensus | n=3199 | bps=(0.33/0.34/0.33) | findings: Estimated lifetime prevalence was 9.5% (12.0% in males, 7.1% in females) with a median onset age of 11.6, from retrospective interviews with 3199 respondents.; Latent class analysis identified five subtypes, with a dose-response relation between subtype severity and risk of later disorders.; CD typically preceded mood and substance use disorders but most often followed impulse control and anxiety disorders. | quotes: "CD typically precedes mood and substance use disorders, but most often occurs after impulse control and anxiety disorders" (Temporal order.) | "remitted CD is associated with significantly lower risk of subsequent disorders" (Remission and later risk.)
- [P-D397853111] (2014) Conduct disorder and callous-unemotional traits in youth | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.65/0.25/0.10) | findings: Callous-unemotional traits occur in fewer than half of young persons with conduct disorder and mark a subgroup with poorer prognosis and treatment response.; DSM-5 adopted the phrase "with limited prosocial emotions" because "callous–unemotional" was considered potentially stigmatising.; ADHD, then ODD, then conduct disorder is a common sequence, but most children with ADHD or ODD do not develop conduct disorder. | quotes: "children with similar clinical profiles often have distinct longitudinal outcomes" (Heterogeneous course.) | "conduct disorder does not develop in most children with ADHD or oppositional–defiant disorder" (Limits of the developmental sequence.)
- [P-66549501EA] (2005) Nature X nurture: genetic vulnerabilities interact with physical maltreatment to promote conduct problems | disc=genetics | tier=mainstream_consensus | n=2232 | bps=(0.48/0.12/0.40) | findings: In 1,116 British twin pairs aged 5, maltreatment was associated with a 24% increase in the probability of conduct disorder diagnosis at high genetic risk, against 2% at low genetic risk.; Suggests that certain genotypes may promote resistance to trauma, since not all maltreated children develop conduct problems. | quotes: "The effect of maltreatment on risk for conduct problems was strongest among those at high genetic risk." (Gene-environment interaction.)
- [P-263A72C0AE] (2010) Dimensions of oppositional defiant disorder as predictors of depression and conduct disorder in preadolescent girls | disc=developmental_psychology | tier=active_debate | n=2451 | bps=(0.25/0.60/0.15) | findings: In 2,451 girls followed over 5 years, CD did not predict later depression once comorbid conditions were controlled, while the negative affect dimension of ODD did.; Oppositional and antagonistic behaviour predicted CD overall.; Negative affect also predicted CD in Caucasian girls, so the relation appears to vary by race. | quotes: "CD was not predictive of later depression, controlling for comorbid conditions." (ODD rather than CD linked to depression.)
- [P-59C7AF1D67] (2010) Symptoms of conduct disorder, oppositional defiant disorder, attention-deficit/hyperactivity disorder, and callous-unemo | disc=clinical_psychology | tier=active_debate | n=1517 | bps=(0.30/0.50/0.20) | findings: In 1,517 boys, CD symptoms were the most robust predictor of future antisocial outcomes, while CU traits were robustly associated with serious and persistent criminal behaviour.; Argues that allowing an ODD diagnosis alongside CD, then prohibited, may add prognostic information. | quotes: "CD symptoms emerged as the most robust predictor of future antisocial outcomes." (Predictive validity.) | "Although currently prohibited, allowing a diagnosis of ODD when CD is present may provide unique prognostic information" (Exclusion rule critique.)
- [P-E4249D22B1] (2009) Deficits in facial expression recognition in male adolescents with early-onset or adolescence-onset conduct disorder | disc=cognitive_psychology | tier=active_debate | n=121 | bps=(0.50/0.45/0.05) | findings: Both early-onset (n = 42) and adolescence-onset (n = 39) CD groups had facial expression recognition deficits, more marked in the early-onset group.; Deficits in both subtypes bear on the theory that early-onset and adolescence-limited CD have different aetiologies. | quotes: "Both CD subtypes were associated with impairments in facial recognition, although these were more marked in the early-onset subgroup." (Subtype comparison.)
- [P-222761F7B9] (2014) Annual research review: A developmental psychopathology approach to understanding callous-unemotional traits in children | disc=developmental_psychology | tier=mainstream_consensus | n=N/A | bps=(0.40/0.45/0.15) | findings: Reports that CU traits designate a clinically important and etiologically distinct subgroup, which led to their inclusion as a DSM-5 specifier.; Views the development of CU traits as the normal development of conscience gone awry. | quotes: "the development of CU traits can be viewed as the normal development of conscience gone awry" (Developmental model of CU traits.)
- [P-035C1F141D] (2012) Amygdala response to preattentive masked fear in children with conduct problems: the role of callous-unemotional traits | disc=neuroscience | tier=active_debate | n=46 | bps=(0.85/0.13/0.02) | findings: In 46 boys, right amygdala response to masked fear was greater with conduct problems and low CU traits than with conduct problems and high CU traits.; The authors take this as support for CU traits as a specifier; groups were small (15, 15 and 16). | quotes: "In the right amygdala, a greater amygdala response was seen in boys with conduct problems and low callous-unemotional traits than in those with high callous-unemotional traits." (Subgroup imaging difference.)
- [P-393010D40D] (2021) Automated detection of conduct disorder and attention deficit hyperactivity disorder using decomposition and nonlinear t | disc=neuroscience | tier=active_debate | n=123 | bps=(0.95/0.04/0.01) | findings: A K-Nearest Neighbour classifier separated ADHD, CD and ADHD+CD from EEG with 97.88% accuracy in 123 children, using ten-fold validation on the same dataset.; The authors state that testing with larger data is required before any clinical application.; States that no objective laboratory test currently discerns ADHD from CD. | quotes: "It is important to note that testing with larger data is required before the AS can be employed for clinical applications." (Not ready for clinical use.)
- [P-5541A9082A] (1992) Co-occurrence of conduct disorder and its adult outcomes with depressive and anxiety disorders: a review | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.33/0.34/0.33) | findings: Depressive and anxiety disorders co-occurred with conduct disorder far more than expected by chance in both sexes, in childhood, adolescence and adulthood.; Most women with conduct disorder and an antisocial adult outcome also developed a depressive or anxiety disorder by early adulthood. | quotes: "increasing severity of antisocial behavior was associated with an increasing risk of an emotional disorder" (Severity gradient.)
- [P-4F7EDF02CA] (2022) Prevalence of Mental Health Disorders Among Immigrant, Refugee, and Nonimmigrant Children and Youth in British Columbia, | disc=epidemiology | tier=mainstream_consensus | n=470464 | bps=(0.15/0.20/0.65) | findings: At age 6-12, diagnosed conduct disorder prevalence was 2.72% (95% CI 2.56%-2.90%) in first-generation immigrants and 7.03% (95% CI 6.93%-7.13%) in nonimmigrants.; Second-generation immigrant children generally showed higher prevalence than first-generation children.; These are diagnosed rates from health records; the authors call for study of how cultural differences and access barriers contribute. | quotes: "Further investigation is required into how cultural differences and barriers in accessing health services may be contributing to these differences." (Interpretive limit.)
- [P-E11EF16867] (2021) The Global Prevalence of Conduct Disorder: A Systematic Review and Meta-Analysis | disc=epidemiology | tier=mainstream_consensus | n=186056 | bps=(0.33/0.34/0.33) | findings: Pooled prevalence across 50 studies and 186,056 children was 8% (CI 7-9%), with 7% in females and 11% in males and near-total heterogeneity (I2 99.77%).; Measurement tools explained the heterogeneity: diagnostic interviews gave 0.4% (K-SADS-PL) and 0.7% (DAWBA), while SDQ screening gave 10% to 16%. | quotes: "The results of subgroup analysis showed that total heterogeneity could be explained by measurement tools." (Measurement-driven prevalence.) | "the pooled prevalence rates for conduct disorder were 0.4% and 0.7%, respectively, and heterogeneity decreased" (Interview-based estimates.)
- [P-75C7E418E8] (2022) Prevalence of school bullying and its relationship with attention deficit-hyperactivity disorder and conduct disorder: a | disc=epidemiology | tier=mainstream_consensus | n=280 | bps=(0.25/0.40/0.35) | findings: Among 280 primary school students aged 10-12, 12.5% showed bullying behaviour, and bullying was associated with higher teacher-rated conduct problem and hyperactivity scores.; The associations rest on Conners' teacher rating scores in a cross-sectional design. | quotes: "there was significant association between bullying students and having attention deficit hyperactive disorder (ADHD) and/or conduct disorder" (Bullying association.)
- [P-534FC516A2] (2018) Genetic influences on conduct disorder | disc=genetics | tier=active_debate | n=N/A | bps=(0.75/0.08/0.17) | findings: Describes conduct disorder as moderately heritable, with genetic predisposition also contributing to selection into higher-risk environments.; Genome-wide findings are pending replication, and candidate gene associations (e.g. GABRA2, MAOA) include failures to replicate. | quotes: "Genome-wide scans using linkage and association methods have identified a number of suggestive genomic regions that are pending replication." (Replication status.) | "CD genetic predispositions also contribute to selection into higher-risk environments" (Gene-environment correlation.)
- [P-77A44602B0] (2021) Mentalization-based treatment for adolescents with conduct disorder (MBT-CD): protocol of a feasibility and pilot study | disc=clinical_psychology | tier=active_debate | n=N/A | bps=(0.10/0.70/0.20) | findings: Protocol for a single-group feasibility and pilot study of mentalization-based treatment for adolescents aged 11 to 18 with CD or ODD; no efficacy results are reported.; Rests on the view that mentalizing deficits are a potential mechanism of conduct disorder and that mentalizing might be protective. | quotes: "researchers call for treatments based on etiological knowledge and potential patho-mechanisms" (Rationale for mechanism-based therapy.)
- [P-5610FE8BD8] (2022) Long-term methylphenidate use for children and adolescents with attention deficit hyperactivity disorder and risk for de | disc=psychopharmacology | tier=active_debate | n=3508 | bps=(0.80/0.10/0.10) | findings: In a claims cohort of ADHD patients (1309 long-term and 2199 short-term methylphenidate users), long-term use was associated with lower risk of conduct disorders and ODD (HR 0.52, 95% CI 0.38-0.73).; The observational design supports association only, and the outcome combines conduct disorders with ODD. | quotes: "long-term MPH use may be associated with a decreased risk of depression, conduct disorders and ODD" (Cautious main conclusion.)
- [P-03E46B3642] (2023) Enhancing mentalization by specific interventions within mentalization-based treatment of adolescents with conduct disor | disc=clinical_psychology | tier=active_debate | n=3 | bps=(0.10/0.75/0.15) | findings: In fifteen sessions from three therapies with male adolescents, specific MBT interventions were associated with more effective mentalizing in session.; The study rated in-session process, not conduct disorder outcomes, and interventions that enhance mentalizing seemed to be patient specific. | quotes: "Interventions that enhance effective mentalizing seem to be patient specific." (Limits on generalisation.) | "it is hypothesized that the promotion of mentalizing addresses a fundamental psychopathological mechanism of CD" (Theoretical rationale.)
- [P-4F75EF0283] (2020) Informing the personalisation of interventions for parents of children with conduct problems: a qualitative study | disc=lived_experience | tier=mainstream_consensus | n=42 | bps=(0.05/0.45/0.50) | findings: Interviews with 42 parents gave three themes: the approach needs to include the child, a supportive school matters, and the programme needs to feel personal.; Parents whose children were assessed beforehand were more likely to perceive the parenting programme as beneficial. | quotes: "Parents' accounts demonstrated three themes: 1) a personalised approach needs to include the child; 2) a supportive school matters; and, 3) the programme needs to feel personal." (Parent themes.)
- [P-8F01B0AA91] (2012) The effects of including a callous-unemotional specifier for the diagnosis of conduct disorder | disc=psychiatry | tier=active_debate | n=1702 | bps=(0.35/0.50/0.15) | findings: Between 10% and 50% of youth with CD would receive the proposed CU specifier, depending on sample and informant.; Those with CD and the specifier showed more aggression in both samples and more cruelty in the clinic sample.; Some youth without CD also met the CU threshold (2%-7% in the community, 14%-32% in the clinic). | quotes: "Results indicate between 10% and 50% of youth with CD would be designated with the proposed CU specifier." (Informant- and sample-dependent rates.)
- [P-5D3BA1AEF2] (2016) Group parent-child interaction therapy: A randomized control trial for the treatment of conduct problems in young childr | disc=clinical_psychology | tier=mainstream_consensus | n=81 | bps=(0.05/0.65/0.30) | findings: In 81 families with 3- to 6-year-olds diagnosed with ODD or CD, both group and individual PCIT were followed by improved conduct problems, parenting skills and parenting stress; the authors report that Group PCIT was not inferior.; Group PCIT did not improve social support or adherence as expected, there was no untreated comparison, and 85.2% of children were White. | quotes: "Contrary to expectation, parents in Group PCIT did not experience greater social support or treatment adherence." (Null result on expected mechanism.) | "Group PCIT was not inferior to individual PCIT and may be a valuable format to reach more families in need of services." (Authors' conclusion.)
- [P-AE8127646D] (2013) Exposure to maternal pre- and postnatal depression and anxiety symptoms: risk for major depression, anxiety disorders, a | disc=epidemiology | tier=active_debate | n=577 | bps=(0.30/0.45/0.25) | findings: In 577 mother-child pairs from a low-income prenatal clinic sample, medium and high maternal pre- and postnatal anxiety was associated with conduct disorder risk in offspring at age 16.; The direction differed by sex: male offspring exposed to higher anxiety had higher odds, while exposed females were less likely to meet criteria.; Maternal depression trajectories were not associated with offspring conduct disorder. | quotes: "Females exposed to medium or high pre- and postnatal anxiety were less likely to meet conduct disorder criteria than females with lower exposure." (Opposite direction in females.) | "Exposure to medium and high pre- and postnatal anxiety was associated with the risk of conduct disorder among offspring." (Main association.)
- [P-80EE07E4BD] (2000) Oppositional defiant and conduct disorder: a review of the past 10 years, part I | disc=psychiatry | tier=historical | n=N/A | bps=(0.35/0.35/0.30) | findings: Evidence supports distinguishing ODD symptoms from many CD symptoms, but where aggressive symptoms belong is controversial.; Describes CD as clearly heterogeneous, with the most useful subtypes still unresolved.; A proportion of children with ODD later develop CD, and a proportion of those with CD later meet criteria for antisocial personality disorder. | quotes: "there is controversy about whether aggressive symptoms should be considered to be part of ODD or CD" (Boundary dispute.)
- [P-89B6E43034] (2007) Selective serotonin reuptake inhibitors (SSRIs) and routine specialist care with and without cognitive behaviour therapy | disc=clinical_psychology | tier=mainstream_consensus | n=208 | bps=(0.40/0.50/0.10) | findings: A trial about adolescent depression, not conduct disorder: adolescents with conduct disorder were eligible, but no conduct disorder results are given.; Adding CBT to an SSRI and routine care gave no detected benefit at 12 weeks (effect -0.64, 95% CI -2.54 to 1.26) or by 28 weeks. | quotes: "Adolescents with suicidality, depressive psychosis, or conduct disorder were included." (Only link to conduct disorder.)
- [P-C9F8B123A8] (2020) Indirect Effects of Early Parenting on Adult Antisocial Outcomes via Adolescent Conduct Disorder Symptoms and Callous-Un | disc=developmental_psychology | tier=mainstream_consensus | n=753 | bps=(0.10/0.55/0.35) | findings: In 753 Fast Track participants, early harsh punishment predicted more adolescent CD symptoms, and observed warmth predicted lower CU traits.; Adolescent CD symptoms predicted adult substance crime, while CU traits predicted adult ASPD symptoms and externalizing psychopathology. | quotes: "adolescent CD symptoms indirectly accounted for the effect of parental harsh punishment on adult substance crime" (Mediation result.)
- [P-6A06573589] (2007) Prospective effects of attention-deficit/hyperactivity disorder, conduct disorder, and sex on adolescent substance use a | disc=epidemiology | tier=mainstream_consensus | n=1512 | bps=(0.45/0.35/0.20) | findings: In 1512 twins followed from age 11, hyperactivity/impulsivity predicted later substance problems even after growth in later-emerging CD was considered; inattention alone posed less risk.; Even a single symptom of ADHD or CD was associated with increased risk, and less-sensitive categorical diagnoses may explain earlier inconsistent findings. | quotes: "Even a single symptom of ADHD or CD is associated with increased risk." (Sub-threshold risk.)
- [P-1CEB2A7EAF] (2001) The Maudsley long-term follow-up of child and adolescent depression. 1. Psychiatric outcomes in adulthood | disc=psychiatry | tier=mainstream_consensus | n=149 | bps=(0.35/0.40/0.25) | findings: Of 149 depressed youths followed for 20 years, the 53 with comorbid conduct disorder had higher rates of drug misuse, alcoholism and antisocial personality disorder.; Depressive recurrence did not differ detectably between those with and without conduct disorder. | quotes: "The group with conduct disorders had higher rates of drug misuse and dependence, alcoholism and antisocial personality disorders." (Adult outcomes.)
- [P-36814B33EC] (2020) Investigating Sex Differences in Emotion Recognition, Learning, and Regulation Among Youths With Conduct Disorder | disc=cognitive_psychology | tier=mainstream_consensus | n=1252 | bps=(0.50/0.45/0.05) | findings: In 542 youths with CD and 710 controls, CD was associated with impaired emotion recognition, emotional learning (specifically from punishment) and emotion regulation.; Boys and girls with CD showed similar impairments, giving no support for sex-specific profiles of emotion dysfunction. | quotes: "there was no support for sex-specific profiles of emotion dysfunction, suggesting that current neurocognitive models of CD apply equally to both sexes" (Sex comparison.)
- [P-1AC4FF266F] (1993) Mark Twain meets DSM-III-R: Conduct disorder, development, and the concept of harmful dysfunction | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.30/0.35/0.35) | findings: Applies Wakefield's harmful dysfunction criteria to the assumption that children meeting DSM-III-R criteria are disordered, and finds the basis of that claim pragmatic rather than scientific.; Maintains that the behaviour merits serious attention whether or not it counts as disorder. | quotes: "Finds the claim's basis pragmatic rather than scientific, while maintaining that the behaviour merits serious attention either way." (Conceptual challenge to disorder status. [Quoted text is the scout's summary in the packet)
- [P-179D5670BE] (2021) Assessing the conduct of juveniles: diagnosis and delinquency, 1900–2013 | disc=history_of_psychiatry | tier=active_debate | n=N/A | bps=(0.05/0.10/0.85) | findings: Shows how the concept was shaped by particular actors and by assumptions about race, class and gender.; Uses that history to expose tension between child psychiatry's expansive goals and its limited professional authority. | quotes: "Shows how the concept was shaped by particular actors and by assumptions about race, class and gender." (Historical construction of the category. [Quoted text is the scout's summary in the packet)
- [P-CD38AA2B03] (2011) Diagnostic Bias and Conduct Disorder: Improving Culturally Sensitive Diagnosis | disc=anthropology | tier=active_debate | n=N/A | bps=(0.05/0.20/0.75) | findings: Attributes part of the high diagnosis rate among African American and Latino adolescents to diagnostic bias.; Describes worse mental health and juvenile justice outcomes after diagnosis and recommends culturally sensitive assessment. | quotes: "Attributes part of the high diagnosis rate among African American and Latino adolescents to diagnostic bias." (Diagnostic bias argument. [Quoted text is the scout's summary in the packet, not the autho)
- [P-F6B1FD43C3] (2024) The Reporting of Race and Ethnicity in the Conduct Disorder Literature: A Time‐Sensitive Review | disc=public_health | tier=active_debate | n=N/A | bps=(0.10/0.15/0.75) | findings: Only thirteen of 136 original research articles on children with CD diagnoses contained racial and ethnic data, and most of those showed Black children overrepresented.; No study explained how race and ethnicity were ascertained, and none contained data collected after 2016.; Few articles mentioned racism as a possible explanation for disparities; data on co-occurring trauma, ADHD and substance use disorders were scarce. | quotes: "No studies provided details on how race and ethnicity were ascertained and few mentioned racism as a potential explanation for racial disparities in CD diagnoses." (Reporting gap on race and racism.) | "Concerns exist about over-diagnosis of CD in non-Hispanic Black children relative to White peers" (Overdiagnosis concern.)
- [P-AD11AF4AB1] (2006) Behaving badly: psychiatric and sociological perspectives on young people with 'conduct disorder' | disc=sociology | tier=active_debate | n=N/A | bps=(0.05/0.20/0.75) | findings: Participants often portrayed bad behaviour as adaptive and purposive.; Concludes that the criteria are over-inclusive and that epidemiology may overlook positive functions of the behaviour. | quotes: "Concludes that the criteria are over-inclusive and that epidemiology may overlook positive functions of the behaviour." (Sociological critique of criteria. [Quoted text is the scout's summary in the packet, not )
- [P-475F43D6E0] (None) An Interpretative Phenomenological Analysis exploring how psychiatrists conceptualise conduct disorder and experience ma | disc=phenomenology | tier=active_debate | n=N/A | bps=(0.20/0.30/0.50) | findings: Psychiatrists described being overwhelmed, uncertain about cause, and in conflict over blame and responsibility.; They regarded the construct as controversial; the study discusses a problem-saturated narrative and its implications for children's identity. | quotes: "Psychiatrists described being overwhelmed, uncertainty about cause, a controversial construct and conflict over blame and responsibility." (Clinician experience of diagnosing. [Quoted text is the scout's summary in the packet, not)
- [P-D9A11D466F] (2024) Cortical structure and subcortical volumes in conduct disorder: a coordinated analysis of 15 international cohorts from  | disc=neuroscience | tier=mainstream_consensus | n=2438 | bps=(0.88/0.07/0.05) | findings: Compared 1,185 young people with conduct disorder and 1,253 typically developing peers across 15 cohorts, finding lower surface area in 26 cortical regions and smaller subcortical volumes.; Effects were subtle.; People with lived experience were not involved in the study. | quotes: "Effects were subtle, and people with lived experience were not involved in the study." (Effect size and participation limits. [Quoted text is the scout's summary in the packet, n)
- [P-8CE046FB97] (2017) Atypical antipsychotics for disruptive behaviour disorders in children and youths | disc=psychopharmacology | abstract: Finds some evidence that risperidone reduces aggression and conduct problems over the short term. Evidence quality was low to moderate, with weight gain a concern and few data on other drugs.
- [P-138C5A9515] (2015) The pharmacological management of oppositional behaviour, conduct problems, and aggression in children and adolescents w | disc=psychopharmacology | tier=mainstream_consensus | n=N/A | bps=(0.88/0.07/0.05) | findings: Finds moderate-quality evidence for a moderate-to-large risperidone effect in youth with subaverage IQ and a disruptive behaviour diagnosis.; The review also covers lithium and anticonvulsants; results for these are not given in the source text. | quotes: "Finds moderate-quality evidence for a moderate-to-large risperidone effect in youth with subaverage IQ and a disruptive behaviour diagnosis." (Main efficacy finding and its population limit. [Quoted text is the scout's summary in the)
- [P-8230FA88FD] (1993) Developmental considerations in the investigation of conduct disorder | disc=developmental_psychology | tier=historical | n=N/A | bps=(0.30/0.40/0.30) | findings: A 1993 paper setting out developmental considerations for research on conduct disorder; its arguments are not given in the source text (citation-level record only). | quotes: "Sets out developmental considerations for research on conduct disorder." (Scope only; content not available. [Quoted text is the scout's summary in the packet, not )
- [P-E0861C907D] (1993) Taxonomy and comorbidity of conduct problems: Evidence from empirically based approaches | disc=clinical_psychology | tier=active_debate | n=N/A | bps=(0.25/0.50/0.25) | findings: Applies empirically based taxonomy to conduct problems and their comorbidity, as an alternative to categorical diagnosis (citation-level record only). | quotes: "Brings empirically based taxonomy to bear on conduct problems and their comorbidity, an alternative to categorical diagnosis." (Alternative classification approach. [Quoted text is the scout's summary in the packet, no)
- [P-8E8B288E2B] (2012) The neurobiology of oppositional defiant disorder and conduct disorder: Altered functioning in three mental domains | disc=neuroscience | tier=mainstream_consensus | n=N/A | bps=(0.70/0.25/0.05) | findings: Organises neurobiological findings around punishment processing, reward processing and cognitive control.; Argues that ODD and CD should be studied separately and that symptom heterogeneity within each needs attention. | quotes: "Argues that the two disorders should be studied separately and that symptom heterogeneity within each needs attention." (Nosological recommendation. [Quoted text is the scout's summary in the packet, not the aut)

## Executive Hub Draft To Audit
### Overview
Conduct Disorder (CD) sits where child psychiatry, schooling and juvenile justice meet. This review surveyed 293 papers and deep-extracted 44. The corpus-derived Validity Index is 65.8 and the corpus-derived Controversy Index is 82.6; both describe this literature and are not measures of biological truth. Even basic frequency is unsettled. A meta-analysis of 50 studies pooled prevalence at 8% (CI 7–9%), yet two diagnostic interviews gave 0.4% and 0.7% while a screening questionnaire gave 10% to 16% [P-E11EF16867]. A leading primer puts the figure at about 3% of school-aged children [P-F49DDC1F57].

The diagnosis does carry predictive information. In 1,517 boys, CD symptoms were the most robust predictor of future antisocial outcomes [P-59C7AF1D67]. It is also heterogeneous: latent class analysis of a US survey identified five subtypes, with greater severity linked to greater risk of later disorders [P-8F1F934B73]. Callous-unemotional traits occur in fewer than half of young people with CD and mark a subgroup with poorer prognosis [P-D397853111]. Their usefulness depends on who is asked, since between 10% and 50% of youth with CD would receive the specifier according to sample and informant [P-8F01B0AA91].

Across the 44 deep-extracted papers, framing averages 37.5% biological, 34.8% psychological and 27.7% social. The 15 biological-approach papers average 62.6% biological, while the 12 social-approach papers average 49.0% social. Interdisciplinary Cohesion is 70.0, though cohesion between the four broad approaches is lower at 47.5. The best integrative evidence crosses those lines: in British twins, maltreatment raised the risk of conduct problems most among children at high genetic risk [P-66549501EA]. In the largest imaging analysis here, brain differences were subtle, and people with lived experience were not involved [P-D9A11D466F].

Critics question both the concept and its use. Richters and Cicchetti found the basis for calling these children disordered to be pragmatic rather than scientific, while insisting that the behaviour deserves serious attention [P-1AC4FF266F]. Historical work shows the category being shaped by assumptions about race, class and gender [P-179D5670BE]. Only 13 of 136 original research articles contained racial and ethnic data, and most of those showed Black children overrepresented [P-F6B1FD43C3].

Treatment is primarily parent- or family-based [P-F49DDC1F57], with risperidone showing short-term benefit on low- to moderate-quality evidence and weight gain a concern [P-8CE046FB97]. Of the 258 papers with known geography, 92.6% come from WEIRD institutions, and young people's own voices are scarce.

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): The corpus-derived Validity Index is 65.8. Predictive validity is the main strength: CD symptoms were the most robust predictor of later antisocial outcomes in 1,517 boys [P-59C7AF1D67]. Conceptual validity is weaker, since an analysis using harmful dysfunction criteria judged the basis for assuming disorder to be pragmatic rather than scientific [P-1AC4FF266F], and a 2008 review found little evidence precise enough to justify changing the diagnosis [P-2E14128756]. ['P-59C7AF1D67', 'P-1AC4FF266F', 'P-2E14128756']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): The corpus-derived Controversy Index is 82.6. One dispute is whether the criteria capture disorder at all; a sociological thesis concludes that they are over-inclusive and may miss positive functions of the behaviour [P-AD11AF4AB1]. Another concerns bias, with part of the high diagnosis rate among African American and Latino adolescents attributed to diagnostic bias [P-CD38AA2B03]. Psychiatrists themselves described the construct as controversial and reported conflict over blame and responsibility [P-475F43D6E0]. ['P-AD11AF4AB1', 'P-CD38AA2B03', 'P-475F43D6E0']
- **biopsychosocial_balance** (Biopsychosocial Balance): The 44 deep-extracted papers average 37.5% biological, 34.8% psychological and 27.7% social framing, which describes the literature selected, not the causes of CD. Genes and environment appear intertwined: maltreatment had its strongest effect among twins at high genetic risk [P-66549501EA], and genetic predisposition also contributes to selection into higher-risk environments [P-534FC516A2]. Early harsh punishment predicted more adolescent CD symptoms in 753 participants [P-C9F8B123A8]. ['P-66549501EA', 'P-534FC516A2', 'P-C9F8B123A8']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): A history covering 1900 to 2013 shows the concept shaped by particular actors and by assumptions about race, class and gender [P-179D5670BE]. By 2000 a major review described CD as clearly heterogeneous, with its most useful subtypes unresolved [P-80EE07E4BD]. Debate over DSM-5 then considered several changes, including callous-unemotional traits [P-2E14128756], which were adopted under the wording 'with limited prosocial emotions' because the original term was considered potentially stigmatising [P-D397853111]. ['P-179D5670BE', 'P-80EE07E4BD', 'P-2E14128756', 'P-D397853111']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): Interdisciplinary Cohesion is 70.0, but cohesion between the four broad approaches is 47.5. ADHD and oppositional defiant disorder often precede CD, yet most children with either do not develop it [P-D397853111]. Emotional disorders co-occur with CD far more than expected by chance [P-5541A9082A], and in a 20-year follow-up, depressed youths with CD had higher rates of drug misuse, alcoholism and antisocial personality disorder [P-1CEB2A7EAF]. ['P-D397853111', 'P-5541A9082A', 'P-1CEB2A7EAF']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 22 were coded mainstream consensus, 19 active debate and 3 historical; none was coded heterodox or fringe. Within one of those papers, however, the idea that conduct problems can be adaptive and purposive was classed as a minority theory [P-AD11AF4AB1]. Automated EEG diagnosis should be treated cautiously: 97.88% accuracy came from 123 children validated on the same dataset, and its authors say larger data are needed before clinical use [P-393010D40D]. ['P-AD11AF4AB1', 'P-393010D40D']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): CD is not a single pattern: one survey identified five subtypes graded by severity [P-8F1F934B73]. The callous-unemotional specifier marks more aggression, but some youth without CD also cross its threshold (2%–7% in the community, 14%–32% in the clinic) [P-8F01B0AA91]. The onset distinction is also blurred, since both early-onset and adolescence-onset groups had facial expression recognition deficits, more marked in the early-onset group [P-E4249D22B1]. ['P-8F1F934B73', 'P-8F01B0AA91', 'P-E4249D22B1']
- **evidence_quality_replication** (Evidence Quality & Replication Health): Only 4 of the 44 deep-extracted papers were read in full text; 24 report a usable sample size (median 1382). Measurement tools explained near-total heterogeneity (I2 99.77%) in global prevalence [P-E11EF16867]. Biological evidence is similarly unsettled: candidate gene associations include failures to replicate and genome-wide findings await replication [P-534FC516A2], while cortical and subcortical differences across 15 cohorts were subtle [P-D9A11D466F]. ['P-E11EF16867', 'P-534FC516A2', 'P-D9A11D466F']
- **treatment_landscape** (Treatment & Intervention Landscape): Management is mainly parent- or family-based [P-F49DDC1F57]; in an earlier review of 82 controlled studies, both of the only two well-established treatments were parent-training programmes [P-A1CA73B10C]. Group parent-child therapy was reported as not inferior to the individual format in 81 families, without an untreated comparison [P-5D3BA1AEF2]. Risperidone has some short-term evidence, limited by low-to-moderate quality and weight gain [P-8CE046FB97]; mentalization-based treatment is still at the feasibility stage [P-77A44602B0]. ['P-F49DDC1F57', 'P-A1CA73B10C', 'P-5D3BA1AEF2', 'P-8CE046FB97', 'P-77A44602B0']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): Of the 258 papers with known geography, 92.6% are from WEIRD institutions. In British Columbia, diagnosed CD at age 6–12 was 2.72% in first-generation immigrants and 7.03% in nonimmigrants, a gap that may partly reflect cultural differences and barriers to services [P-4F7EDF02CA]. Only 13 of 136 original research articles contained racial and ethnic data, and few mentioned racism as a possible explanation for disparities [P-F6B1FD43C3]. Boys and girls with CD showed similar emotional impairments [P-36814B33EC]. ['P-4F7EDF02CA', 'P-F6B1FD43C3', 'P-36814B33EC']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): Direct testimony is scarce. In one thesis, participants often portrayed bad behaviour as adaptive and purposive [P-AD11AF4AB1]. Interviews with 42 parents called for interventions that include the child, a supportive school and a personal feel [P-4F75EF0283]. Psychiatrists described being overwhelmed and uncertain about cause [P-475F43D6E0], and the largest imaging study here did not involve people with lived experience [P-D9A11D466F]. ['P-AD11AF4AB1', 'P-4F75EF0283', 'P-475F43D6E0', 'P-D9A11D466F']

### Discipline Perspectives
- **psychiatry**: Psychiatry treats CD as a serious childhood disorder with mixed genetic and environmental causes, affecting about 3% of school-aged children [P-F49DDC1F57]. It has focused on subtyping, especially callous-unemotional traits [P-8F01B0AA91]. (103 surveyed; 7 deep-extracted: 44.3% bio, 34.3% psycho, 21.4% social.) | Methods: Diagnostic criteria, clinical and community samples, long-term follow-up and expert review. | Blind spots: Placing the disorder in the child can hide the contribution of poverty, policing and school exclusion. Psychiatrists' own doubts about the construct appear mainly in qualitative work outside this discipline [P-475F43D6E0].
- **neuroscience**: Neuroscience describes altered punishment processing, reward processing and cognitive control [P-8E8B288E2B]. It also reports that amygdala responses to fear differ by level of callous-unemotional traits [P-035C1F141D]. (17 surveyed; 4 deep-extracted: 84.5% bio, 12.2% psycho, 3.3% social.) | Methods: Structural and functional MRI, EEG classification and multi-cohort analysis. | Blind spots: Cross-sectional imaging cannot separate cause from the effects of adversity. Average differences are subtle and cannot diagnose an individual [P-D9A11D466F].
- **genetics**: Genetics finds CD moderately heritable and stresses that genes and environments are linked [P-534FC516A2]. Twin work shows that maltreatment matters most where genetic risk is high [P-66549501EA]. (14 surveyed; 2 deep-extracted: 61.5% bio, 10.0% psycho, 28.5% social.) | Methods: Twin designs, linkage and genome-wide association studies. | Blind spots: Heritability does not show that a behaviour is a disorder. Candidate gene claims have failed to replicate in places, which the headline estimates can obscure.
- **psychopharmacology**: Psychopharmacology targets aggression and co-occurring ADHD more than CD itself. Evidence supports a moderate-to-large risperidone effect in youth with subaverage IQ and a disruptive behaviour diagnosis [P-138C5A9515]. (10 surveyed; 2 deep-extracted: 84.0% bio, 8.5% psycho, 7.5% social.) | Methods: Randomised trials, meta-analysis and insurance claims cohorts. | Blind spots: Short trials say little about long-term harm. Methylphenidate findings are observational and combine conduct disorders with oppositional defiant disorder [P-5610FE8BD8].
- **clinical_psychology**: Clinical psychology approaches CD through parenting, relationships and treatable processes, with parent training best established in an earlier review [P-A1CA73B10C]. Newer work tests mentalizing as a mechanism [P-03E46B3642]. (29 surveyed; 7 deep-extracted: 17.9% bio, 60.7% psycho, 21.4% social.) | Methods: Controlled treatment studies, symptom prediction studies and session-process ratings. | Blind spots: Family-focused treatment can imply that parents are the problem and leave neighbourhood conditions untouched. The mentalizing process study covered only three therapies, and one trial sample was 85.2% White [P-5D3BA1AEF2].
- **cognitive_psychology**: Cognitive psychology links CD to impaired emotion recognition, learning from punishment and emotion regulation [P-36814B33EC]. Executive deficits are present but not shown to be specific to CD [P-4A9D63864E]. (7 surveyed; 3 deep-extracted: 51.7% bio, 44.0% psycho, 4.3% social.) | Methods: Case-control comparison on laboratory tasks. | Blind spots: A deficit on a task may be an adaptation to a threatening setting, which the laboratory cannot reveal. Social context makes up only a small share of this framing.
- **developmental_psychology**: Developmental psychology treats CD as a pathway: harsh punishment predicted adolescent symptoms, and warmth predicted lower callous-unemotional traits [P-C9F8B123A8]. It views those traits as conscience development gone awry [P-222761F7B9]. (22 surveyed; 4 deep-extracted: 26.3% bio, 50.0% psycho, 23.7% social.) | Methods: Longitudinal cohorts, mediation analysis and developmental theory. | Blind spots: Pathway models can make one outcome look inevitable, although most children with earlier disruptive diagnoses do not develop CD [P-D397853111]. Unmeasured social conditions may lie behind parenting effects.
- **epidemiology**: Epidemiology measures how common CD is and what surrounds it, reporting 9.5% lifetime prevalence from retrospective US interviews [P-8F1F934B73]. It also shows that estimates depend heavily on the instrument [P-E11EF16867]. (76 surveyed; 8 deep-extracted: 30.9% bio, 34.4% psycho, 34.7% social.) | Methods: National surveys, health records, cohort studies and meta-analysis. | Blind spots: Counting rule violations assumes that the rules and their enforcement are neutral. Health records capture who is diagnosed, not everyone affected [P-4F7EDF02CA].
- **public_health**: Public health scrutiny reveals how poorly the field reports race: 13 of 136 original articles contained such data, none collected after 2016 [P-F6B1FD43C3]. (4 surveyed; 1 deep-extracted: 10.0% bio, 15.0% psycho, 75.0% social.) | Methods: Structured review of published research. | Blind spots: A review of reporting cannot estimate the true size of disparities. Only one paper was extracted, so prevention and policy are barely covered.
- **sociology**: A thesis setting psychiatric beside sociological perspectives finds that participants often portrayed bad behaviour as adaptive and purposive [P-AD11AF4AB1]. (3 surveyed; 1 deep-extracted: 5.0% bio, 20.0% psycho, 75.0% social.) | Methods: Qualitative research and critique of diagnostic criteria. | Blind spots: Stressing purpose may understate harm to victims and to the young people themselves. One unpublished thesis cannot represent the discipline.
- **history_of_psychiatry**: History traces how juvenile misconduct became a diagnosis and exposes tension between child psychiatry's expansive goals and limited authority [P-179D5670BE]. (1 surveyed; 1 deep-extracted: 5.0% bio, 10.0% psycho, 85.0% social.) | Methods: Historical analysis of diagnosis and delinquency from 1900 to 2013. | Blind spots: Showing that a category has a contested past does not show whether it is useful now. The account is a single study.
- **philosophy_of_psychiatry**: Philosophical analysis asks whether children meeting the criteria truly have a harmful dysfunction, and finds the claim's basis pragmatic rather than scientific [P-1AC4FF266F]. (3 surveyed; 1 deep-extracted: 30.0% bio, 35.0% psycho, 35.0% social.) | Methods: Conceptual analysis using harmful dysfunction criteria. | Blind spots: The analysis addressed DSM-III-R and predates later genetic and imaging work. Philosophical and critical coverage is sparse: 3 papers were deep-extracted across the whole approach, there is no critical psychiatry paper, and the one bioethics and law paper surveyed was not extracted.

### Theory Comparisons
- **Multifactorial neurodevelopmental model** [mainstream_consensus]: CD arises from genetic and environmental risk factors and their interplay, with associated differences in limbic structure and stress reactivity [P-F49DDC1F57]. | Evidence: Supported by twin evidence of gene-environment interaction [P-66549501EA] and by a 15-cohort imaging analysis, though the brain differences were subtle [P-D9A11D466F]. Molecular genetic findings await replication. | Mainstream: This is the prevailing framework in recent clinical reviews.
- **Callous-unemotional subtype** [mainstream_consensus]: Callous-unemotional traits identify a clinically important and etiologically distinct subgroup of young people with conduct problems [P-222761F7B9]. | Evidence: Supported by poorer prognosis and treatment response [P-D397853111] and by differing amygdala responses in a small study of 46 boys [P-035C1F141D]. The proportion identified varies from 10% to 50% by sample and informant [P-8F01B0AA91]. | Mainstream: Adopted in DSM-5 as a specifier with less stigmatising wording.
- **Parenting and coercive environment pathway** [mainstream_consensus]: Harsh early parenting contributes to adolescent CD symptoms and, through them, to adult substance crime [P-C9F8B123A8]. | Evidence: Based on longitudinal mediation in 753 participants, which supports but does not prove causation. The success of parent training is consistent with it [P-A1CA73B10C]. | Mainstream: Accepted as one strand of a multifactorial account; genetic predisposition also influences exposure to high-risk environments [P-534FC516A2].
- **Mentalizing deficit model** [active_debate]: Difficulty understanding mental states is a potential mechanism of CD, so strengthening mentalizing may help [P-77A44602B0]. | Evidence: Evidence is preliminary: a trial protocol without efficacy results and a process study of fifteen sessions from three therapies, which did not rate CD outcomes [P-03E46B3642]. | Mainstream: Regarded as a developing approach alongside established parent- and family-based treatment [P-F49DDC1F57].
- **Harmful dysfunction critique** [active_debate]: Meeting criteria for CD does not by itself show that a child has a disorder, because an underlying dysfunction has not been demonstrated scientifically [P-1AC4FF266F]. | Evidence: A conceptual argument aimed at DSM-III-R. Predictive findings show that the diagnosis is informative, but prediction alone does not establish dysfunction [P-59C7AF1D67]. | Mainstream: Mainstream research cites heritability and brain differences in support of the diagnosis, while psychiatrists interviewed still regarded the construct as controversial [P-475F43D6E0].
- **Conduct problems as purposive adaptation** [heterodox_minority]: Behaviour labelled CD can serve adaptive and purposive functions for the young people concerned [P-AD11AF4AB1]. | Evidence: Drawn from one qualitative thesis. It is consistent with concern about diagnostic bias against African American and Latino adolescents [P-CD38AA2B03], but the bias evidence does not test it. | Mainstream: Clinical reviews continue to describe CD as a disorder needing treatment [P-F49DDC1F57]; critics of its disorder status also hold that the behaviour merits serious attention [P-1AC4FF266F].
