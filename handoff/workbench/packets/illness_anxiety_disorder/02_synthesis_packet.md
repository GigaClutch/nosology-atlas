# WORKBENCH TASK — STAGE 2: EXECUTIVE HUB SYNTHESIS (`illness_anxiety_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Ground every number and claim strictly in the Analytics & Verified Paper Catalog below.
- **Exact Output Path (write ONLY this file):** `outputs/illness_anxiety_disorder/02_hub_draft.json`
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
Name: Illness Anxiety Disorder | Status: core_dsm_icd | Cluster: somatic_dissociative
DSM-5-TR: F45.21 | ICD-11: 6B23 | HiTOP: Somatoform / Internalizing
Prevalence: ~1.3–3.0% community (Rank #35; source: DSM-5-TR / Sunderland et al.)
Summary: Preoccupation with having or acquiring a serious illness in the absence of major somatic symptoms; placed in Somatic chapter in DSM-5-TR but OC-related chapter in ICD-11.

=== AGENT 5 COMPUTED ANALYTICS (EXACT — DO NOT CONTRADICT) ===
{"corpus_stats": {"total_papers": 231, "extracted_papers": 44, "extracted_full_text_count": 2, "full_text_count": 20, "abstract_only_count": 208, "metadata_only_count": 3, "full_text_pct": 8.7, "total_citations": 23238, "median_citations": 72, "median_sample_size": 577, "empirical_with_sample_n": 26, "year_min": 1979, "year_max": 2026, "unclassified_reference_edges": 601, "bps_framing_divergence": 62.6, "extracted_evidence_pyramid": {"qualitative": 5, "meta_analysis": 6, "systematic_review": 9, "philosophical_conceptual": 4, "epidemiological_cohort": 10, "historical": 1, "review_or_commentary": 7, "genetics_gwas": 1, "neuroimaging": 1}}, "approach_counts_surveyed": {"biological": 89, "psychological": 72, "social": 55, "philosophical": 15}, "discipline_counts_surveyed": {"psychiatry": 70, "neuroscience": 15, "genetics": 3, "psychopharmacology": 1, "clinical_psychology": 68, "cognitive_psychology": 2, "developmental_psychology": 2, "epidemiology": 31, "public_health": 19, "sociology": 3, "anthropology": 0, "history_of_psychiatry": 2, "philosophy_of_psychiatry": 8, "phenomenology": 3, "bioethics_law": 0, "critical_psychiatry": 1, "lived_experience": 3}, "cross_discipline_cohesion_score": 65.4, "cross_discipline_resolved_links": 393, "approach_cohesion_score": 55.2, "isolated_disciplines": ["sociology"], "self_citation_rates": {"psychiatry": 0.462, "neuroscience": 0.5, "genetics": 0.333, "clinical_psychology": 0.393, "cognitive_psychology": 0.429, "developmental_psychology": 0.286, "epidemiology": 0.235, "public_health": 0.188, "sociology": 0.765, "history_of_psychiatry": 0.0, "phenomenology": 0.0, "bioethics_law": 0.0}, "strongest_citation_bridges": [{"source_discipline": "clinical_psychology", "target_discipline": "psychiatry", "citation_share": 0.241, "count": 27}, {"source_discipline": "public_health", "target_discipline": "psychiatry", "citation_share": 0.406, "count": 26}, {"source_discipline": "psychiatry", "target_discipline": "clinical_psychology", "citation_share": 0.22, "count": 20}, {"source_discipline": "clinical_psychology", "target_discipline": "public_health", "citation_share": 0.134, "count": 15}, {"source_discipline": "developmental_psychology", "target_discipline": "neuroscience", "citation_share": 0.5, "count": 14}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 231 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"philosophical": 8, "social": 17, "biological": 5, "psychological": 14}, "bps_n_by_discipline": {"lived_experience": 3, "sociology": 1, "public_health": 9, "philosophy_of_psychiatry": 2, "phenomenology": 2, "epidemiology": 6, "critical_psychiatry": 1, "history_of_psychiatry": 1, "genetics": 2, "developmental_psychology": 2, "psychiatry": 1, "clinical_psychology": 10, "cognitive_psychology": 2, "psychopharmacology": 1, "neuroscience": 1}, "bps_n_by_era": {"2015–Present": 30, "2000–2014": 13, "Pre-2000": 1}, "bps_overall": {"bio": 0.203, "psycho": 0.516, "social": 0.281}, "bps_by_approach": {"biological": {"bio": 0.57, "psycho": 0.34, "social": 0.09}, "psychological": {"bio": 0.114, "psycho": 0.721, "social": 0.165}, "social": {"bio": 0.226, "psycho": 0.376, "social": 0.398}, "philosophical": {"bio": 0.081, "psycho": 0.562, "social": 0.357}}, "bps_by_discipline": {"lived_experience": {"bio": 0.067, "psycho": 0.517, "social": 0.416}, "sociology": {"bio": 0.05, "psycho": 0.3, "social": 0.65}, "public_health": {"bio": 0.2, "psycho": 0.389, "social": 0.411}, "philosophy_of_psychiatry": {"bio": 0.125, "psycho": 0.55, "social": 0.325}, "phenomenology": {"bio": 0.05, "psycho": 0.775, "social": 0.175}, "epidemiology": {"bio": 0.292, "psycho": 0.383, "social": 0.325}, "critical_psychiatry": {"bio": 0.1, "psycho": 0.3, "social": 0.6}, "history_of_psychiatry": {"bio": 0.25, "psycho": 0.3, "social": 0.45}, "genetics": {"bio": 0.675, "psycho": 0.225, "social": 0.1}, "developmental_psychology": {"bio": 0.275, "psycho": 0.4, "social": 0.325}, "psychiatry": {"bio": 0.15, "psycho": 0.7, "social": 0.15}, "clinical_psychology": {"bio": 0.095, "psycho": 0.755, "social": 0.15}, "cognitive_psychology": {"bio": 0.05, "psycho": 0.875, "social": 0.075}, "psychopharmacology": {"bio": 0.6, "psycho": 0.35, "social": 0.05}, "neuroscience": {"bio": 0.75, "psycho": 0.2, "social": 0.05}}, "bps_by_era": {"Pre-2000": {"bio": 0.05, "psycho": 0.9, "social": 0.05}, "2000–2014": {"bio": 0.196, "psycho": 0.635, "social": 0.169}, "2015–Present": {"bio": 0.212, "psycho": 0.452, "social": 0.336}}, "evidence_pyramid": {"review_or_commentary": 121, "meta_analysis": 16, "epidemiological_cohort": 28, "systematic_review": 16, "rct": 18, "philosophical_conceptual": 11, "qualitative": 16, "genetics_gwas": 1, "neuroimaging": 2, "historical": 2}, "weird_analysis": {"weird_pct": 94.6, "non_weird_pct": 5.4, "unknown_geo_count": 28, "known_geo_count": 203, "by_region": {"Western & Northern Europe": 108, "North America": 55, "Southern & Eastern Europe": 16, "Oceania": 12, "East & Southeast Asia": 6, "Middle East & North Africa": 5, "Sub-Saharan Africa": 1}, "top_countries": [{"country": "GB", "count": 52}, {"country": "US", "count": 41}, {"country": "SE", "count": 19}, {"country": "DE", "count": 16}, {"country": "CA", "count": 14}, {"country": "IT", "count": 14}, {"country": "AU", "count": 10}, {"country": "NL", "count": 6}, {"country": "NO", "count": 4}, {"country": "CN", "count": 4}]}, "epistemic_distribution": {"active_debate": 29, "heterodox_minority": 2, "mainstream_consensus": 12, "historical": 1}, "validity_index": 73.3, "controversy_index": 82.2, "literature_comorbidity_updates": [{"target_id": "post_traumatic_stress_disorder", "target_name": "Post-Traumatic Stress Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-128D7F2F6B"], "description": "Health anxiety correlated with PTSD symptoms; 28.9% of the whole sample had clinical or subclinical PTSD symptoms, which is not a co-occurrence rate."}, {"target_id": "orthorexia_nervosa", "target_name": "Orthorexia Nervosa", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-E538207F83"], "description": "Health anxiety independently predicted orthorexia symptoms; no co-occurrence rate given."}]}

=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===
[P-2D30169428] Zhou C, Xiu H et al. (2021). "Characterizing the dissemination of misinformation on social media in health emergencies: An empirical study based on COVID-19" — Information processing & management | disc=Discipline.PUBLIC_HEALTH (social) | depth=full_text
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.00/0.30/0.70) | val=not_addressed
  findings: (interdisciplinary_interfaces) Analysis of 12,101 Sina Weibo texts found that advice/caution misinformation, help-seeking misinformation and emotional support increased misinformation spread;
  quotes: "The dissemination of misinformation in health emergencies poses serious threats to public health and increases health anxiety." (Background assertion about health anxiety, not a finding)
[P-A51141357F] Cheval B, Sivaramakrishnan H et al. (2021). "Relationships between changes in self-reported physical activity, sedentary behaviour and health during the coronavirus (COVID-19)" — Journal of sports sciences | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=267 | bps=(0.45/0.30/0.25) | val=not_addressed
  findings: (cross_cultural_demographic) During lockdown (267 participants at wave 1, 110 at wave 2), more leisure-time sedentary behaviour was associated with poorer physical and mental health. The st
  quotes: "Lockdown resulted in higher time spent in walking and moderate physical activity (~10min/day) and in sedentary behaviour (~75min/day), compared to pre COVID-19." (Lockdown behaviour change, not illness anxiety disorder)
[P-BA39492085] Sun Y, Wu Y et al. (2023). "Comparison of mental health symptoms before and during the covid-19 pandemic: evidence from a systematic review and meta-analysis " — BMJ (Clinical research ed.) | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.15/0.35/0.50) | val=not_addressed
  findings: (cross_cultural_demographic) Across 134 cohorts, general-population anxiety symptoms did not change from before to during the pandemic (SMD 0.05, 95% CI -0.04 to 0.13). The review does not 
  quotes: "Small negative changes occurred for women or female participants in all domains." (General mental health result, not illness anxiety disorder)
[P-D994D9B9C7] Andermo S, Hallgren M et al. (2020). "School-related physical activity interventions and mental health among children: a systematic review and meta-analysis" — Sports medicine - open | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=meta_analysis | n=None | bps=(0.40/0.35/0.25) | val=not_addressed
  findings: (treatment_landscape) Thirty-one articles on school physical activity suggest reduced anxiety and better resilience in children, with considerable heterogeneity. The review does not 
  quotes: "the studies show considerable heterogeneity. The results should therefore be interpreted with caution." (Caution about school-activity evidence, not illness anxiety disorder)
[P-7243195BF0] Barsky AJ, Ettner SL et al. (2001). "Resource utilization of patients with hypochondriacal health anxiety and somatization" — Medical care | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=876 | bps=(0.15/0.50/0.35) | val=not_addressed
  findings: (interdisciplinary_interfaces) The top 14% of 876 primary care patients on somatization and health anxiety had higher adjusted outpatient costs in the prior year ($1,312 vs $954) and more vis; (validity_state_of_research) The difference persisted after adjustment for sociodemographic characteristics and medical morbidity; somatization and health anxiety were not separated.
  quotes: "This differential persists after adjusting for differences in sociodemographic characteristics and medical morbidity." (Robustness of higher use)
[P-9CD92EB203] Sunderland M, Newby JM et al. (2013). "Health anxiety in Australia: prevalence, comorbidity, disability and service use" — The British journal of psychiatry : the journal of mental sc | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=None | bps=(0.25/0.40/0.35) | val=supportive
  findings: (cross_cultural_demographic) Health anxiety affected about 5.7% of Australians over the lifetime, and 3.4% met criteria at interview.; (validity_state_of_research) Health anxiety was associated with more distress, impairment, disability and service use.; (cross_cultural_demographic) Age, employment, smoking and comorbid physical conditions were related to health anxiety symptoms.
  quotes: "Health anxiety affects approximately 5.7% of the Australian population across the lifespan and 3.4% met criteria for health anxiety at the time of the interview" (Population prevalence)
[P-128D7F2F6B] Johnson SU, Ebrahimi OV et al. (2020). "PTSD symptoms among health workers and public service providers during the COVID-19 outbreak" — PloS one | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=1773 | bps=(0.10/0.50/0.40) | val=not_addressed
  findings: (interdisciplinary_interfaces) Among 1,773 Norwegian health and public service workers, health anxiety was one of several factors significantly associated with PTSD symptoms after adjustment.; (evidence_quality_replication) The survey was cross-sectional and health anxiety was assessed with specific items, so direction is unknown.
  quotes: "Worries about job and economy, negative metacognitions, burnout, health anxiety and emotional support were significantly associated with PTSD symptoms" (Health anxiety as a correlate of PTSD symptoms)
[P-55625A7485] Kubb C, Foran HM (2020). "Online Health Information Seeking by Parents for Their Children: Systematic Review and Agenda for Further Research" — Journal of medical Internet research | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.05/0.40/0.55) | val=not_addressed
  findings: (cross_cultural_demographic) Six of 33 studies found high parental health anxiety, with prevalences from 14% to 52%.; (interdisciplinary_interfaces) Parents wished for more guidance on reliable information but rarely discussed web findings with the pediatrician.
  quotes: "A total of 6 studies found high parental health anxiety, with prevalences ranging from 14% to 52%." (Range of parental health anxiety)
