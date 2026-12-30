# WORKBENCH TASK — STAGE 2: EXECUTIVE HUB SYNTHESIS (`seasonal_affective_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Ground every number and claim strictly in the Analytics & Verified Paper Catalog below.
- **Exact Output Path (write ONLY this file):** `outputs/seasonal_affective_disorder/02_hub_draft.json`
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
Name: Major Depressive Disorder with Seasonal Pattern | Status: core_dsm_icd | Cluster: mood
DSM-5-TR: F33.x (Seasonal specifier) | ICD-11: 6A71 (Seasonal specifier) | HiTOP: Internalizing (Distress)
Prevalence: ~0.5–3% (latitude-dependent) (Rank #30; source: Melrose / Traffanstedt et al. critiques)
Summary: Recurrent seasonal onset and remission of depressive episodes; ongoing debate over whether epidemiological prevalence was historically inflated by recall bias.

=== AGENT 5 COMPUTED ANALYTICS (EXACT — DO NOT CONTRADICT) ===
{"corpus_stats": {"total_papers": 291, "extracted_papers": 44, "extracted_full_text_count": 3, "full_text_count": 19, "abstract_only_count": 269, "metadata_only_count": 3, "full_text_pct": 6.5, "total_citations": 22720, "median_citations": 42, "median_sample_size": 286, "empirical_with_sample_n": 22, "year_min": 1984, "year_max": 2026, "unclassified_reference_edges": 688, "bps_framing_divergence": 50.2, "extracted_evidence_pyramid": {"systematic_review": 5, "qualitative": 3, "genetics_gwas": 3, "historical": 1, "epidemiological_cohort": 12, "meta_analysis": 8, "rct": 3, "review_or_commentary": 6, "philosophical_conceptual": 3}}, "approach_counts_surveyed": {"biological": 206, "psychological": 35, "social": 42, "philosophical": 8}, "discipline_counts_surveyed": {"psychiatry": 120, "neuroscience": 35, "genetics": 8, "psychopharmacology": 43, "clinical_psychology": 29, "cognitive_psychology": 5, "developmental_psychology": 1, "epidemiology": 35, "public_health": 4, "sociology": 0, "anthropology": 2, "history_of_psychiatry": 1, "philosophy_of_psychiatry": 3, "phenomenology": 2, "bioethics_law": 1, "critical_psychiatry": 1, "lived_experience": 1}, "cross_discipline_cohesion_score": 66.2, "cross_discipline_resolved_links": 328, "approach_cohesion_score": 41.8, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.676, "neuroscience": 0.585, "genetics": 0.292, "psychopharmacology": 0.375, "clinical_psychology": 0.1, "cognitive_psychology": 0.033, "epidemiology": 0.333, "public_health": 0.071}, "strongest_citation_bridges": [{"source_discipline": "clinical_psychology", "target_discipline": "psychiatry", "citation_share": 0.66, "count": 33}, {"source_discipline": "cognitive_psychology", "target_discipline": "psychiatry", "citation_share": 0.55, "count": 33}, {"source_discipline": "genetics", "target_discipline": "psychiatry", "citation_share": 0.312, "count": 15}, {"source_discipline": "neuroscience", "target_discipline": "psychiatry", "citation_share": 0.341, "count": 14}, {"source_discipline": "psychopharmacology", "target_discipline": "psychiatry", "citation_share": 0.25, "count": 8}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 291 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"social": 10, "philosophical": 6, "biological": 19, "psychological": 9}, "bps_n_by_discipline": {"epidemiology": 4, "lived_experience": 1, "genetics": 5, "history_of_psychiatry": 1, "developmental_psychology": 1, "phenomenology": 1, "cognitive_psychology": 3, "anthropology": 2, "critical_psychiatry": 1, "neuroscience": 6, "public_health": 3, "clinical_psychology": 5, "psychiatry": 4, "psychopharmacology": 4, "bioethics_law": 1, "philosophy_of_psychiatry": 2}, "bps_n_by_era": {"2015–Present": 31, "2000–2014": 11, "Pre-2000": 2}, "bps_overall": {"bio": 0.583, "psycho": 0.214, "social": 0.203}, "bps_by_approach": {"biological": {"bio": 0.782, "psycho": 0.125, "social": 0.093}, "psychological": {"bio": 0.483, "psycho": 0.378, "social": 0.139}, "social": {"bio": 0.48, "psycho": 0.165, "social": 0.355}, "philosophical": {"bio": 0.273, "psycho": 0.33, "social": 0.397}}, "bps_by_discipline": {"epidemiology": {"bio": 0.575, "psycho": 0.163, "social": 0.262}, "lived_experience": {"bio": 0.25, "psycho": 0.3, "social": 0.45}, "genetics": {"bio": 0.82, "psycho": 0.08, "social": 0.1}, "history_of_psychiatry": {"bio": 0.4, "psycho": 0.2, "social": 0.4}, "developmental_psychology": {"bio": 0.5, "psycho": 0.25, "social": 0.25}, "phenomenology": {"bio": 0.34, "psycho": 0.33, "social": 0.33}, "cognitive_psychology": {"bio": 0.283, "psycho": 0.617, "social": 0.1}, "anthropology": {"bio": 0.25, "psycho": 0.175, "social": 0.575}, "critical_psychiatry": {"bio": 0.15, "psycho": 0.35, "social": 0.5}, "neuroscience": {"bio": 0.858, "psycho": 0.063, "social": 0.079}, "public_health": {"bio": 0.533, "psycho": 0.15, "social": 0.317}, "clinical_psychology": {"bio": 0.6, "psycho": 0.26, "social": 0.14}, "psychiatry": {"bio": 0.65, "psycho": 0.25, "social": 0.1}, "psychopharmacology": {"bio": 0.75, "psycho": 0.15, "social": 0.1}, "bioethics_law": {"bio": 0.3, "psycho": 0.25, "social": 0.45}, "philosophy_of_psychiatry": {"bio": 0.3, "psycho": 0.375, "social": 0.325}}, "bps_by_era": {"Pre-2000": {"bio": 0.35, "psycho": 0.25, "social": 0.4}, "2000–2014": {"bio": 0.559, "psycho": 0.218, "social": 0.223}, "2015–Present": {"bio": 0.606, "psycho": 0.21, "social": 0.184}}, "evidence_pyramid": {"review_or_commentary": 178, "meta_analysis": 12, "rct": 29, "epidemiological_cohort": 31, "neuroimaging": 2, "genetics_gwas": 3, "systematic_review": 14, "historical": 5, "qualitative": 12, "philosophical_conceptual": 5}, "weird_analysis": {"weird_pct": 90.1, "non_weird_pct": 9.9, "unknown_geo_count": 38, "known_geo_count": 253, "by_region": {"North America": 126, "Western & Northern Europe": 82, "East & Southeast Asia": 19, "Southern & Eastern Europe": 15, "Oceania": 6, "Middle East & North Africa": 3, "South Asia": 1, "Other / Multi-region": 1}, "top_countries": [{"country": "US", "count": 104}, {"country": "CA", "count": 22}, {"country": "AT", "count": 15}, {"country": "FR", "count": 10}, {"country": "SE", "count": 10}, {"country": "IT", "count": 10}, {"country": "NL", "count": 9}, {"country": "CN", "count": 8}, {"country": "GB", "count": 8}, {"country": "CH", "count": 7}]}, "epistemic_distribution": {"active_debate": 31, "heterodox_minority": 3, "historical": 1, "mainstream_consensus": 9}, "validity_index": 72.4, "controversy_index": 86.5, "literature_comorbidity_updates": [{"target_id": "alcohol_use_disorder", "target_name": "Alcohol Use Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-8D2BFFD47A"], "description": "Reported as associated with higher SAD prevalence; no estimate in the text provided."}, {"target_id": "bipolar_ii_disorder", "target_name": "Bipolar II Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-23E3CC16C0"], "description": "Title and abstract report the highest seasonality in this group; no percentage appears in the text provided."}]}

