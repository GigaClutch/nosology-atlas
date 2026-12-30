# WORKBENCH TASK — STAGE 2: EXECUTIVE HUB SYNTHESIS (`developmental_coordination_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Ground every number and claim strictly in the Analytics & Verified Paper Catalog below.
- **Exact Output Path (write ONLY this file):** `outputs/developmental_coordination_disorder/02_hub_draft.json`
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
Name: Developmental Coordination Disorder | Status: core_dsm_icd | Cluster: neurodevelopmental
DSM-5-TR: F82 | ICD-11: 6A04 | HiTOP: Neurodevelopmental
Prevalence: ~5–6% school-age children (Rank #6; source: DSM-5-TR / Blank et al.)
Summary: Marked impairment in acquisition and execution of coordinated motor skills; heavily comorbid with ADHD and autism yet chronically under-recognized.

=== AGENT 5 COMPUTED ANALYTICS (EXACT — DO NOT CONTRADICT) ===
{"corpus_stats": {"total_papers": 288, "extracted_papers": 44, "extracted_full_text_count": 4, "full_text_count": 20, "abstract_only_count": 267, "metadata_only_count": 1, "full_text_pct": 6.9, "total_citations": 23964, "median_citations": 54.0, "median_sample_size": 298, "empirical_with_sample_n": 23, "year_min": 1995, "year_max": 2026, "unclassified_reference_edges": 301, "bps_framing_divergence": 51.8, "extracted_evidence_pyramid": {"qualitative": 7, "review_or_commentary": 4, "philosophical_conceptual": 2, "epidemiological_cohort": 11, "systematic_review": 8, "genetics_gwas": 2, "meta_analysis": 8, "rct": 2}}, "approach_counts_surveyed": {"biological": 152, "psychological": 68, "social": 59, "philosophical": 9}, "discipline_counts_surveyed": {"psychiatry": 78, "neuroscience": 67, "genetics": 6, "psychopharmacology": 1, "clinical_psychology": 17, "cognitive_psychology": 17, "developmental_psychology": 34, "epidemiology": 49, "public_health": 5, "sociology": 2, "anthropology": 3, "history_of_psychiatry": 0, "philosophy_of_psychiatry": 4, "phenomenology": 3, "bioethics_law": 0, "critical_psychiatry": 0, "lived_experience": 2}, "cross_discipline_cohesion_score": 74.3, "cross_discipline_resolved_links": 187, "approach_cohesion_score": 50.3, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.259, "neuroscience": 0.255, "genetics": 0.364, "cognitive_psychology": 0.2, "developmental_psychology": 0.625, "epidemiology": 0.125, "philosophy_of_psychiatry": 0.0, "lived_experience": 0.0}, "strongest_citation_bridges": [{"source_discipline": "neuroscience", "target_discipline": "developmental_psychology", "citation_share": 0.255, "count": 12}, {"source_discipline": "psychiatry", "target_discipline": "neuroscience", "citation_share": 0.222, "count": 12}, {"source_discipline": "neuroscience", "target_discipline": "psychiatry", "citation_share": 0.234, "count": 11}, {"source_discipline": "psychiatry", "target_discipline": "genetics", "citation_share": 0.185, "count": 10}, {"source_discipline": "psychiatry", "target_discipline": "developmental_psychology", "citation_share": 0.148, "count": 8}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 288 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"philosophical": 6, "social": 12, "biological": 11, "psychological": 15}, "bps_n_by_discipline": {"lived_experience": 1, "sociology": 2, "psychiatry": 5, "philosophy_of_psychiatry": 2, "anthropology": 2, "public_health": 4, "clinical_psychology": 7, "phenomenology": 3, "cognitive_psychology": 4, "neuroscience": 3, "developmental_psychology": 4, "genetics": 3, "epidemiology": 4}, "bps_n_by_era": {"2015–Present": 28, "2000–2014": 15, "Pre-2000": 1}, "bps_overall": {"bio": 0.457, "psycho": 0.313, "social": 0.23}, "bps_by_approach": {"biological": {"bio": 0.687, "psycho": 0.225, "social": 0.088}, "psychological": {"bio": 0.483, "psycho": 0.39, "social": 0.127}, "social": {"bio": 0.337, "psycho": 0.267, "social": 0.396}, "philosophical": {"bio": 0.205, "psycho": 0.377, "social": 0.418}}, "bps_by_discipline": {"lived_experience": {"bio": 0.1, "psycho": 0.35, "social": 0.55}, "sociology": {"bio": 0.125, "psycho": 0.25, "social": 0.625}, "psychiatry": {"bio": 0.56, "psycho": 0.306, "social": 0.134}, "philosophy_of_psychiatry": {"bio": 0.34, "psycho": 0.33, "social": 0.33}, "anthropology": {"bio": 0.225, "psycho": 0.35, "social": 0.425}, "public_health": {"bio": 0.288, "psycho": 0.3, "social": 0.412}, "clinical_psychology": {"bio": 0.421, "psycho": 0.436, "social": 0.143}, "phenomenology": {"bio": 0.15, "psycho": 0.417, "social": 0.433}, "cognitive_psychology": {"bio": 0.562, "psycho": 0.388, "social": 0.05}, "neuroscience": {"bio": 0.7, "psycho": 0.273, "social": 0.027}, "developmental_psychology": {"bio": 0.513, "psycho": 0.312, "social": 0.175}, "genetics": {"bio": 0.887, "psycho": 0.04, "social": 0.073}, "epidemiology": {"bio": 0.55, "psycho": 0.2, "social": 0.25}}, "bps_by_era": {"Pre-2000": {"bio": 0.34, "psycho": 0.33, "social": 0.33}, "2000–2014": {"bio": 0.491, "psycho": 0.283, "social": 0.226}, "2015–Present": {"bio": 0.443, "psycho": 0.329, "social": 0.228}}, "evidence_pyramid": {"review_or_commentary": 164, "epidemiological_cohort": 43, "meta_analysis": 16, "systematic_review": 21, "neuroimaging": 6, "rct": 12, "qualitative": 15, "genetics_gwas": 2, "historical": 4, "philosophical_conceptual": 5}, "weird_analysis": {"weird_pct": 89.8, "non_weird_pct": 10.2, "unknown_geo_count": 13, "known_geo_count": 275, "by_region": {"Western & Northern Europe": 120, "North America": 74, "Oceania": 35, "East & Southeast Asia": 15, "Southern & Eastern Europe": 11, "Middle East & North Africa": 10, "Latin America": 7, "Sub-Saharan Africa": 3}, "top_countries": [{"country": "GB", "count": 50}, {"country": "CA", "count": 45}, {"country": "AU", "count": 35}, {"country": "US", "count": 29}, {"country": "NL", "count": 20}, {"country": "SE", "count": 19}, {"country": "FR", "count": 14}, {"country": "IT", "count": 9}, {"country": "CN", "count": 9}, {"country": "BE", "count": 9}]}, "epistemic_distribution": {"active_debate": 16, "mainstream_consensus": 28}, "validity_index": 76.8, "controversy_index": 53.2, "literature_comorbidity_updates": [{"target_id": "specific_learning_disorder", "target_name": "Specific Learning Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-A1DFF66892"], "description": "Usually associated with dyslexia, DCD or attention deficit disorder; no rate given"}, {"target_id": "adhd", "target_name": "Attention-Deficit/Hyperactivity Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-BAD222A1D8"], "description": "Cohort was selected for ADHD with and without DCD, so no co-occurrence rate can be inferred"}]}

