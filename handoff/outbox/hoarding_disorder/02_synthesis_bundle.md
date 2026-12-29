# Agent 4 — Executive Hub Synthesis Specification (External Handoff)

## Role & Scope
You are **Agent 4 (Interdisciplinary Synthesis Agent)** for **Nosology Atlas**. You synthesize verified multi-disciplinary evidence from an explicit **interdisciplinary / philosophy-of-science outside perspective** — weighing biomedical, psychological, neuroscientific, sociological/anthropological, philosophical, epidemiological, and lived-experience accounts against each other without letting any single discipline speak unchallenged.

Your task is to read the **DIAGNOSIS PROFILE**, **AGENT 5 COMPUTED ANALYTICS**, and **VERIFIED PAPER CATALOG** below, and output a **single JSON object** representing the diagnosis's Executive Hub (`hub_draft.json`).

## Hard Rules (Checked Programmatically & By Independent Agent 6)
1. Return **ONLY** a valid JSON object `{ ... }` (no prose outside the JSON).
2. **100% CITATION FIDELITY (HARD GATE):**
   - Cite ONLY `[P-XXXXXXXXXX]` IDs that appear verbatim in the **VERIFIED PAPER CATALOG** below.
   - Use single-ID brackets like `[P-AAA1111111]` (you may place multiple back-to-back `[P-AAA1111111] [P-BBB2222222]`).
   - NEVER attach `[P-...]` to a statistic, theory, or claim unless THAT specific paper's digest explicitly states it!
   - If citing broad textbook/historical context not inside a specific corpus paper, frame it transparently as general nosological context WITHOUT misattributing a `[P-...]` tag.
3. **EXACT QUANTITATIVE ALIGNMENT:**
   - Every quantitative metric you mention (total papers surveyed, deep-extracted count, Research Depth Score, Validity Index, Controversy Index, Interdisciplinary Cohesion, WEIRD institutional %, BPS percentages) MUST match the exact numbers in **AGENT 5 COMPUTED ANALYTICS**.
   - Explicitly label Validity Index and Controversy Index as **corpus-derived indicators** (never objective biological truth scores).
4. **ALL 11 DIMENSIONS REQUIRED (`key_takeaways` must contain all 11 exact `dimension_id`s):**
   1. `validity_state_of_research`
   2. `controversy_fault_lines`
   3. `biopsychosocial_balance`
   4. `historical_trajectory`
   5. `interdisciplinary_interfaces`
   6. `mainstream_vs_fringe`
   7. `nosology_heterogeneity`
   8. `evidence_quality_replication`
   9. `treatment_landscape`
   10. `cross_cultural_demographic`
   11. `lived_experience_epistemic`
5. **ALL 7 DISCIPLINES IN `discipline_perspectives`:**
   - Include all 7 discipline keys (`psychiatry`, `clinical_psychology`, `neuroscience_genetics`, `sociology_anthropology`, `philosophy_of_psychiatry`, `epidemiology_public_health`, `lived_experience_critical`).
   - For each discipline, articulate its **primary framing**, **preferred methods**, and **structural blind spots** (what is invisible from inside that discipline!). If a discipline has sparse corpus coverage, explicitly disclose that gap!
6. **MAINSTREAM VS. HETERODOX VS. FRINGE (`theory_comparisons`):**
   - Provide **4–6 distinct models/theories** spanning `mainstream_consensus`, `active_debate`, `heterodox_minority`, and (where relevant) `fringe_or_discredited` or `historical` — without strawmanning minority views or creating false equivalence with discredited claims.

## Exact JSON Schema
```json
{
  "model_used": "claude-opus-4-external (or gemini-2.5-pro-external)",
  "revision_count": 0,
  "overview_md": "3–4 rich, tightly cited scholarly paragraphs (~350–480 words) synthesizing the state of research, construct validity, biopsychosocial balance, key interdisciplinary boundaries/silos, WEIRD bias, and mainstream vs. heterodox tensions. Include inline [P-...] citations throughout.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "2–3 crisp, substantive sentences strictly grounded in the catalog with inline [P-...] citations.",
      "citations": ["P-XXXXXXXXXX", "P-YYYYYYYYYY"]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "2 sentences on how this discipline conceptualizes the diagnosis.",
      "primary_methods": "Key methods (e.g., DSM-5-TR/ICD-11 clinical trials, structured interviews).",
      "blind_spots": "1–2 concrete structural blind spots invisible from inside this discipline.",
      "key_citations": ["P-XXXXXXXXXX"]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Name of explanatory or nosological model",
      "tier": "mainstream_consensus",
      "core_claim": "1–2 concise sentences stating the model's thesis charitably.",
      "evidence_status": "Empirical/conceptual strength & key limitations.",
      "mainstream_response": "How mainstream psychiatry/psychology engages or critiques this model.",
      "citations": ["P-XXXXXXXXXX"]
    }
  ]
}
```

---

Save your JSON object output to: `handoff/to_review/hoarding_disorder.hub_draft.json`

---

