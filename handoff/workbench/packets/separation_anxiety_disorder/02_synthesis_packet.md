# WORKBENCH TASK — STAGE 2: EXECUTIVE HUB SYNTHESIS (`separation_anxiety_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Ground every number and claim strictly in the Analytics & Verified Paper Catalog below.
- **Exact Output Path (write ONLY this file):** `outputs/separation_anxiety_disorder/02_hub_draft.json`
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
Name: Separation Anxiety Disorder | Status: core_dsm_icd | Cluster: anxiety
DSM-5-TR: F93.0 | ICD-11: 6B05 | HiTOP: Internalizing (Fear)
Prevalence: ~1.4% adults (12-mo) / ~4.8% lifetime (Rank #32; source: Silove et al. (WHO WMH Surveys))
Summary: Developmentally excessive fear regarding separation from attachment figures; DSM-5 removed childhood-only onset restriction, revealing substantial adult cases.

=== AGENT 5 COMPUTED ANALYTICS (EXACT — DO NOT CONTRADICT) ===
{"corpus_stats": {"total_papers": 297, "extracted_papers": 44, "extracted_full_text_count": 4, "full_text_count": 19, "abstract_only_count": 278, "metadata_only_count": 0, "full_text_pct": 6.4, "total_citations": 27640, "median_citations": 42, "median_sample_size": 264, "empirical_with_sample_n": 28, "year_min": 1987, "year_max": 2026, "unclassified_reference_edges": 84, "bps_framing_divergence": 64.2, "extracted_evidence_pyramid": {"philosophical_conceptual": 2, "qualitative": 3, "rct": 1, "review_or_commentary": 13, "epidemiological_cohort": 20, "historical": 1, "meta_analysis": 2, "neuroimaging": 1, "systematic_review": 1}}, "approach_counts_surveyed": {"biological": 144, "psychological": 89, "social": 56, "philosophical": 8}, "discipline_counts_surveyed": {"psychiatry": 109, "neuroscience": 12, "genetics": 10, "psychopharmacology": 13, "clinical_psychology": 37, "cognitive_psychology": 5, "developmental_psychology": 47, "epidemiology": 43, "public_health": 10, "sociology": 0, "anthropology": 2, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 5, "phenomenology": 1, "bioethics_law": 0, "critical_psychiatry": 1, "lived_experience": 1}, "cross_discipline_cohesion_score": 76.5, "cross_discipline_resolved_links": 378, "approach_cohesion_score": 52.1, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.372, "neuroscience": 0.389, "genetics": 0.217, "psychopharmacology": 0.034, "clinical_psychology": 0.229, "cognitive_psychology": 0.222, "developmental_psychology": 0.117, "epidemiology": 0.421, "public_health": 0.1, "phenomenology": 0.0}, "strongest_citation_bridges": [{"source_discipline": "psychiatry", "target_discipline": "clinical_psychology", "citation_share": 0.415, "count": 39}, {"source_discipline": "developmental_psychology", "target_discipline": "psychiatry", "citation_share": 0.377, "count": 29}, {"source_discipline": "clinical_psychology", "target_discipline": "psychiatry", "citation_share": 0.4, "count": 28}, {"source_discipline": "developmental_psychology", "target_discipline": "clinical_psychology", "citation_share": 0.195, "count": 15}, {"source_discipline": "psychopharmacology", "target_discipline": "psychiatry", "citation_share": 0.379, "count": 11}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 297 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"philosophical": 6, "psychological": 13, "social": 10, "biological": 15}, "bps_n_by_discipline": {"philosophy_of_psychiatry": 3, "lived_experience": 1, "developmental_psychology": 5, "public_health": 5, "psychopharmacology": 2, "cognitive_psychology": 2, "anthropology": 2, "history_of_psychiatry": 1, "genetics": 4, "critical_psychiatry": 1, "psychiatry": 5, "neuroscience": 4, "phenomenology": 1, "clinical_psychology": 6, "epidemiology": 2}, "bps_n_by_era": {"2015–Present": 28, "2000–2014": 15, "Pre-2000": 1}, "bps_overall": {"bio": 0.305, "psycho": 0.452, "social": 0.243}, "bps_by_approach": {"biological": {"bio": 0.59, "psycho": 0.27, "social": 0.14}, "psychological": {"bio": 0.142, "psycho": 0.687, "social": 0.171}, "social": {"bio": 0.131, "psycho": 0.398, "social": 0.471}, "philosophical": {"bio": 0.232, "psycho": 0.488, "social": 0.28}}, "bps_by_discipline": {"philosophy_of_psychiatry": {"bio": 0.28, "psycho": 0.427, "social": 0.293}, "lived_experience": {"bio": 0.05, "psycho": 0.5, "social": 0.45}, "developmental_psychology": {"bio": 0.15, "psycho": 0.61, "social": 0.24}, "public_health": {"bio": 0.106, "psycho": 0.368, "social": 0.526}, "psychopharmacology": {"bio": 0.8, "psycho": 0.15, "social": 0.05}, "cognitive_psychology": {"bio": 0.125, "psycho": 0.825, "social": 0.05}, "anthropology": {"bio": 0.05, "psycho": 0.3, "social": 0.65}, "history_of_psychiatry": {"bio": 0.1, "psycho": 0.8, "social": 0.1}, "genetics": {"bio": 0.7, "psycho": 0.083, "social": 0.217}, "critical_psychiatry": {"bio": 0.3, "psycho": 0.5, "social": 0.2}, "psychiatry": {"bio": 0.28, "psycho": 0.54, "social": 0.18}, "neuroscience": {"bio": 0.763, "psycho": 0.18, "social": 0.057}, "phenomenology": {"bio": 0.2, "psycho": 0.65, "social": 0.15}, "clinical_psychology": {"bio": 0.142, "psycho": 0.705, "social": 0.153}, "epidemiology": {"bio": 0.29, "psycho": 0.37, "social": 0.34}}, "bps_by_era": {"Pre-2000": {"bio": 0.2, "psycho": 0.65, "social": 0.15}, "2000–2014": {"bio": 0.345, "psycho": 0.427, "social": 0.228}, "2015–Present": {"bio": 0.287, "psycho": 0.459, "social": 0.254}}, "evidence_pyramid": {"epidemiological_cohort": 59, "rct": 19, "philosophical_conceptual": 5, "review_or_commentary": 157, "meta_analysis": 8, "qualitative": 33, "neuroimaging": 6, "historical": 7, "systematic_review": 3}, "weird_analysis": {"weird_pct": 84.1, "non_weird_pct": 15.9, "unknown_geo_count": 39, "known_geo_count": 258, "by_region": {"North America": 131, "Western & Northern Europe": 44, "Middle East & North Africa": 26, "Oceania": 22, "Southern & Eastern Europe": 18, "East & Southeast Asia": 12, "Latin America": 3, "Sub-Saharan Africa": 1, "South Asia": 1}, "top_countries": [{"country": "US", "count": 124}, {"country": "AU", "count": 22}, {"country": "IT", "count": 16}, {"country": "TR", "count": 15}, {"country": "DE", "count": 14}, {"country": "GB", "count": 13}, {"country": "NL", "count": 8}, {"country": "CN", "count": 8}, {"country": "IR", "count": 8}, {"country": "CA", "count": 7}]}, "epistemic_distribution": {"active_debate": 34, "mainstream_consensus": 8, "heterodox_minority": 2}, "validity_index": 76.7, "controversy_index": 89.5, "literature_comorbidity_updates": [{"target_id": "major_depressive_disorder", "target_name": "Major Depressive Disorder", "odds_ratio": 1.06, "co_occurrence_pct": null, "likelihood_score": 0.53, "supporting_paper_count": 2, "supporting_paper_ids": ["P-ACAC2312CD", "P-635D2E37BC"], "description": "All interviewees had depression by design, so this is not a co-occurrence estimate."}, {"target_id": "post_traumatic_stress_disorder", "target_name": "Post-Traumatic Stress Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.72, "supporting_paper_count": 3, "supporting_paper_ids": ["P-2528363FFD", "P-8A6C7C4F69", "P-E3D5FE2E96"], "description": "A combined posttraumatic and separation anxiety class made up 22% of the whole refugee sample; this is a class share, not a comorbidity rate."}, {"target_id": "panic_disorder", "target_name": "Panic Disorder", "odds_ratio": 3.45, "co_occurrence_pct": null, "likelihood_score": 0.72, "supporting_paper_count": 2, "supporting_paper_ids": ["P-A3788C4762", "P-635D2E37BC"], "description": "High co-occurrence attributed partly to symptom overlap; no estimate in the text provided."}, {"target_id": "agoraphobia", "target_name": "Agoraphobia", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-A3788C4762"], "description": "High co-occurrence attributed partly to symptom overlap; no estimate in the text provided."}, {"target_id": "dependent_personality_disorder", "target_name": "Dependent Personality Disorder", "odds_ratio": null, "co_occurrence_pct": 17.0, "likelihood_score": 0.45, "supporting_paper_count": 1, "supporting_paper_ids": ["P-1A5160E6F9"], "description": "Six cases (17%) in a small volunteer sample."}, {"target_id": "autism_spectrum_disorder", "target_name": "Autism Spectrum Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-F98F3A494A"], "description": "Separation anxiety disorder was among the most prevalent anxiety disorders in this group; no separate percentage in the text provided."}]}