=== VERIFIED PAPER CATALOG & AGENT 3 EXTRACTIONS (CITE ONLY THESE EXACT [P-...] IDs) ===
[P-9ACA0F51E7] Radden, Jennifer (2019). "Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy)" — Stanford Encyclopedia of Philosophy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=full_text
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.34/0.33/0.33) | val=mixed_critical
  findings: (controversy_fault_lines) Terms for mental disorder and particular diagnostic labels are contested, and some question whether these mental differences are illnesses or disorders at all.; (historical_trajectory) DSM and ICD revisions of titles and terminology have often aimed solely at reducing negative and stigmatizing associations.
  quotes: "Controversy attaches to these terms, as it does to particular" (Contested terminology (general, not DCD-specific))
[P-BAD222A1D8] Rasmussen P, Gillberg C (2000). "Natural outcome of ADHD with developmental coordination disorder at age 22 years: a controlled, longitudinal, community-based stud" — Journal of the American Academy of Child and Adolescent Psyc | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=101 | bps=(0.50/0.25/0.25) | val=supportive
  findings: (historical_trajectory) At age 22, 58% of the childhood ADHD/DCD group had a poor outcome compared with 13% of the comparison group.; (treatment_landscape) The authors suggest screening in schools and clinics so that therapies can start early.
  quotes: "In the ADHD/DCD group 58% had a poor outcome compared with 13% in the comparison group" (Adult outcome)
[P-30BAFC5741] Lingam R, Hunt L et al. (2009). "Prevalence of developmental coordination disorder using the DSM-IV at 7 years of age: a UK population-based study" — Pediatrics | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=6990 | bps=(0.40/0.25/0.35) | val=supportive
  findings: (cross_cultural_demographic) Applying DSM-IV criteria to 6990 UK children with complete data gave a prevalence of 1.7% (119 children) at a mean age of 7.5 years; a further 222 had probable ; (nosology_heterogeneity) This prevalence is lower than in studies that did not account for the impact of poor coordination on daily living.; (biopsychosocial_balance) DCD risk was increased in families from lower socioeconomic backgrounds.
  quotes: "One hundred nineteen children met criteria for developmental coordination disorder, resulting in a prevalence of 17 of 1000 children at a mean age of 7.5 years " (Strict-criteria prevalence)
