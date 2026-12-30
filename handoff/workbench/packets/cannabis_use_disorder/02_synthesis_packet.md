# WORKBENCH TASK — STAGE 2: EXECUTIVE HUB SYNTHESIS (`cannabis_use_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Ground every number and claim strictly in the Analytics & Verified Paper Catalog below.
- **Exact Output Path (write ONLY this file):** `outputs/cannabis_use_disorder/02_hub_draft.json`
- **Set `model_used`:** `"gemini-workbench"` (or your exact model name) and `"revision_count": 0`

---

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
3. **EXACT QUANTITATIVE & EPISTEMIC PRECISION (AUDIT-HARDENED):**
   - Every quantitative metric you mention (total papers surveyed, deep-extracted count, Research Depth Score, Validity Index, Controversy Index, Interdisciplinary Cohesion, WEIRD institutional %, BPS percentages) MUST match the exact numbers in **AGENT 5 COMPUTED ANALYTICS**.
   - Explicitly label Validity Index and Controversy Index as **corpus-derived indicators** (never objective biological truth scores).
   - **STRICT BPS DENOMINATOR RULE:** `bps_overall`, `bps_by_approach`, `bps_by_discipline`, `bps_by_era`, and `epistemic_distribution` are computed **ONLY over the `bps_denominator_n` deep-extracted papers** — NEVER describe them as properties of all `total_papers` surveyed! Always cite the exact extracted `n` alongside per-discipline/approach BPS percentages (e.g., `107 surveyed; 8 deep-extracted: 31.9% bio…`), and **NEVER claim a historical BPS trend from an era with `n < 3`**.
   - **TERMINOLOGY, NULL-RESULT & POLARITY FIDELITY:** Preserve exact clinical terms (e.g., "clinically significant change" vs. "remission"), include confidence intervals and sample design caveats (e.g., self-identified survey samples), NEVER frame an underpowered null association as evidence of absence ("rather than X"), and NEVER merge papers with opposite findings or invert a paper's stance under a shared clause.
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
5. **INTERDISCIPLINARY COVERAGE IN `discipline_perspectives` (4 Broad Approaches × 17 Granular Disciplines):**
   - Provide **8–12 perspective entries** spanning **all 4 Broad Epistemic Approaches** (Biological: `psychiatry`, `neuroscience`, `genetics`, `psychopharmacology`; Psychological: `clinical_psychology`, `cognitive_psychology`, `developmental_psychology`; Social: `epidemiology`, `public_health`, `sociology`, `anthropology`, `history_of_psychiatry`; Philosophical & Critical: `philosophy_of_psychiatry`, `phenomenology`, `bioethics_law`, `critical_psychiatry`, `lived_experience`), prioritizing the granular disciplines represented in this diagnosis's corpus and never lumping distinct fields (e.g., separate `neuroscience` from `genetics`!).
   - For each discipline, articulate its **primary framing**, **preferred methods**, and **structural blind spots** (what is invisible from inside that discipline!). Explicitly disclose sparse or missing approaches/disciplines!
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