=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===
[P-9ACA0F51E7] Radden, Jennifer (2019). "Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)" — Stanford Encyclopedia of Philosophy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=full_text
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.30/0.35/0.35) | val=not_addressed
  findings: (controversy_fault_lines) The entry describes the terminology of mental disorder as highly contentious and notes that some question whether such differences are disorders at all. The tex
  quotes: "Controversy attaches to these terms, as it does to particular" (Contested diagnostic language (general, not about separation anxiety))
[P-D70F98B9A2] Costello EJ, Copeland W et al. (2011). "Trends in psychopathology across the adolescent years: what changes when children become adolescents, and when adolescents become " — Journal of child psychology and psychiatry, and allied disci | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.33/0.34/0.33) | val=not_addressed
  findings: (nosology_heterogeneity) Rates of separation anxiety disorder fall from childhood to adolescence and again to early adulthood, while depression, panic disorder and agoraphobia rise by a
  quotes: "From adolescence to early adulthood there is a further increase in panic disorder, agoraphobia, and SUD, and a further decrease in SAD and ADHD." (Developmental decline in rates)
[P-F3E00FF4D5] Shear K, Jin R et al. (2006). "Prevalence and correlates of estimated DSM-IV child and adult separation anxiety disorder in the National Comorbidity Survey Repli" — The American journal of psychiatry | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=None | bps=(0.25/0.40/0.35) | val=supportive
  findings: (validity_state_of_research) Lifetime prevalence was estimated at 4.1% for childhood and 6.6% for adult separation anxiety disorder in a nationally representative U.S. survey.; (nosology_heterogeneity) 36.1% of childhood cases persisted into adulthood, while 77.5% of adult cases had first onset in adulthood.; (evidence_quality_replication) The lay-administered assessment had no independent clinical validation.
  quotes: "the majority classified as adult cases (77.5%) had first onset in adulthood" (Adult onset) | "No independent clinical validation was obtained of the assessment." (Measurement limitation)