=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===
[P-FAC4C0E8DD] Scarantino, Andrea (2018). "Emotion (Stanford Encyclopedia of Philosophy)" — Stanford Encyclopedia of Philosophy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=full_text
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.30/0.40/0.30) | val=not_addressed
  findings: (nosology_heterogeneity) The entry reports that heterogeneity among emotions has led some to conclude that folk emotion categories do not designate natural kinds, while others disagree.
  quotes: "The concept of a natural kind is itself contentious" (General point on natural kinds (not about SAD))
[P-9ACA0F51E7] Radden, Jennifer (2019). "Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)" — Stanford Encyclopedia of Philosophy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=full_text
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.30/0.35/0.35) | val=not_addressed
  findings: (controversy_fault_lines) The entry describes the terminology of mental disorder as highly contentious and notes that some question whether such differences are disorders at all. The tex
  quotes: "Controversy attaches to these terms, as it does to particular" (Contested diagnostic language (general, not about SAD))
[P-FF498598C7] Simon Nygaard Øverland, Wojtek Woicik et al. (2019). "Seasonality and symptoms of depression: A systematic review of the literature" — Epidemiology and Psychiatric Sciences | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=systematic_review | n=None | bps=(0.50/0.20/0.30) | val=mixed_critical
  findings: (validity_state_of_research) Across 41 heterogeneous studies there was some support for seasonal variation in clinical depression.; (controversy_fault_lines) The results contest a general population shift towards lower mood at regular intervals.
  quotes: "The results contest a general population shift towards lower mood at regular intervals." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-FBF1CB6E32] Ayers JW, Althouse BM et al. (2013). "Seasonality in seeking mental health information on Google" — American journal of preventive medicine | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.30/0.30/0.40) | val=not_addressed
  findings: (interdisciplinary_interfaces) Google mental health queries from 2006 to 2010 peaked in winter and fell in summer, with a 14% (95% CI=11%, 16%) difference in the U.S. and 11% (95% CI=7%, 15%); (nosology_heterogeneity) Seasonal differences appeared across all query categories, from 7% for anxiety to 37% for eating disorder queries in the U.S., so the pattern was not specific t
  quotes: "These patterns also were evident for all specific subcategories of illness or problem." (Seasonality of searches across diagnoses)