=== DIAGNOSIS PROFILE ===
Name: Cannabis Use Disorder | Status: core_dsm_icd | Cluster: substance_addictive
DSM-5-TR: F12.10 / F12.20 | ICD-11: 6C41 | HiTOP: Disinhibited Externalizing
Prevalence: ~2.9% (12-mo high-income) / ~0.5% global GBD (Rank #16; source: GBD 2021 / NESARC-III)
Summary: Impaired control and functional harm associated with cannabis consumption; actively researched for causal vs. shared-vulnerability links to psychosis.

=== AGENT 5 COMPUTED ANALYTICS (EXACT — DO NOT CONTRADICT) ===
{"corpus_stats": {"total_papers": 273, "extracted_papers": 44, "extracted_full_text_count": 2, "full_text_count": 20, "abstract_only_count": 253, "metadata_only_count": 0, "full_text_pct": 7.3, "total_citations": 32982, "median_citations": 82, "median_sample_size": 1390, "empirical_with_sample_n": 23, "year_min": 1996, "year_max": 2026, "unclassified_reference_edges": 336, "bps_framing_divergence": 59.8, "extracted_evidence_pyramid": {"qualitative": 1, "epidemiological_cohort": 13, "review_or_commentary": 8, "philosophical_conceptual": 1, "systematic_review": 4, "rct": 4, "genetics_gwas": 3, "meta_analysis": 8, "neuroimaging": 2}}, "approach_counts_surveyed": {"biological": 153, "psychological": 23, "social": 89, "philosophical": 8}, "discipline_counts_surveyed": {"psychiatry": 85, "neuroscience": 20, "genetics": 14, "psychopharmacology": 34, "clinical_psychology": 22, "cognitive_psychology": 1, "developmental_psychology": 0, "epidemiology": 76, "public_health": 6, "sociology": 2, "anthropology": 4, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 3, "phenomenology": 0, "bioethics_law": 2, "critical_psychiatry": 2, "lived_experience": 1}, "cross_discipline_cohesion_score": 63.7, "cross_discipline_resolved_links": 212, "approach_cohesion_score": 26.9, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.22, "neuroscience": 0.294, "genetics": 0.688, "psychopharmacology": 0.423, "epidemiology": 0.267}, "strongest_citation_bridges": [{"source_discipline": "psychiatry", "target_discipline": "psychopharmacology", "citation_share": 0.385, "count": 35}, {"source_discipline": "epidemiology", "target_discipline": "psychiatry", "citation_share": 0.6, "count": 18}, {"source_discipline": "psychiatry", "target_discipline": "epidemiology", "citation_share": 0.187, "count": 17}, {"source_discipline": "neuroscience", "target_discipline": "psychopharmacology", "citation_share": 0.647, "count": 11}, {"source_discipline": "psychopharmacology", "target_discipline": "neuroscience", "citation_share": 0.269, "count": 7}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 273 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"philosophical": 6, "social": 15, "biological": 17, "psychological": 6}, "bps_n_by_discipline": {"lived_experience": 1, "epidemiology": 7, "psychopharmacology": 6, "clinical_psychology": 5, "bioethics_law": 2, "critical_psychiatry": 1, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 2, "sociology": 1, "psychiatry": 4, "anthropology": 2, "cognitive_psychology": 1, "neuroscience": 4, "genetics": 3, "public_health": 4}, "bps_n_by_era": {"2015–Present": 34, "2000–2014": 9, "Pre-2000": 1}, "bps_overall": {"bio": 0.45, "psycho": 0.277, "social": 0.273}, "bps_by_approach": {"biological": {"bio": 0.647, "psycho": 0.221, "social": 0.132}, "psychological": {"bio": 0.3, "psycho": 0.458, "social": 0.242}, "social": {"bio": 0.363, "psycho": 0.267, "social": 0.37}, "philosophical": {"bio": 0.257, "psycho": 0.28, "social": 0.463}}, "bps_by_discipline": {"lived_experience": {"bio": 0.1, "psycho": 0.6, "social": 0.3}, "epidemiology": {"bio": 0.436, "psycho": 0.243, "social": 0.321}, "psychopharmacology": {"bio": 0.717, "psycho": 0.183, "social": 0.1}, "clinical_psychology": {"bio": 0.3, "psycho": 0.47, "social": 0.23}, "bioethics_law": {"bio": 0.025, "psycho": 0.125, "social": 0.85}, "critical_psychiatry": {"bio": 0.4, "psycho": 0.3, "social": 0.3}, "history_of_psychiatry": {"bio": 0.6, "psycho": 0.2, "social": 0.2}, "philosophy_of_psychiatry": {"bio": 0.495, "psycho": 0.265, "social": 0.24}, "sociology": {"bio": 0.15, "psycho": 0.2, "social": 0.65}, "psychiatry": {"bio": 0.213, "psycho": 0.488, "social": 0.299}, "anthropology": {"bio": 0.2, "psycho": 0.375, "social": 0.425}, "cognitive_psychology": {"bio": 0.3, "psycho": 0.4, "social": 0.3}, "neuroscience": {"bio": 0.825, "psycho": 0.113, "social": 0.062}, "genetics": {"bio": 0.85, "psycho": 0.083, "social": 0.067}, "public_health": {"bio": 0.312, "psycho": 0.287, "social": 0.401}}, "bps_by_era": {"Pre-2000": {"bio": 0.65, "psycho": 0.2, "social": 0.15}, "2000–2014": {"bio": 0.528, "psycho": 0.278, "social": 0.194}, "2015–Present": {"bio": 0.423, "psycho": 0.279, "social": 0.298}}, "evidence_pyramid": {"review_or_commentary": 121, "genetics_gwas": 9, "epidemiological_cohort": 61, "meta_analysis": 22, "rct": 28, "systematic_review": 11, "historical": 6, "neuroimaging": 6, "qualitative": 7, "philosophical_conceptual": 2}, "weird_analysis": {"weird_pct": 98.0, "non_weird_pct": 2.0, "unknown_geo_count": 19, "known_geo_count": 254, "by_region": {"North America": 182, "Western & Northern Europe": 44, "Oceania": 17, "Southern & Eastern Europe": 4, "East & Southeast Asia": 3, "Latin America": 2, "Middle East & North Africa": 2}, "top_countries": [{"country": "US", "count": 158}, {"country": "CA", "count": 24}, {"country": "GB", "count": 18}, {"country": "AU", "count": 12}, {"country": "DE", "count": 11}, {"country": "NL", "count": 7}, {"country": "DK", "count": 5}, {"country": "NZ", "count": 5}, {"country": "BR", "count": 2}, {"country": "CN", "count": 2}]}, "epistemic_distribution": {"active_debate": 23, "mainstream_consensus": 20, "historical": 1}, "validity_index": 76.4, "controversy_index": 73.4, "literature_comorbidity_updates": [{"target_id": "adhd", "target_name": "Attention-Deficit/Hyperactivity Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-88DD1D1E2C"], "description": "Positive genetic correlation, not a co-occurrence rate."}, {"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.72, "supporting_paper_count": 3, "supporting_paper_ids": ["P-88DD1D1E2C", "P-536F987DFA", "P-A28AF3BEC8"], "description": "Positive genetic correlation, not a co-occurrence rate."}, {"target_id": "schizophrenia", "target_name": "Schizophrenia", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.64, "supporting_paper_count": 2, "supporting_paper_ids": ["P-88DD1D1E2C", "P-A28AF3BEC8"], "description": "Positive genetic correlation, not a co-occurrence rate."}]}

=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===
[P-9ACA0F51E7] Radden, Jennifer (2019). "Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)" — Stanford Encyclopedia of Philosophy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=full_text
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.34/0.33/0.33) | val=mixed_critical
  findings: (controversy_fault_lines) Whether mental differences are forms of illness or disorder at all is contested, and controversy attaches to the general terms as well as to particular diagnost; (nosology_heterogeneity) The increasing use of 'mental and behavioral' reflects substantive change, including the inclusion of addictions in the class of disorders.; (interdisciplinary_interfaces) Concepts of mental disorder differ between folk psychology and medical psychiatry; Murphy argues folk psychology is inadequate to discovering the causal structu
  quotes: "The language here is highly contentious." (Contested terminology of mental disorder; the excerpt does not discuss cannabis specifical)
[P-4DE89C2B69] Leung J, Chan GCK et al. (2020). "What is the prevalence and risk of cannabis use disorders among people who use cannabis? a systematic review and meta-analysis" — Addictive behaviors | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.30/0.30/0.40) | val=supportive
  findings: (validity_state_of_research) Across 21 studies of people who used cannabis, 22% (18-26%) had cannabis use disorder, 13% (8-18%) cannabis abuse and 13% (10-15%) cannabis dependence.; (cross_cultural_demographic) In cohort studies, dependence risk rose to 33% (22-44%) among young people using weekly or daily.; (evidence_quality_replication) Cohort data were lacking to estimate risk of cannabis use disorder or abuse among regular users.
  quotes: "Meta-analyses showed that among people who used cannabis, 22% (18-26%) have CUD, 13% (8-18%) have CA, and 13% (10-15%) have CD." (Conditional prevalence among users)