[P-958AB6634D] Bolk J, Farooqi A et al. (2018). "Developmental Coordination Disorder and Its Association With Developmental Comorbidities at 6.5 Years in Apparently Healthy Childr" — JAMA pediatrics | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=573 | bps=(0.80/0.10/0.10) | val=supportive
  findings: (biopsychosocial_balance) DCD was present in 37.1% (85/229) of extremely preterm children without neurodevelopmental disabilities versus 5.5% (19/344) of term-born controls (adjusted OR ; (interdisciplinary_interfaces) Preterm children with DCD had increased risk of behavioural, attentional and executive problems compared with term-born peers.
  quotes: "Developmental coordination disorder was present in 85 of 229 (37.1%) preterm children and in 19 of 344 controls (5.5%)" (Prevalence by gestation)
[P-6F6B40F68F] Missiuna C, Moll S et al. (2006). "Mysteries and mazes: parents' experiences of children with developmental coordination disorder" — Canadian journal of occupational therapy. Revue canadienne d | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only
  tier=active_debate | design=qualitative | n=13 | bps=(0.15/0.35/0.50) | val=not_addressed
  findings: (lived_experience_epistemic) In-depth interviews with 13 parents produced three themes: unravelling the mystery, negotiating the maze and parenting dilemmas.; (treatment_landscape) The authors stress occupational performance issues, facilitating parents' understanding, and early intervention.
  quotes: "the perspective of parents is often overlooked both in research and in practice." (Neglected parent perspective)
[P-E5AADDA953] Segal R, Mandich A et al. (2002). "Stigma and its management: a pilot study of parental perceptions of the experiences of children with developmental coordination di" — The American journal of occupational therapy : official publ | disc=Discipline.SOCIOLOGY (social) | depth=abstract_only
  tier=active_debate | design=qualitative | n=8 | bps=(0.15/0.25/0.60) | val=not_addressed
  findings: (lived_experience_epistemic) In a pilot interview study, 8 parents of 6 children with DCD believed that their children's impairments restrict participation in society.; (biopsychosocial_balance) Interactions between impairment and participation are interpreted in terms of stigma and its management.
  quotes: "The analysis revealed that the parents believed that their children's impairments restrict their participation in society." (Parent-reported participation restriction)
[P-868175B4C7] Straker LM, Campbell AC et al. (2011). "Rationale, design and methods for a randomised and controlled trial of the impact of virtual reality games on motor competence, ph" — BMC public health | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=mainstream_consensus | design=rct | n=None | bps=(0.50/0.30/0.20) | val=not_addressed
  findings: (treatment_landscape) This protocol describes a crossover randomised trial planning to recruit 30 children aged 10-12 with poor coordination to test active electronic games over 16-w; (biopsychosocial_balance) The rationale links impaired motor development to greater risk of obesity, musculoskeletal disorders, low social confidence and poor mental health.
  quotes: "Thirty children aged 10-12 years with poor motor coordination (≤ 15th percentile) will be recruited and randomised" (Planned, not achieved, sample)
[P-BD5CE36208] Hunt J, Zwicker JG et al. (2021). "Awareness and knowledge of developmental coordination disorder: A survey of caregivers, teachers, allied health professionals and " — Child: care, health and development | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=494 | bps=(0.20/0.35/0.45) | val=supportive
  findings: (interdisciplinary_interfaces) In a survey of 494 Australians, about half knew the term DCD and every stakeholder group was more familiar with dyspraxia.; (controversy_fault_lines) Fewer than 20% of the allied health and medical professionals who had identified or diagnosed DCD felt DSM-5 contained adequate information for diagnosis.; (lived_experience_epistemic) Only 16% of primary caregivers were confident that a physician would provide an accurate and timely diagnosis.
  quotes: "DCD and related terms were among the least known childhood disorders." (Low awareness) | "Every stakeholder group showed poor recognition of the social and psychological effects of DCD." (Psychosocial effects overlooked)
[P-7DFF9A642D] Zaguri-Vittenberg S, Weintraub N et al. (2024). ""It feels as though I need to exert more effort than others": the experience of daily participation of young adults with developme" — Disability and rehabilitation | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only
  tier=active_debate | design=qualitative | n=10 | bps=(0.15/0.45/0.40) | val=not_addressed
  findings: (lived_experience_epistemic) Ten young adults with DCD described some activities as giving pleasure while others required constant effort and caused stress and shame.; (biopsychosocial_balance) Participants perceived their social environment both as a source of criticism and as a source of support.
  quotes: "reveals the participants' dual perception of their environment - as a source of criticism as well as a source of support." (Dual role of social environment)
[P-ECDB382404] Li H, Ke X et al. (2024). "The prevalence of developmental coordination disorder in children: a systematic review and meta-analysis" — Frontiers in pediatrics | disc=Discipline.EPIDEMIOLOGY (social) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=31203 | bps=(0.50/0.20/0.30) | val=supportive
  findings: (cross_cultural_demographic) Pooling 18 papers (31,203 participants) gave a DCD prevalence of 5%: 7% (95% CI 4%-10%) in boys and 4% (95% CI 3%-7%) in girls.; (cross_cultural_demographic) Subgroup prevalence was 4% in Asia, 2% in Europe and 6% in North America.
  quotes: "The prevalence of children with DCD was found to be 5%." (Pooled prevalence)
[P-E0B3A3AE26] O'Dea Á, Stanley M et al. (2021). "Children and young people's experiences of living with developmental coordination disorder/dyspraxia: A systematic review and meta" — PloS one | disc=Discipline.ANTHROPOLOGY (social) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.10/0.35/0.55) | val=mixed_critical
  findings: (lived_experience_epistemic) A meta-ethnography of 15 studies found that children describe a mismatch between their abilities and performance norms, leading to negative self-appraisal, bull; (treatment_landscape) Service provision should address social and attitudinal environments, friendship, inclusion and stigma-based bullying, particularly in school.
  quotes: "The social and attitudinal environmental context of children and young people with DCD profoundly influences their experiences." (Social context)
[P-6701E400C8] Steenbergen B, Valtr L et al. (2024). "Awareness about developmental coordination disorder" — Frontiers in public health | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.35/0.25/0.40) | val=supportive
  findings: (interdisciplinary_interfaces) Despite a stated prevalence of 5-6%, little is known about DCD among professionals in child healthcare and education.; (lived_experience_epistemic) Parents have expressed frustration about the lack of awareness of DCD.
  quotes: "It is therefore surprising that so little is known about it among professionals in child healthcare and education." (Awareness gap)