[P-C977EFB837] Magnusson A, Partonen T (2005). "The diagnosis, symptomatology, and epidemiology of seasonal affective disorder" — CNS spectrums | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.60/0.15/0.25) | val=supportive
  findings: (historical_trajectory) Operational criteria for SAD have changed several times since first proposed in 1984; DSM-IV includes it as a specifier of bipolar or recurrent major depressive; (nosology_heterogeneity) Vegetative symptoms are the reverse of classic depression, with increased sleep and appetite, while cognitive and emotional symptoms are as in other depression.; (cross_cultural_demographic) SAD is reported as more common in women and in youth, and some studies found that certain ethnic groups at high northern latitudes may have adapted to long wint
  quotes: "The operational criteria for seasonal affective disorder (SAD) have undergone several changes since first proposed in 1984." (Shifting diagnostic criteria) | "Some studies have found that certain ethnic groups who live at high northern latitudes may have adapted to the long arctic winter." (Possible population adaptation)
[P-C28DA93508] Dumville JC, Miles JN et al. (2006). "Can vitamin D supplementation prevent winter-time blues? A randomised trial among older women" — The journal of nutrition, health & aging | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=rct | n=2117 | bps=(0.75/0.10/0.15) | val=not_addressed
  findings: (treatment_landscape) Among 1621 women aged 70 or more with scores at baseline and six months, 800 IU of vitamin D daily with calcium did not improve SF-12 mental component scores ve; (evidence_quality_replication) The outcome was general mental health, not diagnosed SAD, so the result bears on seasonal depression only indirectly.
  quotes: "Supplementing elderly women with 800 IU of vitamin D daily did not lead to an improvement in mental health scores." (Null vitamin D trial)
[P-CDB39E2835] Megan K. Traffanstedt, Sheila Mehta et al. (2016). "Major Depression With Seasonal Variation: Is It a Valid Construct?" — Clinical Psychological Science | disc=Discipline.CRITICAL_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=heterodox_minority | design=epidemiological_cohort | n=None | bps=(0.15/0.35/0.50) | val=skeptical
  findings: (validity_state_of_research) In a cross-sectional US survey, depression was unrelated to latitude, season or sunlight.; (controversy_fault_lines) The authors suggest seasonal depression may be rooted in folk psychology and that the modifier is not supported by objective data.
  theories: Seasonal depression as folk psychology [heterodox_minority]: The belief that depression worsens in winter may come from folk psychology and not from a real seasonal pattern.
  quotes: "In a cross-sectional US survey, depression was unrelated to latitude, season or sunlight." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th) | "The authors suggest seasonal depression may be rooted in folk psychology and that the modifier is not supported by objective data." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not
[P-8EAA7A97E2] Uttam K. Raheja, Sarah H. Stephens et al. (2012). "Seasonality of mood and behavior in the Old Order Amish" — Journal of Affective Disorders | disc=Discipline.ANTHROPOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=1306 | bps=(0.30/0.10/0.60) | val=mixed_critical
  findings: (cross_cultural_demographic) Among 1306 Old Order Amish adults, SPAQ-estimated prevalence was 0.84% (95% CI: 0.36-1.58) for SAD and 2.59% (95% CI: 1.69-3.73) for total SAD, lower than earli; (biopsychosocial_balance) Heritability of the global seasonality score was 0.14±0.06, which the authors read as suggesting dominant environmental effects.; (evidence_quality_replication) The authors list likely overestimation of SAD rates by the SPAQ, possible selection and recall bias, and limited generalizability as limitations.
  quotes: "Low heritability of SAD suggests dominant environmental effects." (Environmental emphasis) | "Limitations include likely overestimation of the rates of SAD by SPAQ, possible selection bias and recall bias, and limited generalizability of the study." (Measurement limits of the SPAQ)
[P-BA3D8829FC] Kim K, Kim J et al. (2025). "Global prevalence of seasonal affective disorder by latitude: A systematic review and meta-analysis" — Journal of affective disorders | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=32866 | bps=(0.60/0.10/0.30) | val=supportive
  findings: (cross_cultural_demographic) Across twenty-four studies with 32,866 participants, pooled SPAQ-based prevalence was 5.01% [4.15-5.86] for SAD, 9.37% [7.55-11.18] for subsyndromal SAD and 0.5; (biopsychosocial_balance) Meta-regression found a significant positive association between latitude and SAD prevalence.; (evidence_quality_replication) All eligible studies were cross-sectional and used the SPAQ questionnaire to identify SAD.
  quotes: "higher latitude is significantly associated with increased prevalence of SAD and SSAD" (Latitude association) | "Eligible studies were cross-sectional and used the Seasonal Pattern Assessment Questionnaire (SPAQ) to diagnose SAD." (Reliance on SPAQ case definition)
[P-23E3CC16C0] Yeom JW, Cho CH et al. (2021). "Bipolar II disorder has the highest prevalence of seasonal affective disorder in early-onset mood disorders: Results from a prospe" — Depression and anxiety | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=613 | bps=(0.60/0.20/0.20) | val=supportive
  findings: (nosology_heterogeneity) In early-onset mood disorder patients (n = 378) and controls (n = 235), patients had higher seasonality and SAD prevalence on the SPAQ, with bipolar II disorder
  quotes: "Early-onset mood disorders, especially bipolar II disorder, were associated with high seasonality." (Seasonality and bipolar II)