[P-E523743B66] Smart R, Pacula RL (2019). "Early evidence of the impact of cannabis legalization on cannabis use, cannabis use disorder, and the use of other substances: Fin" — The American journal of drug and alcohol abuse | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.10/0.10/0.80) | val=not_addressed
  findings: (controversy_fault_lines) Medical cannabis laws appear to increase adult but not adolescent use, and provisions associated with less regulated supply may increase adult cannabis use diso; (evidence_quality_replication) Research on recreational laws was only emerging at the time of review and requires attention to short- versus long-term effects and control groups.
  quotes: "provisions of the laws associated with less regulated supply may increase adult cannabis use disorders" (Supply regulation and disorder)
[P-F3D7D9C768] Ream GL, Benoit E et al. (2008). "Smoking tobacco along with marijuana increases symptoms of cannabis dependence" — Drug and alcohol dependence | disc=Discipline.ANTHROPOLOGY (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=481 | bps=(0.35/0.25/0.40) | val=mixed_critical
  findings: (cross_cultural_demographic) In 481 marijuana users surveyed by ethnographers, blunt smoking and chasing marijuana with tobacco were each uniquely associated with five of seven cannabis dep; (nosology_heterogeneity) Predicted odds of dependence symptoms were 2.4-4.1 times greater for daily blunt smokers than for those who had not smoked blunts in the past 30 days.; (treatment_landscape) Treatment may be more effective if it addresses concurrent tobacco use.
  quotes: "Blunt smoking and chasing marijuana with tobacco were each uniquely associated with five of the seven cannabis dependence symptoms." (Tobacco co-use and dependence symptoms)
[P-DE853C4F52] Bahji A, Stephenson C et al. (2020). "Prevalence of Cannabis Withdrawal Symptoms Among People With Regular or Dependent Use of Cannabinoids: A Systematic Review and Met" — JAMA network open | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=23518 | bps=(0.65/0.20/0.15) | val=supportive
  findings: (validity_state_of_research) Pooled prevalence of cannabis withdrawal syndrome was 47% (95% CI 41%-52%) across 47 studies and 23,518 participants.; (nosology_heterogeneity) Prevalence varied by source: 17% in population-based, 54% in outpatient and 87% in inpatient samples.; (evidence_quality_replication) Heterogeneity between estimates was very high (I2 = 99.2%).
  quotes: "with significant heterogeneity between estimates (I2 = 99.2%)" (Heterogeneity of pooled prevalence)
[P-CA030FC465] Wiesbeck GA, Schuckit MA et al. (1996). "An evaluation of the history of a marijuana withdrawal syndrome in a large population" — Addiction (Abingdon, England) | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=5611 | bps=(0.65/0.20/0.15) | val=supportive
  findings: (validity_state_of_research) Among 5611 people interviewed, almost 16% of the more frequent marijuana users reported a history of a withdrawal syndrome.; (historical_trajectory) Published in 1996, the paper noted that case reports and laboratory research indicated a withdrawal syndrome but said little about its prevalence in users outsi
  quotes: "marijuana use was still significantly related to a self-report of a history of marijuana withdrawal" (Withdrawal after adjustment for other substance use)
[P-FAFC6954A1] Nagel T, Robinson G et al. (2009). "Approach to treatment of mental illness and substance dependence in remote Indigenous communities: results of a mixed methods stud" — The Australian journal of rural health | disc=Discipline.ANTHROPOLOGY (social) | depth=abstract_only
  tier=active_debate | design=rct | n=49 | bps=(0.05/0.50/0.45) | val=not_addressed
  findings: (cross_cultural_demographic) A brief intervention developed with Aboriginal mental health workers was tested in 49 patients with mental illness in three remote communities.; (treatment_landscape) Motivational care planning showed a significant advantage on the Health of the Nation Outcome Scales; substance dependence was a secondary measure and cannabis 
  quotes: "These results suggest that MCP is an effective treatment for Indigenous people with mental illness" (Culturally adapted intervention; not specific to cannabis)
[P-8A33284439] Wallis D, Coatsworth JD et al. (2022). "Predicting Self-Medication with Cannabis in Young Adults with Hazardous Cannabis Use" — International journal of environmental research and public h | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=290 | bps=(0.15/0.50/0.35) | val=not_addressed
  findings: (lived_experience_epistemic) Of 290 young adult users, seventy-six percent endorsed using cannabis to reduce problems such as anxiety, sleep, depression, pain and loneliness.; (biopsychosocial_balance) Lower CUDIT-R scores, withdrawal, living where cannabis was illegal and being female were associated with higher rates of self-medication.
  quotes: "These results suggest widespread self-medication among young adults with likely CUD and underscore the complexity of their cannabis use." (Self-medication)
[P-527384B8C2] Pinto JV, Medeiros LS et al. (2019). "The prevalence and clinical correlates of cannabis use and cannabis use disorder among patients with bipolar disorder: A systemati" — Neuroscience and biobehavioral reviews | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=51756 | bps=(0.40/0.30/0.30) | val=not_addressed
  findings: (interdisciplinary_interfaces) The prevalence of cannabis use among patients with bipolar disorder was 24% (95% CI 18-29; k = 35; n = 51,756).; (cross_cultural_demographic) Cannabis use in bipolar disorder was associated with being younger, male and single, fewer years of education and earlier onset of affective symptoms.
  quotes: "cannabis use present in almost one-quarter of patients with BD" (Cannabis use in bipolar disorder)
[P-12522E3FC0] Robinson T, Ali MU et al. (2022). "Identifying risk-thresholds for the association between frequency of cannabis use and development of cannabis use disorder: A syst" — Drug and alcohol dependence | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.35/0.30/0.35) | val=supportive
  findings: (validity_state_of_research) A log-linear dose-response association was found between frequency of cannabis use and risk of cannabis use disorder.; (evidence_quality_replication) Only six prospective cohort studies, drawn from two main source studies, were included.
  quotes: "Six prospective cohort studies were included in this review, drawn from two main source studies." (Narrow evidence base)