[P-8A6C7C4F69] Derrick M. Silove, Shakeh Momartin et al. (2010). "Adult separation anxiety disorder among war‐affected Bosnian refugees: Comorbidity with PTSD and associations with dimensions of t" — Journal of Traumatic Stress | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=126 | bps=(0.05/0.35/0.60) | val=supportive
  findings: (nosology_heterogeneity) Among 126 Bosnian refugees, the adult disorder was associated with PTSD but not with complicated grief or depression.; (biopsychosocial_balance) Its link with traumatic loss was weak and nonspecific.
  quotes: "the adult disorder was associated with PTSD but not with complicated grief or depression" (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-2528363FFD] Alvin Kuowei Tay, Susan J. Rees et al. (2016). "Associations of adult separation anxiety disorder with conflict-related trauma, ongoing adversity, and the psychosocial disruption" — American Journal of Orthopsychiatry | disc=Discipline.ANTHROPOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=230 | bps=(0.05/0.30/0.65) | val=supportive
  findings: (cross_cultural_demographic) Among 230 refugees, latent class analysis found a PTSD class (23%), a combined posttraumatic and separation anxiety class (22%) and a low-symptom class (55%).; (biopsychosocial_balance) The combined class was linked to the widest psychosocial disruption.
  quotes: "The combined class was linked to the widest psychosocial disruption." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-5E85DC8A19] Derrick M. Silove, Vijaya L Manicavasagar et al. (2016). "Can separation anxiety disorder escape its attachment to childhood?" — World Psychiatry | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.20/0.60/0.20) | val=mixed_critical
  findings: (controversy_fault_lines) The paper sets out arguments for and against lifting the childhood-onset restriction in DSM-5.; (historical_trajectory) The authors trace the restriction to developmental, psychoanalytic and attachment theories that treat separation anxiety as a childhood response.
  quotes: "The authors trace the restriction to developmental, psychoanalytic and attachment theories that treat separation anxiety as a childhood response." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-BC865C2B2F] Ali-Naqvi O, Alburak TA et al. (2023). "Exploring the Impact of Family Separation on Refugee Mental Health: A Systematic Review and Meta-narrative Analysis" — The Psychiatric quarterly | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=8737 | bps=(0.05/0.25/0.70) | val=not_addressed
  findings: (biopsychosocial_balance) In a review covering approximately 8,737 refugees aged 15 and older, family separation was correlated with symptoms of PTSD, depression, anxiety, adult separati; (evidence_quality_replication) Included studies reported high variance in disorder prevalence when models were adjusted for family separation.
  quotes: "Studies reported a high variance in the prevalence of mental health disorders when models were adjusted for family separation." (Variation across refugee studies)
[P-B73B21DB7F] Haque UM, Kabir E et al. (2023). "Early detection of paediatric and adolescent obsessive-compulsive, separation anxiety and attention deficit hyperactivity disorder" — Health information science and systems | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.33/0.34/0.33) | val=not_addressed
  findings: (evidence_quality_replication) In a national Australian child survey, a Gaussian Naïve Bayes model detected separation anxiety disorder with 79% accuracy, 62% precision and 91% specificity, o
  quotes: "in detecting SAD with 79% accuracy, 62% precision, 91% specificity" (Classifier performance)