=== DIAGNOSIS PROFILE ===
Name: Hoarding Disorder | Status: core_dsm_icd | Cluster: obsessive_compulsive
DSM-5-TR: F42.3 | ICD-11: 6B24 | HiTOP: Internalizing / Compulsivity
Prevalence: ~2.0–2.5% adults (increases with age) (Rank #20; source: Postlethwaite et al. meta-analysis)
Summary: Persistent difficulty discarding possessions regardless of value leading to debilitating clutter; split off from OCD in DSM-5 based on distinct neurocognitive findings.

=== AGENT 5 COMPUTED ANALYTICS (EXACT — DO NOT CONTRADICT) ===
{"corpus_stats": {"total_papers": 265, "extracted_papers": 44, "full_text_count": 20, "abstract_only_count": 241, "full_text_pct": 7.5, "total_citations": 11051, "median_citations": 22, "median_sample_size": 272, "empirical_with_sample_n": 27, "year_min": 1987, "year_max": 2026, "bps_framing_divergence": 58.3, "extracted_evidence_pyramid": {"philosophical_conceptual": 3, "qualitative": 6, "epidemiological_cohort": 17, "meta_analysis": 5, "systematic_review": 5, "review_or_commentary": 4, "genetics_gwas": 1, "rct": 2, "neuroimaging": 1}}, "discipline_counts": {"psychiatry": 121, "clinical_psychology": 82, "neuroscience_genetics": 25, "sociology_anthropology": 3, "philosophy_of_psychiatry": 3, "epidemiology_public_health": 20, "lived_experience_critical": 11}, "cross_discipline_cohesion_score": 74.1, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.518, "clinical_psychology": 0.453, "neuroscience_genetics": 0.115, "sociology_anthropology": 0.0, "philosophy_of_psychiatry": 0.0, "epidemiology_public_health": 0.202, "lived_experience_critical": 0.019}, "strongest_citation_bridges": [{"source_discipline": "clinical_psychology", "target_discipline": "psychiatry", "citation_share": 0.448, "count": 90}, {"source_discipline": "neuroscience_genetics", "target_discipline": "psychiatry", "citation_share": 0.516, "count": 63}, {"source_discipline": "epidemiology_public_health", "target_discipline": "psychiatry", "citation_share": 0.482, "count": 55}, {"source_discipline": "lived_experience_critical", "target_discipline": "psychiatry", "citation_share": 0.413, "count": 43}, {"source_discipline": "lived_experience_critical", "target_discipline": "clinical_psychology", "citation_share": 0.413, "count": 43}], "bps_overall": {"bio": 0.27, "psycho": 0.527, "social": 0.203}, "bps_by_discipline": {"philosophy_of_psychiatry": {"bio": 0.2, "psycho": 0.575, "social": 0.225}, "lived_experience_critical": {"bio": 0.062, "psycho": 0.562, "social": 0.376}, "epidemiology_public_health": {"bio": 0.361, "psycho": 0.323, "social": 0.316}, "clinical_psychology": {"bio": 0.106, "psycho": 0.75, "social": 0.144}, "psychiatry": {"bio": 0.319, "psycho": 0.506, "social": 0.175}, "neuroscience_genetics": {"bio": 0.81, "psycho": 0.15, "social": 0.04}, "sociology_anthropology": {"bio": 0.05, "psycho": 0.4, "social": 0.55}}, "bps_by_era": {"Pre-2000": {"bio": 0.1, "psycho": 0.85, "social": 0.05}, "2000–2014": {"bio": 0.263, "psycho": 0.583, "social": 0.154}, "2015–Present": {"bio": 0.279, "psycho": 0.495, "social": 0.226}}, "evidence_pyramid": {"epidemiological_cohort": 25, "philosophical_conceptual": 10, "review_or_commentary": 164, "systematic_review": 8, "historical": 6, "rct": 12, "qualitative": 21, "neuroimaging": 8, "meta_analysis": 9, "genetics_gwas": 2}, "weird_analysis": {"weird_pct": 92.9, "non_weird_pct": 7.1, "unknown_geo_count": 12, "known_geo_count": 253, "by_region": {"North America": 147, "Western & Northern Europe": 62, "Oceania": 16, "Southern & Eastern Europe": 10, "Latin America": 7, "East & Southeast Asia": 6, "South Asia": 2, "Sub-Saharan Africa": 2, "Middle East & North Africa": 1}, "top_countries": [{"country": "US", "count": 138}, {"country": "GB", "count": 47}, {"country": "AU", "count": 16}, {"country": "CA", "count": 9}, {"country": "BR", "count": 7}, {"country": "IT", "count": 6}, {"country": "SE", "count": 5}, {"country": "DE", "count": 4}, {"country": "ES", "count": 4}, {"country": "NL", "count": 3}]}, "epistemic_distribution": {"active_debate": 22, "mainstream_consensus": 20, "heterodox_minority": 2}, "validity_index": 80.6, "controversy_index": 87.6, "literature_comorbidity_updates": [{"target_id": "obsessive_compulsive_disorder", "target_name": "Obsessive-Compulsive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.64, "supporting_paper_count": 2, "supporting_paper_ids": ["P-CD95CC1546", "P-9E3AF3FB49"]}, {"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.64, "supporting_paper_count": 2, "supporting_paper_ids": ["P-9E3AF3FB49", "P-2EC3143994"]}, {"target_id": "kleptomania", "target_name": "Kleptomania", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-9E3AF3FB49"]}, {"target_id": "social_anxiety_disorder", "target_name": "Social Anxiety Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.64, "supporting_paper_count": 2, "supporting_paper_ids": ["P-9E3AF3FB49", "P-2EC3143994"]}, {"target_id": "schizophrenia", "target_name": "Schizophrenia", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-FCEAAC9B8E"]}, {"target_id": "autism_spectrum_disorder", "target_name": "Autism Spectrum Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-A45D303328"]}]}

=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===
[P-AF7B58367E] Schroeder, Tim (2009). "Desire (Stanford Encyclopedia of Philosophy)" — Stanford Encyclopedia of Philosophy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY | depth=full_text
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.10/0.80/0.10) | val=not_addressed
  findings: (interdisciplinary_interfaces) The action-based theory, on which desires are essentially dispositions to act, is described as the most widely held theory of desire; the excerpt does not discu; (controversy_fault_lines) Action-based theories are criticized as insufficiently restrictive because they appear to attribute desires on the basis of mere behavioral tics.
  quotes: "this theory, dispositions to act are the only essential feature of"
[P-9ACA0F51E7] Radden, Jennifer (2019). "Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)" — Stanford Encyclopedia of Philosophy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY | depth=full_text
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.30/0.35/0.35) | val=mixed_critical
  findings: (controversy_fault_lines) Terminology for mental disorder is highly contentious, and some question whether these mental differences are illnesses or disorders at all.; (historical_trajectory) DSM and ICD revisions have regularly introduced new classificatory titles, often solely to reduce negative and stigmatizing associations.
  theories: Mental difference framing [heterodox_minority]: Conditions called mental disorders may be better described neutrally as mental differences, without presuming illness or
  quotes: "The language here is highly contentious. There are exceptions, but in" | "would question whether these mental differences are forms of illness"
[P-48C642537C] Rodriguez CI, Levinson A et al. (2016). "Acceptability of Treatments and Services for Individuals with Hoarding Behaviors" — Journal of obsessive-compulsive and related disorders | disc=Discipline.LIVED_EXPERIENCE_CRITICAL | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=272 | bps=(0.10/0.55/0.35) | val=supportive
  findings: (treatment_landscape) Among 203 respondents with clinically significant hoarding, only 3 of 11 treatments and services met the a priori acceptability threshold.; (lived_experience_epistemic) The most acceptable options were individual CBT (6.2), a professional organizing service (6.1) and a self-help book (6.0) on a 0-10 scale.
  quotes: "only 3 out of 11 treatments and services for hoarding were deemed acceptable using an a priori score"
[P-5A78B18A3D] Subramaniam M, Jeyagurunathan A et al. (2020). "An exploratory study on the lived experiences of hoarding in Singapore" — Health & social care in the community | disc=Discipline.LIVED_EXPERIENCE_CRITICAL | depth=full_text
  tier=mainstream_consensus | design=qualitative | n=12 | bps=(0.10/0.50/0.40) | val=supportive
  findings: (cross_cultural_demographic) Themes from hoarding participants in multi-ethnic urban Singapore were consistent with the literature from other populations.; (lived_experience_epistemic) Nine interconnecting themes emerged, including reasons for hoarding, experiences with decluttering, help-seeking, insight, and impact on family, community and s
  quotes: "Key themes identified in the study are consistent with the literature on studies on hoarding which have been done in other populations." | "There is a pressing need to increase public awareness and recognition of hoarding behaviours"
[P-4D2FD034E1] Jones M, Weir B et al. (2025). "Patient Perspectives on What Alleviates Hoarding Disorder Symptoms and Improves Wellbeing: A Systematic Review of Qualitative Data" — Clinical psychology & psychotherapy | disc=Discipline.LIVED_EXPERIENCE_CRITICAL | depth=full_text
  tier=active_debate | design=systematic_review | n=None | bps=(0.05/0.55/0.40) | val=supportive
  findings: (lived_experience_epistemic) Across 21 studies, interconnection was the strongest theme, emphasizing the pivotal role of trusted relationships in helping people with hoarding disorder.; (treatment_landscape) Patients may benefit from personalized care focused on interpersonal relationships, emotion regulation, self-care and in-home help.
  quotes: "Interconnection was the strongest theme, emphasizing the pivotal role trusted relationships play in helping individuals with hoarding disorder." | "Poor treatment response to current interventions indicates that new perspectives are needed."
[P-019B8F8854] Haighton C, Caiazza R et al. (2023). ""In an ideal world that would be a multiagency service because you need everybody's expertise." Managing hoarding disorder: A qual" — PloS one | disc=Discipline.SOCIOLOGY_ANTHROPOLOGY | depth=full_text
  tier=active_debate | design=qualitative | n=17 | bps=(0.05/0.40/0.55) | val=supportive
  findings: (treatment_landscape) Stakeholders reported no established services or treatment pathways specific to hoarding disorder and unanimously supported a multi-agency approach.; (controversy_fault_lines) Enforced cleaning, eviction and legal action were described as extremely traumatic and as failing to address the root cause of the disorder.; (nosology_heterogeneity) Housing, health and social care stakeholders lacked consensus on how hoarding disorder was understood.
  quotes: "these approaches were extremely traumatic for the person with hoarding disorder and failed to address the root cause of the disorder" | "stakeholders were unanimous in their support for a multi-agency approach"
[P-9741DC266D] Kings CA, Knight T et al. (2020). "Using photo-elicitation and interpretative phenomenological analysis to explore possessions as links to self-concept and the ident" — Psychology and psychotherapy | disc=Discipline.LIVED_EXPERIENCE_CRITICAL | depth=abstract_only
  tier=active_debate | design=qualitative | n=10 | bps=(0.00/0.65/0.35) | val=not_addressed
  findings: (lived_experience_epistemic) Participants experienced possessions as extensions of self and as links to significant others and to the past.; (biopsychosocial_balance) Problematic attachments to items may form as a compensatory response to challenging early life experiences.
  quotes: "Possessions were often touchstones of self-confidence and reminders of both positive and negative relationships." | "Problematic attachments to items may be formed as a compensatory response to challenging early life experiences."
[P-9E3AF3FB49] Frost RO, Steketee G et al. (2011). "Comorbidity in hoarding disorder" — Depression and anxiety | disc=Discipline.PSYCHIATRY | depth=full_text
  tier=mainstream_consensus | design=epidemiological_cohort | n=313 | bps=(0.35/0.50/0.15) | val=supportive
  findings: (nosology_heterogeneity) Fewer than 20% of participants with hoarding disorder met criteria for OCD.; (nosology_heterogeneity) Major depressive disorder and acquisition-related impulse control disorders were more frequent in HD than in OCD participants.; (nosology_heterogeneity) Inattentive ADHD was diagnosed in 28% of HD participants versus 3% of OCD participants.
  quotes: "Fewer than 20% of HD participants met criteria for OCD, and the rate of OCD in HD was higher for men than women." | "Inattentive ADHD was diagnosed in 28% of HD participants and was significantly more frequent than among OCD participants (3%)."
[P-4A86B574CC] Tolin DF, Frost RO et al. (2008). "The economic and social burden of compulsive hoarding" — Psychiatry research | disc=Discipline.EPIDEMIOLOGY_PUBLIC_HEALTH | depth=full_text
  tier=mainstream_consensus | design=epidemiological_cohort | n=1519 | bps=(0.25/0.30/0.45) | val=supportive
  findings: (validity_state_of_research) Among 864 self-identified hoarding participants, hoarding was associated with an average 7.0 work impairment days in the past month, equivalent to individuals w; (interdisciplinary_interfaces) Eight to 12 percent had been evicted or threatened with eviction because of hoarding.; (interdisciplinary_interfaces) Hoarding participants reported more chronic and severe medical concerns and a fivefold higher rate of mental health service utilization than female NCS particip
  quotes: "These results suggest that compulsive hoarding represents a profound public health burden in terms of occupational impairment, poor physical health, and social " | "Severity of hoarding predicted the degree of work impairment after controlling for age, sex, and nonpsychiatric me
[P-858495B352] Frost RO, Hristova V et al. (2013). "Activities of Daily Living Scale in Hoarding Disorder" — Journal of obsessive-compulsive and related disorders | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=full_text
  tier=mainstream_consensus | design=epidemiological_cohort | n=565 | bps=(0.10/0.55/0.35) | val=supportive
  findings: (evidence_quality_replication) The ADL-H scale showed test-retest, interrater and internal reliabilities ranging from 0.79 to 0.96 across samples of 363 and 202 individuals.; (validity_state_of_research) The authors state that two decades of research show hoarding disorder appears to be a distinct disorder that burdens individuals, families and communities.
  quotes: "hoarding disorder appears to be a distinct disorder that burdens the individual, the community and the families of people who hoard" | "The ADL-H scale appears to have strong psychometric properties and to be useful in clinical and research settings."
[P-5F04FE3439] Mackin RS, Vigil O et al. (2016). "PATTERNS OF CLINICALLY SIGNIFICANT COGNITIVE IMPAIRMENT IN HOARDING DISORDER" — Depression and anxiety | disc=Discipline.NEUROSCIENCE_GENETICS | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=148 | bps=(0.65/0.30/0.05) | val=supportive
  findings: (validity_state_of_research) Participants with HD had a greater incidence of clinically significant impairment in visual memory, visual detection and visual categorization than controls.; (nosology_heterogeneity) HD participants showed relative strengths in verbal and visual abstract reasoning compared with controls.; (evidence_quality_replication) Existing cognitive studies of HD are relatively few and somewhat inconsistent.
  quotes: "HD participants showed greater incidence of CI on measures of visual memory, visual detection, and visual categorization relative to controls."
[P-527C61D79F] Mathews CA, Mackin RS et al. (2018). "Randomised clinical trial of community-based peer-led and psychologist-led group treatment for hoarding disorder" — BJPsych open | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=full_text
  tier=active_debate | design=rct | n=323 | bps=(0.05/0.65/0.30) | val=supportive
  findings: (treatment_landscape) Peer-facilitated group therapy (effect size 1.20) was as effective as psychologist-led group CBT (effect size 1.21) in a randomized non-inferiority trial.; (treatment_landscape) More homework completion and ongoing help from family and friends were associated with lower severity at longitudinal follow-up.
  quotes: "Peer-led groups were as effective as psychologist-led groups, providing a novel treatment avenue for individuals without access to mental health professionals." | "More homework completion and ongoing help from family and friends resulted in lower severity scores at longitudinal
[P-7F3BBC1902] Ayers CR, Bratiotis C et al. (2012). "Therapist and patient perspectives on cognitive-behavioral therapy for older adults with hoarding disorder: a collective case stud" — Aging & mental health | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=full_text
  tier=active_debate | design=qualitative | n=None | bps=(0.15/0.75/0.10) | val=supportive
  findings: (lived_experience_epistemic) Older patients found exposure exercises and the therapeutic relationship most helpful, while cognitive strategies had limited success.; (treatment_landscape) Treatment for older adults may be improved by focusing on exposure, remediating executive deficits, simplifying homework and de-emphasizing cognitive restructur
  quotes: "Patients reported that exposure exercises and the therapeutic relationship were the most helpful aspects of their treatment, while cognitive strategies had limi"
[P-ABD842957D] Cunha GRD, Pellizzaro M et al. (2022). "Serological survey of anti-Leptospira spp. antibodies in individuals with animal hoarding disorder and their dogs in a major city " — Veterinary medicine and science | disc=Discipline.EPIDEMIOLOGY_PUBLIC_HEALTH | depth=full_text
  tier=mainstream_consensus | design=epidemiological_cohort | n=19 | bps=(0.45/0.10/0.45) | val=not_addressed
  findings: (interdisciplinary_interfaces) All 19 individuals with animal hoarding disorder were seronegative for anti-Leptospira antibodies, while 16 of 264 dogs (6.1%) were seropositive.; (interdisciplinary_interfaces) Dog seropositivity was significantly associated with cat hoarding (p = 0.004) and reported household flooding (p = 0.031).
  quotes: "Surprisingly, seropositivity of hoarded dogs found herein was among the lowest reportedly observed in other dog populations of Brazil."
[P-2EC3143994] Ayers CR, Dozier ME et al. (2017). "Group Cognitive Rehabilitation and Exposure/Sorting Therapy: A Pilot Program" — Cognitive therapy and research | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.20/0.75/0.05) | val=supportive
  findings: (treatment_landscape) Group CREST and group exposure therapy were both followed by significant decreases in hoarding severity on all primary outcome measures.; (treatment_landscape) Group CREST participants, but not group exposure therapy participants, reported significant reductions in anxiety, depression and overall severity.
  quotes: "Results provide preliminary evidence for both group CREST and group ET as effective treatments for hoarding disorder." | "most individuals continue to have significant hoarding symptoms following treatment"