[P-536F987DFA] Sorkhou M, Dent EL et al. (2024). "Cannabis use and mood disorders: a systematic review" — Frontiers in public health | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.50/0.30/0.20) | val=not_addressed
  findings: (interdisciplinary_interfaces) Across 78 studies, cannabis use was associated with increased depressive and manic symptoms and an elevated likelihood of developing major depressive and bipola; (evidence_quality_replication) Studies that consider type, amount and frequency of use while addressing confounding are needed.
  quotes: "we observed that cannabis use is linked to an unfavorable prognosis in both MDD or BD" (Prognostic association)
[P-1B949F2E53] Merlin JS, Althouse A et al. (2021). "Analysis of State Cannabis Laws and Dispensary Staff Recommendations to Adults Purchasing Medical Cannabis" — JAMA network open | disc=Discipline.SOCIOLOGY (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=434 | bps=(0.15/0.20/0.65) | val=not_addressed
  findings: (interdisciplinary_interfaces) In a survey with 434 responses from 351 dispensaries, few staff counselled customers about cannabis use disorder, withdrawal, motor vehicle collision risk or ps; (biopsychosocial_balance) Higher state medicalization score was associated with basing recommendations on clinician input (OR 1.23; 95% CI 1.05-1.43) but not with counselling about canna
  quotes: "Medicalization score was not associated with counseling about cannabis risks." (Regulatory medicalization and risk counselling)
[P-5B60D10DD5] Borodovsky JT, Hasin DS et al. (2025). "Quantity of delta-9-tetrahydrocannabinol consumption and cannabis use disorder among daily cannabis consumers" — Addiction (Abingdon, England) | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=4134 | bps=(0.50/0.25/0.25) | val=supportive
  findings: (validity_state_of_research) Of 4134 daily consumers, 65% met criteria for cannabis use disorder (39% mild, 18% moderate, 8% severe), so about a third of daily consumers did not.; (nosology_heterogeneity) Greater daily THC quantity predicted more criteria endorsed and higher odds of mild, moderate and severe disorder.
  quotes: "On average, participants endorsed 2.5 CUD criteria, and 65% met criteria for CUD (39% mild, 18% moderate, 8% severe)." (Severity distribution among daily consumers)
[P-1337A55656] David Carson Hodgins, Jonathan N. Stea (2018). "Insights from individuals successfully recovered from cannabis use disorder: natural versus treatment-assisted recoveries and abst" — Addiction Science & Clinical Practice | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=119 | bps=(0.10/0.60/0.30) | val=not_addressed
  findings: (lived_experience_epistemic) Among 119 volunteers with lifetime but not past-year cannabis use disorder, natural and treatment-assisted recoveries were largely similar in process.; (treatment_landscape) Moderation outcomes were considered alongside abstinence in recovery.
  quotes: "Natural and treatment-assisted recoveries were largely similar in process, and moderation outcomes are considered alongside abstinence." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-1133FEF097] Mireia Triguero Roura, Aabha Vora et al. (2025). "Trends in cannabis use disorder and treatment by race and ethnicity, 2002–2019" — Frontiers in Psychiatry | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=epidemiological_cohort | n=None | bps=(0.05/0.15/0.80) | val=not_addressed
  findings: (cross_cultural_demographic) The study addresses racial and ethnic differences in treatment uptake and perceived need among people with cannabis use disorder.; (biopsychosocial_balance) It identifies the criminal legal system as a driver of treatment disparities.
  quotes: "Identifies the criminal legal system as a driver of treatment disparities." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-1CEE18D66D]  (2023). "Exploring the Impact of Adult-use Cannabis Legalization on Legal System Referrals to Treatment for Cannabis Use: Do Age and Race H" — Clinical Therapeutics | disc=Discipline.BIOETHICS_LAW (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.00/0.10/0.90) | val=not_addressed
  findings: (cross_cultural_demographic) Between 2007 and 2019, absolute racial and ethnic gaps in justice-system treatment referral fell, but relative gaps grew in states that legalised.
  quotes: "Absolute racial and ethnic gaps in referral fell, but relative gaps grew in states that legalised." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-3BED0F860C] Katharine Neill Harris, Christopher F. Kulesza (2023). "Mandated Drug Treatment in the Aftermath of Recreational Cannabis Legalization" — Rice Research Repository (Rice University) | disc=Discipline.BIOETHICS_LAW (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.05/0.15/0.80) | val=mixed_critical
  findings: (controversy_fault_lines) The authors argue that the legal system often mandates treatment for people who do not meet criteria for a disorder.; (treatment_landscape) They argue that the legal system connects people who do meet criteria with care poorly.
  quotes: "Argues that the legal system often mandates treatment for people who do not meet criteria for a disorder while connecting those who do with care poorly." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-652492FA3F] Hamilton, Ian (2019). "Ian Hamilton: The gaps in our understanding of cannabis dependence" — The BMJ Opinion | disc=Discipline.CRITICAL_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.40/0.30/0.30) | val=mixed_critical
  findings: (validity_state_of_research) Tobacco co-use can confound diagnosis, since withdrawal from one substance may be counted as dependence on the other.; (evidence_quality_replication) The commentary highlights uncertainty in estimates of cannabis dependence.
  quotes: "Points out that tobacco co-use can confound diagnosis, since withdrawal from one may be counted as dependence on the other." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-680104344E]  (2011). "Marijuana Withdrawal Syndrome: Should Cannabis Withdrawal Disorder Be Included in DSM-5?" — Psychiatric Times | disc=Discipline.HISTORY_OF_PSYCHIATRY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=historical | design=review_or_commentary | n=None | bps=(0.60/0.20/0.20) | val=supportive
  findings: (historical_trajectory) The article makes the case for including cannabis withdrawal in DSM-5, which DSM-IV had omitted.