[P-81AA8ABF61] Vandvik PO, Wilhelmsen I et al. (2004). "Comorbidity of irritable bowel syndrome in general practice: a striking feature with clinical implications" — Alimentary pharmacology & therapeutics | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=1448 | bps=(0.45/0.35/0.20) | val=not_addressed
  findings: (nosology_heterogeneity) Of 22 comorbid symptoms, 20 were more frequent in 208 irritable bowel patients than in 1,240 controls (odds ratios 2-7).; (interdisciplinary_interfaces) The authors suggest that assessing comorbid somatic symptoms might identify subgroups; the source text reports no result specific to illness anxiety.
  quotes: "structured assessment of comorbid somatic symptoms might identify subgroups with different aetiology and needs of treatment" (Subgroup hypothesis in irritable bowel syndrome)
[P-A946AF325A] Assaysh-Öberg S, Borneskog C et al. (2023). "Women's experience of infertility & treatment - A silent grief and failed care and support" — Sexual & reproductive healthcare : official journal of the S | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=503 | bps=(0.10/0.40/0.50) | val=not_addressed
  findings: (lived_experience_epistemic) A metasynthesis of 19 qualitative studies (503 women) on infertility and IVF identified personal reproductive trauma, relationship effects and being failed by h
  quotes: "the healthcare system and providers lacked adequate support, holistic and caring care, and the women felt dehumanized and failed by the healthcare system" (Care experience in infertility, not illness anxiety disorder)