[P-79D0213C84] Lee EE, Amritwar A et al. (2020). "Daily and Seasonal Variation in Light Exposure among the Old Order Amish" — International journal of environmental research and public h | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=33 | bps=(0.55/0.05/0.40) | val=not_addressed
  findings: (cross_cultural_demographic) Light logging in an Old Order Amish sample found a roughly 10-fold higher amplitude of daily variation in light exposure than reported for the general populatio; (biopsychosocial_balance) The authors suggest this pattern may contribute to the lower SAD rates previously reported among the Old Order Amish; the study did not test this.
  quotes: "(darker nights and brighter days) throughout the year than reported for the general population" (Light exposure contrast)
[P-0B6ED23D7B] Shawn Bodden, H Lorimer et al. (2024). "In a positive light? experiencing Seasonal Affective Disorder (SAD) and the promise of biosolidarity" — Social & Cultural Geography | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=heterodox_minority | design=qualitative | n=None | bps=(0.25/0.30/0.45) | val=mixed_critical
  findings: (lived_experience_epistemic) The paper describes shared experience as arising from embodied depression in low light rather than from the diagnosis itself.; (nosology_heterogeneity) It treats the condition as idiopathic and idiographic, not as uniform across people.
  quotes: "Describes shared experience arising from embodied depression in low light rather than from diagnosis itself." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-493E033D81] Stuhlmiller CM (1998). "Understanding seasonal affective disorder and experiences in northern Norway" — Image--the journal of nursing scholarship | disc=Discipline.ANTHROPOLOGY (social) | depth=abstract_only
  tier=heterodox_minority | design=qualitative | n=28 | bps=(0.20/0.25/0.55) | val=mixed_critical
  findings: (cross_cultural_demographic) Interviews with 28 participants in northern Norway illustrate how cultural values, meanings and practices can contribute to experiences of seasonal change that ; (validity_state_of_research) The author states that findings on psychological changes and their causes remain inconsistent and controversial, while accepting evidence of physiologic alterat
  quotes: "Investigators concerned with the effects of seasonal change should be aware of and develop an appreciation of cultural perception and adaptation." (Cultural perception and adaptation)
[P-3BCAB2B336] Stanak M, Strohmaier C (2020). "Ethics analysis of light and vitamin D therapies for seasonal affective disorder" — International journal of technology assessment in health car | disc=Discipline.BIOETHICS_LAW (philosophical) | depth=abstract_only
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.30/0.25/0.45) | val=mixed_critical
  findings: (controversy_fault_lines) The ethics analysis raises the questionable nature of SAD as a disease, and sets stigma linked to underdiagnosis against concern over unnecessary medicalization; (treatment_landscape) It identifies ethical issues over benefit-harm ratios of light and vitamin D therapies and over social inequality.
  quotes: "the potential stigma related to the underdiagnosis of SAD, which is contrasted with the concern over unnecessary medicalization" (Underdiagnosis versus medicalization)
[P-72032CFE72] Bodden, Shawn, Lorimer, Hayden et al. (2025). "Feeling SAD: embodied geographies of seasonal affective disorder" — Routledge Handbook on spaces of mental health and wellbeing  | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=None | bps=(0.34/0.33/0.33) | val=not_addressed
  findings: (lived_experience_epistemic) Citation-level record only: the chapter concerns embodied geographies of SAD, but no abstract was available and no findings can be reported. BPS weights are neu
[P-C7422F1AC3] Overy, C., Tansey, E. M. (2014). "The Recent History of Seasonal Affective Disorder (SAD)" — Wellcome Witnesses to Contemporary Medicine, vol. 51, Queen  | disc=Discipline.HISTORY_OF_PSYCHIATRY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=historical | design=historical | n=None | bps=(0.40/0.20/0.40) | val=mixed_critical
  findings: (historical_trajectory) In a recorded discussion, clinicians, chronobiologists and patient-organisation representatives review causation, melatonin, prevalence and light treatment.; (controversy_fault_lines) The introduction presents the diagnosis as an opportunity to explore how a psychopathological entity is constructed.
  quotes: "The introduction presents the diagnosis as an opportunity to explore how a psychopathological entity is constructed." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-141C796132] Reeves GM, Rohan KJ et al. (2012). "Calibration of response and remission cut-points on the Beck Depression Inventory-Second Edition for monitoring seasonal affective" — Journal of affective disorders | disc=Discipline.PSYCHIATRY (biological) | depth=full_text
  tier=mainstream_consensus | design=rct | n=None | bps=(0.30/0.60/0.10) | val=supportive
  findings: (evidence_quality_replication) Using data from two published randomized trials, a BDI-II score of ≤9 was derived as the criterion for remission of SAD and a 50% decrease from baseline as the ; (cross_cultural_demographic) Participants were primarily female (94%) and Caucasian (80%), which limits demographic diversity.
  quotes: "BDI-II score of ≤9 was the derived criterion for remission of SAD, and BDI-II score decrease of 50% from baseline was the criterion for treatment response." (Remission and response cut-points)