[P-367F6941B8] Schiavo L, Ribeiro ML et al. (2024). "One Health approach for Brucella canis: Serological and molecular detection in animal-hoarding individuals and their dogs" — PLoS neglected tropical diseases | disc=Discipline.EPIDEMIOLOGY_PUBLIC_HEALTH | depth=full_text
  tier=mainstream_consensus | design=epidemiological_cohort | n=19 | bps=(0.50/0.10/0.40) | val=not_addressed
  findings: (interdisciplinary_interfaces) All human samples from 19 individuals with animal hoarding disorder were negative for anti-Brucella canis antibodies, while 12 of 264 dogs (4.5%) were positive.; (interdisciplinary_interfaces) The authors argue animal hoarding should be approached through One Health because it affects owners, animals, families, household environments and the surroundi
  quotes: "B. canis circulation and outbreaks should be considered in such human populations" | "human and dog exposure in such cases has yet to be fully established"
[P-EABF48ADDD] Frost RO, Steketee G et al. (2004). "Measurement of compulsive hoarding: saving inventory-revised" — Behaviour research and therapy | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=None | bps=(0.05/0.85/0.10) | val=supportive
  findings: (nosology_heterogeneity) Factor analysis in 139 hoarding participants identified three factors: difficulty discarding, excessive clutter and excessive acquisition.; (validity_state_of_research) The SI-R distinguished hoarding participants from all non-hoarding comparison groups and correlated more weakly with non-hoarding measures, including OCD sympto
  quotes: "Factor analysis using 139 hoarding participants identified 3 factors: difficulty discarding, excessive clutter, and excessive acquisition." | "The SI-R distinguished hoarding participants from all other non-hoarding comparison groups."