[P-A3788C4762] Vladan Starčević (2013). "Looking for balance between promoting adult separation anxiety disorder and overlooking it" — Australian & New Zealand Journal of Psychiatry | disc=Discipline.CRITICAL_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=heterodox_minority | design=review_or_commentary | n=None | bps=(0.30/0.50/0.20) | val=skeptical
  findings: (controversy_fault_lines) The author argues that a pathological form of separation anxiety does not by itself imply a distinct disorder.; (nosology_heterogeneity) Symptom overlap with panic disorder and agoraphobia may account for some of the high co-occurrence.
  theories: Adult separation anxiety as a non-distinct condition [heterodox_minority]: Pathological separation anxiety in adults exists but need not be a separate disorder.
  quotes: "Argues that a pathological form of separation anxiety does not by itself imply a distinct disorder." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-804DDB2584] Paul Terence Dignam (2013). "Separation anxiety disorder: Lumping or splitting?" — Australian & New Zealand Journal of Psychiatry | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.34/0.33/0.33) | val=mixed_critical
  findings: (controversy_fault_lines) The commentary responds to an exchange on whether separation anxiety should be a discrete disorder and compares it with other contested DSM-5 categories. Only a
  quotes: "compares it with other contested DSM-5 categories" (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-E3D5FE2E96] Kiymis I, Dogan AA (2025). "Factors Affecting Separation Anxiety Disorder in Adolescent Earthquake Survivors: The Case of Kahramanmaraş Earthquakes (2023)" — Disaster medicine and public health preparedness | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=605 | bps=(0.05/0.50/0.45) | val=not_addressed
  findings: (nosology_heterogeneity) Among 605 adolescent earthquake survivors, PTSD and generalized anxiety had significant positive effects on separation anxiety in a structural equation model.; (nosology_heterogeneity) Social phobia (β = -0.006) and depression (β = -0.117) did not have significant effects.; (evidence_quality_replication) The data came from a survey, so directional effects in the model are assumptions, not shown causes.
  quotes: "PTSD and GAD had significant and positive effects on SAD in those adolescent earthquake survivors" (Modelled associations after disaster)
[P-1A5160E6F9] Manicavasagar, V. (1997). "Separation anxiety in adulthood: A phenomenological investigation" — Comprehensive Psychiatry | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=44 | bps=(0.20/0.65/0.15) | val=supportive
  findings: (validity_state_of_research) Of forty-four interviewed volunteers, 36 met criteria for a putative adult diagnosis, and one third reported first onset in adulthood.; (nosology_heterogeneity) Only six (17%) had dependent personality disorder, which bears on the view that the adult condition is merely dependency.
  quotes: "One third reported first onset in adulthood, and only six (17%) had dependent personality disorder." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-ACAC2312CD] Rashid, Aliha (2026). "Hidden in Plain Sight: A Qualitative Exploration of Adult Separation Anxiety Disorder among Individuals with Depression in Pakista" — The Critical Review of Social Sciences Studies | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=8 | bps=(0.05/0.50/0.45) | val=supportive
  findings: (lived_experience_epistemic) Interviews with eight adults with depression who were screened for adult separation anxiety yielded themes including fear of abandonment, stressful life events 
  quotes: "Themes include fear of abandonment, stressful life events and personality transformation." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-0CE0D82D69] Chamorro Coneo, Ana María (2026). "Exploring childhood separation anxiety in resource-limited contexts: a mixed-methods study with children and caregivers" — Child and Adolescent Psychiatry and Mental Health | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=214 | bps=(0.05/0.40/0.55) | val=not_addressed
  findings: (cross_cultural_demographic) Among 202 children aged 8-12, girls scored higher than boys at ages 10 and 12.; (lived_experience_epistemic) Twelve interviewed caregivers described anger, withdrawal and heavy practical demands.
  quotes: "Girls scored higher than boys at ages 10 and 12, and caregivers described anger, withdrawal and heavy practical demands." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-4F36E31F64] Nguyen, Sarah-Anne (2018). "A Cross-Cultural Comparison of Parental Perceptions of Childhood Separation Anxiety Disorder Symptoms and Likelihood to Seek Help" — Journal of Cross-Cultural Psychology | disc=Discipline.ANTHROPOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=108 | bps=(0.05/0.30/0.65) | val=not_addressed
  findings: (cross_cultural_demographic) Among 108 Caucasian and Asian parents, ratings of pathology were similar, but Caucasian parents reported being more likely to seek help.; (cross_cultural_demographic) Acculturation was not a significant predictor.
  quotes: "Caucasian parents reported being more likely to seek help, and acculturation was not a significant predictor." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-5B3CD0C49C] Diamond, Diana (2024). "Separation Anxiety: The Core of Attachment and Separation-Individuation" — The Psychoanalytic Study of the Child | disc=Discipline.HISTORY_OF_PSYCHIATRY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=historical | n=None | bps=(0.10/0.80/0.10) | val=supportive
  findings: (historical_trajectory) The paper compares separation anxiety in Bowlby's attachment theory and Mahler's separation-individuation theory.; (validity_state_of_research) It reviews work treating separation anxiety as a transdiagnostic risk factor that contributed to the DSM-5 diagnosis.
  quotes: "Compares separation anxiety in Bowlby's attachment theory and Mahler's separation-individuation theory." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-A25FC43998] Santucci LC, Ehrenreich JT et al. (2009). "Development and Preliminary Evaluation of a 1-Week Summer Treatment Program for Separation Anxiety Disorder" — Cognitive and behavioral practice | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=mainstream_consensus | design=review_or_commentary | n=5 | bps=(0.05/0.80/0.15) | val=supportive
  findings: (treatment_landscape) In a case series of 5 girls aged 8 to 11 given a 1-week group CBT program, severity fell after treatment and none met criteria for the disorder 2 months later.; (evidence_quality_replication) One participant improved before treatment began, families were of high income and education, and there was no randomized control group.
  quotes: "2 months following treatment, none of the participants met diagnostic criteria for the disorder" (Case-series outcome)