[P-ED6E2F782E] Even C, Schröder CM et al. (2008). "Efficacy of light therapy in nonseasonal depression: a systematic review" — Journal of affective disorders | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.75/0.15/0.10) | val=not_addressed
  findings: (treatment_landscape) Of 62 reports, 15 met selection criteria; they supported light therapy as an adjunct to antidepressants in nonseasonal depression, while trials of light alone w; (evidence_quality_replication) Most studies controlled poorly for blinding and had small samples, and publication bias may have distorted the estimates.
  quotes: "Most of the studies extracted poorly controlled the issue of blindness and were limited by small sample sizes." (Blinding problem in light therapy trials)
[P-9E3FA9D29A] Lam RW, Levitan RD (2000). "Pathophysiology of seasonal affective disorder: a review" — Journal of psychiatry & neuroscience : JPN | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.90/0.05/0.05) | val=mixed_critical
  findings: (biopsychosocial_balance) The review reports substantial evidence for circadian phase shift and serotonergic hypotheses.; (nosology_heterogeneity) Conflicting results may indicate that SAD is a biologically heterogeneous condition.; (historical_trajectory) The study of SAD pathophysiology has historically been tied to investigation of how light therapy works.
  quotes: "conflicting results may indicate that SAD is a biologically heterogeneous condition" (Biological heterogeneity)
[P-DF6E6301D4] Roecklein KA, Rohan KJ et al. (2009). "A missense variant (P10L) of the melanopsin (OPN4) gene in seasonal affective disorder" — Journal of affective disorders | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=active_debate | design=genetics_gwas | n=220 | bps=(0.90/0.05/0.05) | val=supportive
  findings: (biopsychosocial_balance) In a candidate-gene comparison of SAD participants (n=130) and controls (n=90), those with the melanopsin P10L T/T genotype were 5.6 times more likely to be in ; (evidence_quality_replication) The T/T genotype was carried by only 7 (5%) of individuals, all in the SAD group, and recruitment methods differed between the comparison groups.
  quotes: "These findings support the hypothesis that melanopsin variants may predispose some individuals to SAD." (Melanopsin candidate-gene claim)
[P-E61F39EEFD] Susan E. Swedo, J D Pleeter et al. (1995). "Rates of seasonal affective disorder in children and adolescents" — American Journal of Psychiatry | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=1835 | bps=(0.50/0.25/0.25) | val=supportive
  findings: (cross_cultural_demographic) Among 1,835 analysed surveys from a middle and a high school, 3.3% were probable cases by questionnaire.; (cross_cultural_demographic) Frequency rose with age and was higher in postpubertal girls.
  quotes: "Frequency rose with age and was higher in postpubertal girls." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-DB93010681] Pjrek E, Friedrich ME et al. (2020). "The Efficacy of Light Therapy in the Treatment of Seasonal Affective Disorder: A Meta-Analysis of Randomized Controlled Trials" — Psychotherapy and psychosomatics | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=610 | bps=(0.75/0.15/0.10) | val=supportive
  findings: (treatment_landscape) Bright light therapy was superior to placebo on depression ratings (SMD -0.37, 95% CI: -0.63 to -0.12; 18 studies, 610 patients).; (treatment_landscape) The risk ratio for response to active treatment was 1.42 (95% CI: 1.08-1.85; 16 studies, 559 patients).; (evidence_quality_replication) The meta-analysis of 19 studies found no evidence for publication bias, but moderate heterogeneity and a moderate-to-high risk of bias.
  quotes: "We found no evidence for a publication bias, but moderate heterogeneity of the studies and a moderate-to-high risk of bias." (Quality of the light therapy evidence) | "BLT was superior over placebo with a standardized mean difference of -0.37 (95% CI: -0.63 to -0.12) for depression ratings (18 studies, 610 patients)" (Main efficacy estimate)
[P-5E86A15470] Perera S, Eisen R et al. (2016). "Light therapy for non-seasonal depression: systematic review and meta-analysis" — BJPsych open | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=meta_analysis | n=881 | bps=(0.75/0.15/0.10) | val=not_addressed
  findings: (treatment_landscape) In 881 participants from 20 RCTs, light therapy was beneficial in non-seasonal depression (SMD -0.41, 95% CI -0.64 to -0.18).; (evidence_quality_replication) Overall evidence quality was rated poor because of high risk of bias and inconsistency.
  quotes: "The overall quality of evidence is poor due to high risk of bias and inconsistency." (Quality of evidence outside SAD)
[P-8EB74A90E0] Tao L, Jiang R et al. (2020). "Light therapy in non-seasonal depression: An update meta-analysis" — Psychiatry research | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=meta_analysis | n=1120 | bps=(0.75/0.15/0.10) | val=not_addressed
  findings: (treatment_landscape) In 23 RCTs with 1120 participants, light therapy had a statistically significant mild to moderate effect on depressive symptoms in non-seasonal depression.; (evidence_quality_replication) Heterogeneity was significant and unexplained, and the authors rate the quality of evidence as still low.
  quotes: "the quality of evidence is still low, more well-designed studies with larger sample size and high quality are needed" (Evidence quality for light therapy outside SAD)