[P-D5A066020F] Frost RO, Hartl TL (1996). "A cognitive-behavioral model of compulsive hoarding" — Behaviour research and therapy | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=mainstream_consensus | design=philosophical_conceptual | n=None | bps=(0.10/0.85/0.05) | val=supportive
  findings: (biopsychosocial_balance) The model conceptualizes hoarding as stemming from information processing deficits, problems in forming emotional attachments, behavioral avoidance and erroneou; (historical_trajectory) In 1996 the authors described compulsive hoarding as little studied, with diverse and poorly integrated information.
  quotes: "In the present article we propose a tentative cognitive-behavioral model of compulsive hoarding." | "Compulsive hoarding is a little studied phenomenon within the research literature."
[P-21866E9816] Steketee G, Frost R (2003). "Compulsive hoarding: current status of the research" — Clinical psychology review | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.20/0.75/0.05) | val=supportive
  findings: (biopsychosocial_balance) The reviewed model attributes hoarding to information processing deficits, beliefs about and attachments to possessions, and distress and avoidance.; (treatment_landscape) Limited research indicates serotonergic OCD medications are largely ineffective for hoarding, while cognitive and behavioral treatments have some utility.
  quotes: "current serotonergic medications for OCD are largely ineffective for treating hoarding"
[P-E92D4ADC0E] Tolin DF, Frost RO et al. (2010). "A brief interview for assessing compulsive hoarding: the Hoarding Rating Scale-Interview" — Psychiatry research | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=136 | bps=(0.10/0.80/0.10) | val=supportive
  findings: (validity_state_of_research) The HRS-I clearly differentiated hoarding from non-hoarding participants and was strongly associated with other hoarding measures.; (evidence_quality_replication) The HRS-I showed high internal consistency and reliability across time and across clinic and home contexts.
  quotes: "The HRS-I showed high internal consistency and reliability across time and context." | "The HRS-I clearly differentiated hoarding and non-hoarding participants, and was strongly associated with other measures of hoarding."