[P-D992C1F8B2] Gorelick, David A. (2012). "Diagnostic criteria for cannabis withdrawal syndrome" — Drug and Alcohol Dependence | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.65/0.20/0.15) | val=mixed_critical
  findings: (validity_state_of_research) The study supports the concurrent and predictive validity of the DSM-5 cannabis withdrawal proposal.; (nosology_heterogeneity) It suggests that the symptom list and diagnostic threshold need further evaluation.
  quotes: "Suggests that the symptom list and threshold need further evaluation." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-1B962D4DE4] Levin, Kenneth H. (2010). "Cannabis withdrawal symptoms in non-treatment-seeking adult cannabis smokers" — Drug and Alcohol Dependence | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.65/0.25/0.10) | val=supportive
  findings: (validity_state_of_research) Lifetime cannabis withdrawal was reported by 42.4% of non-treatment-seeking adult smokers, of whom 70.4% used cannabis in response.; (nosology_heterogeneity) The authors conclude that withdrawal can drive relapse and so matters clinically.
  quotes: "Lifetime withdrawal was reported by 42.4%, of whom 70.4% used cannabis in response." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-F839E61FF9] Matson TE, Lapham GT et al. (2022). "Validity of the Single-Item Screen-Cannabis (SIS-C) for Cannabis Use Disorder Screening in Routine Care" — JAMA network open | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=full_text
  tier=mainstream_consensus | design=epidemiological_cohort | n=1688 | bps=(0.30/0.40/0.30) | val=supportive
  findings: (validity_state_of_research) In a diagnostic study of 1688 adult patients, a single-item cannabis screen had excellent performance for past-year cannabis use disorder in routine primary car; (cross_cultural_demographic) Background estimates put prevalence at 2% to 5% in the general population, 5% to 14% in young adults and 8% to 23% among those with mental health or other subst; (treatment_landscape) The disorder is described as underrecognized and largely untreated despite evidence-based behavioural treatment.
  quotes: "These findings suggest that the brief SIS-C is a valid screen for cannabis use disorder" (Screening validity)