[P-766E163860] Stade EC, DeRubeis RJ et al. (2023). "A transdiagnostic, dimensional classification of anxiety shows improved parsimony and predictive noninferiority to DSM" — Journal of psychopathology and clinical science | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=268 | bps=(0.20/0.70/0.10) | val=skeptical
  findings: (validity_state_of_research) A model of intensity, avoidance, pervasiveness and onset was noninferior to DSM-5 diagnoses in predicting impairment, vulnerabilities, depression and suicidal i; (nosology_heterogeneity) The authors argue that dividing anxiety into 11 disorders does not align with evidence that it is transdiagnostic and dimensional. Separation anxiety disorder w
  theories: Content-agnostic dimensional model of anxiety [active_debate]: Anxiety is described by its intensity, avoidance, pervasiveness and onset, not by separate diagnoses.
  quotes: "Our transdiagnostic dimensional model offers meaningful gains in parsimony over DSM, with no loss of predictive power." (Dimensional alternative to separate anxiety diagnoses)
[P-60BBC87CBA] Dhote VS, Dharmadhikari PM et al. (2021). "Separation Anxiety-An Unseen Cause for Development of Abnormal Oral and Paraoral Habits and Malocclusion: A Review of Literature a" — International journal of clinical pediatric dentistry | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=heterodox_minority | design=review_or_commentary | n=None | bps=(0.20/0.60/0.20) | val=not_addressed
  findings: (biopsychosocial_balance) The authors attribute abnormal oral habits and malocclusion to separation anxiety, on the basis of a literature review and two cases.; (evidence_quality_replication) Two cases cannot establish that separation anxiety caused the habits.
  theories: Separation anxiety as a cause of malocclusion [heterodox_minority]: Persisting separation anxiety is said to drive oral habits that then disturb the bite.
  quotes: "It thus becomes an unseen cause of psychological problem and development of abnormal oral habits occlusal dysfunctions and further psychological problems." (Causal claim about oral habits)
[P-3A4F1DB72D] Bögels SM, Zigterman D (2000). "Dysfunctional cognitions in children with social phobia, separation anxiety disorder, and generalized anxiety disorder" — Journal of abnormal child psychology | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.05/0.90/0.05) | val=not_addressed
  findings: (biopsychosocial_balance) Children with social phobia, separation anxiety disorder or generalized anxiety disorder reported more negative cognitions about ambiguous stories and lower est; (evidence_quality_replication) Overestimation of danger appeared on closed responses but not on free responses.
  quotes: "anxious children did not overestimate danger on the free responses, but they did judge the situations as more dangerous on the closed responses" (Response-format dependence)