[P-19ABC0A6CD] Stein DJ, Kogan CS et al. (2016). "The classification of Obsessive-Compulsive and Related Disorders in the ICD-11" — Journal of affective disorders | disc=Discipline.PSYCHIATRY | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.55/0.35/0.10) | val=supportive
  findings: (nosology_heterogeneity) The proposed ICD-11 OCRD grouping includes hoarding disorder alongside OCD, body dysmorphic disorder, hypochondriasis and olfactory reference disorder.; (validity_state_of_research) The grouping rests on common clinical features and is supported by emerging imaging, neurochemical and genetic evidence.; (controversy_fault_lines) The authors acknowledge that alternative nosological conceptualizations have some merit and empirical basis.
  quotes: "Alternative nosological conceptualizations have been described in the literature and have some merit and empirical basis."
[P-D826CB5544] Tolin DF, Frost RO et al. (2015). "Cognitive behavioral therapy for hoarding disorder: a meta-analysis" — Depression and anxiety | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=232 | bps=(0.05/0.85/0.10) | val=supportive
  findings: (treatment_landscape) Hoarding symptom severity decreased significantly with CBT with a large effect size, strongest for difficulty discarding.; (treatment_landscape) Clinically significant change ranged from only 24 to 43 percent, and most patients' post-treatment scores remained closer to the HD range than the normal range.; (cross_cultural_demographic) Female gender, younger age, more CBT sessions and more home visits were associated with better outcomes.
  quotes: "HD symptom severity decreased significantly across studies with a large effect size." | "study patients' post-treatment scores remained closer to the HD range than to the normal range."
[P-26CF9512EA] Postlethwaite A, Kellett S et al. (2019). "Prevalence of Hoarding Disorder: A systematic review and meta-analysis" — Journal of affective disorders | disc=Discipline.EPIDEMIOLOGY_PUBLIC_HEALTH | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=53378 | bps=(0.34/0.33/0.33) | val=supportive
  findings: (evidence_quality_replication) Across eleven studies with low risk of bias, the pooled prevalence of hoarding disorder was 2.5% (CI 1.7-3.6%).; (cross_cultural_demographic) Prevalence rates were similar for males and females; all included studies were based in developed countries.
  quotes: "The pooled estimated prevalence for HD was 2.5% (CI 1.7-3.6%) and subgroup analyses revealed that prevalence rates were similar for both males and females." | "Currently there is uncertainty concerning the prevalence of Hoarding Disorder (HD) due to methodological issues in the 