[P-7F7790A63C] Walker E, Shaw SCK et al. (2021). "The experiences of foundation doctors with dyspraxia: a phenomenological study" — Advances in health sciences education : theory and practice | disc=Discipline.PHENOMENOLOGY (philosophical) | depth=abstract_only
  tier=active_debate | design=qualitative | n=3 | bps=(0.15/0.45/0.40) | val=mixed_critical
  findings: (lived_experience_epistemic) Three UK foundation doctors with dyspraxia saw it as a positive part of their identity, adopting a 'difference view'.; (controversy_fault_lines) Participants felt further education about dyspraxia is needed to change perceived stigma; doctors often mask difficulties through coping strategies.
  theories: Difference view of dyspraxia [heterodox_minority]: Dyspraxia is understood as a difference and a positive aspect of identity rather than a medical deficit.
  quotes: "Doctors with dyspraxia often mask their difficulties through sophisticated coping strategies." (Masking) | "believe that their dyspraxia was a positive aspect of their identity, adopting a "difference view"." (Difference view)
[P-384E52A012] Rebecca Murray, Cara E Staniforth et al. (2026). "‘The world is just so fast, and I’m not fast… it’s just really, really difficult to keep up’: A qualitative exploration of the liv" — PLoS ONE | disc=Discipline.LIVED_EXPERIENCE (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=10 | bps=(0.10/0.35/0.55) | val=not_addressed
  findings: (lived_experience_epistemic) Ten adults with DCD discussed care, education, employment and relationships and often felt isolated and misunderstood.; (treatment_landscape) The authors call for a lifespan approach.
  quotes: "They often felt isolated and misunderstood, and the authors call for a lifespan approach." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-A35FC49F7E] McAllum, Leanne Maria (2023). "The Lived Experience of Adults with Dyspraxia/DCD" — PhD thesis, Lincoln University | disc=Discipline.SOCIOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=qualitative | n=49 | bps=(0.10/0.25/0.65) | val=mixed_critical
  findings: (lived_experience_epistemic) Interviews with 23 people with dyspraxia and 26 medical and education professionals set lived experience against dominant biomedical conceptions.; (controversy_fault_lines) The thesis examines how institutions shape the identity of people with dyspraxia.
  quotes: "Sets lived experience against dominant biomedical conceptions and examines how institutions shape identity." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-7C30615EAA] Missiuna, Cheryl, Polatajko, Helene (1995). "Developmental Dyspraxia by Any Other Name: Are They All Just Clumsy Children?" — American Journal of Occupational Therapy | disc=Discipline.PHILOSOPHY_OF_PSYCHIATRY (philosophical) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=active_debate | design=philosophical_conceptual | n=None | bps=(0.34/0.33/0.33) | val=mixed_critical
  findings: (nosology_heterogeneity) The paper asks whether DCD, clumsiness, developmental dyspraxia and sensory integrative dysfunction are equivalent.; (controversy_fault_lines) Confusion across fields is attributed to the introduction of the DCD category.
  quotes: "Attributes confusion across fields to the introduction of the DCD category." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-90B089F56E] Eguia, K. F., Cheung, S. K. et al. (2025). "Children Suspected for Developmental Coordination Disorder in Hong Kong" — Disabilities | disc=Discipline.ANTHROPOLOGY (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=epidemiological_cohort | n=656 | bps=(0.35/0.35/0.30) | val=not_addressed
  findings: (cross_cultural_demographic) Parents of 656 children aged 5 to 12 across Hong Kong were surveyed with the DCDQ, adding East Asian evidence on motor, health, affective and cognitive outcomes
  quotes: "Surveyed parents of 656 children aged 5 to 12 across Hong Kong using the DCDQ." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
[P-4D509656E9]  (2026). "Bridging the Awareness Gap and Resource Needs Related to Developmental Coordination Disorder: Perspectives of Teachers and Parents" — Children (MDPI) | disc=Discipline.PUBLIC_HEALTH (social) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=epidemiological_cohort | n=None | bps=(0.10/0.30/0.60) | val=not_addressed
  findings: (interdisciplinary_interfaces) A cross-sectional online survey of teachers and parents identified teacher factors associated with DCD knowledge and with support needs.
[P-A1DFF66892] Asselborn T, Gargot T et al. (2018). "Automated human-level diagnosis of dysgraphia using a consumer tablet" — NPJ digital medicine | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=mainstream_consensus | design=review_or_commentary | n=298 | bps=(0.50/0.40/0.10) | val=not_addressed
  findings: (interdisciplinary_interfaces) Dysgraphia is described as usually associated with dyslexia, DCD (dyspraxia) or attention deficit disorder.; (evidence_quality_replication) In data from 298 children, 56 with dysgraphia, a tablet-based Random Forest classifier achieved 96.6% sensitivity and 99.2% specificity for dysgraphia, not DCD.
  quotes: "Our method achieved 96.6% sensibility and 99.2% specificity." (Classifier accuracy for dysgraphia, not DCD)
[P-B57EBF6107] Mentiplay BF, FitzGerald TL et al. (2019). "Do video game interventions improve motor outcomes in children with developmental coordination disorder? A systematic review using" — BMC pediatrics | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=full_text
  tier=active_debate | design=systematic_review | n=None | bps=(0.55/0.35/0.10) | val=not_addressed
  findings: (treatment_landscape) Fifteen articles, including eight randomised trials, gave mixed and conflicting evidence on video game interventions for motor outcomes.; (evidence_quality_replication) Evidence of effectiveness was limited by low sample sizes and low to moderate methodological quality.
  quotes: "Mixed effects of video game intervention on outcome were found, with conflicting evidence across studies." (Conflicting results)
[P-2FDCDCE5BD] Draghi TTG, Cavalcante Neto JL et al. (2020). "Symptoms of anxiety and depression in children with developmental coordination disorder: a systematic review" — Jornal de pediatria | disc=Discipline.PSYCHIATRY (biological) | depth=full_text
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.35/0.40/0.25) | val=supportive
  findings: (interdisciplinary_interfaces) All six included studies found more anxiety and depression symptoms in children with DCD than in typically developing peers, with medium effect sizes.; (evidence_quality_replication) Of 581 studies identified, six were included, all rated moderate to high quality.
  quotes: "Children with developmental coordination disorder are at higher risk of developing symptoms of anxiety and depression than their typically developing peers." (Internalizing risk)