[P-C1D315DD50] Blom V, Lönn A et al. (2021). "Lifestyle Habits and Mental Health in Light of the Two COVID-19 Pandemic Waves in Sweden, 2020" — International journal of environmental research and public h | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=5599 | bps=(0.25/0.35/0.40) | val=not_addressed
  findings: (cross_cultural_demographic) Among 5,599 Swedish working adults, negative lifestyle changes and more mentally passive sitting were associated with higher odds of mental ill-health, a compos
  quotes: "Negative changes in lifestyle habits and more time in a mentally passive state sitting at home were associated with higher odds of mental ill-health" (Association; health anxiety is one of several components)
[P-278DED4C21] David Mataix‐Cols, Kayoko Isomura et al. (2023). "All-Cause and Cause-Specific Mortality Among Individuals With Hypochondriasis" — JAMA Psychiatry | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=epidemiological_cohort | n=45419 | bps=(0.35/0.40/0.25) | val=supportive
  findings: (validity_state_of_research) All-cause mortality was higher in 4,129 people with hypochondriasis than in 41,290 matched controls (HR 1.69, 95% CI 1.47-1.93).; (validity_state_of_research) Both natural and unnatural deaths were increased.
  quotes: "Comparing 4,129 people with hypochondriasis and 41,290 matched controls, all-cause mortality was higher (HR 1.69, 95% CI 1.47-1.93)." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-7F79BA7F1F] Williams MJ, McManus F et al. (2011). "Mindfulness-based cognitive therapy for severe health anxiety (hypochondriasis): an interpretative phenomenological analysis of pa" — The British journal of clinical psychology | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only
  tier=active_debate | design=qualitative | n=9 | bps=(0.05/0.85/0.10) | val=supportive
  findings: (lived_experience_epistemic) Most of nine interviewed participants found mindfulness-based cognitive therapy acceptable and beneficial for severe health anxiety.; (treatment_landscape) Attending to bodily sensations in practice did not worsen participants' health anxiety.
  quotes: "the focusing of attention upon bodily sensations required in MBCT practice did not exacerbate participants' health anxiety" (Safety of body-focused attention) | "The majority of participants considered MBCT to be an acceptable and beneficial treatment for health anxiety." (Acceptability)