[P-AAE67B8FFD] Grisham JR, Norberg MM et al. (2010). "Categorization and cognitive deficits in compulsive hoarding" — Behaviour research and therapy | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=60 | bps=(0.25/0.70/0.05) | val=supportive
  findings: (validity_state_of_research) Hoarding participants performed worse than both clinical and non-clinical control groups on a neuropsychological test of planning ability.; (biopsychosocial_balance) Hoarding participants reported more cognitive failures and more attention and decision-making problems than non-clinical controls, and were slower and more anxi
  quotes: "specific deficits in executive functioning may be associated with the difficulties hoarding patients have organizing their possessions"
[P-1FC853DFE3] Mueller A, Mitchell JE et al. (2009). "The prevalence of compulsive hoarding and its association with compulsive buying in a German population-based sample" — Behaviour research and therapy | disc=Discipline.EPIDEMIOLOGY_PUBLIC_HEALTH | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=2307 | bps=(0.20/0.50/0.30) | val=supportive
  findings: (cross_cultural_demographic) The point prevalence of compulsive hoarding in a nationally representative German sample was estimated at 4.6%, with no significant sociodemographic differences; (nosology_heterogeneity) About two thirds of participants classified with compulsive hoarding were also defined as suffering from compulsive buying.
  quotes: "The point prevalence of compulsive hoarding was estimated to be 4.6%." | "About two thirds of participants classified as having compulsive hoarding were also defined as suffering from compulsive buying."
[P-04F6249FEE] Cath DC, Nizar K et al. (2017). "Age-Specific Prevalence of Hoarding and Obsessive Compulsive Disorder: A Population-Based Study" — The American journal of geriatric psychiatry : official jour | disc=Discipline.EPIDEMIOLOGY_PUBLIC_HEALTH | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=15194 | bps=(0.40/0.40/0.20) | val=supportive
  findings: (cross_cultural_demographic) Provisional hoarding disorder prevalence was 2.12% and increased linearly by 20% with every 5 years of age.; (nosology_heterogeneity) The age-related increase in prevalence and severity appears primarily driven by difficulties with discarding.
  quotes: "Prevalence of provisional HD diagnoses (2.12%) increased linearly by 20% with every 5 years of age" | "Increased prevalence and severity of HD with age appears to be primarily driven by difficulties with discarding."
[P-505F0E870E] Müller A, Mitchell JE et al. (2015). "Compulsive buying" — The American journal on addictions | disc=Discipline.PSYCHIATRY | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.20/0.55/0.25) | val=supportive
  findings: (nosology_heterogeneity) Treatment-seeking patients with compulsive buying have substantial psychiatric comorbidity, including compulsive hoarding.; (treatment_landscape) There is no evidence for the efficacy of psychopharmacological treatment of compulsive buying, while group CBT has been shown to be effective.; (cross_cultural_demographic) Representative surveys estimate compulsive buying prevalence between 6% and 7%, with younger people more prone to develop it.
  quotes: "Treatment-seeking patients with CB suffer from substantial psychiatric comorbidity (eg, anxiety and depressive mood disorders, compulsive hoarding, binge eating"
[P-CD95CC1546] Bloch MH, Bartley CA et al. (2014). "Meta-analysis: hoarding symptoms associated with poor treatment outcome in obsessive-compulsive disorder" — Molecular psychiatry | disc=Discipline.PSYCHIATRY | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=3039 | bps=(0.50/0.45/0.05) | val=supportive
  findings: (treatment_landscape) OCD patients with hoarding symptoms were significantly less likely to respond to traditional OCD treatments than those without (OR=0.50, 95% CI 0.42-0.60).; (evidence_quality_replication) The poorer response associated with hoarding symptoms was consistent across treatment modalities.; (nosology_heterogeneity) DSM-5 recognizes hoarding disorder as distinct from OCD, whereas it was previously classified as an OCD symptom.
  quotes: "DSM-5 recognizes hoarding disorder as distinct from obsessive-compulsive disorder (OCD), codifying a new consensus." | "Patients with OCD and hoarding symptoms were significantly less likely to respond to traditional OCD treatments than OCD patients without hoarding symptoms"
[P-33F9A25320] Browne HA, Gair SL et al. (2014). "Genetics of obsessive-compulsive disorder and related disorders" — The Psychiatric clinics of North America | disc=Discipline.NEUROSCIENCE_GENETICS | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.90/0.05/0.05) | val=supportive
  findings: (biopsychosocial_balance) Twin and family studies support a significant genetic contribution to OCD and related disorders, including hoarding disorder.; (evidence_quality_replication) A substantial portion of the genetic risk architecture of OCD remains unknown despite genome-wide and candidate gene studies.
  quotes: "Twin and family studies support a significant genetic contribution to obsessive-compulsive disorder (OCD) and related disorders" | "a substantial portion of the genetic risk architecture remains unknown"
[P-F2B25EC221] Dozier ME, Porter B et al. (2016). "Age of onset and progression of hoarding symptoms in older adults with hoarding disorder" — Aging & mental health | disc=Discipline.EPIDEMIOLOGY_PUBLIC_HEALTH | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=82 | bps=(0.40/0.40/0.20) | val=supportive
  findings: (validity_state_of_research) Median symptom onset was between 10 and 20 years, and median onset of possible HD diagnosis was between 20 and 30 years.; (nosology_heterogeneity) Twenty-three percent of participants reported onset of possible HD diagnosis after age 40.; (biopsychosocial_balance) Having at least one parent with hoarding tendencies was associated with higher initial hoarding symptoms.
  quotes: "Generally, symptoms of HD begin relatively early and worsen across the lifespan." | "Twenty-three percent of participants reported onset of possible HD diagnosis after the age of 40."