[P-14E00247C7] Lichtenstein P, Carlström E et al. (2010). "The genetics of autism spectrum disorders and related neuropsychiatric disorders in childhood" — The American journal of psychiatry | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=10895 | bps=(0.85/0.05/0.10) | val=mixed_critical
  findings: (biopsychosocial_balance) Genetic effects accounted for 70% (95% CI 35-83) of variation in liability for DCD in Swedish 9- and 12-year-old twins (N=10,895).; (nosology_heterogeneity) Substantial proportions of the genetic variance for autism spectrum disorders were shared with ADHD, DCD and tic disorder, prompting caution about diagnostic en
  quotes: "Different neuropsychiatric disorders seem to have a common genetic etiology, suggesting caution in the use of diagnostic entities" (Caution about diagnostic entities)
[P-0DE0A6B52D] Wilson PH, Ruddock S et al. (2013). "Understanding performance deficits in developmental coordination disorder: a meta-analysis of recent research" — Developmental medicine and child neurology | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=6204 | bps=(0.65/0.33/0.02) | val=supportive
  findings: (validity_state_of_research) Meta-analysis of 129 studies (2797 children with DCD, 3407 typically developing; 1785 effect sizes) found a moderate to large generalized performance deficit.; (validity_state_of_research) The results suggest that disrupted predictive control of action may be fundamental in DCD.
  quotes: "The results suggest that the predictive control of action may be a fundamental disruption in DCD, along with the ability to develop stable coordination patterns" (Predictive control hypothesis)
[P-CAEAED9C85] Smits-Engelsman BC, Blank R et al. (2013). "Efficacy of interventions to improve motor performance in children with developmental coordination disorder: a combined systematic" — Developmental medicine and child neurology | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.60/0.35/0.05) | val=supportive
  findings: (treatment_landscape) Pooled effects were strong for task-oriented intervention (dw = 0.89) and physical/occupational therapies (dw = 0.83) and weak for process-oriented intervention; (controversy_fault_lines) Process-oriented approaches are not recommended for improving motor performance in DCD.; (treatment_landscape) Methylphenidate was studied in three studies (dw = 0.79), but evidence on chemical supplements is judged insufficient for a recommendation.
  quotes: "Process-oriented approaches are not recommended for improving motor performance in DCD, whereas the evidence for chemical supplements for children with DCD is c" (Treatment recommendation)