[P-816214B3E7] Valentine AZ, Hall SS et al. (2024). "Waiting-list interventions for children and young people using child and adolescent mental health services: a systematic review" — BMJ mental health | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=1253 | bps=(0.05/0.55/0.40) | val=not_addressed
  findings: (treatment_landscape) Eighteen studies (1,253 young people) describe promising but low-quality evidence for waiting-list interventions in child mental health services. The review doe
  quotes: "There is limited research exploring waiting list interventions, however, the findings from small-scale studies are promising." (Conclusion about child services, not illness anxiety disorder)
[P-4DACF5591C] Valdés-Badilla P, Herrera-Valenzuela T et al. (2021). "Effects of Olympic Combat Sports on Older Adults' Health Status: A Systematic Review" — International journal of environmental research and public h | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=735 | bps=(0.60/0.25/0.15) | val=not_addressed
  findings: (treatment_landscape) Twelve trials (392 females, 343 males) suggest Olympic combat sports training improves physical and psychoemotional health in older adults. The review does not 
  quotes: "OCS interventions improves older adults' physical-functional, physiological, and psychoemotional health." (Conclusion about older adults' exercise, not illness anxiety disorder)
[P-B9DB466C05] Usher-Smith JA, Silarova B et al. (2017). "Incorporating cancer risk information into general practice: a qualitative study using focus groups with health professionals" — The British journal of general practice : the journal of the | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=qualitative | n=24 | bps=(0.20/0.40/0.40) | val=not_addressed
  findings: (interdisciplinary_interfaces) General practice professionals (n = 24) supported personalised cancer risk information while recognising that the word 'cancer' could generate health anxiety.
  quotes: "The word 'cancer' was seen as a potentially powerful motivator for lifestyle change but the fact that it could generate health anxiety was also recognised." (Health anxiety as a possible cost of risk information)
[P-DC2C977AAE] Russell Noyes (2011). "The Transformation of Hypochondriasis in British Medicine, 1680-1830" — Social History of Medicine | disc=Discipline.HISTORY_OF_PSYCHIATRY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=historical | design=historical | n=None | bps=(0.25/0.30/0.45) | val=not_addressed
  findings: (historical_trajectory) Between 1680 and 1830 hypochondriasis moved from the abdominal organs to the nerves and brain and finally the mind.; (biopsychosocial_balance) The change is linked to the shift from bedside to hospital medicine and to changing class meanings in English society.
  quotes: "Describes how hypochondriasis moved from the abdominal organs to the nerves and brain and finally the mind." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-DC9F2CAA4C] Katarina Kikas, Aliza Werner‐Seidler et al. (2025). "Illness anxiety disorder: A qualitative study of people with health anxiety and their experiences seeking and avoiding medical car" — British Journal of Clinical Psychology | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=37 | bps=(0.05/0.55/0.40) | val=not_addressed
  findings: (lived_experience_epistemic) Thirty-seven people described both seeking and avoiding medical care, driven by symptoms, worry, reassurance-seeking, cost and bad past experiences with health 
  quotes: "Drivers included symptoms, worry, reassurance-seeking, cost and bad past experiences with health professionals." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-EE848DE13F] Molly Kelly (2021). "Fearing the worst yet to come: Derrida and health anxiety" — Theory & Psychology | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=heterodox_minority | design=philosophical_conceptual | n=None | bps=(0.05/0.50/0.45) | val=mixed_critical
  findings: (interdisciplinary_interfaces) Derrida's readings of pharmakon and autoimmunity are used to explain why health anxiety is cyclical and ambivalent toward reassurance.; (controversy_fault_lines) The paper questions accounts of health anxiety as a signifier without a referent.
  theories: Derridean account of health anxiety [heterodox_minority]: Uses the ideas of pharmakon and autoimmunity to explain the cyclical course of health anxiety and its ambivalence toward
  quotes: "It questions accounts of health anxiety as a signifier without a referent." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-D5ECFD7B9A] Saadawi, Ghalya (2022). "Critical Incision: Hypochondria, Autotheory, and the Health-Illness Dialectic" — philoSOPHIA | disc=Discipline.CRITICAL_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=heterodox_minority | design=philosophical_conceptual | n=None | bps=(0.10/0.30/0.60) | val=skeptical
  findings: (controversy_fault_lines) Hypochondria is presented as an incision in the health-illness and mind-body divides.; (historical_trajectory) Hypochondria is treated as a historical symptom of modernity.
  theories: Hypochondria as a symptom of modernity [heterodox_minority]: Hypochondria exposes the instability of the health-illness divide rather than being only an individual disorder.
  quotes: "Presents hypochondria as an incision in the health-illness and mind-body divides and as a historical symptom of modernity." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-5BECBAFF08] Starcevic, Vladan (2013). "Hypochondriasis and health anxiety: conceptual challenges" — The British Journal of Psychiatry | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.20/0.60/0.20) | val=mixed_critical
  findings: (nosology_heterogeneity) The paper asks whether the two proposed replacements for hypochondriasis are really distinct and whether together they cover its full range.
  quotes: "Asks whether the two proposed replacements are really distinct and whether together they cover the full range of hypochondriasis." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-089ACEFDED] Brady, Robert E. (2023). "Challenging Interactions Between Patients With Severe Health Anxiety and the Healthcare System: A Qualitative Investigation" — Journal of Primary Care & Community Health | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=11 | bps=(0.05/0.60/0.35) | val=supportive
  findings: (lived_experience_epistemic) In interviews with 11 primary care patients, a trusting care relationship and noticing disconfirming evidence eased anxiety.; (interdisciplinary_interfaces) The five themes largely fitted cognitive-behavioural theory.
  quotes: "A trusting care relationship and noticing disconfirming evidence eased anxiety, and the themes largely fitted cognitive-behavioural theory." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-79857A3F79] Bulut, Burcu Pınar (2022). "A Helix of Anxiety: A Qualitative Analysis of the Personal Experiences of Individuals with Health Anxiety" — Psikoloji Çalışmaları / Studies in Psychology | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=14 | bps=(0.05/0.70/0.25) | val=not_addressed
  findings: (lived_experience_epistemic) Fourteen participants described loss at the core of their anxiety, being drawn into a vortex of symptoms and endless calls to experts.; (treatment_landscape) Medical information relaxed participants only briefly.
  quotes: "Medical information relaxed them only briefly." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th) | "Fourteen participants described loss at the core of their anxiety, being drawn into a vortex of symptoms and endless calls to experts." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-6BBC7D2C6C] Barbek, Rieke (2022). "Ethnic and migration-related inequalities in health anxiety: A systematic review and meta-analysis" — Frontiers in Psychology | disc=Discipline.SOCIOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=meta_analysis | n=5082 | bps=(0.05/0.30/0.65) | val=not_addressed
  findings: (cross_cultural_demographic) Pooling 14 North American studies gave higher odds of health anxiety in migrants and minorities (OR 1.39, 95% CI 1.01-1.92).; (evidence_quality_replication) The association was not robust after adjustment for publication bias (OR 1.18, 95% CI 0.83-1.69).
  quotes: "After adjusting for publication bias the result was not robust (OR 1.18, 95% CI 0.83-1.69)." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-FC41F4274A] Kawka, Hannah (2023). "The global economic burden of health anxiety/hypochondriasis- a systematic review" — BMC Public Health | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=systematic_review | n=None | bps=(0.10/0.40/0.50) | val=supportive
  findings: (validity_state_of_research) Ten studies reported costs from about 857 to 21,138 US dollars per person per year.; (evidence_quality_replication) Indirect costs were rarely measured, so the authors consider the burden underestimated.
  quotes: "Indirect costs were rarely measured, so the authors think the burden is underestimated." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-37DFE6003C] Maheu C, Singh M et al. (2021). "Fear of Cancer Recurrence, Health Anxiety, Worry, and Uncertainty: A Scoping Review About Their Conceptualization and Measurement " — Frontiers in psychology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=systematic_review | n=None | bps=(0.15/0.65/0.20) | val=mixed_critical
  findings: (nosology_heterogeneity) Across 82 breast cancer survivorship studies, fear of recurrence, health anxiety, worry and uncertainty shared attributes such as internal and external triggers; (evidence_quality_replication) Fifteen approaches were used to measure health anxiety, and there is no consensus on conceptualization or measurement of the four constructs.
  quotes: "In survivorship research, these similar, yet different constructs are frequently used interchangeably and multiple instruments are used in to measure them." (Construct confusion) | "Eighteen approaches were used to measure FCR, 15 for HA, 8 for worry, and 4 for uncertainty." (Measurement heterogeneity)