[P-2FD4F198F0] Swainson J, Reeson M et al. (2023). "Diet and depression: A systematic review of whole dietary interventions as treatment in patients with depression" — Journal of affective disorders | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.60/0.15/0.25) | val=not_addressed
  findings: (treatment_landscape) Only five studies met inclusion criteria; all reported improved mood after a dietary intervention compared with the comparison group. SAD was an eligible diagno; (evidence_quality_replication) Heterogeneity in interventions and outcome measures limited comparison and generalization.
  quotes: "The findings of this review provide preliminary evidence for the positive impact of dietary interventions in the treatment of depressed patients." (Preliminary dietary evidence for depression generally)
[P-E3FA669BE6] Rohan KJ, Rough JN et al. (2016). "A protocol for the Hamilton Rating Scale for Depression: Item scoring rules, Rater training, and outcome accuracy with data on its" — Journal of affective disorders | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=rct | n=177 | bps=(0.30/0.60/0.10) | val=not_addressed
  findings: (evidence_quality_replication) Applied in a trial of 177 seasonally depressed adults, the depression rating protocol gave inter-rater ICCs of .923-.967, with 86 (5.6%) interviews meeting crit; (evidence_quality_replication) Fatigability and hypersomnia were among the items contributing most to rater discrepancies.
  quotes: "Generalizability beyond well-trained, experienced raters in a clinical trial is unknown." (Limit on generalizing the reliability result)
[P-A1B1314AB5] Wirz-Justice A (2018). "Seasonality in affective disorders" — General and comparative endocrinology | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.80/0.05/0.15) | val=supportive
  findings: (historical_trajectory) Research on SAD initiated the first use of timed bright light as therapy, which has since been extended to non-seasonal major depression and sleep-wake disturba; (interdisciplinary_interfaces) Recognition of light's role in well-being is leading to new lighting solutions in architecture.
  quotes: "Research on seasonal affective disorder initiated the first use of timed bright light as therapy" (Origin of light therapy in SAD research)
[P-F1401CE796] Jóhann Axelsson, Jón G. Stefánsson et al. (2002). "Seasonal Affective Disorders: Relevance of Icelandic and Icelandic-Canadian Evidence to Etiologic Hypotheses" — The Canadian Journal of Psychiatry | disc=Discipline.GENETICS (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.60/0.10/0.30) | val=mixed_critical
  findings: (cross_cultural_demographic) Rates were markedly lower in the Icelandic than the non-Icelandic population, apparently not explained by light or climate.; (biopsychosocial_balance) The authors infer a genetic contribution and also point to environmental factors unrelated to latitude.
  quotes: "The authors infer a genetic contribution and also point to environmental factors unrelated to latitude." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-4CA4E8C80E] Garbazza C, Benedetti F (2018). "Genetic Factors Affecting Seasonality, Mood, and the Circadian Clock" — Frontiers in endocrinology | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.85/0.10/0.05) | val=supportive
  findings: (biopsychosocial_balance) The review states that the genetic basis of seasonality and SAD has not been established, while citing growing evidence that clock gene polymorphisms and season; (historical_trajectory) It notes that seasonal influence on mood was already mentioned in ancient medical reports.
  quotes: "the genetic basis of seasonality and seasonal affective disorder (SAD) has not been established so far" (Unsettled genetic basis)
[P-CB78BC7641] Michael A. Young, Annemarie F. Reardon et al. (2008). "Rumination and Vegetative Symptoms: A Test of the Dual Vulnerability Model of Seasonal Depression" — Cognitive Therapy and Research | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.35/0.60/0.05) | val=supportive
  findings: (biopsychosocial_balance) In two within-subject studies using daily data, rumination moderated the link between vegetative and cognitive-affective symptoms, as the dual vulnerability mod
  quotes: "Rumination moderated the link between vegetative and cognitive-affective symptoms, as the dual vulnerability model predicts." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-B2C3C598D8] Nakayama T, Okimura K et al. (2020). "Seasonal changes in NRF2 antioxidant pathway regulates winter depression-like behavior" — Proceedings of the National Academy of Sciences of the Unite | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.95/0.03/0.02) | val=not_addressed
  findings: (biopsychosocial_balance) In medaka fish exposed to winter-like conditions, sociability fell and anxiety-like behavior rose, with seasonal changes in 68 metabolites and in the NRF2 antio; (treatment_landscape) Celastrol reversed the winter behavior in fish; the authors present NRF2 as a potential therapeutic target. No human data are reported.
  quotes: "We observed decreased sociability and increased anxiety-like behavior in medaka fish exposed to winter-like conditions." (Animal model of winter behaviour)