[P-3A18716C65] Zwicker JG, Harris SR et al. (2013). "Quality of life domains affected in children with developmental coordination disorder: a systematic review" — Child: care, health and development | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.35/0.35/0.30) | val=supportive
  findings: (evidence_quality_replication) Of 41 included articles, only one used a quality-of-life measure as an outcome, so quality of life in children with DCD remains largely unknown.; (biopsychosocial_balance) Most studies reported significantly poorer physical, psychological and social functioning in children with DCD than in peers.
  quotes: "Despite the impact of DCD on multiple domains, only one study used a QOL measure as an outcome." (Measurement gap) | "Most studies reported significantly poorer results in physical, psychological and social functioning in children with DCD compared with peers." (Multi-domain impact)
[P-DED390B36F] Edwards J, Berube M et al. (2011). "Developmental coordination disorder in school-aged children born very preterm and/or at very low birth weight: a systematic review" — Journal of developmental and behavioral pediatrics : JDBP | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.80/0.05/0.15) | val=supportive
  findings: (biopsychosocial_balance) Across 16 articles, DCD was more prevalent in very preterm and/or very low birth weight children than in full-term or normal birth weight controls.; (evidence_quality_replication) Mechanisms underlying DCD in the preterm population remain to be determined.
  quotes: "research should focus on determining the mechanisms underlying DCD in the preterm population." (Unknown mechanism)
[P-DE0AA6E355] Amanda Kirby, David Sugden (2007). "Children with developmental coordination disorders" — Journal of the Royal Society of Medicine | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only | [SCOUT_LANDMARK]
  tier=mainstream_consensus | design=review_or_commentary | n=None | bps=(0.45/0.30/0.25) | val=supportive
  findings: (historical_trajectory) DCD is presented as a long-recognised condition under a newer name.; (nosology_heterogeneity) The review outlines variation in the terms used for the condition and its effects on academic work and daily living.
[P-36ABBDC5BD] Wilson PH, Smits-Engelsman B et al. (2017). "Cognitive and neuroimaging findings in developmental coordination disorder: new insights from a systematic review of recent resear" — Developmental medicine and child neurology | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.70/0.27/0.03) | val=supportive
  findings: (validity_state_of_research) Across 106 studies, behavioural data showed deficits in anticipatory control of movement, basic processes of motor learning and cognitive control, often moderat; (biopsychosocial_balance) Fifteen neuroimaging studies reported reduced right medial orbitofrontal cortical thickness and altered activation across prefrontal, parietal and cerebellar ne
  quotes: "Importantly, however, performance issues in DCD were often shown to be moderated by task type and difficulty." (Task moderation)
[P-16CA829EAB] Strug LJ, Clarke T et al. (2009). "Centrotemporal sharp wave EEG trait in rolandic epilepsy maps to Elongator Protein Complex 4 (ELP4)" — European journal of human genetics : EJHG | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=mainstream_consensus | design=genetics_gwas | n=None | bps=(0.96/0.02/0.02) | val=not_addressed
  findings: (interdisciplinary_interfaces) Centrotemporal sharp waves in rolandic epilepsy were linked to 11p13 (HLOD 4.30) and fine-mapped to ELP4 variants; the trait is described as frequently observed; (evidence_quality_replication) The ELP4 finding concerns the rolandic epilepsy EEG trait, with a hypothesised non-coding mutation affecting neurodevelopment; it is not a test of DCD.
  quotes: "Here we report the first genome-wide linkage scan in RE for the EEG trait, centrotemporal sharp waves (CTS), with genome-wide linkage of CTS to 11p13 (HLOD 4.30" (Linkage result for epilepsy trait)
[P-35C4276D32] Cousins M, Smyth MM (2003). "Developmental coordination impairments in adulthood" — Human movement science | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=19 | bps=(0.60/0.35/0.05) | val=supportive
  findings: (historical_trajectory) Nineteen adults with diagnosed or self-reported DCD, compared with matched controls, performed more poorly as a group across all motor tasks.; (lived_experience_epistemic) Retained motor difficulties can exclude adults from important activities of daily living, and task measures classified drivers versus non-drivers.
  quotes: "Adults do retain motor difficulties and these can exclude them from important activities of daily living." (Adult persistence)
[P-DD6826B917] Missiuna C, Moll S et al. (2007). "A trajectory of troubles: parents' impressions of the impact of developmental coordination disorder" — Physical & occupational therapy in pediatrics | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=qualitative | n=13 | bps=(0.20/0.40/0.40) | val=supportive
  findings: (historical_trajectory) Parents of 13 children described a progression from motor and play concerns to self-care, academic and peer problems and then to self-esteem and emotional healt; (biopsychosocial_balance) The impact of DCD should be understood in relation to developmental age and environmental expectations.
  quotes: "Defining the developmental trajectory of children with DCD highlights the importance of understanding the impact of this disorder as it relates to developmental" (Developmental framing)