[P-D364E784D9] Tina In‐Albon, Joe Kossowsky et al. (2009). "Vigilance and Avoidance of Threat in the Eye Movements of Children with Separation Anxiety Disorder" — Research on Child and Adolescent Psychopathology | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.20/0.75/0.05) | val=supportive
  findings: (biopsychosocial_balance) Children with the disorder looked more than controls at separation pictures after 1 second and less after 3 seconds, which the authors read as a vigilance-avoid
  quotes: "The authors read this as support for a vigilance-avoidance pattern." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-F56343F97B] Manicavasagar V, Silove D et al. (2003). "A self-report questionnaire for measuring separation anxiety in adulthood" — Comprehensive psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=None | bps=(0.10/0.80/0.10) | val=supportive
  findings: (evidence_quality_replication) The adult questionnaire ASA-27 showed high internal consistency (alpha =.95), test-retest reliability (r =.86) and agreement with a semistructured interview (AU; (validity_state_of_research) The authors conclude that separation anxiety may be readily measured in adults.
  quotes: "Results of this study support previous research suggesting that a construct of SA may be readily measured in adults." (Measurability in adults)
[P-635D2E37BC] Kossowsky J, Pfaltz MC et al. (2013). "The separation anxiety hypothesis of panic disorder revisited: a meta-analysis" — The American journal of psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=14855 | bps=(0.35/0.45/0.20) | val=supportive
  findings: (nosology_heterogeneity) Across 20 studies, childhood separation anxiety disorder was associated with later panic disorder (odds ratio=3.45; 95% CI=2.37-5.03).; (nosology_heterogeneity) Five studies linked it to any later anxiety disorder (odds ratio=2.19; 95% CI=1.40-3.42).; (evidence_quality_replication) After adjustment for publication bias, no increased risk of later depression was shown (odds ratio=1.06; 95% CI=0.78-1.45), nor of substance use disorders (odds
  quotes: "A childhood diagnosis of separation anxiety disorder significantly increases the risk of panic disorder and any anxiety disorder." (Developmental risk conclusion) | "After adjusting for publication bias, the results of 14 studies indicated that childhood separation anxiety disorder does not increase the risk of future depres" (No shown link to later depression)
[P-9DD3BDE87F] Mervis CB, Dida J et al. (2012). "Duplication of GTF2I results in separation anxiety in mice and humans" — American journal of human genetics | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.95/0.03/0.02) | val=not_addressed
  findings: (biopsychosocial_balance) 30% of 4- to 12-year-olds with 7q11.23 duplication met criteria for a separation-anxiety disorder, against fewer than 5% of children with Williams syndrome or i; (biopsychosocial_balance) Mouse pups with extra Gtf2i copies showed increased separation-induced vocalization, pointing to this gene.
  quotes: "This study links the copy number of a single gene from 7q11.23 to separation anxiety in both mice and humans" (Single-gene dosage claim)
[P-D64A0A1CC2] Nikole J. Cronk, Wendy S. Slutske et al. (2004). "Risk for Separation Anxiety Disorder Among Girls: Paternal Absence, Socioeconomic Disadvantage, and Genetic Vulnerability" — Journal of Abnormal Psychology | disc=Discipline.GENETICS (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=3774 | bps=(0.50/0.10/0.40) | val=supportive
  findings: (biopsychosocial_balance) In 1,887 female twin pairs, all 4 symptom categories of mother-reported separation anxiety disorder were significantly heritable, while shared environment contr; (biopsychosocial_balance) Paternal absence had an important influence on vulnerability; the effect of socioeconomic disadvantage was less robust.; (cross_cultural_demographic) Evidence for race differences in etiology was not found.
  quotes: "Paternal absence was found to have an important influence in vulnerability for SAD, whereas the effect of socioeconomic disadvantage was less robust." (Measured family environment)
[P-25C26B6D21] Redlich R, Grotegerd D et al. (2015). "Are you gonna leave me? Separation anxiety is associated with increased amygdala responsiveness and volume" — Social cognitive and affective neuroscience | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=neuroimaging | n=320 | bps=(0.85/0.10/0.05) | val=not_addressed
  findings: (biopsychosocial_balance) In healthy adults (N = 320), separation anxiety scores were positively associated with amygdala reactivity to emotional faces and with amygdala grey matter volu; (evidence_quality_replication) Participants were healthy and the measure was a relationship questionnaire, so the finding does not directly describe the diagnosed disorder.
  quotes: "The main results were positive associations of separation anxiety scores with amygdala reactivity to emotional faces as well as increased amygdala grey matter v" (Amygdala correlates)
[P-B34390FC54] Roberson-Nay R, Eaves LJ et al. (2012). "Childhood separation anxiety disorder and adult onset panic attacks share a common genetic diathesis" — Depression and anxiety | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=2874 | bps=(0.75/0.05/0.20) | val=supportive
  findings: (biopsychosocial_balance) In 1,437 twin pairs, covariation between childhood separation anxiety disorder and adult onset panic attacks was accounted for by genetic and unique environment; (nosology_heterogeneity) The genetic factor for childhood overanxious disorder did not contribute significantly to adult panic attacks, which the authors read as a specific genetic link
  quotes: "childhood SAD and AOPA share a common genetic diathesis that is not observed for childhood OAD" (Specific genetic link claim)
[P-09AB84B247] Franklin R. Schneier, Danielle M. Moskow et al. (2017). "A randomized controlled pilot trial of vilazodone for adult separation anxiety disorder" — Depression and Anxiety | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=rct | n=24 | bps=(0.80/0.15/0.05) | val=supportive
  findings: (treatment_landscape) In a 12-week pilot trial of vilazodone (n = 13) versus placebo (n = 11), response rates did not differ significantly at week 12, though some continuous measures; (evidence_quality_replication) This was a small pilot trial (n = 13 and n = 11), so the non-significant response result is not evidence of no effect.
  quotes: "Response rates did not differ significantly at week 12, though some continuous measures favoured vilazodone." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-03C70D4CB9] Lebowitz ER, Silverman WK et al. (2017). "Oxytocin response to youth-mother interactions in clinically anxious youth is associated with separation anxiety and dyadic behavi" — Depression and anxiety | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=41 | bps=(0.65/0.30/0.05) | val=not_addressed
  findings: (biopsychosocial_balance) In 41 youth with primary anxiety disorders, salivary oxytocin response to a mother-youth interaction was positively associated with the presence of separation a; (biopsychosocial_balance) Affective touch, maternal sensitivity and intrusiveness, and youth engagement contributed to predicting oxytocin response.
  quotes: "OT response was positively associated with the presence of separation anxiety disorder (SAD) and with child ratings of separation anxiety." (Oxytocin response association)
[P-301BF3FBAA] Schiele MA, Bandelow B et al. (2020). "A neurobiological framework of separation anxiety and related phenotypes" — European neuropsychopharmacology : the journal of the Europe | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.85/0.12/0.03) | val=supportive
  findings: (biopsychosocial_balance) The narrative review reports that the disorder aggregates in families with a heritability of ~43%, and lists candidate gene variants associated with it.; (nosology_heterogeneity) Carbon dioxide hypersensitivity appears to be shared by separation anxiety disorder, panic disorder and anxiety sensitivity.; (historical_trajectory) DSM-5 newly classified separation anxiety disorder in the anxiety chapter, renewing research into its etiology.
  quotes: "Hypersensitivity to carbon dioxide appears to be an endophenotype shared by SAD, panic disorder and anxiety sensitivity." (Shared endophenotype with panic)