[P-C60A55FACE] Adamson SJ, Kay-Lambkin FJ et al. (2010). "An improved brief measure of cannabis misuse: the Cannabis Use Disorders Identification Test-Revised (CUDIT-R)" — Drug and alcohol dependence | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=144 | bps=(0.20/0.60/0.20) | val=supportive
  findings: (validity_state_of_research) In 144 patients with concurrent depression and substance misuse, the 8-item CUDIT-R reached 91% sensitivity and 90% specificity for current cannabis use disorde
  quotes: "High sensitivity (91%) and specificity (90%) were achieved." (Screening accuracy)
[P-FE68C82F57] Connor JP, Stjepanović D et al. (2021). "Cannabis use and cannabis use disorder" — Nature reviews. Disease primers | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.35/0.35/0.30) | val=supportive
  findings: (validity_state_of_research) Cannabis use disorder is described as affecting about 10% of the 193 million cannabis users worldwide.; (treatment_landscape) CBT, motivational enhancement therapy and contingency management can substantially reduce use and problems, but enduring abstinence is not a common outcome; no ; (controversy_fault_lines) Legalization in some high-income countries may increase prevalence by making more potent products more available at lower price.
  quotes: "enduring abstinence is not a common outcome" (Limits of psychosocial treatment) | "No pharmacotherapies have been approved for cannabis use or CUD" (Pharmacotherapy gap)
[P-88DD1D1E2C] Johnson EC, Demontis D et al. (2020). "A large-scale genome-wide association study meta-analysis of cannabis use disorder" — The lancet. Psychiatry | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=mainstream_consensus | design=genetics_gwas | n=384032 | bps=(0.85/0.10/0.05) | val=supportive
  findings: (biopsychosocial_balance) A GWAS meta-analysis of 20,916 cases and 363,116 controls found two genome-wide significant loci, near FOXP2 and near CHRNA2/EPHX2.; (nosology_heterogeneity) Cannabis use and cannabis use disorder were genetically correlated (rg 0.50) but differed in their genetic correlations with 12 of 22 traits, suggesting partial; (interdisciplinary_interfaces) The disorder was positively genetically correlated with ADHD, major depression and schizophrenia.
  quotes: "there is a distinction between genetic liability to cannabis use and cannabis use disorder" (Use versus disorder liability)
[P-EAAB897024] Petrilli K, Ofori S et al. (2022). "Association of cannabis potency with mental ill health and addiction: a systematic review" — The lancet. Psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.65/0.20/0.15) | val=not_addressed
  findings: (biopsychosocial_balance) Across 20 included studies, higher-potency relative to lower-potency cannabis was associated with increased risk of psychosis and cannabis use disorder; evidenc; (evidence_quality_replication) Standardised exposure measures and longitudinal designs are needed to strengthen the evidence.
  quotes: "Overall, use of higher potency cannabis, relative to lower potency cannabis, was associated with an increased risk of psychosis and CUD." (Potency association)
[P-B0AFCD5880] Gates PJ, Sabioni P et al. (2016). "Psychosocial interventions for cannabis use disorder" — The Cochrane database of systematic reviews | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=4045 | bps=(0.05/0.80/0.15) | val=not_addressed
  findings: (treatment_landscape) Across 23 RCTs (4045 participants), psychosocial intervention reduced days of use versus inactive control (MD 5.67, 95% CI 3.08-8.26; six studies) and made poin; (evidence_quality_replication) Participant blinding was not possible and only half of studies used collateral verification or urinalysis to confirm self-report.; (treatment_landscape) Interventions of more than four sessions over longer than one month gave consistently improved short-term outcomes compared with low-intensity ones.
  quotes: "only a minority of those with the disorder seek professional assistance" (Treatment gap)
[P-218BA30FCD] Levin FR, Mariani JJ et al. (2011). "Dronabinol for the treatment of cannabis dependence: a randomized, double-blind, placebo-controlled trial" — Drug and alcohol dependence | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=rct | n=156 | bps=(0.80/0.15/0.05) | val=not_addressed
  findings: (treatment_landscape) In 156 cannabis-dependent adults, two weeks of abstinence at the end of maintenance did not differ between dronabinol (17.7%) and placebo (15.6%).; (treatment_landscape) Dronabinol improved treatment retention (77% vs 61%) and withdrawal symptoms.
  quotes: "This is the first trial using an agonist substitution strategy for treatment of cannabis dependence." (Agonist substitution strategy)
[P-4C56F6B397] Freeman TP, Hindocha C et al. (2020). "Cannabidiol for the treatment of cannabis use disorder: a phase 2a, double-blind, placebo-controlled, randomised, adaptive Bayesia" — The lancet. Psychiatry | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=active_debate | design=rct | n=82 | bps=(0.85/0.10/0.05) | val=not_addressed
  findings: (treatment_landscape) In an 82-participant phase 2a Bayesian trial, cannabidiol 400 mg increased abstinence by 0.48 days per week (0.15 to 0.82) versus placebo; the 800 mg estimate w; (evidence_quality_replication) Cannabidiol 200 mg was eliminated from the trial as an inefficacious dose at interim analysis.
  quotes: "Cannabidiol was well tolerated, with no severe adverse events recorded, and 77 (94%) of 82 participants completed treatment." (Tolerability and completion)