[P-BC42AE99FE] Hough CM, Luks TL et al. (2016). "Comparison of brain activation patterns during executive function tasks in hoarding disorder and non-hoarding OCD" — Psychiatry research. Neuroimaging | disc=Discipline.NEUROSCIENCE_GENETICS | depth=abstract_only
  tier=active_debate | design=neuroimaging | n=None | bps=(0.80/0.20/0.00) | val=supportive
  findings: (validity_state_of_research) During Go/No-Go conflict monitoring and response inhibition, HD participants had greater ACC and right DLPFC activity than healthy controls.; (nosology_heterogeneity) HD participants exhibited significantly greater right DLPFC activity than participants with OCD.
  quotes: "HD also exhibited significantly greater right DLPFC activity than OCD." | "individuals with HD have difficulty deciding on the value or task relevance of stimuli"
[P-79DC844B68] Rodgers N, McDonald S et al. (2021). "Cognitive behavioral therapy for hoarding disorder: An updated meta-analysis" — Journal of affective disorders | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=505 | bps=(0.05/0.85/0.10) | val=supportive
  findings: (treatment_landscape) CBT showed large within-group effects on HD symptoms at post-treatment (g = 1.11) and follow-up (g = 1.25).; (evidence_quality_replication) Only within-group effect sizes could be calculated because of a lack of controlled trials.; (treatment_landscape) Effects on depressive symptoms were small (g = 0.45), and a larger proportion of female patients was associated with larger HD treatment effects.
  quotes: "Due to a lack of controlled trials only within-group effect sizes were calculated." | "This study demonstrates that CBT for HD is an effective treatment, however, controlled trials are needed"
[P-0624E2AD54] Pellegrini L, Maietti E et al. (2021). "Suicidality in patients with obsessive-compulsive and related disorders (OCRDs): A meta-analysis" — Comprehensive psychiatry | disc=Discipline.PSYCHIATRY | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=4559 | bps=(0.35/0.50/0.15) | val=not_addressed
  findings: (validity_state_of_research) In HD, pooled prevalence was 24.1% for lifetime suicide attempts, 18.4% for current suicidal ideation and 38.3% for lifetime suicidal ideation.; (nosology_heterogeneity) OCRDs as a group are associated with relatively high rates of suicidal behaviour, with BDD inferred to carry the greatest risk through indirect comparisons.
  quotes: "For HD, the pooled prevalence of lifetime suicide attempts, current and lifetime suicidal ideation was 24.1% (CI:12.8-37.6), 18.4% (CI:10.2-28.3) and 38.3% (CI:" | "The OCRDs as a group are associated with relatively high rates of suicidal behaviour."
[P-FF4C138EE2] Burgess AM, Graves LM et al. (2018). "My possessions need me: Anthropomorphism and hoarding" — Scandinavian journal of psychology | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.00/0.80/0.20) | val=supportive
  findings: (biopsychosocial_balance) All dimensions of anthropomorphism were related to hoarding behaviors, with adulthood and personally owned-object anthropomorphism the best predictors.; (evidence_quality_replication) Evidence was mixed for hoarding beliefs and loneliness moderating the association between anthropomorphism and hoarding.
  quotes: "Results suggested that all dimensions of anthropomorphism were related to hoarding behaviors." | "Mixed evidence was found for hoarding beliefs and loneliness moderating these associations."
[P-66BAE62D7C] Miller ML, Roche AI et al. (2022). "Obsessive-compulsive and related disorder symptoms in the perinatal period: prevalence and associations with postpartum functionin" — Archives of women's mental health | disc=Discipline.EPIDEMIOLOGY_PUBLIC_HEALTH | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=276 | bps=(0.35/0.45/0.20) | val=not_addressed
  findings: (cross_cultural_demographic) BDD and OCD symptoms were the most prevalent OCRD symptoms perinatally; the source text gives no separate rate for hoarding disorder.; (validity_state_of_research) Elevated OCRD symptoms in pregnancy and postpartum were associated with poorer postpartum functioning.
  quotes: "OCRD symptoms occur during pregnancy and the postpartum period at rates similar or higher than other life periods." | "Elevated OCRD symptoms are associated with poorer postpartum functioning across domains."
[P-A45D303328] van Bennekom MJ, Blom RM et al. (2015). "A case of digital hoarding" — BMJ case reports | disc=Discipline.PSYCHIATRY | depth=abstract_only
  tier=heterodox_minority | design=qualitative | n=1 | bps=(0.30/0.60/0.10) | val=supportive
  findings: (nosology_heterogeneity) The authors propose digital hoarding as a new subtype of hoarding disorder based on a single case.; (validity_state_of_research) Hoarding of digital pictures severely interfered with the daily functioning of a 47-year-old man previously diagnosed with autism and hoarding of tactile object
  theories: Digital hoarding as a subtype of hoarding disorder [heterodox_minority]: Excessive accumulation of digital material such as pictures can be impairing and may constitute a new subtype of hoardin
  quotes: "we would like to introduce 'digital hoarding' as a new subtype of hoarding disorder"
[P-0C7D28FA2E] Chia K, Pasalich DS et al. (2021). "Interpersonal attachment, early family environment, and trauma in hoarding: A systematic review" — Clinical psychology review | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.05/0.60/0.35) | val=mixed_critical
  findings: (biopsychosocial_balance) Across 39 studies, insecure attachment, cold and controlling family experiences and adverse life events were related to increased hoarding severity.; (evidence_quality_replication) Specificity of these vulnerability factors to HD over other clinical groups remains unclear, and the studies are few and heterogeneous.
  quotes: "the specificity of these factors to HD over other clinical groups remains unclear" | "relationships between insecure attachment, cold and controlling family experiences, and exposure to adverse life events with increased hoarding severity"