[P-FC28BFB402] Kwo Wei David Ho, Shizhong Han et al. (2018). "Genome-wide association study of seasonal affective disorder" — Translational Psychiatry | disc=Discipline.GENETICS (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=genetics_gwas | n=4317 | bps=(0.90/0.05/0.05) | val=supportive
  findings: (evidence_quality_replication) A GWAS of 1380 cases and 2937 controls identified no susceptibility locus for SAD at genome-wide significance.; (biopsychosocial_balance) The strongest association was an intronic ZBTB20 variant (OR = 1.63, p = 8.4 × 10−7), below genome-wide significance; the authors propose ZBTB20 as a candidate ; (biopsychosocial_balance) The introduction cites a twin study in which genetic effects accounted for at least 29% of the variance in seasonality.
  quotes: "No susceptibility loci for SAD were identified at a genome-wide significant level." (Null genome-wide result) | "ZBTB20 is a candidate susceptibility gene for SAD, based on a convergence of genetic, genomic, and biological evidence." (Candidate gene claim)
[P-A56BB78299] Do A, Li VW et al. (2022). "Blue-Light Therapy for Seasonal and Non-Seasonal Depression: A Systematic Review and Meta-Analysis of Randomized Controlled Trials" — Canadian journal of psychiatry. Revue canadienne de psychiat | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=meta_analysis | n=347 | bps=(0.80/0.10/0.10) | val=not_addressed
  findings: (treatment_landscape) In nine RCTs (n = 347), blue light showed no evidence of efficacy over inactive conditions (MD = 2.43; 95% CI, -1.28 to 6.14) and no difference from active cond; (evidence_quality_replication) The authors call efficacy unproven and ask for longer trials with larger samples.
  quotes: "The efficacy of blue-light therapy in the treatment of seasonal and non-seasonal MDD remains unproven." (Blue-light efficacy unproven)
[P-E87F2E1103] Jahan-Mihan A, Stevens P et al. (2024). "The Role of Water-Soluble Vitamins and Vitamin D in Prevention and Treatment of Depression and Seasonal Affective Disorder in Adul" — Nutrients | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.80/0.05/0.15) | val=not_addressed
  findings: (treatment_landscape) The review states that vitamin D supplementation for SAD shows inconsistent results due to methodological variations.; (biopsychosocial_balance) It describes SAD as associated with insufficient sunlight exposure and vitamin D deficiency.
  quotes: "Vitamin D supplementation for SAD shows inconsistent results due to methodological variations." (Inconsistent vitamin D evidence)
[P-F5025EFC3E] Roecklein KA, Franzen PL et al. (2021). "Melanopsin-driven pupil response in summer and winter in unipolar seasonal affective disorder" — Journal of affective disorders | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=65 | bps=(0.90/0.05/0.05) | val=supportive
  findings: (biopsychosocial_balance) The melanopsin-driven pupil response fell from summer to winter in the unipolar SAD group but not in controls, and was lower than controls in winter only (N= 65; (evidence_quality_replication) Only 60% of participants had an eye health exam, though exam status was not associated with outcome.
  quotes: "This seasonal variation in melanopsin driven non-visual responses to light may be a risk factor for SAD" (Retinal light-response hypothesis)
[P-E890E23A8E] Bertrand L, d'Ortho MP et al. (2021). "Polysomnography in seasonal affective disorder: A systematic review and meta-analysis" — Journal of affective disorders | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=meta_analysis | n=183 | bps=(0.85/0.10/0.05) | val=supportive
  findings: (biopsychosocial_balance) Across seven studies (109 patients with SAD and 74 controls), REM sleep was increased in SAD (REM amount: SMD=1[0.11,1.88], p = 0.027).; (evidence_quality_replication) Most included studies had small samples, no placebo group and open designs.
  quotes: "Most studies had small sample size, with no placebo group and with open designs." (Limits of the polysomnography evidence)
[P-71A0C28FBF] Wescott DL, Wallace ML et al. (2022). "Sleep and circadian rhythm profiles in seasonal depression" — Journal of psychiatric research | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=103 | bps=(0.80/0.15/0.05) | val=mixed_critical
  findings: (nosology_heterogeneity) Cluster analysis found two reliable sleep/circadian profiles in SAD and subsyndromal SAD: a 'Disrupted sleep' cluster and an 'Advanced' cluster with early timin; (controversy_fault_lines) The authors conclude that sleep and circadian disruptions in seasonal depression are not uniformly characterized by hypersomnia and circadian phase delay.; (nosology_heterogeneity) Clusters did not differ by depression severity, and sleep/circadian differences between diagnostic groups were limited (total sample N = 103).
  quotes: "Sleep and circadian disruptions in seasonal depression are not uniformly characterized by hypersomnia and circadian phase delay." (Heterogeneity against a uniform phase-delay account)
[P-8D2BFFD47A] Yang Y, Zhang S et al. (2020). "The Role of Diet, Eating Behavior, and Nutrition Intervention in Seasonal Affective Disorder: A Systematic Review" — Frontiers in psychology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.50/0.30/0.20) | val=supportive
  findings: (treatment_landscape) Across eleven studies, neither carbohydrate-loaded meals nor vitamin D/B12 supplementation showed benefit for SAD.; (nosology_heterogeneity) Compared with non-clinical subjects, SAD patients showed more binge, external and emotional eating and larger dinners and evening snacks.
  quotes: "no current nutrition intervention has demonstrated efficacy for ameliorating SAD symptoms" (No demonstrated nutrition treatment)