[P-A28AF3BEC8] Sherva R, Wang Q et al. (2016). "Genome-wide Association Study of Cannabis Dependence Severity, Novel Risk Variants, and Shared Genetic Risks" — JAMA psychiatry | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=mainstream_consensus | design=genetics_gwas | n=14754 | bps=(0.85/0.10/0.05) | val=supportive
  findings: (biopsychosocial_balance) In 14,754 participants, three independent regions reached genome-wide significance for DSM-IV cannabis dependence criterion count, including variants in SLC35G1; (interdisciplinary_interfaces) There was evidence of genome-level pleiotropy between cannabis dependence and major depressive disorder and association with schizophrenia risk genes.
  quotes: "at present no well-established specific genetic risk factors for CAD have been elucidated" (State of genetic evidence before the study)
[P-00AFE4BA7C] Levey DF, Galimberti M et al. (2023). "Multi-ancestry genome-wide association study of cannabis use disorder yields insight into disease biology and public health implic" — Nature genetics | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=mainstream_consensus | design=genetics_gwas | n=1054365 | bps=(0.85/0.05/0.10) | val=supportive
  findings: (biopsychosocial_balance) A meta-analysis of 1,054,365 individuals (64,314 cases) found ancestry-specific genome-wide significant loci: 22 in European, 2 each in African and East Asian, ; (cross_cultural_demographic) SNP-based heritability was significant in all but the smallest (East Asian) population.; (interdisciplinary_interfaces) A genetically informed causal analysis indicated a possible effect of liability on lung cancer risk that needs disentangling from factors such as cigarette smok
  quotes: "We discovered genome-wide significant loci unique to each ancestry" (Ancestry-specific loci)
[P-9F04F3E7CD] Margaret Haney (2005). "The marijuana withdrawal syndrome: Diagnosis and treatment" — Current Psychiatry Reports | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.75/0.15/0.10) | val=supportive
  findings: (nosology_heterogeneity) The paper describes cannabis withdrawal features to support diagnosis and treatment at a time when DSM-IV-TR did not recognise them.
[P-337ED422E8] Halladay J, Scherer J et al. (2019). "Brief interventions for cannabis use in emerging adults: A systematic review, meta-analysis, and evidence map" — Drug and alcohol dependence | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=6318 | bps=(0.05/0.75/0.20) | val=not_addressed
  findings: (treatment_landscape) At 1-3 months, brief interventions versus passive control slightly reduced cannabis use disorder symptoms (SMD -0.14, 95% CI -0.26 to -0.01) and increased odds ; (evidence_quality_replication) The quality of evidence was rated low to very low.
  quotes: "Quality assessment suggested low to very low-quality evidence." (Evidence quality)
[P-50E2C16AEB] Ferland JN, Hurd YL (2020). "Deconstructing the neurobiology of cannabis use disorder" — Nature neuroscience | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.75/0.10/0.15) | val=supportive
  findings: (biopsychosocial_balance) Cannabinoid receptors are abundant in regions underlying reward, cognition, emotional regulation and stress responsivity relevant to addiction vulnerability.; (interdisciplinary_interfaces) Neurobiological systems associated with cannabis use disorder often share neural characteristics with other substance use disorders.
  quotes: "cannabis use disorder is a clinical diagnosis with high prevalence in the general population" (Affirmation of clinical diagnosis)
[P-18359D60E4] Gunn RL, Aston ER et al. (2020). "Complex cannabis use patterns: Associations with cannabis consequences and cannabis use disorder symptomatology" — Addictive behaviors | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=1390 | bps=(0.20/0.45/0.35) | val=supportive
  findings: (nosology_heterogeneity) Latent class analysis of 1390 past-year college users identified five classes that differed in consequences and disorder symptoms by frequency as well as produc; (evidence_quality_replication) Researchers have historically assumed a single mode and product of cannabis, so more comprehensive assessment is needed.
  quotes: "Historically, cannabis researchers have assumed a single mode and product of cannabis (e.g., smoking plant)." (Measurement assumption)
[P-4AC52FFBBF] O'Grady MA, Iverson MG et al. (2024). "Is legalization of recreational cannabis associated with levels of use and cannabis use disorder among youth in the United States?" — European child & adolescent psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.10/0.15/0.75) | val=not_addressed
  findings: (controversy_fault_lines) Results for adolescents were mixed: ten studies reported no change in use prevalence with recreational legalization, six a decrease and seven an increase; most ; (evidence_quality_replication) Only two adolescent studies and one young adult study examined cannabis use disorder; both adolescent studies showed an increase and the young adult study no ch
  quotes: "Recreational legalization may be associated with increases in prevalence of cannabis use in young adults while results for adolescents are mixed." (Legalization and youth use)
[P-1C807129D4] Nielsen S, Gowing L et al. (2019). "Pharmacotherapies for cannabis dependence" — The Cochrane database of systematic reviews | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=1755 | bps=(0.85/0.10/0.05) | val=not_addressed
  findings: (treatment_landscape) Across 21 RCTs (1755 participants), abstinence at end of treatment was no more likely with THC preparations than placebo (RR 0.98, 95% CI 0.64-1.52; moderate-qu; (evidence_quality_replication) Evidence was incomplete for all pharmacotherapies and low or very low quality for many outcomes; SSRIs, mixed action antidepressants, bupropion, buspirone and a
  quotes: "There is incomplete evidence for all of the pharmacotherapies investigated, and for many outcomes the quality of the evidence was low or very low." (Overall evidence judgement)
[P-E47036A908] Hsu M, Shah A et al. (2026). "Therapeutic Use of Cannabis and Cannabinoids: A Review" — JAMA | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.70/0.15/0.15) | val=not_addressed
  findings: (validity_state_of_research) A meta-analysis of observational studies reported that 29% of people using cannabis for medical purposes met criteria for cannabis use disorder.; (treatment_landscape) Randomized trial evidence does not support cannabis or cannabinoids for most promoted conditions, such as acute pain and insomnia.; (controversy_fault_lines) High-potency versus low-potency use is associated with more psychotic symptoms (12.4% vs 7.1%) and generalized anxiety disorder (19.1% vs 11.6%).
  quotes: "A meta-analysis of observational studies reported that 29% of individuals who used cannabis for medical purposes met criteria for cannabis use disorder." (CUD among medical users)