[P-FA347D1D2F] Warwick HM, Salkovskis PM (1990). "Hypochondriasis" — Behaviour research and therapy | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=philosophical_conceptual | n=None | bps=(0.05/0.90/0.05) | val=supportive
  findings: (historical_trajectory) In 1990 the authors judged that the conceptualization and treatment of health anxiety had developed very little compared with other anxiety problems.; (treatment_landscape) They proposed a cognitive-behavioural account of how hypochondriacal problems develop and persist, with treatment principles.
  quotes: "a cognitive-behavioural approach is proposed to account for the development and maintenance of hypochondriacal problems" (Founding cognitive-behavioural proposal) | "the conceptualization and treatment of health anxiety has developed very little in recent years" (State of the field in 1990)
[P-40A2F9B1FD] McMullan RD, Berle D et al. (2019). "The relationships between health anxiety, online health information seeking, and cyberchondria: Systematic review and meta-analysi" — Journal of affective disorders | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=7373 | bps=(0.05/0.75/0.20) | val=not_addressed
  findings: (interdisciplinary_interfaces) Health anxiety correlated positively with online health information seeking (r = 0.34, 95% CI 0.20-0.48) across meta-analyses covering 20 studies and 7,373 part; (evidence_quality_replication) The authors caution that primary studies rely heavily on one measure, the Cyberchondria Severity Scale.
  quotes: "Our review found a positive correlation between health anxiety and online health information seeking, and between health anxiety and cyberchondria." (Main conclusion)