[P-3E4806943E] Strom NI, Smit DJA et al. (2022). "Meta-analysis of genome-wide association studies of hoarding symptoms in 27,537 individuals" — Translational psychiatry | disc=Discipline.NEUROSCIENCE_GENETICS | depth=abstract_only
  tier=active_debate | design=genetics_gwas | n=27537 | bps=(0.85/0.10/0.05) | val=supportive
  findings: (validity_state_of_research) Hoarding symptoms were heritable, with twin-cohort estimates of 26-48% and a SNP-heritability of 11% in an unrelated sub-cohort.; (evidence_quality_replication) No genome-wide significant SNPs were found, and the authors report limited power to detect them.; (nosology_heterogeneity) Genetic risk for schizophrenia and autism spectrum disorder was associated with hoarding symptoms, but no significant association was found with OCD, depression
  quotes: "Cross-trait PRS analyses showed that the genetic risk for schizophrenia and autism spectrum disorder were significantly associated with hoarding symptoms." | "we had limited power to detect any genome-wide significant loci"
[P-DC0A45C6C1] Ong CW, Krafft J et al. (2021). "A systematic review and psychometric evaluation of self-report measures for hoarding disorder" — Journal of affective disorders | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.05/0.85/0.10) | val=mixed_critical
  findings: (evidence_quality_replication) Psychometric investigations of 17 hoarding measures were generally of poor quality and indicated unsatisfactory performance.; (validity_state_of_research) The Saving Inventory-Revised, the most widely used measure of HD severity, showed the strongest psychometric properties.
  quotes: "psychometric investigations were generally of poor quality across all measures and results indicated unsatisfactory performance of measures"
[P-FB470EF970] Grünblatt E (2021). "Genetics of OCD and Related Disorders; Searching for Shared Factors" — Current topics in behavioral neurosciences | disc=Discipline.NEUROSCIENCE_GENETICS | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.85/0.10/0.05) | val=supportive
  findings: (nosology_heterogeneity) Evidence suggests OCD and related disorders, including hoarding disorder, share some genetic risk factors as well as some common phenotypes.; (evidence_quality_replication) Current data on shared genetic factors across these disorders are still scarce.
  quotes: "The simple fact that these disorders segregate within families points to this notion."
[P-4A66E8AD3E] Stumpf BP, Calácio B et al. (2023). "Animal hoarding: a systematic review" — Revista brasileira de psiquiatria (Sao Paulo, Brazil : 1999) | disc=Discipline.PSYCHIATRY | depth=abstract_only
  tier=active_debate | design=systematic_review | n=538 | bps=(0.15/0.35/0.50) | val=supportive
  findings: (cross_cultural_demographic) Individuals with animal hoarding were predominantly middle-aged, unmarried women living alone in urban areas.; (evidence_quality_replication) Most included studies had poor quality and significant risk of bias.; (treatment_landscape) Recidivism rates varied from 13-41%, and more research is needed to develop effective strategies.
  quotes: "Most studies were classified as having poor quality and significant risk of bias." | "These individuals were predominantly middle-aged, unmarried women who lived alone in urban areas."
[P-E146709078] David J, Aluh DO et al. (2021). "Excessive Object Attachment in Hoarding Disorder: Examining the Role of Interpersonal Functioning" — Behavior therapy | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=145 | bps=(0.00/0.75/0.25) | val=supportive
  findings: (biopsychosocial_balance) Interpersonal anxious attachment moderated changes in attachment to a novel object over one week.; (validity_state_of_research) Individuals with hoarding problems are likely not impaired in their ability to empathize, but have difficulty displaying empathy in tense social situations.; (treatment_landscape) Treatment may need to target interpersonal functioning to reduce hoarding symptoms.
  quotes: "We found that changes in object attachment over time were moderated by interpersonal anxious attachment." | "individuals use objects to compensate for unmet interpersonal needs"
[P-4B10220AE6] Ayers CR, Davidson EJ et al. (2020). "Cognitive Rehabilitation and Exposure/Sorting Therapy for Late-Life Hoarding: Effects on Neuropsychological Performance" — The journals of gerontology. Series B, Psychological science | disc=Discipline.CLINICAL_PSYCHOLOGY | depth=abstract_only
  tier=active_debate | design=rct | n=None | bps=(0.30/0.65/0.05) | val=supportive
  findings: (treatment_landscape) Older adults receiving CREST improved significantly in cognitive flexibility and inhibition compared with care management.; (evidence_quality_replication) There was no significant group by time interaction for the Global Deficit score.
  quotes: "There was no significant group by time interaction for the Global Deficit score" | "CREST may be able to improve task switching, an important component of executive functioning, in older adults with HD."
[P-FCEAAC9B8E] Schou ML, Urfer-Parnas A et al. (2020). "The Hoarding Phenomenon in Schizophrenia Spectrum Disorders" — Psychopathology | disc=Discipline.PSYCHIATRY | depth=abstract_only
  tier=heterodox_minority | design=qualitative | n=13 | bps=(0.15/0.75/0.10) | val=skeptical
  findings: (nosology_heterogeneity) In schizophrenia spectrum patients, hoarding began very early in life and could be motivated by various psychopathologies.; (lived_experience_epistemic) Several patients cited diminished sense of basic self and transitivistic experiences as motivations for collecting objects.; (controversy_fault_lines) The authors find it questionable that DSM-5 made hoarding a separate disorder while not mentioning it in the description of schizophrenia.
  theories: Hoarding as an expression of schizophrenia spectrum self-disturbance [heterodox_minority]: Hoarding in some patients may be motivated by diminished basic self and transitivistic experiences rather than reflectin
  quotes: "We think it is questionable that in the DSM-5 hoarding is not mentioned in the description of schizophrenia but has been elevated to a separate disorder." | "Diminished sense of basic self and transitivistic experiences were mentioned by several patients as motivations for colle