[P-23946AECC6] Smits-Engelsman B, Vinçon S et al. (2018). "Evaluating the evidence for motor-based interventions in developmental coordination disorder: A systematic review and meta-analysi" — Research in developmental disabilities | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.60/0.35/0.05) | val=supportive
  findings: (treatment_landscape) Across motor-based intervention studies the overall effect was large (Cohen's d 1.06) but the range was wide; 19 studies gave standardized motor outcomes.; (evidence_quality_replication) The authors urge caution because of varied methodological quality and large confidence intervals in some studies.
  quotes: "given the varied methodological quality and the large confidence intervals of some studies, the results should be interpreted with caution." (Caution on pooled effect)
[P-FAF18FF9B2] Miller LT, Polatajko HJ et al. (2001). "A pilot trial of a cognitive treatment for children with developmental coordination disorder" — Human movement science | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=rct | n=20 | bps=(0.20/0.65/0.15) | val=not_addressed
  findings: (treatment_landscape) In a pilot trial of 20 children, both treatments improved self-rated performance and satisfaction, with greater gains for CO-OP than for the contemporary treatm; (evidence_quality_replication) The authors state that replication is needed because there was no control group and the groups differed before treatment.
  quotes: "This outcome still needs replication as no control group was involved and because of the occurrence of pre-treatment differences between the CO-OP and CTA group" (Limits of the pilot)
[P-55DDD2022C] Yu JJ, Burnett AF et al. (2018). "Motor Skill Interventions in Children With Developmental Coordination Disorder: A Systematic Review and Meta-Analysis" — Archives of physical medicine and rehabilitation | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.50/0.40/0.10) | val=supportive
  findings: (treatment_landscape) Motor skill interventions showed a moderate immediate effect on motor performance (Hedges g = .63; 95% CI .31-.94); 66 studies were included, 18 of them eligibl; (treatment_landscape) Short-term effects were more robust with a large training dose and a high-frequency practice schedule.
  quotes: "These effects are more robust in interventions using a large training dose and a practicing schedule of high frequency." (Dose moderation)
[P-FBFF9B56AE] Gomez A, Sirigu A (2015). "Developmental coordination disorder: core sensori-motor deficits, neurobiology and etiology" — Neuropsychologia | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=review_or_commentary | n=None | bps=(0.75/0.20/0.05) | val=supportive
  findings: (validity_state_of_research) High-level sensorimotor deficits in DCD are probably multifactorial, involving predictive coding deficits and weaknesses in perceptual and sensory integration.; (biopsychosocial_balance) Environmental risk factors probably interplay with genetic factors that have not been sufficiently identified.
  quotes: "DCD has several environmental risk factors which probably interplay with genetic factors but those have not been sufficiently identified." (Unresolved etiology)
[P-2B1F1456F3] Subara-Zukic E, Cole MH et al. (2022). "Behavioral and Neuroimaging Research on Developmental Coordination Disorder (DCD): A Combined Systematic Review and Meta-Analysis " — Frontiers in psychology | disc=Discipline.NEUROSCIENCE (biological) | depth=abstract_only
  tier=active_debate | design=meta_analysis | n=None | bps=(0.75/0.22/0.03) | val=supportive
  findings: (validity_state_of_research) One hundred DCD-control comparison papers (1,374 effect sizes) showed the most profound deficits in areas including voluntary gaze control during movement, cogn; (controversy_fault_lines) The neurocognitive basis of DCD remains an issue of continued debate.
  quotes: "The neurocognitive basis of Developmental Coordination Disorder (DCD; or motor clumsiness) remains an issue of continued debate." (Ongoing debate)
[P-09946C900C] Verbecque E, Johnson C et al. (2021). "Balance control in individuals with developmental coordination disorder: A systematic review and meta-analysis" — Gait & posture | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=2255 | bps=(0.85/0.13/0.02) | val=supportive
  findings: (validity_state_of_research) Children with DCD scored significantly worse than typically developing peers on the Movement ABC balance subscale (mean SMD 1.63; 95% CI 1.30 to 1.97).; (evidence_quality_replication) The review covers 31 studies (1152 individuals with DCD, 1103 typically developing peers), of which 17 were meta-analysed; the authors call for longitudinal des
  quotes: "Children with DCD perform poorer on different domains of balance compared to TD peers." (Balance deficits)
[P-DAF4B34839] Wilson P, Ruddock S et al. (2020). "Cognitive and motor function in developmental coordination disorder" — Developmental medicine and child neurology | disc=Discipline.DEVELOPMENTAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=186 | bps=(0.50/0.45/0.05) | val=mixed_critical
  findings: (nosology_heterogeneity) Around half of children initially diagnosed with DCD had the same diagnosis at 2-year follow-up.; (validity_state_of_research) In 186 children, 52 with DCD, 41% of the DCD group had executive function deficits, and children with persisting DCD had lower executive function than typically
  quotes: "Around half of children initially diagnosed with developmental coordination disorder (DCD) had the same diagnosis at 2-year follow-up." (Diagnostic persistence)
[P-9432F0AC3C] Orifjon S, Jammatov J et al. (2023). "Translation and Adaptation of the Adult Developmental Coordination Disorder/Dyspraxia Checklist (ADC) into Asian Uzbekistan" — Sports (Basel, Switzerland) | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=epidemiological_cohort | n=301 | bps=(0.40/0.45/0.15) | val=supportive
  findings: (cross_cultural_demographic) In 301 Uzbek adults, the translated Adult DCD/Dyspraxia Checklist showed a one-factor structure with moderate psychometric properties.; (evidence_quality_replication) More studies are needed to confirm cut-off scores for the Uzbek version.
  quotes: "In the Uzbek version, a one-factor structure was identified, and moderated psychometric properties were found" (Factor structure)