[P-BB44F25B75] Pini S, Abelli M et al. (2021). "Separation Anxiety and Measures of Suicide Risk Among Patients With Mood and Anxiety Disorders" — The Journal of clinical psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=509 | bps=(0.25/0.60/0.15) | val=supportive
  findings: (nosology_heterogeneity) Among 509 outpatients with mood or anxiety disorders, adult separation anxiety disorder was more frequent in those with suicidal thoughts (53.6%) than in those ; (evidence_quality_replication) Suicidal thoughts were classified from one depression-scale item, and only 97 patients scored 1 or more.
  quotes: "Adult separation anxiety disorder was more frequent among individuals who had suicidal thoughts (53.6%) than those who did not (39.6%) (P = .01)." (Association with suicidal thoughts)
[P-F98F3A494A] Chan N, Fenning RM et al. (2023). "Prevalence and Phenomenology of Anxiety in Preschool-Aged Children with Autism Spectrum Disorder" — Research on child and adolescent psychopathology | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=132 | bps=(0.40/0.45/0.15) | val=not_addressed
  findings: (nosology_heterogeneity) Over 70% of preschoolers with ASD (n = 77) met DSM-5 criteria for an anxiety disorder, with specific phobia and separation anxiety disorder the most prevalent.; (evidence_quality_replication) Parent questionnaires and a semi-structured interview agreed poorly in detecting clinically elevated anxiety in children with ASD.
  quotes: "Over 70% of our sample with ASD met DSM-5 criteria for an anxiety disorder, with Specific Phobia and Separation Anxiety Disorder being the most prevalent." (Anxiety disorders in preschoolers with ASD)
[P-32C2E8125C] Dowsett E, Delfabbro P et al. (2020). "Adult separation anxiety disorder: The human-animal bond" — Journal of affective disorders | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=313 | bps=(0.05/0.60/0.35) | val=supportive
  findings: (nosology_heterogeneity) In 313 adults, separation anxiety from humans correlated positively with separation anxiety from companion animals; human separation anxiety and attachment meas; (biopsychosocial_balance) Greater separation anxiety from animals went with less social support. The correlational design does not support causal claims.
  quotes: "The correlational design does not allow the investigation of causal associations." (Design limit) | "Participants with greater separation anxiety from animals also reported less social support and greater attachment anxiety involving humans." (Social support and attachment)
[P-3157BCE313] Bassi G, Mancinelli E et al. (2021). "Separation anxiety in a community sample of Italian emerging adults and its relationship with dimensions of borderline personality" — Research in psychotherapy (Milano) | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=260 | bps=(0.05/0.88/0.07) | val=not_addressed
  findings: (nosology_heterogeneity) In 260 Italian college students, adult separation anxiety scores correlated positively with a borderline personality scale, and the link ran through trait anxie
  quotes: "ASA-27 was significantly and positively correlated with the PAI borderline scale." (Correlation with borderline features)
[P-59C001346B] Bassi G, Mancinelli E et al. (2022). "Attachment Style and Its Relationships with Early Memories of Separation Anxiety and Adult Separation Anxiety Symptoms among Emerg" — International journal of environmental research and public h | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=394 | bps=(0.05/0.85/0.10) | val=not_addressed
  findings: (biopsychosocial_balance) In 394 Italian emerging adults, adult separation anxiety and memories of early separation anxiety were associated with anxious, not avoidant, romantic attachmen; (evidence_quality_replication) The link from childhood separation anxiety was indirect, via adult symptoms, and rests on self-report and retrospective memory.
  quotes: "both adult separation anxiety and the memories of early separation anxiety were positively and significantly associated with anxious attachment and not with avo" (Attachment style pattern)
[P-25D1BFB0D5] Finsaas MC, Klein DN (2023). "Is adult separation anxiety associated with offspring risk for internalizing psychiatric problems?" — Psychological medicine | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=515 | bps=(0.35/0.40/0.25) | val=supportive
  findings: (biopsychosocial_balance) In a community sample of 515 children and their parents, both parents' adult separation anxiety was related to children's separation anxiety, depression and oth; (nosology_heterogeneity) The authors call it an important but non-specific risk factor, with pathways that may be genetic or environmental and may include child-to-parent effects.
  quotes: "Results indicate that parental separation anxiety is an important, but non-specific, risk factor for children's psychopathology." (Non-specific familial risk)