[P-C49E0E87DF] D'Souza DC, Radhakrishnan R et al. (2021). "Preliminary in vivo evidence of lower hippocampal synaptic density in cannabis use disorder" — Molecular psychiatry | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=neuroimaging | n=24 | bps=(0.90/0.08/0.02) | val=not_addressed
  findings: (biopsychosocial_balance) PET showed about 10% lower hippocampal binding of a synaptic density marker in cannabis use disorder than in matched controls (n = 12 in each group; p = 0.008, ; (evidence_quality_replication) Whether the lower synaptic density resolves with abstinence is unknown.
  quotes: "Whether the lower hippocampal synaptic density resolves with abstinence warrants further study." (Open question on reversibility)
[P-FF6C04CFF2] Morten Hesse, Birgitte Thylstrup (2013). "Time-course of the DSM-5 cannabis withdrawal symptoms in poly-substance abusers" — BMC Psychiatry | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.70/0.20/0.10) | val=supportive
  findings: (validity_state_of_research) Time since last use was related to every listed DSM-5 cannabis withdrawal symptom except appetite loss.; (nosology_heterogeneity) The findings support the withdrawal syndrome and its unpleasant dreams criterion.
[P-070D189844] Manza P, Yuan K et al. (2020). "Brain structural changes in cannabis dependence: association with MAGL" — Molecular psychiatry | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=neuroimaging | n=178 | bps=(0.90/0.07/0.03) | val=not_addressed
  findings: (biopsychosocial_balance) Cannabis dependence (89 cases, 89 matched controls) was associated with lower fractional anisotropy in several white matter tracts and less gray matter thicknes; (controversy_fault_lines) Sibling-pair analysis found support for both causal and graded liability effects of cannabis on precuneus structure.; (biopsychosocial_balance) Regions with higher MAGL expression were more vulnerable to cortical thinning.
  quotes: "Sibling-pair analysis found support for causal and graded liability effects of cannabis on precuneus structure." (Cause versus predisposition)
[P-A562C397C4] Calomarde-Gómez C, Jiménez-Fernández B et al. (2021). "Motivational Interviewing for Cannabis Use Disorders: A Systematic Review and Meta-Analysis" — European addiction research | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.05/0.80/0.15) | val=not_addressed
  findings: (treatment_landscape) Motivational interviewing was efficacious for abstinence in adults (OR 3.84, 95% CI 2.40-6.16) at month 3; the review covered forty studies, 24 in adults and 16; (evidence_quality_replication) Further investigation is needed to assess the effect on cannabis use disorder symptoms.
  quotes: "There is no gold standard treatment for cannabis use disorder (CUD)." (No gold-standard treatment)
[P-42997E6E2B] Lee DC, Schlienz NJ et al. (2019). "Systematic review of outcome domains and measures used in psychosocial and pharmacological treatment trials for cannabis use disor" — Drug and alcohol dependence | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.35/0.45/0.20) | val=mixed_critical
  findings: (evidence_quality_replication) Heterogeneity of measures and outcomes has limited quantitative comparison of existing interventions for cannabis use disorder.; (treatment_landscape) Few individuals engage in formal treatment and the efficacy of established interventions is modest.
  quotes: "The heterogeneity of measures and outcomes has limited quantitative analyses of the comparative effectiveness of existing interventions." (Outcome heterogeneity)
[P-5218193927] Sahlem GL, Kim B et al. (2024). "A preliminary randomized controlled trial of repetitive transcranial magnetic stimulation applied to the left dorsolateral prefron" — Drug and alcohol dependence | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=rct | n=72 | bps=(0.75/0.20/0.05) | val=not_addressed
  findings: (treatment_landscape) In a 72-participant phase-2 sham-controlled trial, rTMS to the left DLPFC did not significantly change craving, the primary outcome.; (evidence_quality_replication) Weeks of abstinence did not differ significantly (rate ratio 1.66, 95% CI 0.84-3.28), while days per week of use over the final two weeks were fewer with active
  quotes: "There were no significant differences in craving between conditions." (Null primary outcome)
[P-FF6FC9C536] McElrath, Karen, Taylor, Angela et al. (2016). "Black–White Disparities in Criminal Justice Referrals to Drug Treatment: Addressing Treatment Need or Expanding the Diagnostic Net" — Behavioral Sciences | disc=critical_psychiatry (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Examines race and diagnosis among treatment referrals in North Carolina. Suggests that cannabis abuse diagnoses widened the net to people under criminal justice control with few cannabis problems, most markedly for Black people.