[P-9D6142392F] Chen ZW, Zhang XF et al. (2024). "Treatment measures for seasonal affective disorder: A network meta-analysis" — Journal of affective disorders | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=1037 | bps=(0.75/0.15/0.10) | val=supportive
  findings: (treatment_landscape) A network meta-analysis of 21 randomized trials with 1037 participants reported phototherapy as more effective than other interventions or controls, with an eff; (evidence_quality_replication) The authors state that heterogeneity was significant and unexplained and that the quality of evidence remains low. They also describe the effect as mild to mode
  quotes: "Subgroup analysis demonstrated that no factors could explain the significant heterogeneity observed." (Unexplained heterogeneity)
[P-99B8AB7342] Nussbaumer-Streit B, Greenblatt A et al. (2019). "Melatonin and agomelatine for preventing seasonal affective disorder" — The Cochrane database of systematic reviews | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=225 | bps=(0.75/0.15/0.10) | val=supportive
  findings: (treatment_landscape) Only one eligible study (225 participants) tested agomelatine for preventing SAD; the result was indeterminate (RR 0.83, 95% CI 0.51 to 1.34; 199 participants; ; (evidence_quality_replication) Certainty was rated very low for all outcomes because of high risk of bias, indirectness and imprecision; nearly half of participants left the study early.; (cross_cultural_demographic) The review states that SAD prevalence depends on latitude and ranges from 1.5% to 9%.
  quotes: "We rated the certainty of the evidence as very low for all outcomes, because of high risk of bias, indirectness, and imprecision." (Certainty of prevention evidence)
[P-378D064F3D] Dang T, Russel WA et al. (2023). "Risk for Seasonal Affective Disorder (SAD) Linked to Circadian Clock Gene Variants" — Biology | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=active_debate | design=genetics_gwas | n=None | bps=(0.85/0.10/0.05) | val=supportive
  findings: (biopsychosocial_balance) The study reports sex-specific associations between circadian clock gene variants and seasonality or SAD symptoms, partially or fully mediated by diurnal prefer; (cross_cultural_demographic) Anxiety, eveningness and increasing age were significant clinical risk factors for seasonality and SAD in females.
  quotes: "Clock gene effects were partially or fully mediated by diurnal preference or chronotype" (Indirect clock-gene effects)
[P-02405719ED] Nussbaumer-Streit B, Thaler K et al. (2021). "Second-generation antidepressants for treatment of seasonal affective disorder" — The Cochrane database of systematic reviews | disc=Discipline.PSYCHOPHARMACOLOGY (biological) | depth=abstract_only
  tier=active_debate | design=meta_analysis | n=204 | bps=(0.75/0.15/0.10) | val=supportive
  findings: (treatment_landscape) In one trial of 68 participants, fluoxetine was numerically superior to placebo for response, but the interval included no benefit (RR 1.62, 95% CI 0.92 to 2.83; (treatment_landscape) In two trials totalling 136 participants, fluoxetine and light therapy gave similar response rates (RR 0.98, 95% CI 0.77 to 1.24, low-certainty evidence).; (evidence_quality_replication) Efficacy evidence came from three RCTs of five to eight weeks with 204 participants, and no trial compared these antidepressants with psychotherapy.
  quotes: "We did not identify any eligible study comparing SGA with another SGA or with psychotherapy." (Missing comparisons) | "In this update we identified no new RCT on the effectiveness of SGAs in SAD patients." (Lack of new trials)
[P-8B3CF1B5F8] Iorio C, Pacitti F et al. (2022). "Declarative Memory Impairment and Emotional Bias in Recurrent Depression with a Seasonal Pattern: The Interplay between Emotion an" — Brain sciences | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=120 | bps=(0.30/0.65/0.05) | val=supportive
  findings: (biopsychosocial_balance) Comparing 60 medically untreated women with winter-type SAD and 60 controls, the SAD group showed impaired free recall (p < 0.008) and recognition memory (p < 0; (biopsychosocial_balance) The authors suggest SAD is characterized by impaired declarative memory and attentional bias for negative emotional stimuli.
  quotes: "SAD is characterized by impairment in declarative memory and attentional bias for emotional negative stimuli" (Cognitive profile claim)
[P-DAC13C5110] Wang YS, Friedman AL et al. (2021). "Childhood maltreatment reports in adult seasonal affective disorder: Associations with sleep disturbances, maladaptive cognitions," — Journal of affective disorders | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=113 | bps=(0.20/0.60/0.20) | val=not_addressed
  findings: (biopsychosocial_balance) In 113 participants, insomnia, hypersomnia, brooding and seasonal maladaptive beliefs may account for the association between retrospectively reported childhood; (evidence_quality_replication) Analyses were cross-sectional and maltreatment was self-reported retrospectively, so the mediation results do not establish causation.
  quotes: "The present study is the first to examine childhood maltreatment in SAD, a disorder commonly viewed with circadian etiology." (Psychosocial factor in a disorder framed as circadian)
[P-E86414CE0F] Shawn Bodden, Hayden Lorimer et al. (2024). "SAD geographies: Making light matter" — Progress in Human Geography | disc=phenomenology (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Scout summary (not the abstract): Notes that geographies of mental health have neglected seasonal depression and considers philosophical ideas about light and human sensibility. Sets these against clinical debate over the legitimacy of the diagnosis and the role of culture in light-affected sadness.