[P-4EF2C76765] Abramowitz JS, Deacon BJ et al. (2007). "The Short Health Anxiety Inventory: Psychometric Properties and Construct Validity in a Non-clinical Sample" — Cognitive therapy and research | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.05/0.90/0.05) | val=supportive
  findings: (validity_state_of_research) In medically healthy students the SHAI had good psychometric properties and three factors: perceived likelihood of illness, perceived severity and body vigilanc; (interdisciplinary_interfaces) Facets of health anxiety uniquely predicted safety-seeking behavior and medical utilization.
  quotes: "Facets of health anxiety uniquely predicted increased safety-seeking behavior and medical utilization, behaviors that are commonly observed in HC." (Predictive validity) | "Contemporary conceptualizations of hypochondriasis (HC) as severe health anxiety have led to the development of cognitive-behavioral approaches" (Conceptual framing)
[P-F85CE185A7] Alberts NM, Hadjistavropoulos HD et al. (2013). "The Short Health Anxiety Inventory: a systematic review and meta-analysis" — Journal of anxiety disorders | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.05/0.90/0.05) | val=supportive
  findings: (validity_state_of_research) The SHAI has acceptable internal consistency, strong construct validity and sensitivity to treatment, based on 42 informative papers.; (evidence_quality_replication) Factor-analytic findings disagree, with most support for the original two factors.; (evidence_quality_replication) Test-retest reliability, cut-off scores and use in diverse samples still need study.
  quotes: "The SHAI is a psychometrically sound tool for assessing health anxiety across samples." (Main conclusion) | "Discrepancies have been observed between the findings of factor analytic studies, largely as a result of varying methods used." (Unsettled factor structure)
[P-C67FBD5A11] Lebel S, Mutsaers B et al. (2020). "Health anxiety and illness-related fears across diverse chronic illnesses: A systematic review on conceptualization, measurement, " — PloS one | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.20/0.60/0.20) | val=mixed_critical
  findings: (nosology_heterogeneity) Across 401 articles there was no agreement on when fear of illness becomes 'excessive', although a mild-to-severe continuum may be appropriate.; (validity_state_of_research) Clinical levels of illness fears were common (>20%), stable over time and harmful to quality of life in chronic illness.; (evidence_quality_replication) Only a minority of studies used a psychiatric perspective, limiting generalizability across diseases.
  quotes: "there is a lack of agreement about when the level of fear becomes 'excessive.'" (Unresolved diagnostic threshold) | "There appears to be some applicability of DSM-5 disorders to the experience of fear of illness/symptoms in patients with a chronic illness." (Tentative support for applying DSM-5 categories)
[P-7B8A86F3A6] Horenstein A, Heimberg RG (2020). "Anxiety disorders and healthcare utilization: A systematic review" — Clinical psychology review | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.10/0.60/0.30) | val=not_addressed
  findings: (interdisciplinary_interfaces) Most of the 70 reviewed studies link anxiety disorders and health anxiety with increased healthcare use across settings.; (evidence_quality_replication) There is preliminary but limited evidence that anxiety can sometimes go with delayed, irregular or inconsistent use of services.
  quotes: "the majority of the studies reviewed indicate that anxiety disorders and health anxiety are associated with increased healthcare utilization across multiple car" (Main direction of the evidence)
