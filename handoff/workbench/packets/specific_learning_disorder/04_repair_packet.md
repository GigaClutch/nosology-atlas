# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`specific_learning_disorder`)
- **Assigned Agent:** `claude`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/specific_learning_disorder/04_hub_revised.json`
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
      "claim": "Dyslexia prevalence pools at 7.10% (95% CI 6.27–7.97%) in primary school children [P-FCABD43310]",
      "cited_paper_id": "P-FCABD43310",
      "verdict": "supported",
      "note": "Estimate, interval and population match the digest finding and its verbatim quote. The overview also carries the paper's warning about small samples and diverse operational definitions."
    },
    {
      "module_id": "lived_experience_epistemic",
      "claim": "People with dyslexia describe disclosure, stigma and discrimination as central to the condition [P-F5E15A6689].",
      "cited_paper_id": "P-F5E15A6689",
      "verdict": "unsupported",
      "note": "The digest reports only what the analysis focused on (labelling, disclosure, discrimination, stigma), not any result or that participants called these themes central. The draft also omits that 22 of the 29 participants were selected for current or past depressive disorder, which limits generalisation about stigma."
    },
    {
      "module_id": "interdisciplinary_interfaces",
      "claim": "ADHD is the clearest clinical interface: ADHD with executive function deficits was associated with more grade retention and lower achievement in a sample of 259 children with and 222 without ADHD [P-53B18EDA06].",
      "cited_paper_id": "P-53B18EDA06",
      "verdict": "overstated",
      "note": "Sample sizes are right, but the comparator (ADHD alone) is dropped. The association held after accounting for learning disabilities, so it describes an ADHD effect separate from SLD and does not measure an SLD-ADHD interface; the analytics give no co-occurrence rate or odds ratio."
    },
    {
      "module_id": "mainstream_vs_fringe",
      "claim": "This is the mainstream position; a 50-year review adopts it while describing the disabilities as spectrum disorders [P-58C73A4460].",
      "cited_paper_id": "P-58C73A4460",
      "verdict": "overstated",
      "note": "The digest supports the spectrum framing, the 5-15% range and the DSM history. It does not say the review adopts the 'unexpected impairment despite adequate intelligence, motivation and schooling' model, which comes from the 1998 dyslexia paper P-550F506EC2."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "Across 42 randomised and quasi-experimental mathematics interventions, explicit instruction and teaching heuristics gave important gains, whereas student feedback with goal-setting and within-class peer-assisted learning did not yield significant mean effects [P-C87D04E6B5].",
      "cited_paper_id": "P-C87D04E6B5",
      "verdict": "supported",
      "note": "Study count, designs, the two strongest components and the two non-significant ones all match. The draft leaves out the reported range of significant effects (0.21 to 1.56), and the evidence covers mathematics only."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "Shifrer and colleagues found that socioeconomic differences entirely accounted for African American and Hispanic disproportionality in identification, while males and language minorities remained more likely to be identified [P-012CDF17F7].",
      "cited_paper_id": "P-012CDF17F7",
      "verdict": "supported",
      "note": "Both halves match the digest. The supporting text is a scout-written summary, not the authors' wording, so the strong word 'entirely' should be checked against the paper."
    },
    {
      "module_id": "historical_trajectory",
      "claim": "British recognition also depended on an organised campaign beginning in 1962 [P-758EB091C0].",
      "cited_paper_id": "P-758EB091C0",
      "verdict": "partially_supported",
      "note": "The digest says the paper charts a campaign from 1962 and the organisations that established dyslexia in public life. 'Depended on' is a stronger causal claim than that, and the contrast 'as well as a scientific one' in the history perspective is not in the digest."
    },
    {
      "module_id": "nosology_heterogeneity",
      "claim": "number-sense precision separated mathematical learning disability from low achievement in one small study [P-57A549598D]",
      "cited_paper_id": "P-57A549598D",
      "verdict": "supported",
      "note": "Matches the finding that the learning-disability group had poorer precision than low achievers. The draft states elsewhere that only ten of 71 students met criteria and that high-poverty schools were excluded, and it sets the result against the working-memory account in P-F8B939BB51."
    }
  ],
  "disciplinary_balance_score": 80,
  "disciplinary_balance_note": "All four approaches are heard, the per-discipline counts match the analytics, and gaps in law, anthropology, public health and psychopharmacology are disclosed. The draft is weaker on its own evidence base: phenomenology (4 surveyed, 2 extracted) has no perspective and no gap notice, and about ten of the 44 extracted papers carry no finding on SLD yet feed every biopsychosocial percentage.",
  "fringe_fairness_score": 87,
  "fringe_fairness_note": "Critiques of dyslexia are stated charitably, labelled heterodox and separated from the promotional virtual-reality review, with no false equivalence. The mainstream side is slightly inflated where reviews are said to adopt or keep a position that the digest does not report.",
  "tier_consistency_score": 78,
  "tier_consistency_note": "Figures, tiers and denominators agree across overview, takeaways and perspectives, and I found no metric that departs from the analytics. Consistency slips where prose goes beyond the digest (P-F5E15A6689, P-53B18EDA06, P-58C73A4460) and where conflicting evidence on sex ratios and on race is placed side by side without saying that it conflicts.",
  "flagged_caveats": [
    "Unsupported claim, lived_experience perspective. Replace 'People with dyslexia describe disclosure, stigma and discrimination as central to the condition [P-F5E15A6689].' with 'One interpretative phenomenological study examined labelling, disclosure, discrimination and stigma in 29 dyslexic adults, 22 of whom had current or past depressive disorder; the text available does not report its results [P-F5E15A6689].'",
    "Overstated claim, interdisciplinary_interfaces. Replace 'ADHD is the clearest clinical interface: ADHD with executive function deficits was associated with more grade retention and lower achievement in a sample of 259 children with and 222 without ADHD [P-53B18EDA06].' with 'ADHD is a recognised comorbidity, but no co-occurrence rate was extracted. In a study of 259 children with and 222 without ADHD, those with ADHD plus executive function deficits had more grade retention and lower achievement than those with ADHD alone, even after accounting for learning disabilities and IQ, so this is an ADHD finding and not a measure of SLD [P-53B18EDA06].'",
    "Overstated claim, Neurodevelopmental medical model theory. Replace 'This is the mainstream position; a 50-year review adopts it while describing the disabilities as spectrum disorders [P-58C73A4460].' with 'A medical framing is mainstream in this corpus, but a 50-year review describes these disabilities as spectrum disorders, and the text available does not show that it adopts the unexpected-impairment definition [P-58C73A4460].' The same theory's core claim should say that P-550F506EC2 defines dyslexia only, not writing or mathematics disorders.",
    "Partially supported claim, historical_trajectory. Replace 'British recognition also depended on an organised campaign beginning in 1962 [P-758EB091C0].' with 'Historical work charts an organised British campaign for recognition from 1962 [P-758EB091C0].' In the history perspective, drop 'as well as a scientific one'.",
    "Evidence base: about ten of the 44 extracted papers do not report on SLD (P-F999483550, P-4FAEACB043, P-F29BC803D5, P-EBD43F35EC, P-BA48F36D04, P-42BB3BACE1, P-7C40EB746B, P-5BCD9B1972, P-A38231CA4D, and title-only P-582D1D27E8). They are included in the 25.7/34.1/40.2 split and in the median sample size of 71; add this beside the BPS figures and in evidence_quality_replication. The overview's 'several' understates it.",
    "Unreconciled sex differences: P-FCABD43310 reports higher dyslexia prevalence in boys (9.22% v 4.66%), while P-DC14132EC7 found no gender difference in isolated reading problems. The draft never states the second result; add it to cross_cultural_demographic or the epidemiology perspective.",
    "Treatment evidence covers mathematics instruction and classroom placement only. The draft should say that no reading or writing intervention study was extracted, since dyslexia dominates the rest of the hub.",
    "Cognitive psychology is called citation-isolated, but the analytics also show it as the target of the strongest bridges from developmental psychology, epidemiology and psychiatry. It is heavily cited by others while citing mostly itself (0.778); the draft gives only the first half.",
    "The last sentence of the Lexism comparison (reviews 'continuing to treat SLD as a genuine learning difficulty') is not a finding reported for P-B1E390C7CD, and one review does not support the plural 'Mainstream reviews'."
  ],
  "limitations": [
    "Digest entries for the scouted papers rest on scout-written summaries, not the authors' abstracts, so claims citing them were checked only against a second-hand description.",
    "Only 5 of the 44 extracted papers were read in full text, and P-EE61767C5A and P-AB3BA814A7 are citation-level only.",
    "P-4C783FB505 was not deep-extracted; the neural-difference-by-script claims rest on one two-sentence summary.",
    "88.3% of papers with known geography are from WEIRD institutions, and no bioethics or law paper is present.",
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
  "overview_md": "Specific Learning Disorder (SLD) is a well-populated but contested field. This review surveyed 297 papers and deep-extracted 44; the corpus-derived Validity Index is 59.7 and the corpus-derived Controversy Index is 83.7, both descriptions of this literature rather than measurements of biological truth. Prevalence is best described for reading: a meta-analysis pooled developmental dyslexia at 7.10% of primary school children (95% CI 6.27–7.97%), while warning of small samples and diverse operational definitions [P-FCABD43310]. A 50-year review describes reading, mathematics and writing disabilities as spectrum disorders, each occurring in about 5–15% of school-aged children [P-58C73A4460].\n\nThe central validity question is where ordinary variation ends and disorder begins. Quantitative genetic work suggests that the genes involved are largely those behind normal variation in learning ability, and that they overlap across disabilities [P-12E396712A]. A genome-wide study found 42 significant loci for dyslexia, although its cases were adults self-reporting a diagnosis [P-B543DF4BEF]. In a representative sample of 1,633 children, combined learning disorders were as frequent as isolated ones [P-DC14132EC7]. By contrast, one study of 71 ninth-graders reported a number-sense deficit specific to mathematical learning disability, resting on ten affected students [P-57A549598D].\n\nAcross the 44 deep-extracted papers, the mean framing is 25.7% biological, 34.1% psychological and 40.2% social. That average hides a divide: the 7 biological-approach papers average 78.6% biological, while the 10 philosophical and critical papers average 67.5% social. Citation links are uneven too, with an Interdisciplinary Cohesion score of 64.5 and cognitive psychology flagged as citation-isolated. Sociological work asks who gets identified. One analysis attributes African American and Hispanic disproportionality entirely to socioeconomic differences [P-012CDF17F7]; a critical essay argues that the label has worked as a privileged category for the White middle class [P-C63F3D6795].\n\nMainstream and heterodox positions are both represented. Shaywitz places dyslexia, defined as an unexpected difficulty in reading, within a traditional medical framework [P-550F506EC2]. Gibbs and Elliott call it a category without scientific basis or value for intervention [P-153ECCA1A6], and Collinson rejects the concept while affirming dyslexics as a socially constructed group [P-C76887A4F6]. Historical research shows that such doubts date from the nineteenth century [P-8AAAE21981]. Adults with dyslexia, meanwhile, describe workplace discrimination that persists despite legal duties [P-7B30F513A2].\n\nTwo limits qualify everything above. Among the 274 papers with known geography, 88.3% come from WEIRD institutions, although a neuroimaging report links impaired Chinese reading to a different brain region from that reported for alphabetic scripts [P-4C783FB505]. And several extracted papers use \"learning disability\" in the UK sense of intellectual disability, so they bear only indirectly on SLD [P-F999483550] [P-4FAEACB043].",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "The corpus-derived Validity Index is 59.7, reflecting solid descriptive evidence but unsettled boundaries. Dyslexia prevalence pools at 7.10% (95% CI 6.27–7.97%) in primary school children [P-FCABD43310], yet quantitative genetic research suggests common learning disabilities share most of their genes with normal variation in learning ability [P-12E396712A]. DSM-5 places dysgraphia under the SLD category without defining it as a separate disorder [P-8E1BC408CE].",
      "citations": [
        "P-FCABD43310",
        "P-12E396712A",
        "P-8E1BC408CE"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "The corpus-derived Controversy Index is 83.7. The sharpest dispute is over whether dyslexia is a real kind: critics call it a socially constructed category lacking scientific basis [P-153ECCA1A6], while Anastasiou lists social constructionism and cognitive relativism among the external challenges to a scientific approach to the field [P-47BD480655]. A second dispute concerns race and class, with Blanchett arguing that the label has served as a privileged one for the White middle class [P-C63F3D6795].",
      "citations": [
        "P-153ECCA1A6",
        "P-47BD480655",
        "P-C63F3D6795"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "Over the 44 deep-extracted papers, framing averages 25.7% biological, 34.1% psychological and 40.2% social; the mix reflects which papers were chosen for extraction, not the causes of SLD. Shaywitz argues that epidemiology, neurobiology, genetics and cognitive research let physicians treat dyslexia within a medical framework [P-550F506EC2]. A systematic review of stigma instead notes that the label itself can lower teachers' and parents' educational expectations [P-B1E390C7CD].",
      "citations": [
        "P-550F506EC2",
        "P-B1E390C7CD"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "Dyslexia has been traced from Victorian 'word-blindness' to global recognition through scientists, teachers and campaigners [P-F84C85B21F], with doubts about the term present from its nineteenth-century identification [P-8AAAE21981]. British recognition also depended on an organised campaign beginning in 1962 [P-758EB091C0]. In the DSM line, DSM-III (1980) separated academic skill disorders from ADHD, DSM-IV (1994) differentiated reading, mathematics and written expression, and DSM-5 merged them [P-58C73A4460].",
      "citations": [
        "P-F84C85B21F",
        "P-8AAAE21981",
        "P-758EB091C0",
        "P-58C73A4460"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "Interdisciplinary Cohesion is 64.5, but cohesion between the four broad approaches is lower at 48.7, and cognitive psychology is flagged as isolated. ADHD is the clearest clinical interface: ADHD with executive function deficits was associated with more grade retention and lower achievement in a sample of 259 children with and 222 without ADHD [P-53B18EDA06]. Terminology is a barrier in its own right, since UK 'learning disability' papers usually concern intellectual disability, as in a chromosomal microarray study [P-F999483550].",
      "citations": [
        "P-53B18EDA06",
        "P-F999483550"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 22 were coded mainstream consensus, 17 active debate, 3 heterodox minority and 2 historical; none was coded fringe. The heterodox entries are quite different in kind: two are conceptual critiques of dyslexia as a category [P-153ECCA1A6] [P-C76887A4F6]. The third is a review promoting virtual-reality hypnosis, neurolinguistic programming and subliminal training, whose broad claims should not be read as established treatment [P-DC79EABAEA].",
      "citations": [
        "P-153ECCA1A6",
        "P-C76887A4F6",
        "P-DC79EABAEA"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "Combined learning disorders were as frequent as isolated ones among 1,633 children, even with stricter cut-offs [P-DC14132EC7], consistent with genetic findings of overlap across disabilities [P-12E396712A]. Yet the domains are not interchangeable: number-sense precision separated mathematical learning disability from low achievement in one small study [P-57A549598D], while definitions of dysgraphia vary with the proposed motor, spatial or linguistic mechanism [P-8E1BC408CE].",
      "citations": [
        "P-DC14132EC7",
        "P-12E396712A",
        "P-57A549598D",
        "P-8E1BC408CE"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "Only 5 of the 44 deep-extracted papers were read in full text, and only 13 report a usable sample size (median 71). Pooled dyslexia prevalence rests largely on small studies with diverse definitions [P-FCABD43310], and an early MRI study compared just 9 people with dyslexia, 10 relatives and 12 controls [P-56015C3626]. The largest genetic study gains power from 51,800 cases but depends on self-reported diagnosis [P-B543DF4BEF].",
      "citations": [
        "P-FCABD43310",
        "P-56015C3626",
        "P-B543DF4BEF"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "The best-supported interventions here are educational. Across 42 randomised and quasi-experimental mathematics interventions, explicit instruction and teaching heuristics gave important gains, whereas student feedback with goal-setting and within-class peer-assisted learning did not yield significant mean effects [P-C87D04E6B5]. A two-school comparison favoured inclusive classrooms over pullout programmes on grades, but it was not described as randomised [P-DF316286B7]; no drug trial for SLD appears among the extracted papers.",
      "citations": [
        "P-C87D04E6B5",
        "P-DF316286B7"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "Among the 274 papers with known geography, 88.3% are from WEIRD institutions. Pooled dyslexia prevalence was higher in boys (9.22%) than girls (4.66%) and did not differ significantly between alphabetic (7.26%) and logographic (6.97%) scripts [P-FCABD43310], although the neural pattern of impaired reading may differ by script [P-4C783FB505]. Shifrer and colleagues found that socioeconomic differences entirely accounted for African American and Hispanic disproportionality in identification, while males and language minorities remained more likely to be identified [P-012CDF17F7].",
      "citations": [
        "P-FCABD43310",
        "P-4C783FB505",
        "P-012CDF17F7"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "Greater stigma correlated with lower self-esteem across nine effect sizes (r = -.39, p = .002), a correlation that does not establish direction [P-B1E390C7CD]. Interviews with 15 adults describe continuing workplace discrimination despite a legal duty to make adjustments [P-7B30F513A2], and preferences about labels are shaped by experiences of stigma and misrecognition [P-96B43C68DE]. Only 3 of the 44 deep-extracted papers come from the lived-experience discipline.",
      "citations": [
        "P-B1E390C7CD",
        "P-7B30F513A2",
        "P-96B43C68DE"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry treats SLD as a neurodevelopmental diagnosis; Shaywitz's classic account defines dyslexia as unexpected reading difficulty despite adequate intelligence, motivation and schooling [P-550F506EC2]. It sets the condition within a medical framework. (98 surveyed; 2 deep-extracted: 52.5% bio, 35.0% psycho, 12.5% social.)",
      "primary_methods": "Diagnostic criteria, clinical reviews and descriptions of co-occurring illness.",
      "blind_spots": "'Unexpected' presupposes a judgement about what schooling and ability should produce, which the clinic cannot test alone. One of the two extracted papers concerns depression in people with autism and learning disability in the broader UK sense, not SLD [P-F29BC803D5].",
      "key_citations": [
        "P-550F506EC2",
        "P-F29BC803D5"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience looks for structural or functional brain differences behind reading failure, such as the planar asymmetries reported in a small MRI study of dyslexia [P-56015C3626]. Cross-script imaging complicates a single-signature view by tying the affected region to the writing system [P-4C783FB505]. (33 surveyed; 2 deep-extracted: 92.5% bio, 7.5% psycho, 0.0% social.)",
      "primary_methods": "Structural MRI and functional imaging, usually comparing small groups.",
      "blind_spots": "Group differences cannot show whether anatomy causes poor reading or how schooling contributes. The two deep-extracted papers date from 1986 and 1993, so they do not represent current imaging.",
      "key_citations": [
        "P-56015C3626",
        "P-4C783FB505"
      ]
    },
    {
      "discipline": "genetics",
      "framing": "Genetics sees learning disabilities as largely the low end of continuous traits influenced by 'generalist' genes [P-12E396712A]. Large-scale association work identified 42 loci for self-reported dyslexia, 27 of them not previously tied to cognitive traits [P-B543DF4BEF]. (19 surveyed; 3 deep-extracted: 86.7% bio, 9.3% psycho, 4.0% social.)",
      "primary_methods": "Quantitative genetics, genome-wide association and chromosomal microarray.",
      "blind_spots": "A diagnosis reported by the participant also reflects who had access to assessment, which genotyping cannot reveal. One extracted paper concerns learning disability in the UK sense rather than SLD [P-F999483550].",
      "key_citations": [
        "P-12E396712A",
        "P-B543DF4BEF",
        "P-F999483550"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology studies the emotional, social and instructional side of learning difficulties, finding raised internalising (g = 0.36) and externalising problems (g = 0.42) in children with language and learning disorders [P-B84EC22EA0]. It also tests which components of teaching help [P-C87D04E6B5]. (13 surveyed; 5 deep-extracted: 15.0% bio, 61.0% psycho, 24.0% social.)",
      "primary_methods": "Meta-analysis, rating scales and controlled intervention studies.",
      "blind_spots": "Averaged effects say little about classroom resources or who is referred. Evidence on self-concept and socioeconomic status was inconclusive in the co-occurrence meta-analysis [P-B84EC22EA0].",
      "key_citations": [
        "P-B84EC22EA0",
        "P-C87D04E6B5"
      ]
    },
    {
      "discipline": "cognitive_psychology",
      "framing": "Cognitive psychology locates SLD in specific academic skills and the processes beneath them, describing reading, mathematics and writing disabilities as spectrum disorders [P-58C73A4460]. Working memory and mathematical anxiety are named as contributors to dyscalculia [P-372A2EBB83]. (22 surveyed; 5 deep-extracted: 23.8% bio, 55.6% psycho, 20.6% social.)",
      "primary_methods": "Cognitive testing, skill-based reviews and classroom-linked models.",
      "blind_spots": "The field is citation-isolated in this corpus, so debates about labelling and inequality may not reach it. Two of its extracted papers add little on SLD: one covers simulation in higher education [P-7C40EB746B] and one was available by title only.",
      "key_citations": [
        "P-58C73A4460",
        "P-372A2EBB83",
        "P-7C40EB746B"
      ]
    },
    {
      "discipline": "developmental_psychology",
      "framing": "Developmental psychology asks how learning difficulties emerge and whether they differ from ordinary low achievement. Findings point both to a specific number-sense deficit [P-57A549598D] and to deficits partly or fully mediated by working memory or processing speed [P-F8B939BB51]. (24 surveyed; 4 deep-extracted: 36.2% bio, 52.5% psycho, 11.3% social.)",
      "primary_methods": "School-age cohorts and cognitive task batteries with achievement cut-offs.",
      "blind_spots": "Percentile cut-offs create the group being explained, and affected groups were small (10 and 15 children). Excluding high-poverty schools, as one study did, hides the setting where need may be greatest [P-57A549598D].",
      "key_citations": [
        "P-57A549598D",
        "P-F8B939BB51"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology treats SLD as a countable condition whose frequency depends on definition and domain. It reports pooled dyslexia prevalence of 7.10% [P-FCABD43310] and gender patterns that vary by skill, with more boys showing spelling deficits and more girls arithmetic deficits [P-DC14132EC7]. (46 surveyed; 2 deep-extracted: 35.0% bio, 50.0% psycho, 15.0% social.)",
      "primary_methods": "Representative school samples, prevalence surveys and meta-analysis.",
      "blind_spots": "Counting requires a fixed cut-off, so the arbitrariness of that threshold is easily forgotten. Prevalence figures do not show whether identified children were well taught.",
      "key_citations": [
        "P-FCABD43310",
        "P-DC14132EC7"
      ]
    },
    {
      "discipline": "sociology",
      "framing": "Sociology examines how schools allocate the label and with what effects, reading it through educational stratification and the sociology of diagnosis [P-73DDF3DE2F]. Socioeconomic status explained African American and Hispanic disproportionality in one analysis [P-012CDF17F7]. (10 surveyed; 7 deep-extracted: 1.4% bio, 19.3% psycho, 79.3% social.)",
      "primary_methods": "Secondary analysis of school data, evidence reviews of stigma and theoretical critique.",
      "blind_spots": "Attention to labelling can leave the child's actual reading or number difficulty underdescribed. Two key constructionist papers were available only at citation level, so their arguments could not be checked [P-EE61767C5A] [P-AB3BA814A7].",
      "key_citations": [
        "P-73DDF3DE2F",
        "P-012CDF17F7",
        "P-EE61767C5A",
        "P-AB3BA814A7"
      ]
    },
    {
      "discipline": "history_of_psychiatry",
      "framing": "Historians show dyslexia as a concept made by scientists, teachers and campaigners together [P-F84C85B21F]. Kirby stresses that recognition in Britain was a political campaign as well as a scientific one [P-758EB091C0]. (4 surveyed; 3 deep-extracted: 20.0% bio, 26.7% psycho, 53.3% social.)",
      "primary_methods": "Archival research and conceptual history.",
      "blind_spots": "A history of contested recognition does not settle whether the category is valid. All three extracted works involve the same author and centre on dyslexia, leaving mathematics and writing disorders without a history here.",
      "key_citations": [
        "P-F84C85B21F",
        "P-758EB091C0"
      ]
    },
    {
      "discipline": "philosophy_of_psychiatry",
      "framing": "Philosophers ask what it means to say that a learning disorder is 'constructed'. Collinson rejects dyslexia as a concept in favour of 'Lexism' [P-C76887A4F6], whereas Anastasiou defends a scientific approach against constructionism [P-47BD480655]. (9 surveyed; 3 deep-extracted: 16.7% bio, 21.7% psycho, 61.6% social.)",
      "primary_methods": "Conceptual analysis, ordinary language philosophy and thought experiments.",
      "blind_spots": "Arguments about the concept rarely engage with prevalence or intervention data. General work on social construction supplies tools but does not address SLD in the text available [P-5BCD9B1972].",
      "key_citations": [
        "P-C76887A4F6",
        "P-47BD480655",
        "P-5BCD9B1972"
      ]
    },
    {
      "discipline": "critical_psychiatry",
      "framing": "Critical scholars question whom the category serves. Gibbs and Elliott argue it neither explains reading failure nor guides intervention [P-153ECCA1A6], and Blanchett argues it has privileged White middle-class students [P-C63F3D6795]. (3 surveyed; 2 deep-extracted: 5.0% bio, 20.0% psycho, 75.0% social.)",
      "primary_methods": "Conceptual critique and analysis of race, class and policy.",
      "blind_spots": "Critique of the label can understate the practical access it brings. With only two extracted papers, this perspective is thinly sampled.",
      "key_citations": [
        "P-153ECCA1A6",
        "P-C63F3D6795"
      ]
    },
    {
      "discipline": "lived_experience",
      "framing": "People with dyslexia describe disclosure, stigma and discrimination as central to the condition [P-F5E15A6689]. Their views of terminology follow from those experiences rather than from test scores alone [P-96B43C68DE]. (7 surveyed; 3 deep-extracted: 5.0% bio, 28.3% psycho, 66.7% social.)",
      "primary_methods": "Biographical interviews and interpretative phenomenological analysis.",
      "blind_spots": "Samples are small and concern dyslexic adults, so children and people with dyscalculia or writing difficulties are missing. The wider corpus also has gaps: no bioethics or law paper, one in anthropology and two each in public health and psychopharmacology.",
      "key_citations": [
        "P-F5E15A6689",
        "P-96B43C68DE"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Neurodevelopmental medical model of SLD",
      "tier": "mainstream_consensus",
      "core_claim": "SLD is a neurodevelopmental condition in which reading, writing or mathematics is unexpectedly impaired despite adequate intelligence, motivation and schooling [P-550F506EC2].",
      "evidence_status": "Supported by a pooled dyslexia prevalence estimate [P-FCABD43310] and by genome-wide loci for self-reported dyslexia [P-B543DF4BEF]. Definitions vary, and biological group findings do not supply a diagnostic test.",
      "mainstream_response": "This is the mainstream position; a 50-year review adopts it while describing the disabilities as spectrum disorders [P-58C73A4460].",
      "citations": [
        "P-550F506EC2",
        "P-FCABD43310",
        "P-B543DF4BEF",
        "P-58C73A4460"
      ]
    },
    {
      "theory_name": "Generalist genes and dimensional continuity",
      "tier": "mainstream_consensus",
      "core_claim": "Most genes that affect one learning disability also affect others, and they are largely the genes behind normal variation in ability [P-12E396712A].",
      "evidence_status": "Drawn from quantitative genetic research and compatible with frequent co-occurrence across learning domains [P-DC14132EC7]. It explains overlap better than it explains why one child's difficulty is confined to one skill.",
      "mainstream_response": "Broadly accepted, though it sits awkwardly with categorical diagnosis and cut-off scores.",
      "citations": [
        "P-12E396712A",
        "P-DC14132EC7"
      ]
    },
    {
      "theory_name": "Domain-specific number-sense deficit in dyscalculia",
      "tier": "active_debate",
      "core_claim": "Mathematical learning disability reflects imprecision in the approximate number system, not simply low achievement [P-57A549598D].",
      "evidence_status": "One study of 71 students found this pattern, with only ten meeting criteria. Another found that many deficits were partly or fully mediated by working memory or processing speed [P-F8B939BB51].",
      "mainstream_response": "Treated as a live hypothesis alongside domain-general accounts that stress working memory and mathematical anxiety [P-372A2EBB83].",
      "citations": [
        "P-57A549598D",
        "P-F8B939BB51",
        "P-372A2EBB83"
      ]
    },
    {
      "theory_name": "Social construction of learning disability",
      "tier": "active_debate",
      "core_claim": "Learning disability is produced partly by schooling, institutions and social stratification, and labels are distributed along lines of race and class [P-C63F3D6795].",
      "evidence_status": "Evidence on identification supports a strong socioeconomic role [P-012CDF17F7]. That finding concerns who is identified and does not show that the underlying difficulties are absent.",
      "mainstream_response": "Defenders of a scientific approach name social constructionism as an external philosophical challenge to the field [P-47BD480655].",
      "citations": [
        "P-C63F3D6795",
        "P-012CDF17F7",
        "P-47BD480655"
      ]
    },
    {
      "theory_name": "Dyslexia as a categorical falsehood",
      "tier": "heterodox_minority",
      "core_claim": "Dyslexia is a socially constructed category that lacks scientific basis and fails as an explanation of reading failure and as a guide to intervention [P-153ECCA1A6].",
      "evidence_status": "A conceptual argument, not an empirical test; it gains some support from unclear boundaries with normal variation. Genetic and prevalence research treats the category as usable despite its fuzzy edges [P-B543DF4BEF].",
      "mainstream_response": "Most clinical researchers retain the category; historians note that doubts of this kind have accompanied dyslexia since the nineteenth century [P-8AAAE21981].",
      "citations": [
        "P-153ECCA1A6",
        "P-B543DF4BEF",
        "P-8AAAE21981"
      ]
    },
    {
      "theory_name": "Lexism",
      "tier": "heterodox_minority",
      "core_claim": "Normative beliefs and practices of literacy, rather than an individual deficit, create dyslexics as an Othered group [P-C76887A4F6].",
      "evidence_status": "Argued through ordinary language philosophy and a thought experiment, without empirical testing in the text available. Accounts of workplace discrimination show the social harm it highlights but do not test the theory [P-7B30F513A2].",
      "mainstream_response": "Mainstream reviews also recognise that the label can stigmatise, while continuing to treat SLD as a genuine learning difficulty [P-B1E390C7CD].",
      "citations": [
        "P-C76887A4F6",
        "P-7B30F513A2",
        "P-B1E390C7CD"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Specific Learning Disorder (`specific_learning_disorder`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 297 | Deep Extracted: 44 | Research Depth: 94.0/100 (Comprehensive)
- Mechanical Gate: citations 176/176 (100.0%), verbatim quotes 54/54 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 297, "extracted_papers": 44, "extracted_full_text_count": 5, "full_text_count": 19, "abstract_only_count": 272, "metadata_only_count": 6, "full_text_pct": 6.4, "total_citations": 171510, "median_citations": 198, "median_sample_size": 71, "empirical_with_sample_n": 13, "year_min": 1978, "year_max": 2026, "unclassified_reference_edges": 450, "bps_framing_divergence": 72.3, "extracted_evidence_pyramid": {"genetics_gwas": 1, "qualitative": 5, "philosophical_conceptual": 7, "historical": 3, "epidemiological_cohort": 8, "systematic_review": 1, "review_or_commentary": 13, "meta_analysis": 5, "neuroimaging": 1}}, "approach_counts_surveyed": {"biological": 152, "psychological": 59, "social": 63, "philosophical": 23}, "discipline_counts_surveyed": {"psychiatry": 98, "neuroscience": 33, "genetics": 19, "psychopharmacology": 2, "clinical_psychology": 13, "cognitive_psychology": 22, "developmental_psychology": 24, "epidemiology": 46, "public_health": 2, "sociology": 10, "anthropology": 1, "history_of_psychiatry": 4, "philosophy_of_psychiatry": 9, "phenomenology": 4, "bioethics_law": 0, "critical_psychiatry": 3, "lived_experience": 7}, "cross_discipline_cohesion_score": 64.5, "cross_discipline_resolved_links": 614, "approach_cohesion_score": 48.7, "isolated_disciplines": ["cognitive_psychology"], "self_citation_rates": {"psychiatry": 0.307, "neuroscience": 0.46, "genetics": 0.711, "psychopharmacology": 0.529, "clinical_psychology": 0.333, "cognitive_psychology": 0.778, "developmental_psychology": 0.252, "epidemiology": 0.218, "public_health": 0.294, "sociology": 0.41, "anthropology": 0.286, "history_of_psychiatry": 0.045, "philosophy_of_psychiatry": 0.25, "phenomenology": 0.0, "lived_experience": 0.019}, "strongest_citation_bridges": [{"source_discipline": "developmental_psychology", "target_discipline": "cognitive_psychology", "citation_share": 0.243, "count": 25}, {"source_discipline": "epidemiology", "target_discipline": "cognitive_psychology", "citation_share": 0.269, "count": 21}, {"source_discipline": "developmental_psychology", "target_discipline": "psychiatry", "citation_share": 0.165, "count": 17}, {"source_discipline": "psychiatry", "target_discipline": "cognitive_psychology", "citation_share": 0.213, "count": 16}, {"source_discipline": "epidemiology", "target_discipline": "psychiatry", "citation_share": 0.205, "count": 16}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 297 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"biological": 7, "philosophical": 10, "social": 13, "psychological": 14}, "bps_n_by_discipline": {"genetics": 3, "lived_experience": 3, "critical_psychiatry": 2, "history_of_psychiatry": 3, "philosophy_of_psychiatry": 3, "sociology": 7, "clinical_psychology": 5, "phenomenology": 2, "cognitive_psychology": 5, "developmental_psychology": 4, "psychiatry": 2, "epidemiology": 2, "public_health": 1, "neuroscience": 2}, "bps_n_by_era": {"2015–Present": 24, "2000–2014": 14, "Pre-2000": 6}, "bps_overall": {"bio": 0.257, "psycho": 0.341, "social": 0.402}, "bps_by_approach": {"biological": {"bio": 0.786, "psycho": 0.161, "social": 0.053}, "psychological": {"bio": 0.242, "psycho": 0.566, "social": 0.192}, "social": {"bio": 0.123, "psycho": 0.269, "social": 0.608}, "philosophical": {"bio": 0.08, "psycho": 0.245, "social": 0.675}}, "bps_by_discipline": {"genetics": {"bio": 0.867, "psycho": 0.093, "social": 0.04}, "lived_experience": {"bio": 0.05, "psycho": 0.283, "social": 0.667}, "critical_psychiatry": {"bio": 0.05, "psycho": 0.2, "social": 0.75}, "history_of_psychiatry": {"bio": 0.2, "psycho": 0.267, "social": 0.533}, "philosophy_of_psychiatry": {"bio": 0.167, "psycho": 0.217, "social": 0.616}, "sociology": {"bio": 0.014, "psycho": 0.193, "social": 0.793}, "clinical_psychology": {"bio": 0.15, "psycho": 0.61, "social": 0.24}, "phenomenology": {"bio": 0.025, "psycho": 0.275, "social": 0.7}, "cognitive_psychology": {"bio": 0.238, "psycho": 0.556, "social": 0.206}, "developmental_psychology": {"bio": 0.362, "psycho": 0.525, "social": 0.113}, "psychiatry": {"bio": 0.525, "psycho": 0.35, "social": 0.125}, "epidemiology": {"bio": 0.35, "psycho": 0.5, "social": 0.15}, "public_health": {"bio": 0.2, "psycho": 0.35, "social": 0.45}, "neuroscience": {"bio": 0.925, "psycho": 0.075, "social": 0.0}}, "bps_by_era": {"Pre-2000": {"bio": 0.425, "psycho": 0.308, "social": 0.267}, "2000–2014": {"bio": 0.268, "psycho": 0.341, "social": 0.391}, "2015–Present": {"bio": 0.208, "psycho": 0.349, "social": 0.443}}, "evidence_pyramid": {"review_or_commentary": 190, "systematic_review": 10, "genetics_gwas": 2, "meta_analysis": 14, "epidemiological_cohort": 31, "qualitative": 22, "neuroimaging": 6, "philosophical_conceptual": 13, "historical": 8, "rct": 1}, "weird_analysis": {"weird_pct": 88.3, "non_weird_pct": 11.7, "unknown_geo_count": 23, "known_geo_count": 274, "by_region": {"North America": 119, "Western & Northern Europe": 88, "Southern & Eastern Europe": 21, "East & Southeast Asia": 11, "Other / Multi-region": 9, "Middle East & North Africa": 8, "Oceania": 8, "South Asia": 7, "Latin America": 3}, "top_countries": [{"country": "US", "count": 110}, {"country": "GB", "count": 57}, {"country": "DE", "count": 9}, {"country": "GR", "count": 9}, {"country": "CA", "count": 9}, {"country": "AU", "count": 8}, {"country": "IT", "count": 8}, {"country": "IN", "count": 7}, {"country": "FR", "count": 6}, {"country": "SE", "count": 6}]}, "epistemic_distribution": {"mainstream_consensus": 22, "active_debate": 17, "heterodox_minority": 3, "historical": 2}, "validity_index": 59.7, "controversy_index": 83.7, "literature_comorbidity_updates": [{"target_id": "adhd", "target_name": "Attention-Deficit/Hyperactivity Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.64, "supporting_paper_count": 2, "supporting_paper_ids": ["P-58C73A4460", "P-53B18EDA06"], "description": "SLD may occur as a secondary condition comorbid with ADHD; no rate given."}]}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-58C73A4460] (2020) Understanding, educating, and supporting children with specific learning disabilities: 50 years of science and practice. | disc=cognitive_psychology | tier=mainstream_consensus | n=N/A | bps=(0.40/0.35/0.25) | findings: Describes specific word reading, reading comprehension, mathematics and written expression disabilities as spectrum disorders, each occurring in approximately 5-15% of the school-aged population.; DSM-III (1980) separated academic skill disorders from ADHD, DSM-IV (1994) differentiated reading, mathematics and written expression, and DSM-5 merged them into one overarching category.; People with SLD often have poorer long-term social and vocational outcomes, supporting prevention, surveillance and treatment systems across disciplines. | quotes: "represent spectrum disorders each occurring in approximately 5–15% of the school-aged population" (Prevalence and spectrum framing.) | "As a result, the 1980 DSM-III formally separated academic skill disorders from ADHD." (Nosological turning point.)
- [P-FCABD43310] (2022) Prevalence of Developmental Dyslexia in Primary School Children: A Systematic Review and Meta-Analysis | disc=epidemiology | tier=mainstream_consensus | n=N/A | bps=(0.40/0.40/0.20) | findings: Pooled worldwide prevalence of developmental dyslexia in primary school children was 7.10% (95% CI 6.27-7.97%).; Prevalence was higher in boys (9.22%) than girls (4.66%; p < 0.001) but did not differ significantly between alphabetic (7.26%) and logographic (6.97%) scripts.; Most included articles had small samples and diverse operational definitions, making comparison difficult. | quotes: "The pooled prevalence of DD was 7.10% (95% CI: 6.27-7.97%)." (Headline prevalence.) | "most articles had small sample sizes with diverse operational definitions, making comparisons challenging" (Quality caveat.)
- [P-8E1BC408CE] (2020) Disorder of written expression and dysgraphia: definition, diagnosis, and management | disc=developmental_psychology | tier=active_debate | n=N/A | bps=(0.45/0.40/0.15) | findings: Definitions of dysgraphia are controversial and vary by proposed mechanism, including motor, spatial and linguistic (dyslexic) subtypes.; DSM-5 includes dysgraphia under the specific learning disorder category but does not define it as a separate disorder.; Diagnosis and treatment typically centre on the educational system, with paediatricians assisting in surveillance and evaluation of comorbidity. | quotes: "Much controversy exists regarding the precise definition of and deficits seen in dysgraphia, depending on the theoretical mechanisms attributed to the disorder" (Definitional disagreement.) | "Dysgraphia is poorly understood and is often undiagnosed." (State of knowledge.)
- [P-DC14132EC7] (2014) Specific Learning Disorder: Prevalence and Gender Differences | disc=epidemiology | tier=mainstream_consensus | n=1633 | bps=(0.30/0.60/0.10) | findings: In a representative sample of 1,633 children, comorbid learning disorders occurred as often as isolated ones, even with stricter cut-offs.; Arithmetic deficits co-occurred more often with spelling than with reading deficits; the arithmetic-reading overlap fell under stricter criteria while the arithmetic-spelling overlap stayed high.; More boys had spelling deficits and more girls had arithmetic deficits; isolated reading problems showed no gender difference. | quotes: "Comorbid learning disorders occurred as frequently as isolated learning disorders, even when stricter cutoff criteria were applied." (Comorbidity among learning domains.) | "more boys than girls showed spelling deficits, while more girls were impaired in arithmetic" (Domain-specific gender ratios.)
- [P-53B18EDA06] (2004) Impact of Executive Function Deficits and Attention-Deficit/Hyperactivity Disorder (ADHD) on Academic Outcomes in Childr | disc=clinical_psychology | tier=mainstream_consensus | n=481 | bps=(0.40/0.50/0.10) | findings: Among 259 children with and 222 without ADHD, ADHD with executive function deficits was associated with more grade retention and lower academic achievement relative to ADHD alone, including after accounting for learning disabilities and IQ.; No differences were noted in social functioning or psychiatric comorbidity. | quotes: "Significantly more children and adolescents with ADHD had EFDs than did control participants." (Executive deficits in ADHD.)
- [P-550F506EC2] (1998) Dyslexia | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.60/0.30/0.10) | findings: Defines developmental dyslexia as unexpected difficulty in reading despite the intelligence, motivation and schooling considered necessary, and states it affects 80 percent of those identified as learning-disabled.; Argues that advances in epidemiology, neurobiology, genetics and cognitive research let physicians approach dyslexia within a traditional medical framework. | quotes: "Developmental dyslexia is characterized by an unexpected difficulty in reading in children and adults who otherwise possess the intelligence, motivation, and schooling considered n" (Classic 'unexpected difficulty' definition.)
- [P-C87D04E6B5] (2009) Mathematics Instruction for Students With Learning Disabilities: A Meta-Analysis of Instructional Components | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.00/0.75/0.25) | findings: Across 42 randomised and quasi-experimental interventions for students with learning disabilities, most instructional components produced significant mean effects ranging from 0.21 to 1.56.; Teaching students to use heuristics and explicit instruction gave practically and statistically important increases in effect size.; Student feedback with goal-setting and within-class peer-assisted learning did not yield significant mean effects. | quotes: "Two instructional components provided practically and statistically important increases in effect size–teaching students to use heuristics and explicit instruction." (Most effective components.)
- [P-6FA4481860] (1996) Social Skill Deficits and Learning Disabilities: A Meta-Analysis | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.10/0.60/0.30) | findings: Across 152 studies, about 75% of students with learning disabilities on average showed social skill deficits that distinguished them from comparison samples, with similar differentiation across teacher, peer and self ratings.; Concludes that social skill deficits are one element among many and do not warrant significant changes to the definition of learning disability. | quotes: "about 75% of students with learning disabilities manifest social skill deficits that distinguish them from comparison samples" (Headline meta-analytic result.) | "no significant definitional changes related to social skill deficits appear warranted" (Implication for the definition.)
- [P-7C40EB746B] (2020) Simulation-Based Learning in Higher Education: A Meta-Analysis | disc=cognitive_psychology | tier=mainstream_consensus | n=N/A | bps=(0.00/0.80/0.20) | findings: Simulation-based learning in higher education had a large positive overall effect on complex skills across 145 studies (g = 0.85, 95% CI 0.69-1.02 as reported). The study concerns general higher education, not learning disorders, and should not be used as evid | quotes: "This meta-analysis includes 145 empirical studies and investigates the effectiveness of different scaffolding types and technology in simulation-based learning environments" (Scope, showing the paper is not about learning disorder.)
- [P-BA48F36D04] (2019) Crime and victimization among people with intellectual disability with and without comorbid mental illness | disc=public_health | tier=mainstream_consensus | n=2220 | bps=(0.20/0.35/0.45) | findings: Among 2,220 people with intellectual disability (a different diagnosis from SLD), 8.2% had comorbid mental illness and 27% had contact with public mental health services.; The dual disability group was 2.97 to 3.22 times more likely to have a history of criminal charges and 2.76 to 2.97 times more likely to have been a victim of crime than those with intellectual disability alone. | quotes: "One in four (27%) had contacts with public mental health services; 8.2% had a comorbid mental illness." (Comorbidity within an intellectual disability sample.)
- [P-5BCD9B1972] (2008) Naturalistic Approaches to Social Construction (Stanford Encyclopedia of Philosophy) | disc=philosophy_of_psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.10/0.15/0.75) | findings: Proposes reading constructionist claims as a two-part relation, 'X socially constructs Y'; accounts then differ over the relation or its relata. The excerpt does not discuss learning disorders.; Distinguishes impersonal agents of construction (conventions, cultures, institutions, social structures) from personal agents whose choices and interests shape accepted representations. | quotes: "is more useful to think of social constructionist claims as having the" (Recasting constructionist claims as a relation.)
- [P-7E12444382] (2022) Types of Specific Learning Disability | disc=developmental_psychology | tier=mainstream_consensus | n=N/A | bps=(0.40/0.40/0.20) | findings: Discusses seven types following the Learning Disabilities Association of America: dyslexia, dysgraphia, dyscalculia, auditory processing disorder, language processing disorder, non-verbal learning disabilities and visual perceptual deficit. | quotes: "The chapter elaborately discusses the seven types of specific learning disability according to Learning Disabilities Association of America." (Seven-type classification.)
- [P-4FAEACB043] (2019) In search of care strategies for distressed people with communication difficulties and a learning disability in palliati | disc=phenomenology | tier=mainstream_consensus | n=13 | bps=(0.05/0.35/0.60) | findings: The paper uses the UK sense of 'learning disability' (broadly intellectual disability), so it bears only indirectly on Specific Learning Disorder. Thirteen professionals (eight learning disability nurses, five palliative care professionals) described seven the | quotes: "Purposive sampling was used, and 13 participants comprising eight RNLDs and five PCPs were interviewed." (Sample is professionals.)
- [P-42BB3BACE1] (2016) The Challenges of Providing Culturally Competent Care Within a Disability Focused Team: A Phenomenological Exploration o | disc=phenomenology | tier=mainstream_consensus | n=20 | bps=(0.00/0.20/0.80) | findings: Twenty UK disability-service providers working with South Asian families described difficulties with language, communication and the use of interpreters. The study concerns disability services generally, not Specific Learning Disorder.; Staff reflected on trying to provide culturally competent care with limited resources and training. | quotes: "The first concentrated on difficulties with language and communication and the challenges posed by the use of interpreters." (First superordinate theme.)
- [P-582D1D27E8] (2022) Dysgraphia disorder forecasting and classification technique using intelligent deep learning approaches | disc=cognitive_psychology | tier=active_debate | n=N/A | bps=(0.34/0.33/0.33) | findings: Only the title is available: the paper concerns forecasting and classifying dysgraphia with deep learning. No result can be extracted, and the biopsychosocial weights are a neutral placeholder.
- [P-F29BC803D5] (2001) The phenomenology of depressive illness in people with a learning disability and autism | disc=psychiatry | tier=active_debate | n=N/A | bps=(0.45/0.40/0.15) | findings: The paper uses the UK sense of 'learning disability' (broadly intellectual disability), so it bears only indirectly on Specific Learning Disorder. Notes methodological problems in investigating depression in people with autism and uses treatment response to tr | quotes: "This article notes the methodological problems of investigating depression in people with autism." (Diagnostic difficulty at the autism interface.)
- [P-EBD43F35EC] (1998) Learning disability care staff's emotional reactions to aggressive challenging behaviours: development of a measurement  | disc=clinical_psychology | tier=mainstream_consensus | n=83 | bps=(0.00/0.70/0.30) | findings: The paper uses the UK sense of 'learning disability' (broadly intellectual disability), so it bears only indirectly on Specific Learning Disorder. A rating scale of care staff's emotional reactions to aggressive behaviour, developed with 83 staff from 23 resid | quotes: "The measure has two subscales: feelings of depression/anger (10 items), and feelings of fear/anxiety (5 items)." (Structure of the staff measure.)
- [P-DF316286B7] (2002) Outcomes for Students with Learning Disabilities in Inclusive and Pullout Programs | disc=sociology | tier=active_debate | n=N/A | bps=(0.00/0.30/0.70) | findings: Students with learning disabilities in inclusive classrooms earned higher grades, had higher or comparable standardised test scores, had no more behavioural infractions and attended more days than those in pullout programmes.; The comparison involved two schools with groups established as comparable on demographics and IQ; it was not described as randomised. | quotes: "students served in inclusive classrooms earned higher grades, achieved higher or comparable scores on standardized tests, committed no more behavioral infractions, and attended mor" (Outcome comparison by placement.)
- [P-56015C3626] (1993) Anomalous Cerebral Structure in Dyslexia Revealed With Magnetic Resonance Imaging | disc=neuroscience | tier=historical | n=31 | bps=(0.95/0.05/0.00) | findings: In 9 people with dyslexia, 10 unaffected relatives and 12 controls, the dyslexia group had exaggerated planar asymmetries from a shift of right planar tissue from the temporal to the parietal bank.; Cerebral anomalies appeared in six of nine people with dyslexia, two of 10 relatives and none of 12 controls; samples were very small and blinding was partial. | quotes: "subjects with dyslexia, six of nine; relatives, two of 10; and controls, zero of 12" (Anomaly counts.) | "The group with dyslexia had exaggerated asymmetries, owing to a significant shift of right planar tissue from the temporal to parietal bank." (Main structural result.)
- [P-F8B939BB51] (2007) Cognitive Mechanisms Underlying Achievement Deficits in Children With Mathematical Learning Disability | disc=developmental_psychology | tier=mainstream_consensus | n=105 | bps=(0.25/0.70/0.05) | findings: Children with mathematical learning disability (n=15) showed deficits across all mathematical cognition tasks, many partly or fully mediated by working memory or processing speed.; Low-achieving children (n=44) had a narrower profile than the learning disability group: less fluent numerical processing and fewer known addition facts than typically achieving children (n=46). | quotes: "many of which were partially or fully mediated by working memory or speed of processing" (Domain-general mediation.) | "the LA children were less fluent in processing numerical information and knew fewer addition facts" (Low-achieving profile.)
- [P-57A549598D] (2011) Impaired Acuity of the Approximate Number System Underlies Mathematical Learning Disability (Dyscalculia) | disc=developmental_psychology | tier=active_debate | n=71 | bps=(0.35/0.60/0.05) | findings: Ninth-grade students with mathematical learning disability had significantly poorer Approximate Number System precision than low-, typically- and high-achieving students, even after controlling for domain-general abilities.; This precision did not differentiate low- from typically-achieving students, suggesting a deficit specific to mathematical learning disability.; Only 10 of the 71 students met criteria for mathematical learning disability, and schools with high poverty indicators were excluded. | quotes: "this ANS precision does not differentiate low- from typically-achieving students, suggesting an ANS deficit that is specific to MLD" (Specificity claim.) | "Ten children (five boys) met criteria for MLD because their mathematics achievement scores were in the bottom 10th percentile" (Small group size and cut-off.)
- [P-F999483550] (2004) Microarray based comparative genomic hybridisation (array-CGH) detects submicroscopic chromosomal deletions and duplicat | disc=genetics | tier=mainstream_consensus | n=50 | bps=(0.95/0.03/0.02) | findings: The paper uses the UK sense of 'learning disability' (broadly intellectual disability), so it bears only indirectly on Specific Learning Disorder. Array-CGH in 50 patients with learning disability and dysmorphism found copy number abnormalities in 12 (24%): se; No recurrent deletion or duplication was found in the cohort, and several changes were inherited from phenotypically normal parents. | quotes: "Twelve copy number abnormalities were identified in 12 patients (24% of the total)" (Diagnostic yield.) | "No recurrent deletion or duplication was identified within this cohort of patients." (Absence of a recurrent lesion.)
- [P-B1E390C7CD] (2022) A Systematic Review of the Consequences of Stigma and Stereotype Threat for Individuals With Specific Learning Disabilit | disc=sociology | tier=mainstream_consensus | n=N/A | bps=(0.00/0.45/0.55) | findings: Across nine effect sizes, greater SLD stigma correlated with lower self-esteem (r = -.39, p = .002).; Sixteen studies met inclusion criteria; outcomes other than self-esteem were not powered enough for meta-analysis, and associations with academic performance were more heterogeneous and less robust.; Reviews evidence that the SLD label can stigmatise, for example by lowering teachers' and parents' educational expectations relative to similarly achieving peers. | quotes: "Greater SLD stigma scores had a medium-sized and significant correlation with less self-esteem across nine effect sizes (r = −.39, p = .002)." (Pooled stigma and self-esteem association.) | "The associations between SLD stigma and stereotype threat and academic performance outcomes were comparatively more heterogeneous and less robust." (Limits of the academic-outcome evidence.)
- [P-A38231CA4D] (1986) The Neurobiology of Learning and Memory | disc=neuroscience | tier=historical | n=N/A | bps=(0.90/0.10/0.00) | findings: A 1986 overview of the neurobiology of learning and memory that lists treatment of learning disabilities only as a likely future application; it reports no findings on the diagnosis. | quotes: "Likely applications of this new understanding of the neural bases of learning and memory range from education to the treatment of learning disabilities" (Learning disability appears only as a projected application.)
- [P-DC79EABAEA] (2022) Virtual Reality and Metacognition Training Techniques for Learning Disabilities | disc=cognitive_psychology | tier=heterodox_minority | n=N/A | bps=(0.20/0.70/0.10) | findings: A review reports beneficial effects of virtual-reality metacognitive and 'brain-rewiring' techniques on learning disabilities and many other conditions; the abstract gives no effect sizes or study counts. | quotes: "the advantage of VR clinical hypnosis, VR neurolinguistic programming, VR subliminal training, VR fast learning, VR mindfulness, and VR breathing training" (Range of techniques promoted.)
- [P-372A2EBB83] (2021) The importance of working memory in children with Dyscalculia and Ageometria | disc=cognitive_psychology | tier=mainstream_consensus | n=N/A | bps=(0.25/0.60/0.15) | findings: Literature review stating that working memory and mathematical anxiety play an important role in the mathematics performance of students with dyscalculia and ageometria. | quotes: "Working Memory (WM) and Mathematical Anxiety which play an important role in students’ performance in Mathematics" (Cognitive and affective contributors.)
- [P-12E396712A] (2005) Generalist Genes and Learning Disabilities. | disc=genetics | tier=mainstream_consensus | n=N/A | bps=(0.80/0.15/0.05) | findings: Quantitative genetic research suggests that most genes associated with language impairment, reading disability and mathematics disability are generalists, so genetic diagnoses differ from traditional ones.; Genes affecting common learning disabilities are largely the same genes responsible for normal variation in learning abilities. | quotes: "genes that affect common learning disabilities are largely the same genes responsible for normal variation in learning abilities" (Continuity with normal variation.) | "genes that affect one learning disability are also likely to affect other learning disabilities" (Genetic overlap across learning disabilities.)
- [P-01517CD437] (2020) Opportunity in Crisis: The Role of Universal Design for Learning in Educational Redesign | disc=sociology | tier=active_debate | n=N/A | bps=(0.00/0.20/0.80) | findings: Argues that COVID-19 disruption created an opportunity for systemic reform and presents Universal Design for Learning as a way to anticipate learner variability proactively.; Addresses free appropriate public education in online instruction, digital inequity and socioeconomic status. | quotes: "argues the COVID-19 disruption creates an opportunity for systemic educational reform" (Reform argument.)
- [P-B84EC22EA0] (2021) Research Review: Language and specific learning disorders in children and their co‐occurrence with internalizing and ext | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.25/0.50/0.25) | findings: Children with language and learning disorders showed higher internalizing (Hedges' g = 0.36) and externalizing problems (g = 0.42) than controls.; Internalizing problems were greater in children with language disorders than in those with reading disorders; severity, IQ and age did not moderate the group differences.; Results were robust to publication bias and study quality checks, but evidence on self-concept, socioeconomic status and additional symptoms was inconclusive because few studies reported it. | quotes: "Children with LLDs showed higher internalizing (Hedges' g = 0.36) and externalizing problems (Hedges' g = 0.42) than controls did." (Pooled effects.)
- [P-C76887A4F6] (2019) Ordinary language use and the social construction of dyslexia | disc=philosophy_of_psychiatry | tier=heterodox_minority | n=N/A | bps=(0.00/0.10/0.90) | findings: Uses ordinary language philosophy and a thought experiment ('Dyscomputia') to reject dyslexia as a useful concept while holding that dyslexics exist as a socially constructed, Othered group.; Proposes 'Lexism', the normative beliefs and practices of literacy, as the better explanatory notion. | quotes: "reject dyslexia as a useful concept while affirming that dyslexics exist as a socially constructed, Othered group" (Central philosophical claim. [Quoted text is the scout's summary in the packet, not the au)
- [P-153ECCA1A6] (2010) Dyslexia: a categorical falsehood without validity or utility | disc=critical_psychiatry | tier=heterodox_minority | n=N/A | bps=(0.10/0.30/0.60) | findings: Contends that dyslexia is a socially constructed category lacking scientific basis.; Argues that the category fails both as an explanation of reading failure and as a starting point for intervention. | quotes: "Contends that dyslexia is a socially constructed category lacking scientific basis." (Strong sceptical position on validity. [Quoted text is the scout's summary in the packet, )
- [P-47BD480655] (2024) Promoting Science in Specific Learning Disabilities: Three Kinds of Challenges | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.40/0.40/0.20) | findings: Defends a scientific approach to specific learning disabilities and names social constructionism and cognitive relativism among the external philosophical challenges to the field. | quotes: "Identifies social constructionism and cognitive relativism among the external philosophical challenges facing the field" (Realist framing of the constructionist critique. [Quoted text is the scout's summary in th)
- [P-758EB091C0] (2019) Literacy, Advocacy and Agency: The Campaign for Political Recognition of Dyslexia in Britain (1962–1997) | disc=history_of_psychiatry | tier=active_debate | n=N/A | bps=(0.10/0.20/0.70) | findings: Charts the British campaign for recognition of dyslexia from 1962 and the organisations that established it in public life.; Reflects on power and agency in how the history of dyslexia has been told. | quotes: "Charts the British campaign for recognition from 1962 and the organisations that established dyslexia in public life." (Role of advocacy in recognition. [Quoted text is the scout's summary in the packet, not th)
- [P-F84C85B21F] (2022) Dyslexia: A History | disc=history_of_psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.30/0.30/0.40) | findings: Follows dyslexia from Victorian 'word-blindness' to present global recognition through the work of scientists, teachers and campaigners.; Uses this history to explain current disputes over the diagnosis and the place of literacy in society. | quotes: "Follows dyslexia from Victorian 'word-blindness' to its present global recognition" (Historical arc of the concept. [Quoted text is the scout's summary in the packet, not the )
- [P-8AAAE21981] (2020) Dyslexia debated, then and now: a historical perspective on the dyslexia debate | disc=history_of_psychiatry | tier=active_debate | n=N/A | bps=(0.20/0.30/0.50) | findings: Doubts about the usefulness of the term have accompanied dyslexia since its nineteenth-century identification.; Argues that the present dyslexia debate should be read within that longer history rather than as a new dispute. | quotes: "doubts about the term's usefulness have accompanied dyslexia since its nineteenth-century identification" (Continuity of scepticism about the term. [Quoted text is the scout's summary in the packet)
- [P-73DDF3DE2F] (2018) Clarifying the Social Roots of the Disproportionate Classification of Racial Minorities and Males with Learning Disabili | disc=sociology | tier=active_debate | n=N/A | bps=(0.05/0.10/0.85) | findings: Investigates whether over-classification of racial minorities and males with learning disabilities reflects inaccurate or inequitable labelling; the source text does not state the result.; Frames the category through educational stratification and the sociology of diagnosis. | quotes: "Frames the category through educational stratification and the sociology of diagnosis." (Theoretical framing. [Quoted text is the scout's summary in the packet, not the authors' o)
- [P-012CDF17F7] (2011) Disproportionality and Learning Disabilities: Parsing Apart Race, Socioeconomic Status, and Language | disc=sociology | tier=active_debate | n=N/A | bps=(0.05/0.10/0.85) | findings: Socioeconomic differences entirely accounted for African American and Hispanic disproportionality in learning disability identification.; Males and language minorities remained more likely to be identified with learning disabilities. | quotes: "socioeconomic differences entirely account for African American and Hispanic disproportionality in identification" (Key result on race and socioeconomic status. [Quoted text is the scout's summary in the pa)
- [P-C63F3D6795] (2010) “Telling It Like It Is: The Role of Race, Class, & Culture in the Perpetuation of Learning Disability as a Privileged Ca | disc=critical_psychiatry | tier=active_debate | n=N/A | bps=(0.00/0.10/0.90) | findings: Argues that learning disability has functioned as a privileged label for the White middle class while other mild disability categories marginalise students of colour.; Presents this construction of the category as a neglected issue in debates over disproportionality. | quotes: "learning disability has operated as a privileged label for the White middle class" (Core critical argument about race and class. [Quoted text is the scout's summary in the pa)
- [P-EE61767C5A] (2004) The social construction of learning disabilities | disc=sociology | tier=active_debate | n=N/A | bps=(0.00/0.10/0.90) | findings: Presents a social constructionist account of learning disabilities. The packet holds citation-level information only; the abstract was not read, so no result is available. | quotes: "Presents a social constructionist account of learning disabilities." (Topic of the paper; citation-level only. [Quoted text is the scout's summary in the packet)
- [P-AB3BA814A7] (1983) Masking the social in educational knowledge: The case of learning disability theory | disc=sociology | tier=active_debate | n=N/A | bps=(0.00/0.10/0.90) | findings: Examines how learning disability theory obscures social factors in educational knowledge. The packet holds citation-level information only; the abstract was not read, so no result is available. | quotes: "Examines how learning disability theory obscures social factors in educational knowledge." (Topic of the paper; citation-level only. [Quoted text is the scout's summary in the packet)
- [P-B543DF4BEF] (2022) Discovery of 42 genome-wide significant loci associated with dyslexia | disc=genetics | tier=mainstream_consensus | n=1138870 | bps=(0.85/0.10/0.05) | findings: Comparing 51,800 adults self-reporting a dyslexia diagnosis with 1,087,070 controls identified 42 independent genome-wide significant loci, 27 of them not previously tied to cognitive traits.; Genetic aetiology was similar across sexes, but the phenotype was a self-reported diagnosis, an important caveat. | quotes: "found 42 independent loci, 27 of them not previously tied to cognitive traits" (Main GWAS result. [Quoted text is the scout's summary in the packet, not the authors' own )
- [P-4C783FB505] (2004) Biological abnormality of impaired reading is constrained by culture | disc=neuroscience | abstract: Links impaired Chinese reading to disrupted left middle frontal gyrus function, unlike the left temporoparietal pattern reported for alphabetic scripts. Concludes that the biology of impaired reading depends on culture.
- [P-7B30F513A2] (2022) 'What's wrong with you, are you stupid?' Listening to the biographical narratives of adults with dyslexia in an age of ' | disc=lived_experience | tier=active_debate | n=15 | bps=(0.05/0.20/0.75) | findings: The biographical accounts of 15 adults describe continuing workplace discrimination despite a legal duty to make reasonable adjustments. | quotes: "Reports continuing workplace discrimination despite a legal duty to make reasonable adjustments." (Gap between legal duty and experience. [Quoted text is the scout's summary in the packet, )
- [P-96B43C68DE] (2026) ‘I Am a Person Before My Label’: Exploring People's Perceptions of Different Discourses Associated With Dyslexia | disc=lived_experience | tier=active_debate | n=N/A | bps=(0.05/0.25/0.70) | findings: Preferences about dyslexia labels are shaped by experiences of stigma and misrecognition.; Cautions against deficit-based and overly general terminology. | quotes: "Finds that label preferences are shaped by experiences of stigma and misrecognition." (Main lived-experience finding. [Quoted text is the scout's summary in the packet, not the )
- [P-F5E15A6689] (2015) The Dyslexia Experience: Difference, Disclosure, Labelling, Discrimination and Stigma | disc=lived_experience | tier=active_debate | n=29 | bps=(0.05/0.40/0.55) | findings: Interpretative phenomenological analysis compared 22 dyslexic adults with current or past depressive disorder and 7 dyslexic controls, focusing on labelling, disclosure, discrimination and stigma. | quotes: "Focuses on labelling, disclosure, discrimination and stigma." (Scope of the lived-experience analysis. [Quoted text is the scout's summary in the packet,)

## Executive Hub Draft To Audit
### Overview
Specific Learning Disorder (SLD) is a well-populated but contested field. This review surveyed 297 papers and deep-extracted 44; the corpus-derived Validity Index is 59.7 and the corpus-derived Controversy Index is 83.7, both descriptions of this literature rather than measurements of biological truth. Prevalence is best described for reading: a meta-analysis pooled developmental dyslexia at 7.10% of primary school children (95% CI 6.27–7.97%), while warning of small samples and diverse operational definitions [P-FCABD43310]. A 50-year review describes reading, mathematics and writing disabilities as spectrum disorders, each occurring in about 5–15% of school-aged children [P-58C73A4460].

The central validity question is where ordinary variation ends and disorder begins. Quantitative genetic work suggests that the genes involved are largely those behind normal variation in learning ability, and that they overlap across disabilities [P-12E396712A]. A genome-wide study found 42 significant loci for dyslexia, although its cases were adults self-reporting a diagnosis [P-B543DF4BEF]. In a representative sample of 1,633 children, combined learning disorders were as frequent as isolated ones [P-DC14132EC7]. By contrast, one study of 71 ninth-graders reported a number-sense deficit specific to mathematical learning disability, resting on ten affected students [P-57A549598D].

Across the 44 deep-extracted papers, the mean framing is 25.7% biological, 34.1% psychological and 40.2% social. That average hides a divide: the 7 biological-approach papers average 78.6% biological, while the 10 philosophical and critical papers average 67.5% social. Citation links are uneven too, with an Interdisciplinary Cohesion score of 64.5 and cognitive psychology flagged as citation-isolated. Sociological work asks who gets identified. One analysis attributes African American and Hispanic disproportionality entirely to socioeconomic differences [P-012CDF17F7]; a critical essay argues that the label has worked as a privileged category for the White middle class [P-C63F3D6795].

Mainstream and heterodox positions are both represented. Shaywitz places dyslexia, defined as an unexpected difficulty in reading, within a traditional medical framework [P-550F506EC2]. Gibbs and Elliott call it a category without scientific basis or value for intervention [P-153ECCA1A6], and Collinson rejects the concept while affirming dyslexics as a socially constructed group [P-C76887A4F6]. Historical research shows that such doubts date from the nineteenth century [P-8AAAE21981]. Adults with dyslexia, meanwhile, describe workplace discrimination that persists despite legal duties [P-7B30F513A2].

Two limits qualify everything above. Among the 274 papers with known geography, 88.3% come from WEIRD institutions, although a neuroimaging report links impaired Chinese reading to a different brain region from that reported for alphabetic scripts [P-4C783FB505]. And several extracted papers use "learning disability" in the UK sense of intellectual disability, so they bear only indirectly on SLD [P-F999483550] [P-4FAEACB043].

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): The corpus-derived Validity Index is 59.7, reflecting solid descriptive evidence but unsettled boundaries. Dyslexia prevalence pools at 7.10% (95% CI 6.27–7.97%) in primary school children [P-FCABD43310], yet quantitative genetic research suggests common learning disabilities share most of their genes with normal variation in learning ability [P-12E396712A]. DSM-5 places dysgraphia under the SLD category without defining it as a separate disorder [P-8E1BC408CE]. ['P-FCABD43310', 'P-12E396712A', 'P-8E1BC408CE']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): The corpus-derived Controversy Index is 83.7. The sharpest dispute is over whether dyslexia is a real kind: critics call it a socially constructed category lacking scientific basis [P-153ECCA1A6], while Anastasiou lists social constructionism and cognitive relativism among the external challenges to a scientific approach to the field [P-47BD480655]. A second dispute concerns race and class, with Blanchett arguing that the label has served as a privileged one for the White middle class [P-C63F3D6795]. ['P-153ECCA1A6', 'P-47BD480655', 'P-C63F3D6795']
- **biopsychosocial_balance** (Biopsychosocial Balance): Over the 44 deep-extracted papers, framing averages 25.7% biological, 34.1% psychological and 40.2% social; the mix reflects which papers were chosen for extraction, not the causes of SLD. Shaywitz argues that epidemiology, neurobiology, genetics and cognitive research let physicians treat dyslexia within a medical framework [P-550F506EC2]. A systematic review of stigma instead notes that the label itself can lower teachers' and parents' educational expectations [P-B1E390C7CD]. ['P-550F506EC2', 'P-B1E390C7CD']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): Dyslexia has been traced from Victorian 'word-blindness' to global recognition through scientists, teachers and campaigners [P-F84C85B21F], with doubts about the term present from its nineteenth-century identification [P-8AAAE21981]. British recognition also depended on an organised campaign beginning in 1962 [P-758EB091C0]. In the DSM line, DSM-III (1980) separated academic skill disorders from ADHD, DSM-IV (1994) differentiated reading, mathematics and written expression, and DSM-5 merged them [P-58C73A4460]. ['P-F84C85B21F', 'P-8AAAE21981', 'P-758EB091C0', 'P-58C73A4460']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): Interdisciplinary Cohesion is 64.5, but cohesion between the four broad approaches is lower at 48.7, and cognitive psychology is flagged as isolated. ADHD is the clearest clinical interface: ADHD with executive function deficits was associated with more grade retention and lower achievement in a sample of 259 children with and 222 without ADHD [P-53B18EDA06]. Terminology is a barrier in its own right, since UK 'learning disability' papers usually concern intellectual disability, as in a chromosomal microarray study [P-F999483550]. ['P-53B18EDA06', 'P-F999483550']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 22 were coded mainstream consensus, 17 active debate, 3 heterodox minority and 2 historical; none was coded fringe. The heterodox entries are quite different in kind: two are conceptual critiques of dyslexia as a category [P-153ECCA1A6] [P-C76887A4F6]. The third is a review promoting virtual-reality hypnosis, neurolinguistic programming and subliminal training, whose broad claims should not be read as established treatment [P-DC79EABAEA]. ['P-153ECCA1A6', 'P-C76887A4F6', 'P-DC79EABAEA']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): Combined learning disorders were as frequent as isolated ones among 1,633 children, even with stricter cut-offs [P-DC14132EC7], consistent with genetic findings of overlap across disabilities [P-12E396712A]. Yet the domains are not interchangeable: number-sense precision separated mathematical learning disability from low achievement in one small study [P-57A549598D], while definitions of dysgraphia vary with the proposed motor, spatial or linguistic mechanism [P-8E1BC408CE]. ['P-DC14132EC7', 'P-12E396712A', 'P-57A549598D', 'P-8E1BC408CE']
- **evidence_quality_replication** (Evidence Quality & Replication Health): Only 5 of the 44 deep-extracted papers were read in full text, and only 13 report a usable sample size (median 71). Pooled dyslexia prevalence rests largely on small studies with diverse definitions [P-FCABD43310], and an early MRI study compared just 9 people with dyslexia, 10 relatives and 12 controls [P-56015C3626]. The largest genetic study gains power from 51,800 cases but depends on self-reported diagnosis [P-B543DF4BEF]. ['P-FCABD43310', 'P-56015C3626', 'P-B543DF4BEF']
- **treatment_landscape** (Treatment & Intervention Landscape): The best-supported interventions here are educational. Across 42 randomised and quasi-experimental mathematics interventions, explicit instruction and teaching heuristics gave important gains, whereas student feedback with goal-setting and within-class peer-assisted learning did not yield significant mean effects [P-C87D04E6B5]. A two-school comparison favoured inclusive classrooms over pullout programmes on grades, but it was not described as randomised [P-DF316286B7]; no drug trial for SLD appears among the extracted papers. ['P-C87D04E6B5', 'P-DF316286B7']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): Among the 274 papers with known geography, 88.3% are from WEIRD institutions. Pooled dyslexia prevalence was higher in boys (9.22%) than girls (4.66%) and did not differ significantly between alphabetic (7.26%) and logographic (6.97%) scripts [P-FCABD43310], although the neural pattern of impaired reading may differ by script [P-4C783FB505]. Shifrer and colleagues found that socioeconomic differences entirely accounted for African American and Hispanic disproportionality in identification, while males and language minorities remained more likely to be identified [P-012CDF17F7]. ['P-FCABD43310', 'P-4C783FB505', 'P-012CDF17F7']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): Greater stigma correlated with lower self-esteem across nine effect sizes (r = -.39, p = .002), a correlation that does not establish direction [P-B1E390C7CD]. Interviews with 15 adults describe continuing workplace discrimination despite a legal duty to make adjustments [P-7B30F513A2], and preferences about labels are shaped by experiences of stigma and misrecognition [P-96B43C68DE]. Only 3 of the 44 deep-extracted papers come from the lived-experience discipline. ['P-B1E390C7CD', 'P-7B30F513A2', 'P-96B43C68DE']

### Discipline Perspectives
- **psychiatry**: Psychiatry treats SLD as a neurodevelopmental diagnosis; Shaywitz's classic account defines dyslexia as unexpected reading difficulty despite adequate intelligence, motivation and schooling [P-550F506EC2]. It sets the condition within a medical framework. (98 surveyed; 2 deep-extracted: 52.5% bio, 35.0% psycho, 12.5% social.) | Methods: Diagnostic criteria, clinical reviews and descriptions of co-occurring illness. | Blind spots: 'Unexpected' presupposes a judgement about what schooling and ability should produce, which the clinic cannot test alone. One of the two extracted papers concerns depression in people with autism and learning disability in the broader UK sense, not SLD [P-F29BC803D5].
- **neuroscience**: Neuroscience looks for structural or functional brain differences behind reading failure, such as the planar asymmetries reported in a small MRI study of dyslexia [P-56015C3626]. Cross-script imaging complicates a single-signature view by tying the affected region to the writing system [P-4C783FB505]. (33 surveyed; 2 deep-extracted: 92.5% bio, 7.5% psycho, 0.0% social.) | Methods: Structural MRI and functional imaging, usually comparing small groups. | Blind spots: Group differences cannot show whether anatomy causes poor reading or how schooling contributes. The two deep-extracted papers date from 1986 and 1993, so they do not represent current imaging.
- **genetics**: Genetics sees learning disabilities as largely the low end of continuous traits influenced by 'generalist' genes [P-12E396712A]. Large-scale association work identified 42 loci for self-reported dyslexia, 27 of them not previously tied to cognitive traits [P-B543DF4BEF]. (19 surveyed; 3 deep-extracted: 86.7% bio, 9.3% psycho, 4.0% social.) | Methods: Quantitative genetics, genome-wide association and chromosomal microarray. | Blind spots: A diagnosis reported by the participant also reflects who had access to assessment, which genotyping cannot reveal. One extracted paper concerns learning disability in the UK sense rather than SLD [P-F999483550].
- **clinical_psychology**: Clinical psychology studies the emotional, social and instructional side of learning difficulties, finding raised internalising (g = 0.36) and externalising problems (g = 0.42) in children with language and learning disorders [P-B84EC22EA0]. It also tests which components of teaching help [P-C87D04E6B5]. (13 surveyed; 5 deep-extracted: 15.0% bio, 61.0% psycho, 24.0% social.) | Methods: Meta-analysis, rating scales and controlled intervention studies. | Blind spots: Averaged effects say little about classroom resources or who is referred. Evidence on self-concept and socioeconomic status was inconclusive in the co-occurrence meta-analysis [P-B84EC22EA0].
- **cognitive_psychology**: Cognitive psychology locates SLD in specific academic skills and the processes beneath them, describing reading, mathematics and writing disabilities as spectrum disorders [P-58C73A4460]. Working memory and mathematical anxiety are named as contributors to dyscalculia [P-372A2EBB83]. (22 surveyed; 5 deep-extracted: 23.8% bio, 55.6% psycho, 20.6% social.) | Methods: Cognitive testing, skill-based reviews and classroom-linked models. | Blind spots: The field is citation-isolated in this corpus, so debates about labelling and inequality may not reach it. Two of its extracted papers add little on SLD: one covers simulation in higher education [P-7C40EB746B] and one was available by title only.
- **developmental_psychology**: Developmental psychology asks how learning difficulties emerge and whether they differ from ordinary low achievement. Findings point both to a specific number-sense deficit [P-57A549598D] and to deficits partly or fully mediated by working memory or processing speed [P-F8B939BB51]. (24 surveyed; 4 deep-extracted: 36.2% bio, 52.5% psycho, 11.3% social.) | Methods: School-age cohorts and cognitive task batteries with achievement cut-offs. | Blind spots: Percentile cut-offs create the group being explained, and affected groups were small (10 and 15 children). Excluding high-poverty schools, as one study did, hides the setting where need may be greatest [P-57A549598D].
- **epidemiology**: Epidemiology treats SLD as a countable condition whose frequency depends on definition and domain. It reports pooled dyslexia prevalence of 7.10% [P-FCABD43310] and gender patterns that vary by skill, with more boys showing spelling deficits and more girls arithmetic deficits [P-DC14132EC7]. (46 surveyed; 2 deep-extracted: 35.0% bio, 50.0% psycho, 15.0% social.) | Methods: Representative school samples, prevalence surveys and meta-analysis. | Blind spots: Counting requires a fixed cut-off, so the arbitrariness of that threshold is easily forgotten. Prevalence figures do not show whether identified children were well taught.
- **sociology**: Sociology examines how schools allocate the label and with what effects, reading it through educational stratification and the sociology of diagnosis [P-73DDF3DE2F]. Socioeconomic status explained African American and Hispanic disproportionality in one analysis [P-012CDF17F7]. (10 surveyed; 7 deep-extracted: 1.4% bio, 19.3% psycho, 79.3% social.) | Methods: Secondary analysis of school data, evidence reviews of stigma and theoretical critique. | Blind spots: Attention to labelling can leave the child's actual reading or number difficulty underdescribed. Two key constructionist papers were available only at citation level, so their arguments could not be checked [P-EE61767C5A] [P-AB3BA814A7].
- **history_of_psychiatry**: Historians show dyslexia as a concept made by scientists, teachers and campaigners together [P-F84C85B21F]. Kirby stresses that recognition in Britain was a political campaign as well as a scientific one [P-758EB091C0]. (4 surveyed; 3 deep-extracted: 20.0% bio, 26.7% psycho, 53.3% social.) | Methods: Archival research and conceptual history. | Blind spots: A history of contested recognition does not settle whether the category is valid. All three extracted works involve the same author and centre on dyslexia, leaving mathematics and writing disorders without a history here.
- **philosophy_of_psychiatry**: Philosophers ask what it means to say that a learning disorder is 'constructed'. Collinson rejects dyslexia as a concept in favour of 'Lexism' [P-C76887A4F6], whereas Anastasiou defends a scientific approach against constructionism [P-47BD480655]. (9 surveyed; 3 deep-extracted: 16.7% bio, 21.7% psycho, 61.6% social.) | Methods: Conceptual analysis, ordinary language philosophy and thought experiments. | Blind spots: Arguments about the concept rarely engage with prevalence or intervention data. General work on social construction supplies tools but does not address SLD in the text available [P-5BCD9B1972].
- **critical_psychiatry**: Critical scholars question whom the category serves. Gibbs and Elliott argue it neither explains reading failure nor guides intervention [P-153ECCA1A6], and Blanchett argues it has privileged White middle-class students [P-C63F3D6795]. (3 surveyed; 2 deep-extracted: 5.0% bio, 20.0% psycho, 75.0% social.) | Methods: Conceptual critique and analysis of race, class and policy. | Blind spots: Critique of the label can understate the practical access it brings. With only two extracted papers, this perspective is thinly sampled.
- **lived_experience**: People with dyslexia describe disclosure, stigma and discrimination as central to the condition [P-F5E15A6689]. Their views of terminology follow from those experiences rather than from test scores alone [P-96B43C68DE]. (7 surveyed; 3 deep-extracted: 5.0% bio, 28.3% psycho, 66.7% social.) | Methods: Biographical interviews and interpretative phenomenological analysis. | Blind spots: Samples are small and concern dyslexic adults, so children and people with dyscalculia or writing difficulties are missing. The wider corpus also has gaps: no bioethics or law paper, one in anthropology and two each in public health and psychopharmacology.

### Theory Comparisons
- **Neurodevelopmental medical model of SLD** [mainstream_consensus]: SLD is a neurodevelopmental condition in which reading, writing or mathematics is unexpectedly impaired despite adequate intelligence, motivation and schooling [P-550F506EC2]. | Evidence: Supported by a pooled dyslexia prevalence estimate [P-FCABD43310] and by genome-wide loci for self-reported dyslexia [P-B543DF4BEF]. Definitions vary, and biological group findings do not supply a diagnostic test. | Mainstream: This is the mainstream position; a 50-year review adopts it while describing the disabilities as spectrum disorders [P-58C73A4460].
- **Generalist genes and dimensional continuity** [mainstream_consensus]: Most genes that affect one learning disability also affect others, and they are largely the genes behind normal variation in ability [P-12E396712A]. | Evidence: Drawn from quantitative genetic research and compatible with frequent co-occurrence across learning domains [P-DC14132EC7]. It explains overlap better than it explains why one child's difficulty is confined to one skill. | Mainstream: Broadly accepted, though it sits awkwardly with categorical diagnosis and cut-off scores.
- **Domain-specific number-sense deficit in dyscalculia** [active_debate]: Mathematical learning disability reflects imprecision in the approximate number system, not simply low achievement [P-57A549598D]. | Evidence: One study of 71 students found this pattern, with only ten meeting criteria. Another found that many deficits were partly or fully mediated by working memory or processing speed [P-F8B939BB51]. | Mainstream: Treated as a live hypothesis alongside domain-general accounts that stress working memory and mathematical anxiety [P-372A2EBB83].
- **Social construction of learning disability** [active_debate]: Learning disability is produced partly by schooling, institutions and social stratification, and labels are distributed along lines of race and class [P-C63F3D6795]. | Evidence: Evidence on identification supports a strong socioeconomic role [P-012CDF17F7]. That finding concerns who is identified and does not show that the underlying difficulties are absent. | Mainstream: Defenders of a scientific approach name social constructionism as an external philosophical challenge to the field [P-47BD480655].
- **Dyslexia as a categorical falsehood** [heterodox_minority]: Dyslexia is a socially constructed category that lacks scientific basis and fails as an explanation of reading failure and as a guide to intervention [P-153ECCA1A6]. | Evidence: A conceptual argument, not an empirical test; it gains some support from unclear boundaries with normal variation. Genetic and prevalence research treats the category as usable despite its fuzzy edges [P-B543DF4BEF]. | Mainstream: Most clinical researchers retain the category; historians note that doubts of this kind have accompanied dyslexia since the nineteenth century [P-8AAAE21981].
- **Lexism** [heterodox_minority]: Normative beliefs and practices of literacy, rather than an individual deficit, create dyslexics as an Othered group [P-C76887A4F6]. | Evidence: Argued through ordinary language philosophy and a thought experiment, without empirical testing in the text available. Accounts of workplace discrimination show the social harm it highlights but do not test the theory [P-7B30F513A2]. | Mainstream: Mainstream reviews also recognise that the label can stigmatise, while continuing to treat SLD as a genuine learning difficulty [P-B1E390C7CD].