[P-A533F37BB1] Lachambre C, Proteau-Lemieux M et al. (2021). "Attentional and executive functions in children and adolescents with developmental coordination disorder and the influence of como" — PloS one | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=mainstream_consensus | design=systematic_review | n=None | bps=(0.45/0.50/0.05) | val=supportive
  findings: (validity_state_of_research) A review of 41 studies reports weaknesses in inhibitory control, working memory, planning, nonverbal fluency and general executive functioning in children with ; (nosology_heterogeneity) Comorbid disorders seemingly contribute to the verbal working memory findings.
  quotes: "The presence of comorbid disorders seemingly contributes to the verbal working memory difficulties findings." (Comorbidity influence)
[P-86E70E5A55] Fogel Y, Stuart N et al. (2023). "Relationships between motor skills and executive functions in developmental coordination disorder (DCD): A systematic review" — Scandinavian journal of occupational therapy | disc=Discipline.COGNITIVE_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=systematic_review | n=None | bps=(0.45/0.50/0.05) | val=not_addressed
  findings: (evidence_quality_replication) Of 30,808 articles screened, eleven met criteria; nine studies showed weak to strong correlations between aspects of motor skills and executive functions.; (interdisciplinary_interfaces) The authors conclude that limited evidence supports the relationship between motor skills and executive functions in DCD.
  quotes: "Limited evidence supports the relationships between motor skills and EFs among individuals with DCD." (Limited evidence)
[P-587DC76DD6] Mountford HS, Hill A et al. (2021). "Genome-Wide Association Study of Motor Coordination" — Frontiers in human neuroscience | disc=Discipline.GENETICS (biological) | depth=abstract_only
  tier=mainstream_consensus | design=genetics_gwas | n=4542 | bps=(0.85/0.05/0.10) | val=supportive
  findings: (biopsychosocial_balance) The first GWAS of motor coordination (N = 4542) found no SNP at genome-wide significance; 59 SNPs showed suggestive associations.; (evidence_quality_replication) Five preliminary candidate genes, including IQSEC1, were identified, and the authors state that further validation is essential.
  quotes: "No single nucleotide polymorphisms (SNPs) met the threshold for genome-wide significance, however, 59 SNPs showed suggestive associations." (Null at genome-wide threshold)
[P-525C9584B5] Apperly IA, Lee R et al. (2024). "A transdiagnostic approach to neurodiversity in a representative population sample: The N+ 4 model" — JCPP advances | disc=Discipline.CLINICAL_PSYCHOLOGY (psychological) | depth=abstract_only
  tier=active_debate | design=epidemiological_cohort | n=995 | bps=(0.40/0.45/0.15) | val=mixed_critical
  findings: (nosology_heterogeneity) In a representative UK sample of 995 adults, neurodiversity traits, including DCD/dyspraxia traits, were best explained by a bifactor model with one general N f; (controversy_fault_lines) The neurodiversity concept is presented as drawing on research, practice and lived experience to suggest new ways of thinking about neurodevelopmental condition
  theories: N+4 transdiagnostic model of neurodiversity [active_debate]: Neurodevelopmental traits share one general factor plus four condition-specific factors across the population.
  quotes: "neurodiversity characteristics were best explained using a bifactor model with one general "N" factor and four condition-specific factors." (Bifactor structure)
[P-66D8DF00EB] Gao J, Yang Y et al. (2025). "Motor-Based Interventions in Children with Developmental Coordination Disorder: A Systematic Review and Meta-analysis of Randomise" — Sports medicine - open | disc=Discipline.PSYCHIATRY (biological) | depth=abstract_only
  tier=mainstream_consensus | design=meta_analysis | n=None | bps=(0.55/0.35/0.10) | val=supportive
  findings: (treatment_landscape) Across 32 randomised trials, motor-based interventions improved overall motor skills (g = 1.00; 95% CI 0.48 to 1.52).; (treatment_landscape) No improvement was observed in participation, and effects on psychosocial outcomes were not statistically significant.; (evidence_quality_replication) Effects of process-oriented strategies on motor skills and activity performance remain inconclusive because few studies were included.
  quotes: "no improvements were observed in children's participation levels, and no statistically significant effects were observed on psychosocial outcomes." (Limited transfer)
[P-DB7DCF2FA6] Wilson, B. N., Neil, K. et al. (2012). "Awareness and knowledge of developmental co-ordination disorder among physicians, teachers and parents" — Child: Care, Health and Development | disc=public_health (social) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Among 1,297 parents, teachers and physicians, knowledge of the social, emotional and physical effects was limited. Describes diagnosis as a long and frustrating path for families.
[P-D8A19CF1A4] Hill, Elisabeth, Barnett, Anna (2011). "Movement difficulties in children" — The Psychologist | disc=developmental_psychology (psychological) | depth=abstract_only | [SCOUT_LANDMARK]
  abstract: Uses a 12-year-old's case to explain DCD and its assessment. Notes that test choice reflects the assessor's training and perspective.
