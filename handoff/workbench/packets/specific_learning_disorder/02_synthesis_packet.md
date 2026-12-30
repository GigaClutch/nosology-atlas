# WORKBENCH TASK — STAGE 2: EXECUTIVE HUB SYNTHESIS (`specific_learning_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Ground every number and claim strictly in the Analytics & Verified Paper Catalog below.
- **Exact Output Path (write ONLY this file):** `outputs/specific_learning_disorder/02_hub_draft.json`
- **Set `model_used`:** `"claude-workbench"` (or your exact model name) and `"revision_count": 0`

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
Name: Specific Learning Disorder | Status: core_dsm_icd | Cluster: neurodevelopmental
DSM-5-TR: F81.x | ICD-11: 6A03 | HiTOP: Neurodevelopmental
Prevalence: ~5–7% school-age & persistent (Rank #5; source: DSM-5-TR / Moll et al. epidemiological cohorts)
Summary: Persistent difficulties in reading, writing, or mathematical reasoning despite adequate instruction; illuminates how educational environments shape impairment.

=== AGENT 5 COMPUTED ANALYTICS (EXACT — DO NOT CONTRADICT) ===
{"corpus_stats": {"total_papers": 297, "extracted_papers": 44, "extracted_full_text_count": 5, "full_text_count": 19, "abstract_only_count": 272, "metadata_only_count": 6, "full_text_pct": 6.4, "total_citations": 171510, "median_citations": 198, "median_sample_size": 71, "empirical_with_sample_n": 13, "year_min": 1978, "year_max": 2026, "unclassified_reference_edges": 450, "bps_framing_divergence": 72.3, "extracted_evidence_pyramid": {"genetics_gwas": 1, "qualitative": 5, "philosophical_conceptual": 7, "historical": 3, "epidemiological_cohort": 8, "systematic_review": 1, "review_or_commentary": 13, "meta_analysis": 5, "neuroimaging": 1}}, "approach_counts_surveyed": {"biological": 152, "psychological": 59, "social": 63, "philosophical": 23}, "discipline_counts_surveyed": {"psychiatry": 98, "neuroscience": 33, "genetics": 19, "psychopharmacology": 2, "clinical_psychology": 13, "cognitive_psychology": 22, "developmental_psychology": 24, "epidemiology": 46, "public_health": 2, "sociology": 10, "anthropology": 1, "history_of_psychiatry": 4, "philosophy_of_psychiatry": 9, "phenomenology": 4, "bioethics_law": 0, "critical_psychiatry": 3, "lived_experience": 7}, "cross_discipline_cohesion_score": 64.5, "cross_discipline_resolved_links": 614, "approach_cohesion_score": 48.7, "isolated_disciplines": ["cognitive_psychology"], "self_citation_rates": {"psychiatry": 0.307, "neuroscience": 0.46, "genetics": 0.711, "psychopharmacology": 0.529, "clinical_psychology": 0.333, "cognitive_psychology": 0.778, "developmental_psychology": 0.252, "epidemiology": 0.218, "public_health": 0.294, "sociology": 0.41, "anthropology": 0.286, "history_of_psychiatry": 0.045, "philosophy_of_psychiatry": 0.25, "phenomenology": 0.0, "lived_experience": 0.019}, "strongest_citation_bridges": [{"source_discipline": "developmental_psychology", "target_discipline": "cognitive_psychology", "citation_share": 0.243, "count": 25}, {"source_discipline": "epidemiology", "target_discipline": "cognitive_psychology", "citation_share": 0.269, "count": 21}, {"source_discipline": "developmental_psychology", "target_discipline": "psychiatry", "citation_share": 0.165, "count": 17}, {"source_discipline": "psychiatry", "target_discipline": "cognitive_psychology", "citation_share": 0.213, "count": 16}, {"source_discipline": "epidemiology", "target_discipline": "psychiatry", "citation_share": 0.205, "count": 16}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 297 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"biological": 7, "philosophical": 10, "social": 13, "psychological": 14}, "bps_n_by_discipline": {"genetics": 3, "lived_experience": 3, "critical_psychiatry": 2, "history_of_psychiatry": 3, "philosophy_of_psychiatry": 3, "sociology": 7, "clinical_psychology": 5, "phenomenology": 2, "cognitive_psychology": 5, "developmental_psychology": 4, "psychiatry": 2, "epidemiology": 2, "public_health": 1, "neuroscience": 2}, "bps_n_by_era": {"2015–Present": 24, "2000–2014": 14, "Pre-2000": 6}, "bps_overall": {"bio": 0.257, "psycho": 0.341, "social": 0.402}, "bps_by_approach": {"biological": {"bio": 0.786, "psycho": 0.161, "social": 0.053}, "psychological": {"bio": 0.242, "psycho": 0.566, "social": 0.192}, "social": {"bio": 0.123, "psycho": 0.269, "social": 0.608}, "philosophical": {"bio": 0.08, "psycho": 0.245, "social": 0.675}}, "bps_by_discipline": {"genetics": {"bio": 0.867, "psycho": 0.093, "social": 0.04}, "lived_experience": {"bio": 0.05, "psycho": 0.283, "social": 0.667}, "critical_psychiatry": {"bio": 0.05, "psycho": 0.2, "social": 0.75}, "history_of_psychiatry": {"bio": 0.2, "psycho": 0.267, "social": 0.533}, "philosophy_of_psychiatry": {"bio": 0.167, "psycho": 0.217, "social": 0.616}, "sociology": {"bio": 0.014, "psycho": 0.193, "social": 0.793}, "clinical_psychology": {"bio": 0.15, "psycho": 0.61, "social": 0.24}, "phenomenology": {"bio": 0.025, "psycho": 0.275, "social": 0.7}, "cognitive_psychology": {"bio": 0.238, "psycho": 0.556, "social": 0.206}, "developmental_psychology": {"bio": 0.362, "psycho": 0.525, "social": 0.113}, "psychiatry": {"bio": 0.525, "psycho": 0.35, "social": 0.125}, "epidemiology": {"bio": 0.35, "psycho": 0.5, "social": 0.15}, "public_health": {"bio": 0.2, "psycho": 0.35, "social": 0.45}, "neuroscience": {"bio": 0.925, "psycho": 0.075, "social": 0.0}}, "bps_by_era": {"Pre-2000": {"bio": 0.425, "psycho": 0.308, "social": 0.267}, "2000–2014": {"bio": 0.268, "psycho": 0.341, "social": 0.391}, "2015–Present": {"bio": 0.208, "psycho": 0.349, "social": 0.443}}, "evidence_pyramid": {"review_or_commentary": 190, "systematic_review": 10, "genetics_gwas": 2, "meta_analysis": 14, "epidemiological_cohort": 31, "qualitative": 22, "neuroimaging": 6, "philosophical_conceptual": 13, "historical": 8, "rct": 1}, "weird_analysis": {"weird_pct": 88.3, "non_weird_pct": 11.7, "unknown_geo_count": 23, "known_geo_count": 274, "by_region": {"North America": 119, "Western & Northern Europe": 88, "Southern & Eastern Europe": 21, "East & Southeast Asia": 11, "Other / Multi-region": 9, "Middle East & North Africa": 8, "Oceania": 8, "South Asia": 7, "Latin America": 3}, "top_countries": [{"country": "US", "count": 110}, {"country": "GB", "count": 57}, {"country": "DE", "count": 9}, {"country": "GR", "count": 9}, {"country": "CA", "count": 9}, {"country": "AU", "count": 8}, {"country": "IT", "count": 8}, {"country": "IN", "count": 7}, {"country": "FR", "count": 6}, {"country": "SE", "count": 6}]}, "epistemic_distribution": {"mainstream_consensus": 22, "active_debate": 17, "heterodox_minority": 3, "historical": 2}, "validity_index": 59.7, "controversy_index": 83.7, "literature_comorbidity_updates": [{"target_id": "adhd", "target_name": "Attention-Deficit/Hyperactivity Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.64, "supporting_paper_count": 2, "supporting_paper_ids": ["P-58C73A4460", "P-53B18EDA06"], "description": "SLD may occur as a secondary condition comorbid with ADHD; no rate given."}]}

=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===
[P-B1E390C7CD] Stephanie L. Haft, Caroline G. Richter et al. (2022). "A Systematic Review of the Consequences of Stigma and Stereotype Threat for Individuals With Specific Learning Disabilities" — Journal of Learning Disabilities | disc=Discipline.SOCIOLOGY (social) | depth=full_text
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.00/0.45/0.55) | val=not_addressed
  findings: (lived_experience_epistemic) Across nine effect sizes, greater SLD stigma correlated with lower self-esteem (r = -.39, p = .002).; (evidence_quality_replication) Sixteen studies met inclusion criteria; outcomes other than self-esteem were not powered enough for meta-analysis, and associations with academic performance we; (biopsychosocial_balance) Reviews evidence that the SLD label can stigmatise, for example by lowering teachers' and parents' educational expectations relative to similarly achieving peer
  quotes: "Greater SLD stigma scores had a medium-sized and significant correlation with less self-esteem across nine effect sizes (r = −.39, p = .002)." (Pooled stigma and self-esteem association.) | "The associations between SLD stigma and stereotype threat and academic performance outcomes were comparatively more heterogeneous and less robust." (Limits of the academic-outcome evidence
[P-5BCD9B1972] Mallon, Ron (2008). "Naturalistic Approaches to Social Construction (Stanford Encyclopedia of Philosophy)" — Stanford Encyclopedia of Philosophy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=full_text
  tier=mainstream_consensus | design=philosophical_conceptual | n=None | bps=(0.10/0.15/0.75) | val=not_addressed
  findings: (interdisciplinary_interfaces) Proposes reading constructionist claims as a two-part relation, 'X socially constructs Y'; accounts then differ over the relation or its relata. The excerpt doe; (controversy_fault_lines) Distinguishes impersonal agents of construction (conventions, cultures, institutions, social structures) from personal agents whose choices and interests shape 
  quotes: "is more useful to think of social constructionist claims as having the" (Recasting constructionist claims as a relation.)
[P-DF316286B7] Patricia Jordan Rea, Virginia Laycock McLaughlin et al. (2002). "Outcomes for Students with Learning Disabilities in Inclusive and Pullout Programs" — Exceptional Children | disc=Discipline.SOCIOLOGY (social) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.00/0.30/0.70) | val=not_addressed
  findings: (treatment_landscape) Students with learning disabilities in inclusive classrooms earned higher grades, had higher or comparable standardised test scores, had no more behavioural inf; (evidence_quality_replication) The comparison involved two schools with groups established as comparable on demographics and IQ; it was not described as randomised.
  quotes: "students served in inclusive classrooms earned higher grades, achieved higher or comparable scores on standardized tests, committed no more behavioral infractio" (Outcome comparison by placement.)
[P-DC14132EC7] Kristina Moll, Sarah Kunze et al. (2014). "Specific Learning Disorder: Prevalence and Gender Differences" — PLoS ONE | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=1633 | bps=(0.30/0.60/0.10) | val=mixed_critical
  findings: (nosology_heterogeneity) In a representative sample of 1,633 children, comorbid learning disorders occurred as often as isolated ones, even with stricter cut-offs.; (nosology_heterogeneity) Arithmetic deficits co-occurred more often with spelling than with reading deficits; the arithmetic-reading overlap fell under stricter criteria while the arith; (cross_cultural_demographic) More boys had spelling deficits and more girls had arithmetic deficits; isolated reading problems showed no gender difference.
  quotes: "Comorbid learning disorders occurred as frequently as isolated learning disorders, even when stricter cutoff criteria were applied." (Comorbidity among learning domains.) | "more boys than girls showed spelling deficits, while more girls were impaired in arithmetic" (Domain-specific gender ratios.)
[P-FCABD43310] Liping Yang, Chunbo Li et al. (2022). "Prevalence of Developmental Dyslexia in Primary School Children: A Systematic Review and Meta-Analysis" — Brain Sciences | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.40/0.40/0.20) | val=supportive
  findings: (validity_state_of_research) Pooled worldwide prevalence of developmental dyslexia in primary school children was 7.10% (95% CI 6.27-7.97%).; (cross_cultural_demographic) Prevalence was higher in boys (9.22%) than girls (4.66%; p < 0.001) but did not differ significantly between alphabetic (7.26%) and logographic (6.97%) scripts.; (evidence_quality_replication) Most included articles had small samples and diverse operational definitions, making comparison difficult.
  quotes: "The pooled prevalence of DD was 7.10% (95% CI: 6.27-7.97%)." (Headline prevalence.) | "most articles had small sample sizes with diverse operational definitions, making comparisons challenging" (Quality caveat.)
[P-012CDF17F7] Dara Shifrer, Chandra L. Muller et al. (2011). "Disproportionality and Learning Disabilities: Parsing Apart Race, Socioeconomic Status, and Language" — Journal of Learning Disabilities | disc=Discipline.SOCIOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.05/0.10/0.85) | val=mixed_critical
  findings: (cross_cultural_demographic) Socioeconomic differences entirely accounted for African American and Hispanic disproportionality in learning disability identification.; (cross_cultural_demographic) Males and language minorities remained more likely to be identified with learning disabilities.
  quotes: "socioeconomic differences entirely account for African American and Hispanic disproportionality in identification" (Key result on race and socioeconomic status. [Quoted text is the scout's summary in the pa)
[P-01517CD437] James D. Basham, José Blackorby et al. (2020). "Opportunity in Crisis: The Role of Universal Design for Learning in Educational Redesign" — Learning disabilities | disc=Discipline.SOCIOLOGY (social) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.00/0.20/0.80) | val=not_addressed
  findings: (treatment_landscape) Argues that COVID-19 disruption created an opportunity for systemic reform and presents Universal Design for Learning as a way to anticipate learner variability; (biopsychosocial_balance) Addresses free appropriate public education in online instruction, digital inequity and socioeconomic status.
  quotes: "argues the COVID-19 disruption creates an opportunity for systemic educational reform" (Reform argument.)
[P-C63F3D6795] Wanda J. Blanchett (2010). "“Telling It Like It Is: The Role of Race, Class, & Culture in the Perpetuation of Learning Disability as a Privileged Category for" — Disability Studies Quarterly | disc=Discipline.CRITICAL_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.00/0.10/0.90) | val=skeptical
  findings: (controversy_fault_lines) Argues that learning disability has functioned as a privileged label for the White middle class while other mild disability categories marginalise students of c; (cross_cultural_demographic) Presents this construction of the category as a neglected issue in debates over disproportionality.
  quotes: "learning disability has operated as a privileged label for the White middle class" (Core critical argument about race and class. [Quoted text is the scout's summary in the pa)
[P-8AAAE21981] Philip Kirby (2020). "Dyslexia debated, then and now: a historical perspective on the dyslexia debate" — Oxford Review of Education | disc=Discipline.HISTORY_OF_PSYCHIATRY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=historical | n=None | bps=(0.20/0.30/0.50) | val=mixed_critical
  findings: (historical_trajectory) Doubts about the usefulness of the term have accompanied dyslexia since its nineteenth-century identification.; (controversy_fault_lines) Argues that the present dyslexia debate should be read within that longer history rather than as a new dispute.
  quotes: "doubts about the term's usefulness have accompanied dyslexia since its nineteenth-century identification" (Continuity of scepticism about the term. [Quoted text is the scout's summary in the packet)
[P-F5E15A6689] Neil Alexander‐Passe (2015). "The Dyslexia Experience: Difference, Disclosure, Labelling, Discrimination and Stigma" — Asia Pacific Journal of Developmental Differences | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=29 | bps=(0.05/0.40/0.55) | val=not_addressed
  findings: (lived_experience_epistemic) Interpretative phenomenological analysis compared 22 dyslexic adults with current or past depressive disorder and 7 dyslexic controls, focusing on labelling, di
  quotes: "Focuses on labelling, disclosure, discrimination and stigma." (Scope of the lived-experience analysis. [Quoted text is the scout's summary in the packet,)
[P-73DDF3DE2F] Dara Shifrer (2018). "Clarifying the Social Roots of the Disproportionate Classification of Racial Minorities and Males with Learning Disabilities" — Sociological Quarterly | disc=Discipline.SOCIOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=epidemiological_cohort | n=None | bps=(0.05/0.10/0.85) | val=mixed_critical
  findings: (cross_cultural_demographic) Investigates whether over-classification of racial minorities and males with learning disabilities reflects inaccurate or inequitable labelling; the source text; (interdisciplinary_interfaces) Frames the category through educational stratification and the sociology of diagnosis.
  quotes: "Frames the category through educational stratification and the sociology of diagnosis." (Theoretical framing. [Quoted text is the scout's summary in the packet, not the authors' o)
[P-758EB091C0] Philip Kirby (2019). "Literacy, Advocacy and Agency: The Campaign for Political Recognition of Dyslexia in Britain (1962–1997)" — Social History of Medicine | disc=Discipline.HISTORY_OF_PSYCHIATRY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=historical | n=None | bps=(0.10/0.20/0.70) | val=not_addressed
  findings: (historical_trajectory) Charts the British campaign for recognition of dyslexia from 1962 and the organisations that established it in public life.; (historical_trajectory) Reflects on power and agency in how the history of dyslexia has been told.
  quotes: "Charts the British campaign for recognition from 1962 and the organisations that established dyslexia in public life." (Role of advocacy in recognition. [Quoted text is the scout's summary in the packet, not th)
[P-153ECCA1A6] Simon Gibbs, Julian H. Elliott (2010). "Dyslexia: a categorical falsehood without validity or utility" — Advances in learning and behavioral disabilities | disc=Discipline.CRITICAL_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=heterodox_minority | design=philosophical_conceptual | n=None | bps=(0.10/0.30/0.60) | val=skeptical
  findings: (validity_state_of_research) Contends that dyslexia is a socially constructed category lacking scientific basis.; (treatment_landscape) Argues that the category fails both as an explanation of reading failure and as a starting point for intervention.
  theories: Dyslexia as a categorical falsehood [heterodox_minority]: Dyslexia is a socially constructed category that neither explains reading failure nor guides intervention.
  quotes: "Contends that dyslexia is a socially constructed category lacking scientific basis." (Strong sceptical position on validity. [Quoted text is the scout's summary in the packet, )
[P-C76887A4F6] Craig Collinson (2019). "Ordinary language use and the social construction of dyslexia" — Disability & Society | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=heterodox_minority | design=philosophical_conceptual | n=None | bps=(0.00/0.10/0.90) | val=skeptical
  findings: (controversy_fault_lines) Uses ordinary language philosophy and a thought experiment ('Dyscomputia') to reject dyslexia as a useful concept while holding that dyslexics exist as a social; (mainstream_vs_fringe) Proposes 'Lexism', the normative beliefs and practices of literacy, as the better explanatory notion.
  theories: Lexism [heterodox_minority]: Normative beliefs and practices of literacy, rather than an individual deficit, produce dyslexics as an Othered group.
  quotes: "reject dyslexia as a useful concept while affirming that dyslexics exist as a socially constructed, Othered group" (Central philosophical claim. [Quoted text is the scout's summary in the packet, not the au)
[P-BA48F36D04] Stuart D M Thomas, Margaret Nixon et al. (2019). "Crime and victimization among people with intellectual disability with and without comorbid mental illness" — Journal of applied research in intellectual disabilities : J | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=2220 | bps=(0.20/0.35/0.45) | val=not_addressed
  findings: (interdisciplinary_interfaces) Among 2,220 people with intellectual disability (a different diagnosis from SLD), 8.2% had comorbid mental illness and 27% had contact with public mental health; (cross_cultural_demographic) The dual disability group was 2.97 to 3.22 times more likely to have a history of criminal charges and 2.76 to 2.97 times more likely to have been a victim of c
  quotes: "One in four (27%) had contacts with public mental health services; 8.2% had a comorbid mental illness." (Comorbidity within an intellectual disability sample.)
[P-42BB3BACE1] Kuljit Heer, John Rose et al. (2016). "The Challenges of Providing Culturally Competent Care Within a Disability Focused Team: A Phenomenological Exploration of Staff Ex" — Journal of transcultural nursing : official journal of the T | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only
  tier=mainstream_consensus | design=qualitative | n=20 | bps=(0.00/0.20/0.80) | val=not_addressed
  findings: (cross_cultural_demographic) Twenty UK disability-service providers working with South Asian families described difficulties with language, communication and the use of interpreters. The st; (cross_cultural_demographic) Staff reflected on trying to provide culturally competent care with limited resources and training.
  quotes: "The first concentrated on difficulties with language and communication and the challenges posed by the use of interpreters." (First superordinate theme.)
[P-4FAEACB043] Sally K Arrey, Marilynne N Kirshbaum et al. (2019). "In search of care strategies for distressed people with communication difficulties and a learning disability in palliative care se" — Journal of research in nursing : JRN | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only
  tier=mainstream_consensus | design=qualitative | n=13 | bps=(0.05/0.35/0.60) | val=not_addressed
  findings: (lived_experience_epistemic) The paper uses the UK sense of 'learning disability' (broadly intellectual disability), so it bears only indirectly on Specific Learning Disorder. Thirteen prof
  quotes: "Purposive sampling was used, and 13 participants comprising eight RNLDs and five PCPs were interviewed." (Sample is professionals.)
[P-47BD480655] Anastasiou, D. (2024). "Promoting Science in Specific Learning Disabilities: Three Kinds of Challenges" — International Journal for Research in Learning Disabilities | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.40/0.40/0.20) | val=supportive
  findings: (controversy_fault_lines) Defends a scientific approach to specific learning disabilities and names social constructionism and cognitive relativism among the external philosophical chall
  quotes: "Identifies social constructionism and cognitive relativism among the external philosophical challenges facing the field" (Realist framing of the constructionist critique. [Quoted text is the scout's summary in th)
[P-F84C85B21F] Kirby, Philip, Snowling, Margaret J. (2022). "Dyslexia: A History" — McGill-Queen's University Press | disc=Discipline.HISTORY_OF_PSYCHIATRY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=historical | n=None | bps=(0.30/0.30/0.40) | val=mixed_critical
  findings: (historical_trajectory) Follows dyslexia from Victorian 'word-blindness' to present global recognition through the work of scientists, teachers and campaigners.; (controversy_fault_lines) Uses this history to explain current disputes over the diagnosis and the place of literacy in society.
  quotes: "Follows dyslexia from Victorian 'word-blindness' to its present global recognition" (Historical arc of the concept. [Quoted text is the scout's summary in the packet, not the )
[P-EE61767C5A] Dudley-Marling, C. (2004). "The social construction of learning disabilities" — Journal of Learning Disabilities | disc=Discipline.SOCIOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.00/0.10/0.90) | val=skeptical
  findings: (biopsychosocial_balance) Presents a social constructionist account of learning disabilities. The packet holds citation-level information only; the abstract was not read, so no result is
  quotes: "Presents a social constructionist account of learning disabilities." (Topic of the paper; citation-level only. [Quoted text is the scout's summary in the packet)
[P-AB3BA814A7] Carrier, J. G. (1983). "Masking the social in educational knowledge: The case of learning disability theory" — American Journal of Sociology | disc=Discipline.SOCIOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.00/0.10/0.90) | val=skeptical
  findings: (biopsychosocial_balance) Examines how learning disability theory obscures social factors in educational knowledge. The packet holds citation-level information only; the abstract was not
  quotes: "Examines how learning disability theory obscures social factors in educational knowledge." (Topic of the paper; citation-level only. [Quoted text is the scout's summary in the packet)
[P-7B30F513A2] Deacon, Lesley, Macdonald, Stephen J. et al. (2022). "'What's wrong with you, are you stupid?' Listening to the biographical narratives of adults with dyslexia in an age of 'inclusivit" — Disability & Society | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=15 | bps=(0.05/0.20/0.75) | val=not_addressed
  findings: (lived_experience_epistemic) The biographical accounts of 15 adults describe continuing workplace discrimination despite a legal duty to make reasonable adjustments.
  quotes: "Reports continuing workplace discrimination despite a legal duty to make reasonable adjustments." (Gap between legal duty and experience. [Quoted text is the scout's summary in the packet, )
[P-96B43C68DE] Stephen J. MacDonald, Amy Pearson et al. (2026). "‘I Am a Person Before My Label’: Exploring People's Perceptions of Different Discourses Associated With Dyslexia" — Dyslexia | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=None | bps=(0.05/0.25/0.70) | val=mixed_critical
  findings: (lived_experience_epistemic) Preferences about dyslexia labels are shaped by experiences of stigma and misrecognition.; (controversy_fault_lines) Cautions against deficit-based and overly general terminology.
  quotes: "Finds that label preferences are shaped by experiences of stigma and misrecognition." (Main lived-experience finding. [Quoted text is the scout's summary in the packet, not the )
[P-57A549598D] Michèle M. M. Mazzocco, Lisa Feigenson et al. (2011). "Impaired Acuity of the Approximate Number System Underlies Mathematical Learning Disability (Dyscalculia)" — Child Development | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=epidemiological_cohort | n=71 | bps=(0.35/0.60/0.05) | val=supportive
  findings: (validity_state_of_research) Ninth-grade students with mathematical learning disability had significantly poorer Approximate Number System precision than low-, typically- and high-achieving; (nosology_heterogeneity) This precision did not differentiate low- from typically-achieving students, suggesting a deficit specific to mathematical learning disability.; (evidence_quality_replication) Only 10 of the 71 students met criteria for mathematical learning disability, and schools with high poverty indicators were excluded.
  quotes: "this ANS precision does not differentiate low- from typically-achieving students, suggesting an ANS deficit that is specific to MLD" (Specificity claim.) | "Ten children (five boys) met criteria for MLD because their mathematics achievement scores were in the bottom 10th percentile" (Small group size and cut-off.)
[P-58C73A4460] Elena L. Grigorenko, Donald L. Compton et al. (2020). "Understanding, educating, and supporting children with specific learning disabilities: 50 years of science and practice." — American Psychologist | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=full_text
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.40/0.35/0.25) | val=supportive
  findings: (validity_state_of_research) Describes specific word reading, reading comprehension, mathematics and written expression disabilities as spectrum disorders, each occurring in approximately 5; (historical_trajectory) DSM-III (1980) separated academic skill disorders from ADHD, DSM-IV (1994) differentiated reading, mathematics and written expression, and DSM-5 merged them int; (treatment_landscape) People with SLD often have poorer long-term social and vocational outcomes, supporting prevention, surveillance and treatment systems across disciplines.
  quotes: "represent spectrum disorders each occurring in approximately 5–15% of the school-aged population" (Prevalence and spectrum framing.) | "As a result, the 1980 DSM-III formally separated academic skill disorders from ADHD." (Nosological turning point.)
[P-8E1BC408CE] Peter Jinwu Chung, Dilip R. Patel et al. (2020). "Disorder of written expression and dysgraphia: definition, diagnosis, and management" — Translational Pediatrics | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.45/0.40/0.15) | val=mixed_critical
  findings: (nosology_heterogeneity) Definitions of dysgraphia are controversial and vary by proposed mechanism, including motor, spatial and linguistic (dyslexic) subtypes.; (validity_state_of_research) DSM-5 includes dysgraphia under the specific learning disorder category but does not define it as a separate disorder.; (treatment_landscape) Diagnosis and treatment typically centre on the educational system, with paediatricians assisting in surveillance and evaluation of comorbidity.
  quotes: "Much controversy exists regarding the precise definition of and deficits seen in dysgraphia, depending on the theoretical mechanisms attributed to the disorder" (Definitional disagreement.) | "Dysgraphia is poorly understood and is often undiagnosed." (State of knowledge.)
[P-7C40EB746B] Olga Chernikova, Nicole Heitzmann et al. (2020). "Simulation-Based Learning in Higher Education: A Meta-Analysis" — Review of Educational Research | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.00/0.80/0.20) | val=not_addressed
  findings: (interdisciplinary_interfaces) Simulation-based learning in higher education had a large positive overall effect on complex skills across 145 studies (g = 0.85, 95% CI 0.69-1.02 as reported).
  quotes: "This meta-analysis includes 145 empirical studies and investigates the effectiveness of different scaffolding types and technology in simulation-based learning " (Scope, showing the paper is not about learning disorder.)
[P-53B18EDA06] Joseph Biederman, Michael Carl Monuteaux et al. (2004). "Impact of Executive Function Deficits and Attention-Deficit/Hyperactivity Disorder (ADHD) on Academic Outcomes in Children." — Journal of Consulting and Clinical Psychology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=481 | bps=(0.40/0.50/0.10) | val=not_addressed
  findings: (interdisciplinary_interfaces) Among 259 children with and 222 without ADHD, ADHD with executive function deficits was associated with more grade retention and lower academic achievement rela; (interdisciplinary_interfaces) No differences were noted in social functioning or psychiatric comorbidity.
  quotes: "Significantly more children and adolescents with ADHD had EFDs than did control participants." (Executive deficits in ADHD.)
[P-A38231CA4D] Richard Frederick Thompson (1986). "The Neurobiology of Learning and Memory" — Science | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=historical | design=review_or_commentary | n=None | bps=(0.90/0.10/0.00) | val=not_addressed
  findings: (historical_trajectory) A 1986 overview of the neurobiology of learning and memory that lists treatment of learning disabilities only as a likely future application; it reports no find
  quotes: "Likely applications of this new understanding of the neural bases of learning and memory range from education to the treatment of learning disabilities" (Learning disability appears only as a projected application.)
[P-F8B939BB51] David C. Geary, Mary K. Hoard et al. (2007). "Cognitive Mechanisms Underlying Achievement Deficits in Children With Mathematical Learning Disability" — Child Development | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=105 | bps=(0.25/0.70/0.05) | val=mixed_critical
  findings: (validity_state_of_research) Children with mathematical learning disability (n=15) showed deficits across all mathematical cognition tasks, many partly or fully mediated by working memory o; (nosology_heterogeneity) Low-achieving children (n=44) had a narrower profile than the learning disability group: less fluent numerical processing and fewer known addition facts than ty
  quotes: "many of which were partially or fully mediated by working memory or speed of processing" (Domain-general mediation.) | "the LA children were less fluent in processing numerical information and knew fewer addition facts" (Low-achieving profile.)
[P-550F506EC2] Sally E. Shaywitz (1998). "Dyslexia" — New England Journal of Medicine | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.60/0.30/0.10) | val=supportive
  findings: (validity_state_of_research) Defines developmental dyslexia as unexpected difficulty in reading despite the intelligence, motivation and schooling considered necessary, and states it affect; (biopsychosocial_balance) Argues that advances in epidemiology, neurobiology, genetics and cognitive research let physicians approach dyslexia within a traditional medical framework.
  quotes: "Developmental dyslexia is characterized by an unexpected difficulty in reading in children and adults who otherwise possess the intelligence, motivation, and sc" (Classic 'unexpected difficulty' definition.)
[P-C87D04E6B5] Russell M. Gersten, David J. Chard et al. (2009). "Mathematics Instruction for Students With Learning Disabilities: A Meta-Analysis of Instructional Components" — Review of Educational Research | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.00/0.75/0.25) | val=not_addressed
  findings: (treatment_landscape) Across 42 randomised and quasi-experimental interventions for students with learning disabilities, most instructional components produced significant mean effec; (treatment_landscape) Teaching students to use heuristics and explicit instruction gave practically and statistically important increases in effect size.; (treatment_landscape) Student feedback with goal-setting and within-class peer-assisted learning did not yield significant mean effects.
  quotes: "Two instructional components provided practically and statistically important increases in effect size–teaching students to use heuristics and explicit instruct" (Most effective components.)
[P-6FA4481860] Kenneth A. Kavale, Steven R. Forness (1996). "Social Skill Deficits and Learning Disabilities: A Meta-Analysis" — Journal of Learning Disabilities | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.10/0.60/0.30) | val=supportive
  findings: (nosology_heterogeneity) Across 152 studies, about 75% of students with learning disabilities on average showed social skill deficits that distinguished them from comparison samples, wi; (validity_state_of_research) Concludes that social skill deficits are one element among many and do not warrant significant changes to the definition of learning disability.
  quotes: "about 75% of students with learning disabilities manifest social skill deficits that distinguish them from comparison samples" (Headline meta-analytic result.) | "no significant definitional changes related to social skill deficits appear warranted" (Implication for the definition.)
[P-12E396712A] Robert J. Plomin, Yulia V. Kovas (2005). "Generalist Genes and Learning Disabilities." — Psychological Bulletin | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.80/0.15/0.05) | val=mixed_critical
  findings: (nosology_heterogeneity) Quantitative genetic research suggests that most genes associated with language impairment, reading disability and mathematics disability are generalists, so ge; (validity_state_of_research) Genes affecting common learning disabilities are largely the same genes responsible for normal variation in learning abilities.
  quotes: "genes that affect common learning disabilities are largely the same genes responsible for normal variation in learning abilities" (Continuity with normal variation.) | "genes that affect one learning disability are also likely to affect other learning disabilities" (Genetic overlap across learning disabilities.)
[P-F999483550] Charles J Shaw-Smith, Richard Redon et al. (2004). "Microarray based comparative genomic hybridisation (array-CGH) detects submicroscopic chromosomal deletions and duplications in pa" — Journal of Medical Genetics | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=50 | bps=(0.95/0.03/0.02) | val=not_addressed
  findings: (interdisciplinary_interfaces) The paper uses the UK sense of 'learning disability' (broadly intellectual disability), so it bears only indirectly on Specific Learning Disorder. Array-CGH in ; (evidence_quality_replication) No recurrent deletion or duplication was found in the cohort, and several changes were inherited from phenotypically normal parents.
  quotes: "Twelve copy number abnormalities were identified in 12 patients (24% of the total)" (Diagnostic yield.) | "No recurrent deletion or duplication was identified within this cohort of patients." (Absence of a recurrent lesion.)
[P-DC79EABAEA] Athanasios S. Drigas, Eleni Mitsea et al. (2022). "Virtual Reality and Metacognition Training Techniques for Learning Disabilities" — Sustainability | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=heterodox_minority | design=review_or_commentary | n=None | bps=(0.20/0.70/0.10) | val=not_addressed
  findings: (treatment_landscape) A review reports beneficial effects of virtual-reality metacognitive and 'brain-rewiring' techniques on learning disabilities and many other conditions; the abs
  theories: VR 'brain-rewiring' training [heterodox_minority]: Hypnosis, neurolinguistic programming, subliminal and mindfulness training in virtual reality are said to build metacogn
  quotes: "the advantage of VR clinical hypnosis, VR neurolinguistic programming, VR subliminal training, VR fast learning, VR mindfulness, and VR breathing training" (Range of techniques promoted.)
[P-56015C3626] Christiana M. Leonard, Kytja K. S. Voeller et al. (1993). "Anomalous Cerebral Structure in Dyslexia Revealed With Magnetic Resonance Imaging" — Archives of Neurology | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=historical | design=neuroimaging | n=31 | bps=(0.95/0.05/0.00) | val=supportive
  findings: (validity_state_of_research) In 9 people with dyslexia, 10 unaffected relatives and 12 controls, the dyslexia group had exaggerated planar asymmetries from a shift of right planar tissue fr; (evidence_quality_replication) Cerebral anomalies appeared in six of nine people with dyslexia, two of 10 relatives and none of 12 controls; samples were very small and blinding was partial.
  quotes: "subjects with dyslexia, six of nine; relatives, two of 10; and controls, zero of 12" (Anomaly counts.) | "The group with dyslexia had exaggerated asymmetries, owing to a significant shift of right planar tissue from the temporal to parietal bank." (Main structural result.)
[P-372A2EBB83] Viktoriya Galitskaya, Athanasios S. Drigas (2021). "The importance of working memory in children with Dyscalculia and Ageometria" — Scientific Electronic Archives | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.25/0.60/0.15) | val=supportive
  findings: (biopsychosocial_balance) Literature review stating that working memory and mathematical anxiety play an important role in the mathematics performance of students with dyscalculia and ag
  quotes: "Working Memory (WM) and Mathematical Anxiety which play an important role in students’ performance in Mathematics" (Cognitive and affective contributors.)
[P-B543DF4BEF] Catherine Doust, Pierre Fontanillas et al. (2022). "Discovery of 42 genome-wide significant loci associated with dyslexia" — Nature Genetics | disc=Discipline.GENETICS (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=genetics_gwas | n=1138870 | bps=(0.85/0.10/0.05) | val=supportive
  findings: (validity_state_of_research) Comparing 51,800 adults self-reporting a dyslexia diagnosis with 1,087,070 controls identified 42 independent genome-wide significant loci, 27 of them not previ; (evidence_quality_replication) Genetic aetiology was similar across sexes, but the phenotype was a self-reported diagnosis, an important caveat.
  quotes: "found 42 independent loci, 27 of them not previously tied to cognitive traits" (Main GWAS result. [Quoted text is the scout's summary in the packet, not the authors' own )
[P-B84EC22EA0] Enrica Donolato, Ramona Cardillo et al. (2021). "Research Review: Language and specific learning disorders in children and their co‐occurrence with internalizing and externalizing" — Journal of Child Psychology and Psychiatry | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.25/0.50/0.25) | val=supportive
  findings: (nosology_heterogeneity) Children with language and learning disorders showed higher internalizing (Hedges' g = 0.36) and externalizing problems (g = 0.42) than controls.; (nosology_heterogeneity) Internalizing problems were greater in children with language disorders than in those with reading disorders; severity, IQ and age did not moderate the group di; (evidence_quality_replication) Results were robust to publication bias and study quality checks, but evidence on self-concept, socioeconomic status and additional symptoms was inconclusive be
  quotes: "Children with LLDs showed higher internalizing (Hedges' g = 0.36) and externalizing problems (Hedges' g = 0.42) than controls did." (Pooled effects.)
[P-582D1D27E8] Ammaiappan Sandhya Devi, G. Kavya (2022). "Dysgraphia disorder forecasting and classification technique using intelligent deep learning approaches" — Progress in Neuro-Psychopharmacology and Biological Psychiat | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=metadata_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.34/0.33/0.33) | val=not_addressed
  findings: (evidence_quality_replication) Only the title is available: the paper concerns forecasting and classifying dysgraphia with deep learning. No result can be extracted, and the biopsychosocial w
[P-7E12444382] Vinutha U. Muktamath, Priya R. Hegde et al. (2022). "Types of Specific Learning Disability" — IntechOpen eBooks | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.40/0.40/0.20) | val=supportive
  findings: (nosology_heterogeneity) Discusses seven types following the Learning Disabilities Association of America: dyslexia, dysgraphia, dyscalculia, auditory processing disorder, language proc
  quotes: "The chapter elaborately discusses the seven types of specific learning disability according to Learning Disabilities Association of America." (Seven-type classification.)
[P-EBD43F35EC] G Mitchell, R P Hastings (1998). "Learning disability care staff's emotional reactions to aggressive challenging behaviours: development of a measurement tool" — The British journal of clinical psychology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=83 | bps=(0.00/0.70/0.30) | val=not_addressed
  findings: (interdisciplinary_interfaces) The paper uses the UK sense of 'learning disability' (broadly intellectual disability), so it bears only indirectly on Specific Learning Disorder. A rating scal
  quotes: "The measure has two subscales: feelings of depression/anger (10 items), and feelings of fear/anxiety (5 items)." (Structure of the staff measure.)
[P-F29BC803D5] D W Perry, G M Marston et al. (2001). "The phenomenology of depressive illness in people with a learning disability and autism" — Autism : the international journal of research and practice | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.45/0.40/0.15) | val=not_addressed
  findings: (interdisciplinary_interfaces) The paper uses the UK sense of 'learning disability' (broadly intellectual disability), so it bears only indirectly on Specific Learning Disorder. Notes methodo
  quotes: "This article notes the methodological problems of investigating depression in people with autism." (Diagnostic difficulty at the autism interface.)
[P-8222AC1553] Harriet Cameron (2016). "Beyond cognitive deficit: the everyday lived experience of dyslexic students at university" — Disability & Society | disc=phenomenology (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Explores everyday academic life for university students labelled dyslexic. Moves the account of dyslexia away from cognitive deficit alone and toward lived experience.
[P-4C783FB505] Wai Ting Siok, Charles A. Perfetti et al. (2004). "Biological abnormality of impaired reading is constrained by culture" — Nature | disc=neuroscience (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Links impaired Chinese reading to disrupted left middle frontal gyrus function, unlike the left temporoparietal pattern reported for alphabetic scripts. Concludes that the biology of impaired reading depends on culture.