[P-1D1CE92ED4] Simpson R, Booth J et al. (2014). "Mindfulness based interventions in multiple sclerosis--a systematic review" — BMC neurology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=183 | bps=(0.20/0.70/0.10) | val=not_addressed
  findings: (treatment_landscape) Three studies (n = 183) suggest mindfulness-based interventions may benefit some people with multiple sclerosis. The review does not study illness anxiety disor
  quotes: "From the limited data available, MBIs may benefit some MS patients in terms of QOL, mental health, and some physical health measures." (Conclusion about multiple sclerosis, not illness anxiety disorder)
[P-7D5AD63B85] Olatunji BO, Kauffman BY et al. (2014). "Cognitive-behavioral therapy for hypochondriasis/health anxiety: a meta-analysis of treatment outcome and moderators" — Behaviour research and therapy | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=1081 | bps=(0.05/0.90/0.05) | val=supportive
  findings: (treatment_landscape) Across 13 RCTs (n = 1,081), CBT outperformed controls at post-treatment (Hedges's g = 0.95) and, less strongly, at follow-up (g = 0.34).; (evidence_quality_replication) Effects were smaller against treatment as usual than against waitlist.; (treatment_landscape) More sessions were associated with larger post-treatment effects.
  quotes: "CBT outperformed control conditions on primary outcome measures at post-treatment (Hedges's g = 0.95) and at follow-up (Hedges's g = 0.34)" (Main efficacy result) | "smaller effect sizes were observed for CBT vs. treatment as usual control conditions than for CBT vs. waitlist control" (Dependence on comparator)
[P-A875187C8C] Fergus TA (2013). "Cyberchondria and intolerance of uncertainty: examining when individuals experience health anxiety in response to Internet searche" — Cyberpsychology, behavior and social networking | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=512 | bps=(0.05/0.85/0.10) | val=not_addressed
  findings: (interdisciplinary_interfaces) The link between frequency of medical Internet searches and health anxiety grew stronger as intolerance of uncertainty increased in 512 medically healthy adults; (biopsychosocial_balance) The moderating effect was not attributable to general distress.
  quotes: "the relationship between the frequency of Internet searches for medical information and health anxiety grew increasingly stronger as IU increased" (Moderation finding)
[P-3466E0BC41] Uy JP, Tan AP et al. (2023). "Effects of maternal childhood trauma on child emotional health: maternal mental health and frontoamygdala pathways" — Journal of child psychology and psychiatry, and allied disci | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=541 | bps=(0.35/0.30/0.35) | val=not_addressed
  findings: (biopsychosocial_balance) Maternal childhood neglect was indirectly linked to child internalizing problems through maternal prenatal and postnatal mental health (N = 541 mothers; 89 chil
  quotes: "Greater maternal childhood neglect was indirectly associated with greater internalizing problems serially through a pathway of worse maternal prenatal and postn" (Intergenerational pathway, not illness anxiety disorder)
[P-E538207F83] Greville-Harris M, Talbot CV et al. (2022). "Conceptualisations of health in orthorexia nervosa: a mixed-methods study" — Eating and weight disorders : EWD | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=362 | bps=(0.05/0.65/0.30) | val=not_addressed
  findings: (interdisciplinary_interfaces) In 362 participants, health anxiety and beliefs in health controllability independently predicted orthorexic symptoms.; (lived_experience_epistemic) Among 141 people at risk for orthorexia, themes included 'health is more than thin ideals' and 'taking control of your body'.
  quotes: "Our quantitative analysis revealed that health anxiety and beliefs in health controllability independently predicted ON symptomatology." (Interface with orthorexia)
[P-DFF39C73FF] Maggo S, Kennedy MA et al. (2019). "Common CYP2D6, CYP2C9, and CYP2C19 Gene Variants, Health Anxiety, and Neuroticism Are Not Associated With Self-Reported Antidepres" — Frontiers in genetics | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=active_debate | design=genetics_gwas | n=194 | bps=(0.60/0.35/0.05) | val=not_addressed
  findings: (treatment_landscape) In a case-control study of 194 people, past intolerance of an SSRI or SNRI was not associated with the tested pharmacogene variants, health anxiety or neurotici; (evidence_quality_replication) Tolerability was self-reported and the study is a candidate-gene design, not a GWAS; the null result does not exclude smaller effects.
  quotes: "There was no consistent evidence that cases had higher psychological distress, health anxiety, or neuroticism." (Null result for health anxiety)
[P-16E2D9C416] Nasiri M, Mohammadkhani S et al. (2022). "The structural model of cyberchondria based on personality traits, health-related metacognition, cognitive bias, and emotion dysre" — Frontiers in psychiatry | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=703 | bps=(0.05/0.90/0.05) | val=not_addressed
  findings: (interdisciplinary_interfaces) In 703 adults, health metacognition, cognitive bias and emotion dysregulation fully mediated the relation of neuroticism and extraversion to cyberchondria.; (evidence_quality_replication) The model rests on self-report questionnaires, so the mediation is statistical and does not establish cause.
  quotes: "health-related metacognition, cognitive bias, and emotion dysregulation could demonstrate a full mediating role in the correlation between personality traits an" (Mediation model)
[P-40BA0E44D3] Gehrt TB, Macoveanu J et al. (2023). "Resting-state connectivity and neural response to emotional images in patients with severe health anxiety: An fMRI study" — Journal of affective disorders | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=neuroimaging | n=44 | bps=(0.75/0.20/0.05) | val=not_addressed
  findings: (biopsychosocial_balance) Twenty-two patients with severe health anxiety showed greater resting connectivity in the left dorsolateral prefrontal cortex than 22 controls.; (evidence_quality_replication) No significant group differences appeared in the amygdala, insula or whole brain during the picture task; with 22 per group this is not evidence of absence.
  quotes: "behavioral biases in health anxiety may be related to aberrant left dorsolateral prefrontal cortex functional connectivity at rest" (Main imaging interpretation) | "the health anxiety patients did not show significant hyperactivations of amygdala and insula during processing of emotional stimuli" (Null task finding)
[P-3A1E205106] Josep Pol-Fuster, Lorena Fernández de la Cruz et al. (2026). "Familial Clustering of Hypochondriasis" — Psychotherapy and Psychosomatics | disc=Discipline.GENETICS (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=5800000 | bps=(0.70/0.15/0.15) | val=supportive
  findings: (biopsychosocial_balance) Risk rose with relatedness: full siblings HR 9.5, half siblings 5.6 and cousins 2.6.; (validity_state_of_research) The authors call the disorder familial and likely heritable; familial clustering alone does not separate genes from shared environment.
  quotes: "Among 5.8 million people born in Sweden, risk rose with relatedness: full siblings HR 9.5, half siblings 5.6 and cousins 2.6." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-648ADA2594] Tyrer, Peter J (2014). "The departure of hypochondriasis is no loss" — Australian & New Zealand Journal of Psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.15/0.70/0.15) | val=supportive
  findings: (nosology_heterogeneity) Replying to Starcevic, the author argues that the DSM-5 change is no loss.; (treatment_landscape) Placing the problem among anxiety disorders is said to give impetus to effective treatment such as CBT for health anxiety.
  quotes: "It argues that placing the problem among anxiety disorders gives impetus to effective treatment such as CBT for health anxiety." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-EA3BED528B] Rask, Charlotte Ulrikka (2023). "Annual Research Review: Health anxiety in children and adolescents—developmental aspects and cross-generational influences" — Journal of Child Psychology and Psychiatry | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.20/0.50/0.30) | val=supportive
  findings: (validity_state_of_research) Childhood health anxiety can persist through adolescence.; (biopsychosocial_balance) Early exposure to serious illness and transmission from parents are discussed as risks.; (treatment_landscape) No youth-specific treatment had been tested.
  quotes: "Early exposure to serious illness and transmission from parents are discussed as risks, and no youth-specific treatment had been tested." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-9B82E301EA] Taylor, Steven J. (2011). "Etiology of hypochondriasis: A preliminary behavioral genetic-investigation" — International Journal of Genetics and Gene Therapy journal | disc=Discipline.GENETICS (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=614 | bps=(0.65/0.30/0.05) | val=not_addressed
  findings: (biopsychosocial_balance) In 167 identical and 140 fraternal twin pairs, additive genetic factors explained 54 to 69% of variance and shared environment none.; (evidence_quality_replication) The authors call the investigation preliminary.
  quotes: "In 167 identical and 140 fraternal twin pairs, additive genetic factors explained 54 to 69% of variance and shared environment none." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-C1403CEEEE] José María Ariso (2022). "Hypochondriacal Doubt: How It Devours Itself Despite Its Seeming Consistence" — The Journal of Medicine and Philosophy A Forum for Bioethics | disc=philosophy_of_psychiatry (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Scout summary (not the abstract): Uses Wittgenstein's On Certainty to separate genuine doubt from behaviour that only looks like doubt. It argues that hypochondriacal doubt finally makes no sense, and suggests how staff and family can help the person overcome it.
[P-F92D3E82A5] Stephen Heath (2011). "Hypochondria: medical condition, creative malady" — Brain | disc=history_of_psychiatry (social) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Scout summary (not the abstract): Draws on Kant, film and fiction to describe hypochondria as doubt that negative tests cannot settle. Only the opening of the essay was seen.
[P-6E6656947A] Belling, Catherine (2012). "A Condition of Doubt: The Meanings of Hypochondria" — Oxford University Press | disc=philosophy_of_psychiatry (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Scout summary (not the abstract): Argues that contemporary hypochondria is less a mental illness in particular patients than a rational if maladaptive condition arising from gaps between what doctors and patients expect of medicine. Based on publisher and press descriptions and a review page, not the full text; the link goes to the review.