[P-8C29FD02AE] Seuling PD, Gottschalk MG et al. (2025). "The Adult Separation Anxiety Questionnaire (ASA-27): reliability of the German translation, factor structure, and concurrent valid" — Der Nervenarzt | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=1520 | bps=(0.15/0.75/0.10) | val=supportive
  findings: (evidence_quality_replication) In 1520 healthy participants, the German ASA-27 had robust internal consistency (Cronbach's α = 0.87) and correlated with established anxiety measures.; (cross_cultural_demographic) Younger age and female sex were positively correlated with scores.; (evidence_quality_replication) The scale was tested in healthy participants, so its performance in diagnosed patients is not shown here.
  quotes: "Despite its high lifetime prevalence, adult SEPAD often remains undetected due to a lack of diagnostic tools in multiple languages." (Under-detection in adults)
[P-0E71213D1F] Colak M, Sireli O et al. (2023). "Adult Separation Anxiety and Childhood Traumas: The Mediating Role of Cognitive Distortions" — Journal of child & adolescent trauma | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=366 | bps=(0.05/0.70/0.25) | val=not_addressed
  findings: (biopsychosocial_balance) In 366 university students, adult separation anxiety was related to childhood sexual abuse but not to physical or emotional abuse or neglect.; (biopsychosocial_balance) Helplessness and preoccupation with danger fully mediated the association in the authors' model, which rests on online self-report.
  quotes: "cognitive distortions play a mediating role between both variables" (Cognitive mediation claim)
[P-F9B67FA5AC] Derrick M. Silove, Vijaya L Manicavasagar (2013). "Let’s not abandon separation anxiety disorder in adulthood" — Australian & New Zealand Journal of Psychiatry | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.35/0.45/0.20) | val=supportive
  findings: (validity_state_of_research) The authors reply that comorbidity is similar to that of several other anxiety disorders, so it does not count specially against the diagnosis.; (nosology_heterogeneity) They argue that removing the age restriction simplifies the nosology.
  quotes: "removing the age restriction simplifies the nosology" (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-40CA36C33B] Gül Ö, Akkuş M et al. (2025). "Depression, anxiety, and stress in polycystic ovary syndrome: understanding the impact of adult separation anxiety and uncertainty" — BMC women's health | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=114 | bps=(0.35/0.50/0.15) | val=not_addressed
  findings: (nosology_heterogeneity) Of 114 women with polycystic ovary syndrome, 28.9% scored above the ASA-27 cut-off of 25; scores correlated with stress, anxiety, depression and intolerance of ; (evidence_quality_replication) The cross-sectional design described no comparison group without the syndrome, so excess risk is not shown.
  quotes: "28.9% of women with PCOS exhibited separation anxiety symptoms above the cut-off score of 25" (Questionnaire-level symptoms in PCOS)
[P-2B4A899925] Üstün NSG, Gümüş ŞN et al. (2023). "Oxytocin Levels in Children with Separation Anxiety and Their Mothers before and after Treatment" — Clinical psychopharmacology and neuroscience : the official  | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=60 | bps=(0.80/0.15/0.05) | val=not_addressed
  findings: (biopsychosocial_balance) Mothers of 30 children with the disorder had lower plasma oxytocin than control mothers, rising three months after the children's treatment.; (biopsychosocial_balance) The children's own oxytocin levels did not differ from controls and fell after treatment.
  quotes: "No difference was found between the plasma oxytocin levels of children with SAD and the control group, and these children's levels decreased significantly after" (Child oxytocin result)
[P-FC284B8B44] Behmanesh, Behnood, Abolmaali Alhosseini, Khadijeh et al. (2023). "Explaining separation anxiety: A qualitative study" — Journal of Research in Psychopathology | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=10 | bps=(0.05/0.45/0.50) | val=not_addressed
  findings: (biopsychosocial_balance) Interviews with 10 mothers produced a central category of early sensitivity to interactions and environment.; (treatment_landscape) The authors recommend parent education and more involvement of fathers.
  quotes: "Interviews with 10 mothers in Tehran produced a central category of early sensitivity to interactions and environment." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-DF2298C256] Scaini, Simona (2012). "Genetic and environmental contributions to separation anxiety: a meta-analytic approach to twin data" — Depression and Anxiety | disc=Discipline.GENETICS (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=meta_analysis | n=31859 | bps=(0.60/0.15/0.25) | val=not_addressed
  findings: (biopsychosocial_balance) Pooling 18 cohorts and 31,859 subjects, genetic factors explained 43% and shared environment 17% of individual differences in separation anxiety.; (cross_cultural_demographic) Heritability was higher in females (.52) than males (.26).
  quotes: "Heritability was higher in females (.52) than males (.26)." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-97EC6A288C] Battaglia, Marco (2015). "Separation anxiety: at the neurobiological crossroads of adaptation and illness" — Dialogues in Clinical Neuroscience | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.70/0.20/0.10) | val=supportive
  findings: (validity_state_of_research) The review treats the disorder as an exaggerated form of an evolved adaptive response.; (interdisciplinary_interfaces) It combines epidemiological, genetic and animal evidence to explain links between early separation anxiety and later health problems.
  quotes: "Treats the disorder as an exaggerated form of an evolved adaptive response." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
